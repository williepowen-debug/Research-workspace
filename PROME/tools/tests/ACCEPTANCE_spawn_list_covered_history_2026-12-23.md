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

## Completion note

*(PROME writes this after the build and the read: IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED · STILL UNRESOLVED.)*
