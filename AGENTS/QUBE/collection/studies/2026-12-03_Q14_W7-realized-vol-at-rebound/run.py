#!/usr/bin/env python3
"""Q14 (W7), as defined in collection/QUESTIONS.md § Q14 (definition commit c5f2bea289, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q14_W7-realized-vol-at-rebound/run.py"""
import pathlib, numpy as np, pandas as pd
from scipy.stats import fisher_exact
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
c = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_NDX.csv", index_col=0, parse_dates=True)["Close"].dropna()
idx = c.index; v = c.values; n = len(c)
r = c.pct_change() * 100
rv = r.rolling(21).std() * np.sqrt(252)
rvv = rv.values
p90 = np.full(n, np.nan)
for i in range(n):
    prior = rvv[:i]; prior = prior[~np.isnan(prior)]
    if len(prior) >= 1000: p90[i] = np.percentile(prior, 90)
hi = c.shift(1).rolling(252).max(); lo20p = c.shift(1).rolling(20).min(); lo20i = c.rolling(20).min(); r20 = (c / c.shift(20) - 1) * 100
bub = (idx >= "1999-01-01") & (idx <= "2003-12-31")
sit = ((c <= 0.90 * hi) & (c >= 1.05 * lo20p)).values & (idx >= "1987-01-01") & ~bub & ~np.isnan(p90) & (np.arange(n) + 63 < n)
E, last = [], -10**9
for i in np.where(sit)[0]:
    if i - last > 20: E.append(i); last = i
def decl(i): return bool((v[i + 1:i + 64] < lo20i.iloc[i]).any())
def r63(i): return (v[i + 63] / v[i] - 1) * 100
dd = lambda i: (v[i] / hi.iloc[i] - 1) * 100
H = [i for i in E if rvv[i] >= p90[i]]; N = [i for i in E if rvv[i] < p90[i]]
lines = []
def say(s=""): print(s); lines.append(s)
say(f"Q14 run. ^NDX {idx[0].date()}..{idx[-1].date()} (A1); first eligible day (1,000 prior RV values, 1987+): {idx[np.where(~np.isnan(p90))[0][0]].date()}; ex 1999-2003")
def arm(nm, X):
    if not X: say(f"  {nm}: n=0"); return float("nan")
    b = np.mean([decl(i) for i in X]) * 100
    rv_after = [rvv[i + 21] for i in X]
    say(f"  {nm:11s}: n={len(X):2d} low broken {b:5.1f}% | 63s median {np.median([r63(i) for i in X]):+5.1f}%, up {100*np.mean([r63(i)>0 for i in X]):3.0f}% | RV21 at day median {np.median([rvv[i] for i in X]):.1f}% -> +21 {np.median(rv_after):.1f}%")
    return b
say(f"\nAll episodes: {len(E)}")
bh = arm("HIGH-VOL", H); bn = arm("NORMAL-VOL", N); ba = arm("ALL", E)
gap = bh - bn; enough = len(H) >= 8 and len(N) >= 8
side = abs(bh - ba) >= 7.5 and np.sign(bh - ba) == np.sign(gap)
verdict = "TOO FEW TO SAY" if not enough else ("TESTED, INFORMATIVE" if abs(gap) >= 15 and side else "TESTED, NO EDGE")
kh, kn = sum(decl(i) for i in H), sum(decl(i) for i in N)
p = fisher_exact([[kh, len(H) - kh], [kn, len(N) - kn]]).pvalue
say(f"Reading: HIGH minus NORMAL {gap:+.1f} pts (need |gap| >= 15); n {len(H)} vs {len(N)} (need >= 8); HIGH vs ALL {bh-ba:+.1f} (need >= 7.5, same side: {side}) => {verdict}; Fisher p {p:.3f}")
mh, mn = np.median([r63(i) for i in H]), np.median([r63(i) for i in N])
say(f"Second reading (returns): 63s median HIGH {mh:+.1f}% minus NORMAL {mn:+.1f}% = {mh-mn:+.1f} pts (need >= 5) => {'TOO FEW TO SAY' if not enough else ('TESTED, INFORMATIVE' if abs(mh-mn) >= 5 else 'TESTED, NO EDGE')}")
say("\nPre-stated description (a): episodes 10-15% under the 252-session high")
arm("HIGH-VOL", [i for i in H if -15 < dd(i) <= -10]); arm("NORMAL-VOL", [i for i in N if -15 < dd(i) <= -10])
say("Pre-stated description (b): placebo, same episodes split by rebound age")
arm("YOUNG", [i for i in E if r20.iloc[i] <= 0]); arm("OLDER", [i for i in E if r20.iloc[i] > 0])
say("  HIGH-VOL within OLDER only / within YOUNG only:")
arm("HIGH&OLDER", [i for i in H if r20.iloc[i] > 0]); arm("NORM&OLDER", [i for i in N if r20.iloc[i] > 0])
arm("HIGH&YOUNG", [i for i in H if r20.iloc[i] <= 0]); arm("NORM&YOUNG", [i for i in N if r20.iloc[i] <= 0])
say("\nEpisodes (date, arm, dd252, r20, RV21, p90, broken, r63):")
for i in E:
    say(f"  {idx[i].date()} {'HIGH' if rvv[i] >= p90[i] else 'NORM'} {dd(i):6.1f}% {r20.iloc[i]:+6.2f}% RV {rvv[i]:5.1f} p90 {p90[i]:5.1f} {decl(i)!s:5} {r63(i):+6.1f}%")
t = n - 1
say(f"\nToday ({idx[t].date()}): ^NDX RV21 {rvv[t]:.1f}% vs prior-90th {p90[t]:.1f}% -> {'HIGH' if rvv[t] >= p90[t] else 'NORMAL'}; dd252 {dd(t):.1f}%; r20 {r20.iloc[t]:+.2f}%")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
