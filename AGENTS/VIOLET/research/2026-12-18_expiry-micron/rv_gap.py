#!/usr/bin/env python3
"""VIX far under the S&P's own 20-session realized volatility: what followed. VIX: Cboe History (argv[1]); S&P vendor ^GSPC.
Episodes spaced 20 sessions so windows do not overlap. Filter was set AFTER seeing 12/18: a description, not a test."""
import sys, numpy as np, pandas as pd, yfinance as yf, warnings
warnings.filterwarnings("ignore")
v = pd.read_csv(sys.argv[1]); v.columns = [c.strip().upper() for c in v.columns]; v.index = pd.to_datetime(v.DATE); v = v.CLOSE.astype(float)
g = yf.Ticker("^GSPC").history(start="1989-11-01", auto_adjust=False).Close; g.index = g.index.tz_localize(None).normalize()
df = pd.DataFrame({"g": g}); df["v"] = v.reindex(df.index); r2 = np.log(df.g).diff()**2
df["rv"] = np.sqrt(r2.rolling(20).mean()*252)*100
df["fwd"] = np.sqrt(r2[::-1].rolling(19).mean()[::-1].shift(-1)*252)*100
df = df.dropna(subset=["v", "rv"]); df["ratio"] = df.v/df.rv
df["max19"] = df.v[::-1].rolling(19).max()[::-1].shift(-1); df["min19"] = df.v[::-1].rolling(19).min()[::-1].shift(-1)
df["g19"] = df.g.shift(-19)/df.g - 1
print("sessions", len(df), "| share of sessions with VIX/RV20 under 0.65:", f"{(df.ratio<.65).mean():.2%}", "| median ratio", round(df.ratio.median(), 2))
def spaced(m, gap=20):
    o, l = [], -99
    for i in np.where(m)[0]:
        if i-l >= gap: o.append(i); l = i
    return df.iloc[o]
for lab, m in (("ratio<0.70", df.ratio < .70), ("ratio<0.70 & VIX 15-21", (df.ratio < .70) & df.v.between(15, 21)), ("VIX 16-19.5 & ratio>=0.70", df.v.between(16, 19.5) & (df.ratio >= .70))):
    e = spaced(m.values).dropna(subset=["fwd"])
    print(f"{lab:<28} n {len(e):>3} | next-19 realized med {e.fwd.median():.1f}; over VIX {np.mean(e.fwd>e.v):.0%} | close>=20 {np.mean(e.max19>=20):.0%} >=25 {np.mean(e.max19>=25):.0%} >=30 {np.mean(e.max19>=30):.0%} <=15 {np.mean(e.min19<=15):.0%} | S&P 19 med {e.g19.median():+.1%} down {np.mean(e.g19<0):.0%}")
    if len(e) < 30: print("   ", "; ".join(f"{i.date()} VIX {x.v:.1f} RV {x.rv:.0f} next {x.fwd:.0f} max {x.max19:.0f}" for i, x in e.iterrows()))
