#!/usr/bin/env python3
"""5C/5E source: KRE and SPY daily OHLCV + dividends (Yahoo, unadjusted), 2006-06-22 to the last settled close; and the KRE option chain for the two nearest monthly expiries (one read, stamped)."""
import pathlib, time, json, pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent; S = HERE / "source"
now = pd.Timestamp.now(tz="America/New_York"); end = now.normalize().tz_localize(None) + (pd.Timedelta(days=1) if now.hour * 60 + now.minute >= 16 * 60 + 30 else pd.Timedelta(0))
for t in ["KRE", "SPY"]:
    f = S / f"{t}_ohlc.csv"
    if f.exists(): continue
    df = yf.download(t, start="2006-06-22", end=end.strftime("%Y-%m-%d"), auto_adjust=False, actions=True, progress=False)
    if isinstance(df.columns, pd.MultiIndex): df.columns = df.columns.get_level_values(0)
    df[["Open", "High", "Low", "Close", "Volume", "Dividends"]].to_csv(f); print(t, len(df), df.index[0].date(), df.index[-1].date()); time.sleep(0.4)
k = yf.Ticker("KRE"); spot = k.fast_info["last_price"]; read = pd.Timestamp.now(tz="America/New_York").strftime("%Y-%m-%d %H:%M ET")
rows = []
for exp in ["2026-12-18", "2027-01-15"]:
    if exp not in k.options: print("expiry not listed:", exp); continue
    ch = k.option_chain(exp)
    for side, d in (("call", ch.calls), ("put", ch.puts)):
        d = d.assign(dist=(d.strike - spot).abs()).nsmallest(3, "dist")
        for _, r in d.iterrows(): rows.append(dict(read=read, spot=spot, expiry=exp, side=side, strike=r.strike, iv=r.impliedVolatility, bid=r.bid, ask=r.ask, last=r.lastPrice, volume=r.volume, oi=r.openInterest))
    time.sleep(0.4)
pd.DataFrame(rows).to_csv(S / f"kre_iv_read_{read[:10]}_{read[11:13]}{read[14:16]}.csv", index=False); print("chain read", read, "spot", spot)
