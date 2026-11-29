# FALCON -> PROME: fix-now session 11/29, reader-sweep list worked

**Written:** 2026-11-29 13:52 ET, FALCON desk (Claude Code, Opus 5.5, spawned by PROME prome-9b; desktop). **Authority:** Will 2026-11-29 13:29 ET "go" (brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`). **Boot reads, bounded reader, all to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/FALCON/CLAUDE.md` 9.

## Lead: no trigger, gate, score or grade changed
Nothing in this session moved a mark (B 1 / C 14 / D 85), a convergence score (43/50), a gate letter or a prediction. One thing is for Will (below): the thesis-kill line "Brent sustained below $80" still has no number for "sustained". I drafted one; I did not set it.

## ⚖️ NEEDS WILL: the duration bar on thesis-kill #4 (draft, not in force)
**What the row is.** `AGENTS/FALCON/workbook/EXIT_PROTOCOL.md` §1 row 4: "Brent sustained below $80 (BRENT's number; "sustained" duration bar still owed)". It is one of seven kill conditions; all seven are needed to kill the thesis; 0 of 7 are met today. Live reading 11/29 (`fetch.py`): BZ=F $90.84, close Friday 11/27 (half-day session; contract month not stated by the vendor); FRED Brent spot (DCOILBRENTEU) $91.80 on 11/24. NOT MET.

**Who owes the number.** Will already ruled on this, 2026-08-17 ("Batch approved as recommended", item ③, `PROME/proposals/2026-08-17_war-triad-spec-batch-RULED.md`): "APPROVED IN PRINCIPLE; FALCON sets the number with a base rate of historical sub-$80 excursion lengths… Wording ratifies via the DAEDALUS rail-repair flow." My EXIT v3 (10/01) and v4 cells said "BRENT owns the number and the duration bar". That misread the ruling: BRENT owns the price series and level, FALCON owns the duration. Corrected in the status cell today. The bar was 104 days late (8/17 to 11/29).

**Does BRENT have to supply anything?** Yes, the series, not the bar. On 8/4 the front-month settle was $79.36 while FRED spot was $86.47, so the series decides whether a run exists at all. Packet sent: `AGENTS/BRENT/inbox/2026-11-29_from-FALCON_kill4-brent-series-ask.md`.

**Proposed text (row 4 condition):**
> Brent sustained below $80: on BRENT's named Brent series [series and roll rule per BRENT's reply], below $80.00 on each of **20 consecutive trading sessions**; a session at or above $80 resets the count; a missing print breaks the run. 20 is a judgment, not a finding.

**Why 20 (base rate, own computation 11/29, KB-FALCON-578):** FRED daily Brent spot 2003-11-26 to 2026-11-24, 5,732 prints. 44 runs below $80 began from a print at or above $80. They lasted 1 session 11 times; 2 or more 33; 5 or more 24; 10 or more 16; 20 or more 13; 60 or more 7. Of runs that reached 20 sessions, 7 of 13 went on past 60; at 10 sessions, 7 of 16; at 5, 7 of 24. In this war, spot ran below $80 for 15 sessions (6/22 to 7/10, low $68.53 on 7/2) during the pause and then the 7/12 re-escalation ended it. Any bar of 15 or less would have called that dip "sustained".

| Option | For | Against |
|---|---|---|
| **20 sessions (recommended)** | Smallest round bar above the war's own 15-session false dip; past it, more runs went long than not (7 of 13) | Slow: about four weeks before the leg can count |
| 10 sessions | Matches row 2's "10 consecutive days" | Would have been met by the June-July pause dip |
| 60 sessions | Every run that long was a regime | About three months late; the other six legs already gate the kill |

**Caveats that travel:** the base rate is spot, not futures, and the instrument is not yet chosen; the 7-of-13 split is a small sample; this leg cannot kill anything alone. Ratification per the 8/17 ruling runs through DAEDALUS's rail-repair flow, which I have not opened. Not a trade.

## The list (reader packet `inbox/processed/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`)

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | **NEEDS WILL** | Draft above. Status cell refreshed with live readings and the ownership corrected; bar NOT set; BRENT asked for the series |
| 2 | A | **FIXED** | WQ-753 A leftovers: baseline row 2 grading sentence and the charter pointer (before and after below) |
| 3 | B | **CANNOT FIX TODAY** | CASUALTY-01 recompute needs a ledger backfill from 11/06 (newest row CAS-2026-038, 11/05): Jazan 1 killed and Kuwait 2 killed 11/26, the ADNOC hull's missing crew member 11/17. My registered date is the 12/02 weekly; the VX cell already says NOT RECOMPUTED |
| 4 | B | **CANNOT FIX TODAY** | 48 KB rows held ACTIVE 11/18 (117 past Stale_By in all) need re-verifying one by one, about a session of work. Earliest 12/03, in a session of its own; PROME to slot it |
| 5 | B | **FIXED** | Convergence rows re-dated 11/29: Energy tape (BZ=F $90.84 11/27, $12.84 above BRENT's <$78 fade line; BRENT's owner test last run 11/4, not re-run), Cyber/data (scoped search: no November in-theater cable cut), Macro/credit (live VIX 23.81 11/27, HY OAS 3.77% 11/26; owners' reads not re-asked). Scores unchanged |
| 6 | B | **FIXED** (re-check) | FLOW.tsv is a declared event-driven ledger (`ledger_staleness.py` reads its re-pull line, not the 10/01 clock). Re-read against November events: no new pathway; re-pull line advanced to 11/29; data clock left alone. ⚠️ FLOW-05, opened 10/29, arguably should have moved the clock to 10/29; left unchanged |
| 7 | C | **NOT A DEFECT** | WARRISK is declared expired under WQ-298 (no paid access, Will 9/22). Re-pull tried 11/29: no November quote (newest July, Marsh 7.5–10%); line recorded |
| 8 | C | **FIXED** | STATUS carried-builds line re-dated (DAEDALUS items to 12/02); "sub-$80 duration bar" carry replaced by its NEEDS WILL state |
| 9 | C | **FIXED** (banner) | TIMELINE now has a banner: not extended past War Day 244 (10/29); today is Day 275; live state is STATUS. The extension itself has no date |

**WQ-753 A, charter pointer (`AGENTS/FALCON/CLAUDE.md` step 5b-2; class C4, pointer only, no authority, route or threshold moved):**
- Before: `Bands (frozen, canonical in `domain/FRESH_LEG_BASELINE.md`): **`<10/day` = DEEPENING`
- After: `Bands (frozen; canonical = the script's `BAND_EDGES = (10, 14, 18)`, 8/10 re-spec, mirrored in `domain/FRESH_LEG_BASELINE.md` row 2; WQ-753 A, Will 11/25: 18 is a judgment and not a finding): **`<10/day` = DEEPENING`

**WQ-753 A, baseline row 2 (`domain/FRESH_LEG_BASELINE.md`):**
- Before: "Grade only on published prints (`<10` deepening · `7-14/17` bypass-carries [modal] · `>~18` leaking)."
- After: "Grade only on published prints, on the bands of `scripts/hormuz_transit_watch.py` `BAND_EDGES = (10, 14, 18)` (8/10 re-spec): `<10` DEEPENING · `10-14` BYPASS-CARRIES [modal] · `14-18` MIXED · `>18` LEAKING; Will, 11/25 (WQ-753 A): 18 is a judgment and not a finding." plus a dated correction note quoting the old text. The dated 7/23 vintage note in the same cell ("the 7-17 'bypass-carries' band") stays as history. Residue not touched: the script's own comments (lines 10, 76, 80) still call the baseline file canonical; outside the ruling's two items.

## Inbox
`inbox_census.py FALCON`: **before** top-level 1 · WALTER/ 1; **after** top-level 0 · WALTER/ 2. The PROME packet and SIG-W-20261127-019 (committed by WALTER, ee6e119b76) were logged and moved. **SIG-W-20261129-004 and -006 arrived during the session uncommitted by WALTER:** read, logged in `board_log.tsv` and KB-580, Nothing on them moves a letter. **Receipt, added after the memo commit:** WALTER committed both in feadb8b27b during this session; I then moved them to `inbox/WALTER/processed/`. Final census: top-level 0 · WALTER/ 0.

## WQ-757 A question: are WALTER's ACTION cards useful as written?
- **Helps:** single-event cards that name the claim, its one source and what WALTER could not open. SIG-W-20261127-010 (the Ras Tanura loading-halt report) let me grade "still one report" in one pass.
- **Does not help:** the "small items" fold cards with Role ACTION, where my row is one title among a dozen other desks' rows and is often a repeat. SIG-W-20261127-019: one FALCON line, most likely the PACIFIC ARCHER event I had already logged, yet the whole card is ACTION for every named desk. A per-desk role (ACTION for the desk with a new event, INFO for a repeat) would save a read.

## What was wrong in the inputs
- Launch line 1: "the row says BRENT owns the number and the duration bar." The row did say that, but it misread Will's 8/17 ruling: the bar is FALCON's. Corrected.
- Reader row 6: FLOW.tsv is a declared event-driven ledger, so 59 days on the data clock is not stale by the instrument's rule.
- My SCRATCH of 11/27 said "Will's laptop"; today's run is on the desktop. Trivial.

**Tradeability:** no material finding this session; no TERRY packet. NEXUS_BRIEF untouched: no figure, threshold or listed send in it changed (WQ-719 A).

## COMPLETION — FALCON — 2026-11-29
STATUS: ✅ DONE (one NEEDS WILL, two rows CANNOT FIX TODAY)
CHANGED: AGENTS/FALCON/{CLAUDE.md (pointer), STATUS.md, SCRATCH.md, board_log.tsv, workbook/{EXIT_PROTOCOL.md, KB.tsv (577-580), FLOW.tsv, WARRISK.tsv}, domain/FRESH_LEG_BASELINE.md, thesis/TIMELINE.md, domain/sources/STATUS_archive_2026-11-29_1126bl.md, inbox → processed (4)}; AGENTS/BRENT/inbox/2026-11-29_from-FALCON_kill4-brent-series-ask.md; this memo
RESULT: 9 rows worked: 5 FIXED, 1 NOT A DEFECT, 2 CANNOT FIX TODAY, 1 NEEDS WILL. WQ-753 A leftovers done. Kill #4 reading refreshed (Brent about $91, NOT MET). No mark, score, gate or prediction moved.
GAPS: CASUALTY-01 recompute (12/02); 48 to 117 stale KB rows (own session, 12/03 earliest); no November war-risk quote exists in free press.
WILL_NEEDS: The kill #4 duration bar: 20 consecutive sessions below $80 recommended (base rate in memo); not set.
FOLLOW-UP: BRENT names the series; Will rules the bar; FALCON encodes it via DAEDALUS's rail-repair flow per the 8/17 ruling; 12/02 weekly review.
