#!/usr/bin/env python3
"""spine_sample.py — the spine audit's calendar sample, computed by code (DOCKET line 1777).

WHY (Will's assignment 2026-12-20, Group B2; CATO SA23-1 and SA23-4): the calendar reader used
to do the sampling arithmetic itself from a week number the workflow derived from a date that
was often never passed (week zero, silently), and its take-the-first-eight rule at a fixed step
could never reach the last rows of the list. This tool owns the whole selection; the reader is
handed the selected rows.

USAGE (from the repo root):
    python3 PROME/tools/spine_sample.py --today YYYY-MM-DD --run N            # JSON on stdout
    python3 PROME/tools/spine_sample.py --today YYYY-MM-DD --run N --docket <path>
    python3 PROME/tools/spine_sample.py --today YYYY-MM-DD --run N --text     # a short human summary
--run is this audit's ordinal (the STATUS stamp's last run number plus one).

The JSON is passed to the workflow as args.sample (see .claude/skills/spineaudit/SKILL.md).

ELIGIBLE: a six-column data row whose status cell begins "PENDING" and whose FIRST ISO date in
the date cell is strictly after --today. Rows that begin PENDING but are not six columns, or
carry no ISO date (session-keyed rows), are counted and listed as excluded, never dropped silently.

SELECTION: N eligible rows numbered 0..N-1 in file order; k = min(8, N);
    position_j = (run + floor(j * N / k)) mod N,  j = 0..k-1
where run is the audit's ordinal. The seed was the calendar week until 2026-12-20; audits run at
uneven gaps, and a week seed then skips positions (every other week reaches half of an even list).
On a FIXED list every position is selected within ceil(N / k) CONSECUTIVE RUNS, whatever their
dates. A list that changes between runs carries no such guarantee.

Exit codes: 0 sample printed (an empty population is a valid, explicit result) · 2 bad input.
"""
import argparse
import binascii
import datetime as dt
import json
import re
import sys

ISO = re.compile(r"\d{4}-\d{2}-\d{2}")
K_MAX = 8


def parse_today(text):
    """A real calendar date in YYYY-MM-DD form, or ValueError."""
    if not isinstance(text, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        raise ValueError(f"--today must be YYYY-MM-DD, got {text!r}")
    return dt.date.fromisoformat(text)  # raises ValueError on 2026-02-30 and the like


def parse_run(value):
    """The audit's ordinal: an integer of 1 or more, or ValueError."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"--run must be a whole number of 1 or more, got {value!r}")
    return value


def positions(n, week, k_max=K_MAX):
    """Zero-based positions to sample from a list of n; [] when n == 0."""
    if n <= 0:
        return []
    k = min(k_max, n)
    return [(week + (j * n) // k) % n for j in range(k)]


def eligible_rows(lines, today):
    """(eligible, excluded): eligible = list of dicts in file order; excluded = reasons with line numbers."""
    eligible, excluded = [], []
    for number, line in enumerate(lines, start=1):
        cells = line.split("\t")
        if len(cells) < 4 or not cells[3].startswith("PENDING"):
            # A short row with PENDING somewhere else is a malformed row worth naming.
            if len(cells) != 6 and any(c.startswith("PENDING") for c in cells):
                excluded.append({"line": number, "reason": f"{len(cells)} columns, not 6"})
            continue
        if len(cells) != 6:
            excluded.append({"line": number, "reason": f"{len(cells)} columns, not 6"})
            continue
        found = ISO.search(cells[0])
        if not found:
            excluded.append({"line": number, "reason": "no ISO date in the date cell (session-keyed)"})
            continue
        try:
            first = dt.date.fromisoformat(found.group(0))
        except ValueError:
            excluded.append({"line": number, "reason": f"impossible date {found.group(0)}"})
            continue
        if first > today:
            eligible.append({
                "line": number,
                "date": cells[0],
                "owner": cells[2][:80],
                "source": cells[4],
                "description_head": cells[1][:160],
            })
    return eligible, excluded


def build(today_text, docket_bytes, docket_label, run):
    today = parse_today(today_text)
    run = parse_run(run)
    lines = docket_bytes.decode("utf-8").split("\n")
    eligible, excluded = eligible_rows(lines, today)
    n = len(eligible)
    pos = positions(n, run)
    return {
        "tool": "spine_sample.py v1",
        "today": today_text,
        "run": run,
        "docket": docket_label,
        "docket_crc32": binascii.crc32(docket_bytes) & 0xFFFFFFFF,
        "eligible_count": n,
        "k": len(pos),
        "arithmetic": "k = min(8, N); position_j = (run + floor(j*N/k)) mod N, zero-based, j = 0..k-1",
        "positions": pos,
        "rows": [dict(eligible[p], position=p) for p in pos],
        "empty": n == 0,
        "excluded_pending_rows": excluded,
        "coverage_note": "fixed list: every position is sampled within ceil(N/k) consecutive runs; a list that "
                         "changes between runs carries no such guarantee",
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--today", required=True, help="the run's ET date, YYYY-MM-DD")
    ap.add_argument("--run", required=True, type=int, help="this audit's ordinal, 1 or more")
    ap.add_argument("--docket", default="PROME/DOCKET.tsv")
    ap.add_argument("--text", action="store_true", help="print a short summary, not JSON")
    a = ap.parse_args(argv)
    try:
        with open(a.docket, "rb") as fh:
            data = fh.read()
        out = build(a.today, data, a.docket, a.run)
    except (ValueError, OSError, UnicodeDecodeError) as e:
        print(f"SPINE-SAMPLE ✗ {e} (rc 2: a bad date, a bad run number, or a DOCKET that could not be read; "
              f"run from the repo root)", file=sys.stderr)
        return 2
    if a.text:
        print(f"SPINE-SAMPLE today {out['today']} · run {out['run']} · eligible {out['eligible_count']} · "
              f"k {out['k']} · positions {out['positions']} · docket crc32 {out['docket_crc32']}")
        if out["empty"]:
            print("  EMPTY POPULATION: no future PENDING row; no calendar sample this run")
        for r in out["rows"]:
            print(f"  L{r['line']}  {r['date']}  [{r['owner']}]  {r['description_head'][:70]}")
        if out["excluded_pending_rows"]:
            print(f"  excluded PENDING rows: {len(out['excluded_pending_rows'])} "
                  f"(first: {out['excluded_pending_rows'][0]})")
    else:
        print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
