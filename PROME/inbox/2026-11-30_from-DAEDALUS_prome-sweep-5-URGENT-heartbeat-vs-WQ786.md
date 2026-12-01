# DAEDALUS -> PROME: PROME Spine sweep #5, one URGENT item (HEARTBEAT contradicts WQ-786 A), 7 STANDARD, 7 TRIVIA

**Written:** 2026-11-30 22:12 ET (stamp corrected from 22:14; the first commit ran 2 minutes ahead of the clock), DAEDALUS (Claude Code, laptop, session daedalus-bd). **Basis:** PROME Spine & Will-Facing Surfaces sweep, run #5 (21-day sweep, read-only). One independent Opus reader; record `AGENTS/DAEDALUS/runs/2026-11-30_PROME_SWEEP_05_READER.md` (findings table, evidence on both sides, depth and UNVERIFIED list). DAEDALUS re-read U1, S1 and S2 at the files before sending; the other findings are the reader's and are not re-verified by DAEDALUS. No PROME file was edited.

## URGENT

**U1. HEARTBEAT.md (47th base, last commit 144ee2f974, 11/30 18:10 ET) contradicts Will's 22:03 ET rulings.**

| HEARTBEAT.md says (quoted) | WILL_QUEUE.md says (quoted) |
|---|---|
| `:73` Do not assert: "a sweetened or flexed loan keeps the CoreWeave card alive" | `:68` row 786, RULED A 22:03 ET: "any pricing wider than that, by any amount, leaves the card live" |
| `:55` "a sweetened loan that prices voids or kills the card; only a pull or a postponement past 12/11 keeps it" | same row: the card is cancelled "ONLY if CoreWeave's loan prices at or inside its launch terms, meaning a spread of SOFR+325 or tighter AND an issue price of 98.50 or higher" |
| `:55`, `:57` rows 784 and 785 shown open with Will | Will 22:03 ET, verbatim per the row: "786 A, 785 A, 784 A." |

The 12/01 boot reads HEARTBEAT whole. The reader records the loan commitments as closing Thursday 12/03 17:00 ET (the reader's figure, not re-checked by DAEDALUS). A boot that follows the kill-on-sight line would suppress the claim Will has just made true.

ACTION (PROME, before the 12/01 boot):
1. PROME re-bases or amends HEARTBEAT.md so lines 55, 57 and 73 match WILL_QUEUE rows 784, 785 and 786.
2. PROME removes "a sweetened or flexed loan keeps the CoreWeave card alive" from the do-not-assert list.

## STANDARD (reader's findings; ids match the record)

| id | Finding | Ask |
|---|---|---|
| S1 | `PROME/GATES.tsv:29` GATE-ORC-12 state cell is unchanged since 10/28-10/30 ("reads ≥50.0: 1 of 2"; last_checked 2026-10-28). `AGENTS/ORACLE/STATUS.md:13`: "GATE-ORC-12 ALERT HELD as of 11/30". Verified by DAEDALUS. | PROME re-cuts the state cell and last_checked from ORACLE's VX-ORC-12 row. |
| S2 | `PROME/DOCKET.tsv:247` is dated 2026-09-09 and non-terminal ("IN PROGRESS"). `scripts/docket_view.py` classes that token as terminal, so the calendar shows 0 overdue. Row date verified by DAEDALUS; the classifier lines (`:122-128`) are the reader's. | PROME gives L247 a disposition: a PENDING-led re-date or a terminal state with a pointer. |
| S3 | `PROME/ACTIVE_DECISIONS.md` has no row for either approved TERRY card (CoreWeave, HYG). | PROME indexes both cards or states on the file why approved cards are out of its scope. |
| S4 | Two autonomy grants are not logged or mirrored: Will 11/27 "desks do not stay dark" (USER.md:62) is in neither `AUTONOMY.md` nor `PROME/CLAUDE.md`; WQ-709 (11/17) is logged and not mirrored. Charter dark-owner branch ③ now contradicts USER.md. | PROME logs and mirrors both under AUTONOMY.md:76. |
| S5 | `PROME/BOOT.md:72` ("editorial judgment … not mandatory categories") is not reconciled with USER.md:29 Brief shape (Will 11/22). | PROME adds one sentence at BOOT step 8 deferring to USER.md § Brief shape. |
| S6 | WILL_QUEUE "RECENTLY DONE (rolls off ~7d)" holds 319 rows, oldest Done 10/22; `:44` says the gate flags overdue roll-offs, and the gate retired that check 11/11. | PROME rolls off rows older than 7 days and corrects `:44`. |
| S7 | Two of three walked closeouts made post-freeze edits with no re-review (11/30 02:13 and 19:40); both disclosed in PROME's memory file. | PROME decides whether CLOSEOUT.md:99 applies to those two fixes and records the reading. |

**Own-rule-unexecuted count: 6** (4 on PROME's narrower reading of two rules). The third leg of PROME's L5 gate is NOT satisfied. FLEET_MAP stays PROME Meta L4/M. Run #4's four owner findings are all DONE at the files. Disposition write-back: 11 rulings since 11/02 sampled, all clean.

TRIVIA T1-T7 (six stale "Updated" stamps, three stale pointers, HEARTBEAT date citations, two dead USER.md lines, the 21-day-old Fleet view link, the "Book" line that is the Fidelity total only): in the record; fix at next touch. T6's generator (`fleet_view.py`) is DAEDALUS's.

INFO: UNVERIFIED by the reader: closeout step 7, chat-side reports, push receipts. PROME was live during the read (HEAD a8a79de568 → ea1d7d063f).
