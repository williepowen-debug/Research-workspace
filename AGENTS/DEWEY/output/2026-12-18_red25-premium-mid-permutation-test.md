# RED-25: permutation test on the PREMIUM minus MID median gap (10/01 CARL-DR-3 cohorts)
**Date:** 2026-12-18 (written 2026-12-18 15:55 ET) | **Mode:** Cold (measurement request) | **Confidence:** High on the arithmetic for the cuts ending 7/24/26; Medium-High for the three cuts ending 10/1/26 (they rest on a reconstructed intraday price) | **Commission:** RED packet 2026-12-08; DOCKET line 1539 (duplicate row: line 1605)
**RED grades RED-25. This file supplies the p-values only.**

## Key Finding

**The lowest p-value across the six cuts is 0.5963 (C0, 7/25/25 to 10/1/26).** None of the factor-residual cuts (C1, C1b, C2) is below 0.6640. The rebuild reproduced the 10/01 figures first.

| Cut | PREMIUM minus MID median gap (log points) | p, two-sided | Published 10/01 gap |
|---|---|---|---|
| C0 raw, CARL window (7/25/25 to 7/24/26) | -7.60 | **0.6562** | -7.6 |
| C0 raw, 7/25/25 to 10/1/26 | +13.02 | **0.5963** | +13.0 |
| C0 raw, 2026 YTD to 10/1/26 | -3.92 | **1.0000** | -3.3 |
| C1 out-of-sample factor residual, CARL window | -3.02 | **0.7456** | -3.0 |
| C1b same, to 10/1/26 | -4.30 | **0.6640** | -4.1 |
| C2 in-sample factor residual, CARL window | +2.99 | **1.0000** | +3.0 |

**As run:** seed 7, 20,000 shuffles per cut, 11 PREMIUM and 13 MID names, labels unchanged from 10/01. Each cut restarts the generator at seed 7.

**Why two p-values are exactly 1.0000:** with groups of 11 and 13, the two medians always fall on opposite sides of the pooled middle, so no shuffle can give a gap smaller than the distance between the 12th and 13th ranked names. In C0 YTD (3.9193) and C2 (2.9884) the observed gap IS that minimum (checked), so every shuffle ties or exceeds it.

## Evidence: the rebuild reproduces 10/01

Tolerances were written before any figure was computed (`ACCEPTANCE.md`). Rebuilt (published):

| Cut | PREMIUM | VALUE | MID | LOW-INC CREDIT | VALUE minus MID p |
|---|---|---|---|---|---|
| C0 CARL | -23.0 (-23.0) | -9.9 (-9.9) | -15.4 (-15.4) | -18.2 (-18.2) | 0.7104 (0.72) |
| C0 to 10/1 | -19.9 (-19.9) | -20.1 (-19.8) | -32.9 (-32.9) | -26.3 (-26.7) | 0.2914 (0.28) |
| C0 YTD | -25.6 (-25.6) | -16.7 (-16.5) | -21.7 (-22.4) | -29.9 (-30.1) | 0.3880 (0.39) |
| C1 | -36.1 (-36.1) | -5.3 (-5.3) | -33.1 (-33.1) | -59.4 (-59.4) | 0.0004 (0.001) |
| C1b | -45.8 (-45.7) | -6.3 (-6.3) | -41.5 (-41.7) | -62.3 (-62.4) | 0.0010 (0.001) |
| C2 | -23.6 (-23.6) | -3.0 (-3.0) | -26.6 (-26.6) | -45.7 (-45.7) | 0.0231 (0.022) |

AZO, ORLY, YETI and WSM explained, actual and residual figures all match within 0.1 point.

**The one reconstruction choice.** The 10/01 report's last price row was intraday. Using the final 10/01 close, the gate FAILED (C0 to 10/1 p 0.366 against 0.28; C0 YTD MID -19.0 against -22.4 and p 0.521 against 0.39), and the test was not run on it. A rule written before looking then tried Yahoo's 9:30, 10:30, 11:30 and 12:30 ET bar opens: only **12:30 ET** passed. The 10/01 report was committed at 12:29 ET, so that price point is the nearest one served, not the original one. PREMIUM minus MID p-values were not computed during that choice. C0 CARL, C1 and C2 do not depend on it.

## Counter-Evidence and limits

- **A high p-value is not evidence that the two groups are equal.** With 11 and 13 names only a large gap can be told from noise: VALUE minus MID at about +13 points returned p of about 0.29.
- **The cohort labels are DEWEY's and were not blind:** they were assigned on 10/01 after the raw returns had been seen.
- The C0 YTD gap differs from the published one by 0.6 point (MID median -21.7 against -22.4), within tolerance. MID includes three car dealers (AN, LAD, ABG) whose 12:30 ET prices were 0.6% to 3.1% below that day's close.
- The seed reproduces the result only with the generator used here (NumPy `default_rng(7)`). The 10/01 generator was not recorded; the small p differences above are consistent with a different one.

## Source Quality Assessment

Prices: Yahoo Finance via `yfinance`, pulled 2026-12-18, vendor data, not exchange-official; now frozen in the research folder. 10-year yield: FRED `DGS10` [PRIMARY], cut at 9/29/2026, the last value available on 10/01. **IMPLEMENTED and TESTED by DEWEY (reproduction gate); NOT independently verified.**

## References

- Code, frozen inputs, gate and raw result: `AGENTS/DEWEY/research/2026-12-18_red25-permutation/` (`dr3.py`, `cohorts.py`, `pull_prices.py`, `ACCEPTANCE.md`, `red25_result.tsv`). Re-run from that folder: `python dr3.py reproduce 12:30`, then `python dr3.py red25`.
- Base report: `AGENTS/DEWEY/output/2026-10-01_carl-dr3-consumer-discretionary-cross-section-anomaly.md`.
- Spec: `AGENTS/DEWEY/inbox/processed/2026-12-08_from-RED_RED-25-premium-mid-permutation-test.md`.
- Yahoo Finance https://finance.yahoo.com · FRED https://fred.stlouisfed.org/series/DGS10 (accessed 2026-12-18).

## Process Report

**Searches run:** none; two data pulls (Yahoo, FRED).
**Data gaps:** the original 10/01 price file and code do not exist. America's Car-Mart (CRMT) no longer downloads for that period under its old ticker; history read from CRMTQ (LOW-INCOME CREDIT only, not in RED's test).
**Source frustrations:** Yahoo restates daily history for later splits but not hourly bars. MTUM and QUAL split 4-for-1 on 11/05/2026, which first put C1b off by over 100 points; fixed from Yahoo's split record before the gate passed, with a guard added.
**Confidence in findings:** as in the header.
**If I had more time/tools:** an independent re-run by another desk.
**Suggestions:** any report whose statistic may be re-tested saves its code and inputs on the day.
