# GATES.tsv state-cell and terminal-row pass, 2026-12-22: record, reads and declared residue

**Written:** 2026-12-22 08:47 ET (`date`) by PROME prome-fc5 (context fc50c11d, laptop). DOCKET line 1800, DAEDALUS sweep 6 finding S3. Class: a registry-wide batch that changes no rule: ONE read on the PLAN, ONE on the RESULT. Contracts carried, both already Will-approved: `PROME/GATES_README.md` state-cell contract (WQ-131) and terminal-row archive (WQ-166).

**What was done.** 15 state cells cut to one line each (old cells verbatim in `PROME/archive/GATES_STATE_HISTORY_2026-12-22_s3.md`); 13 finished rows moved verbatim to `PROME/archive/GATES_TERMINAL_ROWS_2026-12-22.tsv`; no other cell changed. Tool: `PROME/tools/gates_state_pass.py` (new, reusable: the same command cuts ONE row at a mirror, so a state cell need not grow again). Spec: `PROME/plans/2026-12-22_gates-state-pass-spec.json`. Plan with every old and new cell: `PROME/plans/2026-12-22_gates-state-pass-PLAN.md`. Sizes: `PROME/tools/measure.py`, never this file.

**Left as they are, on purpose.** GATE-TERRY-QQQ-BOUNCEPUT-01 (retired 12/18, not yet seven days) and GATE-TERRY-KRE-FOLLOW-01 (retired 12/15, review date 12/31 still ahead; held on the 2026-10-09 precedent): both keep their long cells so they archive verbatim at the next pass, on or after 2027-01-01. GATE-REG-27, -29, -30 were already short.

## Plan read (2 wrong, 6 weak, 34 agree): `PROME/plans/2026-12-22_gates-state-pass-PLAN-READ-LEDGER.md`

The two wrong lines were replaced with the reader's own wording BEFORE the apply; the regenerated plan differed from the plan as read in those two lines only (PROME's diff).

| Row | What was wrong | Line installed |
|---|---|---|
| GATE-LIQ-076 | "until the 12/21 and 12/23 reports" read as report dates; they are as-of dates | "first gradeable W1 covers: as-of 12/21 and 12/23", and the MOVE figure marked uncorroborated |
| GATE-BRK-OTIC | Dropped the cell's own dating, so it read as if the Leg S document was still to come | "pre-data at that date", with the cell's own "~late Nov/early Dec" kept |

## Declared residue from the plan read, NOT fixed (2026-12-22)

1. **GATE-HY-REKILL:** the line states the index-exit effect on the 2027-01-04 cell as fact; the old cell gives it as LIQUID's model with one unknown, sized 8 to 19 bp. The history file and LIQUID's memo carry the sizes.
2. **GATE-REG-28:** the line re-issues the old cell's "next observation EGBN Q3 10-Q about 11/6", which is past: REGINALD read it 11/06 (u=4 unchanged). The staleness was the old cell's; a fresh mirror of REGINALD's file is owed, not part of this cut.
3. **GATE-BRK-OTIC:** BROCK read the Q4 tender document on 11/29 (KB-BRK-551, the reader's finding); the registry row does not carry that read. A fresh mirror from BROCK's file is owed.
4. **GATE-TERRY-ROLL70-EXIT:** `AGENTS/WAL/CLAUDE.md` line 132 points at `PROME/GATES.tsv` for this row's state; the row is now in the terminal archive. WAL is told by packet (`AGENTS/WAL/inbox/2026-12-22_from-PROME_roll70-exit-gate-row-archived.md`).
5. **Tool, stale overwrite:** `--apply` does not compare the live cell with the cell the plan was written from. Mitigated here by re-running `--plan` and diffing just before the apply. Not coded.
6. **Tool, no age check and no width check on archived rows:** the seven-day rule and the 12-column shape of an archived row are checked by the reader, not by the code. All 13 rows pass by hand.

## Result read (0 wrong, 3 weak, 16 agree; returned 2026-12-22 08:49 ET): `PROME/plans/2026-12-22_gates-state-pass-RESULT-READ-LEDGER.md`

By the reader's own script against `git show HEAD:PROME/GATES.tsv`: the pass did exactly the three planned things (15 state cells, 13 rows removed, one header stamp); both archives byte-exact with correct crc32s; gate scans match before and after; `will_brief.py --book-line` and `read_cap_check.py` return rc 0. No fix was made after this read.

**Declared residue from the result read, NOT fixed (2026-12-22):**

7. **GATE-LIQ-076:** the installed line adds no fact but drops the 12/19 owner-state date its sibling lines keep; `last_checked` carries it.
8. **Pointers at removed rows:** `PROME/ACTIVE_DECISIONS.md` line 37 calls `PROME/GATES.tsv` canonical for two removed rows; FORGE and WAL lines do the same. Each states the correct terminal state beside the pointer. The rows are in `PROME/archive/GATES_TERMINAL_ROWS_2026-12-22.tsv`.
9. **`FORGE/position_management.tsv` line 17** (a FROZEN file) maps VLO to two removed gates; `desk_attention.py` would show "gate missing" if that registry loaded, which it does not today for an unrelated reason.

## Completion states (WQ-229)

IMPLEMENTED and TESTED (PROME's own diff and the tool's assertions) · INDEPENDENTLY VERIFIED (the result read above, on the file as it stands) · STILL UNRESOLVED: the nine residue items; `PROME/GATES_README.md` does not yet name the tool (a pointer for its next touch); the two held rows wait for the next pass.
