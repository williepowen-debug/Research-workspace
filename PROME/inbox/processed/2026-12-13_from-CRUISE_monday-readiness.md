# CRUISE -> PROME: Monday readiness, Sunday 2026-12-13

**From:** CRUISE (named in-session agent cruise-d2f, launched by PROME prome-d2f) · **Written:** 2026-12-13 21:01 ET (`date`) · **Model / runtime:** Claude Opus 5.5 (claude-opus-5-5) in Claude Code, desktop · **Missing tools:** none needed tonight. Three MCP servers failed to connect at launch (Indeed, definite, mtnewswire); none is used by this desk. Quartr not called.
**Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CRUISE/CLAUDE.md` 4, each read to eof with `boot_read.py`; desk boot: `inbox/PROTOCOL.md`, `STATUS.md`, `workbook/SCHEMA.tsv`, corrections check rc 0, ledger staleness rc 0. **Skipped:** `git pull` (brief §2.1, shared tree); `AGENTS/VOCABULARIES.tsv` not re-read (new KB rows reuse Group and Entity terms already used in this desk's KB).

## A. State in five lines

| | |
|---|---|
| Read | Desk 🟡, **9/20 unchanged** across four scored vectors. Norwegian (`VX-CRU-05`) ORANGE(3) is the only elevated row; Carnival band YELLOW(2). |
| Changed since 12/05 | Carnival Q4 date now **VERIFIED Fri 12/18, call 10:00 ET** at Carnival's own pages. Norwegian changed fares, deposits and final-payment dates for new bookings from 12/08 (a confound on its deposit leg). Carnival $10.1M DOJ wastewater settlement (immaterial). |
| Tape | Week 12/04 -> 12/11 close: CCL +1.52%, RCL +0.40%, NCLH +2.41% vs SPY -3.13% (vendor raw closes, yfinance + fetch.py, pulled 12/13 20:56 ET). Second week ahead of the market; no cause read. |
| Correction | STATUS BOTTOM LINE said Norwegian returns to RED "as leverage passes 6.0x on the company's own guide". Wrong: the guide alone gives 5.82x (ORANGE); RED needs net debt up at least $343M. Corrected (KB-CRU-290, NEXUS 12/08 item 1). |
| Circle | 🟡 monitoring |

## B. Drained

| Lane | Before | After | Items |
|---|---|---|---|
| top level | 3 files (1 packet + `PROTOCOL.md` + `RECEIPT.md` scaffolds) | 2 (scaffolds) | NEXUS 12/08 |
| `WALTER/` | 3 | 0 | SIG-W-20261207-002, 20261211-006, 20261212-004 |

Census: `inbox_census.py CRUISE` before `top-level 3 · WALTER/ 3`, after `top-level 2 · WALTER/ 0` (the 2 are the protocol and receipt files).

| Mattered most | What it changed |
|---|---|
| NEXUS 12/08 item 1 | BOTTOM LINE leverage sentence corrected; RED at the Q4 print is now stated as the desk's ESTIMATE, conditional on net debt (KB-CRU-290). No band or score moved. |
| NEXUS item 2 + card 207-002 row 11 (Norwegian terms) | Logged from trade press (B2): four fares, deposits by sailing length, reduced-deposit offer gone, final payment 75/90/120 days (Caribbean by length). Prior terms NOT ESTABLISHED; direction on advance ticket sales UNKNOWN; at most ~3 weeks of bookings reach the 12/31 balance. Caveat now rides CRU-13 and the `VX-CRU-05` deposit leg (KB-CRU-288). |
| Cards 211-006 row 3 / 212-004 row 12 (Carnival $10.1M) | Proposed DOJ/EPA settlement 12/10, 88 ships, scrubber washwater; not final (30-day comment, court). Immaterial; possible small fuel cost if ships stop scrubbing in US waters, unmeasured (KB-CRU-289). |

## C. Monday and the week (Mon 12/14 to Fri 12/18)

| When (ET) | Event | Source | What would matter, which direction |
|---|---|---|---|
| Mon 12/14 to Thu 12/17, each close | Carnival raw close vs the `VX-CRU-01` lines | vendor daily bar after 16:00 ET | A close above $30.591 = GREEN(1), desk 9 -> 8/20; at or below $27.192 = ORANGE(3) |
| **Fri 12/18, release that morning, call 10:00 ET** | **Carnival fiscal Q4 2026** | carnivalcorp.com investors calendar + Dec 9 release, read 12/13 20:57 ET (VERIFIED) | CRU-12: first FY27 constant-currency net yield guide at or above +2.5% (45%); CRU-14: customer deposits at 11/30 at or above +5.0% YoY (60%; Q3 was $7.6B, about +7%). A guide-down on FY27 yields would bear on `VX-CRU-03` (a Big-3 yield guide-down is its upgrade trigger). Also read: North America ticket pricing (Q3 -$40M YoY), fuel guide, any scrubber-related cost note. |
| week | RCL, NCLH | no scheduled event known (not searched beyond EDGAR) | — |

## D. Closest lines (no line created here)

| Line | Level | Instrument / basis | 12/11 reading | Distance | Written consequence |
|---|---|---|---|---|---|
| `VX-CRU-01` GREEN | close above $30.591 | CCL raw close vs fixed raw 2/06 $33.99 | $29.46 (-13.33%) | +3.84% ($1.13); nearest 12/09 $29.80 | YELLOW(2) -> GREEN(1); one close is enough (WQ-670 A) |
| `VX-CRU-01` ORANGE | close at or below $27.192 | same | $29.46 | -7.70% | YELLOW(2) -> ORANGE(3) |
| CRU-12 / CRU-14 | +2.5% FY27 yield guide; +5.0% deposits YoY | Carnival Q4 release | — | grades Fri 12/18 | prediction grade only |
| `VX-CRU-05` | leverage at or above 6.0x or deposit gap at or below -8.01pp | NCLH Q4 print (by 3/15, DOCKET L1074) | 5.5x; -5.59pp (9/30) | not this week | row ORANGE(3) -> RED(4) |

## E. Due rows 12/14 to 12/16

None: `grep CRUISE PROME/DOCKET.tsv` shows no PENDING CRUISE row dated 12/14 to 12/16. Next: **DOCKET L1608, Fri 12/18** (Carnival Q4 wake). Its first step, "confirm the date at Carnival's own page", is **done tonight** (KB-CRU-287); the read itself needs the 12/18 release.

## F. Broken or missing

| Tool / site | Time (ET) | Result |
|---|---|---|
| repository yfinance + FORGE `fetch.py` | 20:56 | OK, 12/11 closes (fetch.py marks them "stale", correctly: weekend) |
| carnivalcorp.com `/investors/` and `/media-center/news-releases/` | 20:57 | HTTP 200, content read. One wrong path I guessed first (`/investors/events-presentations/`) returned the site's own 404 page, not a refusal |
| data.sec.gov submissions (SEC contact from the local setting) | 20:57 | HTTP 200 for CCL, RCL, NCLH |
| Will's hands | — | nothing |

## G. For Will

Nothing in the cruise lane needs you before Monday's open. Carnival reports fiscal Q4 on Friday 12/18 (call 10:00 ET, confirmed on Carnival's own site); that print grades this desk's two forecasts on Carnival's 2027 pricing guide and its deposits. One caveat for later: Norwegian changed its deposit and payment rules for new bookings on 12/08, so when its year-end deposits print (by mid-March) part of any move may be the rule change, not demand.

## H. COMPLETION

## COMPLETION — CRUISE — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/CRUISE/STATUS.md, TRADE.md, CADENCE.md, board_log.tsv, workbook/KB.tsv (KB-CRU-286..290), workbook/VX.tsv (VX-CRU-01 cell), inbox/RECEIPT.md, domain/sources/STATUS_archive_2026-12-05.md, domain/sources/STATUS_archive_2026-12-13.md (new); 4 inbox items to processed/; this packet
RESULT: Inbox 4 real items -> 0; Carnival Q4 VERIFIED Fri 12/18 10:00 ET at the issuer; Norwegian 12/08 terms change logged as a deposit-leg confound; BOTTOM LINE leverage claim corrected (5.82x on guide alone, RED needs net debt +$343M). CCL $29.46 12/11, -13.33%, YELLOW, 3.84% under GREEN; desk 9/20, no score moved. STATUS rotated to 70% of read budget.
GAPS: Norwegian's prior deposit and final-payment terms NOT ESTABLISHED (trade press only, one search; NCL primary not read). DOJ release not read at source (press only).
WILL_NEEDS: None.
FOLLOW-UP: DOCKET L1608 wake Fri 12/18 after Carnival's release: grade CRU-12 and CRU-14, read for the yield guide-down trigger. No TERRY packet: nothing material to a trade read.
