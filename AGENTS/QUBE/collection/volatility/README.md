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

---

## RESULTS (run 2026-12-03 09:38 ET, after the rules commit; `scripts/run.py` → `out/run.txt`, `out/after_lows.csv`, `out/overnight_share_by_year.csv`, `out/ohlc_adjusted.csv`)

Yahoo adjusted OHLC 1999-03-10 to 2026-12-02 (6,977 sessions), one vendor. Every figure REPRODUCED except the two implied levels (REPORTED-ONLY, vendor).

| Measure (QQQ, 2026-12-02) | Now | Percentile since 1999 / since 2004 | Typical since 2004 (median) |
|---|---|---|---|
| RV10 | 53.2% | 95 / 98 | 16.0% |
| RV21 | 47.1% | 93 / 98 | 16.4% |
| RV63 | 31.3% | 81 / 91 | 16.7% |
| QQQ/SPY RV21 | 1.50 (SPY 31.4%) | 69 / 79 | 1.27 |
| QQQ/SPY RV63 | 1.57 (SPY 20.0%) | 78 / 89 | 1.25 |
| Down-day / up-day volatility, 63 sessions | 1.16 (33.3% / 28.6%) | 69 / 65 | 1.08 |
| Overnight share of variance, 63 sessions | 51.3% | — | 33.9% (2004 on, whole span) |

**In words:** QQQ is moving about three times as much as its usual since 2004 over the last two to four weeks, and about 1.5 times as much as the S&P 500, more than usual (the chip-led fall, P4). Down days are somewhat bigger than up days. **Half of QQQ's recent movement has happened between the close and the next open,** against about a third normally; 2026 as a year is 48.7%, the second-highest since 1999 (2020: 54.8%).

⚠️ **Baseline for the move to near-round-the-clock trading:** the overnight share by year 1999–2026 is in `out/overnight_share_by_year.csv` (2024 40.9%, 2025 34.9%, 2026 48.7%). From Mon 12/07 the vendor's "open" may include overnight trading on NYSE Arca (3D), so every later reading must say which open it uses.

**After past lows (episode ledger, 34 completed troughs; ^NDX before QQQ existed):** median RV21 27.8% in the 21 sessions before a low and 24.8% in the 21 after; RV63 27.4% → 23.2%. Volatility fell after the low in 26 of 34 cases, but it stayed well above the all-window median (RV21 16.4%): calm does not come back quickly. ⚠️ Exceptions are the bubble years and April 2025 (RV21 35.5% → 47.9%). **The current low (2026-11-20, PARTIAL, 7 sessions after):** 39.5% before, 45.9% since: volatility has not yet started to settle.

**Implied, beside realized (plain levels):** ^VXN 26.46 [2026-12-02 close, Yahoo]. Yahoo's chain, read 2026-12-03 09:38 ET before the open, January 15 2027 expiry, strike 665 (spot 666.26, the 12/02 close): call 23.6%, put 24.7% (vendor-computed; pre-open quotes can be stale). ⚠️ Deviation from the rule: the saved 09:13 snapshot carries no implied-volatility field, so the chain was read again at run time. Beside RV21 47.1% and RV63 31.3%. What that gap means is VIOLET's read; nothing here interprets it.
