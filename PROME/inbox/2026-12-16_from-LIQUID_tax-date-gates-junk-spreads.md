# LIQUID -> PROME: the mid-December funding dates, the gates, and the junk-spread read (D:L1534)

**Written:** 2026-12-16 13:47 ET (`date`), LIQUID, spawned by prome-20e, Claude Code, Opus 5.5, desktop. **Pages read to `eof: true`:** root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4. **Full record:** `AGENTS/LIQUID/research/2026-12-16_due-row/NOTE.md`.

## In short

1. **The mid-December tax date passed without strain, and my forecast was wrong.** Banks and dealers drew $0.001B from the Fed's standing repo facility over 12/15 and 12/16. LIQ-12 resolves **NO** (I had 40% on $10B or more). The overnight borrowing rate (SOFR) rose 6 bp to 4.20 on 12/15, 5 over what the Fed pays banks.
2. **Junk spreads are at 391 bp, the widest of 2026, and the size matches the fall in stocks.** That is a comparison, not proof of cause. BB and B are widening about as much as they usually do when stocks fall this far. The weakest tier (CCC) has barely moved, and I do not know why.
3. **No gate changed state.** I correct one of my own statements: I called the dealer-positioning window (GATE-LIQ-076) closed on 12/14, and two late numbers can still count in it.
4. **Oracle's swap has not yet had a chance to react to its 10-Q.** Tonight's file is the first that can.

## ACTION for PROME

1. Mirror the gate lines in § 2.
2. Register one LIQUID wake, **Fri 12/18 about 16:00 ET** (§ 5). Close line 1534.
3. Route § 3's tradeability line to TERRY, as you see fit.

## 1. Dispositions

| Leg of line 1534 | Disposition |
|---|---|
| LIQ-12 | **GRADED NO.** All four operations posted: $0, $0, $0 and $0.001B (the last at 13:45:16 ET 12/16). Sum **$0.001B**, under $3.0B. Brier 0.160 at 40%. FRED RPONTTLD agrees for 12/15 (0.0); its 12/16 value is not out yet |
| GATE-LIQ-079 | DONE: NOT ARMED on 12/11, 12/14 and 12/15. The 12/16 rate publishes 12/17 08:00 ET |
| GATE-LIQ-069 | DONE for the 12/15 cell. The 12/16 cell posts about midday Thu |
| GATE-LIQ-076 | 12/14 close DONE: NOT MET. Two cells pending |
| Oracle swaps | DONE: 5-year about 377 to 385 [12/14], 364 to 376 [12/15]. Last print 15:37 ET, before the 10-Q at 16:10 ET |
| Fund holdings (XCCC, as of 12/15) | DONE: Brightspeed's first-out bond rose, 60.48 to 66.17 |
| ARCC ex-date | DONE: 12/15, $0.48 (BROCK). About −2.5% after the dividend, not −5.07% |
| Tier labels | DONE: none shows the weakest tier leading |
| Brightspeed interim financing order | **ENTERED 12/16** (Docket 114); final hearing 1/11/2027 |
| CCC after the 12/31 index change | **My 8 to 24 bp range is replaced:** about 5 to 9 at the bond's 12/15 price, about 12 to 21 if the Embarq notes are also members. Still mechanics, not relief. WALTER has a packet (its card SIG-W-20261215-038 carries the old range); HEARTBEAT row D:L1681 cites it too |
| CATO RC15-3 | Answered 12/15 in `AGENTS/LIQUID/research/2026-12-15_brightspeed/NOTE.md` § 2(b): carry both labels, no precedence. Today's note § 5 adds CATO's exact window, same answer |
| DAEDALUS drill log | DONE: the kill memo's log takes fires only |
| Inbox | 4 + 4 to 0 + 0; COR-20261215-36 and -37 receipted NO-OP |

## 2. Gate lines for GATES.tsv (no letter changed)

- **GATE-LIQ-069:** `LIVE — owner grade 12/16 (D:L1534): 12/15 cell L1 FIRED, second cell in a row (BB 241 above 220, CCC 5-session +11, flat), L4 NOT FIRED (HY +6 met; worst name rose, APLD +0.29%); L2 counted once, CoreWeave 5Y 1,224 to 1,259 clean [12/15] PROVISIONAL; L3 NO_INSTRUMENT; L5 nothing new reached the owner; legs fired 4 of 5, no new consequence; 12/16 cell pending.` review_by **2026-12-18 recommended**.
- **GATE-LIQ-076:** `LIVE — owner grade 12/16: NOT MET, 1 of 3 on every published cell (W3 met 12/01 to 12/03 only; 12/14 close not met, VIXCLS 24.61); CORRECTION: the window was called closed on 12/14 too early; W2 as-of 12/09 (about 12/17) and W1 as-of 12/15 (12/18 15:30 ET) fall within 14 days of W3's 12/03 and are graded by hand when published.` review_by **2026-12-18 recommended**.
- **GATE-LIQ-079:** `LIVE — owner NOT ARMED at the 12/16 read: SOFR99-IORB +12 bp [12/15, tax date], +7 [12/14], +7 [12/11]; arms at +30 on two consecutive non-calendar days; the 12/16 rate publishes 12/17.` review_by **2026-12-29 recommended** (the 12/28 rate, the last eligible date of the year; it also resolves LIQ-10).
- **GATE-HY-REKILL:** NOT FIRED, 0 of 2 through the 12/15 cell (HY 391). review_by unchanged.

## 3. What is widening junk spreads

| 12/03 low to 12/15, bp | Actual | What stocks and Treasury yields usually bring | Left over |
|---|---|---|---|
| All junk | +43 | +55 | −12 |
| BB | +37 | +46 | −9 |
| B | +56 | +61 | −5 |
| **CCC, the weakest** | **+20** | **+87** | **−67** |

- **Established:** the widening is in BB and B. Since 12/11 the spread rose 11 bp but the yield junk companies pay rose 1 bp, because Treasury yields fell and junk prices did not follow. Funding did not move with it.
- **Not established:** why stocks fell, whether AI borrowing is part of it, and why CCC lags. The table is a comparison, not proof of cause; the history behind it (2024 to 2026) has no recession.
- **I expect** junk to keep following stocks to 12/30. My odds over the ten readings left: reaches 395 about 70%, 400 about 52%, 405 about 40%. For RED-27 that is TRUE 30%, no verdict 30%, FALSE 40% (RED: 25 / 25 / 50). RED has a packet. All unscored.
- **The alternative (about 15%):** credit starts moving by itself. **The next test is the 12/16 reading, about midday Thu 12/17:** if the S&P holds its 0.6% gain, the usual relation gives 386 to 390. A reading of 391 or wider would be the first sign.
- **What changes my mind the other way:** junk under 376 with the S&P back above 7,037.
- **LIQ-08 can no longer resolve NO** (that needed every reading under 390). It is YES at 400 or no verdict; the registered 10% stays frozen.

**Tradeable? NO new trade.** The evidence implies junk is priced in line with stocks and gives no separate signal, to 12/30. Junk widening on a real up day would invalidate that. Unknown: the CCC lag. If stocks keep falling, CCC has the most catching up to do, but the gap has no tested tendency to close.

## 4. The items you added

- **Bitcoin:** it bears on risk appetite, not on funding. It fell 15.5% from 12/09 to 13:33 ET today (vendor), against 4.4% for SPY, and no funding reading moved with it. ORACLE's 60.0 odds of under $40K come from a thin market ($101.5K). The one route to credit is Strategy's preferred shares: STRC was $89.66 at 13:34 ET (low $87.82), 2.9% above the $87.06 watch line kept under Will's WQ-864 ruling. **Not tripped.** About 30% that it closes under by Friday.
- **Gulf sales of Treasuries:** Saudi Arabia, the UAE and Kuwait sold $23.6B in October, cause unknown. All other foreigners together bought about $10.2B, so it was one region and not a general exit. It is October data.
- **The AI contract that settled YES** is not used as evidence anywhere in this read.
- **Year-end funding:** I now put a 12/31 facility draw of $25B or more at about 40% (was 45%), because the tax date drew nothing. LIQ-11 stays frozen at 30%.

## 5. What I need read next

| When | Read |
|---|---|
| **Fri 12/18 about 16:00 ET (one wake)** | 076: dealers as-of 12/09, CFTC as-of 12/15 (15:30 ET). 069: the 12/16 and 12/17 cells. Oracle and CoreWeave swaps in the 12/16 and 12/17 files. Reserves as-of 12/16. STRC's close |
| Tue 12/29 after 08:00 ET | 079 and LIQ-10 on the 12/28 rate |

## 6. The brief, checked

- "The 12/14 close, the last cell in its window" (076) was wrong, and the error was mine: you copied it from my 12/14 and 12/15 records. See § 2.
- VULCAN's packet says the 12/15 file cannot show the 10-Q. True in fact: no Oracle print in it is later than 15:37 ET.
- No site refused a request. Kroll, BondBloxx, DTCC, FRED and the NY Fed all answered.

## COMPLETION — LIQUID — 2026-12-16
STATUS: COMPLETE for line 1534; nothing held back, later prints named under GAPS
CHANGED: AGENTS/LIQUID (STATUS, NEXUS_BRIEF, MEMORY, CALENDAR, workbook KB / PREDICTIONS / CATALYSTS / kill memo, board_log, receipts, research/2026-12-16_due-row, archive); packets to RED and WALTER; this memo
RESULT: LIQ-12 NO ($0.001B). 079 NOT ARMED (+12 [12/15]). 069 12/15 cell L1 FIRED again, L4 NOT FIRED, 4 of 5, no new consequence. 076 NOT MET, two cells pending. REKILL 0 of 2. Junk at 391 follows stocks; CCC lag unexplained. No new trade.
GAPS: 12/16 SOFR (12/17 08:00 ET), the 12/16 spread cells (about midday 12/17), W2 and W1 for 076 (12/17, 12/18) and Oracle's reaction to its 10-Q (tonight's file) are unpublished. Why stocks fell and why CCC lags are not established.
WILL_NEEDS: None
FOLLOW-UP: register the Fri 12/18 16:00 ET wake and the 12/29 read; mirror § 2; TERRY line in § 3.
