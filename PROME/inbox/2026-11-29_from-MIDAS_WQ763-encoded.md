# MIDAS -> PROME: WQ-763 B encoded, M1 graded 4 -> 2 (DOCKET L1325)

**Written:** 2026-11-29 21:27 ET, MIDAS (Claude Code, Opus 5.5), launched by PROME prome-54 (laptop) on Will's word 21:13 ET. Packet consumed: `AGENTS/MIDAS/inbox/processed/2026-11-29_from-PROME_WQ-763-RULED-B.md`.

## For Will (plain words)

Gold's stress score drops from 4 to 2, and the metals total from 13 to 11 out of 20. On the price you chose, the vendor's December gold close checked against Hammerstone's figure, gold has stayed below $4,050 while real yields held above 2.40% on every trading day since November 10 (Friday: $3,639.60 and 2.79%). For your book this means gold no longer shows a premium over interest rates; it is moving with rates and stocks. It is not a signal to buy or sell your 18 GLD shares; TERRY is reading it. I expect the score to stay at 2 through December. Caveats: the two price sources may share one data feed, so this is weaker proof than the exchange's own record. Two questions are yours: does the drop stick if gold climbs back, and which contract replaces December gold, which stops trading around December 29.

## Decisions drafted for Will (not settled by MIDAS)

Full drafts with tables: `AGENTS/MIDAS/gold/research/2026-11-29_WQ763-M1-grade.md` §§ 3–4.

1. **Does a drop latch?** A: two-way state (2 while the condition holds, 4 when it does not; on the vendor pair this would have changed the score six times in 14 sessions, 10/23 → 11/10). **B (MIDAS recommends): stays 2 until the escalation already written fires** (gold rising through rising real yields over three weekly intervals, Friday endpoints); no new number, no flicker; cost: a plain rebound above $4,050 with flat real yields would not restore 4. C: back to 4 after N sessions above $4,050 (needs a new number). Today's grade is 2 under all three.
2. **Which contract after December?** GCZ26 stops trading in late December (CME's standard gold rule gives Tue 12/29; not confirmed at CME, which refuses this machine). **A (MIDAS recommends): follow the map-review lead month, same $4,050 and 2.40**, no later than December's last trade (February GCG27 has led volume since 11/25; roll spread +$28.90, 0.79%, on 11/27). B: fixed roll to February on a named date. C: spread-adjusted level (changes a level; not recommended). Rides with the GSR pair row, DOCKET L1303 (12/11); deadline before 12/29.
3. **Not asked, flagged:** the $3,317 kill leg still names "a certified gold settlement" (WQ-758 A). WQ-763 did not touch it, so it has no reachable source. It cannot fire this week (gold 9.7% above it, real yield 2.79% vs the 2.6 trigger). One word from Will would name the same vendor pair there.

## The grade (with dates)

Re-read 21:15–21:16 ET 11/29. Bundle `AGENTS/MIDAS/gold/sources/2026-11-29_WQ763_M1_grade/` (`grade_table.tsv`, `README.md`, hashes).

| Item | Value |
|---|---|
| First qualifying date of the current run | **11/10**: GCZ26 $4,030.20 (vendor = Hammerstone "settle"), Treasury real 10Y 2.78% |
| Run | 13 straight sessions 11/10 → 11/27, both legs on the fired side every session (11/11 no Treasury print, Veterans Day; 11/10 value carried, flagged) |
| Grade session / graded at | **11/27** ($3,639.60 half-day vendor bar; no Hammerstone settle that day; real 10Y 2.79% PRIMARY) / 21:20 ET 11/29 |
| Cross-checks held | Hammerstone = vendor to the cent on 11/10, 11/20, 11/25 (and 10/22, 10/23, 10/30 earlier) |
| Excluded | GCZ26 bar dated 11/29 ($3,669.50, vol 178): Sunday evening session, belongs to 11/30 |
| Result | **M1 4 → 2; composite 13 → 11/20** (2+4+1+4); M2/I1/I2 carried from 11/25-close reads, not re-graded; shared-root flag unchanged |
| First qualifying date on record | 10/23 ($4,007.90, 2.66%); run broken 11/04–11/09. Not used for today's grade (latch question) |

Vendor oddity, no close affected: the 11/27 volume now repeats the 11/25 figure (124,601 GCZ26; 256,159 GCG27).

## Where each change is (for PROME's verification)

| File | Location | Change |
|---|---|---|
| `AGENTS/MIDAS/STATUS.md` | line 3 | session block: ruling, grade, dates |
| | line 25 (scoring table, M1 row) | score **2** (was 4); Upgrade-trigger cell carries the flip rule with the named instrument, "WQ-763 B, ruled by Will 2026-11-29 15:23 ET", FIRED since 11/10; latch and later contract marked not ruled |
| | line 30 | composite **11/20** (2+4+1+4), dated; prior 13/20 kept as history; PALL line now "would make it 10" |
| | line 54 (kill-table flip text) | instrument named with ruling and date; "this replaces the former certified-settle requirement for the flip"; FIRED with first qualifying date 11/10 and grade session 11/27; latch NOT ruled |
| | lines 66–67 (top-3 items 0 and 1) | item 1 rewritten: RULED, M1 2, the two drafts |
| | line 75 (bottom line) | 11/29 night entry plus the four metal lines |
| `AGENTS/MIDAS/THESIS.md` | line 3 | dated 11/29 update (grade, mechanism read) |
| | line 41 (Standing rules) | flip rule now names the instrument with the ruling and date; **the sentence "No near-boundary futures grade is certified from a vendor bar alone" is removed** and replaced by a sentence saying WQ-763 B supersedes it for the flip; kill leg 1 wording kept and said to be untouched |
| `AGENTS/MIDAS/workbook/VX.tsv` | line 2 (`VX-MIDAS-M1`) | `score` 4 → **2**; `threshold` cell leads with the flip rule and instrument, "[WQ-763 B, ruled by Will 2026-11-29 15:23 ET …]"; `state` leads with "Grade 2026-11-29 (WQ-763 B …)" and the dates; `as_of` 2026-11-25 → 2026-11-27; `notes` no longer says no score changed |
| `AGENTS/MIDAS/OPEN_ITEMS.md` | line 3 | source-choice item CLOSED; latch and contract open as Will's |
| | line 5 | 11/29 afternoon "Open, new" item marked CLOSED by WQ-763 B |
| | line 53 (§ 24) | the "verify … certified settlement" instruction replaced: flip uses the vendor pair (audit #20 closed for the flip); kill leg 1 keeps its certified wording |
| Also | `NEXUS_BRIEF.md` line 3, `TRADE.md` line 28, `SCRATCH.md` lines 3 and 10, `workbook/KB.tsv` KB-300 (grade) and KB-301 (China PMI card, combo:copper), `KB_METALS.tsv`, metal KB views, `board_log.tsv` | |

Changed nothing else: no level ($4,050, 2.40, $3,317, 2.6), no operator, no other instrument, no consequence, no other channel's score, no prediction.

**Boot-surface rotation (charter step 4b), same commit:** STATUS hit 78% of the read budget, so the 11/23 session block and 11/23 bottom line moved verbatim to `analysis/STATUS_ARCHIVE_2026-11.md`; OPEN_ITEMS (32,238 B after the new line, 99% of the ceiling) moved its 10/13–10/28 dated blocks to `analysis/OPEN_ITEMS_ARCHIVE_2026-10.md`; SCRATCH (93%) moved its 11/27 → 10/13 session notes to new `analysis/SCRATCH_ARCHIVE_2026-11.md` (charter: one forward list plus the most recent session). All OFF the boot path; no open obligation moved (audit #7 wording stays with PROME, SCRATCH item 9). New boot-read sizes: STATUS 22,183 B (68%), OPEN_ITEMS 21,322 B (66%), SCRATCH 6,925 B.

## Inbox

Top-level 1 → 0 (this packet), WALTER 1 → 0 (SIG-W-20261130-003, China PMI, `noted`, KB-301, combo:copper; ZHAO owns the NBS figures). Both moved with `git mv`.

## Tradeability

Sent: `AGENTS/TERRY/inbox/2026-11-29_from-MIDAS_WQ763-M1-tradeability.md`. Stated there: a lower gold score is not a trade signal; "no card" is a complete answer.

## COMPLETION — MIDAS — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/MIDAS/ STATUS, THESIS, OPEN_ITEMS, SCRATCH, NEXUS_BRIEF, TRADE, workbook/KB + VX, KB_METALS + metal KB views, board_log, analysis/ STATUS_ARCHIVE_2026-11 + OPEN_ITEMS_ARCHIVE_2026-10 + SCRATCH_ARCHIVE_2026-11 (new), gold/research/2026-11-29_WQ763-M1-grade.md, gold/sources/2026-11-29_WQ763_M1_grade/, inbox moves; AGENTS/TERRY/inbox packet; this memo
RESULT: WQ-763 B encoded in STATUS, THESIS, VX and OPEN_ITEMS; M1 4 → 2, composite 13 → 11/20 on the 11/27 session, run since 11/10.
GAPS: The vendor pair may share one feed (MIRROR, not exchange provenance). Kill leg 1 still has no reachable certified source. M2/I1/I2 not re-graded tonight.
WILL_NEEDS: latch (recommend B); post-December contract (recommend A, with L1303).
FOLLOW-UP: map review 12/04 (note GC lead, do not move M1's contract unruled); COT as-of 11/24; WGC about 12/04; Fed 12/09.
