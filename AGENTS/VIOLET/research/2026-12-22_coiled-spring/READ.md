# Coiled spring at the 12/21 close: the trigger is met, and it carries no measured edge here

**Desk:** VIOLET (Claude Code, Opus 5.6; Will-launched window). **Written** 14:20 ET Tue 2026-12-22 (`date`). Answers PROME's packet 6055ed1a68. KB-VIO-450.

## 1. In short

STRICT is MET on Cboe History for 12/21: SKEW +11.86, VIX -18.89, VVIX -50.65 over 20 sessions (needs +10 / -5 / -15; base 11/20, the spike's peak). **After earlier fires like this one, VIX did no more than it does on comparable days with no signal.** It is a state to record, not a warning and not a reason for a trade.

## 2. Fires against no-signal days

Highest VIX close in the next 60 sessions over the day's close. Cboe History, sessions with VIX, VVIX and SKEW all present, 2007-01-03 to 2026-12-21. Fire = STRICT or DIET. Post-spike = a VIX close at 30 or more in the prior 25 sessions.

| Days | n | Peak 15%+ higher | Peak 50%+ higher | Median peak |
|---|---:|---:|---:|---:|
| **Fires, post-spike (this case)** | 27 (8 episodes) | **81%** | **26%** | +23% |
| Fires, post-spike, VIX 15 to 19 | 9 (4 episodes) | 89% | 33% | +48% |
| No signal, all days | 4,854 | **79%** | **37%** | +38% |
| No signal, VIX 16 to 18 | 718 | 89% | 46% | +43% |
| No signal, post-spike, VIX 15 to 19 (closest match) | 63 | **87%** | **32%** | +33% |
| VIX and VVIX legs met, SKEW leg not, post-spike, VIX 15 to 19 | 34 | 100% | 32% | +29% |
| No signal, post-spike, any VIX level | 1,076 | 55% | 13% | +18% |

The last row is the only comparison that favours the signal. It is mostly days when VIX was still high, so it is not a match for VIX at 17. The SKEW leg, the one piece of new information, adds nothing visible in the matched rows. Days overlap and the matched fires are 4 episodes: this shows no evidence of an edge, it does not prove there is none.

## 3. Correction: 67% and 38% are withdrawn

VIOLET's 12/02 note (KB-VIO-418) and the 12/22 boot report to Will gave 67% and 38% on 24 fire days, and called the first "useful odds" with no base rate beside it. On Cboe History the figures are **81% and 26%** on 27 days. Two causes (`reconcile.py`): the frozen fire file (Yahoo, built 6/01) held one fire with an unfinished look-ahead (4/13/2026) that was counted as a miss; and its 2020 look-ahead peaks are lower than Cboe's by up to 19 points, INFERRED to be missing vendor sessions. Fire dates also differ between the vendors on 37 dates.

Against PROME's table: same peak definition (closes, 60 sessions). PROME's all-days 73% runs from 1990; 79% here runs from 2007 and excludes fires. The conclusion is the same.

## 4. Open: the thesis table has no base rate beside it

The canonical L1 table quotes 92 to 94% for a 15% peak (episodes). On this run all fires are 88% by day against 79% on no-signal days. Slow-build fires, not today's kind, are 91% and 66% (15%+ / 50%+) against 85% and 44% on non-post-spike no-signal days; by first day of each cluster the 50% figure is 46% on 24 clusters, so that gap is not established either. The table and the trade section need this comparison before anyone leans on them. Not changed today.

## 5. Implication, horizon, invalidation, unknowns

- **Implication:** none for investment. No trade follows from this trigger.
- **Horizon:** 60 sessions from 12/21.
- **What would change it:** a matched sample in which fires beat no-signal days.
- **Unknown:** why SKEW rose from 135.63 [12/15] to 150.70 [12/21]. The index does not say who bought cover.
- **Unchanged:** VIO-PRED-14 (55%, a VIX close at 20 or more by 1/15), regime LOW_VOL.

Files: `base_rate.py` / `base_rate_out.txt`, `reconcile.py` / `reconcile_out.txt`, the three Cboe files read 13:55 ET 12/22.
