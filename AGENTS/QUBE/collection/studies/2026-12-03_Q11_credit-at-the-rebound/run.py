#!/usr/bin/env python3
"""Q11, as defined in collection/QUESTIONS.md § Q11 (definition commit 66787de182, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q11_credit-at-the-rebound/run.py
Inputs: A1 yahoo_QQQ.csv (unadjusted Close); sources/yahoo_HYG.csv (Adj Close; pull.py). Joined on QQQ dates, so HYG's intraday 12/03 bar is unused.
"""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
q = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_QQQ.csv", index_col=0, parse_dates=True)["Close"].dropna()
h = pd.read_csv(HERE / "sources/yahoo_HYG.csv", index_col=0, parse_dates=True)["Adj Close"].dropna()
df = pd.concat([q.rename("q"), h.rename("h")], axis=1, sort=True).dropna()
q, h = df.q, df.h
hi252 = q.shift(1).rolling(252).max(); lo20_prior = q.shift(1).rolling(20).min(); lo20_incl = q.rolling(20).min()
h20 = (h / h.shift(20) - 1) * 100
sit = (q <= 0.90 * hi252) & (q >= 1.05 * lo20_prior) & h20.notna()
conf = sit & (h20 > 0); lags = sit & (h20 <= 0)
n = len(q); idx = q.index; v = q.values
elig = (np.arange(n) + 63 < n) & hi252.notna().values
def fwd(i, k): return v[i + k] / v[i] * 100 - 100
def decl(i, k): return bool((v[i + 1:i + k + 1] < lo20_incl.iloc[i]).any())
def episodes(mask):
    o, last = [], -10**9
    m = mask.values & elig
    for i in np.where(m)[0]:
        if i - last > 20: o.append(i); last = i
    return o, int(m.sum())
lines = []
def say(s=""): print(s); lines.append(s)
say(f"Q11 run. QQQ+HYG joined {idx[0].date()}..{idx[-1].date()}; eligible situation days to {idx[np.where(elig)[0][-1]].date()}")
st = {}
for nm, mask in (("CREDIT-LAGS", lags), ("CREDIT-CONFIRMS", conf), ("ALL-REBOUND", sit)):
    ep, days = episodes(mask)
    r21 = np.array([fwd(i, 21) for i in ep]); r63 = np.array([fwd(i, 63) for i in ep]); dc = np.array([decl(i, 63) for i in ep])
    st[nm] = (dc.mean() * 100, np.median(r63), len(ep), ep)
    say(f"\n{nm}: {len(ep)} episodes (from {days} days) | 21s median {np.median(r21):+.1f}% | 63s median {np.median(r63):+.1f}% (mean {r63.mean():+.1f}%), up {100*(r63>0).mean():.0f}% | another decline {dc.mean()*100:.0f}%")
for nm in ("CREDIT-LAGS", "CREDIT-CONFIRMS"):
    say(f"\n{nm} episodes (date, QQQ, % from 252-high, HYG 20s, 63s, decline):")
    for i in st[nm][3]:
        say(f"  {idx[i].date()} {v[i]:8.2f} {(v[i]/hi252.iloc[i]-1)*100:6.1f}% HYG {h20.iloc[i]:+5.2f}%  {fwd(i,63):+6.1f}%  {decl(i,63)}")
L, C, A = st["CREDIT-LAGS"], st["CREDIT-CONFIRMS"], st["ALL-REBOUND"]
gap = L[0] - C[0]; enough = L[2] >= 8 and C[2] >= 8
side = abs(L[0] - A[0]) >= 7.5 and np.sign(L[0] - A[0]) == np.sign(gap)
verdict = "TOO FEW TO SAY" if not enough else ("TESTED, INFORMATIVE" if abs(gap) >= 15 and side else "TESTED, NO EDGE")
say(f"\nPre-stated reading: decline rate CREDIT-LAGS {L[0]:.0f}% minus CREDIT-CONFIRMS {C[0]:.0f}% = {gap:+.0f} pts (need >= 15); episodes {L[2]} vs {C[2]} (need >= 8); LAGS vs ALL-REBOUND {L[0]-A[0]:+.0f} pts (need >= 7.5, same side: {side}) => {verdict}")
rg = L[1] - C[1]
say(f"Second reading (returns): 63s median LAGS {L[1]:+.1f}% minus CONFIRMS {C[1]:+.1f}% = {rg:+.1f} pts (need >= 5.0) => {'TOO FEW TO SAY' if not enough else ('TESTED, INFORMATIVE' if abs(rg) >= 5 else 'TESTED, NO EDGE')}")
t = n - 1
say(f"\nToday ({idx[t].date()}): QQQ {(v[t]/hi252.iloc[t]-1)*100:.1f}% from 252-high, {(v[t]/lo20_prior.iloc[t]-1)*100:+.1f}% vs prior-20 low; HYG 20s {h20.iloc[t]:+.2f}% -> {'CREDIT-CONFIRMS' if conf.iloc[t] else ('CREDIT-LAGS' if lags.iloc[t] else 'situation NOT MET')}")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
