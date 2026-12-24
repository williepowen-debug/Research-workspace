#!/usr/bin/env python3
"""Check a desk's prediction ledger(s): the one form, and which open calls are due. Read-only.

Usage: prediction_ledger.py DESK [DESK ...] | --all | --selftest
Form: AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md (Will, 2026-12-23, option A).
rc 0 = nothing due, no defect; rc 1 = something DUE or a FORM defect; rc 2 = a ledger could not be read.
A ledger not yet moved to the form prints NOT-MOVED and is not checked: that is not a pass.
It checks form and dates, never whether a grade is right. Owner: DAEDALUS.
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLUMNS = ["ID", "Date_Made", "Prediction", "Confidence", "Timeframe", "Resolve_By", "Resolution_Criteria",
           "Status", "Date_Resolved", "Outcome", "If_Falsified_Action", "Notes"]
WORDS = ("OPEN", "HIT", "MISS", "NO-VERDICT", "VOID", "STUCK")
START = "2026-12-24"  # calls closed before this keep the words they were closed with
SKIP = re.compile(r"archive|/research/|/runs/|MEMORY_CYCLE|/before/", re.I)


def iso(cell):
    m = re.match(r"\s*(\d{4}-\d{2}-\d{2})(?!\d)", cell)
    if not m:
        return None
    try:
        return date.fromisoformat(m[1])
    except ValueError:
        return None


def check(text, today):
    """Return (state, due, defects, n_open, n_legacy). state: OK, FROZEN, NOT-MOVED, UNREADABLE."""
    lines = [ln for ln in text.split("\n") if ln.strip()]
    if lines and re.match(r"#?\s*FROZEN\b", lines[0]):
        return "FROZEN", [], [], 0, 0
    body = [ln.split("\t") for ln in lines if not ln.startswith("#")]
    if not body:
        return "UNREADABLE", [], ["no header row"], 0, 0
    if body[0] != COLUMNS:
        return "NOT-MOVED", [], [], 0, 0
    due, bad, seen, n_open, legacy = [], [], set(), 0, 0
    for r in body[1:]:
        if len(r) != len(COLUMNS):
            bad.append(f"{r[0][:30]}: {len(r)} fields, not {len(COLUMNS)}")
            continue
        c = dict(zip(COLUMNS, r))
        rid = c["ID"].strip()
        if rid in seen:
            bad.append(f"{rid}: ID used twice")
        seen.add(rid)
        word = re.split(r"[\s(\[:;,]", c["Status"].strip())[0]
        if word in ("OPEN", "STUCK"):
            n_open += 1
            by = iso(c["Resolve_By"])
            if by is None:
                bad.append(f"{rid}: Resolve_By has no exact date")
            elif by < today and word == "OPEN":
                due.append(f"{rid}: Resolve_By {by} has passed")
            if not re.match(r"\s*\d{1,3}(\.\d+)?\s*(%|pct\b|\[|\(|$)", c["Confidence"]):
                bad.append(f"{rid}: Confidence does not start with a probability")
            if not c["Resolution_Criteria"].strip() or c["Resolution_Criteria"].strip() == "MISSING":
                bad.append(f"{rid}: Resolution_Criteria empty")
            if iso(c["Date_Made"]) is None:
                bad.append(f"{rid}: Date_Made has no exact date")
            continue
        if c["Date_Resolved"].startswith(f"before {START}"):  # written only by the mover, 2026-12
            legacy += word not in WORDS
            continue
        when = iso(c["Date_Resolved"])
        if when is not None and when < date.fromisoformat(START):
            legacy += word not in WORDS
            continue
        if word not in WORDS:
            bad.append(f"{rid}: Status '{word[:24]}' is not one of {', '.join(WORDS)}")
        if when is None:
            bad.append(f"{rid}: closed with no Date_Resolved")
        if not c["Outcome"].strip():
            bad.append(f"{rid}: closed with no Outcome")
    return "OK", due, bad, n_open, legacy


def ledgers(desk):
    return sorted(p for p in (ROOT / "AGENTS" / desk).rglob("PREDICTIONS.tsv")
                  if not SKIP.search("/" + str(p.relative_to(ROOT))))


def run(desks, today):
    rc = 0
    for desk in desks:
        paths = ledgers(desk)
        if not paths:
            print(f"PREDICTIONS [{desk}]: UNKNOWN, no PREDICTIONS.tsv found")
            rc = 2
        for p in paths:
            try:
                state, due, bad, n, old = check(p.read_text(encoding="utf-8"), today)
            except (OSError, UnicodeDecodeError) as exc:
                state, due, bad, n, old = "UNREADABLE", [], [str(exc)], 0, 0
            rel = p.relative_to(ROOT / "AGENTS")
            tail = f" | {n} open, {len(due)} DUE, {len(bad)} form defect(s), {old} older call(s) in their original words" if state == "OK" else ""
            print(f"PREDICTIONS [{rel}]: {state}{tail}")
            for x in due:
                print(f"   DUE   {x}")
            for x in bad:
                print(f"   FORM  {x}")
            rc = max(rc, 2 if state == "UNREADABLE" else 1 if due or bad else 0)
    return rc


def selftest():
    day = date(2027, 1, 10)
    head = "\t".join(COLUMNS)

    def row(**k):
        base = dict(ID="X-1", Date_Made="2026-12-24", Prediction="p", Confidence="40%", Timeframe="t",
                    Resolve_By="2027-01-31", Resolution_Criteria="FRED X", Status="OPEN", Date_Resolved="",
                    Outcome="", If_Falsified_Action="", Notes="")
        base.update(k)
        return "\t".join(base[c] for c in COLUMNS)
    cases = [
        ("clean open", head + "\n" + row(), "OK", 0, 0),
        ("due", head + "\n" + row(Resolve_By="2027-01-09"), "OK", 1, 0),
        ("due on the day is not yet past", head + "\n" + row(Resolve_By="2027-01-10"), "OK", 0, 0),
        ("stuck is not due", head + "\n" + row(Resolve_By="2027-01-09", Status="STUCK (feed ended)"), "OK", 0, 0),
        ("no date", head + "\n" + row(Resolve_By="MISSING"), "OK", 0, 1),
        ("impossible date", head + "\n" + row(Resolve_By="2027-02-31"), "OK", 0, 1),
        ("no probability", head + "\n" + row(Confidence="PROVISIONAL"), "OK", 0, 1),
        ("score out of five is not a probability", head + "\n" + row(Confidence="4/5"), "OK", 0, 1),
        ("re-marked probability", head + "\n" + row(Confidence="35% [2026-12-25] (was 40% [2026-12-24])"), "OK", 0, 0),
        ("no criteria", head + "\n" + row(Resolution_Criteria=""), "OK", 0, 1),
        ("new close, old word", head + "\n" + row(Status="CONFIRMED", Date_Resolved="2027-01-02", Outcome="x"), "OK", 0, 1),
        ("old close, old word", head + "\n" + row(Status="CONFIRMED", Date_Resolved="2026-08-02", Outcome="x"), "OK", 0, 0),
        ("closed, no outcome", head + "\n" + row(Status="HIT", Date_Resolved="2027-01-02"), "OK", 0, 1),
        ("closed before the form, no date column", head + "\n" + row(Status="KILLED", Date_Resolved=f"before {START} (x)"), "OK", 0, 0),
        ("closed, old word, no date", head + "\n" + row(Status="KILLED"), "OK", 0, 3),
        ("ID twice", head + "\n" + row() + "\n" + row(), "OK", 0, 1),
        ("short row", head + "\nX-2\tonly", "OK", 0, 1),
        ("old layout", "Pred_ID\tStatus\nA\tOPEN", "NOT-MOVED", 0, 0),
        ("frozen", "FROZEN 2026-10-10 x\nID\tStatus", "FROZEN", 0, 0),
        ("empty", "", "UNREADABLE", 0, 1),
    ]
    fails = 0
    for name, text, state, n_due, n_bad in cases:
        s, due, bad, _, _ = check(text, day)
        ok = (s, len(due), len(bad)) == (state, n_due, n_bad)
        fails += not ok
        print(("ok   " if ok else f"FAIL {s} {due} {bad} ") + name)
    print(f"[prediction_ledger selftest] {len(cases) - fails}/{len(cases)}")
    return 1 if fails else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--selftest"]:
        sys.exit(selftest())
    if args == ["--all"]:
        args = sorted(p.name for p in (ROOT / "AGENTS").iterdir() if p.is_dir() and ledgers(p.name))
    if not args or any(not re.fullmatch(r"[A-Z]+", a) for a in args):
        print(__doc__)
        sys.exit(2)
    sys.exit(run(args, date.today()))
