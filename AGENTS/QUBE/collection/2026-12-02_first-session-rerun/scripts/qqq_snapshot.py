import yfinance as yf, numpy as np, pandas as pd, datetime as dt
q = yf.Ticker("QQQ").history(period="2y", interval="1d", auto_adjust=False, prepost=False)
q.index = q.index.tz_localize(None)
c = q["Close"]; v = q["Volume"]
print("last 8 bars (regular session, unadjusted):")
print(q[["Open","High","Low","Close","Volume"]].tail(8).round(2).to_string())
ath_c = c.max(); ath_d = c.idxmax()
ath_h = q["High"].max(); ath_hd = q["High"].idxmax()
last = c.iloc[-1]; ld = c.index[-1]
print(f"\nlast close {last:.2f} on {ld.date()}")
print(f"ATH close {ath_c:.2f} on {ath_d.date()}  ; ATH intraday {ath_h:.2f} on {ath_hd.date()}")
print(f"drawdown from ATH close: {100*(last/ath_c-1):.2f}%")
for d in ["2026-08-04","2026-09-30","2026-10-31","2026-11-28"]:
    s = c[:d]
    print(f"close on/before {d}: {s.iloc[-1]:.2f} ({s.index[-1].date()}) -> change to last {100*(last/s.iloc[-1]-1):+.2f}%")
r = np.log(c).diff()
for n in (10,20):
    rv = r.rolling(n).std()*np.sqrt(252)*100
    pct = (rv.iloc[-504:] < rv.iloc[-1]).mean()*100
    print(f"RV{n} {rv.iloc[-1]:.1f}%  (pctile vs 2y {pct:.0f})")
print(f"volume 20d avg / 1y avg: {v.iloc[-20:].mean()/v.iloc[-252:].mean():.2f}x")
rng = (q["High"]-q["Low"])/q["Close"].shift(1)*100
print(f"avg daily range 10d {rng.iloc[-10:].mean():.2f}% vs 1y {rng.iloc[-252:].mean():.2f}%")
for n in (20,50,200):
    print(f"SMA{n}: {c.iloc[-n:].mean():.2f}")
# monthly path since Aug
m = c["2026-07-01":].resample("ME").last()
print("\nmonth-end closes:"); print(m.round(2).to_string())
# 3-month high/low
w = q["2026-08-01":]
print(f"\nsince 2026-08-01: high close {w.Close.max():.2f} ({w.Close.idxmax().date()}), low close {w.Close.min():.2f} ({w.Close.idxmin().date()})")
# drawdowns >=5% since Aug
peak = c["2026-06-01":].cummax(); dd = c["2026-06-01":]/peak-1
print(f"max drawdown since 2026-06-01: {100*dd.min():.2f}% bottom {dd.idxmin().date()}")
for t in ["^NDX","^VXN","^VIX"]:
    h = yf.Ticker(t).history(period="1y", auto_adjust=False); h.index=h.index.tz_localize(None)
    x=h["Close"]; pct=(x<x.iloc[-1]).mean()*100
    print(f"{t}: last {x.iloc[-1]:.2f} on {x.index[-1].date()} (1y pctile {pct:.0f}); prev {x.iloc[-2]:.2f} {x.index[-2].date()}")
