#!/usr/bin/env python3
"""Pull HYG daily bars (Yahoo via yfinance; adjusted and unadjusted) into sources/. Rebuild: .venv/bin/python -I <this file>"""
import pathlib, hashlib, datetime, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent
h = yf.Ticker("HYG").history(period="max", auto_adjust=False)
h.index = h.index.tz_localize(None)
f = HERE / "sources" / "yahoo_HYG.csv"; h.to_csv(f)
print(len(h), h.index[0].date(), h.index[-1].date(), hashlib.sha256(f.read_bytes()).hexdigest()[:16], datetime.datetime.now().isoformat(timespec="seconds"))
print(h.tail(3)[["Close", "Adj Close"]])
