# QUBE -> PROME: Monday readiness (Sunday 12/13 sweep)

**Written:** 2026-12-13 20:50 EST (`date`), QUBE spawn qube-d2f under PROME session prome-d2f. **Model/runtime:** Claude Opus 5.5 (claude-opus-5-5), Claude Code, in-session agent launched from `PROME/`. **Boot reads (bounded reader, each to eof: true):** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/QUBE/CLAUDE.md` 5; the brief 4; `THESIS.md` 3. **Missing:** nothing QUBE needed (two MCP servers, definite and mtnewswire, failed to connect; neither is used). Quartr not called. Main desk work commit **06639f3e75**; line E timing receipt **8683336b47**. Not pushed.

## A. State in five lines

- 🟠 unchanged. QQQ 640.57 [Fri 12/11 settled close, Yahoo, re-read 20:45 ET 12/13]; no session since.
- The view stands as written 12/11: a broken range that more likely than not re-tests the 11/20 low 608.45 by 2/25 (QUB-05 55%), on a two-way path; under the flip (~656-659, proxy).
- New since QUBE last sat: the Nasdaq-100 list is out and GRADED tonight (DOCKET line 1420; firm calls 6 of 7; 3 removals not predicted).
- TERRY's 2/19 question answered: a 2/19 close at or under 620 has a rule-v1 anchor of 28.1% (line E, not registered), against 55% for the 608.45 touch by 2/25.
- PROME's card-watch ACTION accepted as inside the charter and encoded under STATUS § RESUME HERE (through 12/31).

## B. Drained

| Lane | Items | Disposition |
|---|---:|---|
| top level | 2 packets | both filed to `inbox/processed/` |
| WALTER/ | 1 card (SIG-W-20261213-003) | filed; QUBE has no `board_log.tsv` (its consume step is filing the card, charter BOOT 2); row 1 used for the grade, cross-check only |
| standing | `PROTOCOL.md` | not a packet; stays |

Census (`inbox_census.py QUBE`): before top-level 3 · WALTER/ 1 (PROTOCOL.md counted); after top-level 1 (PROTOCOL.md) · WALTER/ 0.

What mattered: (1) WALTER's card: the reconstitution list existed, so line 1420 could be graded tonight; (2) PROME's 12/12 card-watch packet: now a dated RESUME HERE line, plus QUBE's read of the trigger sent to TERRY (a single trigger close in 652-664 is a bounce to the flip the view expects, not a bad entry; it becomes one only if the repair line is met: two closes over ~657, VIX3M/VIX over 1.00 and HY under 365 bp); (3) TERRY's 12/11 packet: line E chosen, committed, then computed, answered by packet.

## C. Monday and the week (QUBE's lane)

| When (ET) | Event | Source | What would matter |
|---|---|---|---|
| Mon 12/14, morning (time not fixed) | FRED HY OAS for 12/11 | FRED BAMLH0A0HYM2 (reachable 20:45 ET 12/13; ends 12/10 at 3.76%) | under 365 bp is one leg of the repair line (toward the view being wrong); a further widening supports the re-test lean |
| Mon 12/14 16:00 | first settled close since 12/11 | Yahoo daily bar | 12/14 straddle band 627.63-653.51 (descriptive); a close 652.00-664.00 above 12/11 = the card's trigger (TERRY logs) |
| Mon-Tue | 50-day crosses under the 200-day by arithmetic | QUBE (OBS-QUB-119) | lagging; no odds weight |
| Thu 12/17 after the close | Micron results (3.86% of QQQ; vendor date) | `workbook/CALENDAR.tsv` | P4 (QQQ trades as a chip fund, SEEN); no measured Micron-day effect (48 days, p 0.34) |
| Fri 12/18 16:00 | December expiry AND the last session before the reconstitution: index funds sell CoreWeave, Alnylam, DexCom, Microchip, Old Dominion and buy Anthropic, GM, Hilton, Kimberly-Clark, Medline at or near the close | Nasdaq release (reprint) | flow floors in OBS-QUB-124; QQQ's own record over this window TOO FEW TO SAY (8 years); the first WEEK bands grade (straddle 612.93-668.21) |

## D. Closest lines (all on the 12/11 close 640.57; no new line created here)

| Line | Level, window | Distance | Consequence already written |
|---|---|---:|---|
| QUB-06 (Q19's call) | 1/12/2027 close below 632.60 | -1.24% | point close; resolves 1/12 only |
| TERRY card trigger (GATE-TERRY-QQQ-BOUNCEPUT-01) | a close 652.00-664.00 above the prior close, through 12/31 | +1.78% (11.43) | entry next session while green, debit at most $4.85, Will places (TERRY's card, WQ 865) |
| QUBE repair line | two closes over ~657 + VIX3M/VIX over 1.00 + HY under 365 | +2.56% | view re-cut toward repair |
| CM-QUB-005 HELD test | no close under 621.33 through 12/17 | -3.00% | marking outcome row (descriptive) |
| QUB-04 / line C | a close at or above 672.16 by 12/31 (30%) | +4.93% | row HIT; also the card's up-void |
| QUB-03 / line B, QUB-05 / line D | a close at or under 608.45 by 12/31 (30%) / by 2/25 (55%) | -5.01% | rows HIT; also the card's down-void |
| view's lower line | a close under 600.41 | -6.27% | view re-cut lower |

## E. Due rows (DOCKET 12/14-12/16)

| Line | Row | State |
|---|---|---|
| 1420 | grade the frozen reconstitution list | **DONE tonight at a faithful reprint, not primary** (StockTitan's copy of Nasdaq's GlobeNewswire release, 20:00 ET 12/11; globenewswire.com and ir.nasdaq.com are STOPPED; www.nasdaq.com/press-release untested, not tried). Additions 4 of 4 (⚠️ Anthropic came by Fast Entry announced 12/3; whether that release preceded the 09:25 ET 12/03 freeze is not established); removals Alnylam, CoreWeave right, Nebius wrong; DexCom, Microchip, Old Dominion not predicted (INFERRED: the 101-125 retention leg QUBE said it could not check); Medline in. `AGENTS/QUBE/collection/reconstitution/2026-12/README.md` § GRADE 1; OBS-QUB-123. Please annotate the row. |
| 1624 | levels page rebuild after the 12/14 close | PROME's row; needs QUBE's 12/14 close routine first, which needs a QUBE session after 16:00 ET Mon (Will's window or a launch) |
| 1636 item (2), (3) | CHART_MARKS Status words NOTE (rows 18, 20) and Basis-cell words outside the header lists | PROME's row; seen, not acted on tonight (a ledger-header question for a QUBE session) |
| 1421 (12/22) | grade 2 | unchanged; primary sources (Nasdaq constituent list, Invesco holdings) |

## F. Broken or missing

None found tonight. `fetch.py price QQQ` works (640.57, flagged stale as a weekend read); FRED fredgraph CSV answered (one request, 20:45 ET). The fetch helper read StockTitan once (HTTP 200). No site refused. Skipped boot steps: `git pull` (brief); BOOT step 3 ledger reads and step 6 research-desk reads (no session since 12/11, nothing to update the view on); the close routine, positioning, options snapshot, stack and bands (no session; the next is after Monday's close).

## G. For Will

Nasdaq's year-end index reshuffle is out: CoreWeave and four others leave the Nasdaq-100 and Anthropic, GM, Hilton, Kimberly-Clark and Medline join, with index funds trading at Friday 12/18's close, the same day as December options expiry. QUBE's view of QQQ is unchanged since Friday's close (640.57): it still leans toward a re-test of about 608 by late February (55%), with sharp bounces along the way; the approved QQQ put-spread card would trigger on a close between 652 and 664, about 1.8% up. A QQQ close at or under 620 on 2/19, the date a February put spread would pay on, is about 28% by QUBE's rule, not the 55% that the 608 touch carries.

## H. COMPLETION — QUBE — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE/{STATUS.md, INSTRUMENT_VIEW.md, archive/STATUS_history.md, workbook/OBSERVATIONS.tsv, collection/odds/LINES.md, collection/odds/RESULT_2026-12-13_lineE.txt, collection/reconstitution/2026-12/README.md, collection/reconstitution/2026-12/sources/2026-12-13_announcement_reprint_stocktitan.md, outbox/2026-12-13_from-QUBE_line-e-and-recon-grade.md, inbox/ 3 items -> processed/}; AGENTS/TERRY/inbox/2026-12-13_from-QUBE_line-e-and-recon-grade.md; this memo
RESULT: Inbox drained (3 items, 0 left). DOCKET line 1420 graded at a reprint: firm calls 6 of 7, 3 of 5 removals unpredicted. Line E (2/19 close at or under 620) anchor 28.1% vs 55% for the 608.45 touch; card watch encoded through 12/31; view unchanged (call, levels, odds).
GAPS: the grade rests on a reprint, not Nasdaq's own page (primary hosts stopped); grade 2 (12/22) uses primary. Whether Anthropic's Fast Entry release preceded the 12/03 freeze is not established. No close routine tonight (no session since 12/11).
WILL_NEEDS: None.
FOLLOW-UP: annotate DOCKET line 1420 DONE; a QUBE session after the Mon 12/14 close (routine, bands, stack, THESIS re-anchor) before DOCKET line 1624's rebuild; line E is unregistered unless TERRY builds on it.
