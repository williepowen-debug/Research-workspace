#!/usr/bin/env python3
"""Q13 (W5) reconciliation, as planned in collection/QUESTIONS.md § Q13 (commit 981022bf80). DESCRIPTIVE.
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_Q13_W5-reconcile-terry-studies/run.py"""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
q = pd.read_csv(ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_QQQ.csv", index_col=0, parse_dates=True)["Adj Close"].dropna()
vx = pd.read_csv(HERE / "sources/yahoo_VIX.csv", index_col=0, parse_dates=True)["Close"]
v3 = pd.read_csv(HERE / "sources/yahoo_VIX3M.csv", index_col=0, parse_dates=True)["Close"]
df = pd.concat([q.rename("q"), vx.rename("vix"), v3.rename("v3")], axis=1, sort=True).dropna()
df = df[df.index >= "2006-07-17"]
q = df.q; idx = df.index; v = q.values; n = len(q)
ret = q.pct_change() * 100; ratio = df.v3 / df.vix
A_raw = ((ret < 0) & (df.vix > 30) & (ratio < 0.95)).values
B_raw = (ret <= -5).values
def fwd(i, k): return (v[i + k] / v[i] - 1) * 100 if i + k < n else np.nan
def first_no_prior(mask, gap, end):
    o = []
    for i in np.where(mask)[0]:
        if idx[i] > pd.Timestamp(end): break
        if not mask[max(0, i - gap):i].any(): o.append(i)
    return o
def first_then_skip(mask, gap, end):
    o, last = [], -10**9
    for i in np.where(mask)[0]:
        if idx[i] > pd.Timestamp(end): break
        if i - last > gap: o.append(i); last = i
    return o
lines = []
def say(s=""): print(s); lines.append(s)
def summ(name, E, hs=(5, 10, 20)):
    parts = []
    for h in hs:
        r = np.array([fwd(i, h) for i in E]); r = r[~np.isnan(r)]
        parts.append(f"+{h}: median {np.median(r):+.1f}%, up {100*(r>0).mean():.0f}% (n={len(r)})")
    say(f"  {name}: {len(E)} episodes | " + " | ".join(parts))
say(f"Q13 run. QQQ adjusted (A1) + ^VIX, ^VIX3M (Yahoo); common data {idx[0].date()}..{idx[-1].date()}")
say("\n(1) Reproduction as TERRY described")
A1 = first_no_prior(A_raw, 20, "2026-11-19"); summ("A panic bounce, no signal in prior 20, to 2026-11-19 (TERRY: 17 ep, +20 median +6.0%, 76% up)", A1)
say("    A dates: " + ", ".join(str(idx[i].date()) for i in A1))
B1 = first_then_skip(B_raw, 10, "2026-11-04"); summ("B QQQ <= -5% days, 10-session gap, 2006-07-17..2026-11-04 (TERRY: 11 ep, +10 -4.2%, 18% up; +20 -2.2%, 45% up)", B1)
say("    B dates: " + ", ".join(str(idx[i].date()) for i in B1))
say("\n(2) One frame: both de-clustered at 20 sessions (first day, then skip 20), full window, one label per episode")
end = str(idx[n - 21].date())
A2 = first_then_skip(A_raw, 20, end); B2 = first_then_skip(B_raw, 20, end)
summ("A", A2); summ("B", B2)
alld = [i for i in range(1, n - 20)]; summ("DRIFT (any day)", alld)
say("\n(3) Overlap: B episodes (one-frame) with an A signal day within +/-5 sessions")
ov = [i for i in B2 if A_raw[max(0, i - 5):i + 6].any()]
say(f"  {len(ov)} of {len(B2)} B episodes: " + ", ".join(str(idx[i].date()) for i in ov))
say("\n(4) Explanatory split of B (one-frame) by the VIX curve that day")
inv = [i for i in B2 if ratio.iloc[i] < 0.95]; notinv = [i for i in B2 if ratio.iloc[i] >= 0.95]
summ("B with curve inverted (VIX3M/VIX < 0.95)", inv); summ("B with curve not inverted", notinv)
for i in B2:
    say(f"    {idx[i].date()} ret {ret.iloc[i]:+.2f}% VIX {df.vix.iloc[i]:.1f} ratio {ratio.iloc[i]:.3f} +10 {fwd(i,10):+.1f}% +20 {fwd(i,20):+.1f}%")
(HERE / "result.txt").write_text("\n".join(lines) + "\n")
