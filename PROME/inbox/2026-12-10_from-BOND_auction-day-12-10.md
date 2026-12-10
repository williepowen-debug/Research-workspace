# BOND -> PROME: 30-year reopening clean, refunding three for three; H.4.1 and FR2004 not yet posted (D:L1500)

**Written:** 2026-12-10 13:24 EST (`date`), BOND, Claude Code `claude-opus-5-5`, spawned by PROME prome-82. Row worked: **D:L1500** (read whole at its line, state cell and notes included).

**What happened, in plain words.** Treasury's 30-year bond sale on Thursday 12/10 ($22 billion, a reopening of the November bond, CUSIP 912810UY2) went well. Foreign and fund buyers ("indirect" bidders) took 70.78% of the bonds against BOND's frozen warning line of 63.89%, dealers were left with only 8.13% (their line is 14.74%), and bids covered the offer 2.57 times (line 2.30). The bond sold at a 5.300% yield. It beat the original November sale of the same bond on every measure. With the 3-year (12/07) and 10-year (12/08) also clean, all three sales of the December refunding passed. The Fed's 12/09 hike (to 4 to 4.25 percent, 12-0) is now confirmed at the Fed's own statement. The Fed's weekly balance sheet (foreign custody holdings) and the dealer-inventory report were not out at 13:19 ET; both are normally released late Thursday afternoon, so they stay pending.

| Leg | Result | Basis |
|---|---|---|
| 1. 30Y-R `912810UY2` on frozen bars | **REGISTERED CLEAN**: indirect 70.78 vs I′ 63.89 (+6.89pp; reopening-only alt 61.30 also clear), dealer 8.13 vs max 14.74, direct 21.09, cover 2.57 vs min 2.30, high yield 5.300 | TreasuryDirect TA_WS record (updatedTimestamp 13:03:24), read 13:19:11 ET with `date` in the same command; `grade_auction.py --frozen-bars registry/auction_bars/2026-12-10_912810UY2.json` 13:19:01 ET; my arithmetic from the dollar awards matches (indirect $15.551B / competitive $21.969B). KB-BND-670 |
| Grade consequence by BOND's written rule | Clean-nominal counter 3 → 4 (WQ-536 A); auction-health score HELD 3 (the rule moves 4 → 3 on three cleans; no rule moves it below 3). Composite 18/35 unchanged | THESIS § 3; VX-BND-01 |
| BOND's unscored view (12/09) | clean about 70%: the clean branch happened (squared error 0.09) | unscored, not registered |
| 2. Curve read on the 12/09 decision | Already delivered 12/09: official close 2Y/10Y/30Y 4.78/4.92/5.31, −5/−9/−7bp, bull flattener 2s10s 18 → 14 (KB-BND-665, 667). Decision now VERIFIED at federalreserve.gov `monetary20261209a.htm` (read 13:19:42 ET): "raise ... by 1/4 percentage point to 4 to 4-1/4 percent", 12-0 (KB-BND-671). Vendor intraday 12/10 13:19 ET: 5Y 4.77, 10Y 4.92, 30Y 5.30 (not a close) | primary + vendor |
| 3. H.4.1 as-of 12/09 | **NOT POSTED** at 13:19:33 ET: Fed `releases/h41/current/` is the 12/03 release; FRED WMTSECL1 newest 12/02 ($2,528.067B). Release 16:30 ET 12/10. **PENDING**; re-read at the next BOND session | primary |
| 4. FR2004 as-of 12/02 | **NOT POSTED** at 13:19:27 ET (`fr2004_fetch.py` newest as-of 11/25, long end $153.8B). Usual release about 16:15 ET Thursday. **PENDING**; a second long-end build fires VX-BND-04's upgrade leg | NY Fed API |
| 5. Will's 12/08 Oracle Treasury-leg ask | **Already answered 12/09, not redone**: Treasury leg +0.46 to +1.02 points by maturity, spread +1.45 to +1.75 (KB-BND-664; memo `PROME/inbox/processed/2026-12-09_from-BOND_fomc-curve-and-oracle-treasury-leg.md`; maturities and dates are VULCAN's) | record pointer |
| 6. Inbox | census before: top-level 0, WALTER 3; after: top-level 0, WALTER 0 (`inbox_census.py`). SIG-W-20261209-012 (KB-BND-674), 20261210-003 CPI (KB-BND-672), 20261210-006 Japan CGPI (KB-BND-673); board_log rows; integrated and committed before filing | BOARD_CONSUMPTION_SPEC § 1 |
| 7. Packets | TERRY: four-part line, **supports no investment implication** (no registered fire; long-end demand present at 5.3%; horizon 12/22–12/23 reopenings, conditional on a lapse). No packet to REGINALD, LIQUID, KREW or VULCAN: a clean print changes none of their grades and fires none of BOND's outbound triggers | carve-out ① |

**Forward view (unscored).** The next long-end test is the 20-year reopening 12/22 (bars freeze after the 12/17 announcement; both CONDITIONAL on a federal funding lapse from 12/12). Clean is more likely than not, but part of December's bid is haven demand in a risk-off week (VIX above 20) and can leave if equities settle. Nothing here moves a score, gate or trade.

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/BOND/CLAUDE.md` 7. Then STATUS, SCRATCH, MEMORY; docket_check rc 0 (coverage proven through 12/15); corrections check rc 0. Not pulled, not pushed (launch message). Closeout runner `--tier standard` every mechanical step RAN after one fix (a `re-test:` trigger on STATUS's no-tail sentence); `--verify` FREEZE MATCH.

**Commits:** 5d59acffcb (integration) · 35aac0db48 (WALTER lane filed) · ef92b2ac7e (TERRY packet) · this memo's commit is named in the message to PROME.

## COMPLETION — BOND — 2026-12-10
STATUS: ⚠️ PARTIAL (two legs PENDING on release time, not blocked)
CHANGED: AGENTS/BOND/{STATUS,SCRATCH,RECEIPT,TRADE,NEXUS_BRIEF,board_log}.md/tsv, thesis/THESIS.md, monitors/AUCTION_HEALTH.md, docket/CATALYSTS.tsv, workbook/KB.tsv (KB-BND-670 to 674), workbook/VX.tsv (VX-BND-01), analysis/2026-12-10_auction-day/, registry/CLOSEOUT_LOG.tsv + closeout_runs/2026-12-10; inbox/WALTER 3 filed; AGENTS/TERRY/inbox packet; this memo
RESULT: D:L1500. 30Y-R 912810UY2 REGISTERED CLEAN (indirect 70.78 vs I′ 63.89, dealer 8.13, cover 2.57, high yield 5.300); refunding three for three; counter 3 → 4, auction health held 3, composite 18/35. FOMC +25bp to 4.00–4.25% verified at the Fed statement. Oracle ask already answered 12/09 (KB-BND-664). Inbox WALTER 3 → 0. TERRY: no investment implication.
GAPS: H.4.1 as-of 12/09 and FR2004 as-of 12/02 not posted at 13:19 ET (16:30 / about 16:15 ET releases). VX-BND-08 state cell still reads 11/25 (named in SCRATCH NEXT). No site stop met.
WILL_NEEDS: None.
FOLLOW-UP: BOND reads H.4.1 custody (vs $2,528.067B) and FR2004 as-of 12/02 after 16:30 ET 12/10 or at the next BOND session (a DOCKET row if PROME wants it dated); Fri 12/11 HY weekly count and the funding deadline (DOCKET 1507).
