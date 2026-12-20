"""Shared helpers for the generators: files, logging, LLM client, few-shots, number check."""
import json
import logging
import os
import random
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path
from typing import Annotated

import instructor
import openai
from dotenv import load_dotenv
from pydantic import AfterValidator

ROOT = Path(__file__).parent.parent
RAW = ROOT / "data" / "raw"  # inputs, shared by every run
# Where a run writes intermediate/, final/, stats/ and logs/. Set SAHTE_ONCUL_OUT (relative to sahte_oncul/) to keep a
# run apart from earlier ones, e.g. SAHTE_ONCUL_OUT=data_v2. The default, data/, is the first run (its logs are in logs/).
OUT = ROOT / os.environ.get("SAHTE_ONCUL_OUT", "data")
FEW_SHOT_DIR = ROOT / "few_shot"
LOG_DIR = ROOT / "logs" if OUT == ROOT / "data" else OUT / "logs"

# Requests in flight per generator. vLLM batches them, so throughput grows almost linearly at this size;
# one request used ~3.5% of the KV cache, so 8 leaves plenty of room. Lower it with --workers for an
# endpoint with a concurrency limit.
DEFAULT_WORKERS = 8

log = logging.getLogger("pipeline")


# ---------------------------------------------------------------- files
def read_jsonl(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def append_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def update_json(path, values):
    """Merge values into a JSON file (so each step can add its own counts to one stats file)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    data.update(values)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return data


def load_few_shots(path):
    return json.loads(path.read_text(encoding="utf-8"))["examples"]


def pick_few_shots(examples, seed, k=2):
    """k examples, seeded by the item id so a rerun picks the same ones."""
    return random.Random(seed).sample(examples, k)


# ---------------------------------------------------------------- text fields of model output
def _real_text(value):
    """Reject empty or placeholder output: the model sometimes fills every field with '...'."""
    value = value.strip()
    if len(re.findall(r"[^\W\d_]{2,}", value)) < 2:  # "QFR önerilmez." is a real claim
        raise ValueError("Boş ya da yer tutucu metin (ör. '...'). Gerçek, eksiksiz bir Türkçe metin yaz.")
    return value


def _no_ellipsis(value):
    if re.search(r"\.\.\.|…", value):
        raise ValueError("Metin '...' içeriyor. Üç nokta ya da yer tutucu kullanmadan eksiksiz metin yaz.")
    return value


# A field that fails these is sent back to the model once with the error (see ask), then the item is retried next run.
Text = Annotated[str, AfterValidator(_real_text)]                              # at least 2 words
Written = Annotated[str, AfterValidator(_real_text), AfterValidator(_no_ellipsis)]  # ... and no '...' left in it


def model_name():
    """The model that writes the records; stored in every record and in the stats."""
    return os.environ.get("LLM_MODEL", "")


# ---------------------------------------------------------------- number check
def numbers(text):
    """Set of numbers in a text, after normalising dashes, ≥/≤, % and decimal commas."""
    text = re.sub(r"[–—−‐]", "-", text)
    text = text.replace("≥", ">=").replace("≤", "<=").replace("%", " % ")
    text = re.sub(r"(\d),(\d)", r"\1.\2", text)  # 1,4 -> 1.4
    return set(re.findall(r"\d+(?:\.\d+)?", text))


# ---------------------------------------------------------------- concurrency
def run_parallel(items, work, workers, on_done):
    """Run work(item) on up to `workers` threads. on_done(n, item, result) runs in the calling thread as each
    item finishes (n counts finished items), so only one thread ever writes the output files."""
    pool = ThreadPoolExecutor(max_workers=workers)
    futures = {pool.submit(work, item): item for item in items}
    try:
        for n, future in enumerate(as_completed(futures), 1):
            on_done(n, futures[future], future.result())
    except KeyboardInterrupt:
        # Nothing is half-written (workers never write), so drop the calls in flight and exit now
        # instead of waiting for them; those items are retried on the next run.
        log.info("interrupted: unfinished items are retried on the next run")
        logging.shutdown()
        os._exit(130)
    finally:
        pool.shutdown(wait=False, cancel_futures=True)


# ---------------------------------------------------------------- logging
def setup_logging(name, step):
    """Log to the console and to logs/<name>_<timestamp>_<step>.log."""
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    path = LOG_DIR / f"{name}_{datetime.now():%Y%m%d_%H%M%S}_{step}.log"
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s", "%H:%M:%S")
    for handler in (logging.FileHandler(path, encoding="utf-8"), logging.StreamHandler()):
        handler.setFormatter(fmt)
        log.addHandler(handler)
    log.setLevel(logging.INFO)
    for noisy in ("httpx", "openai", "instructor"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    log.info("log: %s", path)
    return path


# ---------------------------------------------------------------- LLM
def make_client():
    """instructor client for the OpenAI-compatible endpoint in .env. The key is never logged."""
    load_dotenv(ROOT / ".env")
    for key in ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL"):
        if not os.environ.get(key):
            raise SystemExit(f"{key} is not set (see .env.example)")
    raw = openai.OpenAI(base_url=os.environ["LLM_BASE_URL"], api_key=os.environ["LLM_API_KEY"],
                        max_retries=0, timeout=1800)  # reasoning model: long thinking, don't cut it off
    log.info("model: %s, thinking %s", os.environ["LLM_MODEL"], "on" if thinking() else "off")
    return instructor.from_openai(raw)


def thinking():
    """Whether to ask the model to think before answering (LLM_THINKING, on unless set to 0). MedGemma's chat
    template has thinking off unless the request sets enable_thinking; vLLM returns the thinking in
    reasoning_content, which is not used."""
    return os.environ.get("LLM_THINKING", "1") != "0"


def ask(client, response_model, system, user, temperature):
    """One structured call, tried once. Returns None if it fails; the caller writes nothing, so the item
    is tried again on the next run."""
    try:
        return client.chat.completions.create(
            model=os.environ["LLM_MODEL"], response_model=response_model, temperature=temperature,
            max_retries=1,  # one re-ask if the reply fails the schema or a validator; network errors are not retried
            extra_body={"chat_template_kwargs": {"enable_thinking": thinking()}},
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
    except Exception as e:
        log.error("  call failed for good: %s: %s", type(e).__name__, str(e)[:200])
        return None
