# QUBE STATUS

**Last Updated: 2026-12-09 17:0x EST (Will's window: Fed-day close work, Nvidia 10-Q filed 16:41 ET; odds re-anchor pending ^VXN).** Prior: 2026-12-09 09:2x EST (closeout). Settled close 653.69 (+0.61%). Prior headers: `archive/STATUS_history.md` and `git log -p -- AGENTS/QUBE/STATUS.md`.

## Current judgment

**12/09: QQQ closed 653.69 (+0.61%) [Yahoo daily bar, settled] after a Fed-day swing: 651.85 at 13:55, 641.40 at 15:21 on heavy volume, then +1.9% into the bell, chips leading (OBS-QUB-110). Gap CM-QUB-010 FILLED (CM-QUB-019). Fed +25 bp, 12-0, 2027 median 4.6: AS PRICED (BOND 16:09 ET); 10-year 4.94. Nvidia 10-Q filed 16:41 ET: material weaknesses, no restatement (ADVERSE by the pre-event read's terms); after hours QQQ 640.13–657.80, 655.70 at 17:06 ET.** 12/08: closed 649.73 (+0.86%).

- **What QUBE expects (to 2027-01-15):** unchanged, a range of roughly 640 to 700, near its floor, lower highs still the trend. Odds re-anchored 22:3x ET on the 12/08 close (THESIS v1, below).
- **Why:** history from this depth leans up (^NDX 10–15% under the high: 21 sessions later higher 66%, median +2.5%, n 844 overlapping); the selling is chips, not the market: corrected inside-Nasdaq breadth, equal weight over cap weight +4.95% over 63 sessions (96th pctile, ^NDXE/^NDX, OBS-QUB-101), SMH/QQQ 63-session −18.81% (0th pctile); the stack does not fire.
- **The meaningful alternative (Will's, 12/07 16:47 ET):** the trend continues lower; he expects a bounce first and plans to add puts into it (construction TERRY's).
- **What would change QUBE's mind:** up, closes over the 200-day (685.65) with chips leading and the 10-year under 5%; down, a close under 640 as rates or credit break, and under 608.45 the range view is wrong.
- **Box:** CPI Thu 12/10 08:30 ET (with the Nvidia reaction, the same session); Nasdaq-100 reconstitution announced Fri 12/11 after the close. The 12/09 pre-event read is graded in `collection/events/pre-event/2026-12-09_GRADE.md`: Fed half RIGHT (row 1, as priced); Nvidia half ADVERSE, direction PENDING to the 12/10 close.
- **Not known:** how the regular session takes the filing (VULCAN grades the filing; after-hours moves are thin); whether options are cheap (VIOLET's). One vendor.

**Base case and odds (`THESIS.md` v1, re-anchored 2026-12-08 22:3x ET by rule v1 on the settled 12/08 close 649.73 at ^VXN 30.50; Will 2026-12-07 15:11 ET):** by 12/31 a close at or under 633.93 **55%** (QUB-02, v0 65%), at or under 608.45 **25%** (QUB-03, v0 30%), at or above 672.16 **55%** (QUB-04, v0 45%); QUB-01 (1/15 at or above 650) **60%** (v0 55%, first 65%). New 12/09 00:5x ET (overnight R1, PROME on Will's 00:44 ET word): **QUB-05**, a close at or under 608.45 by 2027-02-25 (P12's window) **50%**, P12's 70.6% beside at weight 0. Per-view figures `collection/odds/RESULT_2026-12-08.txt`. ⚠️ A judgment rule, not a calibrated forecast. **Own miss, corrected:** the rule re-anchors at each settled close (KREW does it daily); the 12/08 re-anchor was skipped at the 20:4x closeout and run at 22:31 ET. The routine order below now carries it.

**Expected moves (Will 2026-12-07 10:35/10:36 ET, option A):** 12/09 bands all INSIDE (move +0.61%: straddle +0.32 sd, RV20 +0.24, RV252 +0.41); record 2 of 2 inside per source, TOO FEW TO SAY. **12/10 bands** (base 653.69, written 16:31 ET, before the filing): straddle ±2.19% (639.35–668.03), RV20 ±2.58%, RV252 ±1.50%; VXN HELD for its bar. **Day-by-day straddle split** (new, descriptive, never graded; PROME 170de28971; `collection/expected_move/term_split.py`): 12/10 alone ±1.75%, 12/11 adds ±1.53%, to 12/14 adds ±1.66% (weekend and the reconstitution announcement). Scorecard `collection/expected_move/SCORECARD.md`; reading rule v1 (40 common days) and the 20-grade coverage floor unchanged.

## Chart and relationships (SET 1, 2026-12-02; ledger `workbook/CHART_MARKS.tsv`, readings `workbook/RELATIONSHIPS.tsv`)

**12/08 (routine as-of 12/08, run 20:36 ET once ^VXN posted 30.50; `collection/routine/2026-12-08/`):** 0 of 12 OPEN markings changed state; CM-QUB-017 FILLED by hand (CM-QUB-018), CM-QUB-010 NOT FILLED (high 652.18 under 653.39). Readings REL-QUB-063..069: QQQ/SPY 63s −4.53% (7th pctile); NDXE/NDX 63s +4.95% (96th), 20s +2.24% (93rd), the first rows on the index pair (QQEW retired from the routine, OBS-QUB-101); SMH/QQQ 63s −18.81% (0th), 20s −9.28% (1st). Participation rows skipped (no member refresh). **In words:** QQQ sits at 649.73, under every average, just under the last unfilled gap (651.34–653.39) and the 20-day (657.69); below are the 640 floor, the 11/25 higher low (633.93) and the 11/20 low (608.45).

## Options positioning (QUBE's own read; runs in `collection/positioning/`)

**12/09 close run, 16:06 ET (`collection/positioning/2026-12-09_close/`):** NEGATIVE at both horizons (−1.2 $B per 1% each, about half the 12/09 midday read), flip ~659–660, put wall 650 clean, call wall 680 (14d near-tie band 650–680). Run 7 (12/09 12:41 ET, intraday): flip 662–663. Run 6 (12/08 close): flip ~660. ⚠️ Vendor-chain proxy (Cboe blocked since 11/20): flip and sign only.

## Patterns forming

Labels: SEEN (on the chart, untested) · TESTED, NO EDGE · TESTED, INFORMATIVE (beat drift in a pre-defined test, with its count).

| Pattern | First seen | Observations (count) | Rows | Forward view |
|---|---|---|---|---|
| P1 (SEEN): sharp QQQ V-rebounds in 2026, and the recent ones fail more often than the long-run record says | 2026-12-02 | 2 episodes (Aug, Nov 2026) plus 2 in 2022 from the record | OBS-QUB-002, -003, -004, -009, -010 | the November V is not yet graded; QUB-01 is the first test |
| P2 (TESTED, NO EDGE): chips lagging during a rebound under the 200-day makes another leg down more likely | 2026-12-02 | Q1: 13 vs 21 episodes since 2004 | `collection/studies/2026-12-02_Q1_rebound-under-200d-chips-lag/` | no edge on the pre-stated test (38% vs 43%); lower median return under chip lag (+1.2% vs +7.7%) is SEEN only |
| P3 (TESTED, NO EDGE): a sharp V near the highs beats ordinary post-drawdown drift | 2026-12-02 | 18 episodes vs 722 days | `collection/2026-12-02_first-session-rerun/` | 83% vs 83% up at 3 months |
| P4 (SEEN): this is a chip correction, not a market one: semis gave −6.24 pp of QQQ's −5.96% over 63 sessions while breadth outside tech is the strongest of 13 rebound points since 2006. 2026-12-08: the inside-Nasdaq breadth leg is readable again and agrees: equal weight beat cap weight by +4.95% over 63 sessions (96th pctile, ^NDXE/^NDX, 12/08). QQEW, the old leg, changed index on 2025-12-22 (OBS-QUB-101 resolves -037) | 2026-12-02 | 1 episode; Q6 past set 8 repairs vs 4 failures, TOO FEW TO SAY; 4G troughs 6 vs 6, NO EDGE | OBS-QUB-030, -031, -032, -037, -101; REL-QUB-018, -022 | QUBE expects QQQ to keep tracking the chips, not the broad market, until semis' betas (MU 2.53, AMD 2.47) come down. If chips stabilize, the strong broad tape argues for repair; if chips break again, QQQ falls even with SPY firm. Changes mind: SMH/QQQ turning up while NDXE/NDX turns down |
| P5 (TESTED, NO EDGE): QQQ moving WITH the 10-year during a correction (Q3) changes what follows | 2026-12-02 | 62 positive-link vs 23 negative-link episodes since 2004 | OBS-QUB-039; `collection/studies/2026-12-03_Q3_rate-beta-in-correction/` | 63-session median +10.4% vs +7.8%, under the 5-point bar, and only +1.8 over plain post-drawdown drift (+8.6%). A positive link is the ordinary correction state; 2008 was all positive-link and the worst, so the sign cannot tell growth-fine from growth-breaking. No change to the view |
| P6 (TESTED, NO EDGE): a rebound under way changes the tail odds from 10–15% under the high (Q8) | 2026-12-03 | ^NDX 126 rebound vs 596 other depth days (13 vs 70 episodes) | OBS-QUB-040 | further 10% fall 19% vs 14% of days (10 needed). ★ Depth days carry LESS tail than any day (15% vs 19%). QUB-01's line holds on 83% of depth days vs the registered 65%: printed beside, not a re-mark |
| P7 (TESTED, NO EDGE): a positive vs negative prior year changes the depth base rate (Q9) | 2026-12-03 | 71 vs 10 episodes | OBS-QUB-041 | +2.6 points (5 needed). Today's 0 to +10% bin: further-10% 25% of days, 21% of episodes vs drift 18%: SEEN |
| P8 (TESTED, NO EDGE): the real-yield or the inflation part of the rate link sorts corrections (Q10) | 2026-12-03 | 57/28 and 70/20 episodes | OBS-QUB-042 | real yield −0.7 points; breakeven +6.1 points but today's side (POS) is drift-like. SEEN: QQQ falling as breakevens rise (inflation scare) went worse (+3.5% median, 70% new lows, n=20). Watch a flip negative |
| **P9 (TESTED, INFORMATIVE, weak): a QQQ rebound that credit (HYG) does not join fails more often (Q11)** | 2026-12-03 | 23 vs 25 episodes since 2008 | OBS-QUB-043 | rebound low broken 57% vs 36% (+21; 15 needed); returns gap −3.3 (NO EDGE). ⚠️ Fisher p 0.25; 1 pass in 11 tests; 15 of 23 from 2008–09/2022. **Today MET, marginally:** HYG −0.85% over 20 sessions, about half from rates (10-year +15 bp), HY spread only +8 bp and narrowing since 11/25. Flips to CONFIRMS (36%) if HYG's 20-session return turns positive. **⚠️ PROME reader check 12/03 12:50 ET (03f102ce75), reproduced by QUBE: NOT established as a credit signal.** Rebound age sorts as well with no credit input (QQQ's own 20s return: 62% vs 35%, p 0.08); with age fixed, credit adds 8 points (15 needed); one label per rebound gives p 0.32. Label stands as run. **Closed by Q16 (credit only, spread changes inside older rebounds): TESTED, NO EDGE, 3 of 9 vs 5 of 12 (OBS-QUB-048). No credit signal once rebound age is removed** |
| P10 (TESTED, INFORMATIVE, barely; holdout): a YOUNG rebound (still down over 20 sessions) breaks its low more often (Q12) | 2026-12-03 | ^NDX 1986–2007 ex 1999–2003: 14 vs 18 episodes | OBS-QUB-044; `collection/studies/2026-12-03_Q12_holdout-rebound-age/` | 50% vs 33% (+16.7; 15 needed), p 0.47; with 1999–2003 69% vs 41%, p 0.03. ⚠️ **At today's depth (10–15% under) it mostly vanishes:** 3 of 7 vs 4 of 11 (after the result, description). It lives in deep bear-market rebounds. Today YOUNG on 12/01, turning OLDER as the window rolls. Not in the view |
| P11 (SEEN, n=3): a QQQ −5% day WITHOUT an inverted VIX curve (an orderly selloff) was down 20 sessions later every time; TERRY's panic-bounce and −5%-day studies reconciled (Q13/W5, descriptive) | 2026-12-03 | A 21 ep, B 9 ep (one frame); B inverted 6 vs not 3 | OBS-QUB-045; `collection/studies/2026-12-03_Q13_W5-reconcile-terry-studies/` | both reproduce exactly; they do not contradict (6 of 9 B within ±5 sessions of A). 11/20 met both (close 608.45, −5.67%, curve 0.862: panic type, the better group). TERRY's handover "627.32 [11/20 close]" is wrong vs the vendor close; TERRY told |
| **P12 (TESTED, INFORMATIVE): a rebound that starts with realized volatility in its top decile re-tests its low more often, but does not end worse (Q14/W7)** | 2026-12-03 | ^NDX 1989–2026 ex 1999–2003: 17 vs 40 episodes | OBS-QUB-046; `collection/studies/2026-12-03_Q14_W7-realized-vol-at-rebound/` | low broken within 63 sessions 71% vs 38% (p 0.04); holds at today's depth (6 of 8 vs 5 of 16) and inside each rebound age; 63s returns equal (+8.6% vs +9.1%; at today's depth +16.1%, 7 of 8 up). **Today's episode (from 11/23) is HIGH-VOL; its low is QQQ 608.45, window to about 2/24.** Expects a choppy path with a likely re-test, not a failed recovery. ⚠️ 13th test of the day. **⚠️ TERRY reader check 13:12 ET, reproduced: volatility arithmetic, not a pattern.** A driftless random walk at each episode's own RV21 predicts 74% for HIGH (observed 71%) and 62% for NORMAL (observed 38%). The view does not move toward a re-test on it |
| P13 (TESTED, NO EDGE): QQQ's lag behind SPY reverses or persists (Q15/W6) | 2026-12-03 | 57 episodes since 2006 | OBS-QUB-047 | next-63 relative +1.80% vs drift +1.21% (2.0 needed). Today MET (−2.55%) |
| P14 (TESTED, NO EDGE, wrong way): levels confirmed across timeframes (a different-event weekly pivot or the 200-day within 1%) hold better than single levels (Q17) | 2026-12-04 | ^NDX 1987–2026 ex 1999–2003: 68 vs 203 episodes | OBS-QUB-076; `collection/studies/2026-12-04_Q17_confluence-levels/` | broke 54.4% vs 48.8% (10-point advantage needed) |
| P15 (TESTED, NO EDGE): chips lagging (SMH/QQQ) predicts a downward exit from a 20-session range beyond distance odds (Q18) | 2026-12-04 | 142 lagging vs 106 leading exits since 2004 | OBS-QUB-077; `collection/studies/2026-12-04_Q18_chip-state-range-exit/` | raw 46.5% vs 34.0% down, but distance explains it: gap +1.3 pts net (15 needed). P4 stays SEEN; its range use has no edge |
| P16 (SEEN): QQQ swings back and forth: seven alternating swings of 3% or more on closes since 10/01, each 2 to 16 sessions, each low lower; 25-session direction flips 58% (73rd percentile since 2004); lag-1 autocorrelation −0.26 | 2026-12-07 (raised by Will) | 7 swings; 25 sessions | OBS-QUB-087 | QUBE expects a bounce is more likely than not before a new low but does not price it: untested, and P3 (quick rebounds) has no edge. Recent bounces ran +3% to +10.5% over 3 to 8 sessions; +3% from 644.16 is about 663, the flip band. Changes mind: a close under 640 with no bounce first |
| P17 (TESTED, NO EDGE): what the Fed did (hike, cut, hold) changes QQQ's direction afterwards (Q23, Will 12/09 11:55 ET) | 2026-12-09 | 38 hikes, 17 cuts, 127 holds since 2004 | OBS-QUB-107; `collection/studies/2026-12-09_Q23_fed-decision-type/` | strongest look: the day after a hike up 37% vs 55% (z −2.26, both halves, under the 3 bar). A hike today would be the second of the cycle (first 9/16, +0.25 to 4.00). QUBE leans toward a soft day after a hike but does not price it; changes mind: nothing new, it is an untested lean |

## SET 4 (PROME packet 2026-12-03 09:15 ET, Will's order 09:13 ET; rules committed before every table)

- **4A reconstitution** (`collection/reconstitution/2026-12/`, 🧊 FROZEN): predicted ADD Anthropic (IPO rule; about 1.5%, ⚠️ a one-day count difference delays it and lets Medline in), Hilton, GM, Kimberly-Clark (transfer date not found); REMOVE Alnylam, CoreWeave, Nebius, Copart (ON THE LINE vs Axon, 0.8%). Cap rule binds. Grades 12/11 and 12/22 (PROME DOCKET). Additions' pre-effective drift: old, fails correction.
- **4B–4H and the 12/03 pre-open line** moved verbatim to `archive/STATUS_history.md` 2026-12-04 22:08 EST (read-cap rotation). 4A above stays: its grades are pending.

## SET 2 and SET 3 (2026-12-02)

Moved verbatim to `archive/STATUS_history.md` (2026-12-03 16:58 EST). Still live from them: payroll days move QQQ more than ordinary days (3B, median 1.05% vs 0.66%, 142 days; prospective record from 12/04 in `collection/events/PROSPECTIVE.tsv`); vendor daily bars from 12/07 may include overnight trading (3D).

## Combination-watch themes (questions; rows tagged `combo:<theme>` in `workbook/OBSERVATIONS.tsv`)

1. `rates-vs-duration`: does a 10-year at or above 5% keep QQQ lagging the equal-weight market on rate-up days? (BOND owns rates.)
2. `chip-leadership`: are semiconductors carrying QQQ's up days or dragging it?
3. `nvda-policy`: do Nvidia China-diversion and export-control items add up to an enacted control or a guidance change? (VULCAN owns the thesis; QUBE logs QQQ's reaction.)
4. `qqq-participation`: do QQQ's volume and its creations and redemptions confirm the rebound or fade with it?
5. `index-mechanics`: does top-holding concentration approach a Nasdaq-100 special rebalance or methodology change?

The charter's existing observation-log line already carries the `combo:` rule; no charter line was added.

## The stack (Q19; rules committed 9fbc24319e before the first reading; one row per family per session in `workbook/RELATIONSHIPS.tsv`)

Fires at 3 of 4 voting families the same way; a fire registers a 21-session call with the history baseline beside it. Price counts once. Latest: **2026-12-08 close, 2 of 4 DOWN, 0 UP, no fire** (`collection/stack/2026-12-08/`; REL-QUB-058..062). Prior: 12/07, 2 DOWN, 1 UP (REL-QUB-045..049).

| Family | Lean | Reading (12/08 unless dated) |
|---|---|---|
| Price (trend, leadership, flows; counts once) | DOWN | close 649.73 under 200-day 685.65, 50-day 694.55 falling; SMH/QQQ −12.30% vs its 50-day, 20-session −9.28%; down/up volume 1.21 (now DOWN, just over 1.20) |
| Positioning and volatility | NEUTRAL | net gamma NEGATIVE, flip ~660 (12/08 close run); VIX3M/VIX 1.045 (22.82/21.83), further from 1.00 |
| Credit | NEUTRAL | HY OAS 363 bp [12/07], 0 over 10 observations (base 11/23); was UP only from the 11/20 base date. Latest day widened 355 → 363; BOND and LIQUID not re-read |
| Events and fundamentals (judgment) | DOWN | VULCAN KB-VULCAN-535 (12/04) stands; VULCAN 12/08 16:04 ET (KB-544..555) no grade change; 10-Q due by 12/09 |
| History (baseline, no vote) | — | ^NDX 10–15% under the high: 21 sessions later lower 34% / higher 66%, median +2.5% (n 844 overlapping days, 1987 on, ex 1999–2003) |

## Open asks

| To | Ask | Sent | State |
|---|---|---|---|
| Will | where he saves images and studies for this desk | 2026-12-02, this window | ANSWERED 2026-12-02 21:26 ET via PROME (f4e65f1018): this window or `collection/from-will/`; charter line replaced |
| TERRY | first view delivered: card or reasoned NO CARD naming it | 2026-12-02 (`AGENTS/TERRY/inbox/2026-12-02_from-QUBE_first-instrument-view.md`) | ANSWERED 2026-12-02 (TERRY d1f699fabd, `AGENTS/TERRY/STATUS.md` and SETUPS row TRY-NOTRADE-DRAIN-DEC02): NO CARD naming QUB-01; a Jan-15 650/630 put spread was priced (outer $5.18, about $518, over the $500 default) and left uncarded, card only on Will's ask. Proof of consumption met |
| HENRY | fresh QQQ positioning map before the 12/18 expiry and 12/21 reconstitution (one question) | 2026-12-02 (`AGENTS/HENRY/inbox/2026-12-02_from-QUBE_ASK-fresh-qqq-map-before-12-18.md`), PROME's go-ahead | WITHDRAWN 2026-12-02 22:4x ET: QUBE now builds its own read (Will, 22:38 ET, charter § Options positioning), and HENRY cannot publish a Cboe map while Cboe blocks this machine (since 11/20); HENRY told by packet |
| TERRY | tradeability read on SET 2 findings (chip correction, positioning, put/call volume) | 2026-12-02 (`AGENTS/TERRY/inbox/2026-12-02_from-QUBE_set2-findings-for-tradeability.md`) | ANSWERED 2026-12-03 10:32 ET (TERRY 0fb9e27923, `AGENTS/TERRY/research/2026-12-03_session/NOTE.md` § 3): NO CARD on SET 2 naming QUB-01; NO CARD on SET 4 (implied under realized is VIOLET's; the Jan-15 650/630 put sketch stays a sketch, on Will's ask only); NO CARD on the reconstitution preview. ⚠️ TERRY's line reads "P4 leg withdrawn": only the inside-Nasdaq breadth leg is flagged (OBS-QUB-037); the chip and outside-tech legs stand |
| Will (via PROME) | OCC: curl after a refused Python client; QUBE's reading that it is not evasion | WILL_QUEUE row 820 | ANSWERED 2026-12-03 09:32 ET: RULED A (curl under its own name on open public files after a script refusal; any challenge or curl refusal a full stop); verified at PROME/WILL_QUEUE.md row 820, commit 7584ddd0f3 |
| PROME | SET 4 deliveries; DOCKET rows for the 4A grades | 2026-12-03 (two packets) | 4A grade rows REGISTERED by PROME; all of SET 4 delivered 09:57 ET |
| PROME | DOCKET row for QUB-01 (resolves 2027-01-15); READS.tsv rows for QUBE's boot reads | 2026-12-02 delivery packet | BOTH ANSWERED: DOCKET line 1411 (verified 2026-12-03); READS: QUBE's declaration `registry/READS_DECLARATION.tsv` (fde3d07115, BASIS rows 1ce10bf90b) transcribed by PROME 12/04, verified identical (35 rows), read_cap_check rc 0 on the attested manifest |

Build-time asks (TERRY and HENRY seam answers, Will's precedence ruling WILL_QUEUE 816 A) are closed and encoded in the charter.

## Next trigger

**Tonight and next session (written 2026-12-09 17:0x EST):**
- **Tonight, once ^VXN posts its 12/09 bar (last night after 19:45 ET):** routine.py (as-of 12/09: marking states, readings, charts), the stack, the odds re-anchor (`collection/odds/base_odds.py 15 633.93 608.45 672.16 --at 25 650`, plus line D), and `expected_move.py --write` for the held VXN band before 20:00 ET (after 19:45 it is written UNAVAILABLE).
- **12/10 after the close:** grade the Nvidia half of the pre-event read (direction, against the 12/10 close; CPI the same morning) and the 12/10 bands; term split again. **12/11 after the close:** WEEK bands; the reconstitution announcement (4A grade).
- Still open: Q2 blocked; Direxion refused (Cloudflare challenge, 12/08): blocked for good, QQQE's index tie rests on vendor prices only.
- Offers to Will unanswered: a plain-English base-case page; the research report as a browser page; testing the Zarattini VWAP paper on QQQ with costs (his word needed); registering his bounce view as his own scored call.
- **Whiteboard for Will:** https://claude.ai/artifact/XJbBfxUmFe6UA46T9vET9n (not yet moved past 12/07).

QUB-01 resolves 2027-01-15. Proof test: `PROME/DOCKET.tsv` line 1389, dated 2027-01-04.

## Data held

Tranche A built 2026-12-02 (prices, holdings, index rules, flows, short data, open interest, event box) plus the fleet index: `collection/DATA_MAP.md`. Next index event: Nasdaq-100 annual reconstitution announcement after the close Fri 12/11, effective Mon 12/21 (derived from Nasdaq's rules). Next top-10 results: Micron 12/17 (vendor date; VULCAN agrees).

## BOTTOM LINE — 2026-12-09 09:2x EST (closeout of the 12/08 evening and overnight session, Will's window)

- **WORK:** evening boot; CATO's study-inputs finding (Q20–Q22 inputs recovered by re-fetch, all reproduce; `scripts/study_capture.py` and `study_replay.py`); THESIS v1 re-anchor on the 12/08 close (own miss, corrected: 55 / 25 / 55 / 60); 12/09 pre-event read written before Nvidia and the Fed (adca549b4e); overnight R1 and R2 on PROME's direction (Will 00:44 ET): QQQ's crowd far less protected than KRE's, QUB-05 registered (608.45 by 2/25, 50%), KREW's bank-fund exit changes nothing, QQQ after KRE redemptions 4 of 4 fine but this episode already past their worst, correction lows MIXED on short interest and never with redemptions (OBS-QUB-102..105).
- **CHECKS:** QQQ 649.73 [12/08 settled; 09:25 ET 12/09 quote stale]; Nvidia 10-Q not on EDGAR at 09:25:07 ET 12/09 (QUBE read). Closeout 09:2x ET: corrections 0 OK, ledger_staleness quiet, read_cap rc 0, claim_check clean, orphan check: nothing of QUBE's (BOARD paths flagged, not mine). ⚠️ SKIPPED: consumer_check on the odds (a percentage scan is noise; PROME and TERRY told by packet instead).
- **DELIVERY:** PROME: study inputs (5a47640d1e), pre-event read (e331b5c806), R1 Q-B (cfb8c101a5), Q-A/Q-C (223053fa0c), Q-D (313e638f82), R2 Q-E (9505fec2d3), closeout packet; TERRY: odds v1 and pre-event read (fd18b8024a).
- **OPEN:** Fed 14:00 ET 12/09 and Nvidia 10-Q by 17:30 ET (grade the pre-event read's directions after); CPI 12/10; reconstitution 12/11; QUB-02/03/04 resolve 2026-12-31; QUB-01 2027-01-15; QUB-05 2027-02-25; expected-move readings: coverage at 20 DAY grades, head to head at 40.
