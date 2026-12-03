#!/usr/bin/env python3
"""Pull ^VIX and ^VIX3M daily closes (Yahoo via yfinance) into sources/. Rebuild: .venv/bin/python -I <this file>"""
import pathlib, hashlib, datetime, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent
for t in ("^VIX", "^VIX3M"):
    h = yf.Ticker(t).history(period="max", auto_adjust=False); h.index = h.index.tz_localize(None)
    f = HERE / "sources" / f"yahoo_{t.strip('^')}.csv"; h.to_csv(f)
    print(t, len(h), h.index[0].date(), h.index[-1].date(), hashlib.sha256(f.read_bytes()).hexdigest()[:16], datetime.datetime.now().isoformat(timespec="seconds"))
