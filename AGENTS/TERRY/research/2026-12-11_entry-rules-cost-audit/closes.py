import sys, yfinance as yf, pandas as pd
tick = sys.argv[1:]
d = yf.download(tick, start="2026-08-01", end="2026-12-12", auto_adjust=False, progress=False)["Close"]
d.index = d.index.strftime("%Y-%m-%d")
d.round(2).to_csv("closes.csv")
print(d.tail(4).round(2).to_string())
