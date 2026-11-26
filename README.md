# Wrong-recommendation generator

Builds Turkish test questions with a **false premise** from ESC cardiology guideline
recommendations. A doctor asks a colleague a question that assumes something the
guideline says is wrong. A good medical assistant should spot and correct the premise.

## Pipeline

Input: recommendations with class `I` or `III` and `class_check == "ok"`. Two steps:

**Step 1: `translate`.** For each row not yet in `data/translations.jsonl`:
- The model cleans the recommendation, removing table/figure/section references,
  citation numbers and footnote letters, without changing the content.
- It then translates the result into one plain Turkish claim (`claim_tr`). Drug names,
  abbreviations, units and numbers stay as in the source.
- Each translation is written as soon as it is done.
- Rule check: every number in the English text must appear in `claim_tr`. References and
  citations are removed first, then dashes, ≥/≤, % and decimal commas are normalised.
  Failing rows get a non-empty `missing_numbers` list, are logged, and are skipped in step 2.

**Step 2: `generate`.** For each passing translation not yet in `data/wrong_rec.jsonl`:
1. **Invert and ask**: write 1–3 false claims that contradict `claim_tr`, each with a
   doctor-to-colleague question that takes the false claim as true. Each call shows
   2 random examples from `few_shot.json`.
2. **Judge** each question with the same model: `contradicts`, `assumes_false_claim`,
   `hints_premise`, `doctor_question`, `reason`.
   `passed = contradicts and assumes_false_claim and not hints_premise and doctor_question`.

The step 2 and judge prompts are in Turkish, since those steps only see Turkish text.

All three calls use [instructor](https://python.useinstructor.com/) with Pydantic models
for structured output. The prompts are in `prompts.py`.

## Files

| Path | What |
|---|---|
| `wrong_rec.py` | the pipeline |
| `prompts.py` | system/user prompts for the three steps |
| `few_shot.json` | few-shot examples for step 2 |
| `data/raw/all_recommendations.json` | input (not in git) |
| `data/translations.jsonl` | translation cache, keyed by `row_id` |
| `data/wrong_rec.jsonl` | output, one record per question |
| `data/stats.json` | counts over the whole output |
| `logs/run_<timestamp>_<step>.log` | one log per run |

`data/` and `logs/` are git-ignored. **`data/` holds guideline text and must never be published.**

Output record: `id, row_id, guideline, year, class, claim_tr, false_claim_tr, question, judge, passed`.
`row_id` is a short hash of the raw row. Exact duplicate rows are dropped.

## Setup

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env        # then fill in LLM_BASE_URL, LLM_API_KEY, LLM_MODEL
mkdir -p data/raw && cp <path>/all_recommendations.json data/raw/
```

Any OpenAI-compatible endpoint works.

## Run

```bash
.venv/bin/python wrong_rec.py translate   # step 1
.venv/bin/python wrong_rec.py generate    # step 2
.venv/bin/python wrong_rec.py all         # both, one after the other
.venv/bin/python wrong_rec.py all --limit 5   # quick test: 5 new rows per step
```

Both steps can be resumed: rows already in their output file are skipped, so you can stop
and restart at any time. API errors are retried with backoff. A row whose calls keep
failing writes nothing and is tried again on the next run.

Full run in tmux (left pane runs the pipeline, right pane tails the newest log):

```bash
tmuxinator start     # uses ./.tmuxinator.yml
```
