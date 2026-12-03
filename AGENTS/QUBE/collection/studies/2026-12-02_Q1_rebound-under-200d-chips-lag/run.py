#!/usr/bin/env python3
"""Q1 study, exactly as defined in collection/QUESTIONS.md § Q1 (definition commit e10869ac25, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-02_Q1_rebound-under-200d-chips-lag/run.py
"""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
A1 = ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources"
cl = lambda t: pd.read_csv(A1 / f"yahoo_{t}.csv", index_col=0, parse_dates=True)["Close"].dropna()
df = pd.concat([cl("QQQ").rename("q"), cl("SMH").rename("m")], axis=1).dropna()
q = df.q
hi252 = q.shift(1).rolling(252).max(); lo20_prior = q.shift(1).rolling(20).min(); lo20_incl = q.rolling(20).min()
sma200 = q.rolling(200).mean(); rs = df.m / df.q; rs20 = (rs / rs.shift(20) - 1) * 100
a = q <= 0.90 * hi252; b = q >= 1.05 * lo20_prior; c = q < sma200
lag = a & b & c & (rs20 <= -3); lead = a & b & c & (rs20 >= 0); allr = a & b & c
H = {21: 21, 63: 63}; n = len(q); idx = q.index
def fwd(i, h): return q.iloc[i + h] / q.iloc[i] * 100 - 100
def decl(i, h): return bool((q.iloc[i + 1:i + h + 1] < lo20_incl.iloc[i]).any())
elig = (idx >= "2004-01-01") & (np.arange(n) + 63 < n)
def episodes(mask):
    m = mask & elig; out, last = [], -10**9
    for i in np.where(m)[0]:
        if i - last > 20: out.append(i); last = i
    return out, int(m.sum())
lines = []
def say(s): print(s); lines.append(s)
say(f"Q1 run. Data {idx[0].date()}..{idx[-1].date()} (QQQ, SMH unadjusted Yahoo); eligible situation days 2004-01-02..{idx[n-64].date()}")
res = {}
for name, mask in (("CHIPS-LAG", lag), ("LEAD", lead), ("ALL-REBOUND", allr), ("DRIFT-DEPTH", a), ("DRIFT", pd.Series(True, index=idx))):
    if name.startswith("DRIFT"):
        ii = list(np.where(mask & elig)[0]); ep = ii; days = len(ii)
    else:
        ep, days = episodes(mask)
    r = {h: np.array([fwd(i, h) for i in ep]) for h in (21, 63)}; d = {h: np.array([decl(i, h) for i in ep]) for h in (21, 63)}
    res[name] = (ep, r, d)
    kind = "days (overlapping)" if name.startswith("DRIFT") else f"episodes (from {days} days)"
    say(f"\n{name}: n={len(ep)} {kind}")
    for h in (21, 63):
        say(f"  {h} sessions: return median {np.median(r[h]):+.1f}%, up {100*(r[h]>0).mean():.0f}%; another decline (rebound low broken) {100*d[h].mean():.0f}%")
say("\nCHIPS-LAG episodes:")
for i in res["CHIPS-LAG"][0]:
    say(f"  {idx[i].date()} QQQ {q.iloc[i]:.2f} ({(q.iloc[i]/hi252.iloc[i]-1)*100:.1f}% from 252-high), SMH/QQQ 20s {rs20.iloc[i]:+.1f}% -> 63s {fwd(i,63):+.1f}%, decline {decl(i,63)}")
say("LEAD episodes:")
for i in res["LEAD"][0]:
    say(f"  {idx[i].date()} QQQ {q.iloc[i]:.2f}, SMH/QQQ 20s {rs20.iloc[i]:+.1f}% -> 63s {fwd(i,63):+.1f}%, decline {decl(i,63)}")
L, E = res["CHIPS-LAG"], res["LEAD"]
gap = 100 * (L[2][63].mean() - E[2][63].mean()); enough = len(L[0]) >= 8 and len(E[0]) >= 8
verdict = "TESTED, INFORMATIVE" if enough and abs(gap) >= 15 else ("TESTED, NO EDGE" if enough else "TOO FEW TO SAY")
say(f"\nPre-stated reading: 63-session decline rate CHIPS-LAG minus LEAD = {gap:+.0f} points; episodes {len(L[0])} vs {len(E[0])} (need >= 8 each, gap >= 15) => {verdict}")
today = idx[-1]
say(f"Today ({today.date()}): a={bool(a.iloc[-1])} b={bool(b.iloc[-1])} c={bool(c.iloc[-1])} SMH/QQQ 20s {rs20.iloc[-1]:+.2f}% -> situation {'MET' if lag.iloc[-1] else 'NOT MET'}; rebound low to break = {lo20_incl.iloc[-1]:.2f}")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
