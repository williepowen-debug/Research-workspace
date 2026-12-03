#!/usr/bin/env python3
"""QUBE 4E: list each company's results 8-Ks (Item 2.02) from the saved EDGAR filing lists (offline).

Run from the repository root after fetch_edgar.py:
  .venv/bin/python -I AGENTS/QUBE/collection/earnings/scripts/edgar_results_8k.py > AGENTS/QUBE/collection/earnings/out/edgar_results_8k.txt
Prints, per company: every 8-K with Item 2.02 filed 2025-01-01 or later (filing date, EDGAR acceptance time in ET,
report date, accession), every 8-K of any item filed 2026-11-01 or later, and the latest 10-Q/10-K period.
EDGAR acceptance time is the filing's time, not the release's: a release can precede its 8-K.
"""
import datetime as dt, json, pathlib, zoneinfo

RAW = pathlib.Path(__file__).resolve().parents[1] / "out" / "raw" / "edgar"
ET = zoneinfo.ZoneInfo("America/New_York")
SYMS = ["AAPL", "NVDA", "MSFT", "GOOGL", "AMZN", "MU", "TSLA", "AMD", "META", "WMT", "SPCX", "AVGO", "COST", "PLTR",
        "CSCO", "INTC", "PANW", "AMAT", "TXN", "LRCX", "NFLX", "AMGN", "LIN", "CRWD", "GILD", "ANT"]


def rows(sym):
    out = []
    for p in sorted(RAW.glob(f"submissions_{sym}*.json")):
        d = json.loads(p.read_bytes())
        r = d["filings"]["recent"] if "filings" in d else d
        out += [dict(zip(r, v)) for v in zip(*r.values())]
    return out


def et(acc):
    t = dt.datetime.fromisoformat(acc.replace("Z", "+00:00")).astimezone(ET)
    return t.strftime("%Y-%m-%d %H:%M ET %a")


for s in SYMS:
    R = rows(s)
    print(f"== {s}")
    for r in sorted(R, key=lambda r: r["filingDate"]):
        if r["form"] in ("8-K", "6-K") and "2.02" in r.get("items", "") and r["filingDate"] >= "2025-01-01":
            print(f"   2.02  filed {r['filingDate']}  accepted {et(r['acceptanceDateTime'])}  report {r['reportDate']}  {r['accessionNumber']}")
    for r in sorted(R, key=lambda r: r["filingDate"]):
        if r["form"].startswith("8-K") and r["filingDate"] >= "2026-11-01":
            print(f"   8-K   filed {r['filingDate']}  accepted {et(r['acceptanceDateTime'])}  items {r.get('items')}  {r['accessionNumber']}  {r['primaryDocument']}")
    q = [r for r in R if r["form"] in ("10-Q", "10-K")]
    if q:
        last = max(q, key=lambda r: r["filingDate"])
        print(f"   latest {last['form']} period {last['reportDate']} filed {last['filingDate']}")
    other = sorted({r['form'] for r in R if r['filingDate'] >= '2026-06-01'})
    if s in ("SPCX", "ANT"):
        print("   forms since 2026-06-01:", other)
