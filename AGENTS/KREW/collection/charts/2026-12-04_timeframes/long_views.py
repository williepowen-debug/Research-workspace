"""The evidence-ranked long-horizon views (QUBE's 12/04 list, relayed by Will 20:21 ET) applied to KRE. Descriptive readings only: no outcome is read, nothing is tested.
Input: collection/prices/KRE.csv (Yahoo daily, unadjusted closes + dividends). Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-04_timeframes/long_views.py"""
import pandas as pd, numpy as np
k = pd.read_csv("AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True); c = k.Close
tr = ((c + k.Dividends.fillna(0)) / c.shift()).fillna(1).cumprod()
r = lambda x: round(float(x), 2)
a = c[c.index <= c.index[-1] - pd.DateOffset(years=1)].index[-1]
print("12-month trend: close", a.date(), r(c[a]), "-> 2026-12-04", r(c.iloc[-1]), "price", r((c.iloc[-1]/c[a]-1)*100), "% ; with dividends", r((tr.iloc[-1]/tr[a]-1)*100), "%")
# 12-month trend sign at each month end (total return), last 36 months
me = tr.resample("ME").last(); m12 = (me / me.shift(12) - 1) * 100
mc = c.resample("ME").last(); s10 = mc.rolling(10).mean()
df = pd.DataFrame({"close": mc.round(2), "avg10": s10.round(2), "above10": mc > s10, "tr12m%": m12.round(1)}).iloc[-37:]
print(df.to_string())
# runs: when did each reading last change
def last_flip(s):
    s = s.dropna(); ch = s.ne(s.shift()); return s[ch].index[-1].date(), bool(s.iloc[-1])
print("12-month trend positive now:", bool(m12.iloc[-1] > 0), "; last sign change at month-end", last_flip(m12 > 0))
print("above 10-month avg now (Dec partial):", bool(c.iloc[-1] > s10.iloc[-2]), "; Nov month-end above:", bool(mc.iloc[-2] > s10.iloc[-2]))
print("12-month TR at Nov month-end", r(m12.iloc[-2]), "% ; months of 2026 below 10-month avg:", [d.strftime("%b") for d in mc["2026"].index if mc[d] < s10[d]])
# how far price must fall for the 12-month trend to turn negative by year-end: close a year before 12/31
b = c[c.index <= pd.Timestamp("2025-12-31")].index[-1]; print("12-month price trend turns negative at the 12/31 close if KRE closes under", r(c[b]), "(the 12/31/2025 close); now", r((c[b]/c.iloc[-1]-1)*100), "% away")
