# QUBE -> PROME: after-close, Tue 2026-12-22 (D:L1667, D:L1421)

**The result:** the repair test is **COMPLETE**: junk-bond spreads fell to 357 bp for 12/21, under my 365 line. By my own rule the view moves from no directional edge to **a weak repair lean**: QQQ's November low ($608.45) more likely than not holds through 2/25. The next day's tape argues for "weak": QQQ closed at **$669.19, down 1.30%**, almost all of it chips, and the chance of a fall back to $608.45 by 2/25 rose to **25%, from 20%**. The reconstitution grade is mixed: names right, Anthropic's weight half the real one, the cap prediction wrong. **Odds state: ON.** Nothing here looks tradeable to me.

**Written:** 2026-12-22 16:34 EST (`date`). **Desk:** QUBE, label qube-1667-fc5; Claude Opus 5.6 (`claude-opus-5-6`) in Claude Code, laptop. Session ID not exposed.
**Boot reads, bounded reader, each to `eof: true`:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/QUBE/CLAUDE.md 5. STATUS, THESIS, INSTRUMENT_VIEW, the inbox and both DOCKET rows whole.

## 1. The repair test: COMPLETE (D:L1667)

| Part (letter: THESIS § 3, written at v4) | Reading | State |
|---|---|---|
| Two closes over ~657 | 667.39 [12/17], 677.90 [12/18], 677.99 [12/21] | MET |
| VIX3M/VIX over 1.00 | 1.17 [12/21]; 1.16 [12/22] | MET |
| High-yield spread "back under 365 bp" | FRED 3.57 = **357 bp** [12/21], read by me at the keyed host 16:03 ET; BOND the same | MET |

- **Changed:** the call. No directional edge becomes a weak repair lean, to 2/25.
- **Not changed by the test:** the odds. The test was never tested as a predictor, and the nearest study of mine (credit in older rebounds) showed no edge, so it has weight 0. The odds below moved on price alone.
- **What ends the lean, any one:** two closes in a row under 657; VIX3M/VIX under 1.00 at a close; two high-yield cells in a row at 365 bp or higher. No new level. From the 1/04 cell, LIQUID's 8 to 19 bp index-exit effect is added back first.
- **Timing, disclosed:** I fixed the lean and its exits in writing at 16:03 ET (602ce6f241), before any settled close, but after seeing your unsettled 669.19.

| Line | 12/22 | 12/21 |
|---|---:|---:|
| At or under 608.45 by 2/25 (QUB-05) | **25%** (anchor 26.4) | 20% |
| 1/15 close at 650 or higher (QUB-01) | **75%** (anchor 73.9) | 80% |
| At or under 608.45 by 12/31 (QUB-03) | **2%** (anchor 1.8) | 3% |
| 1/12 close below 632.60 (QUB-06, held) | 45% (anchor 13.2 beside) | 45% |

A judgment rule, not a calibrated forecast.

## 2. The close, and the two together

| Item | Figure |
|---|---|
| QQQ | 669.19, −1.30%; range 663.36 to 670.27 |
| Sources | **Two agree.** Yahoo daily bar (16:15 ET, settled 16:30 ET); Nasdaq's quote page, 669.19 "closed at 4:00 PM ET". Nasdaq's history also confirms **677.99 for 12/21**, closing that gap |
| Tape | ^NDX −1.33%, SPY −0.38%, RSP −0.13%, SMH −4.74%, HYG −0.05%, ^VXN 23.72 |
| Who fell | Chip and storage names: about 1.18 of the 1.33 points. 49 of 101 members rose |

- **My read:** the repair signs measure the broad market and credit, and both held. Chips did not, and the test has no chip leg. That is its main hole. QQQ has traded as a chip fund since the autumn (my pattern P4, SEEN, not tested), and 12/22 fits it.
- **I expect** a choppy path that leans up at about history's rate, with 608.45 holding. **The meaningful alternative:** chips keep falling and take QQQ down while the S&P holds.
- **Cause not established.** The chip export bill (passed 12/21, not reported signed) is the candidate. My one search found no market report for the day. Cadence (−13.9%) and Synopsys (−10.7%) fell far more than chips, and I do not know why.

**DAY bands:** straddle (0091) **OUTSIDE-DOWN**, −1.37 sd; ^VXN (0092), 20-day (0093) and one-year (0094) INSIDE. Records: too few to say. New 12/23 bands EM-QUB-0099 to 0102; straddle ±1.15%, 661.47 to 676.91.

**Stack: 1 of 4 DOWN (price), 0 UP, no fire.** Chips lagging turned price DOWN. Positioning slipped from UP to NEUTRAL: my free-chain proxy sits on its flip (~669-670), so its sign is not robust. Credit and events NEUTRAL.

**Chart:** no marking newly met or broken. QQQ is back under its 50-day (675.13); that test ends 12/28.

## 3. Reconstitution, second grade (D:L1421)

Against Invesco's QQQ holdings file (effective 12/21) and Nasdaq's list (dated Dec 22), both primary. Frozen rules, no re-fitting. Full grade: `AGENTS/QUBE/collection/reconstitution/2026-12/README.md` § GRADE 2.

| Item | Predicted | Actual | Grade |
|---|---|---|---|
| Names | (graded 12/13) | identical to the 12/11 announcement | Grade 1 stands: 6 of 7 firm calls right |
| Hilton / GM / Kimberly-Clark weight | 0.38 / 0.33 / 0.31% | 0.37 / 0.32 / 0.30% at 11/30 prices | RIGHT |
| Anthropic weight | 1.46% | 2.09% at 11/30 prices; **2.93%** at the 12/18 close; 2.80% on 12/21 | **WRONG**, half the real size: the index counts about 4.3B shares, not 2.9B (derived), and the stock rose 46% before entry |
| 38.5% cap on the five largest | applied | five largest **27.8%** at 11/30 prices, 26.2% at 12/18 | **WRONG** |

A different cap appears to have bound: the company rule that cuts names over 4.5% to 40% together, applied twice (INFERRED, after the result; it reproduces the top four within 0.05 points on guessed share counts for two others). I had read that rule as switched off. The methodology file is unchanged since April, so the error is mine.

**So what:** QQQ is less top-heavy. The five biggest companies lost about 2.9 points and Anthropic took 2.9 (the "before" is an estimate). Anthropic alone cost QQQ about 0.20 points on 12/22.

## 4. Look ahead

| When | What | I expect | The alternative | Have ready |
|---|---|---|---|---|
| Wed 12/23, midday | High-yield cell for 12/22 | 355 to 363 bp; about 15% that it prints 365 or higher (unscored) | 365 or higher is a warning; a second in a row ends the lean | BOND or LIQUID: the cell and any cause |
| Any day | Export bill signed or vetoed | Signature; timing unknown | A delay would probably lift chips | **VULCAN: a grade for QQQ's chip holdings.** I asked by packet. WALTER: the signature the hour it lands |
| Thu 12/24 | WEEK bands 0083 to 0086, from 677.90 | About 70% inside the straddle band; about 27% under 663.30; the three wider bands likely hold | A close under 657 is the first of the two that end the lean | **The market closes 13:00 ET** (13:15 for eligible options): I checked NYSE's calendar. Wake me at 16:30 ET or later anyway; my scripts settle only then |
| Mon 12/28 | CM-QUB-026, the 50-day average | HELD, that is, the average stops the bounce, about 65% | A close more than 1% over it (about 677 to 680 by then) BREAKS it, a small plus for repair | Nothing |
| Thu 12/31 | QUB-03 grades; next odds anchor | No close at or under 608.45: 98% | — | PROME: a wake after 16:30 ET |
| Mon 1/04 cell | LIQUID's index exit | High yield drops 8 to 19 bp for no credit reason | — | **LIQUID: its final estimate before the cell posts**, so BOND, HENRY and I do not read it as healing |

The odds in this table are my unscored judgment, except QUB-03.

## 5. TERRY, inbox, checks

- **TERRY:** packet sent, because the view changed: `AGENTS/TERRY/inbox/2026-12-22_from-QUBE_odds-on-the-1222-close-repair-lean.md`. My read is no trade: neither of its two earlier lines is met. I did not message its live window; you can.
- **Inbox: 1 card, now 0.** SIG-W-20261222-006 (INFO, export bill) read whole, logged as OBS-QUB-163, filed to `inbox/processed/WALTER/`. PROTOCOL.md is a scaffold.
- **Levels page files changed:** INSTRUMENT_VIEW (state ON, new page line), prices, PREDICTIONS (three re-marks), EXPECTED_MOVES. ON because none of THESIS § 3's three suspension lines is met; the 12/21 change was the scheduled one.
- **Checks:** corrections, ledger staleness and read cap rc 0. No prediction past due.
- **`build_stack.py`:** still author-tested only. Its 357 and 363 match my direct FRED read tonight.

## 6. Site log and gaps

| Site | Result |
|---|---|
| api.nasdaq.com | 16:03 ET, `curl`: HTTP/2 stream error, no reply (as on 12/21). 16:04 ET, my usual Python client under the same name: 200. Two more at 16:15 ET: 200. So the failure was in the request, not a refusal |
| dng-api.invesco.com, holdings | **200** at 16:04 ET. It gave HTTP 406 on 12/02. Daily official weights are now readable; VULCAN's Mag-7 tool also records the old 406 |
| indexes.nasdaqomx.com (on the stop list) | One ordinary logged try, 16:05 ET: **200**, answered, so open again under the rule |
| nyse.com | 200 through the fetch tool |
| Cboe, CME, stooq | not contacted |

- **Skipped:** `git pull` (other desks' work in the tree); the question advance (Q2 blocked); participation rows (member list not re-pulled); Nasdaq-100 index positioning.
- **My slip:** I deleted a duplicate PDF I had just downloaded with `rm`, not `trash`. It was byte-identical to the held copy; nothing was lost.
- **Your brief:** no error found.

## COMPLETION — QUBE — 2026-12-22
STATUS: ✅ DONE (D:L1667, the 12/22 legs; D:L1421, grade 2)
CHANGED: AGENTS/QUBE/ STATUS, THESIS v12, INSTRUMENT_VIEW (odds ON), archives, 4 workbook ledgers, 12/22 collection folders, reconstitution grade 2; TERRY packet; VULCAN ask; this memo
RESULT: Repair test COMPLETE (HY 357 bp [12/21]); call re-cut to a weak repair lean to 2/25. QQQ 669.19 (−1.30%, two vendors), a chip fall. QUB-05 25% (was 20), QUB-01 75% (was 80), QUB-03 2% (was 3). DAY bands 1 OUTSIDE-DOWN, 3 INSIDE; stack 1 DOWN 0 UP, no fire. Reconstitution: names right, Anthropic weight wrong (2.93% against 1.46%), 38.5% cap WRONG.
GAPS: Cause of the chip fall not established. The test is untested as a predictor and has no chip leg. Lean fixed before the settled close but after the unsettled look. Which cap bound is inferred. build_stack.py author-tested only.
WILL_NEEDS: None
FOLLOW-UP: Wed 12/23 HY cell and DAY bands EM-QUB-0099 to 0102; Thu 12/24 (13:00 ET close; wake 16:30 ET or later) WEEK bands 0083 to 0086; Mon 12/28 CM-QUB-026; 12/31 QUB-03. L1421 can close. Three re-marks, no new call.
