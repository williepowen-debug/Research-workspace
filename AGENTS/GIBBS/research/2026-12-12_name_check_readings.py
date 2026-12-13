#!/usr/bin/env python3
"""Reproduces the 12/12 GIBBS readings in research/2026-12-12_name-specific-check.md and KB-GIB-120, 124-126.

Vendor daily closes (yfinance, the FORGE market-data source), not exchange settles. Run from the repo root
with .venv/bin/python. Prints: (1) 11/27-12/11 change and daily residuals to KRE beta (beta from daily
returns 6/02-11/26); (2) crypto days for CUBI; (3) each name vs its prior 1-year low close; (4) bank
preferreds on TOTAL return (dividends with ex-date inside the window added back) and price-only, side by side.
Limits: BNY (BK) returns no vendor data; preferred coupon structures are not read here; a dividend pull that
comes back empty proves nothing by itself, so each preferred's ex-date history is printed for a look.
"""
import numpy as np, pandas as pd, yfinance as yf

W0, W1 = "2026-11-27", "2026-12-11"
NAMES = ["MTB", "RF", "VLY", "CUBI", "TFC", "USB", "PNC", "FITB", "JPM", "BAC", "C", "WFC",
         "GS", "MS", "STT", "NTRS", "SCHW", "COF", "AXP", "BK"]
d = yf.download(NAMES + ["KRE", "^BKX", "SPY"], start="2025-12-10", end="2026-12-13",
                auto_adjust=False, progress=False)["Close"]
r = d.pct_change() * 100
est, win = r.loc["2026-06-02":"2026-11-26"], r.loc["2026-11-28":W1]
rows = {}
for s in NAMES:
    if d[s].dropna().empty:
        print(f"{s}: NO VENDOR DATA (gap)"); continue
    b = np.polyfit(est["KRE"].dropna(), est[s].reindex(est["KRE"].dropna().index), 1)[0]
    res = win[s] - b * win["KRE"]
    rows[s] = {"beta": round(b, 2), "raw": round((d[s][W1] / d[s][W0] - 1) * 100, 2), "resid_sum": round(res.sum(), 2),
               **{k.strftime("%m/%d"): round(v, 2) for k, v in res.items()}}
print(pd.DataFrame(rows).T.to_string())
print("KRE daily:", win["KRE"].round(2).to_dict())

c = yf.download(["BTC-USD", "COIN", "IBIT", "CUBI", "KRE"], start="2026-11-26", end="2026-12-13",
                auto_adjust=False, progress=False)["Close"]
print("crypto days (daily %):\n", (c.pct_change() * 100).round(2).loc["2026-12-02":"2026-12-05"].to_string())

prior = d.loc[:"2026-12-10"].dropna(axis=1, how="all")
lows = pd.DataFrame({"last": d.ffill().loc[W1, prior.columns], "prior_1y_low": prior.min(), "low_date": prior.idxmin()})
lows["pct_vs_low"] = (lows["last"] / lows["prior_1y_low"] - 1) * 100
print(lows.round(2).to_string())

for p in ["MTB-PJ", "MTB-PH", "RF-PC", "RF-PE", "RF-PF", "TFC-PO", "TFC-PR", "TFC-PI",
          "VLYPN", "VLYPO", "VLYPP", "USB-PH", "KEY-PI", "PFF"]:
    t = yf.Ticker(p); h = t.history(start="2026-11-20", end="2026-12-13", auto_adjust=False)
    if h.empty:
        print(p, "NO VENDOR DATA"); continue
    dv = h.loc["2026-11-28":W1, "Dividends"]; dv = dv[dv > 0]
    c0, c1 = h.loc[W0, "Close"], h.loc[W1, "Close"]
    hist = [x.date().isoformat() for x in t.dividends.loc["2025-12-01":].index]
    print(f"{p:7s} price-only {100*(c1/c0-1):+.2f}%  total {100*((c1+dv.sum())/c0-1):+.2f}%  "
          f"ex-dates in window {[x.date().isoformat() for x in dv.index]}  ex-date history {hist}")
