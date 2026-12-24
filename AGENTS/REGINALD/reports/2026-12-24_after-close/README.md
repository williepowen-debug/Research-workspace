# REGINALD after-close, Thu 2026-12-24, a half day (D:L1623)

**Written:** 2026-12-24 16:22 ET (`date`). PROME prome-a29, Claude Code, Opus 5.6, laptop. US stocks closed 13:00 ET; the bars read from 16:15 ET are full settled closes. Next session Mon 12/28.

| Item | Result | File |
|---|---|---|
| REG-T-01 (KRE close under $60.00, unadjusted) | **NOT FIRED.** $61.54, Yahoo daily bar (16:15:03 and 16:16 ET, identical) and Nasdaq "Closed at Dec 24, 2026 1:00 PM ET". $1.54 above; $6.78 under $68.32 | grade_settled_A, _B.txt |
| REG-39 window 9 (12/21 → 12/24) | **−0.09%**, nine names, not TRUE; PFF +0.80%. Every session of the window present on Yahoo for all nine | grade_settled_B.txt |
| REG-T-02 (WAL) | $63.94, exit run 0 of 3 | grade_settled_B.txt |
| Yahoo's 12/22 bars | **RESTORED**, equal to Nasdaq's closes saved 12/23 for KRE, WAL, FLG, SPY, IWM, PFF, HYG, HBANL, HBANM, OZKAP, VLYPO and VLYPP (to the cent) | `../2026-12-23_after-close/nasdaq_1222_reread.txt` |
| 12/10 to 12/23 closes, both routes | KRE, WAL, HBANL, OZKAP agree on all ten sessions (16:19 ET) | settled_bars_live.txt |
| Next window (12/28, base 12/22) | −0.01% after two sessions, context only | next_window_out.txt |
| Credit and funding [12/23] | HY 355, CCC 1,332, 3.75×, HY-led; SOFR 4.19 − IORB 4.15 = +4 bp; SOFR99 +12 bp. Primary credit still $8.921B [12/16] | fred_cells.txt |
| H.8, H.4.1 | Not out at 16:18 ET: the Fed's pages show 12/18 and 12/17 | read in session |
| KRE residual 12/24 | +0.73 log point after SPY, size and the 10-year; volume 0.39 of average, a half day | day_residual_out.txt |
| Base rate, KRE under $60 in 4 sessions | 24% since 2010, 27% since 2023, 19% at similar volatility, 15% to 19% random walk | base_rate_out.txt |
| Short interest, 12/15 against 11/30 | Up at 13 of 14 banks, median +7.0%; HBAN +27.0%, ZION +17.8%, FLG +15.8%; KRE +15.3% | short_interest_out.txt |
| Huntington preferreds from 11/27 | HBANL +1.09%, HBANM −3.46%, peer median +0.01% (n=26). Price only; names nothing | huntington_control_out.txt |
| Bank filings, failures | No new bank filing that names trouble; no failure since 11/27 | edgar_sweep_out.txt |
| Sites | Yahoo, api.nasdaq.com, SEC, api.fdic.gov, FRED, www.federalreserve.gov, api.finra.org answered. www.mass.gov refused one request (403, 16:20 ET; already on the stop list) | |

**Repairs (D:L1859):** `scripts/settled_bars.py` F1 to F7 and F9, `scripts/thresholds.py` F8, commit 735c084767. IMPLEMENTED · TESTED (selftests 20/20 and 17/17, selftests.txt; with the exit code disabled the first drops to 10/20) · NOT INDEPENDENTLY VERIFIED. Limit unchanged: a session missing on both routes is not detected.
