# QUBE STATUS

**Last Updated: 2026-12-07 19:3x EST (Monday, live all day in Will's window; closeout before the switch to the laptop). Settled close 644.16 (−1.57%). Prior headers: `archive/STATUS_history.md` and `git log -p -- AGENTS/QUBE/STATUS.md`.**

## Current judgment

**12/07: QQQ closed 644.16 (−1.57%) [Yahoo daily bar, regular session, checked 16:15 ET], −4.2% in two sessions, −15.2% under the 10/06 high close, 0.6% over the 640 floor of QUBE's range.** The drop was narrow: at midday chips gave −1.30 points and Tesla (−10%) −0.40 of QQQ's −1.83%, the other 82 names about flat (OBS-QUB-086; corrects 085). NVDA −5.72% [vendor, HENRY STATUS 17:27 ET]. The last 40 minutes lifted QQQ from about 642.3 to close on the day's VWAP.

- **What QUBE expects (to 2027-01-15):** still a range, roughly 640 to 700, the lower half likelier until Nvidia files (by 12/09). QUB-01 (a 1/15 close at or above 650) 65%, pending the rule-v1 recompute. `INSTRUMENT_VIEW.md` revised 18:4x ET; TERRY told (packet 19:2x ET).
- **Why:** history from this depth leans up (^NDX 15–20% under the high: 21 sessions later higher 66%, median +2.8%, n 413 overlapping); the selling is chips plus one name; the stack does not fire.
- **The meaningful alternative (Will's, 16:47 ET):** the trend continues lower; he expects a bounce first because the tape has reversed so often, and plans to add puts into it (construction TERRY's; relayed verbatim).
- **What would change QUBE's mind:** up, closes over the 200-day (685.40) with chips leading and the 10-year under 5%; down, a close under 640 as rates or credit break, and under 608.45 the range view is wrong.
- **Not known:** Nvidia's 10-Q (VULCAN's); why Tesla fell (owner to be named by PROME); whether options are cheap (VIOLET's). One vendor.

**Base case and odds (`THESIS.md`, new today on Will's word 13:15 ET; anchor rule v1, the three-view average, Will 15:11 ET "ok ay go with 1"):** lines A (a close ≤ 633.93), B (≤ 608.45), C (≥ 672.16) through 12/31 and QUB-01 are NOT yet set: rule v1 needs the 12/07 ^VXN close, unposted at Yahoo through 19:24 ET. Rule-v1 dry run on the 12/04 base: A 49.3%, B 22.7%, C 64.6%, QUB-01 61.8%.

**Expected moves (Will 10:35/10:36 ET, option A):** first bands written 16:31 ET for the 12/08 close from 644.16: straddle ±1.79% (632.62–655.70), RV20 ±2.70%, RV252 ±1.50%; VXN UNAVAILABLE (bar unposted). Reading rule v2 (exact binomial, detection power, interval score) committed before the first band. Research report: `collection/literature/reports/QQQ expected moves and tracking.md`.

## Chart and relationships (SET 1, 2026-12-02; ledger `workbook/CHART_MARKS.tsv`, readings `workbook/RELATIONSHIPS.tsv`)

**12/07 grade (routine.py's eval_mark on the settled bar; the full routine stopped at as-of 12/04 because the 12/07 ^VXN bar was unposted; states `collection/routine/2026-12-07_marks_only/states.txt`):** CM-QUB-011, the 20-day average (659.17), TESTED-BROKE (CM-QUB-015). Gap CM-QUB-010 (651.34–653.39) is now overhead, NOT FILLED by the test as written: price jumped it across the session break (note CM-QUB-016). New gap CM-QUB-017 (648.66–652.06) drawn from the 12/07 open. All others NOT MET or NOT FILLED. **In words:** QQQ sits just over 640, under every average, with unfilled price at 648.66–653.39 directly above; the 11/25 higher low (633.93) and the 11/20 low (608.45) are below. The 12/07 RELATIONSHIPS readings and charts wait on ^VXN.

## Options positioning (QUBE's own read; runs in `collection/positioning/`)

**Run 6, 12/07 16:16 ET on the 644.16 close (`collection/positioning/2026-12-07_close/`), new OI vintage (12/04 likely):** NEGATIVE at both horizons (dealers amplify), flip band 663–664, spot 19–20 under; call wall 680, put wall 650 clean, spot under it. Run 5 (12/07 10:00 ET intraday): flip 665–666. Run 4 (12/04 close): flip 667–668. ⚠️ Vendor-chain proxy (Cboe blocked since 11/20): flip and sign only. Runs 1–4 text in `archive/STATUS_history.md`.

## Patterns forming

Labels: SEEN (on the chart, untested) · TESTED, NO EDGE · TESTED, INFORMATIVE (beat drift in a pre-defined test, with its count).

| Pattern | First seen | Observations (count) | Rows | Forward view |
|---|---|---|---|---|
| P1 (SEEN): sharp QQQ V-rebounds in 2026, and the recent ones fail more often than the long-run record says | 2026-12-02 | 2 episodes (Aug, Nov 2026) plus 2 in 2022 from the record | OBS-QUB-002, -003, -004, -009, -010 | the November V is not yet graded; QUB-01 is the first test |
| P2 (TESTED, NO EDGE): chips lagging during a rebound under the 200-day makes another leg down more likely | 2026-12-02 | Q1: 13 vs 21 episodes since 2004 | `collection/studies/2026-12-02_Q1_rebound-under-200d-chips-lag/` | no edge on the pre-stated test (38% vs 43%); lower median return under chip lag (+1.2% vs +7.7%) is SEEN only |
| P3 (TESTED, NO EDGE): a sharp V near the highs beats ordinary post-drawdown drift | 2026-12-02 | 18 episodes vs 722 days | `collection/2026-12-02_first-session-rerun/` | 83% vs 83% up at 3 months |
| P4 (SEEN): this is a chip correction, not a market one: semis gave −6.24 pp of QQQ's −5.96% over 63 sessions while breadth outside tech is the strongest of 13 rebound points since 2006. ⚠️ 2026-12-03: the inside-Nasdaq breadth leg (QQEW/QQQ) is UNRELIABLE: QQQE, also equal weight, says the opposite (OBS-QUB-037, cause unresolved); the chip and outside-tech legs stand | 2026-12-02 | 1 episode; Q6 past set 8 repairs vs 4 failures, TOO FEW TO SAY; 4G troughs 6 vs 6, NO EDGE | OBS-QUB-030, -031, -032, -037; REL-QUB-018, -022 | QUBE expects QQQ to keep tracking the chips, not the broad market, until semis' betas (MU 2.53, AMD 2.47) come down. If chips stabilize, the strong broad tape argues for repair; if chips break again, QQQ falls even with SPY firm. Changes mind: QQEW/QQQ turning up with SMH/QQQ |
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

Fires at 3 of 4 voting families the same way; a fire registers a 21-session call with the history baseline beside it. Price counts once. Latest: **2026-12-07 close, 2 of 4 DOWN, 1 UP, no fire** (`collection/stack/2026-12-07/`; REL-QUB-045..049).

| Family | Lean | Reading (12/07 unless dated) |
|---|---|---|
| Price (trend, leadership, flows; counts once) | DOWN | close 644.16 under 200-day 685.40, 50-day 696.29 falling; SMH/QQQ −11.85% vs its 50-day, 20-session −7.07%; down/up volume 1.139 (NEUTRAL) |
| Positioning and volatility | NEUTRAL | net gamma NEGATIVE (run 6); VIX3M/VIX 1.023 (23.80/23.26), nearer 1.00 |
| Credit | UP (mechanical) | HY OAS 355 bp [12/04], −21 over 10 observations because the base date is the 11/20 peak; the latest day widened 348 → 355. Not fresh tightening; BOND and LIQUID not re-read |
| Events and fundamentals (judgment) | DOWN | VULCAN KB-VULCAN-535 (12/04) stands; KB-542 (12/07, FBI report) no move; 10-Q due by 12/09 |
| History (baseline, no vote) | — | ^NDX 15–20% under the high: 21 sessions later lower 34% / higher 66%, median +2.8% (n 413 overlapping days, 1987 on, ex 1999–2003) |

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

**Next session (written 2026-12-07 19:3x EST, before the switch to the laptop):**
- **FIRST, before the 12/08 09:30 open if ^VXN has posted (FRED VXNCLS or Yahoo):** run `collection/odds/base_odds.py 17 633.93 608.45 672.16 --at 27 650` on the 12/07 base (append the 12/07 VXN bar to `collection/prices/VXN.csv` via routine.py or by hand from the vendor); set THESIS v0 odds by rule v1; save `collection/odds/RESULT_2026-12-07.txt`; register QUB-02/03/04 (Resolve_By 2026-12-31, all three views, anchor type) under WQ-601 unit 4; re-mark QUB-01 if it moves 5 points or more; record QQQ's overnight/pre-market price at registration (night session since 12/06 21:00 ET), disclosed. If ^VXN is still missing at the open: register with the disclosure, never with the 12/04 value; ask Will if in doubt. Then a short TERRY packet and a PROME line (DOCKET L1502); the Page line changes only if QUB-01 moves.
- **12/08 after the close:** routine.py (it will catch up 12/07 when ^VXN posts), options_daily.py, positioning, stack, `expected_move.py --grade` (first grades: EM-QUB-0001, 0003, 0004) then `--write`. WEEK bands after Friday 12/11's close.
- **Nvidia 10-Q by Wed 12/09 (FOMC day); CPI Thu 12/10; Nasdaq-100 reconstitution Fri 12/11 (4A grades 12/11 and 12/22).** Re-read the view after the 10-Q.
- Still open: Tesla's 12/07 cause (owner to be named by PROME); QQEW/QQQE disagreement (OBS-QUB-037); Q2 blocked; the bar-read differences between QUBE's and PROME's request forms (unstable between reads, cause not established; `PROME/reports/2026-12-07_overnight-bars/`).
- Offers to Will unanswered: a plain-English base-case page; the research report as a browser page; testing the Zarattini VWAP paper on QQQ with costs (new test, his word needed); registering his bounce view as his own scored call.
- **Whiteboard for Will:** https://claude.ai/artifact/XJbBfxUmFe6UA46T9vET9n (ladder redesigned 12/07; not yet moved to the 12/07 close).

QUB-01 resolves 2027-01-15. Proof test: `PROME/DOCKET.tsv` line 1389, dated 2027-01-04.

## Data held

Tranche A built 2026-12-02 (prices, holdings, index rules, flows, short data, open interest, event box) plus the fleet index: `collection/DATA_MAP.md`. Next index event: Nasdaq-100 annual reconstitution announcement after the close Fri 12/11, effective Mon 12/21 (derived from Nasdaq's rules). Next top-10 results: Micron 12/17 (vendor date; VULCAN agrees).

## BOTTOM LINE — 2026-12-07 19:3x EST (live session, Will's window)

- **WORK:** intraday reads of six Will captures (all to TERRY the same session), day_read.py (who moved QQQ), whiteboard ladder fix; THESIS.md built on KREW's pattern (lines, anchor rule v1 on Will's word, base_odds.py checked by simulation); deep research on expected moves and tracking (report + 4 notes; LIT-33/34 VWAP papers, reported-only); expected-move system live (first bands 12/08; reading rule v2); after-close: bar check NOT FOLDED, options snapshot, positioning run 6, stack (no fire), marking outcomes CM-QUB-015..017, INSTRUMENT_VIEW revised; OBS-QUB-085..087.
- **CHECKS:** QQQ 644.16 [12/07 settled, Yahoo daily bar, regular session confirmed 16:15 ET]. routine.py selftest PASS 9. Boot checks were run at this session's boot (earlier context). ⚠️ SKIPPED: the 12/07 RELATIONSHIPS readings and charts (routine waits on ^VXN); THESIS v0 odds and QUB-02..04 (rule v1 needs the 12/07 ^VXN close).
- **DELIVERY:** PROME after-close memo (D:L1435, committed, rung); PROME levels page rebuilt on QUBE's rows (PROME c86cbe4648); TERRY: view revised + Will's plan verbatim + six captures; closeout packet to PROME.
- **OPEN:** odds and QUB-02..04 before the 12/08 open; first band grades 12/08; Nvidia 10-Q by 12/09; FOMC 12/09; CPI 12/10; reconstitution 12/11; QUB-01 2027-01-15.
