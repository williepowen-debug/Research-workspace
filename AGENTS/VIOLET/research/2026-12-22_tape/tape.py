#!/usr/bin/env python3
"""Is the 12/22 volatility move in line with the index move? Same-day changes on past sessions with a like S&P move, beside all
sessions. S&P/Nasdaq-100: Yahoo closes. Volatility: Cboe History through 12/21 (argv[1]); 12/22 is the vendor print, NOT settled."""
import sys, warnings, datetime as dt, numpy as np, pandas as pd, yfinance as yf
warnings.filterwarnings("ignore"); S = sys.argv[1]
def ser(s):
    x = pd.read_csv(f"{S}/{s}.csv"); x.columns = [c.strip().upper() for c in x.columns]
    x.index = pd.to_datetime(x["DATE"], format="%m/%d/%Y"); return x["CLOSE" if "CLOSE" in x else s].astype(float)
def y(t, **k):
    h = yf.Ticker(t).history(auto_adjust=False, **k); h.index = h.index.tz_localize(None).normalize(); return h
print("read", dt.datetime.now().isoformat(timespec="seconds"))
g, n = y("^GSPC", start="1990-01-01"), y("^NDX", start="1990-01-01")
for t in ("^GSPC", "^NDX", "RSP", "QQQ", "^VIX", "^VIX9D", "^VIX3M", "^VIX6M", "^VVIX", "^SKEW", "^COR1M", "^OVX", "^VXN", "SMH", "IWM"):
    try:
        h = y(t, period="10d"); q = h.iloc[-1]; print(f"{t:7} {h.index[-1].date()} O {q.Open:.2f} H {q.High:.2f} L {q.Low:.2f} C {q.Close:.2f} prev {h.Close.iloc[-2]:.2f} [{h.index[-2].date()}] {q.Close/h.Close.iloc[-2]-1:+.2%}")
    except Exception as e: print(t, "no data", type(e).__name__)
D = pd.DataFrame({"spx": g.Close.pct_change(), "ndx": n.Close.pct_change()})
v = pd.DataFrame({s: ser(s) for s in ("VIX", "VIX3M", "VVIX", "VIX9D")})
today = pd.Timestamp("2026-12-22"); last = {s: float(y("^" + s, period="5d").Close.iloc[-1]) for s in v}
assert g.index[-1] == today
v.loc[today] = last; v = v.sort_index()
D["dv"] = v.VIX.diff(); D["pv"] = v.VIX.pct_change() * 100; D["lag"] = v.VIX.shift(1)
D["dvv"] = v.VVIX.diff(); D["dr"] = (v.VIX3M / v.VIX).diff(); D["d9"] = (v.VIX9D / v.VIX).diff()
D["gap"] = D.ndx - D.spx; T = D.loc[today]; H = D[D.index < today]
print("\n12/22:", T.round(4).to_dict())
def show(name, m, cols=("dv", "dvv", "dr", "d9")):
    x = H[m]; out = [f"{name:<58}"]
    for c in cols:
        z = x[c].dropna()
        out.append(f"{c}: n {len(z)} med {z.median():+.3f} [p10 {z.quantile(.1):+.3f}, p90 {z.quantile(.9):+.3f}] pct<=today {np.mean(z<=T[c]):.0%}")
    print(" | ".join(out))
s = T.spx; band = H.spx.between(s - .0015, s + .0015); lv = H.lag.between(15, 20)
show("all sessions", H.spx.notna()); show("all sessions, prior VIX 15-20", lv)
show(f"S&P move within 0.15pt of {s:+.2%}", band); show("  same, prior VIX 15-20", band & lv)
show("  same, and Nasdaq-100 lagging S&P by today's gap or more", band & (H.gap <= T.gap)); show("  same, both", band & lv & (H.gap <= T.gap))
show("Nasdaq-100 down 1.1-1.5%, prior VIX 15-20", H.ndx.between(-.015, -.011) & lv)
print(f"\nNasdaq-100 minus S&P gap {T.gap:+.2%}: as wide or wider on {np.mean(H.gap.dropna()<=T.gap):.1%} of all sessions since 1990, {np.mean(H.gap[H.index>='2010'].dropna()<=T.gap):.1%} since 2010")
r = np.log(g.Close).diff(); print("RV20", round(float(np.sqrt((r.iloc[-20:]**2).mean()*252)*100), 1), "last seven moves", " ".join(f"{i:%m/%d} {x:+.2%}" for i, x in D.spx.iloc[-7:].items()))
w = D.spx.abs()
wk = pd.DataFrame({"n": (w > .01)}).loc[:"2026-12-21"]
q = [i for i in range(len(w)-1) if False]
def third(yr, m):
    x = pd.Timestamp(yr, m, 1); f = x + pd.Timedelta(days=(4 - x.weekday()) % 7 + 14); return w.index[w.index <= f][-1]
for nm, ms in (("quarterly", (3, 6, 9, 12)), ("December", (12,))):
    e = [w.index.get_loc(third(yr, m)) for yr in range(1990, 2027) for m in ms if (yr, m) != (2026, 12)]
    sec = np.array([w.iloc[i + 2] for i in e]); print(f"second session after {nm} expiry: n {len(e)}, |move|<1% {np.mean(sec<.01):.0%}")
