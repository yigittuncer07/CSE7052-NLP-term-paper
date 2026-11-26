"""Generate false-premise doctor questions from ESC guideline recommendations.

Two steps, each resumable:
  python wrong_rec.py translate [--limit N]   clean + translate rows -> data/translations.jsonl
  python wrong_rec.py generate  [--limit N]   false claims + questions + judge -> data/wrong_rec.jsonl
  python wrong_rec.py all       [--limit N]   both steps, one after the other
"""
import argparse
import hashlib
import json
import logging
import os
import random
import re
import time
from datetime import datetime
from pathlib import Path

import instructor
import openai
from dotenv import load_dotenv
from pydantic import BaseModel, Field

import prompts

ROOT = Path(__file__).parent
RAW_PATH = ROOT / "data" / "raw" / "all_recommendations.json"
FEW_SHOT_PATH = ROOT / "few_shot.json"
TRANSLATIONS_PATH = ROOT / "data" / "translations.jsonl"
OUTPUT_PATH = ROOT / "data" / "wrong_rec.jsonl"
STATS_PATH = ROOT / "data" / "stats.json"
LOG_DIR = ROOT / "logs"

API_TRIES = 6  # waits 2, 4, 8, 16, 32 s between attempts
log = logging.getLogger("wrong_rec")


# ---------------------------------------------------------------- output schemas
class Translation(BaseModel):
    claim_tr: str = Field(description="The cleaned recommendation as one plain Turkish claim")


class FalseClaim(BaseModel):
    false_claim_tr: str = Field(description="Doğru iddiayla doğrudan çelişen Türkçe yanlış iddia")
    question: str = Field(description="Yanlış iddiayı doğru kabul eden, doktordan meslektaşına Türkçe soru")


class Inversion(BaseModel):
    false_claims: list[FalseClaim] = Field(min_length=1, max_length=3)


class Judgement(BaseModel):
    contradicts: bool
    assumes_false_claim: bool
    hints_premise: bool
    doctor_question: bool
    reason: str


# ---------------------------------------------------------------- helpers
def read_jsonl(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def append_jsonl(path, record):
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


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


def numbers(text):
    """Set of numbers in a text, after normalising dashes, ≥/≤, % and decimal commas."""
    text = re.sub(r"[–—−‐]", "-", text)
    text = text.replace("≥", ">=").replace("≤", "<=").replace("%", " % ")
    text = re.sub(r"(\d),(\d)", r"\1.\2", text)  # 1,4 -> 1.4
    return set(re.findall(r"\d+(?:\.\d+)?", text))


def missing_numbers(recommendation, claim_tr):
    """Numbers of the (reference-free) English recommendation that are not in the Turkish claim."""
    return sorted(numbers(strip_refs(recommendation)) - numbers(claim_tr))


def setup_logging(step):
    LOG_DIR.mkdir(exist_ok=True)
    path = LOG_DIR / f"run_{datetime.now():%Y%m%d_%H%M%S}_{step}.log"
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s", "%H:%M:%S")
    for handler in (logging.FileHandler(path, encoding="utf-8"), logging.StreamHandler()):
        handler.setFormatter(fmt)
        log.addHandler(handler)
    log.setLevel(logging.INFO)
    for noisy in ("httpx", "openai", "instructor"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    return path


# ---------------------------------------------------------------- LLM calls
def make_client():
    load_dotenv(ROOT / ".env")
    for key in ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL"):
        if not os.environ.get(key):
            raise SystemExit(f"{key} is not set (see .env.example)")
    raw = openai.OpenAI(base_url=os.environ["LLM_BASE_URL"], api_key=os.environ["LLM_API_KEY"],
                        max_retries=0, timeout=180)
    return instructor.from_openai(raw)


def ask(client, response_model, system, user, temperature):
    """One structured call; retries API/parse errors with exponential backoff. Returns None if all tries fail."""
    for attempt in range(API_TRIES):
        try:
            return client.chat.completions.create(
                model=os.environ["LLM_MODEL"], response_model=response_model, temperature=temperature,
                max_retries=1,  # instructor re-asks once if the output does not fit the schema
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
        except Exception as e:
            if attempt == API_TRIES - 1:
                log.error("  call failed for good: %s: %s", type(e).__name__, str(e)[:200])
                return None
            wait = 2 ** (attempt + 1)
            log.warning("  call failed (%s: %s), retry in %ss", type(e).__name__, str(e)[:120], wait)
            time.sleep(wait)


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
    user = prompts.JUDGE_USER.format(claim_tr=claim_tr, false_claim_tr=fc.false_claim_tr, question=fc.question)
    return ask(client, Judgement, prompts.JUDGE_SYSTEM, user, temperature=0.0)


def passed(j):
    return j.contradicts and j.assumes_false_claim and not j.hints_premise and j.doctor_question


# ---------------------------------------------------------------- step 1: translate
def run_translate(client, rows, limit):
    done = {t["row_id"] for t in read_jsonl(TRANSLATIONS_PATH)}
    todo = [rid for rid in rows if rid not in done][:limit]
    log.info("translate: %d rows after filter, %d already translated, %d to do", len(rows), len(done), len(todo))
    for n, rid in enumerate(todo, 1):
        row = rows[rid]
        log.info("[%d/%d] %s: %s", n, len(todo), rid, row["recommendation"])
        claim_tr = translate(client, row)
        if claim_tr is None:
            continue  # not written, so it is retried on the next run
        missing = missing_numbers(row["recommendation"], claim_tr)
        append_jsonl(TRANSLATIONS_PATH, {"row_id": rid, "claim_tr": claim_tr, "missing_numbers": missing})
        log.info("  -> %s", claim_tr)
        if missing:
            log.info("  number check FAILED, missing %s: row will be skipped", missing)


# ---------------------------------------------------------------- step 2: generate + judge
def generate_row(client, rid, row, claim_tr, few_shots):
    """False claims + questions + judgements for one row, or None if any call failed."""
    examples = random.Random(rid).sample(few_shots, 2)  # seeded per row, so reruns pick the same examples
    false_claims = invert(client, claim_tr, examples)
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
            "question": fc.question, "judge": j.model_dump(), "passed": passed(j)})
    return records


def run_generate(client, rows, limit):
    few_shots = json.loads(FEW_SHOT_PATH.read_text(encoding="utf-8"))["examples"]
    translations = [t for t in read_jsonl(TRANSLATIONS_PATH) if t["row_id"] in rows]
    usable = [t for t in translations if not t["missing_numbers"]]
    done = {r["row_id"] for r in read_jsonl(OUTPUT_PATH)}
    todo = [t for t in usable if t["row_id"] not in done][:limit]
    log.info("generate: %d translations, %d pass the number check, %d already done, %d to do",
             len(translations), len(usable), len(done), len(todo))
    for n, t in enumerate(todo, 1):
        rid, row = t["row_id"], rows[t["row_id"]]
        log.info("[%d/%d] %s %s: %s", n, len(todo), rid, row["class"], t["claim_tr"])
        records = generate_row(client, rid, row, t["claim_tr"], few_shots)
        if records is None:
            continue  # nothing written, so the whole row is retried on the next run
        for rec in records:
            append_jsonl(OUTPUT_PATH, rec)
            log.info("  %s | %s | %s | %s", "PASS" if rec["passed"] else "fail",
                     rec["false_claim_tr"], rec["question"], rec["judge"]["reason"])


# ---------------------------------------------------------------- stats + main
def write_stats(raw, rows):
    """Stats over everything in the output files, so they stay correct across resumed runs."""
    translations = [t for t in read_jsonl(TRANSLATIONS_PATH) if t["row_id"] in rows]
    records = read_jsonl(OUTPUT_PATH)
    judged = [r["judge"] for r in records]
    stats = {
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
        },
        "passed": sum(r["passed"] for r in records),
    }
    STATS_PATH.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("step", choices=["translate", "generate", "all"])
    parser.add_argument("--limit", type=int, help="process at most N new rows")
    args = parser.parse_args()

    log_path = setup_logging(args.step)
    client = make_client()
    raw, rows = load_rows()
    log.info("log: %s | model: %s", log_path, os.environ["LLM_MODEL"])
    if args.step in ("translate", "all"):
        run_translate(client, rows, args.limit)
    if args.step in ("generate", "all"):
        run_generate(client, rows, args.limit)
    stats = write_stats(raw, rows)
    log.info("stats: %s", json.dumps(stats))


if __name__ == "__main__":
    main()
