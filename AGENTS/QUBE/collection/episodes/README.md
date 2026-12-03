# QUBE episode ledger (SET 3A) — every fall of 10% or more

## Definitions (written 2026-12-02 23:00 EST, BEFORE `build.py` read any output; the commit is the timing receipt)

**Rows:** A1's drawdown tables are extended, not rebuilt (`collection/2026-12-02_A1_price-history/derived/`). QQQ episodes (`drawdowns_10pct_QQQ.csv`, 1999-03 onward) plus the Nasdaq-100 index (^NDX, `drawdowns_10pct_NDX.csv`) for episodes whose peak precedes QQQ's launch (1999-03-10). `series` says which. ⚠️ 1999–2003 rows carry A1's integrity caveat (QQQ and ^NDX disagree in that era; mean daily gap 0.49pp); they stay in the ledger and are excluded from the similarity rule.
**Columns added (A1's columns kept as they are):**
- `event_near_low`: scheduled events (payrolls, CPI, FOMC decisions, top-five earnings reaction sessions) within ±2 sessions of the trough, taken mechanically from `collection/events/sources/event_dates.tsv` (primary calendars). A narrative cause (a war, a bank failure) is entered only with a primary or dated source in the same row; otherwise `UNKNOWN`. Never from memory.
- `d10y_bp`: change in the 10-year yield (FRED DGS10), peak date to trough date, basis points.
- `chips_rel_pp`: SMH return minus QQQ return, peak to trough, percentage points (SMH from 2000-06-05; earlier blank).
- `breadth`: QQEW return minus QQQ return, peak to trough (QQEW from 2006-05). `narrow` if QQEW fell at least 2 pp LESS than QQQ (the big names fell more); `broad` if QQEW fell at least 2 pp MORE; `even` otherwise; blank before 2006. Holdings-based contribution (2C's method) is possible only for the present episode (one N-PORT); it is stated in the paragraph, not the column.
- Forward returns at 21, 63 and 126 sessions (1, 3 and 6 months), QQQ close to close (^NDX for pre-QQQ rows): (a) from the trough (⚠️ hindsight: a trough is known only later); (b) from the **rebound point**: the first close after the 10% cross that is at least 8% above the lowest close since the peak while still at least 5% under the peak (2C Q6's rule, peak = the episode peak). Blank where the window is incomplete or there is no rebound point.
**Similarity rule (fixed before looking):** features = depth_pct, sessions_peak_to_trough, d10y_bp, chips_rel_pp. Eligible = rows with all four, peak 2004 or later (outside the integrity window), excluding the present episode. Each feature is z-scored over eligible rows plus the present one; distance = Euclidean over the four z-scores. The three nearest are "most like the present". `breadth` is shown beside them, not in the distance (history too short). The present episode's values: peak 2026-10-06, trough 2026-11-20 (provisional: an episode is not over until recovery).

## Result, run 2026-12-02 (`EPISODES.tsv`, `similarity.txt`)

35 episodes: 15 ^NDX from 1986 to 1999 and 20 QQQ from 1999. ⚠️ **Inherited gap:** A1 measures falls from the all-time high, and QQQ stayed under its March 2000 peak until about 2015. So the 2000–2015 era is one row: 2008, 2010, 2011 and 2015–16 are not separate episodes here. SET 2C's Q6 covers them on a 252-session-high basis. A 252-session ledger is a next-session proposal, not done tonight. Narrative causes are all `UNKNOWN`: no primary source was read for them. `event_near_low` is mechanical, from the 2015+ event file.

**Most like the present, by the rule fixed above** (12 eligible episodes, all from 2018 on; the present: −19.9% in 33 sessions, the 10-year −35 bp, chips −16.84 pp behind QQQ, breadth even):
1. **Jul–Aug 2024** (distance 1.20): −13.6% in 20 sessions, the 10-year −32 bp, chips −11.3 pp, narrow. Repaired 2024-11-06. From its rebound point (2024-08-15): +8.0% at 3 months, +13.7% at 6.
2. **Feb–Apr 2025** (1.54): −22.9% in 34 sessions, −27 bp, chips −7.2 pp. Repaired 2025-06-24. From its rebound point (2025-04-09): +18.9% at 3 months, +31.1% at 6.
3. **Jun–Jul 2026** (1.81): −11.3% in 39 sessions, +21 bp, chips −8.9 pp, narrow. Repaired 2026-09-22. No rebound point under the rule (too shallow).

All three nearest repaired. **This does not say the present one will:** there are 12 eligible rows, all from one bull regime (2018–2026). The 2018 and 2022 failures (rebound points 2018-12-03 −0.5% and 2022-02-02 −10.6% at 3 months) sit further away on these four features. The present episode is the most chip-led of the 13 since 2018: chips −16.84 pp, against −11.26 at the next most (Jul–Aug 2024).
