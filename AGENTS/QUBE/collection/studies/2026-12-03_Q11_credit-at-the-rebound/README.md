# Q11 — stocks bounce, credit does not (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q11, committed at 66787de182 (2026-12-03 12:30 ET), BEFORE this run. **Run:** 2026-12-03 about 12:33 ET, `run.py`; transcript `result.txt`. **Data:**
- QQQ unadjusted closes, Yahoo (A1).
- HYG dividend-adjusted closes, Yahoo, pulled 2026-12-03 12:32 ET by `pull.py` (`sources/yahoo_HYG.csv`, sha256 begins e2169fe45caa5783). HYG's 12/03 bar was intraday; it is unused, because the series is joined on QQQ's dates (to 12/01).
- Situation days 2008 to 2026-09-01. One vendor.

**Test count:** 11th pre-defined test; the 2nd to pass (after 3B).

| Arm (QQQ 10%+ under its 252-session high and 5%+ over its prior 20-session low) | Episodes (days) | Rebound low broken within 63 sessions | 63s median (mean) | Up at 63 |
|---|---|---|---|---|
| **CREDIT-LAGS (HYG 20-session return ≤ 0): today** | 23 (144) | **57%** | +3.0% (+1.4%) | 52% |
| CREDIT-CONFIRMS (HYG 20-session return > 0) | 25 (278) | 36% | +6.3% (+5.1%) | 64% |
| ALL-REBOUND | 35 (422) | 49% | +5.8% (+3.8%) | 60% |

**Pre-stated reading:** decline-rate gap +21 points (15 needed), 23 and 25 episodes (8 needed), LAGS vs ALL-REBOUND +8 points (7.5 needed, same side) ⇒ **TESTED, INFORMATIVE** (n = 23 vs 25). **Second reading (returns):** −3.3 points (5.0 needed) ⇒ TESTED, NO EDGE.

**Checks run after the result (description, none of them changes the label):**

| Check | Result |
|---|---|
| Could the gap be chance? | Fisher exact test, 13 of 23 vs 9 of 25: p = 0.25. **Not statistically significant**; one pass in 11 pre-defined tests is about what chance alone produces |
| Without 2008–2009 | 56% (16) vs 43% (14): the gap shrinks to 13 points |
| Without 2022 | 40% (15) vs 16% (19): the gap holds at 24 points |
| Without both | 25% (8) vs 0% (8): the direction holds; n is tiny |
| Is today's "credit lags" really credit? | HYG −0.85% over 11/02→12/01 (−0.84% to 12/02). Over the same window the 10-year rose 15 bp (4.91→5.06) and the HY spread widened 8 bp (3.43→3.51, FRED BAMLH0A0HYM2). **Roughly half of HYG's dip is rates, not credit** (inference from a duration of about 3; not computed). The spread peaked at 3.77 on 11/25 and has been narrowing since |

**Plain reading:** in this record, a QQQ rebound that credit did not join failed noticeably more often, and the direction holds in every cut. But the sample is small and the gap is not statistically significant. Today's state is MET only marginally, and partly for a rates reason rather than a credit one. Treat it as a real but weak warning, not a signal. If HYG's 20-session return turns positive while QQQ holds, today moves into the CONFIRMS arm (36%).

**Caveats:**
- 15 of the 23 CREDIT-LAGS episodes are from 2008–2009 or 2022, both bear markets.
- HYG's price moves with rates as well as credit (duration risk), so this arm mixes rate shocks and credit stress.
- The threshold at 0 is coarse: several LAGS episodes are within −0.4% (e.g. 2022-11-28 −0.06%, 2016-02-22 −0.17%).
- Episodes are de-clustered at 20 sessions, but their 63-session windows overlap.
- One vendor.
- Credit is LIQUID's domain; this is QQQ's response only.

## Reader check (PROME, 2026-12-03 12:50 ET; reproduced by QUBE 12:51 ET with its own code, every figure matched)

Record: `PROME/reports/2026-12-03_qube-q11-reader-check/README.md` (packet 03f102ce75). All of it was run after the result was known, so it is descriptive. **The label above stands as run; it is NOT established as a credit signal.**
- **Rebound age, no credit input, sorts as well or better:** the same situation split by QQQ's own 20-session return gives 13 of 21 (62%) vs 9 of 26 (35%), p 0.082. HYG's trailing return is ≤ 0 mostly in a rebound's first days, because its window still holds the sell-off: the median is 4 sessions since the 20-session low in LAGS vs 10 in CONFIRMS.
- **Credit with rebound age held fixed** (QQQ 20-session return > 0): 6 of 14 vs 8 of 23, a gap of 8 points, under the 15-point bar.
- **The arms were not separate samples.** De-clustering ran inside each arm, so 10 of the 23 LAGS episodes have a CONFIRMS episode within 10 sessions (e.g. 2009-01-28/29, 2020-04-08/09). Labelling each rebound once: 10 of 17 vs 7 of 18, p 0.318.
- **Today** (12/01): QQQ 20-session return −1.63%, 6 sessions since the 20-session low. It is a young rebound on QQQ's own measure, whatever credit does.
- **Method defect, QUBE's:** per-arm de-clustering is also in Q1, Q3 and Q10. All three were NO EDGE, so no label moves; it is recorded in each README. From 2026-12-03 every test de-clusters the situation first and labels each episode once.
