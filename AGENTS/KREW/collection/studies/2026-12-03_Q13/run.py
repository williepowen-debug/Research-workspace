#!/usr/bin/env python3
"""Q13 (QUESTIONS.md, commit 5334301bf9, before any data or outcome): bank-technology chain days."""
import pathlib, pandas as pd, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
def ret(path, **kw):
    p = pd.read_csv(path, **kw); p["Date"] = pd.to_datetime(p["Date"].astype(str).str[:10]); p = p.set_index("Date").sort_index()
    return (p.Close + p.Dividends) / p.Close.shift(1) - 1
k = ret(C / "volatility/source/KRE_ohlc.csv"); b = ret(C / "sisters/source/yahoo_KBWB_daily.csv", comment="#")
sup = pd.DataFrame({t: ret(HERE / f"source/yahoo_{t}_daily.csv") for t in ["JKHY", "FISV", "NCNO"]})
d = pd.DataFrame({"k": k, "b": b}).dropna(); d["s"] = sup.reindex(d.index).mean(axis=1, skipna=True); d = d.dropna()
d["kr"] = (d.k - d.b) * 100; d["sr"] = (d.s - d.b) * 100
n = len(d); idx = d.index; ck = (1 + d.k).cumprod(); ckr = d.kr.cumsum(); csr = d.sr.cumsum()
def declust(mask, gap=20):
    out, last = [], -10**9
    for i in np.where(mask)[0]:
        if i - last > gap: out.append(i); last = i
    return out
def rec(i, arm):
    o = dict(arm=arm, day=idx[i].date(), period="TEST" if idx[i] <= pd.Timestamp("2018-12-31") else "HOLDOUT", kre=round(d.k.iloc[i]*100, 2), kre_vs_kbwb=round(d.kr.iloc[i], 2), sup_vs_kbwb=round(d.sr.iloc[i], 2))
    for h in (5, 20):
        o[f"kre{h}"] = (ck.iloc[i+h]/ck.iloc[i]-1)*100 if i+h < n else np.nan
        o[f"rel{h}"] = ckr.iloc[i+h]-ckr.iloc[i] if i+h < n else np.nan
    o["sup_rel20"] = csr.iloc[i+20]-csr.iloc[i] if i+20 < n else np.nan
    return o
base = (d.k <= -0.01) & (d.kr <= -0.75)
chain = base & (d.sr <= -1.0); gaponly = base & (d.sr > 0)
CH = [rec(i, "CHAIN") for i in declust(chain.values)]; GO = [rec(i, "GAP-ONLY") for i in declust(gaponly.values)]; DR = [rec(i, "DRIFT") for i in range(0, n, 20)]
df = pd.DataFrame(CH + GO + DR); df.to_csv(HERE / "cases.csv", index=False)
print(f"{idx[0].date()} to {idx[-1].date()}, {n} sessions; CHAIN days {int(chain.sum())} -> {len(CH)} episodes; GAP-ONLY days {int(gaponly.sum())} -> {len(GO)}; base (KRE -1% and 0.75 pt behind KBWB) days {int(base.sum())}")
s = df.groupby(["arm", "period"], sort=False).agg(n=("rel20", lambda x: x.notna().sum()), kre5=("kre5", "median"), kre20=("kre20", "median"), rel5=("rel5", "median"), rel20=("rel20", "median"), sup_rel20=("sup_rel20", "median"))
print(s.round(2).to_string())
m = df.groupby(["arm", "period"]).rel20.median(); c = df.groupby(["arm", "period"]).rel20.count()
try:
    dT = m["CHAIN", "TEST"] - m["GAP-ONLY", "TEST"]; dH = m["CHAIN", "HOLDOUT"] - m["GAP-ONLY", "HOLDOUT"]; nT, nH = c["CHAIN", "TEST"], c["CHAIN", "HOLDOUT"]
except KeyError: dT = dH = np.nan; nT = nH = 0
if nT >= 8 and nH >= 8 and c.get(("GAP-ONLY","TEST"),0) >= 8 and c.get(("GAP-ONLY","HOLDOUT"),0) >= 8:
    lab = "TESTED, INFORMATIVE" if (abs(dT) >= 1 and np.sign(dH) == np.sign(dT) and abs(dH) >= abs(dT)/2) else "TESTED, NO EDGE"
else: lab = "TOO FEW TO SAY"
print(f"\nGRADED: CHAIN minus GAP-ONLY, 20-session KRE-minus-KBWB median: TEST {dT:+.2f} (n {nT}), HOLDOUT {dH:+.2f} (n {nH}) -> {lab}")
print("\nCHAIN episodes:"); print(df[df.arm == "CHAIN"].round(2).to_string(index=False))
