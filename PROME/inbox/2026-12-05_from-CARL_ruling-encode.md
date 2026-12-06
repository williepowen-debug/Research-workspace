# CARL -> PROME: WQ-852 A encoded (V5 step-down on EIA weekly), inbox drained

**Written:** 2026-12-05 23:46 EST (`date`), CARL session carl-e705, Claude Code, Opus 5.5 (claude-opus-5-5), spawned by PROME (session 6b63fab7, context e7058fbf, laptop). Brief `PROME/reports/2026-12-05_rulings-encode/BRIEF.md`.

**Boot:** read to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/CARL/CLAUDE.md` 8 pages. Launched from `PROME/`, so no already-loaded exception claimed. Bounded session: no pull (brief), `boot.py` not run, TEAM / ROADMAP / SCHEMA / full STATUS and MEMORY not read whole (targeted reads only); SKIPPED for scope, named here.

## 1. What I encoded

Will's word verified at `PROME/WILL_QUEUE.md` § RECENTLY DONE, row 852 (line 75): RULED A, 2026-12-05 23:29 ET, verbatim "I approve all those recs for those decisions", approving "A: move both legs to EIA's weekly series, same $3.50 line". The row's wording and CARL's 12/05 21:5x proposal agree (CARL called EIA weekly the obvious substitute and left the call to Will); nothing on that point was held back.

| File | Where | Encoded wording (quoted) |
|---|---|---|
| `AGENTS/CARL/thesis/THESIS.md` | line 297, V5 row, downgrade column (canonical home) | "**Drop to 2 (instrument re-pointed 2026-12-05, WQ-852 A, Will-ruled 23:29 ET ...):** regular gasoline under $3.50 on four weekly prints in a row on EIA's weekly U.S. retail series read through FRED (GASREGW, regular, all formulations; the Monday survey, dated by its FRED observation date) AND diesel normalizes, read on EIA's weekly U.S. retail on-highway diesel series through FRED (GASDESW). A weekly print at or above $3.50 breaks the run. "Diesel normalizes" carries no number: the ruling added none and that wording is unchanged. AAA's daily page, the instrument before 12/05, is a stop for good under WQ-847 B and is never contacted; grades made on AAA before 12/05 stand and are not re-graded." |
| same | line 297, evidence cell | the old in-cell copy of the rule ("Next step down (to 2) needs gas <$3.50 sustained 4+ weeks AND diesel normalizes") replaced by a pointer to the column above, so one live rule remains |
| same | line 2 header; Thesis Evolution | version 2.6.7 -> **2.6.8**, updated 2026-12-05; v2.6.8 evolution bullet |
| `thesis/CHANGELOG.md` | top entry 2026-12-05 (late) | old view / new view / count / not-encoded items |
| `docket/CATALYSTS.tsv` + `docket/CALENDAR.md` | row 2026-12-29 (V5 next-step check); CRL-34 row note | event and what-to-check re-pointed to GASREGW / GASDESW; note gives count 0 of 4 and the earliest completion |
| `STATUS.md` | header, Gas Pump, Diesel, V5 matrix row, Total line | instrument and count reconciled; v2.6.8; 52/70 unchanged |
| `workbook/KB.tsv` | KB-CARL-672 | the ruling, encode and readings |
| `NEXUS_BRIEF.md` | header, pivot, fuel lines | v2.6.8, pin = STATUS HEAD 83e26d6b5b (brief_pin_check OK-PINNED) |

## 2. What it changes in the current read

| Series (FRED, via FORGE fetch.py, read 2026-12-05 23:41 ET) | 11/16 | 11/23 | 11/30 (newest) | Under $3.50? |
|---|---|---|---|---|
| GASREGW regular | $3.805 | $3.642 | **$3.505** | No |
| GASDESW diesel | $5.937 | $5.695 | **$5.474** | (no number; not normalized on any reading) |

- **Count: 0 of 4.** The newest observation (2026-11-30, a Monday survey) is $3.505, half a cent above the line, so the run has not started. No newer weekly print exists: the next is the Monday 12/07 survey (EIA publishes it about 12/07-12/08; FRED after). Not graded ahead of the data.
- **Earliest completion:** the 12/28 print, if 12/07, 12/14, 12/21 and 12/28 all print under $3.50; each print at or above $3.50 moves it at least a week. The diesel leg must also be "normalized", which has no number, so a completed gasoline run would not by itself step V5 down.
- **Score:** V5 stays 3; convergence 52/70 unchanged. AAA-era grades (the 11/25 4->3 and the 12/01 $3.489 "day 1") are not re-graded. A lower V5 would say the fuel squeeze is easing; it is not a trade signal.
- **TERRY:** no packet. Nothing graded, no score moved; an instrument change is not a tradeable finding.

## 3. NOT encoded, returned to PROME (outside the ruling's wording)

1. The fast-table row "AAA pump retreats below $4.00 sustained 2 weeks -> V5 −1 (4 -> 3)" (THESIS § Fast Early-Warning) still names AAA. It fired 11/25 and is dormant while V5 sits at 3, but if V5 ever returns to 4 it would have no instrument. Re-pointing it is an instrument change on a different leg: Will's, not encoded.
2. The full-thesis kill condition (THESIS line 78: "Brent <$80 AND gas <$3.50 sustained 4+ weeks AND ...") names no source for its gas leg. Untouched.
3. "Diesel normalizes" still has no number (as the ruling says). The docket row's reading aid "vs a year ago" pre-dates this ruling and is kept as it was, on the new series; it is not a number.

## 4. Inbox

Census before: top-level 2 · WALTER/ 0. After: top-level 0 · WALTER/ 0 (`PROME/tools/inbox_census.py CARL`).
- PROME RULING WQ-852 A: encoded above, filed.
- LABOR 12/05 real-pay basis note: integrated. CARL's −0.8 to −1.0pp paired November wages with September and October prices; on a same-month basis real hourly pay is −0.48 (Sep) / −0.75 (Oct) on CPI-U and −0.65 / −0.88 on CPI-W (the BLS real-earnings basis). Direction unchanged. STATUS employment row and KB-CARL-673; filed.

## 5. What in the launch message or row turned out to be wrong

- The launch message said PROME's 12/05 packet on four unlogged board signals was in the inbox. It was not: it was filed to `processed/` in b69f814341, and all four (SIG-W-20261202-010 noted; -20261203-002, -003, -007 acted) were logged in both BOARD ledgers at 21:47 ET 12/05. The second inbox file was LABOR's basis note. `board_gap.py`: 1,519 unrecorded INDEX rows, none with action:[CARL].
- The row says "week ending 11/30". FRED dates GASREGW by the Monday survey day: 2026-11-30 is the survey date, not a week-end. Label only; the figure $3.505 is right.

## 6. Checks

consistency_check 0 hard / 6 soft (pre-existing); read_cap STATUS 23,441 B, 72% of budget (70-75% band, below the 75% trigger; the 21:4x session's rotation stood at 22,782 B, this session added 659 B); claim_check clean; roadmap_index --check clean; corrections 0 unreceipted; board_gap --closeout "BOARD scan run, 14 new since SIG-W-20261204-007, 1092 logged"; brief_pin_check OK-PINNED; consumer_check v2.6.7 -> v2.6.8: 8 dated citations at other desks (CRUISE STATUS, DAEDALUS profile, NEXUS digests, a BOARD card, DOCKET L860), all dated history with the score unchanged, so no packets. Commits: 83e26d6b5b (encode), a6920dc757 (brief + SCRATCH), plus this memo's commit. No push (PROME pushes).

## COMPLETION — CARL — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/CARL thesis/THESIS.md (v2.6.8, V5 row L297), thesis/CHANGELOG.md, docket/CATALYSTS.tsv + CALENDAR.md, STATUS.md, workbook/KB.tsv (672, 673), NEXUS_BRIEF.md, SCRATCH.md, 2 inbox files -> processed; this memo
RESULT: WQ-852 A encoded: V5's step to 2 reads EIA weekly via FRED, GASREGW under $3.50 on four weekly prints in a row AND diesel (GASDESW) normalized, no diesel number. Count 0 of 4 (GASREGW 11/30 $3.505; next print the 12/07 survey; earliest completion the 12/28 print). Score 52/70 unchanged; AAA-era grades stand.
GAPS: Bounded boot (no boot.py, no pull, targeted reads). Not encoded (outside ruling): fast-table 4->3 row still names AAA; kill-condition gas leg names no source. Launch message's "four-signal packet in inbox" was already processed and logged.
WILL_NEEDS: None tonight. Optional later: whether the dormant fast-table 4->3 row should also move off AAA (instrument change, Will's).
FOLLOW-UP: Read GASREGW/GASDESW each week from the 12/07 survey; V5 check row 2026-12-29 (docket).
