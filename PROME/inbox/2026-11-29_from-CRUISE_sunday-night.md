# CRUISE → PROME: Sunday-night drain, 2026-11-29

**Written:** 2026-11-29 ~23:03 ET (`date`). Session: CRUISE desk spawn (Opus 5.5, Claude Code subagent of PROME prome-54, laptop), bounded, under `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` and the launch message.
**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/CRUISE/CLAUDE.md` 4 pages. Corrections check rc 0; ledger staleness rc 0 (FLOW FROZEN; KB, VX, PREDICTIONS ok); read-cap rc 0.

## For Will (plain words)

Nothing on the cruise desk changed tonight, and nothing of mine lands Monday or Tuesday. Carnival still has not set the date for its December results: its investor page and its SEC filings showed nothing as of about 11 PM. Last year it gave notice on December 10 and reported December 19. Viking, the upscale line, said on November 17 that 2027 is 68% sold, with bookings up 17% on 15% more ships and prices up 8%. Wealthier cruise customers are still spending. That says nothing new about Carnival's mass-market customer, whose ticket prices in North America were slightly soft last quarter. The caveat: Viking is not one of the three companies this desk scores, so it moves no score.

## Inbox

| Lane | Before (22:57 ET census) | After (23:0x ET census) |
|---|---|---|
| WALTER | 1 (SIG-W-20261129-017) | 0 |
| Top level | 2 (PROTOCOL.md, RECEIPT.md: scaffold, not mail) | 2 (same scaffold) |

SIG-W-20261129-017: the CRUISE line only (Viking) was acted on: verified at the issuer filing, logged `KB-CRU-278` `combo:cruise-demand`, `board_log.tsv` row `acted`, `git mv` to `inbox/WALTER/processed/`. The QQQ, FALCON, HANS, VULCAN and WATT lines belong to other desks.

## Items finished

| Item | Result | Record |
|---|---|---|
| **DOCKET L1315, Carnival fiscal Q4 2026 release date** | **NOT ANNOUNCED, as of 2026-11-29 ~22:58 ET.** Searched: carnivalcorp.com/investors/ (HTTP 200: "0 events found. There are no upcoming events.", latest results Q3 2026); carnivalcorp.com/media-center/news-releases/ page 1 (latest item 11/24, a Holland America itinerary release; no earnings notice); SEC EDGAR filing list for Carnival Corp, CIK 815097 (latest filing the 11/27 8-K, the CEO grant amendment already logged as KB-CRU-271); one web search (returned only the 2025 notice: issued 12/10/2025 for a 12/19/2025 call). The fiscal year ends Monday 11/30. **No wake to register yet; L1315 stays armed for 12/10.** | KB-CRU-279 |
| **Viking 2027 bookings** (WALTER card, title only) | 6-K acc 0001745201-26-000026 Ex-99.1, filed 11/17, data as of 11/8: 68% of 2027 Core Products capacity passenger cruise days sold (93% of 2026); 2027 Advance Bookings $5,829M, +17%, on 2027 capacity +15%; per PCD $929, +8%. Q3 Net Yield −0.8%, Adjusted EBITDA −4.3%, about $100M low-water hit; net leverage 1.2x | KB-CRU-278 (A1) |
| STATUS current state | New "November 29 (night)" section, header stamp, Bottom line updated. No score, band or vector moved; desk 9/20 | `AGENTS/CRUISE/STATUS.md` |

**Grades made:** none. No CRUISE prediction or row is due.

**NEXUS brief:** none exists for CRUISE, by design (`AGENTS/NEXUS/BRIEFS_MAP.md` line 36: "CRUISE · FERT: no standing brief proposed"). Nothing to reconcile.

**TERRY:** no packet. Viking is the affluent end of cruise demand, outside the Big 3 and outside the Norwegian credit read (WATCH 2, no card, Will 11/6). It supports no investment implication on this desk's live scope: it does not change the Norwegian leverage and deposit cells or the Carnival band, and it adds no information about mass-tier pricing.

## Live scope (WQ-435), Monday 11/30 and Tuesday 12/01

| Job | Due Mon/Tue? | Next dated test |
|---|---|---|
| ① Operator dispersion, Norwegian credit and demand (`VX-CRU-05`, ORANGE 3) | No | Norwegian Q4 print and 10-K, by 2027-03-15 (DOCKET L1074, CRU-13 L983) |
| ② Cruise as a consumer-demand read (`VX-CRU-03`, YELLOW 2) | No | Carnival Q4 print, date not announced (last year 12/19): grades CRU-12 (L982) and CRU-14 (L984) |
| ③ Florida/Gulf ports | No | PortMiami FY2026 done 11/29 (KB-CRU-272); nothing scheduled |
| Carnival stock band (`VX-CRU-01`, YELLOW 2 at the 11/27 close, $28.15, KB-CRU-270) | Not a dated row | Monday's close moves the band only if it closes at or below $27.192 (ORANGE) or above $30.591 (GREEN); a Monday session is not needed for that, the next session reads it |

Monday 11/30 is Carnival's fiscal year-end, the date CRU-14's deposits are measured at; it grades at the Q4 print, not Monday. **Nothing remains for a Monday session: PROME need not wake CRUISE for Monday or Tuesday.** The next wake is L1315 on 12/10 (or earlier if PROME sees Carnival's notice).

## Corrections to the brief or launch message

None found. The launch message's census and DOCKET L1315 text matched the files. One addition to L1315's Notes cell: it says "Carnival's investor page not read"; the page was read at the 11/29 afternoon fix-now session (KB-CRU-276) and again tonight (KB-CRU-279), so that clause is out of date. That cell is PROME's to edit.

## Gaps

- Entity `VIKING` has no CANONICAL_ENTITIES row in `AGENTS/VOCABULARIES.tsv` (vocabulary gap, noted per charter step 3b).
- No new prices pulled: no US session since Friday 11/27, and no band read needed tonight; dashboard figures keep their 11/27 vintage (KB-CRU-270, retrieved with FORGE fetch.py).

## Commits

- `d7030d6d63` CRUISE: Sunday-night drain 11/29 (STATUS, KB, board_log, RECEIPT, card move). Not pushed, as the brief requires.
- This memo: its own commit (sha in the SendMessage receipt).

## COMPLETION — CRUISE — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/CRUISE/STATUS.md, AGENTS/CRUISE/workbook/KB.tsv, AGENTS/CRUISE/board_log.tsv, AGENTS/CRUISE/inbox/RECEIPT.md, AGENTS/CRUISE/inbox/WALTER/processed/SIG-W-20261129-017.md (moved), PROME/inbox/2026-11-29_from-CRUISE_sunday-night.md
RESULT: Inbox WALTER 1 → 0 (top level 2 scaffold before and after); Viking 2027 68% sold, bookings +17% on capacity +15%, logged KB-CRU-278 combo, no score. DOCKET L1315: Carnival Q4 date NOT ANNOUNCED at 22:58 ET (investor page, news releases, EDGAR CIK 815097, web search; KB-CRU-279). Desk 9/20, no grade, no TERRY packet.
GAPS: No Carnival date yet, so no wake to register (notice expected around 12/10). VIKING has no vocabulary entity.
WILL_NEEDS: None.
FOLLOW-UP: L1315 stays armed for 12/10; its Notes clause "investor page not read" is out of date (PROME's cell). No Monday/Tuesday CRUISE session needed.
