#!/usr/bin/env python3
"""Q11 (QUESTIONS.md, commit 4bd81f04c7, before any outcome): realized volatility after a -2% day in a calm (bottom-third) regime."""
import pathlib, pandas as pd, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
p = pd.read_csv(C / "volatility/source/KRE_ohlc.csv", parse_dates=["Date"]).set_index("Date").sort_index()
r = ((p.Close + p.Dividends) / p.Close.shift(1) - 1).dropna()
rv_prior = r.shift(1).rolling(21).std() * np.sqrt(252) * 100     # 21 days ending the day before
n = len(r); idx = r.index
# expanding tercile with no look-ahead: the 1/3 quantile of all prior readings up to the day before
vals = rv_prior.values; cut = np.full(n, np.nan)
seen = []
import bisect
for i in range(n):
    if len(seen) >= 252: cut[i] = seen[int(len(seen) / 3)]
    if not np.isnan(vals[i]): bisect.insort(seen, vals[i])
calm = vals <= cut
down = r.values <= -0.02
def fwd(i, h):
    w = r.iloc[i + 1:i + 1 + h]; return w.std() * np.sqrt(252) * 100 if len(w) == h else np.nan
def declust(mask, gap=21):
    out, last = [], -10**9
    for i in np.where(mask)[0]:
        if i - last > gap: out.append(i); last = i
    return out
def rec(i, arm):
    return dict(arm=arm, day=idx[i].date(), period="TEST" if idx[i] <= pd.Timestamp("2018-12-31") else "HOLDOUT", ret=round(r.iloc[i] * 100, 2),
                rv_prior=round(vals[i], 1), rv10=fwd(i, 10), rv21=fwd(i, 21), ratio=fwd(i, 21) / vals[i])
ok = ~np.isnan(cut)
CD = [rec(i, "CALM-DOWN") for i in declust(ok & calm & down)]
cd_days = np.where(ok & calm & ~down)[0]; CR = [rec(i, "CALM-DRIFT") for i in cd_days[::21]]
DE = [rec(i, "DOWN-ELSE") for i in declust(ok & ~calm & down)]
df = pd.DataFrame(CD + CR + DE); df.to_csv(HERE / "cases.csv", index=False)
print(f"KRE returns {idx[0].date()} to {idx[-1].date()}; tercile cut available from {idx[np.argmax(ok)].date()}; latest cut {cut[-1]:.1f} vol pts; prior-21 RV on 12/02 {vals[-1]:.1f} (calm: {bool(calm[-1])})")
g = df.groupby(["arm", "period"], sort=False).agg(n=("rv21", lambda x: x.notna().sum()), rv_prior_med=("rv_prior", "median"), rv10_med=("rv10", "median"), rv21_med=("rv21", "median"), ratio_med=("ratio", "median"))
print(g.round(2).to_string())
m = df.groupby(["arm", "period"]).rv21.median(); c = df.groupby(["arm", "period"]).rv21.count()
dT = m["CALM-DOWN", "TEST"] - m["CALM-DRIFT", "TEST"]; dH = m["CALM-DOWN", "HOLDOUT"] - m["CALM-DRIFT", "HOLDOUT"]
nT, nH = c["CALM-DOWN", "TEST"], c["CALM-DOWN", "HOLDOUT"]
if nT >= 8 and nH >= 8:
    lab = "TESTED, INFORMATIVE" if (abs(dT) >= 3 and np.sign(dH) == np.sign(dT) and abs(dH) >= abs(dT) / 2) else "TESTED, NO EDGE"
else: lab = "TOO FEW TO SAY"
print(f"\nGRADED: CALM-DOWN minus CALM-DRIFT, next-21 RV median: TEST {dT:+.2f} vol pts (n {nT}), HOLDOUT {dH:+.2f} (n {nH}) -> {lab}")
cdh = df[(df.arm == "CALM-DOWN")]
print(f"CALM-DOWN all periods: next-21 RV median {cdh.rv21.median():.1f}, quartiles {cdh.rv21.quantile(.25):.1f} / {cdh.rv21.quantile(.75):.1f}, 90th {cdh.rv21.quantile(.9):.1f}; share with next-21 RV above 30: {(cdh.rv21>30).mean()*100:.0f}% (n {cdh.rv21.notna().sum()}); above 34: {(cdh.rv21>34).mean()*100:.0f}%")
cr = df[df.arm == "CALM-DRIFT"]; print(f"CALM-DRIFT: next-21 RV above 30: {(cr.rv21>30).mean()*100:.0f}%; above 34: {(cr.rv21>34).mean()*100:.0f}% (n {cr.rv21.notna().sum()})")
print("\nCALM-DOWN episodes since 2019:"); print(cdh[cdh.period == "HOLDOUT"].round(1).to_string(index=False))
