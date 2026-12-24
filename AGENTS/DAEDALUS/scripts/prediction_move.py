#!/usr/bin/env python3
"""Move one PREDICTIONS.tsv to the one form, and prove nothing in it changed.

Usage: prediction_move.py PATH [--write] [--criteria-in-prediction]      (default: dry run)
The last flag is only for a ledger whose open calls were read and name their own source.
Every old cell must be found again, character for character, in the column it maps to; a column with
no home goes to Notes under its old name. Missing fields are written MISSING for the owner to fill;
nothing is supplied. An open call's old status word is kept in brackets. Refuses anything it cannot map.
Spec: design/2026-12-23_PREDICTION_LEDGER_STANDARD.md. Owner: DAEDALUS.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from prediction_ledger import COLUMNS, START  # noqa: E402

ALIAS = {
    "ID": ["id", "pred_id"], "Date_Made": ["date_made", "date", "made", "made_date"],
    "Prediction": ["prediction", "navigation_summary"], "Confidence": ["confidence", "conf_tier"],
    "Timeframe": ["timeframe"], "Resolve_By": ["resolve_by", "resolve_date", "resolves_on"],
    "Resolution_Criteria": ["resolution_criteria", "criteria", "invalidation", "invalidation_criteria"],
    "Status": ["status"], "Date_Resolved": ["date_resolved", "resolution_date"],
    "Outcome": ["outcome", "result", "resolution", "outcome_notes"],
    "If_Falsified_Action": ["if_falsified_action", "if_falsified", "action_if_falsified"], "Notes": ["notes"],
}
LIVE = re.compile(r"^(ACTIVE|TRACKING|PENDING|STRENGTHENING|WEAKENING)\b")


def plan(header):
    low = [h.strip().lower() for h in header]
    used, mp = set(), {}
    for col, names in ALIAS.items():
        for n in names:
            if n in low and low.index(n) not in used:
                mp[col] = low.index(n)
                used.add(mp[col])
                break
    for need in ("ID", "Prediction", "Status"):
        if need not in mp:
            raise SystemExit(f"REFUSED: no column for {need} in {header}")
    return mp, [i for i in range(len(header)) if i not in used]


def convert(text, in_prediction=False):
    lines = text.split("\n")
    hi = next(i for i, ln in enumerate(lines) if ln.strip() and not ln.startswith("#"))
    header = lines[hi].split("\t")
    if header == COLUMNS:
        raise SystemExit("REFUSED: already in the form")
    mp, extra = plan(header)
    k = mp.get("Date_Resolved")
    if k is not None and "Resolve_By" not in mp and any(
            r[k].strip() for r in (ln.split("\t") for ln in lines[hi + 1:] if ln.strip() and not ln.startswith("#"))
            if len(r) == len(header) and re.match(r"OPEN|STUCK|ACTIVE|TRACKING", r[mp["Status"]].strip())):
        raise SystemExit(f"REFUSED: open rows carry a date in {header[k]}; it means Resolve_By there, move by hand")
    out, pairs = [], []
    for i, ln in enumerate(lines):
        if i == hi:
            out.append("\t".join(COLUMNS))
            continue
        if not ln.strip() or ln.startswith("#"):
            out.append(ln)
            continue
        r = ln.split("\t")
        if len(r) != len(header):
            raise SystemExit(f"REFUSED: line {i + 1} has {len(r)} fields, header has {len(header)}")
        new = {c: (r[mp[c]] if c in mp else "") for c in COLUMNS}
        for k in extra:
            if r[k].strip():
                new["Notes"] += (" || " if new["Notes"].strip() else "") + f"[{header[k].strip()}] {r[k]}"
        st = new["Status"].strip()
        if LIVE.match(st):
            new["Status"] = f"OPEN (was {st})"
        if new["Status"].startswith(("OPEN", "STUCK")):
            if "Resolve_By" not in mp or not new["Resolve_By"].strip():
                tf = new["Timeframe"].strip()
                new["Resolve_By"] = tf if re.fullmatch(r"\d{4}-\d{2}-\d{2}", tf) else "MISSING"
            if not new["Resolution_Criteria"].strip():
                new["Resolution_Criteria"] = "as written in Prediction and Notes" if in_prediction else "MISSING"
        elif not new["Date_Resolved"].strip():
            new["Date_Resolved"] = f"before {START} (date in Prediction, Outcome or Notes)"
        out.append("\t".join(new[c] for c in COLUMNS))
        pairs.append((r, [new[c] for c in COLUMNS]))
    # proof, on the written form re-read from text
    got = [ln.split("\t") for ln in "\n".join(out).split("\n") if ln.strip() and not ln.startswith("#")][1:]
    if len(got) != len(pairs):
        raise SystemExit("REFUSED: row count changed")
    for (old, _), new in zip(pairs, got):
        for c, k in mp.items():
            cell = new[COLUMNS.index(c)]
            same = cell == old[k] or (c == "Status" and cell == f"OPEN (was {old[k].strip()})") \
                or (c == "Notes" and cell.startswith(old[k])) \
                or (not old[k].strip() and c in ("Resolve_By", "Resolution_Criteria", "Date_Resolved"))
            if not same:
                raise SystemExit(f"REFUSED: {old[mp['ID']]} {c} changed")
        for k in extra:
            if old[k].strip() and f"[{header[k].strip()}] {old[k]}" not in new[-1]:
                raise SystemExit(f"REFUSED: {old[mp['ID']]} lost {header[k]}")
    return "\n".join(out), len(pairs), {c: header[k] for c, k in mp.items()}, [header[k] for k in extra]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    path = Path(sys.argv[1])
    new, n, mp, extra = convert(path.read_text(encoding="utf-8"), "--criteria-in-prediction" in sys.argv[2:])
    print(f"{path}: {n} rows, every cell kept | " + ", ".join(f"{v}->{k}" for k, v in mp.items() if v != k)
          + (f" | to Notes: {extra}" if extra else ""))
    if "--write" in sys.argv[2:]:
        path.write_text(new, encoding="utf-8")
        print("   written")
