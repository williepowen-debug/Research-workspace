# QUBE STATUS

**Last Updated: 2026-12-22 16:33 EST (spawned after-close session qube-1667-fc5 under PROME prome-fc5, DOCKET lines 1667 and 1421).** Latest settled close **669.19** [12/22, Yahoo daily bar, unadjusted; Nasdaq agrees]. The 12/22 close routine is DONE. Prior headers: `archive/STATUS_history.md` and `git log -p -- AGENTS/QUBE/STATUS.md`.

## RESUME HERE (dated lines; each ends on its own date)

- **The QQQ card watch is OVER:** TERRY graded the bounce-put card VOID on the 12/18 close (fc90f21ba2), before any fill. Nothing to watch for it; no successor card. Prior text: `git log -p -- AGENTS/QUBE/STATUS.md`.

## Current judgment

**Tue 12/22 close (packet `PROME/inbox/2026-12-22_from-QUBE_after-close.md`):** QQQ **669.19 (−1.30%)** [Yahoo daily bar, settled 16:30 ET, and Nasdaq's quote page agree; Nasdaq's history also confirms 677.99 for 12/21]. ^NDX −1.33%, SPY −0.38%, RSP −0.13%, SMH −4.74%. Chips were about nine-tenths of the fall; 49 of 101 members rose. Cause not established; the chip export bill is the candidate. Stack 1 DOWN, 0 UP, no fire.

- **What QUBE expects (to 2027-02-25): a weak repair lean** (THESIS v12; exits fixed 602ce6f241 before the settled close). The 608.45 low more likely than not holds (re-test about 1 in 4); the path leans up at about history's rate.
- **The repair test is COMPLETE** on the 12/21 readings: HY 357 bp (under 365), VIX3M/VIX 1.17, closes over ~657. It moves no odds and was never tested as a predictor.
- **The meaningful alternative:** chips keep falling and take QQQ with them while the broad market holds (P4). The test has no chip leg.
- **What would change QUBE's mind:** any one of two closes in a row under 657; VIX3M/VIX under 1.00; two HY cells in a row at 365 or higher ends the lean. Line D at 50% or more: lower lean. A close under 600.41: lower still.
- **⚠️ January trap (LIQUID 12/18):** from the 1/04 cell, about 8 to 19 bp of any HY fall is CSC Holdings leaving the index; add it back first.

**Base case and odds (`THESIS.md` v12, rule v1 on 669.19 at ^VXN 23.72):** QUB-03 (at or under 608.45 by 12/31) **2%** (was 3, anchor 1.8); QUB-01 (1/15 at or above 650) **75%** (was 80, anchor 73.9); QUB-05 (at or under 608.45 by 2/25) **25%** (was 20, anchor 26.4); QUB-06 (the 1/12 close below 632.60) held at **45%**, anchor 13.2% beside. `collection/odds/RESULT_2026-12-22.txt`. ⚠️ A judgment rule, not a calibrated forecast; the lines follow price.

**Expected moves:** 12/22 DAY on −1.30%: straddle **OUTSIDE-DOWN** (−1.37 sd), the other three **INSIDE** (EM-QUB-0091..0094). Record DAY: straddle 7 of 11, VXN 7 of 9, RV20 9 of 11, RV252 7 of 11: TOO FEW TO SAY. **12/23 DAY** (base 669.19): straddle ±1.15% (661.47-676.91), VXN ±1.49%, RV20 ±1.91%, RV252 ±1.54% (EM-QUB-0099..0102). **WEEK to 12/24** still live from 677.90 (EM-QUB-0083..0086; straddle 663.30-692.50).

## Chart and relationships (SET 1, 2026-12-02; ledger `workbook/CHART_MARKS.tsv`, readings `workbook/RELATIONSHIPS.tsv`)

**12/22 (routine as-of 12/22, run 16:30 ET; `collection/routine/2026-12-22/`):** marking-test header check passed. No OPEN marking newly MET, HELD, BROKE or FILLED; **CM-QUB-012 (50-day, now 675.13) MET 12/18, 2 of 5 sessions** (outcome Mon 12/28, CM-QUB-026). Readings REL-QUB-188..195: QQQ/SPY 20s +1.89% (76th pctile), 63s −4.87% (6th); NDXE/NDX 20s +0.24% (63rd), 63s +4.39% (94th); SMH/QQQ 20s −6.17% (5th), 63s −18.26% (0th). **In words:** QQQ closed 669.19, back under its 50-day (675.13), 2.7% under its 200-day (687.84) and inside the old zone 661.73-670.01. Below that: ~657, then 627.61-635.77. Participation rows skipped (member list not re-pulled). Q-advance SKIPPED: Q2 blocked.

## Options positioning (QUBE's own read; runs in `collection/positioning/`)

**12/22 close run, 16:15 ET (`collection/positioning/2026-12-22_close/`, Yahoo chain, OI = 12/21 trading, Cboe not contacted):** **on the flip, barely NEGATIVE** (−0.0 / −0.1 $B per 1%); flip ~669 / ~670 (from ~665 / ~667), call wall 670, put wall UNRESOLVED. ⚠️ Vendor-chain proxy; the sign is not robust this close to the flip. Options snapshot `collection/options/2026-12-22_1616/`: volume put/call 1.03, OI put/call 1.21.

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

- **4A reconstitution** (`collection/reconstitution/2026-12/`, 🧊 FROZEN): predicted ADD Anthropic (IPO rule; about 1.5%, ⚠️ a one-day count difference delays it and lets Medline in), Hilton, GM, Kimberly-Clark (transfer date not found); REMOVE Alnylam, CoreWeave, Nebius, Copart (ON THE LINE vs Axon, 0.8%). Cap rule binds. Grades 12/11 and 12/22 (PROME DOCKET). Additions' pre-effective drift: old, fails correction. **GRADE 1 done 2026-12-13 (reprint of Nasdaq's 12/11 release; `README.md` § GRADE 1, OBS-QUB-123):** additions 4 of 4 (Anthropic by Fast Entry, ⚠️ timing vs the freeze not established); removals Alnylam, CoreWeave right, Nebius wrong (stays); DexCom, Microchip, Old Dominion removed, not predicted (the unchecked 101-125 retention leg, INFERRED); Medline in; Copart and Axon both stay. **GRADE 2 done 2026-12-22 (`README.md` § GRADE 2, OBS-QUB-165):** names exactly as announced; Hilton, GM and Kimberly-Clark weights right; Anthropic wrong (2.93% at the 12/18 close against 1.46%); the 38.5% cap prediction WRONG (five largest 26.2%; a different cap rule bound). No grade left; lesson for December 2027 in the README.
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

Fires at 3 of 4 voting families the same way; a fire registers a 21-session call with the history baseline beside it. Price counts once. Latest: **2026-12-22 close, 1 of 4 DOWN, 0 of 4 UP, NO FIRE** (`collection/stack/2026-12-22/`; REL-QUB-196..200). 12/21: 0 DOWN, 1 UP. **12/10 FIRST FIRE DOWN** (REL-QUB-091..095), call QUB-06 45%, baseline 33.7%; it lasted one session. ⚠️ `build_stack.py`'s keyed-host repair of 12/21 is author-tested only; a second run 12/22 matched a direct FRED read (357, 363).

| Family | Lean | Reading, 12/22 close |
|---|---|---|
| Price (counts once) | DOWN | close 669.19 under the 200-day 687.84, 50-day 675.13 falling; chips lagging (SMH/QQQ −6.78% vs its 50-day, 20-session −6.08%); down/up volume 1.053 |
| Positioning and volatility | NEUTRAL | net gamma barely NEGATIVE, on the flip; VIX3M/VIX 1.16 (20.13/17.35) |
| Credit | NEUTRAL | HY OAS 357 bp [12/21], −6 over 10 observations (base 363 [12/07]); 15 needed |
| Events and fundamentals (judgment) | NEUTRAL | VULCAN's Micron grade (12/17): MIXED; in the 5-session window through the 12/24 close |
| History (baseline, no vote) | — | ^NDX 10-15% under the high: 21 sessions later lower 34.2% / higher 65.8%, median +2.52% (n 844 overlapping days, 1987 on, ex 1999–2003) |

**For the 12/23 close:** credit votes DOWN if the 12/22 cell is 15 bp or more over the 12/08 cell (360): 375 or higher; UP at 345 or lower. A DOWN fire needs price plus two more.

## Open asks

| To | Ask | Sent | State |
|---|---|---|---|
| TERRY | line E, the bounce-put trigger against the re-cut view, CoreWeave's index exit | 2026-12-13 | CLOSED 12/18: the card is VOID; odds re-sent (`AGENTS/TERRY/inbox/2026-12-18_from-QUBE_odds-on-the-1218-close.md`) |
| VULCAN | is the 12/14 Oracle grade adverse, favourable or mixed for QQQ's chip holdings (the stack's events vote) | 2026-12-15 | CLOSED: MIXED 12/15; Micron MIXED 12/17, unchanged 12/18 (`inbox/processed/`) |
| VULCAN | is the chip export bill adverse, favourable or mixed for QQQ's chip holdings (the stack's events vote) | 2026-12-22 | OPEN (`AGENTS/VULCAN/inbox/2026-12-22_from-QUBE_export-bill-grade-ask.md`) |

Closed asks through 12/11 moved verbatim to `archive/STATUS_history.md` (2026-12-13).

## Next trigger

**Written 2026-12-22 16:33 EST:**
- **Wed 12/23:** FRED's 12/22 high-yield cell, about midday (one cell at 365 or higher is a warning; two in a row end the lean); after the close DAY bands EM-QUB-0099..0102, routine, positioning, options, stack, THESIS. VULCAN's answer on the export bill, if it lands.
- **Thu 12/24, closes 13:00 ET (13:15 for eligible options; NYSE's calendar, read 12/22):** WEEK bands EM-QUB-0083..0086. The scripts settle and write only after 16:30 ET, so the run is still 16:30 or later. Then the week band to 12/31.
- **Mon 12/28:** CM-QUB-026 outcome (50-day average).
- Carried: re-pull the member list before the next `--refresh-members` run (DAEDALUS item 3; the index changed 12/21). Invesco's holdings endpoint answers again: use its weights, not A2's drift estimate.
- QUB-03 2026-12-31; QUB-06 2027-01-12; QUB-01 2027-01-15; QUB-05 2027-02-25. Proof test: DOCKET line 1389, 2027-01-04.
- Carried: Q2 blocked; Direxion stopped (12/08); offers to Will unanswered (plain-English base-case page, research report page, the Zarattini VWAP test, his bounce view as a scored call); whiteboard https://claude.ai/artifact/XJbBfxUmFe6UA46T9vET9n not moved past 12/07.

## Data held

Tranche A built 2026-12-02 (prices, holdings, index rules, flows, short data, open interest, event box) plus the fleet index: `collection/DATA_MAP.md`. Next index event: Nasdaq-100 annual reconstitution announcement after the close Fri 12/11, effective Mon 12/21 (derived from Nasdaq's rules). Next top-10 results: Micron 12/17 (vendor date; VULCAN agrees).

## BOTTOM LINE — 2026-12-22 16:33 EST (spawned after-close session qube-1667-fc5, DOCKET lines 1667 and 1421)

- **WORK:** 12/22 settled close 669.19 (−1.30%, two vendors); repair test COMPLETE (HY 357 bp [12/21]); view re-cut to a weak repair lean, THESIS v12 (QUB-03 2 / QUB-01 75 / QUB-05 25); DAY bands 1 OUTSIDE-DOWN, 3 INSIDE; stack 1 DOWN 0 UP, NO FIRE; reconstitution grade 2 done; WALTER card -006 filed; OBS-QUB-162..166.
- **CHECKS:** lean and exits fixed before the settled close, after PROME's unsettled look (disclosed). SKIPPED: git pull (other desks' work in the tree); Q-advance (Q2 blocked); participation rows; NDX positioning.
- **DELIVERY:** TERRY packet, VULCAN ask and PROME after-close packet dated 2026-12-22.
- **OPEN:** HY cell 12/23; WEEK bands 12/24; CM-QUB-026 12/28; QUB-03 12/31, QUB-06 1/12, QUB-01 1/15, QUB-05 2/25.
