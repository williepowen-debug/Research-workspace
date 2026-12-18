#!/usr/bin/env python3
"""Micron's one-day reaction to its last earnings reports (vendor closes), for scale against the 12/17 straddle."""
import yfinance as yf, warnings; warnings.filterwarnings("ignore")
h = yf.Ticker("MU").history(period="5y", auto_adjust=False); h.index = h.index.tz_localize(None).normalize(); c = h.Close
ds = ["2023-12-20","2024-03-20","2024-06-26","2024-09-25","2024-12-18","2025-03-20","2025-06-25","2025-09-23","2025-12-17","2026-03-18","2026-06-24","2026-09-30","2026-12-17"]
for d in ds:
    i = c.index.get_indexer([d])[0]
    if i < 0 or i + 1 >= len(c): print(d, "n/a"); continue
    print(d, round(c.iloc[i], 2), "open", f"{h.Open.iloc[i+1]/c.iloc[i]-1:+.1%}", "close", f"{c.iloc[i+1]/c.iloc[i]-1:+.1%}")
