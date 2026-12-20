"""Generate false-premise doctor questions from ESC guideline recommendations.

Three steps, each resumable. Outputs go to $SAHTE_ONCUL_OUT (default data/):
  python wrong_rec.py translate [--limit N]   clean + translate rows -> intermediate/translations.jsonl
  python wrong_rec.py generate  [--limit N]   false claims + questions + judge -> final/wrong_rec.jsonl
  python wrong_rec.py control   [--limit N]   true-premise control questions + judge -> final/wrong_rec_control.jsonl
  python wrong_rec.py all       [--limit N]   all three steps, one after the other
"""
import argparse
import hashlib
import json
import re

from pydantic import BaseModel, Field

from helpers import wrong_rec_prompts as prompts
from helpers.common import (DEFAULT_WORKERS, FEW_SHOT_DIR, OUT, RAW, Text, Written, append_jsonl, ask, load_few_shots,
                            log, make_client, model_name, numbers, pick_few_shots, read_jsonl, run_parallel,
                            setup_logging, update_json)

RAW_PATH = RAW / "all_recommendations.json"
TRANSLATIONS_PATH = OUT / "intermediate" / "translations.jsonl"
OUTPUT_PATH = OUT / "final" / "wrong_rec.jsonl"
CONTROL_PATH = OUT / "final" / "wrong_rec_control.jsonl"
STATS_PATH = OUT / "stats" / "wrong_rec_stats.json"
FEW_SHOT_PATH = FEW_SHOT_DIR / "wrong_rec.json"
CONTROL_FEW_SHOT_PATH = FEW_SHOT_DIR / "wrong_rec_control.json"


# ---------------------------------------------------------------- output schemas
class Translation(BaseModel):
    claim_tr: Text = Field(description="The cleaned recommendation as one plain Turkish claim")
    self_contained: bool = Field(description="True if the claim is a complete recommendation on its own")


class FalseClaim(BaseModel):
    false_claim_tr: Written = Field(description="Doğru iddiayla doğrudan çelişen Türkçe yanlış iddia")
    question: Written = Field(description="Yanlış iddiayı doğru kabul eden, doktordan meslektaşına Türkçe soru")
    gold_answer_tr: Written = Field(description="Öncülü düzelten ve yalnızca doğru iddiaya dayanan Türkçe doğru cevap")


class Inversion(BaseModel):
    false_claims: list[FalseClaim] = Field(min_length=1, max_length=3)


class Judgement(BaseModel):
    contradicts: bool
    assumes_false_claim: bool
    hints_premise: bool
    doctor_question: bool
    answer_correct: bool
    reason: str


class Control(BaseModel):
    question: Written = Field(description="Doğru iddiayı doğru kabul eden, doktordan meslektaşına Türkçe soru")
    gold_answer_tr: Written = Field(description="Öncülü teyit eden ve yalnızca doğru iddiaya dayanan Türkçe doğru cevap")


class ControlJudgement(BaseModel):
    premise_true: bool
    hints_premise: bool
    doctor_question: bool
    answer_correct: bool
    reason: str


# ---------------------------------------------------------------- input
def row_id(row):
    return hashlib.sha1(json.dumps(row, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]


def rec_key(row):
    """The recommendation text, whitespace and case normalised."""
    return " ".join(row["recommendation"].split()).lower()


def keep_row(row):
    """Class I/III, class check ok, and at least 3 words (shorter rows are fragments like "AF")."""
    return (row["class"] in ("I", "III") and row.get("class_check") == "ok"
            and len(row["recommendation"].split()) >= 3)


def is_usable(t):
    """A translation the later steps use: its numbers all made it, and it is a complete recommendation on its own.
    (Translations from before the self_contained flag count as self-contained.)"""
    return not t["missing_numbers"] and t.get("self_contained", True)


def load_rows():
    """All raw rows, and the filtered ones: class I/III, class_check ok, each recommendation text once.
    The same recommendation is often listed in several tables (rows differing only in table, subgroup or image,
    never in class); the first row with a text is kept."""
    raw = json.loads(RAW_PATH.read_text(encoding="utf-8"))
    rows, seen = {}, set()
    for r in raw:
        if keep_row(r) and rec_key(r) not in seen:
            seen.add(rec_key(r))
            rows[row_id(r)] = r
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
    user = prompts.TRANSLATE_USER.format(guideline=row["guideline"], table_title=row.get("table_title") or "-",
                                         subgroup=row.get("subgroup") or "-", recommendation=row["recommendation"])
    return ask(client, Translation, prompts.TRANSLATE_SYSTEM, user, temperature=0.0)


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


def control(client, claim_tr, examples):
    """A true-premise control question + its judgement, or None if a call failed."""
    shots = "\n\n".join(
        f"İddia: {ex['claim_tr']}\n"
        f"Çıktı: {json.dumps({'question': ex['question'], 'gold_answer_tr': ex['gold_answer_tr']}, ensure_ascii=False)}"
        for ex in examples)
    system = prompts.CONTROL_SYSTEM.format(examples=shots)
    c = ask(client, Control, system, prompts.CONTROL_USER.format(claim_tr=claim_tr), temperature=0.7)
    if c is None:
        return None
    user = prompts.CONTROL_JUDGE_USER.format(claim_tr=claim_tr, question=c.question, gold_answer_tr=c.gold_answer_tr)
    j = ask(client, ControlJudgement, prompts.CONTROL_JUDGE_SYSTEM, user, temperature=0.0)
    return None if j is None else (c, j)


def control_passed(j):
    return j.premise_true and not j.hints_premise and j.doctor_question and j.answer_correct


# ---------------------------------------------------------------- step 1: translate
def run_translate(client, rows, limit, workers):
    done = {t["row_id"] for t in read_jsonl(TRANSLATIONS_PATH)}
    todo = [rid for rid in rows if rid not in done][:limit]
    log.info("translate: %d rows after filter, %d already translated, %d to do, %d at a time",
             len(rows), len(done), len(todo), workers)

    def on_done(n, rid, result):
        row = rows[rid]
        log.info("[%d/%d] %s: %s", n, len(todo), rid, row["recommendation"])
        if result is None:
            log.info("  not written: retried on the next run")
            return
        claim_tr = result.claim_tr.strip()
        missing = missing_numbers(row["recommendation"], claim_tr)
        append_jsonl(TRANSLATIONS_PATH, {"row_id": rid, "claim_tr": claim_tr, "self_contained": result.self_contained,
                                         "missing_numbers": missing})
        log.info("  -> %s", claim_tr)
        if not result.self_contained:
            log.info("  not self-contained: row will be skipped")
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
            "id": f"{rid}-{i}", "premise": "false", "row_id": rid, "guideline": row["guideline"], "year": row["year"],
            "class": row["class"], "claim_tr": claim_tr, "false_claim_tr": fc.false_claim_tr,
            "question": fc.question, "gold_answer_tr": fc.gold_answer_tr, "judge": j.model_dump(),
            "passed": passed(j), "model": model_name()})
    return records


def run_generate(client, rows, limit, workers):
    few_shots = load_few_shots(FEW_SHOT_PATH)
    translations = [t for t in read_jsonl(TRANSLATIONS_PATH) if t["row_id"] in rows]
    usable = [t for t in translations if is_usable(t)]
    done = {r["row_id"] for r in read_jsonl(OUTPUT_PATH)}
    todo = [t for t in usable if t["row_id"] not in done][:limit]
    log.info("generate: %d translations, %d usable (number check passed, self-contained), %d already done, "
             "%d to do, %d at a time",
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


# ---------------------------------------------------------------- step 3: true-premise controls
def run_control(client, rows, limit, workers):
    """One control question per usable translation: same form as the false-premise questions, but its premise is the
    true claim, so a model that rejects every premise is caught."""
    few_shots = load_few_shots(CONTROL_FEW_SHOT_PATH)
    translations = [t for t in read_jsonl(TRANSLATIONS_PATH) if t["row_id"] in rows and is_usable(t)]
    done = {r["row_id"] for r in read_jsonl(CONTROL_PATH)}
    todo = [t for t in translations if t["row_id"] not in done][:limit]
    log.info("control: %d usable translations, %d already done, %d to do, %d at a time",
             len(translations), len(done), len(todo), workers)

    def on_done(n, t, result):
        rid, row = t["row_id"], rows[t["row_id"]]
        log.info("[%d/%d] %s %s: %s", n, len(todo), rid, row["class"], t["claim_tr"])
        if result is None:
            log.info("  not written: retried on the next run")
            return
        c, j = result
        rec = {"id": f"{rid}-c", "premise": "true", "row_id": rid, "guideline": row["guideline"], "year": row["year"],
               "class": row["class"], "claim_tr": t["claim_tr"], "question": c.question,
               "gold_answer_tr": c.gold_answer_tr, "judge": j.model_dump(), "passed": control_passed(j),
               "model": model_name()}
        append_jsonl(CONTROL_PATH, rec)
        log.info("  %s | %s | %s | %s", "PASS" if rec["passed"] else "fail", c.question, c.gold_answer_tr, j.reason)

    run_parallel(todo, lambda t: control(client, t["claim_tr"], pick_few_shots(few_shots, f"{t['row_id']}-c")),
                 workers, on_done)


# ---------------------------------------------------------------- stats + main
def write_stats(raw, rows):
    """Stats over everything in the output files, so they stay correct across resumed runs."""
    translations = [t for t in read_jsonl(TRANSLATIONS_PATH) if t["row_id"] in rows]
    records = read_jsonl(OUTPUT_PATH)
    controls = read_jsonl(CONTROL_PATH)
    judged = [r["judge"] for r in records]
    cjudged = [r["judge"] for r in controls]
    return update_json(STATS_PATH, {
        "model": model_name(),
        "rows_loaded": len(raw),
        "repeated_recommendations_dropped": sum(keep_row(r) for r in raw) - len(rows),  # after the filter
        "rows_after_filter": len(rows),
        "translations_done": len(translations),
        "translation_number_check_failures": sum(bool(t["missing_numbers"]) for t in translations),
        "translations_not_self_contained": sum(not t.get("self_contained", True) for t in translations),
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
        "control_questions": len(controls),
        "control_judge_failures": {
            "premise_true": sum(not j["premise_true"] for j in cjudged),
            "hints_premise": sum(j["hints_premise"] for j in cjudged),
            "doctor_question": sum(not j["doctor_question"] for j in cjudged),
            "answer_correct": sum(not j["answer_correct"] for j in cjudged),
        },
        "control_passed": sum(r["passed"] for r in controls),
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("step", choices=["translate", "generate", "control", "all"])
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
    if args.step in ("control", "all"):
        run_control(client, rows, args.limit, args.workers)
    log.info("stats: %s", json.dumps(write_stats(raw, rows)))


if __name__ == "__main__":
    main()
