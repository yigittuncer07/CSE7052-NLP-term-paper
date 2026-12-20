"""Progress report for both generators: which step each is on, how much is left, and an ETA.

  python report.py              print the report once
  python report.py --watch 60   reprint it every 60 seconds (the tmuxinator session does this);
                                also appends it to reports.md at start and every 30 minutes

Apart from reports.md it is read-only: it counts what is in the data files and times the steps from the logs. No model calls.
Done/total come from the data files, so they stay right across crashes and restarts.
The ETA uses the average time per item over the recent items of each step in the logs.
"""
import argparse
import json
import re
import time
from datetime import datetime, timedelta
from pathlib import Path

import drug_context as dc
import wrong_rec as wr
from helpers.common import LOG_DIR, OUT, ROOT

RECENT_ITEMS = 50        # ETA = average of the last N item times of a step
BAR_WIDTH = 30
REPORTS_PATH = OUT / "reports.md"

LINE_RE = re.compile(r"^(\d\d):(\d\d):(\d\d) (\w+) (.*)$")
PROGRESS_RE = re.compile(r"^\[(\d+)/(\d+)\] ?(.*)$")
STEP_RE = re.compile(r"^(translate|extract|generate|control): ")
LOG_NAME_RE = re.compile(r"^(?P<name>\w+?)_(?P<stamp>\d{8}_\d{6})_\w+\.log$")


# ---------------------------------------------------------------- data files
def read_jsonl(path):
    """Like helpers.common.read_jsonl, but counts broken lines (e.g. after a crash) instead of failing."""
    if not path.exists():
        return [], 0
    records, broken = [], 0
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError:
            broken += 1
    return records, broken


# ---------------------------------------------------------------- logs
def parse_log(path):
    """Item finish times per step, the last item finished, and how many items failed for good, from one log."""
    m = LOG_NAME_RE.match(path.name)
    start = datetime.strptime(m["stamp"], "%Y%m%d_%H%M%S")
    day, prev = start.date(), None
    step, items, last, failures = None, {}, None, 0
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        lm = LINE_RE.match(line)
        if not lm:
            continue
        t = datetime.combine(day, datetime.min.time()).replace(hour=int(lm[1]), minute=int(lm[2]), second=int(lm[3]))
        if prev and t < prev:  # passed midnight
            day += timedelta(days=1)
            t += timedelta(days=1)
        prev = t
        msg = lm[5]
        if sm := STEP_RE.match(msg):
            step = sm[1]
        elif (pm := PROGRESS_RE.match(msg)) and step:
            items.setdefault(step, []).append(t)
            last = {"step": step, "n": int(pm[1]), "of": int(pm[2]), "what": pm[3], "time": t}
        elif "call failed for good" in msg:
            failures += 1
    return {"path": path, "start": start, "items": items, "last": last, "failures": failures, "end": prev}


def log_info(name, old_names=()):
    """Seconds per item for each step (over all logs of a generator), and the newest log."""
    logs = sorted((p for n in (name, *old_names) for p in LOG_DIR.glob(f"{n}_*.log") if LOG_NAME_RE.match(p.name)),
                  key=lambda p: LOG_NAME_RE.match(p.name)["stamp"])
    parsed = [parse_log(p) for p in logs]
    gaps = {}
    for lg in parsed:
        for step, times in lg["items"].items():
            gaps.setdefault(step, []).extend(
                # one log is one run, so a stop/restart never shows up as a gap here
                g for a, b in zip(times, times[1:]) if (g := (b - a).total_seconds()) >= 0)
    per_item = {step: sum(g[-RECENT_ITEMS:]) / len(g[-RECENT_ITEMS:]) for step, g in gaps.items() if g}
    return per_item, (parsed[-1] if parsed else None)


def is_running(script):
    """True if a python process is running the given script (Linux /proc)."""
    for cmdline in Path("/proc").glob("[0-9]*/cmdline"):
        try:
            args = cmdline.read_bytes().split(b"\0")
        except OSError:
            continue
        if any(a.endswith(script.encode()) for a in args) and any(b"python" in a for a in args[:1]):
            return True
    return False


# ---------------------------------------------------------------- formatting
def fmt_duration(seconds):
    if seconds is None:
        return "?"
    seconds = int(seconds)
    d, rem = divmod(seconds, 86400)
    h, rem = divmod(rem, 3600)
    m = rem // 60
    if d:
        return f"{d}d {h}h"
    if h:
        return f"{h}h {m:02d}m"
    return f"{m}m" if m else f"{seconds}s"


def bar(done, total):
    frac = done / total if total else 0
    fill = round(frac * BAR_WIDTH)
    return f"[{'#' * fill}{'.' * (BAR_WIDTH - fill)}] {done:>5}/{total:<5} {frac:6.1%}"


def step_line(label, done, total, per_item, note=""):
    left = max(total - done, 0)
    eta = "done" if left == 0 else f"~{fmt_duration(left * per_item)} left" if per_item else "ETA ? (no timing yet)"
    speed = f"{per_item:.0f}s/item" if per_item else ""
    return f"  {label:<10}{bar(done, total)}  {eta:<18}{speed:>10}{'  ' + note if note else ''}"


# ---------------------------------------------------------------- per generator
def generator_header(name, script, last_log, steps):
    running = is_running(script)
    current = next((s for s, done, total in steps if done < total), None)
    status = "RUNNING" if running else "not running"
    if current is None:
        where = "all steps complete"
    else:
        where = f"current step: {current}"
    lines = [f"{name}  ({status}, {where})"]
    if running and last_log and last_log["last"]:
        item = last_log["last"]
        age = (datetime.now() - item["time"]).total_seconds()
        lines.append(f"  last done {item['step']} [{item['n']}/{item['of']} of this run] {item['what'][:70]}"
                     f"  ({fmt_duration(age)} ago)")
    elif not running and current is not None:
        lines.append("  stopped before finishing; rerun to resume (tmuxinator start)")
    return lines


def output_lines(records, controls):
    lines = []
    for label, rs, what in (("output", records, "false-premise"), ("controls", controls, "true-premise")):
        passed = sum(r["passed"] for r in rs)
        lines.append(f"  {label:<10}{len(rs)} {what} questions, {passed} passed the judge ({passed / len(rs):.0%})"
                     if rs else f"  {label:<10}no {what} questions yet")
    return lines


def report_wrong_rec():
    raw, rows = wr.load_rows()
    translations, bad_t = read_jsonl(wr.TRANSLATIONS_PATH)
    records, bad_r = read_jsonl(wr.OUTPUT_PATH)
    controls, bad_c = read_jsonl(wr.CONTROL_PATH)
    translations = [t for t in translations if t.get("row_id") in rows]
    usable = {t["row_id"] for t in translations if wr.is_usable(t)}
    done_gen = {r["row_id"] for r in records if r.get("row_id") in usable}
    done_ctl = {r["row_id"] for r in controls if r.get("row_id") in usable}
    per_item, last_log = log_info("wrong_rec", old_names=("run",))  # its logs were called run_* at first

    # rows still to translate will add to generate's total at the current number-check pass rate
    pass_rate = len(usable) / len(translations) if translations else 1.0
    gen_total = len(usable) + round((len(rows) - len(translations)) * pass_rate)
    steps = [("translate", len(translations), len(rows)), ("generate", len(done_gen), gen_total),
             ("control", len(done_ctl), gen_total)]

    lines = generator_header("wrong_rec.py", "wrong_rec.py", last_log, steps)
    lines.append(step_line("translate", len(translations), len(rows), per_item.get("translate"),
                           f"{len(translations) - len(usable)} unusable (number check / not self-contained)"))
    lines.append(step_line("generate", len(done_gen), gen_total, per_item.get("generate"),
                           "total projected" if len(translations) < len(rows) else ""))
    lines.append(step_line("control", len(done_ctl), gen_total, per_item.get("control"),
                           "total projected" if len(translations) < len(rows) else ""))
    lines += output_lines(records, controls)
    return (lines, steps, per_item, last_log,
            {wr.TRANSLATIONS_PATH: bad_t, wr.OUTPUT_PATH: bad_r, wr.CONTROL_PATH: bad_c})


def report_drug_context():
    drugs, bad_d = read_jsonl(dc.DRUGS_PATH)
    drug_ids = {d["doc_id"] for d in drugs}
    usecases, bad_u = read_jsonl(dc.USECASES_PATH)
    records, bad_r = read_jsonl(dc.OUTPUT_PATH)
    controls, bad_c = read_jsonl(dc.CONTROL_PATH)
    usecases = [u for u in usecases if u.get("doc_id") in drug_ids]
    usable = {u["doc_id"] for u in usecases if any(not c["missing_numbers"] for c in u["use_cases"])}
    done_gen = {r["doc_id"] for r in records if r.get("doc_id") in usable}
    per_item, last_log = log_info("drug_context")

    usable_rate = len(usable) / len(usecases) if usecases else 1.0
    gen_total = len(usable) + round((len(drugs) - len(usecases)) * usable_rate)
    # controls are counted in use cases, not drugs
    n_usable_cases = sum(not c["missing_numbers"] for u in usecases for c in u["use_cases"])
    ctl_total = n_usable_cases + round((len(drugs) - len(usecases)) * n_usable_cases / len(usecases)) if usecases else 0
    done_ctl = len({r["id"] for r in controls if r.get("doc_id") in usable})
    steps = [("prep", 1 if drugs else 0, 1), ("extract", len(usecases), len(drugs)),
             ("generate", len(done_gen), gen_total), ("control", done_ctl, ctl_total)]

    lines = generator_header("drug_context.py", "drug_context.py", last_log, steps)
    if drugs:
        made = datetime.fromtimestamp(dc.DRUGS_PATH.stat().st_mtime)
        lines.append(f"  prep      done: {len(drugs)} drugs (kubkt_drugs.jsonl from {made:%Y-%m-%d %H:%M})")
    else:
        lines.append("  prep      not done yet (kubkt_drugs.jsonl missing)")
    n_cases = sum(len(u["use_cases"]) for u in usecases)
    n_bad = sum(bool(c["missing_numbers"]) for u in usecases for c in u["use_cases"])
    lines.append(step_line("extract", len(usecases), len(drugs), per_item.get("extract"),
                           f"{n_cases} use cases, {n_bad} failed number check"))
    lines.append(step_line("generate", len(done_gen), gen_total, per_item.get("generate"),
                           "total projected" if len(usecases) < len(drugs) else ""))
    lines.append(step_line("control", done_ctl, ctl_total, per_item.get("control"),
                           "use cases" + (", total projected" if len(usecases) < len(drugs) else "")))
    lines += output_lines(records, controls)
    return (lines, steps, per_item, last_log,
            {dc.DRUGS_PATH: bad_d, dc.USECASES_PATH: bad_u, dc.OUTPUT_PATH: bad_r, dc.CONTROL_PATH: bad_c})


def total_eta(steps, per_item):
    """Sum of the time left over all unfinished steps; None if a step with work left has no timing yet."""
    total = 0
    for step, done, n in steps:
        left = max(n - done, 0)
        if left and step != "prep":
            if step not in per_item:
                return None
            total += left * per_item[step]
    return total


def render():
    out = [f"sahte_oncul progress   {datetime.now():%Y-%m-%d %H:%M:%S}   output: {OUT.relative_to(ROOT) if OUT.is_relative_to(ROOT) else OUT}/", ""]
    warnings = []
    for report in (report_wrong_rec, report_drug_context):
        lines, steps, per_item, last_log, broken = report()
        out += lines
        eta = total_eta(steps, per_item)
        if all(done >= n for _, done, n in steps):
            out.append("  overall   complete")
        else:
            finish = f", around {datetime.now() + timedelta(seconds=eta):%a %d %b %H:%M}" if eta else ""
            out.append(f"  overall   ~{fmt_duration(eta)} left{finish}" if eta is not None else "  overall   ETA ?")
        if last_log and last_log["failures"]:
            out.append(f"  note      {last_log['failures']} calls failed for good in the latest run "
                       f"({last_log['path'].name}); those items are retried on the next run")
        for path, n in broken.items():
            if n:
                warnings.append(f"{path.relative_to(ROOT)}: {n} unreadable line(s), probably cut off by "
                                "a crash; the generator will fail to start until it is removed")
        out.append("")
    if warnings:
        out += ["WARNINGS"] + [f"  {w}" for w in warnings] + [""]
    out.append("Both generators share the endpoint, so the ETA assumes they keep running side by side.")
    return "\n".join(out)


def save(text):
    """Append one report to reports.md as a timestamped section."""
    new = not REPORTS_PATH.exists()
    with REPORTS_PATH.open("a", encoding="utf-8") as f:
        if new:
            f.write("# sahte_oncul progress reports\n\nAppended by `report.py --watch` at start and every "
                    "30 minutes, oldest first.\n")
        f.write(f"\n## {datetime.now():%Y-%m-%d %H:%M}\n\n```\n{text}\n```\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--watch", type=int, metavar="SECONDS", help="reprint the report every SECONDS")
    parser.add_argument("--save-every", type=int, default=1800, metavar="SECONDS",
                        help="with --watch: append the report to reports.md this often (default 1800)")
    args = parser.parse_args()
    if not args.watch:
        print(render())
        return
    last_save = None
    while True:
        text = render()
        if last_save is None or time.monotonic() - last_save >= args.save_every:
            save(text)
            last_save = time.monotonic()
        print("\033[2J\033[H" + text + f"\n\n(refreshes every {args.watch}s, Ctrl-C to stop)", flush=True)
        time.sleep(args.watch)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
