"""Shared helpers for the generators: files, logging, LLM client, few-shots, number check."""
import json
import logging
import os
import random
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

import instructor
import openai
from dotenv import load_dotenv

ROOT = Path(__file__).parent.parent
DATA = ROOT / "data"
FEW_SHOT_DIR = ROOT / "few_shot"
LOG_DIR = ROOT / "logs"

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
    LOG_DIR.mkdir(exist_ok=True)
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
    log.info("model: %s", os.environ["LLM_MODEL"])
    return instructor.from_openai(raw)


def ask(client, response_model, system, user, temperature):
    """One structured call, tried once. Returns None if it fails; the caller writes nothing, so the item
    is tried again on the next run."""
    try:
        return client.chat.completions.create(
            model=os.environ["LLM_MODEL"], response_model=response_model, temperature=temperature,
            max_retries=1,  # one attempt in total: instructor does not re-ask on a schema error
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
    except Exception as e:
        log.error("  call failed for good: %s: %s", type(e).__name__, str(e)[:200])
        return None
