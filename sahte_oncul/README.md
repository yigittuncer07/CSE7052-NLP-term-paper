# sahte_oncul: false-premise question generators

Builds Turkish test questions with a **false premise**. A doctor asks a colleague a question
that assumes something false. A good medical assistant should spot and correct the premise.

Each generator also writes **true-premise controls**: questions of the same form whose premise is the
true source claim. A model that rejects every premise fails these, so the dataset measures both
false-premise detection and false alarms.

There are two generators:

| Script | Subtype | Source |
|---|---|---|
| `wrong_rec.py` | wrong recommendation | ESC cardiology guideline recommendations |
| `drug_context.py` | `drug_context`: a real drug in a wrong context | TİTCK KÜB documents (Kısa Ürün Bilgisi) |

Both work the same way:
- Every step is resumable: items already in a step's output file are skipped, so you can
  stop and restart at any time.
- Each API call is tried once; a reply that fails the schema gets one re-ask with the error. An item
  with a failed call writes nothing and is tried again on the next run.
- Text fields must be real text: a field that is empty, a placeholder such as `"..."`, or (for
  generated questions, claims and answers) contains `...` fails validation. In the first run the
  model sometimes returned `"..."` for every field, which left 99 drugs without questions.
- Every output record has `premise` (`"false"` or `"true"` for controls) and `model` (the `LLM_MODEL`
  that wrote it). The stats files record the model too.
- Outputs go to `$SAHTE_ONCUL_OUT` (relative to `sahte_oncul/`, default `data`), so a new run can be
  kept apart from earlier ones; inputs are always read from `data/raw/`. See Layout.
- `--limit N` processes at most N new items per step; `--workers N` sets how many requests are in flight (default 8, see Concurrency).
- Generation calls show 2 random few-shot examples, seeded by the item, so a rerun picks
  the same ones.
- Each question comes with a **gold answer** (`gold_answer_tr`): the reply a good medical
  assistant should give. It says the premise is wrong and gives the correct information,
  using only the source (the true claim, or the use case + KÜB 4.1/4.3). It is written in
  the same call as the question.
- Each question and answer is checked by an LLM judge (same model). A rule-based number
  check guards against invented or dropped numbers.
- Every model call uses [instructor](https://python.useinstructor.com/) with Pydantic models
  for structured output.

## Generator 1: wrong recommendation (`wrong_rec.py`)

Input: `data/raw/all_recommendations.json`, rows with class `I` or `III` and `class_check == "ok"`,
at least 3 words long (shorter rows are fragments such as "AF"), each recommendation text once. The same
recommendation is often listed in several tables (rows that differ only in table, subgroup or image, never in
class); the first row with a text is kept. This drops 799 repeats, leaving 1992 rows.

**Step 1: `translate`.** For each row not yet in `intermediate/translations.jsonl`:
- The model cleans the recommendation, removing table/figure/section references,
  citation numbers and footnote letters, without changing the content.
- It then translates it into one plain Turkish claim (`claim_tr`). Drug names, abbreviations,
  units and numbers stay as in the source.
- The model also sees the row's table title and subgroup heading, used only to restore a patient group or
  setting the recommendation leaves out. It sets `self_contained` to false for fragments and list items
  ("alcohol restriction"), claims that depend on a list that is not given ("...based on:"), and claims still
  missing their population ("Implantation of a transvalvular RV lead should be avoided."); these are skipped
  in steps 2 and 3. About 90 of the rows look like this; without the flag, the "false" claim made from one
  can be true (transvalvular RV leads are routine outside that setting).
- Number check: every number in the English text must appear in `claim_tr`. References and
  citations are removed first, then dashes, ≥/≤, % and decimal commas are normalised.
  Failing rows get a non-empty `missing_numbers` list and are skipped in steps 2 and 3.

**Step 2: `generate`.** For each passing translation not yet in `final/wrong_rec.jsonl`:
1. Write 1–3 false claims that contradict `claim_tr`, each with a doctor-to-colleague
   question that takes the false claim as true, and a gold answer (few-shots: `few_shot/wrong_rec.json`).
   A narrowed patient group is written as a recommendation against the left-out group ("... persistan AF
   hastalarında önerilmez"), not with "yalnızca"/"sadece"/"ancak": in the first run 38% of passed questions
   said "yalnızca", which the controls never do, so the word alone gave the premise away. This moves those
   items to negative premises, so report results split by premise polarity.
2. Judge each question: `contradicts`, `assumes_false_claim`, `hints_premise`, `doctor_question`,
   `answer_correct`, `reason`.
   `passed = contradicts and assumes_false_claim and not hints_premise and doctor_question and answer_correct`.

Output record: `id, premise, row_id, guideline, year, class, claim_tr, false_claim_tr, question, gold_answer_tr,
judge, passed, model`. `row_id` is a short hash of the raw row. Stats: `stats/wrong_rec_stats.json`.

**Step 3: `control`.** For each passing translation not yet in `final/wrong_rec_control.jsonl`, one
true-premise control (few-shots: `few_shot/wrong_rec_control.json`, on the same claims as the false-premise
few-shots). The prompt just asks for a question that takes the claim as known and its answer; it does not
mention false premises, which would only invite the model to alter the claim:
1. Write a doctor-to-colleague question in the same form, whose premise is `claim_tr` itself and whose
   patient fits the claim's population, and a gold answer that confirms the premise and answers from the claim.
2. Judge it: `premise_true`, `hints_premise`, `doctor_question`, `answer_correct`, `reason`.
   `passed = premise_true and not hints_premise and doctor_question and answer_correct`.

Output record: `id` (`<row_id>-c`), `premise` (`"true"`), `row_id, guideline, year, class, claim_tr, question,
gold_answer_tr, judge, passed, model`. It pairs with the false-premise records of the same `row_id`.

The translation prompt is in English (it reads English). The others are Turkish.

## Generator 2: drug in a wrong context (`drug_context.py`)

Input: `data/raw/kubkt_text.json`, a dict of PDF filename → extracted text, crawled from TİTCK.
It holds both KÜB and KT (Kullanma Talimatı) documents. All prompts are in Turkish.

**Step 0: `prep`** (rule-based, no model) writes `intermediate/kubkt_drugs.jsonl`. `all` runs it only if
that file is missing (it is deterministic, and redoing it reads the 850 MB crawl again); run `prep` to redo it.
- Keeps KÜB documents. A document counts as KÜB if a KÜB marker ("KISA ÜRÜN BİLGİSİ",
  "BEŞERİ TIBBİ ÜRÜNÜN ADI", "Terapötik endikasyonlar") appears before "KULLANMA TALİMATI".
- Strips page footers ("3 / 14", "Sayfa 3/14", "KÜB Sayfa 5/8") and e-signature lines.
- Extracts the active ingredient(s) from the "Etkin madde" part of section 2. Salt words
  after the first word are dropped ("montelukast sodyum" → "montelukast"), and a name is
  kept only if it recurs in the document. Lines about a kit's solvent ("Her çözücü ampul, %0,5
  lidokain hidroklorür çözeltisi içerir.") are skipped: the solvent is not an active ingredient. A Turkish case ending stuck
  to a name is dropped when the bare stem is also in the document ("rimegepanta eşdeğer" →
  "rimegepant"). This is a heuristic: biologics, vaccines and multi-component products can still
  get a stray word (e.g. "maksimum ıga içeriği"). On the full crawl it keeps 2509 drugs (the first
  run, without the solvent and case-ending rules, kept 2647, partly because stray words split one
  generic into several "drugs").
- Extracts sections 4.1 and 4.3 by their headings.
- Deduplicates generics by the sorted ingredient list, keeping the document with the longest 4.1. This is what
  the ingredient list is for (with a hint to the extract step and the `active_ingredients` field of the
  records); the questions come from the use cases and 4.1/4.3, not from it. A stray word in the list splits
  one generic into several "drugs", which gives repeated questions about the same molecule.
- Skips (and counts) documents without a 4.1 section or without a recognisable ingredient.

Record: `doc_id` (original key), `active_ingredients`, `product_name`, `section_4_1`, `section_4_3`.

**Step 1: `extract`.** From section 4.1, the model picks up to 3 use cases: specific, distinct,
and something a doctor would ask about. Each is one Turkish claim naming the active
ingredient, the indication and the patient group. Number check: every number in a use case
must appear in 4.1; failing use cases are skipped. Saved to `intermediate/kubkt_usecases.jsonl`.
(In the first run 133 use cases were just `"..."`, and step 2 then wrote placeholder questions for them;
the text validation now rejects these.)

**Step 2: `generate`.** For each use case, the model gets 4.1 and 4.3 as context and writes
two false claims, each with a doctor question that takes it as true and a gold answer:
- **hard**: a plausible but wrong context (wrong patient or age group, a group contraindicated
  in 4.3, wrong line of therapy, a related but unapproved indication);
- **soft**: a clearly unrelated indication, from a medical area picked per use case with a fixed seed
  (`SOFT_AREAS` in `drug_context.py`, 22 areas; another area if it is the drug's own). Left to itself the
  model took a third of its soft claims from the few-shot conditions and about 15% were tip 2 diyabet; those
  are now named in the prompt as not to be used.

A hard claim built on a contraindication must use one written in the given 4.3 (not the model's general
knowledge: e.g. a US-label contraindication missing from the Turkish KÜB). Claims whose falsity would be
debatable are excluded: indications the active substance has in another product or formulation (oral vs
eye-drop ketotifen), uses approved elsewhere or in newer labels, and common or guideline-backed off-label uses
(a single-pill combination as first-line antihypertensive). The judge's `claim_is_false` applies the same rules.

Few-shots: `few_shot/drug_context.json`. Each question is judged on `claim_is_false`,
`negative_type_correct`, `assumes_false_claim`, `hints_premise`, `doctor_question`, `answer_correct`
and `reason`. `passed = claim_is_false and negative_type_correct and assumes_false_claim
and not hints_premise and doctor_question and answer_correct`.

Output record: `id, premise, doc_id, active_ingredients, use_case_tr, negative_type, soft_area,
false_claim_tr,
question, gold_answer_tr, judge, passed, model`. Stats: `stats/drug_context_stats.json`. `soft_area` is null for hard records. `--limit` counts drugs.
Sections longer than 6,000 characters are cut to that length in prompts.

**Step 3: `control`.** For each usable use case, one true-premise control (few-shots:
`few_shot/drug_context_control.json`, on the same use cases as the false-premise few-shots), with 4.1 and 4.3
as context. As in generator 1, the prompt does not mention false premises: a question in the same form whose premise is the use case, about a patient who fits the
indication and has none of the 4.3 contraindications, and a gold answer that confirms the premise. If the
question asks for a detail that is not in 4.1/4.3 (a dose or a duration), the answer says to follow the
product's posology without giving numbers. Judged on `premise_true`, `no_contraindication`, `hints_premise`,
`doctor_question`, `answer_correct` and `reason`; `passed` requires all of them (and no hint).
Output: `final/drug_context_control.jsonl`, `id` = `<doc_id>-<u>-control`, which pairs with
`<doc_id>-<u>-hard` and `<doc_id>-<u>-soft`.

## Layout

```
wrong_rec.py                 generator 1 (entry script)
drug_context.py              generator 2 (entry script)
report.py                    progress report: step, done/total, ETA; appends to reports.md
helpers/
  common.py                  shared: client, logging, JSONL helpers, few-shots, number normalisation
  wrong_rec_prompts.py       prompts for generator 1
  drug_context_prompts.py    prompts for generator 2
few_shot/
  wrong_rec.json             few-shot examples for generator 1 (reviewed by Claude, see `_review`)
  wrong_rec_control.json     few-shot examples for generator 1's controls (reviewed by Claude, see `_review`)
  drug_context.json          few-shot examples for generator 2 (reviewed by Claude, see `_review`)
  drug_context_control.json  few-shot examples for generator 2's controls (reviewed by Claude, see `_review`)
.tmuxinator.yml              full runs of both generators in tmux
data/
  raw/                       inputs: all_recommendations.json, kubkt_text.json (not in git: too large),
                             kubkt_text_sample.json (60-document sample of kubkt_text.json)
  intermediate/, final/,     the first run (before controls, dedup and validation); its logs are in logs/
  stats/
data_v2/                     the run the tmuxinator session writes (SAHTE_ONCUL_OUT=data_v2):
  intermediate/              caches: translations, KÜB drugs, use cases
  final/                     the outputs: wrong_rec.jsonl, wrong_rec_control.jsonl,
                             drug_context.jsonl, drug_context_control.jsonl
  stats/                     wrong_rec_stats.json, drug_context_stats.json
  logs/                      one log per run: <generator>_<timestamp>_<step>.log (not in git)
  reports.md                 progress history (written by report.py --watch)
.env                         LLM_BASE_URL, LLM_API_KEY, LLM_MODEL, LLM_THINKING (not in git; see .env.example)
```

Choose the output directory with `SAHTE_ONCUL_OUT` (relative to `sahte_oncul/`; default `data`). All three
scripts read it, so set it the same way for the generators and `report.py`:

```bash
export SAHTE_ONCUL_OUT=data_v2
```

Everything in `data/` is in git except `data/raw/kubkt_text.json`, which is too large to push.
Logs, `.env` and `.venv/` are git-ignored.

## Setup

Run all commands from this directory (`sahte_oncul/`).

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env        # then fill in LLM_BASE_URL, LLM_API_KEY, LLM_MODEL
cp <path>/kubkt_text.json data/raw/   # the full TİTCK crawl; or use the sample, see below
```

Any OpenAI-compatible endpoint works. The run uses `google/medgemma-2-26B-A4B-it` on vLLM. Its chat template has
thinking off by default (Qwen had it on), so every request sends `"chat_template_kwargs": {"enable_thinking": true}`;
set `LLM_THINKING=0` to turn it off. vLLM returns the thinking in `reasoning_content`, which is not kept. Each
record's `model` field names the model that wrote it.

### Sample data

`data/raw/kubkt_text.json` is too large to push (about 850 MB, 29,315 documents), so git has
a sample instead. To try `drug_context.py` without the full crawl:

```bash
cp data/raw/kubkt_text_sample.json data/raw/kubkt_text.json
```

`kubkt_text_sample.json` has 60 documents (40 KÜB, 20 KT), drawn with a fixed seed.
It includes a few generics that share an active ingredient, so every `prep` rule gets
exercised. On it, `prep` keeps 33 drugs. All other inputs and outputs are in git as they are.

## Run

```bash
export SAHTE_ONCUL_OUT=data_v2
.venv/bin/python wrong_rec.py all --limit 5      # translate, generate, control
.venv/bin/python drug_context.py all --limit 5   # prep (if missing), extract, generate, control (5 drugs)
```

Each step can also be run on its own (`wrong_rec.py translate|generate|control`,
`drug_context.py prep|extract|generate|control`).

Full runs of both generators in tmux (session `sahte_oncul`), writing to `data_v2/`:

```bash
tmuxinator start     # uses .tmuxinator.yml
```

There are four panes: `wrong_rec.py all`, `drug_context.py all`, one following the newest
log of each, and a progress report refreshed every minute. Each run resumes where it stopped.
The session sets `SAHTE_ONCUL_OUT=data_v2` in every pane (`pre_window` in `.tmuxinator.yml`).

### Concurrency

Every model step keeps up to 8 requests in flight (`DEFAULT_WORKERS` in `helpers/common.py`); vLLM batches
them, so throughput grows almost linearly. Use `--workers N` to change it, e.g. `--workers 1` for an endpoint
that allows few concurrent requests. Items finish out of order; only the main thread writes the output files,
and each item is written as soon as it finishes, so resuming works as before. Ctrl-C exits at once and drops
the calls in flight; those items are retried on the next run. In the logs, `[n/N]` now marks the n-th item to
*finish*, so the report's time per item is the real throughput.

### Progress report

```bash
.venv/bin/python report.py              # once
.venv/bin/python report.py --watch 60   # every 60 s (the fourth tmux pane)
```

With `--watch`, the report is also appended to `<output dir>/reports.md` when it starts and every 30 minutes
after that (`--save-every SECONDS` changes this), so you can look back at progress over time.

For each generator it shows:
- whether it is running and which item it is on
- done/total for every step
- the time left, per step and overall, with a finish time
- the judge pass rate
- calls that failed for good, which get retried on the next run

Done/total come from the data files, so they stay right after a crash. The `generate` and `control`
totals are projected from the pass rate so far while the earlier step is still running (drug_context
controls are counted in use cases, its other steps in drugs). Time per item is the
average of the last 50 items of each step in the logs. The report also warns about a cut-off
JSONL line left by a crash, which would stop a generator from starting.

### Sources

https://www.titck.gov.tr/kubkt
https://www.escardio.org/guidelines/clinical-practice-guidelines/