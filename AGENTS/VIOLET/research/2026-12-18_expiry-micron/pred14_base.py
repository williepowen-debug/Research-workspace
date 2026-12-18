#!/usr/bin/env python3
"""Base rates for VIO-PRED-14: a VIX close at 20.00+ within the next 18 sessions (12/21 to 1/15), from a start of 16.5 to 18.5.
VIX: Cboe History (argv[1]), holiday phantoms dropped by matching S&P sessions (vendor)."""
import sys, numpy as np, pandas as pd, yfinance as yf, warnings
warnings.filterwarnings("ignore"); N = 18
v = pd.read_csv(sys.argv[1]); v.columns = [c.strip().upper() for c in v.columns]; v.index = pd.to_datetime(v.DATE); v = v.CLOSE.astype(float)
g = yf.Ticker("^GSPC").history(start="1990-01-01", auto_adjust=False).Close; g.index = g.index.tz_localize(None).normalize()
d = pd.DataFrame({"v": v, "g": g}).dropna()
d["hi"] = d.v[::-1].rolling(N).max()[::-1].shift(-1); d["lo"] = d.v[::-1].rolling(N).min()[::-1].shift(-1)
d["pk20"] = d.v.rolling(20).max()
def sp(m, gap=N):
    o, l = [], -99
    for i in np.where(m)[0]:
        if i - l >= gap: o.append(i); l = i
    return d.iloc[o].dropna(subset=["hi"])
b = d.v.between(16.5, 18.5)
f = lambda n, e: print(f"{n:<52} n {len(e):>3} | >=20 {np.mean(e.hi>=20):.0%} >=22 {np.mean(e.hi>=22):.0%} >=25 {np.mean(e.hi>=25):.0%} >=30 {np.mean(e.hi>=30):.0%} | <=15 {np.mean(e.lo<=15):.0%}")
f("start 16.5-18.5, non-overlapping", sp(b)); f("  since 2018", sp((b & (d.index >= "2018")).values))
f("  a close of 25+ in the prior 20 sessions", sp((b & (d.pk20 >= 25)).values)); f("  no close of 25+ in the prior 20", sp((b & (d.pk20 < 25)).values))
e = d[(d.index.month == 12) & (d.index.day >= 15) & (d.index.day <= 21) & d.v.between(16, 19.5)]; e = e.groupby(e.index.year).tail(1).dropna(subset=["hi"])
f("last session 12/15-12/21 with VIX 16-19.5, by year", e); print("  ", "; ".join(f"{i.date()} {x.v:.1f} hi {x.hi:.1f} lo {x.lo:.1f}" for i, x in e.iterrows()))
x = sp((b & (d.pk20 >= 25)).values); print("  after-spike starts:", "; ".join(f"{i.date()} {r.v:.1f} hi {r.hi:.1f}" for i, r in x.iterrows()))
