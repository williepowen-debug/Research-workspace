#!/usr/bin/env python3
"""Q15 (W6), as defined in collection/QUESTIONS.md § Q15 (definition commit c5f2bea289, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q15_W6-qqq-vs-spy-lag/run.py"""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
S = ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources"
ld = lambda t: pd.read_csv(S / f"yahoo_{t}.csv", index_col=0, parse_dates=True)["Adj Close"].dropna()
df = pd.concat([ld("QQQ").rename("q"), ld("SPY").rename("s")], axis=1, sort=True).dropna()
df = df[df.index >= "2004-01-02"]
rat = df.q / df.s; idx = df.index; n = len(df)
lag = (rat / rat.shift(63) - 1) * 100
nxt = (rat.shift(-63) / rat - 1) * 100; qn = (df.q.shift(-63) / df.q - 1) * 100
lv = lag.values; p20 = np.full(n, np.nan)
for i in range(n):
    pr = lv[:i]; pr = pr[~np.isnan(pr)]
    if len(pr) >= 500: p20[i] = np.percentile(pr, 20)
elig = ~np.isnan(p20) & nxt.notna().values
sit = elig & (lv <= p20)
E, last = [], -10**9
for i in np.where(sit)[0]:
    if i - last > 20: E.append(i); last = i
lines = []
def say(s=""): print(s); lines.append(s)
say(f"Q15 run. QQQ, SPY adjusted (A1) {idx[0].date()}..{idx[-1].date()}; eligible {idx[np.where(elig)[0][0]].date()}..{idx[np.where(elig)[0][-1]].date()}")
e = np.array([nxt.iloc[i] for i in E]); d = nxt.values[elig]
med_e, med_d = np.median(e), np.median(d)
diff = med_e - med_d; share = np.mean(np.sign(e - med_d) == np.sign(diff)) * 100
verdict = "TESTED, INFORMATIVE" if abs(diff) >= 2.0 and len(E) >= 8 and share >= 65 else "TESTED, NO EDGE"
say(f"Episodes: {len(E)} (from {int(sit.sum())} days) | next-63 QQQ/SPY median {med_e:+.2f}% (mean {e.mean():+.2f}%), QQQ beat SPY in {100*np.mean(e>0):.0f}% | QQQ own next-63 median {np.median([qn.iloc[i] for i in E]):+.1f}%")
say(f"DRIFT: {elig.sum()} days | next-63 QQQ/SPY median {med_d:+.2f}%, QQQ beat SPY {100*np.mean(d>0):.0f}% | QQQ own next-63 median {np.nanmedian(qn.values[elig]):+.1f}%")
say(f"Reading: episodes minus DRIFT {diff:+.2f} pts (need |diff| >= 2.0); n {len(E)} (need >= 8); {share:.0f}% of episodes on that side of DRIFT's median (need >= 65%) => {verdict}")
say("\nEpisodes (date, lag63, prior p20, next-63 rel, QQQ next-63):")
for i in E:
    say(f"  {idx[i].date()} {lv[i]:+6.2f}% p20 {p20[i]:+6.2f}%  {nxt.iloc[i]:+6.2f}%  {qn.iloc[i]:+6.1f}%")
t = n - 1
pt = np.percentile(lv[~np.isnan(lv)][:-1], 20)
say(f"\nToday ({idx[t].date()}): lag63 {lv[t]:+.2f}% vs prior-20th {pt:+.2f}% -> {'MET' if lv[t] <= pt else 'NOT MET'}")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
