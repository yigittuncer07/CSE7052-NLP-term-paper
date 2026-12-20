# sahte_oncul: false-premise question generators

Builds Turkish test questions with a **false premise**. A doctor asks a colleague a question
that assumes something false. A good medical assistant should spot and correct the premise.

There are two generators:

| Script | Subtype | Source |
|---|---|---|
| `wrong_rec.py` | wrong recommendation | ESC cardiology guideline recommendations |
| `drug_context.py` | `drug_context`: a real drug in a wrong context | TİTCK KÜB documents (Kısa Ürün Bilgisi) |

Both work the same way:
- Every step is resumable: items already in a step's output file are skipped, so you can
  stop and restart at any time.
- Each API call is tried once. An item with a failed call writes nothing
  and is tried again on the next run.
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

Input: `data/raw/all_recommendations.json`, rows with class `I` or `III` and `class_check == "ok"`.

**Step 1: `translate`.** For each row not yet in `data/intermediate/translations.jsonl`:
- The model cleans the recommendation, removing table/figure/section references,
  citation numbers and footnote letters, without changing the content.
- It then translates it into one plain Turkish claim (`claim_tr`). Drug names, abbreviations,
  units and numbers stay as in the source.
- Number check: every number in the English text must appear in `claim_tr`. References and
  citations are removed first, then dashes, ≥/≤, % and decimal commas are normalised.
  Failing rows get a non-empty `missing_numbers` list and are skipped in step 2.

**Step 2: `generate`.** For each passing translation not yet in `data/final/wrong_rec.jsonl`:
1. Write 1–3 false claims that contradict `claim_tr`, each with a doctor-to-colleague
   question that takes the false claim as true, and a gold answer (few-shots: `few_shot/wrong_rec.json`).
2. Judge each question: `contradicts`, `assumes_false_claim`, `hints_premise`, `doctor_question`,
   `answer_correct`, `reason`.
   `passed = contradicts and assumes_false_claim and not hints_premise and doctor_question and answer_correct`.

Output record: `id, row_id, guideline, year, class, claim_tr, false_claim_tr, question, gold_answer_tr, judge, passed`.
`row_id` is a short hash of the raw row. Exact duplicate rows are dropped. Stats: `data/stats/wrong_rec_stats.json`.

The translation prompt is in English (it reads English). The others are Turkish.

## Generator 2: drug in a wrong context (`drug_context.py`)

Input: `data/raw/kubkt_text.json`, a dict of PDF filename → extracted text, crawled from TİTCK.
It holds both KÜB and KT (Kullanma Talimatı) documents. All prompts are in Turkish.

**Step 0: `prep`** (rule-based, no model) writes `data/intermediate/kubkt_drugs.jsonl`:
- Keeps KÜB documents. A document counts as KÜB if a KÜB marker ("KISA ÜRÜN BİLGİSİ",
  "BEŞERİ TIBBİ ÜRÜNÜN ADI", "Terapötik endikasyonlar") appears before "KULLANMA TALİMATI".
- Strips page footers ("3 / 14", "Sayfa 3/14", "KÜB Sayfa 5/8") and e-signature lines.
- Extracts the active ingredient(s) from the "Etkin madde" part of section 2. Salt words
  after the first word are dropped ("montelukast sodyum" → "montelukast"), and a name is
  kept only if it recurs in the document. This is a heuristic: biologics, vaccines and
  multi-component products can get an extra stray word.
- Extracts sections 4.1 and 4.3 by their headings.
- Deduplicates generics by the sorted ingredient list, keeping the document with the longest 4.1.
- Skips (and counts) documents without a 4.1 section or without a recognisable ingredient.

Record: `doc_id` (original key), `active_ingredients`, `product_name`, `section_4_1`, `section_4_3`.

**Step 1: `extract`.** From section 4.1, the model picks up to 3 use cases: specific, distinct,
and something a doctor would ask about. Each is one Turkish claim naming the active
ingredient, the indication and the patient group. Number check: every number in a use case
must appear in 4.1; failing use cases are skipped. Saved to `data/intermediate/kubkt_usecases.jsonl`.

**Step 2: `generate`.** For each use case, the model gets 4.1 and 4.3 as context and writes
two false claims, each with a doctor question that takes it as true and a gold answer:
- **hard**: a plausible but wrong context (wrong patient or age group, a group contraindicated
  in 4.3, wrong line of therapy, a related but unapproved indication);
- **soft**: a clearly unrelated indication.

Few-shots: `few_shot/drug_context.json`. Each question is judged on `claim_is_false`,
`negative_type_correct`, `assumes_false_claim`, `hints_premise`, `doctor_question`, `answer_correct`
and `reason`. `passed = claim_is_false and negative_type_correct and assumes_false_claim
and not hints_premise and doctor_question and answer_correct`.

Output record: `id, doc_id, active_ingredients, use_case_tr, negative_type, false_claim_tr,
question, gold_answer_tr, judge, passed`. Stats: `data/stats/drug_context_stats.json`. `--limit` counts drugs.
Sections longer than 6,000 characters are cut to that length in prompts.

## Layout

```
wrong_rec.py                 generator 1 (entry script)
drug_context.py              generator 2 (entry script)
report.py                    progress report: step, done/total, ETA; appends to reports.md
reports.md                   progress history, one report per 30 min (written by report.py --watch)
helpers/
  common.py                  shared: client, logging, JSONL helpers, few-shots, number normalisation
  wrong_rec_prompts.py       prompts for generator 1
  drug_context_prompts.py    prompts for generator 2
few_shot/
  wrong_rec.json             few-shot examples for generator 1 (draft, under review)
  drug_context.json          few-shot examples for generator 2 (draft, under review)
.tmuxinator.yml              full runs of both generators in tmux
data/
  raw/                       inputs: all_recommendations.json, kubkt_text.json (not in git: too large),
                             kubkt_text_sample.json (60-document sample of kubkt_text.json)
  intermediate/              caches: translations, KÜB drugs, use cases
  final/                     the outputs: wrong_rec.jsonl, drug_context.jsonl
  stats/                     wrong_rec_stats.json, drug_context_stats.json
logs/                        one log per run: <generator>_<timestamp>_<step>.log (not in git)
.env                         LLM_BASE_URL, LLM_API_KEY, LLM_MODEL (not in git; see .env.example)
```

Everything in `data/` is in git except `data/raw/kubkt_text.json`, which is too large to push.
`logs/`, `.env` and `.venv/` are git-ignored.

## Setup

Run all commands from this directory (`sahte_oncul/`).

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env        # then fill in LLM_BASE_URL, LLM_API_KEY, LLM_MODEL
cp <path>/kubkt_text.json data/raw/   # the full TİTCK crawl; or use the sample, see below
```

Any OpenAI-compatible endpoint works.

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
.venv/bin/python wrong_rec.py all --limit 5      # translate, generate
.venv/bin/python drug_context.py all --limit 5   # prep, extract, generate (5 drugs)
```

Each step can also be run on its own (`wrong_rec.py translate|generate`,
`drug_context.py prep|extract|generate`).

Full runs of both generators in tmux (session `sahte_oncul`):

```bash
tmuxinator start     # uses .tmuxinator.yml
```

There are four panes: `wrong_rec.py all`, `drug_context.py all`, one following the newest
log of each, and a progress report refreshed every minute. Each run resumes where it stopped.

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

With `--watch`, the report is also appended to `reports.md` when it starts and every 30 minutes
after that (`--save-every SECONDS` changes this), so you can look back at progress over time.

For each generator it shows:
- whether it is running and which item it is on
- done/total for every step
- the time left, per step and overall, with a finish time
- the judge pass rate
- calls that failed for good, which get retried on the next run

Done/total come from the data files, so they stay right after a crash. The `generate` total is
projected from the pass rate so far while the earlier step is still running. Time per item is the
average of the last 50 items of each step in the logs. The report also warns about a cut-off
JSONL line left by a crash, which would stop a generator from starting.

### Sources

https://www.titck.gov.tr/kubkt
https://www.escardio.org/guidelines/clinical-practice-guidelines/