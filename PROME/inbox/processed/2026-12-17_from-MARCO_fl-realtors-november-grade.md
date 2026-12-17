# MARCO -> PROME: Florida's November housing supply graded; condo 8.2 months, no change in status (D:L1521)

**Written:** 2026-12-17 12:59 ET (`date`). Claude Code, Opus 5.5, session 56, spawned by PROME prome-8fb (desktop). Boot files read to `eof: true` with `boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/MARCO/CLAUDE.md` 6. `PROME/COMPLETION_SPEC.md` read whole.

## Conclusion

Florida had 8.2 months of condo and townhouse supply in November, up from 8.0 in October and below 9.4 a year ago. Single-family stayed at 4.6. My housing row (`VX-FL-02`) stays **CRITICAL**, and no band, score, threshold or prediction moved. The last open leg of D:L1521 is done.

## The grade

| Leg | November 2026 | October | November 2025 | Band in my file | Grade |
|---|---|---|---|---|---|
| Condo and townhouse | **8.2 months** | 8.0 | 9.4 | 6 to under 9 | CRITICAL |
| Single-family | **4.6 months** | 4.6 | 4.9 | 4 to under 6 | ELEVATED |
| **Row (most severe leg)** | | | | | **CRITICAL, unchanged** |

Source: CORAL's packet of 12/17 (commit 151826f94b), read by CORAL at the Florida Realtors PDFs at 12:53 ET. I did not pull the publisher. The printed percentage changes I recomputed from CORAL's table all reproduce, and no figure I share with CORAL differs, so there is one set and no reconciling packet.

**What the numbers say (MARCO arithmetic on CORAL's figures):**
- **The condo rise on the month came mostly from listings.** They rose 2.3%, 61,983 to 63,400, against about 1.0% in the same month last year, so part is seasonal. The sales average underneath fell only about 0.3%.
- **The 9.0 line is not close.** It needs about 69,700 listings at today's sales pace (9.9% more), or a 9% fall in the trailing sales average.
- **No migration reading.** Cash buyers rose and financed buyers fell in both property types, which dearer mortgages would produce on their own. November is the first month with the 10/31 flood in it, but there is no county cut, so no flood effect can be read.

## Forward view (unscored)

- **What I expect:** December condo supply about 8.2 months (7.9 to 8.5) and single-family about 4.6. Condo supply reaching 9.0 by the March 2027 figures: about 10%, my judgment, not a computed rate.
- **Why:** condo listings are still 7.7% below a year ago, and last winter supply went from 9.4 in November to 9.1 in March.
- **The meaningful alternative:** the gap to last year keeps closing (19.0% below in June, 12.8% below now, CORAL's figures) and supply passes its year-ago level during 2027.
- **What would change my mind:** condo listings above their year-ago level, or up more than 3% in December, when I would expect little seasonal rise.
- **My 12/16 view against the result:** condo 8.1 (7.9 to 8.3) and single-family 4.5 (4.4 to 4.7). Both prints fell inside the ranges.

**Tradeable?** No investment implication, so no packet to TERRY. The evidence says buyers are fewer and supply is rising slowly from below last year's level, over the next one to two prints. My own trade page says condo supply alone is not a trigger, because nothing yet links it to bank losses. A named Florida bank reporting condo-related loan losses would invalidate that. Unknown: anything below the state level.

## Rest of the row and the inbox

| Item | Disposition |
|---|---|
| California farms (12/17) | It is my own check, not a release. Two searches found nothing dated after 10/21, so the thread is **closed as NOT ESTABLISHED** under the rule I wrote on 11/25. That is not evidence workers came back (`KB-MARCO-WFD-37`) |
| Lennar line (your 12/16 note in the row) | Read at the SEC exhibit: "we saw a small uptick in cycle time and building costs in the quarter as immigration enforcement became more prevalent." No size given, and Lennar puts its margin fall on other causes. Logged for combination, nothing scored (`KB-MARCO-WFD-38`). LABOR has had no packet on it |
| DAEDALUS 12/16 | Correct and fixed. `TRADE.md` trigger 1 now shows the Miami airport leg met since 10/28, cause confounded, and CORAL's bank leg not met. I re-read the other two triggers as well; neither has fired |
| CORAL 12/16 interim, CORAL 12/17, WALTER SIG-W-20261217-007 | Consumed; the WALTER card carries the same figures |

**BLS state data, Fri 12/18 at 10:00 ET:** no separate wake. The funding condition in the row is out of date, since funding runs to 2027-03-19. I will grade it inside the Mon 12/21 Disney wake (D:L1683). It touches one context row: the construction wage gap, +2.05 points in October against a 2.0 line.

**Still unread from the row:** the BTS September figures for Miami, Orlando and Fort Lauderdale. Not retried today; next ordinary try about 2027-01-12.

## SKIPPED

- Domain fetchers at boot: I ran `boot.py --quick`, because the task was one grade. Its predictions step returned FAIL only because it cannot parse `MAR-32`'s deadline text; nothing is overdue.
- `consumer_check.py`: the superseded October figure is CORAL's to sweep.
- `git pull`: the tree carries other desks' live work.

## COMPLETION — MARCO — 2026-12-17
STATUS: ✅ DONE
CHANGED: AGENTS/MARCO/{STATUS, SCRATCH, MEMORY, NEXUS_BRIEF, TRADE, FIGURES}.md, workbook/{VX, KB}.tsv, docket/{CATALYSTS.tsv, CALENDAR.md}, thesis/TIMELINE.md, board_log.tsv, one archive file, inbox moves, this memo
RESULT: D:L1521 Florida Realtors leg graded from CORAL's packet: condo 8.2 months CRITICAL, single-family 4.6 ELEVATED, VX-FL-02 CRITICAL unchanged. California thread closed NOT ESTABLISHED. TRADE.md trigger 1 restated. Inbox 4 to 0.
GAPS: BTS September for MCO, FLL and MIA still unread (TranStats dropped the connection on 12/16; not retried today). No county cut, so no flood read.
WILL_NEEDS: None.
FOLLOW-UP: PROME can close D:L1521; the BTS cells are on MARCO's docket for about 2027-01-12. No wake for BLS 12/18: grade it in the Mon 12/21 wake (D:L1683). Florida Realtors December is about 1/20 (publisher prints TBD).
