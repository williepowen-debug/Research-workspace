"""Does the Yahoo daily-bar defect (WALTER 20261217-010: EURUSD=X close repeats the open) reach the dollar and yen daily bars HENRY used? Daily open/close beside the last hourly close before the next day's bar."""
import yfinance as yf
for t in ["EURUSD=X", "JPY=X", "DX-Y.NYB"]:
    d = yf.Ticker(t).history(start="2026-11-27", auto_adjust=False)[["Open", "Close"]]
    h = yf.Ticker(t).history(start="2026-11-27", interval="1h", auto_adjust=False)["Close"]
    hl = h.groupby(h.index.date).last(); o = d.copy(); o.index = [i.date() for i in d.index]
    o["hourly_last"] = hl; o["close=open"] = (o.Open-o.Close).abs() < 1e-6
    o["chg_daily%"] = o.Close.pct_change()*100; o["chg_hourly%"] = o.hourly_last.pct_change()*100
    print(t, f"close repeats open on {int(o['close=open'].sum())} of {len(o)} bars\n", o.round(4).to_string())
