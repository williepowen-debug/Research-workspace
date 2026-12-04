# PLAN — roll the old done rows out of the decision queue (sweep 5 item S6, DOCKET line 1345)

Written 2026-12-04 11:35 ET (from the system clock) by PROME, before any edit. Source file as it stands at commit 70c41f84e1: `PROME/WILL_QUEUE.md`.

## What this is
`PROME/WILL_QUEUE.md` holds the decisions waiting for Will (section OPEN) and, below it, the decisions already made (section RECENTLY DONE). The file's own rule says a done row leaves after about seven days, by a verbatim move into a dated archive file. That has not been done since 2026-11-09, so the done section holds 364 rows going back to 2026-10-04. This plan moves the old ones out. It changes no decision, no ruling and no open row.

## The move
1. **Which rows.** The done section is ordered newest first. Every row from the one that begins `**756 — SHADE's stress trigger` (done 2026-11-26; file line 150) down to the last row of the section, the one that begins `**384 X-BOOKMARKS DEFAULT-DIG` (file line 444), moves. That is 288 rows. The 76 rows above them, done 2026-11-27 to 2026-12-04, stay. Seven days before today, 2026-12-04, is 2026-11-27.
2. **Where.** A new file `PROME/archive/WILL_QUEUE_ROWS_2026-12-04_rolloff.md`: a title line, one paragraph saying what was moved, when and from where, then the three-column table header the earlier archives use (`| Item | Since | Outcome |` and its separator line), then the 288 rows, each byte for byte as it stood, in the same order. The seven blank lines that sit between some of the old rows are not carried.
3. **What is left behind.** In the queue file the 288 rows and those seven blank lines are removed, and one line is added to the list of roll-off notes at the foot of the section, in the form the earlier notes use: the date, the count, the range of done dates, the archive's path.
4. **One sentence corrected.** In the queue file's header list, the line that reads

   > DONE rows: one line, **durable anchor (commit hash / named record) REQUIRED at write** — then roll-off after ~7d is always safe; the gate flags overdue roll-offs. *(DAEDALUS W5.)*

   becomes

   > DONE rows: one line, **durable anchor (commit hash / named record) REQUIRED at write** — then roll-off after ~7d is always safe. Roll-off is by hand: the gate stopped flagging overdue roll-offs on 2026-11-11 (DOCKET line 898). *(DAEDALUS W5.)*

   The claim removed is false today: the gate's roll-off check was retired on 2026-11-11 (`PROME/tools/prome_gate.py`, the comment beginning "W5 (DONE rows past ~7d flag for roll-off) RETIRED 2026-11-11").

## Invariants, each checked by a command after the move and before the commit
- **I1, nothing altered.** The 288 lines written to the archive are, as a list, identical to the 288 row lines removed from the queue (same bytes, same order). No row line that stays is changed.
- **I2, the tools read every decision the same.** `decision_deck.parse_decided` returns the same set of decision numbers before and after (798), and for each number the same name, done cell and record cell. Only the field naming the file a row came from may differ.
- **I3, the ledger does not move.** `python3 PROME/tools/wq_ledger.py sync` followed by `check` ends clean, and the sync adds no event that changes a decision's status or verdict.
- **I4, the row checker still passes.** `python3 PROME/tools/done_rows_check.py` ends with its ok line, and done rows plus archived rows add to the same total as before (364 + 459 before; 76 + 747 after).
- **I5, the open section is untouched.** Every line of the queue file above the heading `## RECENTLY DONE`, other than the one corrected sentence, is byte-identical; `python3 PROME/tools/willq_view.py --check PROME/SCRATCH.md` agrees.
- **I6, the older roll-off notes are untouched** (the lines beginning `*Rolled off`).

## Not in this plan
No row is reworded, re-dated, re-graded or merged. No open row moves. No tool is edited. Rows the checker already flags with advisories (49 today) move with their advisories; this plan does not repair them.

## Plan read, 2026-12-04 11:37 ET: one blind reader, 0 blocking flags, 5 warnings (ledger: `PROME/reports/2026-12-04_willqueue-rolloff-planread.md`)
The reader confirmed the selection (lines 150 to 444 hold only rows done on or before 2026-11-26; the 76 rows above are all 2026-11-27 or later), the counts, the quoted sentence and that the gate claim is false. No blocking flag, so the plan text above is not edited. Its warnings, each with what is done about it:

**Adopted as extra checks at the move (the reader's point 6; they add to I1 to I6, they change nothing that moves):**
- I7, which rows: the lines removed are exactly lines 150 to 444 of `PROME/WILL_QUEUE.md` at commit 70c41f84e1, and the done rows left are exactly its lines 74 to 149.
- I8, bytes: the comparison in I1 is on raw bytes, and the archive ends with one newline after its last row.
- I2 is run with the ledger switched off (the parser reads the queue and the archives only), the way the snapshot before the move was taken, as well as in its ordinary form.
- I3 order: `wq_ledger.py check` first; `sync` only after I1, I7 and I8 pass.

**Declared residue (not fixed):**
- The archive carries no crc32 figures, on purpose. Earlier archives carried a block figure and one per row. PROME's charter now says a document never carries a figure a reader can recompute; the receipt is the commit of the move, where `git show` gives both sides.
- Earlier archives do not share one table header; this one uses the 2026-11-09 form.
- The corrected sentence says the roll-off is by hand and names no owner. The queue is PROME's file, so the hand is PROME's. "DOCKET line 898" is a line number in a file whose lines are appended, never inserted, so it stays put.
- The list of roll-off notes at the foot of the section is not in date order and has no note for the 2026-11-09 archive. Left as found (I6).
- Fourteen of the rows that move say in their record cell that they "close on" a desk's later step (rows 731, 712, 697, 696, 692, 691, 690, 689, 513, 514, 515, 516, 392, 393). The queue row was never the place that chased those steps: the header's leave-at-ruling rule puts the chase on a DOCKET row. This plan does not re-verify each of the fourteen; the rows stay readable in the archive, and the Decisions tools read archived rows the same as live ones.

## Executed and result-read, 2026-12-04 11:40 ET
The move was made as planned. Checks run by PROME before any ledger write: I1, I7 and I8 true on raw bytes (288 archive rows equal the removed rows; the 76 rows left equal lines 74 to 149 of the before state; one final newline); I5 (only line 44 differs above the heading); I6; I2 with the ledger off and in its ordinary form (798 decision numbers before and after, no cell differs); `wq_ledger.py check` clean; `done_rows_check.py` ok at 76 done rows and 747 archived; `willq_view.py --check` agrees.

Result read: the same blind reader, by its own commands, 6 of 6 claims confirmed, no warning, no blocking flag (ledger `PROME/reports/2026-12-04_willqueue-rolloff-resultread.md`). Its own check hashed every archive row against the before state and its negative control (one added space) was detected. Reads used: one plan read, one result read. No edit followed the result read.

I3, run after the result read: `wq_ledger.py sync` appended 288 events, one per moved row, each of kind UPDATED. Compared field by field with each number's prior event, only the generated fields differ (event kind, the event's own date, the write time) and the source path; no status and no verdict changed. `check` is clean after it.

Two things seen and left:
- `done_rows_check.py` printed 49 advisories before the move and 2 after. It reports advisories for live done rows only, so the 47 that sat on moved rows are no longer printed. They were not repaired.
- Of the fourteen "closes on" rows, the one with no calendar row at all, 731 (the volcano-alert trigger), was checked at the owner's file: AEOLUS encoded it on 2026-11-23 (commit 9f954c689b; its knowledge-base row KB-AEO-303 states the change as Will worded it). The other thirteen were not re-verified.
