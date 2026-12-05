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

**Answered 2026-12-04 19:13 ET (OBS-QUB-063; descriptive, no test).** KREW's re-run (`AGENTS/KREW/collection/studies/2026-12-02_Q7_kre-qqq-rerun/`, 894ccbefcd, to the 12/02 close) reproduces the nine episodes exactly. QQQ's side, anchor B (KREW's figures, 12/02): in the 10 sessions after day 0, QQQ's median was −1.62% against KRE's −9.02%; QQQ fell in 8 of 9 and less than KRE in 7 of 9. It is two groups, not one: QQQ moved between +1.50% and −1.62% in 5 episodes and fell 10% or more in 4 (2008-09 −15.66%, 2010-04 −10.11%, 2020-02 −12.22%, 2022-01 −11.94%); QQQ fell more than KRE only in 2008-09 and 2022-01. QQQ rose in the 10 sessions before 7 of 9 (median +3.42%); on 12/02 it had risen +1.4%, inside that range. **So QQQ's side agrees with the 10/23 picture (banks first and hardest), and a joint decline has meant either nothing much for QQQ or a 10%+ fall, with nothing in the nine to say which in advance.** Today sits outside the set on its defining depth: all nine started with QQQ near its high (worst −3.5%, HENRY 10/23), and QQQ is 10% under it. H4 is HENRY's; this moves nothing.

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

*Q13–Q16 (all run and answered on 2026-12-03: P11, P12, P13 and Q16's NO EDGE in `AGENTS/QUBE/STATUS.md`) moved verbatim to `AGENTS/QUBE/archive/QUESTIONS_history.md` 2026-12-04 18:29 EST (read-cap rotation, 79% of budget). Their definitions' timing receipts stay in this file's git history.*

## Wave 3 (Will, this window, 2026-12-04 21:52 ET: "Yes lets do these tests", on the two historical tests raised by PROME's review of the 12/04 chart read, OBS-QUB-075). Q17–Q18 written 2026-12-04 21:53 ET (`date` 21:53:23), BEFORE any of their outcomes is read; the commit is the receipt.

## Q17 — Do levels that line up across timeframes hold better than single levels? (confluence) — run 2026-12-04: TESTED, NO EDGE (OBS-QUB-076)

**Why:** the 12/04 board leaned on levels where several charts agree. PROME: confluence is untested and partly built in. **Scope limit:** hourly bars exist free for only about two years (Yahoo), too few for a test, so the timeframes are daily and weekly, plus the 200-day average.
**Data:** ^NDX daily closes, Yahoo (A1 `sources/yahoo_NDX.csv`). **Primary:** test days 1987-01-01..2026-09-30 **excluding 1999-01-01..2003-12-31**. **Secondary, separately labelled:** 2004-01-01..2026-09-30 only.
**Levels known on day t (no look-ahead):** daily pivots = a close that is the lowest (support) or highest (resistance) of the 10 closes on each side, usable only from 10 sessions after it; weekly pivots = a Friday-week close that is the extreme of the 8 weekly closes on each side, usable only from 8 weeks after it; 200-day simple average of closes on t. Candidate levels = daily pivots dated within the 252 sessions before t.
**Label:** a candidate level L is **CONFLUENT** on t if, within ±1.0% of L, there is at least one source that is a DIFFERENT event: (a) a usable weekly pivot of the same kind whose week is at least 4 weeks from L's pivot date, or (b) the 200-day average on t. Otherwise **SINGLE**. (A weekly pivot made by the same low or high as L does not count: PROME's independence point.)
**Test of a level:** support: the first close at or below L×1.01 after a close at or above L×1.03 that came after L became usable; resistance mirrored (first close at or above L×0.99 after a close at or below L×0.97). Each level is tested once (its first test). **Episodes:** per side, the first test day, then nothing for 10 sessions; if several levels are tested on the episode day, the label comes from the level nearest that close; each episode is labelled once.
**Outcome:** **BREAK** = within the next 21 sessions a close at or beyond 3% through the level (support: ≤ L×0.97; resistance: ≥ L×1.03). Otherwise HOLD.
**Drift arm:** every day in the same years, the chance that a close falls 4% or more below (support) / rises 4% or more above (resistance) that day's close within 21 sessions (overlapping days).
**Pre-stated reading (support and resistance pooled; each side printed beside it):** TESTED, INFORMATIVE only if ALL of: (1) CONFLUENT's break rate is at least 10 points below SINGLE's; (2) each arm has at least 20 episodes; (3) CONFLUENT's break rate is also below the drift arm's (pooled by side weights). Either arm under 20: TOO FEW TO SAY, with counts. Otherwise TESTED, NO EDGE. Fisher exact p printed, not part of the rule. **Consequence stated in advance:** NO EDGE or TOO FEW → the board's confluence cards say "tested, no edge" and confluence is not used to rank levels in `INSTRUMENT_VIEW.md`; INFORMATIVE → reported to TERRY the same session as a descriptive ranking of levels, never a trigger.

## Q18 — Does chip leadership predict which side QQQ leaves a range, beyond what distance predicts? — run 2026-12-04: TESTED, NO EDGE (OBS-QUB-077)

**Why:** the 12/04 board's lean ("shelf before wall while chips lag") was no better than the 0.63 distance odds. This asks whether the chip state adds anything to distance, across history.
**Data:** QQQ and SMH daily **adjusted** closes, Yahoo (A1 `sources/`), box days 2004-01-01..2026-09-30 (outside 1999–2003); secondary, separately labelled: 2004–2012 and 2013–2026.
**Box on day t:** U = highest and L = lowest QQQ close of the 20 sessions up to and including t; box width U/L − 1 between 4% and 15%; t's close S at least 1% inside both edges.
**Episodes (non-overlapping):** the first box day starts an episode; the next can start only after that episode's exit day (or its 63-session limit). Labelled once, on its first day.
**Outcome:** the first close within the next 63 sessions strictly above U (UP) or strictly below L (DOWN); neither = NONE (counted, excluded from the share).
**Distance baseline per episode:** zero-drift first-touch odds of the lower edge, p_down = ln(U/S) / ln(U/L).
**Chip state on t (SMH/QQQ adjusted-close ratio):** **LAGGING** = ratio below its 50-day average AND its 20-session change < 0; **LEADING** = ratio above its 50-day average AND 20-session change > 0; MIXED otherwise.
**Statistic:** per arm, **excess down share** = (DOWN exits / (UP + DOWN exits)) − mean p_down over the same episodes. ALL arm's excess is the drift effect (reported, not tested).
**Pre-stated reading:** TESTED, INFORMATIVE only if ALL of: (1) LAGGING's excess minus LEADING's excess is at least +15 points (lagging leaves downward more than distance says, relative to leading); (2) LAGGING and LEADING each have at least 20 exits; (3) LAGGING's excess is above ALL's. Either arm under 20 exits: TOO FEW TO SAY, with counts. A gap of 15+ in the other direction is reported as INFORMATIVE-REVERSED, not as support for the lean. Otherwise TESTED, NO EDGE. Fisher exact p on the DOWN/UP counts printed, not part of the rule. **Consequence stated in advance:** NO EDGE → the board's "chips explain the shape" card and P4's range use say "tested, no edge for exit side"; INFORMATIVE → a calibrated odds line for the current box goes to TERRY and any later call states it beside the distance baseline. **Today's state is printed but excluded** (its window is not complete).

## Q19 — The stack: when independent families lean the same way, does it beat the history baseline? (Will, this window, 2026-12-04 22:05 ET "Lets build it", with PROME's recommended changes; written BEFORE the first stack reading is logged. Disclosed: while checking formats QUBE had already seen BOND's and LIQUID's published credit levels, HY 348 [12/02], and the 12/04 positioning run's NEGATIVE sign; no other input to the first reading had been computed.)

**Purpose:** Will 21:57 ET: no signal has to prove an edge alone; track them and notice when they stack. This is the combination watch (WQ-622) for QQQ, kept in `workbook/RELATIONSHIPS.tsv`; no new checker. Script: `collection/stack/build_stack.py`, one dated output folder per run.
**Voting families (count by cause, not by line), each DOWN / UP / NEUTRAL:**
1. **PRICE** (trend, leadership and flows are one fact: where price has gone; counts ONCE). Components: trend = DOWN if QQQ close < 200-day average and the 50-day is lower than 10 sessions ago, UP if close > 200-day and the 50-day is higher, else NEUTRAL; leadership = Q18's chip state (LAGGING DOWN, LEADING UP, MIXED NEUTRAL); flows = 20-session mean volume on down days ÷ on up days, ≥ 1.20 DOWN, ≤ 0.83 UP, else NEUTRAL. Family = the direction at least 2 of 3 share, else NEUTRAL.
2. **POSITIONING & VOLATILITY:** DOWN if QUBE's latest positioning run reads NEGATIVE net gamma AND VIX3M/VIX (Yahoo closes) < 1.00; UP if POSITIVE AND VIX3M/VIX ≥ 1.10; else NEUTRAL.
3. **CREDIT** (mechanical vote): high-yield OAS (FRED BAMLH0A0HYM2) change over its last 10 observations: ≥ +15 bp DOWN, ≤ −15 bp UP, else NEUTRAL. BOND's and LIQUID's latest published reads are quoted beside it with owner and date; where they disagree with the vote, both are shown and the vote stands. Rates: the 10-year is shown as context only (QQQ's sign to it has flipped, REL-QUB-029).
4. **EVENTS & FUNDAMENTALS** (judgment, labelled so): the owning desk's latest dated grade on an event affecting QQQ's top holdings within the past 5 or next 10 sessions: adverse DOWN, favourable UP, none or mixed NEUTRAL. The owner and grade are cited.
**History is the baseline, not a vote:** ^NDX (A1, 1987 onward, excluding 1999–2003) share of days whose 21-session forward return had the stack's sign, among days in the same depth bucket under the 252-session high close (0–5, 5–10, 10–15, 15–20, 20%+), overlapping days, n printed.
**Fire:** 3 of the 4 voting families lean the same way; a FIRE is the first session that holds after a session that did not (or the first stack session). On a fire QUBE registers a call the ordinary way (charter § Calls, WQ-601 unit 4): "QQQ regular-session close 21 sessions after the fire day is below (DOWN) / above (UP) the fire-day close", with QUBE's odds AND the history baseline in the row. **Grading:** each fire's Brier score against the baseline's Brier on the same outcome; the running comparison is the answer to Q19. No fire, no call; every session's reading is logged either way.
**Limits stated now:** families 2 and 3 are not fully independent of price either (volatility and credit move with drawdowns); family 4 is judgment; the 3-of-4 threshold is a choice made now, not fitted. Changing any rule later makes a new version, labelled, from that date.
