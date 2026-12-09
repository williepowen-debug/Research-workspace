# Overnight round 1 (PROME, on Will's word 00:44 ET 12/09): QQQ positioning beside KRE's (Q-A) and a scored call from P12 (Q-B)

**Asked by:** PROME packet a9e26c5a4f (`inbox/processed/2026-12-09_from-PROME_overnight-positioning-census-round-1.md`), DOCKET line 1553. **Definitions written 2026-12-09 00:5x ET (`date` 00:52 EST at start), BEFORE any figure below is computed; this file's first commit is the timing receipt.** Results go in `RESULT.md` beside it, inputs in `inputs/`.

## Q-A. QQQ's positioning on KREW's four measures

**The correction to date:** from QQQ's highest regular-session close of the last 252 sessions to the 12/08 close (computed from `collection/prices/QQQ.csv`, unadjusted closes; the date is printed, not chosen).

| # | Measure | QQQ source (all already used by QUBE, $0) | Level | Percentile of own history | KRE beside it (KREW's, with date) |
|---|---|---|---|---|---|
| 1 | share count | (a) Invesco fund-details total net assets / NAV, the endpoint `liquidity/scripts/pull.py` reads (answered 200 on 12/03): one point now vs the saved 12/02 point; (b) newest N-PORT month (2026-09), net creations, labelled monthly | shares and % change 12/02 to latest; % change over the correction where history allows | UNKNOWN by design: no daily share history is held or published by the issuer; quarter-end shares from N-PORT net assets / NAV give a coarse level percentile only, labelled | OBS-KRW-099/-112 |
| 2 | short interest | FINRA consolidated short interest via a copy of A5 `build.py` run in this folder (A5 is never overwritten) | latest settlement: shares short; % of shares outstanding using measure 1's latest shares (label the denominator's date); days to cover | of shares short and days to cover, over every settlement date FINRA returns | OBS-KRW-080 |
| 3 | put open interest | QUBE's own daily chain snapshots `collection/options/<date>_<time>/` (Yahoo chain OI, prior-session vintage) | total put OI and put/call OI, first snapshot vs latest; change | UNKNOWN: snapshots start 12/02; no longer OI history held | OBS-KRW-108, KREW STATUS |
| 4 | short-sale share of volume | FINRA Reg SHO daily consolidated files, same A5 script copy, about 260 sessions | daily 12/01 to 12/08, and the 20-day mean | each day and the 20-day mean against the last 253 sessions (KREW's form, OBS-KRW-015) | KREW's latest |

**Answer form:** one table, one sentence: on which measures QQQ's crowd is as protected as KRE's, less, or UNKNOWN. "Protected" means positioned for a fall (short, long puts, or out): a high share of short positions, rising put open interest, a falling share count. ⚠️ Short-sale VOLUME is a flow that includes market-maker hedging, not a position (A5 README); it is never mixed with short interest.

## Q-B. A scored call from P12

**P12** (Q14, `studies/2026-12-03_Q14_W7-realized-vol-at-rebound/`): a rebound that starts with 21-session realized volatility in its top decile re-tests (closes under) its 20-session low within 63 sessions 70.6% of the time (12 of 17), against 37.5% (15 of 40); 6 of 8 at today's depth. Today's episode began 2026-11-23; its low is QQQ 608.45 (the 11/20 close).

**The line (chosen here, before its anchor is computed; added to `collection/odds/LINES.md` as line D):** QQQ has at least one regular-session close **at or under $608.45** from Wed 2026-12-09 through the 63rd session after 2026-11-23 (NYSE calendar; the date is computed and printed). Series and operator as QUB-03.

**Odds rule (no new rule):** `THESIS.md` § 2 rule v1, the anchor of three views from the latest settled close (12/08), horizon = sessions from 12/09 to the window end. P12's own figures are a rung-1 candidate only if INFORMATIVE under the research standard; THESIS § 2 records that none of QUBE's results meet it, so P12 carries **weight 0** and its figures (70.6%; 75% at depth) are printed beside, not used. Also beside: TERRY's reader check (2026-12-03): a driftless walk at each episode's own volatility predicts 74% for HIGH-VOL episodes, so P12 is largely volatility arithmetic; and P12 counts from the episode's first day, while this episode has already held 11 sessions, a case it did not study.

**Registration:** as QUB-05 in `workbook/PREDICTIONS.tsv` under WQ-601 unit 4 (`PROME/proposals/2026-11-04_wq591-601-RULED.md` § WQ-601 units 4–6): an ordinary new row, no gate. Graded at the window end with the Brier score of the registered odds, of each anchor view, **and of P12's 70.6% as a comparator**, so the record shows whether P12 beat the plain anchor.

**Beside QUB-03:** line D contains QUB-03's event (608.45 by 12/31, 25% in THESIS v1), so its odds must be at least 25%; the run prints the check.

**If the result shows the line is already met at the base (12/08 close at or under 608.45: it is not, 649.73), it is not registered.**

## Q-D (added 2026-12-09 00:5x ET, `date` 00:53 EST, before any QQQ figure for these dates is computed; PROME 2e360ff98d)

**Dates (KREW's, taken as given):** KRE's largest one-day share-count falls in KREW's corrected list (OBS-KRW-112; `AGENTS/KREW/collection/corrections/2026-12-08_navhist-2014-10-07/`): by shares 2021-06-21 (−12.35M), 2023-03-20 (−11.85M); by percent since 2012 2020-03-17 (−19.0%), 2025-10-17 (−16.8%); 2026-12-04 (−13.0M, −22.2%) has no forward window and is shown as today's case only. **Dating (KREW Q34):** a State Street count dated D carries the orders of D−1, so day 0 for QQQ = the session BEFORE each count date (the order day). Also shown, labelled, from the count date itself.
**Outcome, QQQ (unadjusted closes, `collection/prices/QQQ.csv`; dividends ignored, about 0.1% a quarter):** return from day 0's close over the next 5, 21 and 63 sessions, and the worst close inside 63 (as % from day 0).
**Ordinary figures:** the same four over every QQQ session 2004-01-01 to the last with a full 63-session window: median, and the share of days with a 21-session return at or under each case's.
**Reading:** descriptive only, no odds line moves. One sentence: trouble for QQQ, no trouble, or both. Then where it agrees or differs with Q7 (OBS-QUB-063: joint KRE/QQQ price declines meant either little for QQQ or a 10%+ fall).
