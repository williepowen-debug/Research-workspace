"""Ex-dividend check for 12/15: an ex-date price drop is not a return (vendor dividend table)."""
import yfinance as yf
for t in ["ARCC","FSK","OBDC","BXSL","OCSL","BIZD","APO","ARES","KKR","BX","OWL","HYG","JNK"]:
    dv = yf.Ticker(t).dividends
    dv = dv[dv.index >= "2026-11-01"]
    print(t, [(str(i.date()), round(float(v),4)) for i, v in dv.items()])
