#!/usr/bin/env python3
"""Q12 (QUESTIONS.md, commit 4bd81f04c7, before any outcome): KRE trailing KBWB by 1 point or more in one day."""
import pathlib, pandas as pd, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
def tr(path, **kw):
    p = pd.read_csv(path, parse_dates=["Date"], **kw).set_index("Date").sort_index()
    p.index = pd.to_datetime(p.index, utc=True).tz_convert("America/New_York").tz_localize(None).normalize() if getattr(p.index, "tz", None) is not None or p.index.dtype == object else p.index
    return ((p.Close + p.Dividends) / p.Close.shift(1) - 1)
k = tr(C / "volatility/source/KRE_ohlc.csv"); b = tr(C / "sisters/source/yahoo_KBWB_daily.csv", comment="#")
d = pd.DataFrame({"k": k, "b": b}).dropna(); d["rel"] = (d.k - d.b) * 100
n = len(d); idx = d.index
def declust(mask, gap=20):
    out, last = [], -10**9
    for i in np.where(mask)[0]:
        if i - last > gap: out.append(i); last = i
    return out
cum = d.rel.cumsum()
def rec(i, arm):
    o = dict(arm=arm, day=idx[i].date(), period="TEST" if idx[i] <= pd.Timestamp("2018-12-31") else "HOLDOUT", kre=round(d.k.iloc[i] * 100, 2), kbwb=round(d.b.iloc[i] * 100, 2), rel=round(d.rel.iloc[i], 2))
    for h in (5, 20): o[f"rel{h}"] = cum.iloc[i + h] - cum.iloc[i] if i + h < n else np.nan
    return o
gap = (d.rel <= -1.0).values
G = [rec(i, "GAP") for i in declust(gap)]
D = [rec(i, "DRIFT") for i in range(0, n, 20)]
kmed = np.median([g["kre"] for g in G])
plc = (~gap) & (d.k.values * 100 <= kmed) & (d.rel.values > -0.25)
P = [rec(i, "PLACEBO") for i in declust(plc)]
df = pd.DataFrame(G + D + P); df.to_csv(HERE / "cases.csv", index=False)
print(f"KRE and KBWB daily, {idx[0].date()} to {idx[-1].date()}, {n} sessions; GAP days {int(gap.sum())}, episodes {len(G)}; PLACEBO: KRE return <= {kmed:.2f}% with relative > -0.25 pt")
print("(relative = simple sum of daily KRE-minus-KBWB differences, in points)")
s = df.groupby(["arm", "period"], sort=False).agg(n=("rel20", lambda x: x.notna().sum()), day_rel=("rel", "median"), rel5_med=("rel5", "median"), rel20_med=("rel20", "median"), rel20_pos=("rel20", lambda x: f"{int((x>0).sum())}/{x.notna().sum()}"))
print(s.round(2).to_string())
m = df.groupby(["arm", "period"]).rel20.median(); c = df.groupby(["arm", "period"]).rel20.count()
dT = m["GAP", "TEST"] - m["DRIFT", "TEST"]; dH = m["GAP", "HOLDOUT"] - m["DRIFT", "HOLDOUT"]; dP = m["PLACEBO", "TEST"] - m["DRIFT", "TEST"]
if c["GAP", "TEST"] >= 8 and c["GAP", "HOLDOUT"] >= 8:
    lab = "TESTED, INFORMATIVE" if (abs(dT) >= 1 and np.sign(dH) == np.sign(dT) and abs(dH) >= abs(dT) / 2 and abs(dP) < abs(dT)) else "TESTED, NO EDGE"
else: lab = "TOO FEW TO SAY"
print(f"\nGRADED: GAP minus DRIFT, 20-session relative median: TEST {dT:+.2f} pts (n {c['GAP','TEST']}), HOLDOUT {dH:+.2f} (n {c['GAP','HOLDOUT']}); PLACEBO-DRIFT TEST {dP:+.2f} -> {lab}")
print("\nGAP episodes since 2025:"); print(df[(df.arm == "GAP") & (df.day >= pd.Timestamp('2025-01-01').date())].round(2).to_string(index=False))
