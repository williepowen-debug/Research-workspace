#!/usr/bin/env python3
"""Q9, as defined in collection/QUESTIONS.md § Q9 and the wave-1 common frame (definition commit 66787de182, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q9_trailing-12m-at-depth/run.py
"""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
c = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_NDX.csv", index_col=0, parse_dates=True)["Close"].dropna()
n = len(c); idx = c.index; v = c.values
dd = (c / c.cummax() - 1) * 100; t12 = (c / c.shift(252) - 1) * 100
bub = (idx >= "1999-01-01") & (idx <= "2003-12-31")
elig = (idx >= "1987-01-01") & ~bub & (np.arange(n) + 63 < n) & t12.notna().values
base = elig & (dd > -15).values & (dd <= -10).values
pos = base & (t12 > 0).values; neg = base & (t12 <= 0).values
def out(i):
    w = v[i + 1:i + 64]
    return dict(r21=(v[i + 21] / v[i] - 1) * 100, r63=(v[i + 63] / v[i] - 1) * 100, f10=bool((w <= 0.90 * v[i]).any()))
def episodes(mask):
    o, last = [], -10**9
    for i in np.where(mask)[0]:
        if i - last > 20: o.append(i); last = i
    return o
lines = []
def say(s=""): print(s); lines.append(s)
say(f"Q9 run. ^NDX {idx[0].date()}..{idx[-1].date()} (Yahoo, A1); eligible 1987+ ex 1999-2003, trailing 252-session return required")
res = {}
for name, mask in (("BASE", base), ("POS12", pos), ("NEG12", neg), ("DRIFT", elig)):
    days = list(np.where(mask)[0]); ep = episodes(mask)
    D = pd.DataFrame([out(i) for i in days]); E = pd.DataFrame([out(i) for i in ep]); res[name] = (days, ep, D, E)
    say(f"\n{name}: {len(days)} days, {len(ep)} episodes")
    for lab, X in (("days", D), ("episodes", E)):
        say(f"  {lab:8s}: 21s median {X.r21.median():+5.1f}% up {100*(X.r21>0).mean():3.0f}% | 63s median {X.r63.median():+5.1f}% up {100*(X.r63>0).mean():3.0f}% | further 10% fall {100*X.f10.mean():3.0f}%")
say("\nFiner bins of trailing 12-month return, BASE days (description):")
for lo, hi, lab in ((-1e9, -10, "<= -10%"), (-10, 0, "-10% to 0"), (0, 10, "0 to +10%"), (10, 1e9, "> +10%")):
    m = base & (t12 > lo).values & (t12 <= hi).values
    days = list(np.where(m)[0]); ep = episodes(m)
    if days:
        X = pd.DataFrame([out(i) for i in days]); E = pd.DataFrame([out(i) for i in ep])
        yrs = sorted({idx[i].year for i in ep})
        say(f"  {lab:10s}: {len(days):4d} days, {len(ep):3d} episodes | 63s median days {X.r63.median():+5.1f}% (ep {E.r63.median():+5.1f}%), up {100*(X.r63>0).mean():3.0f}% | f10 days {100*X.f10.mean():3.0f}% ep {100*E.f10.mean():3.0f}% (ep f10 added after the first run, description) | episode years {yrs}")
    else:
        say(f"  {lab:10s}: none")
P, N, B = res["POS12"], res["NEG12"], res["BASE"]
mp, mn, mb = P[2].r63.median(), N[2].r63.median(), B[2].r63.median()
t = n - 1; today_pos = t12.iloc[t] > 0
arm = mp if today_pos else mn
gap = mp - mn; enough = len(P[1]) >= 8 and len(N[1]) >= 8
side = abs(arm - mb) >= 2.5 and np.sign(arm - mb) == np.sign(gap if today_pos else -gap)
verdict = "TOO FEW TO SAY" if not enough else ("TESTED, INFORMATIVE" if abs(gap) >= 5.0 and side else "TESTED, NO EDGE")
say(f"\nPre-stated reading: 63s median (days) POS12 {mp:+.1f}% minus NEG12 {mn:+.1f}% = {gap:+.1f} pts (need >= 5.0); episodes {len(P[1])} vs {len(N[1])} (need >= 8); today's arm ({'POS12' if today_pos else 'NEG12'}) vs BASE {mb:+.1f}%: {arm-mb:+.1f} pts (need >= 2.5, same side: {side}) => {verdict}")
say(f"  episodes' medians (description): POS12 {P[3].r63.median():+.1f}% vs NEG12 {N[3].r63.median():+.1f}%")
say(f"\nToday ({idx[t].date()}): ^NDX trailing 252-session return {t12.iloc[t]:+.2f}%, dd {dd.iloc[t]:.1f}%")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
