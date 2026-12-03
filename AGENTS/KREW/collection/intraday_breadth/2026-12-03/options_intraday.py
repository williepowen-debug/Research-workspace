#!/usr/bin/env python3
"""KRE listed options, 12/03 intraday: today's call and put VOLUME so far (Yahoo chain, lines whose last trade is today), largest lines. Plain counts; no implied volatility (VIOLET's), no dealer positioning (HENRY's). One vendor; volume is partial-session."""
import pathlib, time, pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent
now = pd.Timestamp.now(tz="America/New_York"); today = now.date()
t = yf.Ticker("KRE"); rows = []
for e in t.options:
    ch = t.option_chain(e)
    for side, df in (("C", ch.calls), ("P", ch.puts)):
        df = df.copy(); df["expiry"] = e; df["side"] = side; rows.append(df)
    time.sleep(0.3)
a = pd.concat(rows); a["ltd"] = pd.to_datetime(a.lastTradeDate).dt.tz_convert("America/New_York").dt.date
a["volume"] = a.volume.fillna(0); a["openInterest"] = a.openInterest.fillna(0)
a.to_csv(HERE / f"options_chain_read{now:%H%M}.csv", index=False)
td = a[a.ltd == today]
c, p = td[td.side == "C"].volume.sum(), td[td.side == "P"].volume.sum()
print(f"read {now:%Y-%m-%d %H:%M} ET; {len(a)} lines, {len(td)} traded today; volume so far: calls {c:,.0f}, puts {p:,.0f}, total {c+p:,.0f}, put/call {p/c:.2f}")
print(f"open interest (prior session): calls {a[a.side=='C'].openInterest.sum():,.0f}, puts {a[a.side=='P'].openInterest.sum():,.0f}")
print("by expiry (today's volume):"); g = td.pivot_table(index="expiry", columns="side", values="volume", aggfunc="sum").fillna(0); print(g.astype(int).to_string())
print("largest lines today:"); print(td.nlargest(12, "volume")[["expiry", "side", "strike", "volume", "openInterest", "lastPrice"]].to_string(index=False))
