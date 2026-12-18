#!/usr/bin/env python3
"""What VIX and the S&P did after quarterly expiries, and after two-session VIX falls like this one.
VIX: Cboe VIX_History.csv (file path argv[1]; holiday phantoms dropped by matching S&P sessions). S&P: vendor ^GSPC.
Sessions are trading days. Quarterly expiry = third Friday of Mar/Jun/Sep/Dec, or the last session before it if shut."""
import sys, datetime as d, numpy as np, pandas as pd, yfinance as yf, warnings
warnings.filterwarnings("ignore")
v = pd.read_csv(sys.argv[1]); v.columns = [c.strip().upper() for c in v.columns]
v.index = pd.to_datetime(v.DATE); v = v.CLOSE.astype(float)
g = yf.Ticker("^GSPC").history(start="1990-01-01", auto_adjust=False).Close; g.index = g.index.tz_localize(None).normalize()
df = pd.DataFrame({"v": v, "g": g}).dropna()
live = float(sys.argv[2]) if len(sys.argv) > 2 else None
r = np.log(df.g).diff()
df["rv5f"] = [np.sqrt((r.iloc[i+1:i+6]**2).mean()*252)*100 if i+5 < len(df) else np.nan for i in range(len(df))]
df["rv5b"] = np.sqrt((r**2).rolling(5).mean()*252)*100
for n in (1, 5, 10, 19): df[f"dv{n}"] = df.v.shift(-n) - df.v; df[f"dg{n}"] = df.g.shift(-n)/df.g - 1
df["max19"] = [df.v.iloc[i+1:i+20].max() if i+19 < len(df) else np.nan for i in range(len(df))]
df["min19"] = [df.v.iloc[i+1:i+20].min() if i+19 < len(df) else np.nan for i in range(len(df))]
df["chg2"] = df.v/df.v.shift(2) - 1
def third(y, m):
    x = pd.Timestamp(y, m, 1); f = x + pd.Timedelta(days=(4 - x.weekday()) % 7 + 14)
    i = df.index[df.index <= f]; return i[-1]
q = [third(y, m) for y in range(1990, 2027) for m in (3, 6, 9, 12) if pd.Timestamp(y, m, 1) + pd.Timedelta(days=21) < df.index[-1]]
def show(n, x):
    x = x.dropna(subset=["dv5"])
    y = x.dropna(subset=["max19"])
    print(f"{n:<46} n {len(x):>4} | VIX +1 med {x.dv1.median():+.2f} up {np.mean(x.dv1>0):.0%} | +5 med {x.dv5.median():+.2f} up {np.mean(x.dv5>0):.0%} p10/p90 {x.dv5.quantile(.1):+.1f}/{x.dv5.quantile(.9):+.1f} | S&P +5 med {x.dg5.median():+.2%} down {np.mean(x.dg5<0):.0%} | RV5 before {x.rv5b.median():.1f} after {x.rv5f.median():.1f}, higher after {np.mean(x.rv5f>x.rv5b):.0%} | 19s: close>=20 {np.mean(y.max19>=20):.0%} >=25 {np.mean(y.max19>=25):.0%} >=30 {np.mean(y.max19>=30):.0%} <=15 {np.mean(y.min19<=15):.0%}")
print("data to", df.index[-1].date(), "sessions", len(df))
show("every session", df); Q = df.loc[q]; show("quarterly expiry", Q)
D = Q[Q.index.month == 12]; show("December expiry", D)
b = (df.v >= 16) & (df.v < 19.5)
show("every session, VIX 16 to 19.5", df[b]); show("quarterly expiry, VIX 16 to 19.5", Q[(Q.v >= 16) & (Q.v < 19.5)])
show("December expiry, VIX 16 to 19.5", D[(D.v >= 16) & (D.v < 19.5)])
def spaced(m, gap=10):
    o, last = [], -99
    for i in np.where(m)[0]:
        if i - last >= gap: o.append(i); last = i
    return df.iloc[o]
for c in (-.20, -.25):
    e = spaced((df.chg2 <= c).values); show(f"2-session VIX fall of {c:.0%} or more", e)
    e2 = spaced(((df.chg2 <= c) & b).values); show(f"  same, landing 16 to 19.5", e2)
    print("   dates:", ", ".join(f"{i.date()} {x.v:.2f} ({x.chg2:.0%}) max19 {x.max19:.1f}" for i, x in e2.iterrows()))
nov = spaced(b.values, 20); show("VIX 16 to 19.5, non-overlapping 20", nov)
if live: print("today from 12/16 close:", f"{live/df.v.loc['2026-12-16']-1:.1%}", "3 sessions", f"{live/df.v.loc['2026-12-15']-1:.1%}")
