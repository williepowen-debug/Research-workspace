#!/usr/bin/env python3
"""Q-breadth (frame OBS-KRW-150, commit 83de75d56a, written before this). Window: close 2026-11-27 -> close 2026-12-14.
Member return = (close_end + dividends paid after start through end) / close_start - 1, Yahoo unadjusted. Weights: State Street 12/01."""
import pathlib, pandas as pd, numpy as np
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
S, E = "2026-11-27", "2026-12-14"
h = pd.read_csv(ROOT / "AGENTS/KREW/collection/2026-12-02_holdings/holdings_2026-12-01.csv", dtype=str)
h = h[h.Ticker.str.strip().ne("-") & h.Ticker.notna()].copy(); h["Ticker"] = h.Ticker.str.strip(); h["Weight"] = h.Weight.astype(float)
def ret(t):
    f = D / "source" / f"{t}.csv"
    if not f.exists(): return np.nan, np.nan, "nofile"
    d = pd.read_csv(f, index_col=0)
    if S not in d.index or E not in d.index: return np.nan, np.nan, "missing date"
    divs = d.loc[(d.index > S) & (d.index <= E), "Dividends"].sum()
    return (d.loc[E, "Close"] + divs) / d.loc[S, "Close"] - 1, divs, "ok"
rows = []
for _, r in h.iterrows():
    x, dv, st = ret(r.Ticker); rows.append((r.Ticker, r.Name, r.Weight, x, dv, st))
m = pd.DataFrame(rows, columns=["ticker", "name", "w", "ret", "div", "state"])
m = m[m.name.str.contains("SSI US GOV|US DOLLAR", regex=True) == False]
bad = m[m.state != "ok"]; m = m[m.state == "ok"].copy()
m["contrib"] = m.w / 100 * m.ret
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))
P("window", S, "->", E, "| members with both closes:", len(m), "| not usable:", bad[["ticker", "state"]].values.tolist())
P("dividends paid inside window by members:", int((m["div"] > 0).sum()), "names:", m.loc[m["div"] > 0, "ticker"].tolist())
dn = (m.ret < 0).mean()
q1, med, q3 = m.ret.quantile([.25, .5, .75])
P(f"down: {(m.ret<0).sum()} of {len(m)} = {dn:.1%} | down more than 5%: {(m.ret<-0.05).sum()} | more than 10%: {(m.ret<-0.10).sum()} | more than 15%: {(m.ret<-0.15).sum()} | up: {(m.ret>0).sum()}")
P(f"member returns: Q1 {q1:.2%}  median {med:.2%}  Q3 {q3:.2%}  mean {m.ret.mean():.2%}  min {m.ret.min():.2%}  max {m.ret.max():.2%}")
wsum = m.w.sum(); P(f"weight-sum of usable members {wsum:.2f}% ; weighted return (12/01 weights, renormalised) {(m.contrib.sum()/(wsum/100)):.2%}")
neg = m[m.contrib < 0].sort_values("contrib"); tot_neg = neg.contrib.sum()
top10 = neg.head(10); share = top10.contrib.sum() / tot_neg
P(f"summed weighted fall (negative contributions) {tot_neg:.4%}; 10 largest negative contributors explain {share:.1%}; their weight {top10.w.sum():.2f}%")
P(f"by count: 10 largest = {10/len(m):.1%} of names; weight share of top-10 contributors {top10.w.sum()/wsum:.1%} of usable weight")
for k in (20, 40): P(f"{k} largest negative contributors explain {neg.head(k).contrib.sum()/tot_neg:.1%}")
P("TEN WORST:"); [P(f"  {r.ticker:6s} {r.ret:+.2%} w {r.w:.3f}  {r.name}") for r in m.nsmallest(10, 'ret').itertuples()]
P("TEN BEST:"); [P(f"  {r.ticker:6s} {r.ret:+.2%} w {r.w:.3f}  {r.name}") for r in m.nlargest(10, 'ret').itertuples()]
P("TEN LARGEST NEGATIVE CONTRIBUTORS:"); [P(f"  {r.ticker:6s} {r.contrib*100:+.3f} pts  ret {r.ret:+.2%} w {r.w:.3f}") for r in top10.itertuples()]
m["tier"] = pd.qcut(m.w.rank(method="first"), 3, labels=["low weight third", "middle weight third", "high weight third"])
P("BY FUND-WEIGHT TIER (State Street 12/01 weights; NOT market cap):")
for t, g in m.groupby("tier", observed=True): P(f"  {t:20s} n {len(g):3d}  median {g.ret.median():+.2%}  share down {(g.ret<0).mean():.0%}  weight {g.w.sum():.1f}%")
for t in ("KRE", "KBWB", "SPY"):
    x, dv, st = ret(t); P(f"{t}: {x:+.2%} (close+div, {S} -> {E}; divs {dv})")
# frame
a = dn >= .80; b = q3 < 0; c = share < .25
a2 = dn < .60; b2 = share >= .50; c2 = med > -0.0625
lab = "CONCENTRATED" if (a2 or b2 or c2) else ("BROAD" if (a and b and c) else "MIXED")
P(f"FRAME TEST: BROAD legs a {a} b {b} c {c}; CONCENTRATED legs a' {a2} b' {b2} c' {c2} -> {lab}")
meds = m.groupby("tier", observed=True).ret.median()
kind = any(all(meds[i] <= 2 * meds[j] for j in meds.index if j != i) for i in meds.index)
P(f"one-kind test (weight tiers only; any bucket median at least 2x worse than every other): {kind}")
m.sort_values("ret").to_csv(D / "members_returns.csv", index=False)
txt = "\n".join(out); print(txt); (D / "OUTPUT_breadth.txt").write_text(txt + "\n")
