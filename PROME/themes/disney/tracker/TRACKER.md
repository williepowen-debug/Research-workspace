# Disney price tracker

**Generated:** 2026-12-16 16:31 ET by `price_tracker.py` (do not edit by hand; re-run the script). **Last completed session:** 2026-12-16.

**Source and basis:** Yahoo Finance daily closes via yfinance, adjusted for dividends and splits; one vendor (SECONDARY). Travel = equal-weighted RCL CCL NCLH MAR HLT DAL UAL BKNG EXPE. Old media = equal-weighted CMCSA CHTR FOXA NWSA NXST SIRI AMCX TKO. Raw closes: `closes.csv`. Not a live price: re-check before any fill. **Ex-dividend days:** the vendor can take a day or more to book a dividend; until it does, that day's move for the paying stock is the raw price move, dividend not added back. Disney's $1.00 (ex-date 2026-12-16 per press, SECONDARY) was not booked at the vendor on 2026-12-16 16:30 ET, so the 12/16 Disney row reads about 0.77 points too low until it is.

## Cumulative return

| From | Disney | S&P 500 fund (SPY) | Equal-weighted S&P (RSP) | Technology fund (XLK) | Travel group | Old media group | Disney minus SPY | Disney minus travel | Disney minus old media |
|---|---|---|---|---|---|---|---|---|---|
| since 10/06 (start of the rise), close to close | +21.35% | -10.65% | -1.59% | -22.50% | +2.45% | +14.78% | +32.00% | +18.90% | +6.57% |
| since 12/14 (the close before Disney first fell with the travel group), close to close | -4.52% | -0.18% | -0.60% | +2.19% | -2.75% | -2.13% | -4.33% | -1.76% | -2.39% |

Group figures compound the daily equal-weighted mean (rebalanced daily).

## Last 20 completed sessions, daily

| Date | Disney close | Disney | SPY | Travel | Old media | Disney minus SPY | Disney minus travel | Disney minus old media |
|---|---|---|---|---|---|---|---|---|
| 2026-12-16 | $126.24 | -2.68% | +1.10% | -0.46% | -0.63% | -3.78% | -2.23% | -2.05% |
| 2026-12-15 | $129.72 | -1.88% | -1.27% | -2.31% | -1.51% | -0.61% | +0.42% | -0.38% |
| 2026-12-14 | $132.21 | +0.39% | -1.11% | -3.66% | -0.56% | +1.50% | +4.05% | +0.95% |
| 2026-12-11 | $131.70 | -0.54% | +0.25% | +3.01% | -0.63% | -0.79% | -3.55% | +0.10% |
| 2026-12-10 | $132.41 | -0.57% | -2.93% | -2.56% | -1.26% | +2.36% | +1.99% | +0.69% |
| 2026-12-09 | $133.17 | +0.08% | +0.05% | +2.44% | +0.10% | +0.02% | -2.37% | -0.03% |
| 2026-12-08 | $133.07 | +0.10% | +0.45% | +0.48% | +2.50% | -0.35% | -0.38% | -2.40% |
| 2026-12-07 | $132.94 | +2.24% | -0.95% | -1.73% | +2.05% | +3.19% | +3.97% | +0.19% |
| 2026-12-04 | $130.03 | +0.06% | -1.50% | -0.41% | +0.51% | +1.56% | +0.47% | -0.45% |
| 2026-12-03 | $129.95 | -1.07% | +0.04% | -0.01% | -0.83% | -1.11% | -1.06% | -0.24% |
| 2026-12-02 | $131.35 | +0.28% | -0.03% | +0.01% | +0.51% | +0.31% | +0.27% | -0.22% |
| 2026-12-01 | $130.98 | +1.86% | +0.84% | +2.13% | +0.52% | +1.02% | -0.27% | +1.34% |
| 2026-11-30 | $128.59 | +1.06% | +0.63% | +0.51% | +0.04% | +0.43% | +0.55% | +1.02% |
| 2026-11-27 | $127.24 | +1.31% | +1.62% | +1.28% | +1.92% | -0.32% | +0.03% | -0.62% |
| 2026-11-25 | $125.60 | +2.52% | -0.29% | -0.55% | +1.47% | +2.81% | +3.08% | +1.05% |
| 2026-11-24 | $122.51 | +1.86% | -0.49% | +0.72% | +2.20% | +2.35% | +1.15% | -0.34% |
| 2026-11-23 | $120.27 | +1.94% | +4.71% | +3.82% | +1.98% | -2.77% | -1.88% | -0.04% |
| 2026-11-20 | $117.98 | -1.89% | -3.64% | -3.00% | -1.84% | +1.75% | +1.11% | -0.05% |
| 2026-11-19 | $120.25 | -1.72% | -1.96% | -3.49% | -2.47% | +0.24% | +1.77% | +0.75% |
| 2026-11-18 | $122.36 | +4.63% | -0.31% | +1.46% | +0.23% | +4.94% | +3.17% | +4.40% |

Disney closes are dividend-adjusted, so they sit below the quoted close for dates before an ex-dividend day.

## How Disney has moved with each group

| Window | Correlation of Disney's daily return in excess of SPY with travel's | with old media's |
|---|---|---|
| last 20 sessions | +0.28 | +0.74 |
| last 40 sessions | +0.42 | +0.78 |

A correlation over 20 or 40 sessions is noisy; read it as a description, not a cause.

