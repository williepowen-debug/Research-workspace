#!/usr/bin/env python3
"""Q9 (definition committed bb0c9af246, 2026-12-03 12:26 ET): a KRE put-volume spike on a down day, against down days without it and all days."""
import pathlib, sys, pandas as pd, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
o = pd.read_csv(C / "options/history/kre_options_volume_daily.csv", parse_dates=["date"]).set_index("date").sort_index()
p = pd.read_csv(C / "volatility/source/KRE_ohlc.csv", parse_dates=["Date"]).set_index("Date").sort_index()
ret = (p.Close + p.Dividends) / p.Close.shift(1) - 1
tr = (1 + ret.fillna(0)).cumprod()  # total-return index
d = o.join(pd.DataFrame({"r": ret, "tr": tr, "close": p.Close}), how="inner")
d["base60"] = d.put_vol.shift(1).rolling(60).median()
d = d.iloc[60:].copy()
idx = list(tr.index)
def outcomes(day):
    i = idx.index(day); out = {}
    for h in (5, 10, 21):
        out[f"r{h}"] = (tr.iloc[i + h] / tr.iloc[i] - 1) * 100 if i + h < len(idx) else np.nan
    w = p.Close.iloc[i + 1:i + 22]
    out["fall5"] = (bool((w <= p.Close.iloc[i] * 0.95).any()) if len(w) == 21 else np.nan)
    return out
def declust(days):
    keep, last = [], None
    pos = {dd: k for k, dd in enumerate(d.index)}
    for dd in days:
        if last is None or pos[dd] - pos[last] > 10: keep.append(dd); last = dd
    return keep
def arm(mask, name):
    days = list(d.index[mask]); ep = declust(days)
    rows = [dict(arm=name, day=x.date(), ret_day=round(d.r[x] * 100, 2), put_vol=int(d.put_vol[x]), mult=round(d.put_vol[x] / d.base60[x], 2), pc=d.put_call_vol_ratio[x], **outcomes(x)) for x in ep]
    return days, pd.DataFrame(rows)
res = {}; tables = []
for k in (3.0, 2.0, 4.0):
    down = d.r <= -0.02; spike = d.put_vol >= k * d.base60
    sd, s = arm(down & spike, f"SPIKE{k}"); res[k] = (sd, s)
    if k == 3.0:
        dd_, dn = arm(down & ~spike, "DOWN-ONLY"); _, dr = arm(pd.Series(True, index=d.index), "DRIFT")
        tables += [s, dn, dr]
    else: tables.append(s)
allt = pd.concat(tables); allt.to_csv(HERE / "cases.csv", index=False)
print(f"sample {d.index[0].date()} to {d.index[-1].date()}, {len(d)} eligible sessions (60-session warm-up excluded)")
summ = []
for name, g in allt.groupby("arm", sort=False):
    row = dict(arm=name, episodes=len(g))
    for h in (5, 10, 21):
        c = g[f"r{h}"].dropna(); row[f"n{h}"] = len(c); row[f"med{h}"] = round(c.median(), 2) if len(c) else np.nan; row[f"up{h}"] = f"{int((c>0).sum())}/{len(c)}"
    f5 = g.fall5.dropna(); row["further5"] = f"{int(f5.sum())}/{len(f5)} ({f5.mean()*100:.0f}%)" if len(f5) else "n/a"
    summ.append(row)
S = pd.DataFrame(summ); S.to_csv(HERE / "arms.csv", index=False); print(S.to_string(index=False))
sp = S.set_index("arm")
m_s, m_d, m_r = sp.loc["SPIKE3.0", "med21"], sp.loc["DOWN-ONLY", "med21"], sp.loc["DRIFT", "med21"]; n_s = sp.loc["SPIKE3.0", "n21"]
if n_s >= 8 and abs(m_s - m_d) >= 3 and abs(m_s - m_r) >= 3: lab = "TESTED, INFORMATIVE"
elif n_s >= 8 and abs(m_s - m_d) < 3 and abs(m_s - m_r) < 3: lab = "TESTED, NO EDGE"
elif n_s >= 8: lab = "TESTED, NO EDGE (mixed: one difference 3 points or more, the other under; the rule needs both)"
else: lab = "TOO FEW TO SAY"
print(f"\nGRADED READING: SPIKE3.0 21-session median {m_s:+.2f}% (n {n_s}) vs DOWN-ONLY {m_d:+.2f}% (diff {m_s-m_d:+.2f}) vs DRIFT {m_r:+.2f}% (diff {m_s-m_r:+.2f}) -> {lab}")
print("\nSPIKE3.0 episodes:"); print(res[3.0][1].round(2).to_string(index=False))
print(f"\nqualifying SPIKE3.0 days before de-clustering: {len(res[3.0][0])}")
