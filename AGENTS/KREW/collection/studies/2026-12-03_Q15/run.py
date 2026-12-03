#!/usr/bin/env python3
"""Q15 (QUESTIONS.md, commit 6516c5c018, before any outcome): broken 60-session low reclaim vs a volatility-matched, distance-matched control."""
import pathlib, pandas as pd, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
p = pd.read_csv(C / "volatility/source/KRE_ohlc.csv", parse_dates=["Date"]).set_index("Date").sort_index()
k = p.Close; r = ((p.Close + p.Dividends) / p.Close.shift(1) - 1)
rv = (r.rolling(21).std() * np.sqrt(252)).shift(0)  # 21 returns ending that day (known at its close)
low60 = k.shift(1).rolling(60).min(); n = len(k); kv = k.values
brk = (k < low60).values & (np.arange(n) >= 252)
ep, last = [], -10**9
for i in np.where(brk)[0]:
    if i - last > 20: ep.append(i); last = i
q10 = pd.read_csv(C / "studies/2026-12-03_Q10/cases.csv"); q10 = q10[q10.arm == "BREAK"]
assert [str(k.index[i].date()) for i in ep] == list(q10.day.astype(str)), "episode list differs from Q10"
excl = np.zeros(n, bool)
for i in ep: excl[i:i + 21] = True
elig = (np.arange(n) >= 252) & ~brk & ~excl
# forward max close within h sessions
def fmax(h):
    out = np.full(n, np.nan)
    for i in range(n - h): out[i] = kv[i + 1:i + 1 + h].max()
    return out
fm5, fm20 = fmax(5), fmax(20); rvv = rv.values
rows = []
for i in ep:
    lv = low60.iloc[i]; dist = lv / kv[i] - 1
    o = dict(day=k.index[i].date(), period="TEST" if k.index[i] <= pd.Timestamp("2018-12-31") else "HOLDOUT", close=round(kv[i], 2), level=round(lv, 2), dist_pct=round(dist * 100, 2), rv21=round(rvv[i] * 100, 1))
    for h, fm in ((5, fm5), (20, fm20)):
        o[f"break{h}"] = bool(fm[i] >= lv) if not np.isnan(fm[i]) else np.nan
        m = elig & ~np.isnan(fm) & (np.abs(rvv / rvv[i] - 1) <= 0.25)
        o[f"match{h}"] = float(np.mean(fm[m] >= kv[m] * (1 + dist))) if m.sum() else np.nan
        o[f"n_match{h}"] = int(m.sum())
    rows.append(o)
df = pd.DataFrame(rows); df.to_csv(HERE / "cases.csv", index=False)
print(f"{len(df)} BREAK episodes (same list as Q10); distance up to the broken level: median {df.dist_pct.median():.2f}%, range {df.dist_pct.min():.2f} to {df.dist_pct.max():.2f}%")
for per in ("TEST", "HOLDOUT", "ALL"):
    g = df if per == "ALL" else df[df.period == per]
    for h in (5, 20):
        b = g[f"break{h}"].dropna(); m = g.loc[b.index, f"match{h}"]
        print(f"{per:8s} {h:2d} sessions: BREAK reclaim {b.mean()*100:5.1f}% ({int(b.sum())}/{len(b)})  MATCH (same distance, same volatility) {m.mean()*100:5.1f}%  diff {(b.mean()-m.mean())*100:+5.1f} pts")
t = df[df.period == "TEST"]; h_ = df[df.period == "HOLDOUT"]
dT = (t.break5.mean() - t.match5.mean()) * 100; dH = (h_.break5.astype(float).mean() - h_.match5.mean()) * 100
lab = ("A LEVEL (TESTED, INFORMATIVE)" if (dT >= 15 and np.sign(dH) == np.sign(dT) and abs(dH) >= dT / 2) else "TESTED, NO EDGE (the line is the volatility)") if (len(t) >= 8 and len(h_) >= 8) else "TOO FEW TO SAY"
print(f"\nGRADED: RECLAIM5 BREAK minus MATCH: TEST {dT:+.1f} pts (n {len(t)}), HOLDOUT {dH:+.1f} (n {len(h_)}) -> {lab}")
# today's arithmetic
dist_today = 68.32 / 66.8 - 1; i = n - 1
m = elig & ~np.isnan(fm5) & (np.abs(rvv / rvv[i] - 1) <= 0.25)
print(f"\nFor reference, at $66.80 (an intraday figure, not the close): distance to $68.32 = {dist_today*100:.2f}%; at KRE's 12/02 21-session volatility ({rvv[i]*100:.1f}%), days at a similar volatility reached that distance within 5 sessions {np.mean(fm5[m] >= kv[m]*(1+dist_today))*100:.0f}% and within 20 {np.mean(fm20[elig & ~np.isnan(fm20) & (np.abs(rvv/rvv[i]-1)<=0.25)] >= kv[elig & ~np.isnan(fm20) & (np.abs(rvv/rvv[i]-1)<=0.25)]*(1+dist_today))*100:.0f}% (n {int(m.sum())})")
