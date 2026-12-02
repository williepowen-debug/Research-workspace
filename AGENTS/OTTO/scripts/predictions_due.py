#!/usr/bin/env python3
"""
OTTO Predictions-Due Scanner
Automates boot step 4: scan thesis/PREDICTIONS.tsv and flag
  (a) OVERDUE — Status OPEN but Resolve_Date already passed (never leave OPEN-but-stale)
  (b) DUE SOON — Resolve_Date within the next N days (default 14)
  (c) the remaining OPEN ledger, sorted by resolve date.

This is the mechanical backstop for the "never leave a prediction OPEN-but-stale"
rule in CLAUDE.md — a passed Resolve_Date on an OPEN row is exactly how a
high-confidence call goes unresolved.

Usage:
  .venv/bin/python3 AGENTS/OTTO/scripts/predictions_due.py
  .venv/bin/python3 AGENTS/OTTO/scripts/predictions_due.py --soon 30
"""

import sys
from datetime import datetime, timedelta
from pathlib import Path

OTTO_DIR = Path(__file__).resolve().parent.parent
PRED_TSV = OTTO_DIR / "thesis" / "PREDICTIONS.tsv"

DEFAULT_SOON = 14  # days


# s054 (PROME B2_READ follow-up F6, F8): utf-8-sig so a BOM does not hide the header;
# a non-blank row whose field count differs from the header is recorded in BAD_ROWS
# (a shifted row used to vanish from every count), never silently skipped.
HEADER = []
BAD_ROWS = []


def load_predictions():
    if not PRED_TSV.exists():
        return None
    rows = []
    with open(PRED_TSV, encoding="utf-8-sig") as f:
        HEADER[:] = f.readline().rstrip("\r\n").split("\t")
        for n, line in enumerate(f, start=2):
            if not line.strip():
                continue
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) != len(HEADER):
                BAD_ROWS.append(f"line {n} ({parts[0][:20]}: {len(parts)} fields, header {len(HEADER)})")
                continue
            rows.append(dict(zip(HEADER, parts)))
    return rows


def main():
    soon = DEFAULT_SOON
    if "--soon" in sys.argv:
        idx = sys.argv.index("--soon")
        if idx + 1 < len(sys.argv):
            soon = int(sys.argv[idx + 1])

    today = datetime.now().date()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    print(f"\n{'='*72}")
    print(f"  OTTO Predictions Due — {now}  (soon = next {soon} days)")
    print(f"{'='*72}")

    rows = load_predictions()
    if rows is None:
        print(f"\n  ERROR: {PRED_TSV} not found.")
        return 2
    # s054 (PROME B2_READ #5): an empty or malformed ledger (wrong delimiter, renamed
    # column, 0 bytes) parsed to "0 OPEN" and boot certified OK. Check the shape first.
    missing = [c for c in ("ID", "Status", "Resolve_Date") if c not in HEADER]
    if missing:
        print(f"\n  ERROR: {PRED_TSV} malformed or empty: header lacks {', '.join(missing)}.")
        return 2
    # s054 (B2_READ follow-up F8, F8b): a shifted row, or a row with a blank Status, was
    # counted nowhere, so "0 overdue" was certified without reading it. Refuse instead.
    blank = [r.get("ID", "?") for r in rows if not r.get("Status", "").strip()]
    if BAD_ROWS or blank:
        detail = "; ".join(BAD_ROWS + [f"{i}: blank Status" for i in blank])
        print(f"\n  ERROR: {PRED_TSV} has rows that cannot be scanned: {detail}.")
        return 2

    open_rows = [r for r in rows if r.get("Status", "").strip().upper() == "OPEN"]
    # ⚠ 2026-10-14 (s028 file review): the scan counted only Status == OPEN, so a row moved
    # to NEEDS_VERIFY (OTTO-10, 9/30) — unresolved and past its Resolve_Date — was INVISIBLE
    # at boot while the summary read "0 overdue". Every status that is not a final grade is
    # now surfaced. Final = CONFIRMED / FALSIFIED (any suffix); anything else is unresolved.
    final = ("CONFIRMED", "FALSIFIED")
    unresolved_other = [r for r in rows
                        if r.get("Status", "").strip().upper() not in ("", "OPEN")
                        and not r.get("Status", "").strip().upper().startswith(final)]

    overdue, due_soon, later = [], [], []
    for r in open_rows:
        rd = r.get("Resolve_Date", "").strip()
        try:
            d = datetime.strptime(rd, "%Y-%m-%d").date()
        except ValueError:
            later.append((None, r))  # unparseable date — surface anyway
            continue
        if d < today:
            overdue.append((d, r))
        elif d <= today + timedelta(days=soon):
            due_soon.append((d, r))
        else:
            later.append((d, r))

    def line(d, r, note):
        idp = r.get("ID", "?")
        conf = r.get("Confidence", "").strip()
        pred = r.get("Prediction", "")
        if len(pred) > 60:
            pred = pred[:57] + "..."
        dstr = d.strftime("%Y-%m-%d") if d else "(bad date)"
        print(f"  {idp:<8} {dstr}  {note:<10} {conf:>4}  {pred}")

    rc = 0
    if overdue:
        rc = 1
        overdue.sort(key=lambda x: x[0])
        print(f"\n  🔴 OVERDUE — OPEN past Resolve_Date (RESOLVE/RE-ARM/PUSH at closeout)")
        print(f"  {'-'*68}")
        for d, r in overdue:
            days_over = (today - d).days
            line(d, r, f"+{days_over}d over")

    if due_soon:
        due_soon.sort(key=lambda x: x[0])
        print(f"\n  🟠 DUE SOON (≤{soon} days)")
        print(f"  {'-'*68}")
        for d, r in due_soon:
            days_to = (d - today).days
            line(d, r, f"in {days_to}d")

    if later:
        later.sort(key=lambda x: (x[0] is None, x[0]))
        print(f"\n  📋 OPEN ledger (later)")
        print(f"  {'-'*68}")
        for d, r in later:
            line(d, r, "open")

    if unresolved_other:
        print(f"\n  ⚠️  NOT OPEN AND NOT RESOLVED ({len(unresolved_other)}) — re-grade owed; find the next-check row in docket/CATALYSTS.tsv")
        print(f"  {'-'*68}")
        for r in unresolved_other:
            rd = r.get("Resolve_Date", "").strip()
            try:
                d = datetime.strptime(rd, "%Y-%m-%d").date()
                note = f"⚠️ {r.get('Status','').strip()[:10]}"
            except ValueError:
                d, note = None, "⚠️ ?"
            line(d, r, note)

    n_open = len(open_rows)
    print(f"\n  {n_open} OPEN | 🔴 {len(overdue)} overdue | 🟠 {len(due_soon)} due soon"
          f" | ⚠️ {len(unresolved_other)} unresolved non-OPEN")
    if overdue:
        print(f"  ⚠️  {len(overdue)} prediction(s) OPEN-but-stale — must resolve/re-arm/push this session.")
    print()
    return rc


if __name__ == "__main__":
    # s054 (B2_READ follow-up F1): ONE exit point prints the completion marker that boot.py
    # keys on, for every completed scan (rc 0 quiet, rc 1 findings). Error returns are 2;
    # an exception never reaches this line.
    _rc = main()
    if _rc in (0, 1):
        print("  END OTTO Predictions Due: scan complete")
    sys.exit(_rc)
