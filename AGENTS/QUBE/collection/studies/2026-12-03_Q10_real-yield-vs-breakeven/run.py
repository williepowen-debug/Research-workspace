#!/usr/bin/env python3
"""Q10, as defined in collection/QUESTIONS.md § Q10 (definition commit 66787de182, before this run).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q10_real-yield-vs-breakeven/run.py
Inputs: A1 yahoo_QQQ.csv; sources/fred_DFII10.csv and fred_T10YIE.csv (pull.py).
"""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
q = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_QQQ.csv", index_col=0, parse_dates=True)["Close"].dropna()
rd = lambda s: pd.read_csv(HERE / "sources" / f"fred_{s}.csv", index_col=0, parse_dates=True).iloc[:, 0].dropna()
r, b = rd("DFII10"), rd("T10YIE")
j = pd.concat([q.pct_change() * 100, r.diff() * 100, b.diff() * 100], axis=1, keys=["y", "r", "b"], sort=True).dropna()
j = j[j.index >= "2004-01-01"]
W = 63
m = j.rolling(W).mean(); crr = j.r.rolling(W).var(); cbb = j.b.rolling(W).var(); crb = j.r.rolling(W).cov(j.b)
cry = j.r.rolling(W).cov(j.y); cby = j.b.rolling(W).cov(j.y)
det = crr * cbb - crb ** 2
beta_r = ((cbb * cry - crb * cby) / det).reindex(q.index); beta_b = ((crr * cby - crb * cry) / det).reindex(q.index)
hi252 = q.shift(1).rolling(252).max(); lo20_incl = q.rolling(20).min()
depth = q <= 0.90 * hi252
n = len(q); idx = q.index; v = q.values
elig = (beta_r.notna() & beta_b.notna()).values & (np.arange(n) + 63 < n)
def fwd(i, h): return v[i + h] / v[i] * 100 - 100
def decl(i, h): return bool((v[i + 1:i + h + 1] < lo20_incl.iloc[i]).any())
def episodes(mask):
    o, last = [], -10**9
    for i in np.where(mask & elig)[0]:
        if i - last > 20: o.append(i); last = i
    return o
lines = []
def say(s=""): print(s); lines.append(s)
say(f"Q10 run. QQQ {idx[0].date()}..{idx[-1].date()} (Yahoo unadjusted, A1); DFII10 to {r.index[-1].date()}, T10YIE to {b.index[-1].date()} (FRED); eligible {idx[np.where(elig)[0][0]].date()}..{idx[np.where(elig)[0][-1]].date()}")
dmask = depth.values & elig
dd_days = np.where(dmask)[0]
D63 = np.array([fwd(i, 63) for i in dd_days]); Ddec = np.array([decl(i, 63) for i in dd_days])
md = np.median(D63)
say(f"DRIFT-DEPTH: {len(dd_days)} days: 63s median {md:+.1f}%, up {100*(D63>0).mean():.0f}%, another decline {100*Ddec.mean():.0f}%")
t = n - 1
say(f"Today ({idx[t].date()}): real-yield beta {beta_r.iloc[t]:+.3f} %/bp, breakeven beta {beta_b.iloc[t]:+.3f} %/bp (last beta date {beta_r.dropna().index[-1].date()}); depth {bool(depth.iloc[t])}")
for test, bet, lab in (("A", beta_r, "real-yield"), ("B", beta_b, "breakeven")):
    P = episodes(depth.values & (bet > 0).values); N = episodes(depth.values & (bet < 0).values)
    say(f"\nTest {test} ({lab} beta sign):")
    st = {}
    for nm, ep in (("POS", P), ("NEG", N)):
        r21 = np.array([fwd(i, 21) for i in ep]); r63 = np.array([fwd(i, 63) for i in ep]); dc = np.array([decl(i, 63) for i in ep])
        st[nm] = (np.median(r63), dc.mean() * 100, len(ep))
        yrs = pd.Series([idx[i].year for i in ep]).value_counts().sort_index()
        say(f"  {nm}: {len(ep)} episodes | 21s median {np.median(r21):+.1f}% | 63s median {np.median(r63):+.1f}% (mean {r63.mean():+.1f}%), up {100*(r63>0).mean():.0f}% | another decline {dc.mean()*100:.0f}% | years {dict(yrs)}")
    gap = st["POS"][0] - st["NEG"][0]; enough = st["POS"][2] >= 8 and st["NEG"][2] >= 8
    today_pos = bet.iloc[t] > 0; arm = st["POS"][0] if today_pos else st["NEG"][0]
    signed_gap = gap if today_pos else -gap
    side = abs(arm - md) >= 2.5 and np.sign(arm - md) == np.sign(signed_gap)
    verdict = "TOO FEW TO SAY" if not enough else ("TESTED, INFORMATIVE" if abs(gap) >= 5.0 and side else "TESTED, NO EDGE")
    say(f"  Reading: POS minus NEG {gap:+.1f} pts (need >= 5.0); episodes {st['POS'][2]} vs {st['NEG'][2]}; today's arm {'POS' if today_pos else 'NEG'} vs DRIFT-DEPTH {arm-md:+.1f} pts (need >= 2.5, same side: {side}) => {verdict}")
    dg = st["POS"][1] - st["NEG"][1]
    say(f"  Second reading (another decline): POS minus NEG {dg:+.0f} pts (need >= 15) => {'TOO FEW TO SAY' if not enough else ('TESTED, INFORMATIVE' if abs(dg) >= 15 else 'TESTED, NO EDGE')}")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
