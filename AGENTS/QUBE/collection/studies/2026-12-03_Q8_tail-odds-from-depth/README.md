# Q8 — the left tail from today's depth (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q8 and the wave-1 common frame, committed at 66787de182 (2026-12-03 12:30 ET), BEFORE this run. **Run:** 2026-12-03 about 12:31 ET, `run.py`; transcript `result.txt`. **Data:** ^NDX daily closes, Yahoo (A1 `sources/yahoo_NDX.csv`), 1987 onward, situation days in 1999–2003 excluded, last eligible situation day 2026-09-02. One vendor. **Test count:** 7th pre-defined test (1 of the first 6 passed).

| Arm (all days 10–15% under the all-time high close) | Days / episodes | Further 10% fall within 63 sessions (days / episodes) | New low (days / ep.) | Worst close, 10th pctile (days) | 63-session median, up (days) |
|---|---|---|---|---|---|
| BASE (the 722-day base rate) | 722 / 75 | 15% / 15% | 39% / 45% | −11.9% | +8.4%, 83% |
| REBOUND (also 8%+ above the prior 21-session low: today's state) | 126 / 13 | 19% / 15% | 15% / 15% | −17.4% | +11.8%, 76% |
| NON-REBOUND | 596 / 70 | 14% / 16% | 44% / 49% | −11.5% | +8.3%, 84% |
| DRIFT (any day) | 8,737 / 417 | 19% / 18% | 29% / 28% | −13.5% | +4.8%, 72% |

**Pre-stated reading:** a further 10% fall followed 19% of REBOUND days vs 14% of NON-REBOUND days, a gap of +5 points (10 needed). REBOUND vs BASE was +4 points (5 needed). ⇒ **TESTED, NO EDGE.** On episodes the gap is 0. Whether a rebound is under way does not change the tail odds in this record.

**Description only, not tested:**
- ★ **Being 10–15% under the high has carried LESS tail risk than an ordinary day, not more.** A further 10% fall followed within 3 months on 15% of depth days vs 19% of all days. The 10th-percentile worst close is −11.9% vs −13.5%. The depth days' median 3-month return is +8.4% vs +4.8%.
- **QUB-01's line in base-rate terms:** QQQ's 12/02 close was 666.26, so the line (650.00) sits 2.44% below it. The share of days whose close 30 sessions later held at or above 97.56% of the day's close was BASE 83% (722 days; 85% of 75 episodes), REBOUND 82% (126 days; 85% of 13 episodes), and any day 78%. **QUB-01 is registered at 65%.** That is 18 points under the depth base rate. The gap is QUBE's deliberate discount for the recent failed rebounds (2022-02, 2022-03, 2026-08; P1, SEEN). It is printed beside the call, not as a revision: a registered probability is not re-marked by this description (`FORGE/PREDICTION_DISCIPLINE.md`). 4B's December-only base rate for the same line was 77–78%.
- REBOUND's lower "new low" rate (15% vs 44%) is mostly mechanical: a day 8%+ off its 21-session low sits further above the 63-session low.
- REBOUND's two failures are 1998-09-08 (−12.2% worst, then +30.3% at 63 sessions) and **2022-03-17 (−21.2%, the rate-shock bear)**. Today's REBOUND n is 13 episodes.

**Caveats:**
- The figures are for ^NDX, the index. QUB-01 grades QQQ the fund on unadjusted closes, so its December dividend (an ex-date drop of roughly 0.1–0.2%, vendor figure not checked here) makes the fund's line very slightly harder to hold.
- 7 of the 13 REBOUND episodes are from 1988–1998, and only one (2022-03-17) came inside a bear market that kept going: a bull-dominated sample.
- Day rates overlap heavily. Episode rates are de-clustered at 20 sessions, but their 63-session windows can still overlap.
- **Today** (12/02): ^NDX 27,367.55, 12.4% under its high and 9.3% above its prior-21-session low, so both BASE and REBOUND are MET.
