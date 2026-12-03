#!/usr/bin/env python3
"""Q12 holdout, as defined in collection/QUESTIONS.md § Q12 (definition commit c133f09e5e, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q12_holdout-rebound-age/run.py
Reads ^NDX only through 2007-04-10 for situation days (forward windows run at most 63 sessions past that)."""
import pathlib, numpy as np, pandas as pd
from scipy.stats import fisher_exact
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
c = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_NDX.csv", index_col=0, parse_dates=True)["Close"].dropna()
c = c[c.index <= "2007-07-31"]   # situation days end 2007-04-10; windows need <= 63 sessions after
idx = c.index; v = c.values; n = len(c)
hi = c.shift(1).rolling(252).max(); lo20p = c.shift(1).rolling(20).min(); lo20i = c.rolling(20).min(); r20 = (c / c.shift(20) - 1) * 100
sit = ((c <= 0.90 * hi) & (c >= 1.05 * lo20p) & r20.notna()).values & (idx <= "2007-04-10") & (np.arange(n) + 63 < n)
bub = (idx >= "1999-01-01") & (idx <= "2003-12-31")
def decl(i): return bool((v[i + 1:i + 64] < lo20i.iloc[i]).any())
def r63(i): return (v[i + 63] / v[i] - 1) * 100
def episodes(mask):
    o, last = [], -10**9
    for i in np.where(mask)[0]:
        if i - last > 20: o.append(i); last = i
    return o
lines = []
def say(s=""): print(s); lines.append(s)
say(f"Q12 run. ^NDX {idx[0].date()}..{idx[-1].date()} read (situation days to 2007-04-10)")
for lab, mask in (("PRIMARY (ex 1999-2003)", sit & ~bub), ("SECONDARY (incl 1999-2003)", sit)):
    E = episodes(mask)
    Y = [i for i in E if r20.iloc[i] <= 0]; O = [i for i in E if r20.iloc[i] > 0]
    ry, ro, ra = (100 * np.mean([decl(i) for i in X]) if X else float("nan") for X in (Y, O, E))
    say(f"\n{lab}: {len(E)} episodes; first situation day {idx[E[0]].date() if E else '-'}")
    for nm, X, r in (("YOUNG", Y, ry), ("OLDER", O, ro), ("ALL", E, ra)):
        say(f"  {nm:5s}: n={len(X):2d} low broken {r:5.1f}% | 63s median {np.median([r63(i) for i in X]) if X else float('nan'):+.1f}%")
    for i in E:
        say(f"    {idx[i].date()} {'YOUNG' if r20.iloc[i] <= 0 else 'OLDER'} r20 {r20.iloc[i]:+6.2f}% dd252 {(v[i]/hi.iloc[i]-1)*100:6.1f}% broken {decl(i)!s:5} r63 {r63(i):+6.1f}%")
    enough = len(Y) >= 8 and len(O) >= 8
    gap = ry - ro
    verdict = "TOO FEW TO SAY" if not enough else ("TESTED, INFORMATIVE" if gap >= 15 and ry - ra >= 7.5 else "TESTED, NO EDGE")
    by, bo = sum(decl(i) for i in Y), sum(decl(i) for i in O)
    p = fisher_exact([[by, len(Y) - by], [bo, len(O) - bo]]).pvalue if Y and O else float("nan")
    say(f"  Reading: YOUNG minus OLDER {gap:+.1f} pts (need >= +15); n {len(Y)} vs {len(O)} (need >= 8); YOUNG minus ALL {ry-ra:+.1f} (need >= +7.5) => {verdict}; Fisher p {p:.3f}")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
