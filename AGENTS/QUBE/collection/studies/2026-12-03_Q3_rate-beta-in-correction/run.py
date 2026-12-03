#!/usr/bin/env python3
"""Q3 study, exactly as defined in collection/QUESTIONS.md § Q3 incl. its run specification
(definition commit b0afd0fa33, 2026-12-03 12:10 ET, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q3_rate-beta-in-correction/run.py
"""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
C = ROOT / "AGENTS/QUBE/collection"
q = pd.read_csv(C / "2026-12-02_A1_price-history/sources/yahoo_QQQ.csv", index_col=0, parse_dates=True)["Close"].dropna()
y = pd.read_csv(C / "studies/2026-12-02_SET2C_relationships/sources/fred_DGS10.csv", index_col=0, parse_dates=True).iloc[:, 0].dropna()
# beta: REL-QUB-007 method (relationships/2026-12-02/build.py)
j = pd.concat([q.pct_change() * 100, y.diff() * 100], axis=1, keys=["qqq_pct", "dy_bp"]).dropna()
j = j[j.index >= "2004-01-01"]
beta = (j.qqq_pct.rolling(63).cov(j.dy_bp) / j.dy_bp.rolling(63).var()).reindex(q.index)
hi252 = q.shift(1).rolling(252).max(); lo20_incl = q.rolling(20).min()
depth = q <= 0.90 * hi252
pos = depth & (beta > 0); neg = depth & (beta < 0)
n = len(q); idx = q.index
elig = beta.notna() & (np.arange(n) + 63 < n)
def fwd(i, h): return q.iloc[i + h] / q.iloc[i] * 100 - 100
def decl(i, h): return bool((q.iloc[i + 1:i + h + 1] < lo20_incl.iloc[i]).any())
def episodes(mask):
    m = mask & elig; out, last = [], -10**9
    for i in np.where(m)[0]:
        if i - last > 20: out.append(i); last = i
    return out, int(m.sum())
lines = []
def say(s=""): print(s); lines.append(s)
first = idx[np.where(elig)[0][0]].date(); lastel = idx[np.where(elig)[0][-1]].date()
say(f"Q3 run. QQQ {idx[0].date()}..{idx[-1].date()} (Yahoo unadjusted, A1); DGS10 {y.index[0].date()}..{y.index[-1].date()} (FRED); eligible situation days {first}..{lastel}")
res = {}
for name, mask in (("POS-BETA", pos), ("NEG-BETA", neg), ("DRIFT-DEPTH", depth), ("DRIFT", pd.Series(True, index=idx))):
    if name.startswith("DRIFT"):
        ep = list(np.where(mask & elig)[0]); days = len(ep)
    else:
        ep, days = episodes(mask)
    r = {h: np.array([fwd(i, h) for i in ep]) for h in (21, 63)}; d = {h: np.array([decl(i, h) for i in ep]) for h in (21, 63)}
    res[name] = (ep, r, d)
    kind = "days (overlapping)" if name.startswith("DRIFT") else f"episodes (from {days} days)"
    say(f"\n{name}: n={len(ep)} {kind}")
    for h in (21, 63):
        say(f"  {h} sessions: return median {np.median(r[h]):+.1f}%, mean {r[h].mean():+.1f}%, up {100*(r[h]>0).mean():.0f}%; another decline {100*d[h].mean():.0f}%")
for name in ("POS-BETA", "NEG-BETA"):
    say(f"\n{name} episodes (date, close, % from 252-high, beta %/bp, 21s, 63s, decline63):")
    for i in res[name][0]:
        say(f"  {idx[i].date()} {q.iloc[i]:8.2f} {(q.iloc[i]/hi252.iloc[i]-1)*100:6.1f}% beta {beta.iloc[i]:+.3f}  {fwd(i,21):+6.1f}% {fwd(i,63):+6.1f}%  {decl(i,63)}")
say("\nBy era (description only, no test):")
for name in ("POS-BETA", "NEG-BETA"):
    ep, r, d = res[name]
    for lo, hi in (("2004", "2012-12-31"), ("2013", "2026-12-31")):
        k = [t for t, i in enumerate(ep) if lo <= str(idx[i].date()) <= hi]
        if k: say(f"  {name} {lo}-{hi[:4]}: n={len(k)}, 63s median {np.median(r[63][k]):+.1f}%, up {100*(r[63][k]>0).mean():.0f}%, decline {100*d[63][k].mean():.0f}%")
        else: say(f"  {name} {lo}-{hi[:4]}: n=0")
P, N, D = res["POS-BETA"], res["NEG-BETA"], res["DRIFT-DEPTH"]
mp, mn, md = np.median(P[1][63]), np.median(N[1][63]), np.median(D[1][63])
gap = mp - mn; enough = len(P[0]) >= 8 and len(N[0]) >= 8
drift_ok = abs(mp - md) >= 2.5 and np.sign(mp - md) == np.sign(gap)
if not enough: verdict = "TOO FEW TO SAY"
elif abs(gap) >= 5.0 and drift_ok: verdict = "TESTED, INFORMATIVE"
else: verdict = "TESTED, NO EDGE"
say(f"\nPre-stated reading (returns): median 63s POS {mp:+.1f}% minus NEG {mn:+.1f}% = {gap:+.1f} pts (need |gap| >= 5.0); episodes {len(P[0])} vs {len(N[0])} (need >= 8 each); POS vs DRIFT-DEPTH {md:+.1f}%: {mp-md:+.1f} pts (need >= 2.5, same side as gap: {drift_ok}) => {verdict}")
dg = 100 * (P[2][63].mean() - N[2][63].mean())
v2 = "TOO FEW TO SAY" if not enough else ("TESTED, INFORMATIVE" if abs(dg) >= 15 else "TESTED, NO EDGE")
say(f"Second reading ('another decline', Q1's rule): POS minus NEG = {dg:+.0f} points (need |gap| >= 15, 8 each) => {v2}")
t = idx[-1]
say(f"\nToday ({t.date()}): close {q.iloc[-1]:.2f}, {(q.iloc[-1]/hi252.iloc[-1]-1)*100:.1f}% from 252-high, beta {beta.iloc[-1]:+.3f} (last beta date {beta.dropna().index[-1].date()}) -> POS-BETA situation {'MET' if pos.iloc[-1] else 'NOT MET'}")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
