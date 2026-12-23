#!/usr/bin/env python3
"""12/23 volatility move against like S&P days; days before Christmas; post-expiry test base rates.
argv[1] = folder of Cboe History CSVs (official through 12/22). 12/23 is a VENDOR print (Yahoo), not settled.
Yahoo's daily series had NO 12/22 bar at 16:20 ET 12/23: that S&P close (7,318.07, vendor, read 16:19 ET 12/22) is put back by hand."""
import sys, warnings, datetime as dt, numpy as np, pandas as pd, yfinance as yf
warnings.filterwarnings("ignore"); S = sys.argv[1]; T0, T1 = pd.Timestamp("2026-12-22"), pd.Timestamp("2026-12-23")
def ser(s):
    x = pd.read_csv(f"{S}/{s}.csv"); x.columns = [c.strip().upper() for c in x.columns]
    x.index = pd.to_datetime(x["DATE"], format="%m/%d/%Y"); return x["CLOSE" if "CLOSE" in x else s].astype(float)
def y(t, **k):
    h = yf.Ticker(t).history(auto_adjust=False, **k); h.index = h.index.tz_localize(None).normalize(); return h.Close.dropna()
print("read", dt.datetime.now().isoformat(timespec="seconds"))
g = y("^GSPC", start="1990-01-01"); print("Yahoo has 12/22 bar:", T0 in g.index, g.get(T0)); g.loc[T0] = 7318.07; g = g.sort_index(); assert g.index[-1] == T1
C = ("VIX", "VIX9D", "VIX3M", "VVIX"); v = pd.DataFrame({s: ser(s) for s in C}); print("official last row", v.dropna().index[-1].date())
v.loc[T1] = {s: float(y("^" + s, period="5d").iloc[-1]) for s in C}; v = v.sort_index()
D = pd.DataFrame({"spx": g.pct_change()}); D["lag"] = v.VIX.shift(1).reindex(D.index)
D["dv"], D["d9"], D["dvv"] = v.VIX.diff(), v.VIX9D.diff(), v.VVIX.diff(); D["dr"] = (v.VIX3M / v.VIX).diff(); D["r9"] = (v.VIX9D / v.VIX).diff()
T = D.loc[T1]; H = D[D.index < T1]; print("12/23 vendor:", v.loc[T1].to_dict(), T.round(4).to_dict())
def show(name, m):
    x = H[m]; print(f"\n{name}: n {len(x)}")
    for c in ("dv", "d9", "dvv", "dr", "r9"):
        z = x[c].dropna(); print(f"   {c:4} n {len(z):5} med {z.median():+.3f} p10 {z.quantile(.1):+.3f} p90 {z.quantile(.9):+.3f} | today {T[c]:+.3f}, {np.mean(z<=T[c]):.0%} at or below")
lv = H.lag.between(15, 20); b = H.spx.between(T.spx - .0015, T.spx + .0015)
show("all, prior VIX 15-20", lv); show(f"S&P within 0.15pt of {T.spx:+.2%}, prior VIX 15-20", b & lv)
pos = {d: i for i, d in enumerate(g.index)}; pre = []
for yr in range(1990, 2026):
    e = g.index[g.index < pd.Timestamp(yr, 12, 25)]; pre.append(e[-2])
show("second-last session before Christmas, 1990-2025", H.index.isin(pre))
r = np.log(g).diff(); print("\nRV20", round(float(np.sqrt((r.iloc[-20:]**2).mean()*252)*100), 1), "| moves", " ".join(f"{i:%m/%d} {x:+.2%}" for i, x in D.spx.iloc[-9:].items()))
w = D.spx.abs()
def third(yr, m):
    f = pd.Timestamp(yr, m, 1); f += pd.Timedelta(days=(4 - f.weekday()) % 7 + 14); return w.index[w.index <= f][-1]
for nm, ms in (("December", (12,)), ("quarterly", (3, 6, 9, 12))):
    e = [pos[third(yr, m)] for yr in range(1990, 2027) for m in ms if (yr, m) != (2026, 12)]
    for k in (3, 4):
        a = np.array([(w.iloc[i+1:i+1+k] < .01).all() for i in e]); hot = np.array([(w.iloc[i-4:i+1] > .01).sum() >= 4 for i in e])
        print(f"{nm}: first {k} sessions all under 1%: {a.mean():.0%} of {len(e)}" + (f"; after an expiry week with 4+ moves over 1%: {a[hot].sum()} of {hot.sum()}" ))
allk = [(w.iloc[i:i+3] < .01).all() for i in range(1, len(w)-3)]; print(f"any 3 sessions in a row all under 1%: {np.mean(allk):.0%}")
o = v.VIX[v.index <= T0]; print("last official VIX closes 16 or less:", [(d.date().isoformat(), x) for d, x in o[o <= 16].iloc[-3:].items()], "| 15.74 or less:", o[o <= v.VIX[T1]].index[-1].date())
# Forward odds from a VIX close of 15.0-16.5, next 15 sessions (12/24 to 1/15)
f = pd.concat([o.shift(-k) for k in range(1, 16)], axis=1); ok = f.notna().all(axis=1) & o.between(15, 16.5); mx, mn = f.max(axis=1)[ok], f.min(axis=1)[ok]
print(f"start 15-16.5, next 15 sessions, n {ok.sum()}: >=20 {np.mean(mx>=20):.0%}, >=25 {np.mean(mx>=25):.0%}, >=30 {np.mean(mx>=30):.0%}, <=15 {np.mean(mn<=15):.0%}")
dec = ok[ok].index[(ok[ok].index.month == 12) & (ok[ok].index.day >= 18)]; print(f"  same, starts 12/18-12/31 only, n {len(dec)}, years {len(set(dec.year))}: >=20 {np.mean(mx[dec]>=20):.0%}, <=15 {np.mean(mn[dec]<=15):.0%}")
