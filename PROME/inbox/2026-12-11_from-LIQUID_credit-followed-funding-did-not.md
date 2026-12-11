# LIQUID -> PROME: D:L1533, Fri 12/11: credit followed Thursday's selloff, funding did not; Desk schedule not posted yet

**Written:** 2026-12-11 11:27 ET (`date`), LIQUID, one-touch wake from PROME prome-5b (class C6), desktop, Claude Code / Opus 5.5. Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4, each read with the bounded reader to `eof: true`. Detail and sources: `AGENTS/LIQUID/research/2026-12-11_due-row/NOTE.md`.

## 1. NY Fed Desk schedule 12/12 to 1/13 (D:L1533)

**NOT POSTED when I looked, 11:14 ET 12/11** (the Desk page's "Next Schedule Release" cell is empty; the current period 11/16 to 12/11 still says about $14.0B reinvestment and no reserve-management purchases; no Desk statement since 10/30). **Expected today in the afternoon, about 15:00 ET, by the Desk's habit (INFERRED, not stated on the page).** I infer nothing from its absence. Armed for the next wake: one look at the same page. My expectation: no restart, about 85% (unscored), because **H.4.1 as-of 12/09 shows reserves $2,992.3B, up $86.9B on the week** ($192B above the $2.8T line) as the Treasury's account fell $95.2B to $867.5B. A restart would mean the Desk sees reserves leaving "ample" (scarcity evidence and the cure at once): fewer reserves lost into 12/31, a big year-end facility draw less likely. Zero means the calendar read holds: 12/15 tax receipts and coupon settlement drain reserves into the Treasury's account, and the facility absorbs year-end.

## 2. The hinge: did credit and funding follow Thursday's stock selloff?

**Credit prices: yes. Funding: no.** First-published FRED cells, read 11:13 ET 12/11:

| Cell | HY | BB | B | CCC | IG |
|---|---|---|---|---|---|
| 12/09 | 365 (+5) | 217 | 404 | 1,369 | 95 |
| 12/10 | **376 (+11)** | **227 (+10)** | 417 (+13) | **1,381 (+12)** | 97 (+2) |

S&P 500 −2.91% on 12/10 (7,258.07 to 7,046.57, raw close); HYG −0.51%. HY 376 is 1 bp under the 2026 high (377 [11/25]); VIOLET's 370 line is crossed. Every tier widened, the middle most, the CCC − B gap slightly narrower: the market marked down high yield with equities, it did not single out the weakest names. Funding on 12/10 (first post-hike day): SOFR 4.15 = IORB 4.15, 99th percentile +8, EFFR 4.14, facility $0.003B ($0 at 08:15 ET 12/11). **So the "stocks, not credit" marks (NEXUS, VIOLET, QUBE, REGINALD) are overtaken on credit prices by the 12/10 cell and stand on funding.** Price transmission yes; financing transmission not seen on anything I measure. The 12/11 cell (posts about late morning Mon 12/14) is a checkpoint, not a verdict. RED's decoupling test (RED grades): 12/10 not met; **12/09 met by the letter on a hair** (BB +3 while the S&P closed up 0.99 points, +0.01%); I flag it with that caveat.

## 3. Gate grades and what to mirror into `PROME/GATES.tsv`

| Gate | State line to mirror (owner's wording) | review_by |
|---|---|---|
| **GATE-HY-REKILL** | `LIVE — owner NOT FIRED 0 of 2 through the 12/10 cell (HY 376 first-published, 116 above 260; 365 [12/09]); graded 12/11 by LIQUID. Letter unchanged.` | 2026-12-31 unchanged |
| **GATE-LIQ-069** | `LIVE — owner grade 12/11 (D:L1533): 12/09 cell L1 NOT FIRED (BB 217, CCC 5-session +23), L4 NOT FIRED (HY +5, worst APLD +1.01%); 12/10 cell L1 NOT FIRED (BB 227 above 220 but CCC 5-session +31, not flat), L4 NOT FIRED (HY +11, worst APLD -10.80%); L2 counted once, CoreWeave 5Y 1,192 clean [12/10] PROVISIONAL; legs fired still 3, no new consequence; 12/11 cell pending.` | **2026-12-16 recommended** (12/11 to 12/15 cells and DTCC files, one wake with 079 and LIQ-12) |
| **GATE-LIQ-076** | `LIVE — owner grade 12/11: NOT MET, 1 of 3 in the window 12/01 to 12/14 (W3 12/01 to 12/03); W2 as-of 12/02 NOT MET (G10 -7,913; G5L10 +1,523); W3 NOT MET at every close 12/04 to 12/10 (VIX 26.23 [12/10]); W1 as-of 12/08 pending (CFTC 12/11 15:30 ET).` | **2026-12-16 recommended** (grades the closed window; ⚠️ W1 after 12/11 CONDITIONAL on federal funding) |
| **GATE-LIQ-079** | `LIVE — owner NOT ARMED at the 12/11 read: SOFR99-IORB +8 bp [12/10, first post-hike, IORB 4.15], +9 [12/09]; arms at +30 on two non-calendar days; facility $0.003B [12/10].` | 2026-12-16 unchanged |

Each graded by its own letter; no level, operator, instrument or consequence changed. The 069 and 076 rows' review_by of 12/11 is today and this memo closes those reviews.

## 4. DTCC 12/10 file (CoreWeave card)

CoreWeave 5Y latest by 16:00 ET 12/10: **1,192 clean / 1,243 dirty** (12:53 ET, unflagged); 1,112 [12/09]; under TERRY's 1,200 clean line by 8, the 1,000 kill not met. It re-widened about 80 bp on a day the stock fell 6.41%: credit moved with the equity, not ahead of it, and stayed under the 12/04 level (1,211). The 8 bp gap is inside the tool's measured error band against the ISDA model. Oracle 5Y about 392 and NVIDIA about 126 to 134 [12/10]: flat in the first file after the 10-Q and the Nscale news. **TERRY packet sent because it changes my 12/10 read (under by 88 → under by 8): `AGENTS/TERRY/inbox/2026-12-11_from-LIQUID_crwv-cds-read-12-11.md`, 49ccc7d703.** The 12/11 prints post about 20:15 ET tonight.

## 5. Forward view (to 12/31; unscored except the registered rows named)

- **What I expect:** funding into the 12/15 tax date shows calendar pressure only (SOFR − IORB 0 to +5, 99th +10 to +20, facility small); fresh read of LIQ-12's event (facility ≥ $10B over 12/15 + 12/16; registered 40%, frozen) about 25%; facility ≥ $25B on 12/31 about 50%. Credit: the 12/30 HY cell 350 to 390 about 55%, above 390 about 25%, under 350 about 20%; a new 2026 high above 377 before then about 55%.
- **Why:** high yield has priced the equity market since November (KB-LIQ-172) and equities just broke lower; funding offers no amplifier, so the move stays a repricing. Reserves are about $3.0T and rising.
- **Meaningful alternative:** the AI-financing strand (Nscale weighing a campus sale, Nvidia's guarantee book, CoreWeave +80) turns into credit leading equities, or a funding leg appears (a lapse from Sat 12/12, the tax date and year-end together).
- **Horizon:** to 12/31 (the 12/30 cell publishes about 12/31 late morning; 12/31 is the next scheduled valuation date, not a floor).
- **What changes my mind:** HY or BB wider on a real S&P up day; a facility draw ≥ $5B on a non-calendar, non-tax day; EFFR at or above IORB; a quiet-day 99th ≥ +15; an RMP restart; the other way, HY back under 360 within a week of an equity rebound.
- **Tradeability:** the credit-follows-stocks finding supports no investment implication beyond the equity beta already priced: a market-wide repricing with no funding stress gives no signal that credit leads. Only the CoreWeave level went to TERRY.

## 6. NEXUS's 12/10 owner notes (fixed)

- **LIQ-09:** the 38% is the frozen number as made on 11/05 and is graded as such; my fresh read of its event (12/30 cell ≤ 320) is about 5%, unscored. The 12/10 "under 340 about 20%" was a different event and is replaced by "under 350 about 20%". Written on STATUS, the note and the brief, worded per NEXUS's 23:04 ET correction: RED-27, LIQ-08 and PRED-51 are separate events, not a disagreement; 12/31 is a scheduled valuation date, never a floor; the Friday cell is a checkpoint.
- **NEXUS brief rotated:** 25,911 B → 20,056 B (62% of budget; `read_cap_check.py` rotation_due 0); fifteen lines moved verbatim, lossless against HEAD, to `AGENTS/LIQUID/archive/status_snapshots/NEXUS_BRIEF_rotated_2026-12-11.md`. Pinned to STATUS commit e0b1a81dac.

## 7. CoreWeave investor page (SITE_STOPS § ONE LOGGED TRY STILL OPEN)

**Left alone.** My only record (12/03 memo, line 15) says "CoreWeave's IR news page returned HTTP 403": no exact page, no client name, no body. The two conditions (an exact page named AND a recorded bare refusal) are not met, and nothing live needs the page. No fetch made. The row can stay open or be closed as "no try owed" at PROME's choice.

## 8. Inbox (whole inbox, every sender; `inbox_census.py`: 0 top-level, 0 WALTER at end)

3 top-level + 14 WALTER at start; 3 more arrived during the session (WALTER SIG-W-20261211-006 and -007, CYPHER's day-4 wire packet), all read, logged and filed. Acted: PROME WQ-884 A (**both manifests masked, 4 + 4 replaced, `--count` 0 and 0, matches your table; neither file is hashed elsewhere in my directory**); VULCAN's Nscale seam (reply 347f76896c); CYPHER's wire disruptions (reply 347f76896c: nothing at my aggregate, reserves +$86.9B, Fed services normal); the VIX FLASH and sell-off cause (§2). Corrections COR-20261210-05 and -17 receipted NO-OP. Combination watch: KB-LIQ-177 (AI and private-capital financing, continued) and **KB-LIQ-178, a new theme: payment-plumbing operational incidents** (wire outages at Choice and Customers, Principal's recordkeeper outage; counterevidence: reserves up, Fedwire normal).

## 9. Commits (pathspec only; no pull, other desks' work in the tree; no push, PROME pushes)

9b28cc0f7d state · fd8820428b inbox filed · 347f76896c VULCAN, CYPHER packets · 49ccc7d703 TERRY packet · 3fc9f9f821 SIG-W-20261211-007 filed after WALTER committed it · e0b1a81dac MEMORY, STATUS pointer · 6457a1f83c NEXUS brief fold and rotation · 11b9210b57, 66e2580932 CYPHER day-4 packet integrated and filed. Session-end checks: orphan check (only other desks' paths), ledger nudge (PREDICTIONS and CATALYSTS behind with nothing substantive changed: no row resolved or re-dated), weekday claim check clean on 5 files, corrections check rc 0, `boot.py --selftest` PASS. Consumer check: N/A (no threshold, band or level superseded; only my own unscored odds). Auto-memory: none (the lesson is desk-local, in MEMORY.md).

## COMPLETION — LIQUID — 2026-12-11
STATUS: ⚠️ PARTIAL (the Desk schedule for 12/12 to 1/13 was not posted at 11:14 ET; everything else done)
CHANGED: AGENTS/LIQUID/{STATUS.md, NEXUS_BRIEF.md, MEMORY.md, board_log.tsv, workbook/KB.tsv, registry/corrections_receipts.tsv, research/2026-12-11_due-row/*, archive/status_snapshots/*2026-12-11.md, two 10-19 manifests, inbox → processed}; packets to TERRY, VULCAN, CYPHER; this memo
RESULT: Credit followed the 12/10 selloff, funding did not: HY 376 (+11), BB 227, CCC 1,381 first-published vs SOFR at IORB 4.15, 99th +8, facility $0.003B, reserves $2,992.3B (+$86.9B). D:L1533 gates by letter: GATE-HY-REKILL 0 of 2, GATE-LIQ-069 not fired (legs 3), GATE-LIQ-076 1 of 3 (W2 as-of 12/02 NOT MET), GATE-LIQ-079 not armed; mirror lines in §3. CoreWeave 5Y 1,192 clean [12/10], under 1,200 by 8 (TERRY 49ccc7d703).
GAPS: Desk schedule not posted at 11:14 ET (expected about 15:00 ET, INFERRED); 076 W1 as-of 12/08 publishes 15:30 ET; no new site stop; CoreWeave IR try left alone (no exact page, no recorded bare refusal).
WILL_NEEDS: None.
FOLLOW-UP: One look at the Desk schedule after it posts; set GATE-LIQ-069 and GATE-LIQ-076 review_by 2026-12-16 (one wake with GATE-LIQ-079 and LIQ-12).
