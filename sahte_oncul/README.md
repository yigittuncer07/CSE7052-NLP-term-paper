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
- API errors are retried with backoff. An item whose calls keep failing writes nothing
  and is tried again on the next run.
- `--limit N` processes at most N new items per step.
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
helpers/
  common.py                  shared: client + retries, logging, JSONL helpers, few-shots, number normalisation
  wrong_rec_prompts.py       prompts for generator 1
  drug_context_prompts.py    prompts for generator 2
few_shot/
  wrong_rec.json             few-shot examples for generator 1 (draft, under review)
  drug_context.json          few-shot examples for generator 2 (draft, under review)
samples/
  kubkt_text_sample.json     60-document sample of the KÜB/KT input, to try drug_context
.tmuxinator.yml              full wrong_rec run in tmux
drug_context.tmuxinator.yml  full drug_context run in tmux
data/                        not in git
  raw/                       inputs: all_recommendations.json, kubkt_text.json
  intermediate/              caches: translations, KÜB drugs, use cases
  final/                     the outputs: wrong_rec.jsonl, drug_context.jsonl
  stats/                     wrong_rec_stats.json, drug_context_stats.json
logs/                        one log per run: <generator>_<timestamp>_<step>.log (not in git)
.env                         LLM_BASE_URL, LLM_API_KEY, LLM_MODEL (not in git; see .env.example)
```

`data/` and `logs/` are git-ignored. **`data/` holds guideline and KÜB text and must never be published.**

## Setup

Run all commands from this directory (`sahte_oncul/`).

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env        # then fill in LLM_BASE_URL, LLM_API_KEY, LLM_MODEL
mkdir -p data/raw && cp <path>/all_recommendations.json <path>/kubkt_text.json data/raw/
```

Any OpenAI-compatible endpoint works.

### Sample data

The full inputs are not in git. `kubkt_text.json` is too large to push (about 850 MB,
29,315 documents), and the ESC recommendations must not be published.

To try `drug_context.py` without the full crawl, use the sample of the TİTCK documents:

```bash
mkdir -p data/raw && cp samples/kubkt_text_sample.json data/raw/kubkt_text.json
```

`samples/kubkt_text_sample.json` has 60 documents (40 KÜB, 20 KT), drawn with a fixed seed.
It includes a few generics that share an active ingredient, so every `prep` rule gets
exercised. On it, `prep` keeps 33 drugs. There is no sample of the ESC data, so
`wrong_rec.py` needs the real `all_recommendations.json`.

## Run

```bash
.venv/bin/python wrong_rec.py all --limit 5      # translate, generate
.venv/bin/python drug_context.py all --limit 5   # prep, extract, generate (5 drugs)
```

Each step can also be run on its own (`wrong_rec.py translate|generate`,
`drug_context.py prep|extract|generate`).

Full runs in tmux (left pane runs the pipeline, right pane tails the newest log):

```bash
tmuxinator start                                   # wrong_rec (.tmuxinator.yml)
tmuxinator start -p drug_context.tmuxinator.yml    # drug_context
```

### Sources

https://www.titck.gov.tr/kubkt
https://www.escardio.org/guidelines/clinical-practice-guidelines/