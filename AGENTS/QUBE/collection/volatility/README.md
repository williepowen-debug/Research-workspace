# 4F — QQQ volatility profile (SET 4, topic 9)

**Status:** RULES ONLY. Committed before any figure; the commit is the timing receipt. No strategy language: what volatility levels imply for option prices or trades is VIOLET's and TERRY's.

## Rule
- **Data:** Yahoo daily open, high, low and close for QQQ and SPY, dividend-adjusted on all four fields (`auto_adjust=True`), 1999-03-10 to the last complete session. One vendor. ^VXN from Yahoo (plain level).
- **Realized volatility (RV):** sqrt(252) x the sample standard deviation of daily log close-to-close returns, over 10, 21 and 63 sessions. Reported: the value now and its percentile among all daily readings since 1999-03 and since 2004-01 (the charter's ex-bubble default).
- **QQQ against SPY:** RV21 and RV63 ratio QQQ/SPY now, with its percentile since 1999 and since 2004.
- **Overnight against session:** overnight = ln(open / prior close); session = ln(close / open). Share of variance from overnight = sum of squared overnight returns / (sum of squared overnight + sum of squared session). Reported for the last 63 sessions, each calendar year, and the full span. ⚠️ This is the baseline before near-round-the-clock trading (NYSE Arca from Sun 12/06): vendor opens after 12/07 may change meaning (the 3D finding), and every later reading must say so.
- **Down days against up days:** annualized root-mean-square of daily log returns on down days and on up days separately, last 63 sessions and full span; the down/up ratio now and its percentile among all rolling 63-session readings.
- **After each low:** for every trough in `episodes/EPISODES.tsv` (QQQ rows where the ledger has them; NDX rows otherwise, labelled ^NDX, using ^NDX closes from `prices/NDX.csv`), RV over the 21 and 63 sessions after the trough beside RV over the 21 and 63 sessions before it. The median "after" beside the median of all rolling windows. The current episode (trough 2026-11-20) is shown with the sessions it has so far, marked PARTIAL.
- **Implied, beside realized, dated:** ^VXN close; and the vendor chain's implied volatility at the strike nearest spot for the first monthly expiry 21 or more days out, from QUBE's saved snapshot `options/2026-12-03_0913/` (Yahoo `impliedVolatility`, vendor-computed). Plain levels; the comparison is a number, not a reading.
- **Labels:** every figure REPRODUCED (computed here) or REPORTED-ONLY (vendor field). No test, so no INFORMATIVE label.
