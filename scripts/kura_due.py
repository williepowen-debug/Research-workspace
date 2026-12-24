#!/usr/bin/env python3
"""Print one line: is a KURA (workbook librarian) run due at a desk? Read-only.

Usage: kura_due.py DESK | kura_due.py --selftest
Reads AGENTS/<DESK>/workbook/KURA_MEMORY.md. AUDIT is due when none is recorded,
or 30+ days after the last one. HARVEST is due 7+ days after the watermark if a
source changed. rc 0 = line printed (due or not); rc 2 = UNKNOWN, which is not
"not due". Owner: DAEDALUS. Brief: AGENTS/DAEDALUS/BLUEPRINTS/KURA.md.
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ["workbook/KB.tsv", "STATUS.md", "thesis", "trade", "docket", "analysis",
           "research", "catchups", "domain", "inbox"]


def count_commits(desk, commit):
    paths = [f"AGENTS/{desk}/{s}" for s in SOURCES]
    out = subprocess.run(["git", "rev-list", "--count", f"{commit}..HEAD", "--", *paths],
                         cwd=ROOT, capture_output=True, text=True, timeout=30, check=True)
    return int(out.stdout.strip())


def due_line(text, today, counter):
    w = re.search(r"^Watermark: (\d{4}-\d{2}-\d{2}) ([0-9a-f]{7,40})\b", text, re.M)
    a = re.search(r"^Last AUDIT: (never|\d{4}-\d{2}-\d{2})\b", text, re.M)
    if not w or not a:
        return 2, "KURA: UNKNOWN, Watermark or Last AUDIT line missing from workbook/KURA_MEMORY.md"
    try:
        since = (today - date.fromisoformat(w[1])).days
        audit = None if a[1] == "never" else (today - date.fromisoformat(a[1])).days
        commits = counter(w[2])
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        return 2, f"KURA: UNKNOWN, {type(exc).__name__}: {exc}"
    if audit is None or audit >= 30:
        state = "AUDIT DUE"
    elif since >= 7 and commits:
        state = "HARVEST DUE"
    else:
        state = "not due"
    return 0, (f"KURA: {state} | {since} days and {commits} source commits since watermark {w[1]} ({w[2]}) | "
               f"last AUDIT {a[1]} | asks waiting are in workbook/KURA_QUEUE.tsv; rule on them before a new run")


def selftest():
    def t(wm, au):
        return f"Watermark: {wm} abcdef1 (x)\nLast AUDIT: {au}\n"

    def broken(_):
        raise subprocess.CalledProcessError(128, "git")
    day = date(2027, 1, 20)
    cases = [
        ("no audit yet", t("2027-01-19", "never"), lambda c: 0, 0, "AUDIT DUE"),
        ("audit at 30 days", t("2027-01-19", "2026-12-21"), lambda c: 0, 0, "AUDIT DUE"),
        ("audit at 29 days", t("2027-01-19", "2026-12-22"), lambda c: 5, 0, "not due"),
        ("harvest at 7 days", t("2027-01-13", "2027-01-10"), lambda c: 1, 0, "HARVEST DUE"),
        ("harvest at 6 days", t("2027-01-14", "2027-01-10"), lambda c: 9, 0, "not due"),
        ("7 days, no commit", t("2027-01-13", "2027-01-10"), lambda c: 0, 0, "not due"),
        ("git fails", t("2027-01-13", "2027-01-10"), broken, 2, "UNKNOWN"),
        ("no watermark", "Last AUDIT: never\n", lambda c: 0, 2, "UNKNOWN"),
        ("impossible date", t("2027-02-31", "never"), lambda c: 0, 2, "UNKNOWN"),
    ]
    bad = 0
    for name, text, counter, rc, want in cases:
        got_rc, line = due_line(text, day, counter)
        ok = got_rc == rc and f"KURA: {want}" in line
        bad += not ok
        print(("ok   " if ok else "FAIL ") + name)
    print(f"[kura_due selftest] {len(cases) - bad}/{len(cases)}")
    return 1 if bad else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--selftest"]:
        sys.exit(selftest())
    if len(args) != 1 or not re.fullmatch(r"[A-Z]+", args[0]):
        print("KURA: UNKNOWN, usage: kura_due.py DESK")
        sys.exit(2)
    try:
        body = (ROOT / "AGENTS" / args[0] / "workbook" / "KURA_MEMORY.md").read_text(encoding="utf-8")
    except OSError as exc:
        print(f"KURA: UNKNOWN, cannot read the state file: {exc}")
        sys.exit(2)
    code, msg = due_line(body, date.today(), lambda c: count_commits(args[0], c))
    print(msg)
    sys.exit(code)
