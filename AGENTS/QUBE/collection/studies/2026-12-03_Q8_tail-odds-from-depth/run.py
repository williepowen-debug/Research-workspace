#!/usr/bin/env python3
"""Q8, as defined in collection/QUESTIONS.md § Q8 and the wave-1 common frame (definition commit 66787de182, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q8_tail-odds-from-depth/run.py
"""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
c = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_NDX.csv", index_col=0, parse_dates=True)["Close"].dropna()
n = len(c); idx = c.index; v = c.values
dd = (c / c.cummax() - 1) * 100
lo21_prior = c.shift(1).rolling(21).min(); lo63_incl = c.rolling(63).min()
bub = (idx >= "1999-01-01") & (idx <= "2003-12-31")
elig = (idx >= "1987-01-01") & ~bub & (np.arange(n) + 63 < n)
base = elig & (dd > -15).values & (dd <= -10).values
reb = base & (c >= 1.08 * lo21_prior).values
non = base & ~reb
H = 63
def out(i):
    w = v[i + 1:i + H + 1]
    return dict(f10=bool((w <= 0.90 * v[i]).any()), newlow=bool((w < lo63_incl.iloc[i]).any()),
                worst=(w.min() / v[i] - 1) * 100, r63=(v[i + H] / v[i] - 1) * 100)
def episodes(mask):
    out_, last = [], -10**9
    for i in np.where(mask)[0]:
        if i - last > 20: out_.append(i); last = i
    return out_
lines = []
def say(s=""): print(s); lines.append(s)
say(f"Q8 run. ^NDX {idx[0].date()}..{idx[-1].date()} (Yahoo, A1); eligible 1987+, ex 1999-2003 situation days, last eligible {idx[np.where(elig)[0][-1]].date()}")
res = {}
for name, mask in (("BASE", base), ("REBOUND", reb), ("NON-REBOUND", non), ("DRIFT", elig)):
    days = list(np.where(mask)[0]); ep = episodes(mask)
    D = pd.DataFrame([out(i) for i in days]); E = pd.DataFrame([out(i) for i in ep])
    res[name] = (days, ep, D, E)
    say(f"\n{name}: {len(days)} days (overlapping), {len(ep)} episodes")
    for lab, X in (("days", D), ("episodes", E)):
        say(f"  {lab:8s}: further 10% fall {100*X.f10.mean():4.0f}% | new low {100*X.newlow.mean():4.0f}% | worst close median {X.worst.median():+6.1f}%, 10th pctile {X.worst.quantile(.1):+6.1f}% | 63s median {X.r63.median():+5.1f}%, up {100*(X.r63>0).mean():3.0f}%")
say("\nREBOUND episodes (date, dd, close vs 21s low, f10, newlow, worst, r63):")
for i in res["REBOUND"][1]:
    o = out(i); say(f"  {idx[i].date()} dd {dd.iloc[i]:6.1f}% +{(v[i]/lo21_prior.iloc[i]-1)*100:4.1f}%  {o['f10']!s:5} {o['newlow']!s:5} {o['worst']:+6.1f}% {o['r63']:+6.1f}%")
# pre-stated reading
R, N, B = res["REBOUND"], res["NON-REBOUND"], res["BASE"]
rr, rn, rb = R[2].f10.mean() * 100, N[2].f10.mean() * 100, B[2].f10.mean() * 100
gap = rr - rn; enough = len(R[1]) >= 8 and len(N[1]) >= 8
side = abs(rr - rb) >= 5 and np.sign(rr - rb) == np.sign(gap)
verdict = "TOO FEW TO SAY" if not enough else ("TESTED, INFORMATIVE" if abs(gap) >= 10 and side else "TESTED, NO EDGE")
say(f"\nPre-stated reading (days' rates): further-10% REBOUND {rr:.0f}% vs NON-REBOUND {rn:.0f}% = {gap:+.0f} pts (need >= 10); episodes {len(R[1])} vs {len(N[1])} (need >= 8); REBOUND vs BASE {rr-rb:+.0f} pts (need >= 5, same side: {side}) => {verdict}")
er, en = R[3].f10.mean() * 100, N[3].f10.mean() * 100
say(f"  same on episodes: REBOUND {er:.0f}% vs NON-REBOUND {en:.0f}% = {er-en:+.0f} pts (description)")
# QUB-01 line in base-rate terms (description only)
k = 30; thr = 650.00 / 666.26
for name in ("BASE", "REBOUND", "DRIFT"):
    days = [i for i in res[name][0] if i + k < n]; ep = [i for i in res[name][1] if i + k < n]
    sd = np.mean([v[i + k] / v[i] >= thr for i in days]) * 100; se = np.mean([v[i + k] / v[i] >= thr for i in ep]) * 100
    say(f"QUB-01 line (close 30 sessions later >= {thr*100:.2f}% of the day's close): {name} days {sd:.0f}% (n={len(days)}), episodes {se:.0f}% (n={len(ep)})")
t = n - 1
say(f"\nToday ({idx[t].date()}): ^NDX {v[t]:.2f}, dd {dd.iloc[t]:.1f}%, vs prior-21 low +{(v[t]/lo21_prior.iloc[t]-1)*100:.1f}% -> BASE {(-15 < dd.iloc[t] <= -10)}, REBOUND {bool(v[t] >= 1.08*lo21_prior.iloc[t]) and (-15 < dd.iloc[t] <= -10)}")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
