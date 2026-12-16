# Definitions for the group test, written before any regression was computed

**Written 2026-12-15 23:11 EST (`date`).** At this time only the price pull (`g1_prices.py`) had run; no return, concentration or regression figure had been computed.

## Data
- yfinance 1.4.1 adjusted daily closes (`auto_adjust=True`), one vendor. Simple daily returns r_t = P_t / P_{t-1} - 1.
- History: 2024-01-02 to the latest close (extended pull for the "is it new" question), 2026-07-01 onward for the tables the brief asks for.

## Episode and comparison windows
- **Episode:** base close 2026-10-06, returns 2026-10-07 to 2026-12-14 (47 sessions; the brief's window). A second column runs to 2026-12-15 because the vendor now has that close.
- **Pre-episode:** returns 2026-07-02 to 2026-10-06 (the brief's start, 2026-07-01, as base).
- **Long history:** returns 2024-01-03 to 2026-10-06, and rolling 60-session windows from 2024 onward.

## Concentration (part 1)
- Period log return L = sum of daily log returns ln(1 + r_t) over the episode (adds up day by day; equals ln of the period price ratio).
- Top-5 share = sum of the log returns of the five days with the largest ABSOLUTE log return, divided by L. Above 100% means the other days net to a loss; negative means the big days went against the period's direction.
- Second measure, the share of total absolute movement: sum of |top 5| / sum of all |daily log returns|. For 47 random-ish days this is about 25% to 30%; much higher means events.
- Same two measures on excess over SPY (r_i - r_SPY).

## The group regression (part 4)
- **Old-media basket B1 (primary), excluding Disney, equal weight, rebalanced daily:** CMCSA, CHTR, FOXA, NWSA, NXST, SIRI, AMCX, TKO. Excluded with reason: WBD and PSKY (vendor returns one row each), NFLX (streaming platform, the question treats it separately), LYV (live events, not media), OMC (advertising agency; shown as context only).
- **Basket B2 (robustness, large companies only):** CMCSA, CHTR, FOXA, NWSA, TKO.
- **Excess over SPY:** x_i,t = r_i,t - r_SPY,t. Basket excess = mean over members of x_i,t.
- **Model 1:** DIS excess_t = a + b * basket excess_t + e_t, ordinary least squares, separately on the pre-episode window, the long-history window and the episode window.
- **Model 2 (control for the not-technology factor):** the same with excess over RSP (equal-weighted S&P 500 fund) instead of SPY.
- **Model 3:** DIS excess over SPY on basket excess over SPY and XLK excess over SPY together.
- **Share accounted for:** over the episode, (b * sum of basket excess) / (sum of DIS excess), with b taken (i) from the pre-episode fit (out of sample), (ii) from the long-history fit (out of sample), (iii) from the episode's own fit (IN SAMPLE: this over-reads, because ordinary least squares on the same window divides the sum to fit it), and (iv) b = 1.
- **Is the relationship new:** the pre-episode and long-history b, correlation and R-squared against the episode's; and the rolling 60-session correlation of DIS excess with basket excess since 2024, with its percentile.
- Sensitivity named in advance: the same with Disney's results days (2026-11-17 and 2026-11-18) removed from the episode.
