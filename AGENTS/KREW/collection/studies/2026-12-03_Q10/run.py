#!/usr/bin/env python3
"""Q10 (defined in QUESTIONS.md, commit 4bd81f04c7, before any outcome): close under the prior 60-session low close."""
import pathlib, pandas as pd, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
def load(t):
    p = pd.read_csv(C / f"volatility/source/{t}_ohlc.csv", parse_dates=["Date"]).set_index("Date").sort_index()
    r = (p.Close + p.Dividends) / p.Close.shift(1) - 1
    return p.Close, (1 + r.fillna(0)).cumprod()
k, ktr = load("KRE"); s, _ = load("SPY")
s = s.reindex(k.index)
low60 = k.shift(1).rolling(60).min(); hi252 = k.shift(1).rolling(252).max()
slow60 = s.shift(1).rolling(60).min()
n = len(k); I = np.arange(n); elig = I >= 252
brk = (k < low60).values & elig
def declust(mask, gap=20):
    out, last = [], -10**9
    for i in np.where(mask)[0]:
        if i - last > gap: out.append(i); last = i
    return out
ret21 = ktr / ktr.shift(21) - 1
def rec(i, arm):
    d = dict(arm=arm, day=k.index[i].date(), close=round(k.iloc[i], 2), level=round(low60.iloc[i], 2) if not np.isnan(low60.iloc[i]) else np.nan,
             depth=round((k.iloc[i] / hi252.iloc[i] - 1) * 100, 1), tr21_before=round(ret21.iloc[i] * 100, 2))
    d["period"] = "TEST" if k.index[i] <= pd.Timestamp("2018-12-31") else "HOLDOUT"
    for h in (5, 21, 63): d[f"r{h}"] = (ktr.iloc[i + h] / ktr.iloc[i] - 1) * 100 if i + h < n else np.nan
    lv = low60.iloc[i]
    for h in (5, 20):
        w = k.iloc[i + 1:i + 1 + h]; d[f"reclaim{h}"] = bool((w >= lv).any()) if len(w) == h and not np.isnan(lv) else np.nan
    w = k.iloc[i + 1:i + 64]; d["fall10"] = bool((w <= k.iloc[i] * 0.9).any()) if len(w) == 63 else np.nan
    d["deep"] = bool(k.iloc[i] <= hi252.iloc[i] * 0.9)
    j0 = max(i - 2, 0); d["market_wide"] = bool(((s.iloc[j0:i + 1] < slow60.iloc[j0:i + 1])).any())
    return d
B = [rec(i, "BREAK") for i in declust(brk)]
D = [rec(i, "DRIFT") for i in range(252, n, 20)]
med_tr = np.median([b["tr21_before"] for b in B])
plc = (~brk) & elig & (ret21.values * 100 <= med_tr)
P = [rec(i, "PLACEBO") for i in declust(plc)]
df = pd.DataFrame(B + D + P); df.to_csv(HERE / "cases.csv", index=False)
print(f"KRE {k.index[0].date()} to {k.index[-1].date()}; eligible from {k.index[252].date()}; BREAK days {int(brk.sum())}, episodes {len(B)}; PLACEBO cut: trailing 21-session return <= {med_tr:.2f}%")
def summ(g):
    o = dict(n=len(g))
    for h in (5, 21, 63):
        c = g[f"r{h}"].dropna(); o[f"med{h}"] = round(c.median(), 2) if len(c) else np.nan
    for c_ in ("reclaim5", "reclaim20", "fall10"):
        c = g[c_].dropna(); o[c_] = f"{int(c.sum())}/{len(c)} ({c.mean()*100:.0f}%)" if len(c) else "n/a"
    return pd.Series(o)
print("\nBy arm and period:")
print(df.groupby(["arm", "period"], sort=False).apply(summ).to_string())
print("\nBREAK by label:")
b = df[df.arm == "BREAK"]
print(b.groupby(["deep"]).apply(summ).to_string()); print(b.groupby(["market_wide"]).apply(summ).to_string())
print("\nDEEP BREAK by period:"); print(b[b.deep].groupby("period", sort=False).apply(summ).to_string())
# graded A
def med(arm, per, col="r21", sub=None):
    g = df[(df.arm == arm) & (df.period == per)]
    if sub is not None: g = g[sub(g)]
    c = g[col].dropna(); return c.median() if len(c) else np.nan, len(c)
bt, nbt = med("BREAK", "TEST"); dt, _ = med("DRIFT", "TEST"); bh, nbh = med("BREAK", "HOLDOUT"); dh, _ = med("DRIFT", "HOLDOUT"); pt, npt = med("PLACEBO", "TEST")
dT, dH, dP = bt - dt, bh - dh, pt - dt
if nbt >= 8 and nbh >= 8:
    if abs(dT) >= 3 and np.sign(dH) == np.sign(dT) and abs(dH) >= abs(dT) / 2 and abs(dP) < abs(dT): A = "TESTED, INFORMATIVE"
    else: A = "TESTED, NO EDGE"
else: A = "TOO FEW TO SAY"
print(f"\nGRADED A: BREAK-DRIFT 21-session median: TEST {dT:+.2f} (n {nbt}), HOLDOUT {dH:+.2f} (n {nbh}); PLACEBO-DRIFT TEST {dP:+.2f} (n {npt}) -> {A}")
def freq(arm, per, deep=False):
    g = df[(df.arm == arm) & (df.period == per)]
    if deep: g = g[g.deep]
    c = g.fall10.dropna(); return (c.mean() * 100 if len(c) else np.nan), len(c)
ft, nft = freq("BREAK", "TEST", True); fh, nfh = freq("BREAK", "HOLDOUT", True); gt, _ = freq("DRIFT", "TEST"); gh, _ = freq("DRIFT", "HOLDOUT"); pf, npf = freq("PLACEBO", "TEST")
dT, dH = ft - gt, fh - gh
if nft >= 8 and nfh >= 5:
    if abs(dT) >= 15 and np.sign(dH) == np.sign(dT) and abs(pf - gt) < abs(ft - gt): Bl = "TESTED, INFORMATIVE"
    elif abs(dT) < 15: Bl = "TESTED, NO EDGE"
    else: Bl = "TESTED, NO EDGE (TEST passed but holdout or placebo failed)"
else: Bl = "TOO FEW TO SAY"
print(f"GRADED B: DEEP BREAK FALL10 TEST {ft:.0f}% (n {nft}) vs DRIFT {gt:.0f}% (diff {dT:+.0f}); HOLDOUT {fh:.0f}% (n {nfh}) vs DRIFT {gh:.0f}% (diff {dH:+.0f}); PLACEBO TEST {pf:.0f}% (n {npf}) -> {Bl}")
print("\nBREAK episodes since 2019:"); print(b[b.period == "HOLDOUT"][["day", "close", "level", "depth", "market_wide", "r5", "r21", "r63", "reclaim5", "reclaim20", "fall10"]].round(2).to_string(index=False))
