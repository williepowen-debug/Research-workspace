# QUBE — open questions (definitions written BEFORE outcomes are read)

**Rule:** each question's definition is committed before its study reads any outcome; the commit is the timing receipt (`git log -- AGENTS/QUBE/collection/QUESTIONS.md`). A definition changed after seeing results is a NEW question and says so. Every result is set against plain drift. Labels for what a test finds: SEEN (on the chart, untested) · TESTED, NO EDGE · TESTED, INFORMATIVE (beat drift in a pre-defined test, with its count).

## Q1 — A rebound still under the 200-day while chips lag: how often did another decline follow? (written 2026-12-02, run 2026-12-02)

**Why now:** on 2026-12-01 QQQ was 11.8% under its 252-session high close, 10.1% over its 20-session low, under its 200-day average, and SMH/QQQ had fallen 6.58% in 20 sessions (REL-QUB-005, 4th percentile). The paste's own example question.

**Data:** QQQ and SMH daily closes, unadjusted, Yahoo (A1 `sources/`), 2004-01-02 onward (outside the 1999–2003 data-integrity window). Forward windows must be complete; the last eligible day is 63 sessions before the series end.

**Situation day (all four):** (a) QQQ close at least 10% below its highest close of the prior 252 sessions; (b) QQQ close at least 5% above its lowest close of the prior 20 sessions; (c) QQQ close below its 200-day simple average; (d) **chips lagging:** SMH/QQQ ratio 20-session change ≤ −3%.

**Comparison arms:** LEAD: (a)(b)(c) with SMH/QQQ 20-session change ≥ 0 (chips confirming). ALL-REBOUND: (a)(b)(c), any chip state. DRIFT-DEPTH: every day meeting (a) only. DRIFT: every day.

**Cases:** situation days are de-clustered into episodes: the first qualifying day, then nothing for 20 sessions. Episodes are the n quoted; days are printed beside them. Forward windows of neighbouring episodes can still overlap.

**Outcomes, per case, horizons 21 and 63 sessions:** (1) QQQ close-to-close return; (2) **another decline:** any close within the horizon below the lowest close of the 20 sessions up to and including the situation day (the rebound's own low is broken).

**Pre-stated reading:** the chip state is INFORMATIVE only if the 63-session "another decline" rate of the chips-lagging arm differs from LEAD by 15 points or more AND each arm has at least 8 episodes; otherwise TESTED, NO EDGE (or too few to say, with the counts). The return comparison against DRIFT and DRIFT-DEPTH is reported either way.

## Q2 — Back at a former support zone from below while participation falls (written 2026-12-02, NOT yet run)

**Situation:** QQQ closes inside a zone of 2+ prior turning-point lows (±10-session close pivots within 1.5%) from BELOW, after first closing under it, while the share of Nasdaq-100 members above their 50-day average fell over the prior 20 sessions. **Outcome:** a close 3% or more under the zone within 21 sessions vs a close 3% or more over it. **Blocker before running:** participation history needs point-in-time membership; today's members applied backwards (REL-QUB-008) is survivorship-biased. Run only with that caveat stated, or after a membership history is found (Nasdaq's annual reconstitution announcements are the free source to try). Applies today only if price reaches CM-QUB-003 (704.54–706.52).

## Q3 — QQQ moving WITH the 10-year yield during a correction (written 2026-12-02, NOT yet run)

**Situation:** QQQ at least 10% under its 252-session high close while its 63-session beta to daily changes in the 10-year yield (DGS10, bp) is positive (REL-QUB-007: +0.101%/bp on 2026-12-01, 73rd percentile since 2004). **Question:** is a positive rate beta during a correction (rates and stocks rising together: growth or inflation read) followed by different 63-session returns than a negative one (stocks falling when rates rise: discount-rate read)? **Outcome:** 63-session return and the "another decline" rule of Q1. **Owner note:** what drives rates is BOND's; this question is about QQQ's own response only.

**Run specification (added 2026-12-03 12:10 ET, BEFORE any Q3 outcome is read; the original text above set no case rule and no reading, so this fills those gaps and changes nothing above):**
- **Data:** QQQ unadjusted daily closes, Yahoo (A1 `sources/yahoo_QQQ.csv`, as Q1); FRED DGS10 by observation date (`studies/2026-12-02_SET2C_relationships/sources/fred_DGS10.csv`). One vendor per series.
- **Beta:** REL-QUB-007's method exactly (`relationships/2026-12-02/build.py`): QQQ daily % change and DGS10 daily change in bp, joined, days missing either dropped, from 2004-01-01; 63-session OLS slope (cov/var). Situation days therefore start once 63 joined days exist (about April 2004), outside the 1999–2003 data-integrity window.
- **Depth:** Q1's (a): QQQ close at least 10% below its highest close of the prior 252 sessions.
- **Arms:** POS-BETA = depth and beta > 0; NEG-BETA = depth and beta < 0; DRIFT-DEPTH = every depth day; DRIFT = every day. Forward windows must be complete (last eligible day 63 sessions before the series end), so the current episode is excluded.
- **Cases:** Q1's de-clustering, each arm separately: the first qualifying day, then nothing for 20 sessions. Episodes are the n quoted; day counts are printed beside them. Drift arms are overlapping days.
- **Outcomes, 21 and 63 sessions:** close-to-close return; "another decline" = any close within the horizon below the lowest close of the 20 sessions up to and including the situation day.
- **Pre-stated reading (the question is about returns):** TESTED, INFORMATIVE only if ALL of: (1) median 63-session return of POS-BETA and NEG-BETA differ by 5.0 percentage points or more; (2) each arm has at least 8 episodes; (3) the POS-BETA arm (today's state) sits at least 2.5 points from DRIFT-DEPTH's median 63-session return, on the same side as the arm gap. Fewer than 8 episodes in either arm: TOO FEW TO SAY, with the counts. Otherwise TESTED, NO EDGE. The "another decline" gap is reported beside it under Q1's rule (15 points, 8 episodes each), as a second, separately labelled reading.
- **Description only, no test:** the episodes split by era (2004–2012, 2013–2026), each episode listed with its date, depth, beta and outcomes; today's state printed.

## Q4 — Single names against QQQ: beta, correlation, contribution, and who leads a QQQ break (SET 2C.1; written 2026-12-02 22:48 ET, NOT yet run)

**Universe:** the ten largest holdings by A2's drift-estimated weight (`w_est_now_pct`, N-PORT 9/30 shares × 12/01 close), plus the semiconductor group: QQQ holdings among NVDA AVGO AMD QCOM TXN MU AMAT LRCX KLAC ADI INTC MRVL NXPI MCHP ON ASML ARM GFS. ⚠️ Today's names applied backwards: survivorship.
**Data:** Yahoo daily closes, dividend-adjusted (auto_adjust=True) for returns, QQQ and each name; one vendor.
**Measures as of the 12/02 close:** (1) beta = OLS slope of the name's daily return on QQQ's, last 63 sessions; (2) 63-session correlation; (3) the same two for each calendar year 2024, 2025, 2026 YTD (stability); (4) **contribution** to QQQ's move over the last 21 and 63 sessions on VULCAN's basis (`AGENTS/VULCAN/reports/2026-10-20_catchup/QQQ.md`, `replay_qqq.py`: current-share, current-membership reconstruction, equity-only normalized weights, percentage points): w_i(t0) = N-PORT shares × close at t0, normalized over the matched equities; contribution = w_i(t0) × the name's return t0→t, in pp; the reconstruction error against QQQ's own return is printed.
**Lead/lag at a QQQ break:** event = a QQQ close below its lowest close of the prior 63 sessions, the first such day after at least 21 sessions without one; 2004-01-02 onward. For each name and event: k = sessions from the QQQ event to the name's first close below its own prior-63-session low within [−21, +21]; k < 0 led, k = 0 same day, k > 0 lagged, no break = none. Per name: events covered, counts led / same / lagged / none, median k. "Most often leads" = highest led share among names with at least 10 events covered.
**Reading:** descriptive. No forward-return test is made, so nothing here can reach INFORMATIVE; lead/lag counts are labelled SEEN with their counts.

## Q5 — QQQ against rates, the dollar, credit, bitcoin and small caps: stable or regime-bound? (SET 2C.2; written 2026-12-02 22:48 ET, NOT yet run)

**Series:** QQQ daily return (Yahoo, adjusted) against: daily change in the 10-year (FRED DGS10, bp) and the 2-year (DGS2, bp); the broad dollar (FRED DTWEXBGS, % change); high-yield spread (FRED BAMLH0A0HYM2, bp change; if FRED serves a shorter history, the span is stated); bitcoin (Yahoo BTC-USD close on QQQ trading dates, % change from the prior QQQ trading date); small caps (IWM, adjusted, % change). Dates aligned on QQQ trading days; a day missing in a series is dropped for that pair.
**Measures:** correlation per calendar year 2010–2026 (2026 year to date), full-sample 2010–2026 correlation, the current 63-session correlation.
**Stability rule:** STABLE if the yearly correlation has the same sign as the full-sample correlation in at least 80% of years AND |full-sample correlation| ≥ 0.10; otherwise REGIME-BOUND, with every year's sign listed. A relationship that held in one period and not another is recorded as both, never averaged.
**Rate sign flips:** for the 10-year, the dates of every sign change of the 63-session rolling correlation since 2010 (a flip counts when the sign holds for at least 10 sessions after it), the most recent flip date, and the length of each regime. This dates when REL-QUB-007's positive sign began.
**Reading:** descriptive; no outcome test. Labels per relationship: STABLE / REGIME-BOUND (descriptive), not INFORMATIVE.

## Q6 — Breadth before past repairs and past failures (SET 2C.3; written 2026-12-02 22:48 ET, NOT yet run)

**Episodes (2006-06 onward, the QQEW history plus 63 sessions):** a correction starts on the first QQQ close at least 10% under its prior 252-session high close and ends at the next close at a new 252-session high. **Rebound point** = the first day in the correction that QQQ closes at least 8% above the correction's lowest close to date while still at least 5% under the 252-session high. One rebound point per correction.
**Outcome:** REPAIR = a new 252-session high close comes before any close below the correction's low as of the rebound point; FAILURE = a close below that low comes first; OPEN = neither yet (the current episode).
**Breadth at the rebound point:** (1) QQEW/QQQ 63-session % change; (2) RSP/SPY 63-session % change; (3) ex-tech proxy: the equal-weight average daily return of XLF XLI XLV XLP XLE XLU XLB XLY, compounded over 63 sessions, minus SPY's 63-session return (pp). Each episode is listed with all three and its outcome; today's values are placed beside them.
**Pre-stated reading:** a breadth measure is INFORMATIVE only if its median differs between REPAIR and FAILURE by at least 2 percentage points AND each arm has at least 5 episodes; with fewer than 5 in either arm, TOO FEW TO SAY, with the counts.

## Q7 — QQQ's side of KREW's KRE/QQQ transition-signature re-run (SET 2C.4; written 2026-12-02 22:48 ET)

Read KREW's 12/02 re-run of the 2026-10-23 transition-signature study (`PROME/reports/2026-10-23_kre-qqq-transition-signatur*`) when it lands; one paragraph on whether QQQ's side of each joint decline agrees, quoting KREW's figures with their date as KREW's.

## Wave 1 (Will, this window, 2026-12-03 12:29 ET: "okay lets begin both approved. start with wave 1"; plan `RESEARCH_PLAN_2026-12-03.md`). Q8–Q11 written 2026-12-03 12:30 ET, BEFORE any of their outcomes is read.

**Test count:** 6 pre-defined tests had run before wave 1 (P2/Q1, P3, Q3, 4B, 4G, 3B); 1 passed (3B). Each result below is reported with the running count.

**Common frame for Q8 and Q9 (the base rate's own terms, `2026-12-02_first-session-rerun/scripts/ep_rows.py`):** ^NDX daily closes, Yahoo (A1 `sources/yahoo_NDX.csv`); drawdown `dd` = close vs the highest close to date (all-time); eligible situation days 1987-01-01 onward, excluding situation days 1999-01-01..2003-12-31; forward windows must be complete. **BASE** = eligible days with −15 < dd ≤ −10 (the 722-day base rate). **DRIFT** = all eligible days. Episodes, where counted, are de-clustered at 20 sessions (first qualifying day, then nothing for 20 sessions), each arm separately; overlapping days are printed beside them.

## Q8 — The left tail from today's depth: how often did a further 10% fall or a new low follow? (W1)

**Arms:** BASE; **REBOUND** = BASE days whose close is at least 8% above the lowest close of the prior 21 sessions; **NON-REBOUND** = BASE days that are not REBOUND; DRIFT.
**Outcomes within 63 sessions:** (1) **further 10% fall:** any close at or below 0.90 × the situation day's close; (2) **new low:** any close below the lowest close of the 63 sessions up to and including the situation day; (3) the worst close relative to the situation day's close (median and 10th percentile); (4) 63-session return (median, share up).
**Pre-stated reading:** REBOUND vs NON-REBOUND: INFORMATIVE only if the further-10%-fall rate differs by 10 points or more AND each arm has at least 8 episodes AND REBOUND's rate differs from BASE's by at least 5 points on the same side; fewer than 8 episodes: TOO FEW TO SAY; otherwise TESTED, NO EDGE.
**Description only (no test):** QUB-01's line in base-rate terms: the share of BASE days (and of REBOUND days) whose close 30 sessions later (12/02 to 2027-01-15 is 30 sessions) is at least 97.56% of the situation day's close (650.00 / 666.26). Printed beside QUB-01's 65%, not a revision of it.

## Q9 — Deep under the high inside a positive year: does the trailing 12-month return change the base rate? (W2, Goetzmann and Kim 2017, LIT-29)

**Arms:** BASE days split by the trailing 252-session ^NDX return: **POS12** (> 0) and **NEG12** (≤ 0). DRIFT beside them.
**Outcomes:** 21- and 63-session return (median, share up); Q8's further-10%-fall rate within 63 sessions.
**Pre-stated reading:** INFORMATIVE only if the median 63-session return of POS12 and NEG12 differs by 5.0 points or more AND each arm has at least 8 episodes AND the arm on today's side differs from BASE's median by at least 2.5 points on the same side as the gap; fewer than 8 episodes: TOO FEW TO SAY; otherwise TESTED, NO EDGE.
**Description only:** finer bins of trailing return (≤ −10%, −10% to 0, 0 to +10%, > +10%) with n and medians; today's trailing return.

## Q10 — Real yield vs inflation expectations: does either part of QQQ's rate link sort what follows a correction? (W4, LIT-32)

**Data:** QQQ unadjusted closes, Yahoo (A1); FRED DFII10 (10-year real yield) and T10YIE (10-year breakeven inflation), by observation date, from 2003. **Betas:** on each joined day (days missing any series dropped, from 2004-01-01), a 63-session OLS regression of QQQ's daily % return on BOTH daily changes (bp) at once; the two slopes are the real-yield beta and the breakeven beta.
**Situation and cases:** Q3's: QQQ at least 10% under its highest close of the prior 252 sessions; arms by sign; Q3's de-clustering; forward windows complete; DRIFT-DEPTH = every depth day.
**Two tests, each Q3's rule:** (A) RPOS vs RNEG (sign of the real-yield beta); (B) BPOS vs BNEG (sign of the breakeven beta). Each INFORMATIVE only if the median 63-session returns differ by 5.0 points or more AND each arm has at least 8 episodes AND the arm on today's side sits at least 2.5 points from DRIFT-DEPTH on the same side as the gap. The "another decline" gap (Q1's rule, 15 points) is reported beside each as a second reading. ⚠️ TIPS were illiquid in late 2008, so the real-yield series is noisy there.

## Q11 — Stocks bounce, credit does not: does a QQQ rebound without credit confirmation fail more often? (W3)

**Data:** QQQ unadjusted closes (A1); HYG (iShares high-yield bond ETF) dividend-adjusted closes, Yahoo, from its first day (2007); one vendor.
**Situation:** Q1's (a) and (b): QQQ close at least 10% below its highest close of the prior 252 sessions AND at least 5% above its lowest close of the prior 20 sessions. **Arms:** **CREDIT-CONFIRMS** = HYG 20-session adjusted return > 0; **CREDIT-LAGS** = HYG 20-session adjusted return ≤ 0; **ALL-REBOUND** = the situation, any HYG state. Q1's de-clustering; forward windows complete.
**Outcomes:** Q1's "another decline" (any close within 63 sessions below the lowest close of the 20 sessions up to and including the situation day); 63-session return.
**Pre-stated reading:** INFORMATIVE only if the 63-session decline rate of CREDIT-LAGS and CREDIT-CONFIRMS differs by 15 points or more AND each arm has at least 8 episodes AND CREDIT-LAGS differs from ALL-REBOUND by at least 7.5 points on the same side; fewer than 8 episodes in either arm: TOO FEW TO SAY; otherwise TESTED, NO EDGE. The median return gap (5-point rule) is a second, separately labelled reading.

## Wave 1b (PROME packet 03f102ce75, 2026-12-03 12:50 ET, sent on Will's 12:46 ET request in PROME's chat that PROME check and direct this work; Will's word in this window governs). From here every test de-clusters the SITUATION first and labels each episode ONCE, on its first day.

## Q12 — Holdout: does a young rebound break its low more often? (written 2026-12-03 12:52 ET; the stamp first read 12:53, typed ahead of the clock, corrected after commit c133f09e5e; BEFORE any Q12 outcome is read)

**Why:** PROME's reader check of Q11 (descriptive, after the result) found QQQ's own 20-session return sorts rebound failure as well as credit did, 2008–2026. That was found in-sample. This tests it on years Q11 and the check never touched.
**Data:** ^NDX daily closes, Yahoo (A1 `sources/yahoo_NDX.csv`). **Test years:** situation days from the first day with a full 252-session history (1986-10) through 2007-04-10 (the day before HYG's first bar), **excluding 1999-01-01..2003-12-31** (charter default). **Secondary reading, separately labelled:** the same with 1999–2003 included. Nothing after 2007-04-10 is read.
**Situation:** Q1's (a)(b) on ^NDX: close at least 10% below the highest close of the prior 252 sessions AND at least 5% above the lowest close of the prior 20 sessions. **Episodes:** the situation days are de-clustered FIRST (first qualifying day, then nothing for 20 sessions); each episode is labelled once, on its first day.
**Arms:** **YOUNG** = ^NDX 20-session return on that day ≤ 0; **OLDER** = > 0; ALL = every episode.
**Outcome:** any close within the next 63 sessions below the lowest close of the 20 sessions up to and including the episode day (Q1's "another decline"). 63-session return reported beside it, untested.
**Pre-stated reading:** INFORMATIVE only if YOUNG's rate exceeds OLDER's by 15 points or more AND each arm has at least 8 episodes AND YOUNG exceeds ALL by at least 7.5 points (the direction found in-sample; the other direction counts as NO EDGE). Fewer than 8 in either arm: TOO FEW TO SAY, with the counts. Otherwise TESTED, NO EDGE. Fisher exact p printed beside it, not part of the rule.
**Consequence stated in advance:** if NO EDGE or TOO FEW, P9 stays as run but is noted "holdout did not confirm" and nothing of it enters the view; if INFORMATIVE, it goes to TERRY the same session and into the synthesis as rebound age, not credit.

## Wave 2 (Will, this window, 12:29 ET "both approved"; 13:06 ET "did you do wave 2?"; order per PROME packet 03f102ce75: W5, W7, W6; W8 dropped)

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
