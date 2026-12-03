#!/usr/bin/env python3
"""Rung 0 of THESIS.md § 2: KRE's unconditional touch rates since 2012-01-01 from the latest settled close.
Usage (repo root): .venv/bin/python -I AGENTS/KREW/collection/odds/base_odds.py [horizon_sessions] [level ...]
Default: 19 sessions; levels 65, 60, 68.32. A level below the close is a fall, above it a rise; 'reached' = at some close."""
import sys, pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
H = int(sys.argv[1]) if len(sys.argv) > 1 else 19
LV = [float(x) for x in sys.argv[2:]] or [65.0, 60.0, 68.32]
c = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True).Close.dropna()
last, ld = c.iloc[-1], c.index[-1]
rv = c.pct_change().rolling(21).std() * np.sqrt(252) * 100; rv_now = rv.iloc[-1]
s = c.loc["2012-01-01":]; v = s.values; n = len(v)
fmin = np.array([v[i + 1:i + H + 1].min() if i + H < n else np.nan for i in range(n)])
fmax = np.array([v[i + 1:i + H + 1].max() if i + H < n else np.nan for i in range(n)])
ok = ~np.isnan(fmin); rvs = rv.reindex(s.index).values; vm = ok & (np.abs(rvs - rv_now) <= 0.25 * rv_now)
print(f"KRE settled close {last:.2f} on {ld.date()}; 21-session realized volatility {rv_now:.1f}; horizon {H} sessions; windows since 2012: {ok.sum()} (volatility-matched {vm.sum()})")
for L in LV:
    d = L / last - 1
    hit = (fmin / v - 1 <= d) if d < 0 else (fmax / v - 1 >= d)
    print(f"  {L:.2f} ({d:+.2%}): unconditional {hit[ok].mean():.1%} | volatility-matched {hit[vm].mean():.1%}")
