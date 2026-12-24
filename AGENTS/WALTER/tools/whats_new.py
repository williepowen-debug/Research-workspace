#!/usr/bin/env python3
"""whats_new.py: one page of what changed, read FIRST at boot (Will, 2026-12-24).

It runs WALTER's existing scans side by side and prints only what is new or needs work.
Read-only: it marks nothing, moves nothing and sends nothing. It clears no boot step; each
line names the step that owns the item. A scan that fails or times out prints UNKNOWN,
never "nothing new".
"""
import concurrent.futures as cf, datetime as dt, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "AGENTS/WALTER"
PY = str(ROOT / ".venv/bin/python") if (ROOT / ".venv/bin/python").exists() else sys.executable
T = "AGENTS/WALTER/tools/"
# name: (command, exit codes that mean the scan completed, which lines to show, boot step)
SCANS = {
    "Health": ([T + "walter_doctor.py"], (0, 1, 2), r"✗ (HIGH|MED)|^\s*(HIGH|MED)\b", "0.5"),
    "News lane": ([T + "intake_scan.py"], (0,), None, "7e"),
    "Company filings": ([T + "filing_watch.py"], (0,), r"^  \d{4}-|NOT COVERED", "7e(i)"),
    "Floods": ([T + "flood_alerts.py"], (0,), r"\| (NEW|UPDATE) \||new or updated", "7j"),
    "Dropzone": ([T + "dropzone_scan.py"], (0,), r"pending|^\s+\S+\.\w+", "7f"),
    "Corrections": (["scripts/corrections_boot_check.py", "WALTER"], (0, 1), r"COR-|OK:|FAIL", "9a"),
}


def run(cmd, timeout=100):
    try:
        p = subprocess.run([PY, *cmd], cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout + p.stderr
    except Exception as e:
        return None, type(e).__name__


def news_lines(out):
    """Health problems, NEW breaches and open review counts; never the suppressed list."""
    keep = [l for l in out.splitlines() if re.match(r"\s+(MED|HIGH|WARN|ERROR|FAIL)\b", l) or "last_run" in l]
    m = re.search(r"\[NEW breaches[^\n]*\n(.*?)(?=\n\[)", out, re.S)
    if not m:
        return keep, False
    keep += ["  new breach:" + l for l in m[1].splitlines() if l.strip() and "(none" not in l]
    keep += [f"  open review: {a} {n}" for a, n in re.findall(r"\[(\w+_REVIEW) — (\d+) open", out) if n != "0"]
    keep += ["  titles waiting: " + l.strip() for l in out.splitlines() if re.match(r"\[news batches scanned", l)]
    return keep, True


def section(name, rc, out):
    cmd, okay, pattern, step = SCANS[name]
    head = f"{name} (step {step})"
    if rc not in okay:
        last = out.strip().splitlines()[-1] if out.strip() else ""
        return [f"{head}: UNKNOWN, scan did not complete (rc {rc}) {last}"[:260]]
    if pattern is None:
        lines, parsed = news_lines(out)
        if not parsed:
            return [f"{head}: UNKNOWN, output not in the expected form"]
    else:
        lines = [l for l in out.splitlines() if re.search(pattern, l)]
        if not out.strip():
            return [f"{head}: UNKNOWN, no output"]
    return [f"{head}:" + ("" if lines else " nothing new")] + ["  " + l.strip()[:230] for l in lines[:25]] + (
        [f"  ... {len(lines) - 25} more; run {cmd[0]}"] if len(lines) > 25 else [])


def docket(text, today, days=3):
    """Open rows: overdue where WALTER is the first owner; due within `days` where WALTER is named at all."""
    out, end = [], (dt.date.fromisoformat(today) + dt.timedelta(days=days)).isoformat()
    for n, line in enumerate(text.splitlines(), 1):
        c = line.split("\t")
        if len(c) < 4 or not re.fullmatch(r"\d{4}-\d\d-\d\d", c[0]) or "WALTER" not in c[2]:
            continue
        if re.match(r"\W*(RESOLVED|CLOSED|DONE|VOID|RETIRED|SUPERSEDED|WITHDRAWN|TOMBSTONE|DECLINED|OWNER-GRADED|hist)", c[3], re.I) or c[0] > end:
            continue
        if c[0] < today and not re.match(r"\W*WALTER", c[2]):
            continue                                          # overdue at another desk: that desk's row
        out.append(f"  {'OVERDUE' if c[0] < today else 'due'} {c[0]} DOCKET {n}: {c[1][:170]}")
    return out


def files():
    out = [f"  inbox: {p.name}" for p in sorted((W / "inbox").glob("*.md"))]
    out += [f"  DEWEY: {p.name}" for p in sorted((W / "inbox/DEWEY").glob("*.md"))]
    return out


def main():
    now = dt.datetime.now(dt.timezone.utc)
    print(f"WHAT CHANGED, {now:%Y-%m-%dT%H:%M:%SZ}. A pointer page: each step below still has to be run.")
    with cf.ThreadPoolExecutor(3) as ex:                      # three at a time: 6 GB laptop
        got = dict(zip(SCANS, ex.map(lambda s: run(SCANS[s][0]), SCANS)))
    bad = 0
    for name, (rc, out) in got.items():
        lines = section(name, rc, out)
        bad += "UNKNOWN" in lines[0]
        print("\n" + "\n".join(lines))
    mail = files()
    print("\nMessages (steps 7d, 7g):" + ("" if mail else " none waiting")); print("\n".join(mail)) if mail else None
    due = docket((ROOT / "PROME/DOCKET.tsv").read_text(), dt.datetime.now().strftime("%Y-%m-%d"))
    print("\nWALTER's dated items, overdue or due in 3 days:" + ("" if due else " none")); print("\n".join(due)) if due else None
    text = (W / "LAST_COMPLETION.md").read_text()
    print("\nLast covered through:")
    for l in re.findall(r"^(?:Calendar|Gmail) coverage cutoff: \S+", text, re.M):
        print("  " + l)
    print("\nNOT on this page: prices and threshold lines (6c), scheduled releases (7i), email (7k), X bookmarks (7h).")
    if bad:
        print(f"{bad} scan(s) UNKNOWN: run them by hand.")
    return 2 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
