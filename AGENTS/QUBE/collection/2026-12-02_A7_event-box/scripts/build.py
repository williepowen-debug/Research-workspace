#!/usr/bin/env python3
"""A7 — event box for QQQ's ten largest companies (A2 drift-estimated weights).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/<folder>/scripts/build.py
LAST REPORT: SEC EDGAR submissions (declared contact): latest 8-K carrying Item 2.02 (results of operations) and the
latest 10-Q/10-K, with filing dates. PRIMARY. NEXT EARNINGS: Yahoo calendar via yfinance = vendor estimate, marked
UNCONFIRMED unless the company has announced it (not checked against investor-relations pages here).
"""
import sys, json, time, urllib.request, pathlib, datetime as dt
import pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parents[1]; SRC = HERE / "sources"; SRC.mkdir(exist_ok=True)
ROOT = next(p for p in HERE.parents if (p / ".git").exists()); sys.path.append(str(ROOT / "scripts"))
from sec_contact import sec_ua
H = {"User-Agent": sec_ua("Research QUBE {}")}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read()
h = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A2_holdings/holdings_nport.csv")
h = h[h.w_est_now_pct.notna()].copy(); h["company"] = h.symbol.replace({"GOOG": "GOOGL"})
top = h.groupby("company").w_est_now_pct.sum().sort_values(ascending=False).head(10)
tick = json.loads(get("https://www.sec.gov/files/company_tickers.json")); cik = {v["ticker"]: v["cik_str"] for v in tick.values()}
out = []; rows = []
def say(s): print(s); out.append(str(s))
say(f"A7 build run {dt.datetime.now().isoformat(timespec='seconds')} ET box")
for sym, w in top.items():
    c = cik.get(sym); sub = json.loads(get(f"https://data.sec.gov/submissions/CIK{int(c):010d}.json")); time.sleep(0.25)
    (SRC / f"sec_submissions_{sym}.json").write_text(json.dumps({"name": sub["name"], "recent": {k: sub["filings"]["recent"][k][:60] for k in ("form", "filingDate", "reportDate", "items", "accessionNumber")}}))
    r = sub["filings"]["recent"]
    e8k = next(((d, a) for f, d, it, a in zip(r["form"], r["filingDate"], r["items"], r["accessionNumber"]) if f == "8-K" and "2.02" in (it or "")), (None, None))
    per = next(((f, d, rd) for f, d, rd in zip(r["form"], r["filingDate"], r["reportDate"]) if f in ("10-Q", "10-K")), (None, None, None))
    try:
        cal = yf.Ticker(sym).calendar or {}; ed = cal.get("Earnings Date") or []
        nxt = ", ".join(str(x) for x in ed) if ed else "none given"
    except Exception as ex: nxt = f"vendor error {type(ex).__name__}"
    rows.append(dict(company=sym, sec_name=sub["name"], weight_est_pct=round(w, 2), last_results_8k_202=e8k[0], last_8k_accession=e8k[1],
                     last_periodic=per[0], last_periodic_filed=per[1], last_periodic_period=per[2], next_earnings_vendor=nxt, next_status="UNCONFIRMED (vendor)"))
    say(f"  {sym:6s} {w:5.2f}%  last results 8-K {e8k[0]}  last {per[0]} filed {per[1]} (period {per[2]})  next (vendor) {nxt}")
pd.DataFrame(rows).to_csv(HERE / "event_box.csv", index=False)
(HERE / "summary.txt").write_text("\n".join(out) + "\n")
