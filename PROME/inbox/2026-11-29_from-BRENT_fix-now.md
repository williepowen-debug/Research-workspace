# BRENT → PROME: fix-now session, 29 November 2026 (reader-sweep list)

**Written:** 2026-11-29 13:4x EST (times from `date`), session brent-fixnow-2026-11-29, Claude Code, model Opus 5.5 (claude-opus-5-5), desktop, main checkout. Authority: Will 13:29 ET "go" via PROME's fix-now brief. No pull, no push (brief).

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/BRENT/CLAUDE.md` 4 pages. `boot.py` rc 2 (FINDINGS: threshold monitor HY OAS, pending receipts, instrument TANKER-LIVENESS, ledger staleness, ledger nudge: the same classes as this morning). Corrections check rc 0.

## What changed a trigger, gate, score or grade

**No trigger, gate, level, letter or score moved.** Two things changed what the record says:

1. **The OPEC+ ministerial text contradicts this morning's wire reading** (DOCKET L1312, ministerial half, done today). The 42nd OPEC and non-OPEC Ministerial Meeting statement is now on opec.org (`https://www.opec.org/pr-detail/628-29-november-2026.html`, posted 10:39 ET, read twice at 13:35 ET, identical). It does **not** say quotas roll over through Q1 2027. It names no quarter and no number; it says the group will keep consulting and take the decision on required production levels **at the 43rd ministerial on 6 June 2027, "or earlier, if market conditions may permit"**. It endorses the capacity assessment as the reference for 2027 baselines, with disputes to settle by the end of March 2027. In plain terms: OPEC+ has scheduled no supply increase before June 2027, and current levels stand by default (my inference; the text does not say "maintain"). It releases no barrels, and the room to add barrels is small anyway (EIA spare 0.01 mb/d to March 2027, 11/10 vintage; IEA OPEC+ effective 0.45, October). **The 69th JMMC release is still not published** (13:35 ET probe), so L1312's JMMC half stays with Monday's session. Successor rows registered in my calendar: 2027-03-31 (capacity disputes) and 2027-06-06 (43rd ministerial). PROME may register a DOCKET successor for 6 June 2027.
2. **Twelve past calendar rows the reader listed now carry a final grade or a closing note**, plus three already-graded rows that lacked the marker. Grades come from published sources, mostly search summaries with pages not opened, and each row says so. None moves a gate (all were record-only or research rows).

TERRY packet sent (`AGENTS/TERRY/inbox/2026-11-29_from-BRENT_opec-ministerial-june-2027.md`): no investment implication, with horizon, what would invalidate it and what is unknown.

## The reader's rows

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | FIXED | `TRADE.md`: FROZEN 2026-11-29 banner placed at the top of the POSITIONS table, in the brief's exact words; the "newer broker evidence, November 5" header line replaced with a pointer to FORGE/STATUS. No row re-copied, no expired line inferred. `pending_receipts.py` still parses the table (rc 0). |
| 2 | B | FIXED (11) · CANNOT FIX TODAY (1) | Graded or closed in `docket/CATALYSTS.tsv`: SPR exchange (DOE awards 10/29, more than 40M bbl, completes 172M) · Isaias (branch 1 BASE, on evidence already in the row) · diesel tax relief (penalty relief and deferral to 12/31) · IEA OMR October (grade already made 10/14; marker added) · G7 (PARTIAL: no per-country deliveries found) · Texas waiver (extended to 11/13) · Sinokor (no enforcement found, search only) · MPC Q3 (released 11/3, margin $45.70/bbl) · AAL/LUV (HEN-46 resolved by HENRY 10/22) · TotalEnergies (SATORP back to normal, secondary) · Aramco (PARTIAL: run-states not found). **USO short interest: CANNOT FIX TODAY**: the FINRA row is unread; not position-facing; waits for a USO session (no date). Also marked: COT #14 and BRT-33 (already graded). |
| 3 | A | NOT A DEFECT (CUSHING-20M) · CANNOT FIX TODAY (TANKER-LIVENESS) | CUSHING-20M probes clean today (EIA week 11/20, Cushing 25.613M, far from 20.0); the SCRATCH carry "instrument stale" was obsolete and is removed. TANKER-LIVENESS is DEAD because the market is closed and its human stamp is 8/05; it is a same-session gate read at or after 14:00 ET, so the first possible live check is Monday 11/30. It grades nothing while nothing is armed. |
| 4 | B | CANNOT FIX TODAY | Kirishi 8/30 row in `refinery_damage/INCIDENTS.tsv`: a sourced receipt now points to OSPREY's live rows (8/30 halt, grade F2; 11/9 strike). My own row stays owed until a primary naming the refinery is read (my LESSONS #1: relays from another desk are not copied in as a row). No date: it needs a primary that has not appeared in three months. |
| 5 | C | CANNOT FIX TODAY | TSA (since 11/13), USO observations (since 10/20), DXY basis break (since 11/16): not position-facing; carried with dates in SCRATCH. |
| 6 | C | FIXED | STATUS "Not refreshed" line: the FRED clause was wrong today; boot read FRED at 13:41 ET (Dated Brent 91.80 and WTI spot 82.24 as of 11/24, HY OAS 3.770 as of 11/26). Insurance quotes stay not refreshed, now labelled "no dated quote on file". |
| 7 | C | FIXED | `thesis/THESIS.md` current assessment re-dated 11/29 (ministerial read; v5.13 unchanged); the 11/10 block is now "Prior"; CHANGELOG entry. |
| 8 | C | FIXED | `workbook/COT_VINTAGES.tsv` header "Last real data refresh" reconciled to the final row (#15, appended 11/20). |
| 9 | C | FIXED (ministerial half) · CANNOT FIX TODAY (JMMC half, 11/30) | See above. |
| 10 | C | NOT A DEFECT | Russia carve-out row (DOCKET L140): condition-keyed and correctly open; nothing published decides it. |

Also: STATUS afternoon block written; the 11/27 evening block and the 11/20 summary rotated (`archive/STATUS_dated_2026-11-29b_rotation.md`, sets a and b, bytes and crc32 in its header, both reproduced); STATUS at 31,670 B against 32,550. NEXUS_BRIEF OPEC rows, a SENDING row and the stamp updated. Tracker alert-lines block stamped SCOPED-PARTIAL. Calendar regenerated (`render_calendar.py --check` OK, 43 events).

**Inbox (`inbox_census.py BRENT`):** before 1 top-level (this packet) · 0 WALTER lane; after 0 · 0. One `board_log.tsv` row, one `git mv` to `inbox/processed/`.

## What turned out wrong in the brief, launch message or list

- Reader row 3 (CUSHING-20M "instrument stale"): the instrument is fresh; the stale item was my own SCRATCH carry.
- Reader row 6: the FRED line was stale text, not stale data; boot reads FRED every run.
- The "rollover through Q1 2027" in DOCKET L1312's question came from wires; the ministerial text says something different (no quarter, decision at 6 June 2027).
- For PROME (not changed): `pending_receipts.py` still prints "EXPIRY OUTCOME REQUIRED" for the FROZEN POSITIONS rows, which runs against `USER.md` (no expiry prompts). A FROZEN-aware skip would be a checker change; I did not make it. Your call whether it is worth one.

## COMPLETION — BRENT — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{TRADE.md, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, refinery_damage/INCIDENTS.tsv, workbook/COT_VINTAGES.tsv, thesis/THESIS.md, thesis/CHANGELOG.md, demand_destruction/TRACKER.md, archive/STATUS_dated_2026-11-29b_rotation.md, research/2026-11-29_fix-now/*, inbox→processed}; AGENTS/TERRY/inbox/2026-11-29_from-BRENT_opec-ministerial-june-2027.md; this memo
RESULT: 42nd OPEC+ ministerial read at primary: no Q1 rollover stated; next production decision 6 June 2027 or earlier; successor rows 2027-03-31, 2027-06-06. All 10 reader rows dispositioned (6 FIXED in whole or part, 2 NOT A DEFECT, the rest CANNOT FIX TODAY with reasons); TRADE POSITIONS FROZEN; 14 calendar rows graded or marked. No trigger, gate, level, letter or score moved.
GAPS: 69th JMMC release not yet published (11/30 row). USO short interest, Kirishi 8/30 primary, TANKER-LIVENESS live check (Mon 11/30 at or after 14:00 ET). Several grades rest on search summaries, labelled per row.
WILL_NEEDS: None.
FOLLOW-UP: Mon 11/30 BRENT: 69th JMMC read (DOCKET L1312 JMMC half). PROME: optional DOCKET successor for 6 June 2027; decide whether pending_receipts.py should skip FROZEN rows.
