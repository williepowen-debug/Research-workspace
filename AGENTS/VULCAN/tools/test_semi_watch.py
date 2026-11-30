#!/usr/bin/env python3
"""Offline regression for semi_watch.py's dropped-ticker reporting (L-126, 2026-11-29).

Synthetic Close frames only; the spot leg is monkeypatched; S2_SERIES.tsv is never
written. Acceptance conditions: reports/2026-11-29_sunday-night/INSTRUMENT_REPAIRS.md R1.
Run from the repo root:  .venv/bin/python AGENTS/VULCAN/tools/test_semi_watch.py
"""
from __future__ import annotations

import os
import sys

os.environ["VULCAN_SEMI_WATCH_REEXEC"] = "1"   # never re-exec the tool from a test
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np          # noqa: E402
import pandas as pd         # noqa: E402

import semi_watch as sw     # noqa: E402

SERIES_BEFORE = open(sw.SERIES, "rb").read() if os.path.exists(sw.SERIES) else None


def frame(drop_day=(), absent=()):
    """22 sessions; each ticker rises linearly by its own amount. drop_day: one NaN; absent: no column."""
    idx = pd.bdate_range("2026-10-28", periods=22)
    data = {}
    for i, t in enumerate(sw.TICKERS):
        if t in absent:
            continue
        col = np.linspace(100.0, 100.0 + i + 1, len(idx))
        if t in drop_day:
            col[10] = np.nan
        data[t] = col
    return pd.DataFrame(data, index=idx)


def row_for(df):
    xs, err = sw._cross_section_from_frame(df)
    orig_spot, orig_xs = sw.fetch_spot, sw.fetch_cross_section
    sw.fetch_spot = lambda: {"ddr5_spot_avg": "60.00", "ddr5_chg_pct": "0.10",
                             "ddr4_spot_avg": "76.00", "ddr4_chg_pct": "-0.10",
                             "spot_asof": "2026-11-29T18:10:00+08:00"}
    sw.fetch_cross_section = lambda: (xs, err)
    try:
        return sw.build_row()
    finally:
        sw.fetch_spot, sw.fetch_cross_section = orig_spot, orig_xs


FAILS = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if not cond:
        FAILS.append(name)


def is_err(v):
    return str(v).startswith("ERR:")


# A5 ordinary: everything present
row, rc = row_for(frame())
check("A5 all present rc 0", rc == 0, rc)
check("A5 all present notes window only", row["notes"].startswith("window=") and "dropped" not in row["notes"], row["notes"])
check("A5 no ERR cells", not any(is_err(v) for v in row.values()))
# A5 against the pre-repair code: same group means on the same frame
pre_path = os.environ.get("SEMI_WATCH_PRE")
if pre_path and os.path.exists(pre_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("semi_watch_pre", pre_path)
    pre = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pre)
    per = sw._cross_section_from_frame(frame())[0]["per"]
    same = all(pre._mean(per, g) == sw._mean(per, g)
               for g in (sw.MEMORY, sw.MEMORY_CORE, sw.HDD, sw.SEMICAP, sw.FOUNDRY, sw.AICOMPUTE))
    check("A5 group means identical to pre-repair code", same)

# A1-A4 overlap: SNDK has one missing day (the 11/27 case)
row, rc = row_for(frame(drop_day=("SNDK",)))
check("A1 SNDK named in notes", "dropped=SNDK" in row["notes"], row["notes"])
check("A2 memory_core ERR", row["memory_core_1mo_pct"] == "ERR:dropped-SNDK", row["memory_core_1mo_pct"])
check("A2 legacy memory ERR", row["memory_1mo_pct"] == "ERR:dropped-SNDK", row["memory_1mo_pct"])
check("A2 hdd still numeric", not is_err(row["hdd_1mo_pct"]), row["hdd_1mo_pct"])
check("A3 core spread ERR", row["spread_aicompute_minus_memory_core_pp"] == "ERR:uncomputable")
check("A3 legacy spread ERR", row["spread_aicompute_minus_memory_pp"] == "ERR:uncomputable")
check("A4 rc 1", rc == 1, rc)
check("A1 MU still in per-ticker", "MU:" in row["per_ticker_1mo_pct"] and "SNDK" not in row["per_ticker_1mo_pct"])

# neighbour: a semicap name dropped
row, rc = row_for(frame(drop_day=("KLAC",)))
check("N semicap ERR names KLAC", row["semicap_1mo_pct"] == "ERR:dropped-KLAC", row["semicap_1mo_pct"])
check("N memory core numeric when KLAC dropped", not is_err(row["memory_core_1mo_pct"]))
check("N KLAC rc 1", rc == 1, rc)

# neighbour: hdd name dropped -> hdd and legacy ERR, core numeric
row, rc = row_for(frame(drop_day=("WDC",)))
check("N hdd ERR", row["hdd_1mo_pct"] == "ERR:dropped-WDC", row["hdd_1mo_pct"])
check("N legacy ERR on WDC", is_err(row["memory_1mo_pct"]))
check("N core numeric on WDC", not is_err(row["memory_core_1mo_pct"]))

# missing information: a column wholly absent from the vendor frame, plus a second drop
row, rc = row_for(frame(drop_day=("MU",), absent=("AVGO",)))
check("M absent+dropped both named", "dropped=AVGO,MU" in row["notes"], row["notes"])
check("M aicompute ERR names AVGO", row["aicompute_1mo_pct"] == "ERR:dropped-AVGO", row["aicompute_1mo_pct"])
check("M core ERR names MU", row["memory_core_1mo_pct"] == "ERR:dropped-MU", row["memory_core_1mo_pct"])

# bench dropped keeps the existing ERR:missing
row, rc = row_for(frame(drop_day=("QQQ",)))
check("B qqq ERR:missing", row["qqq_1mo_pct"] == "ERR:missing", row["qqq_1mo_pct"])
check("B qqq named", "dropped=QQQ" in row["notes"])

# never writes the series
after = open(sw.SERIES, "rb").read() if os.path.exists(sw.SERIES) else None
check("S2_SERIES.tsv untouched", after == SERIES_BEFORE)

print(f"\n{len(FAILS)} failure(s)")
sys.exit(1 if FAILS else 0)
