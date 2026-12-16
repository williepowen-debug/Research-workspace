"""Saves the raw closes behind two figures the citation audit could not find on disk
(reports/2026-12-16_citation-audit/LEDGER.md rows 27, 90, 97), and recomputes them.
Usage: /home/willi/Research-workspace/.venv/bin/python sourced_checks.py
Writes raw_sourced_checks_closes.csv and SOURCED_CHECKS.md beside this script.
Source: Yahoo Finance daily closes via yfinance, dividend-adjusted. One vendor: SECONDARY."""
import os, datetime, zoneinfo
import pandas as pd, yfinance as yf
HERE = os.path.dirname(os.path.abspath(__file__))
TRAVEL = ["RCL","CCL","NCLH","MAR","HLT","DAL","UAL","BKNG","EXPE"]
T = ["FUN","DIS","SPY"] + TRAVEL
c = {}
for t in T:
    s = yf.Ticker(t).history(start="2025-12-01", end="2026-12-16", auto_adjust=True)["Close"]
    s.index = s.index.tz_localize(None).normalize(); c[t] = s
df = pd.DataFrame(c).sort_index(); df.index.name = "Date"
df.round(4).to_csv(os.path.join(HERE, "raw_sourced_checks_closes.csv"))
ny = datetime.datetime.now(zoneinfo.ZoneInfo("America/New_York"))
L = ["# Disney: two figures re-sourced\n",
     f"**Generated:** {ny.strftime('%Y-%m-%d %H:%M ET')} by `sourced_checks.py`. Closes: `raw_sourced_checks_closes.csv` (Yahoo Finance via yfinance, dividend-adjusted, one vendor, SECONDARY), {df.index[0].date()} to {df.index[-1].date()}.\n"]
f = df["FUN"].dropna(); last = f.index[-1]
yr = f[f.index > last - pd.Timedelta(days=365)]
L.append("## Six Flags (ticker FUN) against its one-year high\n")
L.append(f"- Highest close in the year to {last.date()}: ${yr.max():.2f} on {yr.idxmax().date()}.")
L.append(f"- Close on {last.date()}: ${f.iloc[-1]:.2f}. Change from that high: {(f.iloc[-1]/yr.max()-1)*100:+.1f}%.")
c14 = f.loc["2026-12-14"]; L.append(f"- Close on 2026-12-14: ${c14:.2f}. Change from that high: {(c14/yr.max()-1)*100:+.1f}%.\n")
L.append("## The travel decline of 2026-08-05 to 2026-09-23\n")
a, b = pd.Timestamp("2026-08-05"), pd.Timestamp("2026-09-23")
r = df.pct_change(); w = r[(r.index > a) & (r.index <= b)]
import numpy as np
simple = (1 + w[TRAVEL].mean(axis=1)).prod() - 1
logm = np.exp(np.log1p(w[TRAVEL]).mean(axis=1).sum()) - 1
L.append(f"- Travel group ({' '.join(TRAVEL)}), equal weight, close {a.date()} to close {b.date()}: {simple*100:+.1f}% compounding the daily mean of simple returns; {logm*100:+.1f}% using the mean of daily log returns (the method in `reports/2026-12-15_first-pass/COMBINED_REPORT.md` line 323).")
L.append(f"- Disney over the same dates: {(df['DIS'].loc[b]/df['DIS'].loc[a]-1)*100:+.1f}%. SPY: {(df['SPY'].loc[b]/df['SPY'].loc[a]-1)*100:+.1f}%.")
open(os.path.join(HERE, "SOURCED_CHECKS.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
