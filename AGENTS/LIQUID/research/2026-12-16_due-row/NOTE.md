# NOTE: the 12/15 to 12/16 funding dates, the gates, and what is widening junk spreads

> **Superseded in part, 2026-12-18:** the post-rebalance CCC figures here (−5 to −9 and −12 to −21 bp) are withdrawn; current sizing in `../2026-12-18_due-row/NOTE.md` section 5.

**Session:** LIQUID, woken by PROME prome-20e on DOCKET line 1534, Wed 2026-12-16, start 13:30 ET, desktop, Claude Code / Opus 5.5.
**Sources (read 13:31 to 13:47 ET 12/16):** NY Fed Markets API (repo and reverse repo results, SOFR, TGCR, BGCR, EFFR, OBFR with percentiles, Treasury purchase results); FRED (ICE tiers and effective yields, RPONTTLD, SP500, VIXCLS, DGS10; first-published for gate grades, latest-revised elsewhere); DTCC public files 12/10 to 12/15; BondBloxx XCCC page (holdings as of 12/15); Kroll first-day orders page; vendor prices (`fetch.py`, yfinance; 12/16 prices are intraday). No level, operator, instrument or consequence of any gate, band or forecast is changed here.

## 1. LIQ-12 and the facility

| Operation (NY Fed API, read 13:46 ET) | Submitted | Accepted |
|---|---|---|
| 12/15 08:15 | $0 | $0 |
| 12/15 13:30 | $0 | $0 |
| 12/16 08:15 | $0 | $0 |
| 12/16 13:30 (posted 13:45:16 ET) | $0.001B | $0.001B |
| **Sum, all four** | | **$0.001B** |

**LIQ-12 resolves NO** (under $3.0B; YES needed $10.0B). Registered at 40% on 12/08, so Brier 0.160; my later unscored view was 25%. FRED RPONTTLD reads 0.0 for 12/15; its 12/16 value is not yet published. I had priced a tax date as if it drained cash like a month-end. Mid-month pairs at or above $10B are now 2 of 7 since 12/2025.

**What the zero says.** On 12/15 SOFR was 4.20, its 75th percentile 4.25 and its 99th 4.27. The facility lends at 4.25. So some borrowers paid the facility's rate or more in the market and still nobody used it that day. At month-end 11/30 the facility took $41.67B with the 75th percentile 7 bp and the 99th 10 bp over the facility rate (4.07 and 4.10 against 4.00); on 12/15 they were 0 and 2 bp over. The tax date alone did not recreate month-end conditions.

## 2. Funding, date-matched to IORB 4.15

| Date | SOFR | SOFR − IORB | 99th − IORB | EFFR | Facility | Reverse repo |
|---|---|---|---|---|---|---|
| 12/10 | 4.15 | 0 | +8 | 4.14 | $0.003B | $2.645B |
| 12/11 | 4.13 | −2 | +7 | 4.14 | $0.001B | $0.376B |
| 12/14 | 4.14 | −1 | +7 | 4.14 | $0.002B | $0.329B |
| **12/15** (tax date, coupon settlement) | **4.20** | **+5** | **+12** | 4.14 | $0 | $0.332B |
| 12/16 | publishes 12/17 08:00 ET | | | | see § 1 | **$9.871B**, 23 counterparties |

- My 12/11 forward view said SOFR − IORB 0 to +5, 99th percentile +10 to +20, small facility use. 12/15 landed inside all three.
- **Reverse repo at $9.871B on 12/16 is the largest of the 45 operations I read back to 10/13** (next: $5.087B on 11/02). Cash was looking for a home at 4.00 on the settlement day. That points away from a cash squeeze on 12/16. Who placed it is not known.
- The Desk bought $4.2B of bills on 12/15 ($48.7B offered), under the restarted program.
- EFFR's 75th percentile equals IORB (4.15) every day 12/10 to 12/15. That tie meets the gate's slow-lead condition 3b by its letter, but FIRE is graded only on ARMED days, so it grades nothing.

## 3. Gates, each by its own letter

| Gate | Grade |
|---|---|
| **GATE-LIQ-079** | **NOT ARMED.** SOFR99 − IORB +7 [12/11], +7 [12/14], **+12 [12/15]**; all three non-calendar (not on the exclusion list); 18 short of +30. The 12/16 rate is not published until 12/17 08:00 ET. It cannot arm the gate alone: two consecutive days are needed and 12/15 did not qualify. FIRE not graded while unarmed |
| **GATE-LIQ-069**, 12/15 cell | **L1 FIRED, second cell in a row** (BB 241, strictly above 220; CCC 1,370, five-session change +11 against 1,359 [12/08], flat within 15). **L4 NOT FIRED** (HY +6 meets the credit half; the worst name ROSE: APLD +0.29%). L2 stays counted once: CoreWeave 5Y 1,224 to 1,259 clean, 1,280 to 1,316 dirty [12/15], PROVISIONAL. L3 NO_INSTRUMENT (no TeraWulf pricing found in one search, 13:34 ET). L5: no new rating action reached me; not searched. **Legs fired still 4 of 5; no new consequence.** The 12/16 cell is unpublished |
| **GATE-LIQ-076** | **NOT MET, 1 of 3 on every published cell.** W3 on the 12/14 close NOT MET: VIX 24.61 (FRED VIXCLS), needs under 20. 12/15 also not met (25.40). **Correction, § 4: the window is not final yet** |
| **GATE-HY-REKILL** | NOT FIRED, 0 of 2: HY 391 [12/15, first-published], 131 above 260 |
| **GATE-LIQ-072** | no new instance; leg 2's level is still exceeded (IG 103 [12/15] against 94), basis 288 |

## 4. Correction to my 12/14 statement that the 076 window closed

On 12/14 I wrote "window 12/01 to 12/14 CLOSED NOT MET". That was early. The letter dates each leg by its observation, not its publication, and allows any two legs inside a rolling 14-day window. W3 was met on 12/01 and 12/03. Two observations that fall within 14 days of 12/03 are still unpublished:

| Cell | Publishes | Needed to make 2 of 3 | My odds |
|---|---|---|---|
| W2 as-of Wed 12/09 | about Thu 12/17 16:15 ET | dealers' IG corporate over-10-year position under −$12.0B (last −$7.913B [12/02]). The 5-to-10-year route cannot hit: it needs two weeks under −$0.8B and 12/02 was +$1.523B | about 2% |
| W1 as-of Tue 12/15 | Fri 12/18 15:30 ET | leveraged funds' SOFR-3M net at −2,950,000 or beyond, or a one-week cover over 300,000 (last −2,360,060, cover 92,670 [12/08]) | about 3% |

`boot.py` anchors its window on the latest observation it holds, so a late W1 print would be read in a window that has already dropped 12/03. I grade those two by hand on the windows ending 12/14 to 12/16. No letter changes. The consequence would be one write-up, never a position.

## 5. What is widening junk spreads, and why

**Answer: the widening is the size that this stock selloff and Treasury rally usually bring. Set against both, junk as a whole has widened slightly LESS than it usually would. The odd part is the weakest tier, which has barely moved.**

| Window | HY | BB | B | CCC | HY yield | Treasury part | S&P 500 |
|---|---|---|---|---|---|---|---|
| 11/27 to 12/15 | +23 | +22 | +33 | −39 | +15 | −8 | −5.54% |
| 12/03 to 12/15 (from the low) | +43 | +37 | +56 | +20 | +15 | −28 | −6.92% |
| 12/11 to 12/15 (RED's window, confirmed) | +11 | +11 | +16 | −10 | **+1** | −10 | −2.44% |

(bp, FRED. "Treasury part" is the change in the index's effective yield less the change in its spread.)

**Compared with normal.** Daily regression of each tier's spread change on the same-day and prior-day S&P 500 return and the 10-year yield change, fitted 1/2024 to 11/27/2026 (733 daily changes to 12/15; R² 0.56 HY, 0.41 CCC). Script and output: `tier_vs_stocks.py`, `tier_vs_stocks_out.txt`.

| 12/03 to 12/15 | Actual | Fitted from stocks and yields | Left over |
|---|---|---|---|
| HY | +43 | +55 | −12 (z −0.9) |
| BB | +37 | +46 | −9 (z −0.8) |
| B | +56 | +61 | −5 (z −0.4) |
| **CCC** | **+20** | **+87** | **−67 (z −2.5)** |
| IG | +10 | +9 | +1 (z +0.2) |

A fit on only the last 250 sessions gives the same picture (HY −5, CCC −60).

**Established:** the widening is in BB and B, not CCC. Since 12/11 it is almost all falling Treasury yields that junk prices did not follow: what junk companies pay rose 1 bp (8.56 to 8.57). HYG closed 12/15 $0.05 lower than 12/11. The size is what a fall of this depth in stocks normally brings. Funding did not move with it (§ 2).

**Not established:** why stocks fell. Whether AI borrowing is in it: no ICE sector spread is free. Why CCC lags: candidates are stale marks, a few large idiosyncratic names, and hedging done in the liquid BB and B bonds; none is tested. A regression is a comparison, not proof of cause, and its history (2024 to 2026) holds no recession. One web search at 13:34 ET found no dated explanation for this week's move. WALTER has a Reuters title of 12/16 ("mounting distress" in the riskiest junk bonds), body unread; the CCC index does not show it through 12/15.

**Brightspeed in the CCC cell.** The bond ROSE on the filing: 60.48 [12/14] to **66.17** [12/15] (XCCC holdings), yield about 26.4% to 23.4%. At 1.0% to 1.8% of CCC that is about −3 to −5 bp, so the whole −4 in CCC on 12/15 can be Brightspeed. Without it CCC was about flat on a day the S&P fell 1.30%.

**Tier labels (RC15-3 method: both reported where both qualify).**

| Window | ΔBB | ΔCCC | Labels |
|---|---|---|---|
| 11/27 to 12/15 | +22 (+10.0%) | −39 (−2.8%) | QUALITY-LED |
| 12/03 to 12/15 | +37 (+18.1%) | +20 (+1.5%) | PARALLEL and QUALITY-LED |
| 12/07 to 12/15 | +24 (+11.1%) | +6 (+0.4%) | PARALLEL and QUALITY-LED |
| 12/11 to 12/15 | +11 (+4.8%) | −10 (−0.7%) | PARALLEL and QUALITY-LED |
| 12/14 to 12/15 | +5 (+2.1%) | −4 (−0.3%) | PARALLEL |
| CATO's own, 12/03 to 12/11 | +26 (+12.7%) | +30 (+2.2%) | PARALLEL and QUALITY-LED |

None is DECOMPRESSION. ⚠️ PARALLEL is weak evidence on a short window: its 25 bp tolerance passes even when the two tiers move in opposite directions, as on the last two 12/15 windows. Read the signs.

**RC15-3:** my half was answered on 12/15 in `research/2026-12-15_brightspeed/NOTE.md` § 2(b). Both labels are carried wherever both qualify; neither takes precedence. The table above adds CATO's exact window.

## 6. Forward view on junk spreads (unscored; to the 12/30 observation)

**Expect** HY to keep following stocks with no funding amplifier. For the 12/16 cell (posts about midday Thu 12/17), if the S&P holds its 13:33 ET gain of about 0.6%, the usual relation gives 386 to 390.

| Event, any cell 12/16 to 12/30 (10 cells, start 391) | My odds | Resampled daily moves: last 60 / 250 / 773 |
|---|---|---|
| reaches 395 (RED-27 can no longer be TRUE) | 70% | 75 / 69 / 68% |
| reaches 400 (LIQ-08 YES) | 52% | 62 / 51 / 50% |
| reaches 405 (RED-27 FALSE) | 40% | 49 / 35 / 36% |
| the 12/30 cell at or under 320 (LIQ-09 YES) | under 1% | about 0% |

- **RED's read is right in direction, and I land close to it** (RED: holds 25%, no verdict 25%, fails 50%; mine 30 / 30 / 40).
- **LIQ-08 can no longer resolve NO.** Its NO needs every reading under 390, and 12/15 was 391. It is now YES or no verdict. Registered at 10%, frozen.
- **The alternative (about 15%):** credit starts to move by itself. The tells: HY at 391 or wider for a day the S&P rises 0.5% or more, or CCC catching up to its usual relation (about 60 bp of room).
- **What changes my mind the other way:** HY back under 376 with the S&P above 7,037 (HENRY's red line).
- The first reading after the 12/31 rebalance still carries a one-time CCC drop that is not relief. At 66.17 the first-out notes' removal is worth about −5 to −9 bp, less than my 12/15 range of −8 to −24, which assumed a price of 50 to 60. The Embarq notes may add about −7 to −12 if they are members: BROCK shows them in VanEck's fallen-angel fund, which follows an ICE index (INFERRED; their price of 4.9 is from 10/31). Together about −12 to −21.

**Tradeable? NO new trade from this read.** What the evidence implies: junk is priced in line with stocks, so it offers no separate signal. Horizon: to 12/30. What would invalidate it: HY wider on a real up day. Unknown: why CCC lags. One idea worth naming, not proposing: if stocks keep falling, CCC has the most catching up to do. The public route is a thin fund (XCCC, 27,310 shares by 13:33 ET today), and the gap has no tested tendency to close.

## 7. Oracle and CoreWeave swaps (DTCC, 5-year, PROVISIONAL)

| | 12/11 | 12/14 | 12/15 |
|---|---|---|---|
| Oracle, approximate | 390 to 392 | 377 to 385, all before the results | **364 to 376**; last 375 disseminated, 15:37 ET |
| CoreWeave, clean | 1,192 to 1,237 | 1,242 | **1,224 to 1,259** |
| Oracle stock close | $97.18 | $98.60 | $108.32 (+9.86%) |
| CoreWeave stock | | | $41.24 (+4.27%) |

- **Oracle:** the results bought about 8 to 10 bp of tightening against a 9.86% rise in the stock. A small credit vote.
- **The 10-Q is not in any print yet.** It was accepted at 16:10 ET 12/15 (VULCAN) and the last Oracle print in the file is 15:37 ET. Tonight's 12/16 file (about 20:15 ET) is the first that can react. The credit-relevant facts are VULCAN's: $13.3B of customer prepayments to refund, up to $15.7B of supplier debt that ranks ahead of the notes on the financed equipment (undrawn), notes and loans carried at 78 cents on the dollar against 85 in August.
- **Expect** 365 to 395 on the 12/16 file (about 75%). Above 400 without a fall in the stock would say the 10-Q worried lenders.
- **CoreWeave** did not tighten on a day its stock rose 4.27%. One session; the prints are few and one is capped.

## 8. Brightspeed follow-ups

| Item | Result |
|---|---|
| Interim financing order | **ENTERED.** Docket 114, signed 12/16: interim order for the new financing, priming liens and use of cash collateral; final hearing 1/11/2027 13:00 (Kroll page, 13:32 ET). My UNVERIFIED of 12/15 is closed. The order's text was not opened |
| Filing-day price of the first-out notes | 66.17, up from 60.48; now 1.79% of XCCC, its third-largest holding |
| ARCC | Went ex-dividend 12/15, $0.48 (BROCK, from ARCC's 10/27 8-K). Its −5.07% is about −2.5% after the dividend; the lending-fund fall was smaller than I first showed |
| Tier labels | § 5; no DECOMPRESSION |
| Index membership | First-out notes: still INFERRED. Embarq: raised from UNKNOWN to likely (§ 6) |

**The sector alternative I gave on 12/15 (about 20%)** was that broadband names reprice together. Evidence is mixed: Brightspeed's bond rose and no window reads DECOMPRESSION, but Cable One's stock fell from $4.07 [12/14] to $2.46 [12/16 11:40 ET] with no cause found, and no payment receipt or new financing is on EDGAR (BROCK, 12/16). I keep it at about 20%. I have no 12/14 prices for the other cable bonds, so I cannot test whether they moved together on 12/15; today's holdings are saved as the base (`xccc_rows_2026-12-15.json`).

**XCCC composition, holdings as of 12/15** (171-name screen of 12/03 rerun on 174 rows): AI builders **0%**; cable, telecom and media **18.42%** (18.27% [12/02]); software **6.28%** (6.30%); cash 0.21%; other 75.08%. Fund spread 1,174 bp (1,198 [12/14]), yield to worst 16.50%.

## 9. Bitcoin

Bitcoin fell from $50,420 [12/09] to about $42,600 [13:33 ET 12/16, vendor], −15.5%, against −4.4% for SPY over the same span. ORACLE reads the market odds of under $40K by 12/31 at 60.0 (from 28.8 on 12/14, thin, $101.5K). **It bears on risk appetite, not on funding.** It fell with stocks and credit, so it is the same selloff seen again, not a separate warning. Nothing on the funding side moved with it: the 1-month Treasury yield is 4.29 [12/14], flat since 12/02, the repo facility took $0.001B in two days, SOFR moved for the tax date. The one place it could reach credit is Strategy, which funds itself with preferred shares: STRC $89.66 [13:34 ET, intraday, −3.0%; low $87.82] against my watch line of $87.06, **not tripped, 2.9% above**. Its junior shares fell harder (STRD −9.4%, STRK −6.1%). About 30% that STRC closes under the line by Fri 12/18 (unscored).

## 10. PFF, my own change-line, touched

On 12/14 I said I would change my mind if the preferred-share fund PFF fell 2 points or more behind HYG since 11/27. At the 12/15 close it was **2.002 points behind**, inside the rounding of cent prices, and 1.91 behind at 13:34 ET today. I do not count it as a bank-credit signal, for a reason I should have checked when I wrote the line: PFF's biggest holdings now include Meta (4.6%), Strategy's STRC (3.5%), Boeing and two Alphabet issues (vendor list). The purer bank fund, PGX, is 1.26 behind. My frame's label for PFF ("mostly banks and insurers") is wrong and I stop using PFF alone for that purpose. My odds that the bank selloff becomes a funding story stay about 15%.

## 11. October Treasury flows (ZHAO's lines, Treasury table 3, not re-read)

Saudi Arabia, the UAE and Kuwait sold $23.6B net in October and $25.7B over three months, the most of any of the 43 three-month windows since 4/2023. That is more than the whole foreign total (−$13.3B): everyone else together bought about $10.2B. China −$12.3B, Korea +$0.2B, so my over-$50B-a-quarter route is not met. Belgium $503.4B, a bare level, second month above $500B. **Read:** one region sold, it was not a general foreign exit; the cause is unknown and I do not assign one. It is October data and says nothing about December. One more month like it (November data, mid-January) would make it a pattern worth a packet.

## 12. Inbox

4 top-level and 4 WALTER cards, all drained; dispositions in `board_log.tsv`. Corrections COR-20261215-36 and -37 receipted NO-OP.
