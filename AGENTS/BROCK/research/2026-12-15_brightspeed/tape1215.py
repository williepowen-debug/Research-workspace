"""12/15 tape: daily close change and 5-minute path for managers, lending funds, controls.
Vendor: yfinance (same vendor as FORGE fetch.py). Prints percent; closes are vendor closes."""
import yfinance as yf, pandas as pd
T = ["APO","ARES","BX","KKR","OWL","CG","ARCC","FSK","OBDC","BXSL","OCSL","BIZD","HYG","JNK","SPY","LUMN"]
d = yf.download(T, start="2026-12-08", end="2026-12-16", interval="1d", auto_adjust=False, progress=False)["Close"]
print("DAILY CLOSES (vendor)"); print(d.tail(3).round(2).T.to_string())
chg = (d.iloc[-1]/d.iloc[-2]-1)*100
print("\n12/15 vs 12/14 close, percent"); print(chg.round(2).to_string())
m = yf.download(T, start="2026-12-15", end="2026-12-16", interval="5m", auto_adjust=False, progress=False)["Close"]
m.index = m.index.tz_convert("America/New_York")
prev = d.iloc[-2]
pts = ["09:35","10:00","10:30","11:00","12:00","13:00","14:00","15:00","15:55"]
rows = {}
for p in pts:
    sel = m.between_time(p, p)
    if len(sel): rows[p] = ((sel.iloc[0]/prev-1)*100).round(2)
print("\n5-minute path vs 12/14 close, percent (bar start ET)"); print(pd.DataFrame(rows).to_string())
