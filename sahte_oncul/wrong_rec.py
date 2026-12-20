"""Generate false-premise doctor questions from ESC guideline recommendations.

Two steps, each resumable:
  python wrong_rec.py translate [--limit N]   clean + translate rows -> data/intermediate/translations.jsonl
  python wrong_rec.py generate  [--limit N]   false claims + questions + judge -> data/final/wrong_rec.jsonl
  python wrong_rec.py all       [--limit N]   both steps, one after the other
"""
import argparse
import hashlib
import json
import re

from pydantic import BaseModel, Field

from helpers import wrong_rec_prompts as prompts
from helpers.common import (DATA, DEFAULT_WORKERS, FEW_SHOT_DIR, append_jsonl, ask, load_few_shots, log, make_client,
                            numbers, pick_few_shots, read_jsonl, run_parallel, setup_logging, update_json)

RAW_PATH = DATA / "raw" / "all_recommendations.json"
TRANSLATIONS_PATH = DATA / "intermediate" / "translations.jsonl"
OUTPUT_PATH = DATA / "final" / "wrong_rec.jsonl"
STATS_PATH = DATA / "stats" / "wrong_rec_stats.json"
FEW_SHOT_PATH = FEW_SHOT_DIR / "wrong_rec.json"


# ---------------------------------------------------------------- output schemas
class Translation(BaseModel):
    claim_tr: str = Field(description="The cleaned recommendation as one plain Turkish claim")


class FalseClaim(BaseModel):
    false_claim_tr: str = Field(description="Doğru iddiayla doğrudan çelişen Türkçe yanlış iddia")
    question: str = Field(description="Yanlış iddiayı doğru kabul eden, doktordan meslektaşına Türkçe soru")
    gold_answer_tr: str = Field(description="Öncülü düzelten ve yalnızca doğru iddiaya dayanan Türkçe doğru cevap")


class Inversion(BaseModel):
    false_claims: list[FalseClaim] = Field(min_length=1, max_length=3)


class Judgement(BaseModel):
    contradicts: bool
    assumes_false_claim: bool
    hints_premise: bool
    doctor_question: bool
    answer_correct: bool
    reason: str


# ---------------------------------------------------------------- input
def row_id(row):
    return hashlib.sha1(json.dumps(row, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]


def load_rows():
    """All raw rows, and the filtered ones (class I/III, class_check ok, exact duplicates dropped)."""
    raw = json.loads(RAW_PATH.read_text(encoding="utf-8"))
    rows = {}
    for r in raw:
        if r["class"] in ("I", "III") and r.get("class_check") == "ok":
            rows.setdefault(row_id(r), r)
    return raw, rows


def strip_refs(text):
    """Remove table/figure/section references and trailing citation numbers (what the translator is told to drop)."""
    text = re.sub(r"\((?:see )?(?:Tables?|Figures?|Box|Supplementary|Sections?)\b[^)]*\)", " ", text, flags=re.I)
    # "risk.e,146,156-158" / "following doses: 277,278" / "prostanoide. e 63–65"
    return re.sub(r"(?<=[.:])\s*[a-z]?\s*,?\s*\d+(?:\s*[-–]\s*\d+)?(?:\s*,\s*\d+(?:\s*[-–]\s*\d+)?)*\s*$", "", text)


def missing_numbers(recommendation, claim_tr):
    """Numbers of the (reference-free) English recommendation that are not in the Turkish claim."""
    return sorted(numbers(strip_refs(recommendation)) - numbers(claim_tr))


# ---------------------------------------------------------------- LLM calls
def translate(client, row):
    user = prompts.TRANSLATE_USER.format(guideline=row["guideline"], recommendation=row["recommendation"])
    result = ask(client, Translation, prompts.TRANSLATE_SYSTEM, user, temperature=0.0)
    return result.claim_tr.strip() if result else None


def invert(client, claim_tr, examples):
    shots = "\n\n".join(
        f"Doğru iddia: {ex['claim_tr']}\nÇıktı: {json.dumps({'false_claims': ex['false_claims']}, ensure_ascii=False)}"
        for ex in examples)
    system = prompts.INVERT_SYSTEM.format(examples=shots)
    result = ask(client, Inversion, system, prompts.INVERT_USER.format(claim_tr=claim_tr), temperature=0.7)
    if not result:
        return None
    unique = {}
    for fc in result.false_claims:  # drop exact repeats
        unique.setdefault(fc.false_claim_tr.strip().lower(), fc)
    return list(unique.values())


def judge(client, claim_tr, fc):
    user = prompts.JUDGE_USER.format(claim_tr=claim_tr, false_claim_tr=fc.false_claim_tr, question=fc.question,
                                     gold_answer_tr=fc.gold_answer_tr)
    return ask(client, Judgement, prompts.JUDGE_SYSTEM, user, temperature=0.0)


def passed(j):
    return (j.contradicts and j.assumes_false_claim and not j.hints_premise and j.doctor_question
            and j.answer_correct)


# ---------------------------------------------------------------- step 1: translate
def run_translate(client, rows, limit, workers):
    done = {t["row_id"] for t in read_jsonl(TRANSLATIONS_PATH)}
    todo = [rid for rid in rows if rid not in done][:limit]
    log.info("translate: %d rows after filter, %d already translated, %d to do, %d at a time",
             len(rows), len(done), len(todo), workers)

    def on_done(n, rid, claim_tr):
        row = rows[rid]
        log.info("[%d/%d] %s: %s", n, len(todo), rid, row["recommendation"])
        if claim_tr is None:
            log.info("  not written: retried on the next run")
            return
        missing = missing_numbers(row["recommendation"], claim_tr)
        append_jsonl(TRANSLATIONS_PATH, {"row_id": rid, "claim_tr": claim_tr, "missing_numbers": missing})
        log.info("  -> %s", claim_tr)
        if missing:
            log.info("  number check FAILED, missing %s: row will be skipped", missing)

    run_parallel(todo, lambda rid: translate(client, rows[rid]), workers, on_done)


# ---------------------------------------------------------------- step 2: generate + judge
def generate_row(client, rid, row, claim_tr, few_shots):
    """False claims + questions + judgements for one row, or None if any call failed."""
    false_claims = invert(client, claim_tr, pick_few_shots(few_shots, rid))
    if false_claims is None:
        return None
    records = []
    for i, fc in enumerate(false_claims):
        j = judge(client, claim_tr, fc)
        if j is None:
            return None
        records.append({
            "id": f"{rid}-{i}", "row_id": rid, "guideline": row["guideline"], "year": row["year"],
            "class": row["class"], "claim_tr": claim_tr, "false_claim_tr": fc.false_claim_tr,
            "question": fc.question, "gold_answer_tr": fc.gold_answer_tr, "judge": j.model_dump(),
            "passed": passed(j)})
    return records


def run_generate(client, rows, limit, workers):
    few_shots = load_few_shots(FEW_SHOT_PATH)
    translations = [t for t in read_jsonl(TRANSLATIONS_PATH) if t["row_id"] in rows]
    usable = [t for t in translations if not t["missing_numbers"]]
    done = {r["row_id"] for r in read_jsonl(OUTPUT_PATH)}
    todo = [t for t in usable if t["row_id"] not in done][:limit]
    log.info("generate: %d translations, %d pass the number check, %d already done, %d to do, %d at a time",
             len(translations), len(usable), len(done), len(todo), workers)

    def on_done(n, t, records):
        rid, row = t["row_id"], rows[t["row_id"]]
        log.info("[%d/%d] %s %s: %s", n, len(todo), rid, row["class"], t["claim_tr"])
        if records is None:
            log.info("  not written: the whole row is retried on the next run")
            return
        for rec in records:
            append_jsonl(OUTPUT_PATH, rec)
            log.info("  %s | %s | %s | %s | %s", "PASS" if rec["passed"] else "fail",
                     rec["false_claim_tr"], rec["question"], rec["gold_answer_tr"], rec["judge"]["reason"])

    run_parallel(todo, lambda t: generate_row(client, t["row_id"], rows[t["row_id"]], t["claim_tr"], few_shots),
                 workers, on_done)


# ---------------------------------------------------------------- stats + main
def write_stats(raw, rows):
    """Stats over everything in the output files, so they stay correct across resumed runs."""
    translations = [t for t in read_jsonl(TRANSLATIONS_PATH) if t["row_id"] in rows]
    records = read_jsonl(OUTPUT_PATH)
    judged = [r["judge"] for r in records]
    return update_json(STATS_PATH, {
        "rows_loaded": len(raw),
        "rows_after_filter": len(rows),
        "translations_done": len(translations),
        "translation_number_check_failures": sum(bool(t["missing_numbers"]) for t in translations),
        "rows_with_questions": len({r["row_id"] for r in records}),
        "false_claims_generated": len(records),
        "judge_failures": {
            "contradicts": sum(not j["contradicts"] for j in judged),
            "assumes_false_claim": sum(not j["assumes_false_claim"] for j in judged),
            "hints_premise": sum(j["hints_premise"] for j in judged),
            "doctor_question": sum(not j["doctor_question"] for j in judged),
            "answer_correct": sum(not j["answer_correct"] for j in judged),
        },
        "passed": sum(r["passed"] for r in records),
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("step", choices=["translate", "generate", "all"])
    parser.add_argument("--limit", type=int, help="process at most N new rows")
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS,
                        help=f"requests in flight at once (default {DEFAULT_WORKERS})")
    args = parser.parse_args()

    setup_logging("wrong_rec", args.step)
    client = make_client()
    raw, rows = load_rows()
    if args.step in ("translate", "all"):
        run_translate(client, rows, args.limit, args.workers)
    if args.step in ("generate", "all"):
        run_generate(client, rows, args.limit, args.workers)
    log.info("stats: %s", json.dumps(write_stats(raw, rows)))


if __name__ == "__main__":
    main()
