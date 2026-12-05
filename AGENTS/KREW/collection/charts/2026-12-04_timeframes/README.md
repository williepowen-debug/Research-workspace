# KRE at four zoom levels, 2026-12-04 evening

Will asked in this window (2026-12-04 20:13 ET) for different views of KRE's chart over the past week, month and longer. It is on KREW's board (https://claude.ai/artifact/G3WFfLp8bbAREnRSctv7xs), section "KRE at four zoom levels", elements e137 to e275 (meta order v3), below the chart read (`../2026-12-04_chart-read/`).

- `pull.py`: Yahoo intraday bars via yfinance (regular session), KRE, SPY, KBWB: 30-minute for one month (11/5 to 12/4, 267 bars each) and 5-minute for this week (11/30 to 12/4, 390 bars each). Pulled once, sequentially, 2026-12-04 20:13 ET, into `source/`. No block.
- `analysis.py`: every figure (returns by window with dividends, range position, volatility, volume by price, overnight vs session, half-hour sums, the week's days, monthly and weekly averages). Output: `analysis_output.txt`.
- `board_elements.py`: builds the board elements; `board_writes.json` holds the writes as built (e163 and e274 corrected before or at writing: the week's fall was mostly in trading hours, sessions −4.07% vs overnight −1.08%, not "at the open").

**Status: descriptive, one vendor (Yahoo).** The volume-by-price figures are estimates (each day's volume spread evenly across its high–low range). The time-of-day pattern (KRE's extra weakness against SPY in the first 90 minutes, 21 sessions) is SEEN, not tested. No odds line moves (`THESIS.md` v3). Observation: OBS-KRW-087.

**Added 2026-12-04 20:2x ET (Will relayed QUBE's evidence ranking of chart views, "Lets consider this too"):** `long_views.py` (output `long_views_output.txt`) reads KRE on the four ranked views; `board_long_views.py` builds section "Which view to trust" (e276 to e308, meta order v4; writes in `board_writes_long_views.json`). Readings only, no outcome read, nothing tested; the papers' findings are QUBE's relay from search, not re-read here. Observation: OBS-KRW-088.

**Board update 2026-12-04 21:2x ET (THESIS v4 after Q31/Q32):** e2, e21, e27, e30, e31, e36, e37, e72, e135 (odds 50 / 11 / 60, bars rescaled at 440 px per 100%), and e304, e305, e308 (the views section now carries the test results; the "not tested on KRE" caveat replaced). All by `update` at version 1 → 2.
