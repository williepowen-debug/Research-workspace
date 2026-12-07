# Quotes on the ten largest-volume KRE option lines, 2026-12-07

Read 2026-12-07 18:35 ET (`date`), after the close, from the Yahoo chain via yfinance (one vendor). Per line it gives the last trade price, the end-of-day bid and ask, the session volume, Yahoo's open interest (the 12/04 close) and the time of the last trade. `pull.py` is the script that was run, and `yahoo_top10_lines_quotes.txt` is its output.

What these quotes cannot tell you:
- The bid and ask are end-of-day quotes, not the quotes at the moment of each trade. So they cannot say whether a buyer or a seller started a trade.
- The premium figures in OBS-KRW-101 are volume × 100 × the last price. They are an approximation, not traded value.
- Implied volatility is not read here; that is VIOLET's.

Kept apart from `options/2026-12-07_2/`, which is build.py's output and has its own manifest.
