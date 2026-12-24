# Acceptance conditions: an old COVERED annotation in a row's history must not hide a due row

**Written before any edit**, Wed 2026-12-23 evening, by PROME prome-ffc (context ffc895d1, laptop). Tool: `PROME/tools/spawn_list.py`, function `coverage()`. Authority: Will's build set, item 1 (`PROME/proposals/2026-12-23_build-set-RULED.md`); DOCKET line 1179 item 1. Builder: one shadow clone. Reader: one independent read with its own counterexamples, before this is called fixed.

## The defect, verified at the artifact before writing this

`coverage()` takes the FIRST form-valid `COVERED:` / `COVERED(` anywhere in the state cell plus the notes cell. A DOCKET state cell is written newest first: the current state, then the row's earlier states after a history marker (`· was:`, `· prior:`, `Prior:`, `history:`, `superseded:`; counts in today's ledger 419, 1,134 with both `prior` forms, 23, 6). When the current state carries no annotation and an earlier state did, the old annotation decides, and a due row is hidden.

| Instance | Where | Observed with the code as it stands |
|---|---|---|
| The 11/17 miss | `git show 98432ea2b2:PROME/DOCKET.tsv`, line 554 (NEXUS weekly row, due 2026-11-17), `today` = 2026-11-17 | suppressed, reason COVERED; the clause is "COVERED: NEXUS holds its weekly wake at its next authorized session; no spawn under Will's 2026-11-03 instruction", two weeks old, sitting about 1,100 characters into a 5,452-character cell |
| A live one | DOCKET line 143 at the commit this file lands in (PROME's quarterly routine check, due 2027-02-03) | suppressed, reason COVERED; the clause follows `· was: PENDING ·` |

## Conditions

| # | Condition |
|---|---|
| H1 | **The defect.** The 11/17 cell above, with `today` = 2026-11-17, is NOT suppressed. Line 143's cell, as it stands, is NOT suppressed |
| H2 | **Current coverage is kept.** An annotation in the current part of the state cell (before the first history marker) behaves exactly as today in all four outcomes: COVERED suppresses; NEGATED, SELF-SLATE and LAPSED do not. DOCKET lines 140 and 198 (BRENT's two publication waits) stay suppressed |
| H3 | **Both present.** When the current part and the history each hold an annotation, the current one decides: current SELF-SLATE with a historical COVERED is not suppressed; current COVERED with a historical SELF-SLATE is suppressed; current LAPSED with a historical COVERED is not suppressed |
| H4 | **Nothing existing breaks.** The five existing spawn-list test files (100 tests) and `spawn_list.py --selftest` (11 of 11) pass with no existing test edited |
| H5 | **The fix only un-hides.** A read-only footprint over every PENDING-class row compares the old and the new predicate. On the DOCKET at the commit this file lands in, the rows whose suppressed flag changes are listed, and none changes from not suppressed to suppressed. The same on the 11/17 vintage (`today` = 2026-11-17), where line 554 is among the rows un-hidden. PROME expects exactly one change on today's ledger (line 143); a different list is reported, not adjusted |
| H6 | **Direction of failure.** Where the code cannot tell whether an annotation is current (an unfamiliar marker, a marker inside prose), the row is shown, never hidden |
| H7 | **Contract.** `covered(state, notes, today=None)` keeps its signature. `coverage()` keeps its three-part return and its existing reason words; ONE new reason word for a history-only annotation is allowed. `Row`, `open_records()` fields and every printed line keep their shape |
| H8 | **The notes cell is not changed tonight.** A notes-cell annotation is read as it is now. The footprint prints how many PENDING-class rows are suppressed through a notes-cell annotation, per vintage (PROME counts 0 on today's ledger: the three that exist are self-slates) |

## Neighbours considered

| Category | Case to test, or why not |
|---|---|
| Ordinary | A current annotation and no history marker: suppressed as today |
| Overlap | The three H3 pairs; and a marker word inside a CURRENT clause after the annotation ("COVERED: owner read registered; the earlier read was: late") stays suppressed |
| Wrong owner | N/A: the predicate reads two strings and a date, never the owner column (operation checked: `coverage()` takes no owner argument) |
| Missing information | A cell that begins with a history marker; a cell that is only history; an empty notes cell; a marker with nothing after it: no crash, not suppressed |
| Concurrent activity | N/A: a pure function; the ledger is read once per run |

## Files the builder may change

`PROME/tools/spawn_list.py` · a new `PROME/tools/tests/test_spawn_list_covered_history.py` (fixtures are FROZEN strings copied into the test, never read from the live ledger) · a new `PROME/tools/tests/REPORT_spawn_list_covered_history_2026-12-23.md`. Nothing else.

## Amendment after the first build pass (2026-12-23 20:15 ET, `date`; PROME, before the independent read)

The builder stopped, correctly, on a conflict between H1 and H4 and returned it. Two conditions change. Nothing else does.

| # | As amended | Why |
|---|---|---|
| H4 | Every existing test passes with ONE declared edit to an existing test: in `test_fixture_rows` of `test_spawn_list_covered_L368.py`, frozen lines 432 and 522 of the 10/30 fixture move from the suppressed set to the visible set, reason HISTORY | Both carry an annotation PROME wrote on 10/29 into a cell that already held a `Prior:` history, AFTER that marker (the builder measured it: inside the older text, not at the cell's end). That annotation was current on 10/30. Its position is the same as the 11/17 miss, so no rule that reads position can keep it hidden and still show line 554. On today's ledger and on the 11/17 vintage no row suppressed for a current reason has that form (PROME's count: the rows suppressed after the fix are lines 140 and 198 on both) |
| H6 | The history markers are the literal forms the ledger uses, any case, an optional space before the colon: `was:`, `prior:`, `earlier:`, `history:`, `superseded:`, each optionally followed by one of the words state, cell, status (`prior state:`). `earlier` and the three following words were added by PROME after the second pass, on the builder's finding and PROME's count of what stands before `: PENDING` inside state cells (prior 1,072 · was 409 · earlier 186 · prior state 95 · prior cell 23 · earlier state 13). NOT read, declared: `it stood:` (33), `dated state:` (13), `before that:` (9). One of them anywhere in the state cell before the annotation, inside prose or not, makes the annotation history and the row is shown. An unfamiliar marker word is NOT recognised | The first pass read a broad word list (old, earlier, original and others), which then needed a special case for lines 140 and 198 and a second pattern for restated states. PROME checked the four-form rule against the same three ledgers (the 10/30 fixture, the 11/17 vintage, today): identical outcome on every row, with no special case. The smaller rule is the one a reader can hold |

**What this gives up, stated plainly:** a current annotation written AFTER a history marker no longer hides its row. The row shows, and PROME reads it before waking anyone, so the cost is a look, never a missed due row. From now on a current annotation is written at the FRONT of the state cell, where every re-dated state already goes.

## Completion note

**2026-12-23 20:20 ET (`date`), PROME prome-ffc.** reads: 1 (one Opus independent reader on the finished code; ledger `READ_LEDGER_spawn_list_covered_history_2026-12-23.md`).

| State | What it covers |
|---|---|
| IMPLEMENTED | One pattern and one test in `coverage()`: an annotation that would suppress, sitting after a recognised history marker in the state cell, returns reason HISTORY and the row is shown |
| TESTED | 118 tests pass (100 existing with the one declared edit; 18 new); `--selftest` 11 of 11; footprints: today line 143 un-hidden, 11/17 vintage lines 143, 185, 490, 554, 784, 811 un-hidden, none newly hidden on either |
| INDEPENDENTLY VERIFIED | The reader's verdict: may be called fixed to H1 to H8 as amended. Its own counterexamples and 300,000 random cells against the code at the prior commit: 0 rows newly hidden; the test's private copy of the old rule matches the real one. Counts: 1 wrong · 6 weak · 10 hold. The one wrong finding was the builder's REPORT file, stale after PROME's late addition of `earlier`; corrected, and that correction is unread |
| STILL UNRESOLVED | See the residue below. The notes cell is unchanged (H8) |

**Declared residue (six weak findings, not fixed):** (1) markers the rule does not read exist in the ledger (`it stood:`, `dated state:`, `before that:`, `prior registration:`, `was (12/1):`); an old annotation behind one of those ALONE would still hide a row; none does today. (2) So the amendment's sentence "the cost is a look, never a missed due row" is true only of what the amendment gave up; a due row can still be missed behind an unread marker. (3) H3 holds when the current annotation comes first in the cell; the code reads the first annotation only, and in any other order the row is shown. (4) A marker word in prose ahead of a current annotation makes it history and the row shows. (5) The marker counts in amended H6 were not reproduced exactly by the reader (prior 1,058 against 1,072); they are PROME's count of one pattern and decide nothing. (6) The tool's printed line about suppressed rows does not mention the history rule; H7 required printed lines unchanged.

**How the build went (Will asked):** brief of about 25 lines plus this file. The builder stopped once, correctly, on a conflict between two of PROME's own conditions, and PROME amended them; one second pass of about a minute. PROME then made one edit itself (the extra marker words) and one correction to the builder's report.
