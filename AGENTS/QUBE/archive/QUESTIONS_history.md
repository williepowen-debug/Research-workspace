# QUESTIONS.md: answered definitions moved out verbatim

Each block is moved word for word with the date it left the live file; its commit history in `collection/QUESTIONS.md` remains the timing receipt.

## Moved 2026-12-04 18:29 EST

## Q13 — W5: reconcile TERRY's two handover studies on one frame (written 2026-12-03 13:06 ET [clock 13:06:48; first typed 13:07, corrected]; a RECONCILIATION of two results already known, so every figure here is DESCRIPTIVE, not a test, and the test count does not move)

**The two studies** (`inbox/processed/2026-12-02_from-TERRY_qqq-research-handover.md` §1–2): (A) panic bounce: first red QQQ close with VIX close > 30 and VIX3M/VIX < 0.95, no signal in the prior 20 sessions; 17 episodes 2007–2026, +20 sessions median +6.0%, 76% up. (B) QQQ ≤ −5% days: 11 episodes, +10 median −4.2%, +20 median −2.2%.
**Data:** QQQ dividend-adjusted closes (A1 `Adj Close`), ^VIX and ^VIX3M closes (Yahoo, pulled for this study), from 2006-07-17 (VIX3M's start; TERRY's A window).
**Steps:** (1) reproduce A and B as TERRY described them (A through 2026-11-19; B with a 10-session gap, as in TERRY's study_v2 SPY rule, applied from 2006-07-17 through 2026-11-04) and say whether each matches its reported n and medians; (2) put both on ONE frame: same window, both de-clustered at 20 sessions, one label per episode, horizons +5/+10/+20, drift beside; (3) overlap: how many B episodes have an A signal within ±5 sessions; (4) the explanatory split: B episodes on an inverted curve (VIX3M/VIX < 0.95 that day) vs not.
**What would count as reconciled:** the two disagree mainly because they select different days (overlap under half), or because of horizon (+10 vs +20), or because one fails to reproduce. Stated as the finding, with n. No label of INFORMATIVE can come from this question.

## Q14 — W7: a rebound with realized volatility still extreme: does it fail more often? (written 2026-12-03 13:08 EST from `date`, BEFORE any Q14 outcome is read)

**Test count before this:** 12 pre-defined tests, 3 passed (3B, Q11, Q12). QUBE's own plan set a 6 to 8 test budget; Will approved wave 2 at 12:29 ET, so W7 and W6 run past it and every result says so.
**Data:** ^NDX daily closes (A1), 1987 onward, situation days in 1999–2003 excluded. **RV21** = annualized standard deviation of the last 21 daily % returns. **High** = RV21 at or above the 90th percentile of all RV21 values BEFORE that day (expanding, at least 1,000 prior values, so no look-ahead).
**Situation and episodes:** Q12's rebound (10%+ under the 252-session high close AND 5%+ over the prior 20-session low), de-clustered FIRST (first day, skip 20 sessions), each episode labelled once on its first day: **HIGH-VOL** vs **NORMAL-VOL**.
**Outcome:** the 20-session low (incl. the day) broken within 63 sessions; 63-session return as a second reading.
**Pre-stated reading:** INFORMATIVE only if the low-broken rates differ by 15 points or more AND each arm has at least 8 episodes AND the HIGH-VOL arm (today's state: RV21 47.1%, 98th percentile on QQQ, 12/02) differs from ALL by at least 7.5 points on the same side; fewer than 8: TOO FEW TO SAY; else NO EDGE. The return gap (5 points) is a second, separately labelled reading.
**Pre-stated descriptions (rule from PROME 03f102ce75):** (a) the same split restricted to episodes 10–15% under the high (today's depth), because high volatility goes with deep falls; (b) the placebo: the same episodes split by rebound age (20-session return ≤ 0 vs > 0) beside it; (c) RV21 21 sessions later, by arm.

## Q15 — W6: does QQQ's lag behind SPY tend to reverse or persist? (written 2026-12-03 13:08 EST from `date`, BEFORE any Q15 outcome is read)

**Data:** QQQ and SPY dividend-adjusted closes (A1), 2004-01-02 onward (outside 1999–2003). **Lag** = QQQ/SPY ratio 63-session % change.
**Situation:** lag at or below the 20th percentile of all PRIOR 63-session changes (expanding, at least 500 prior values). Episodes de-clustered first (first day, skip 20 sessions), labelled once. Today: −2.72% on 12/02, 17th percentile on the full sample (REL-QUB-012).
**Outcome:** the NEXT 63-session QQQ/SPY % change (positive = QQQ catches up), and QQQ's own 63-session return beside it.
**Comparison:** DRIFT = every eligible day's next 63-session QQQ/SPY change.
**Pre-stated reading:** INFORMATIVE only if the episodes' median next-63 relative change differs from DRIFT's median by 2.0 points or more AND there are at least 8 episodes AND at least 65% of episodes share the sign of that difference; else TESTED, NO EDGE. Direction either way (reversal or persistence) counts.

## Q16 — credit-only: inside an older rebound, does a widening high-yield spread mean more failures? (written 2026-12-03 13:11 EST from `date`, BEFORE any Q16 outcome is read; PROME packet 03f102ce75 item 2; method on LIQUID's answer b86f6c2597)

**Data:** ^NDX daily closes (A1). High-yield option-adjusted spread FRED BAMLH0A0HYM2, percent: VIOLET's FROZEN copy `AGENTS/VIOLET/workbook/hy_oas_fred.csv` (1996-12-31 to 2026-04-09, cited as VIOLET's), spliced with the live FRED copy QUBE saved 12/02 (`studies/2026-12-02_SET2C_relationships/sources/fred_BAMLH0A0HYM2.csv`) for later dates; the two are compared on their overlap and the difference printed before any outcome. **Credit measure:** the 20-session change in the spread, in bp (no rate leg, so no duration matching).
**Situation and episodes:** Q12's rebound on ^NDX (10%+ under the 252-session high close AND 5%+ over the prior 20-session low), situation days from 1997-12-01 (the first day with 252 sessions of index history and 20 sessions of spread), 1999–2003 excluded, to 2026-09-01; de-clustered first, labelled once on the first day.
**Rebound age held fixed (the test):** among OLDER episodes (^NDX 20-session return > 0): **WIDENING** = spread 20-session change > 0 bp; **NARROWING** = ≤ 0 bp.
**Outcome:** the 20-session low broken within 63 sessions.
**Pre-stated reading:** INFORMATIVE only if WIDENING's rate exceeds NARROWING's by 15 points or more AND each arm has at least 8 episodes AND WIDENING exceeds all OLDER episodes by at least 7.5 points; fewer than 8 in either arm: TOO FEW TO SAY; else TESTED, NO EDGE. Fisher p printed beside it.
**Description only:** the same split among YOUNG episodes, and among all episodes; today's spread change (11/03 to 12/01: 3.40 to 3.51, +11 bp on QUBE's saved copy).
