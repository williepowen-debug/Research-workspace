# KREW — open questions (definitions written BEFORE outcomes are read)

**Rule:** each question's definition is committed before its study reads any outcome; the commit is the timing receipt (`git log -- AGENTS/KREW/collection/QUESTIONS.md`). A definition changed after seeing results is a NEW question and says so. Every result is set against plain drift and the base rate. Labels: SEEN (on the chart, untested) · TESTED, NO EDGE · TESTED, INFORMATIVE (beat drift in a pre-defined test, with its count).

## Q1 — Pressing the lows of a 12% decline with short interest above the share count, while moving with bank stocks: what followed? (written 2026-12-02, to run 2026-12-02)

**Why now:** KRE closed 68.45 on 12/02, 12.2% under its 8/14 high close of 77.93 and 0.2% above its 20-session low (68.32, 11/20); FINRA short interest 112.7% of shares outstanding at the 11/13 settlement; KRE–KBWB 21-session correlation 0.906 (12/01).

**Data:** KRE closes, unadjusted, and KRE and KBWB adjusted closes, Yahoo (`2026-12-02_price-history/source/yahoo_daily_full.csv`, bars through 2026-12-01); FINRA consolidated short interest and State Street shares outstanding (`2026-12-02_short-interest/short_interest_vs_shares.csv`). Situation days from 2018-01-02 (short interest starts 2017-12-29). A forward window must be complete: the last eligible day is 63 sessions before 2026-12-01.

**No look-ahead on short interest:** a situation day uses the latest settlement date at least 10 sessions before it (FINRA publishes about 7 to 8 business days after settlement).

**Situation day (all four):**
- (a) **depth:** KRE close at least 12% below its highest close of the prior 252 sessions;
- (b) **pressing the lows:** KRE close no more than 3% above its lowest close of the prior 20 sessions (inclusive of the day);
- (c) **short interest:** the lagged short interest at or above 100% of shares outstanding on its settlement date;
- (d) **re-coupled:** 21-session correlation of KRE and KBWB daily adjusted returns at or above 0.85.

**Comparison arms:** SI-LOW: (a)(b)(d) with lagged short interest under 100%. DEPTH-COUPLED: (a)(b)(d), any short interest. DEPTH: (a)(b) only. DRIFT: every eligible day from 2018-01-02. Also DEPTH-COUPLED-LONG: (a)(b)(d) from 2011-10-24 (the S&P index era) for a larger count, with no short-interest condition.

**Cases:** qualifying days are de-clustered into episodes: the first qualifying day, then nothing for 20 sessions. Episodes are the n quoted; days are printed beside. Forward windows of neighbouring episodes can overlap.

**Outcomes, per case, horizons 21 and 63 sessions** (fixed-percentage moves, QUBE's lesson 3): (1) KRE close-to-close return (unadjusted; a quarterly distribution of about 0.6% inside a window lowers it slightly); (2) **further fall:** any close at least 5% below the situation-day close within the horizon; (3) **recovery:** any close at least 5% above the situation-day close within the horizon. Base rates for (2) and (3) on DRIFT days are printed beside every arm.

**Pre-stated reading:** the short-interest state is INFORMATIVE only if the 63-session further-fall rate of the situation arm differs from SI-LOW by 15 points or more AND each arm has at least 8 episodes; otherwise TESTED, NO EDGE, or TOO FEW TO SAY with the counts. The return comparison against DRIFT and DEPTH is reported either way. Today's case is in none of the outcome counts (its window is not complete).

## Q2 — Retesting a twice-held support zone while few holdings are above their averages (written 2026-12-02, NOT yet run)

**Situation:** KRE closes within 1% above the top of a zone of 2+ close-basis turning-point lows (±10-session pivots within 1.5%, the CHART_MARKS rule), after a decline of at least 8% from the prior 63-session high close, while the share of KRE members above their own 50-day average (REL participation, unweighted count, unadjusted closes) is at or under 20%. **Comparison:** the same retest with the share at or above 50%; DRIFT. **Outcome within 21 sessions:** a close 5% or more below the zone's low versus a close 5% or more above the retest close, whichever comes first, or neither. **Membership caveat before running:** point-in-time membership is held only at 6/30, 10/09 and 12/01/2026; earlier dates would apply the 12/01 list backwards (survivorship: banks that failed or merged are missing). Run only with that caveat stated beside every count. **Applies today:** KRE is 0.2% above CM-KRW-002 (68.32–68.54).

**Run 2026-12-02 22:40 ET** (`studies/2026-12-02_Q2/`; implementation choices committed before the run, 9f6a2b521d; definition above unchanged): **TOO FEW TO SAY.** Low participation 7 episodes (5 rose 5% first, 2 fell first), high participation 1; 8 each required. Retests after an 8% decline almost never occur with broad participation. Today is not yet a situation day: the 11/20 anchor is provisional until Fri 12/04.

## Q3 — A big share-count drop inside a 10% decline (written 2026-12-02, NOT yet run)

**Disclosure:** the unconditional version of this was already read in tranche A (A2: after five-session drops past 15%, NAV over 21 sessions had median +0.6% against +0.9% for all windows). This question adds a depth condition and is therefore partly informed by seen results; it says so.

**Situation:** a five-session drop in State Street shares outstanding of 15% or more while KRE NAV is at least 10% below its 252-session high, from 2011-10-24. **Comparison:** the same depth with no share drop; DRIFT. **Outcome:** NAV 21 and 63 sessions later; further fall and recovery as in Q1 (5%).
