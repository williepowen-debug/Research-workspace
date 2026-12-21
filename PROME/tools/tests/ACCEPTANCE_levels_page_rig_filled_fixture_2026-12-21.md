# Acceptance: the levels page rig's "filled" fixture must not depend on the day's prices

**reads: 1** (one independent read on the result, Opus, own counterexamples and two page mutants; ledger `PROME/reports/2026-12-21_reader-ledger_levels-page-rig-fixture.md`. No further read is planned.)

**Written 2026-12-21 16:41 ET (`date`) by PROME prome-4f8 (resumed context 08f03a5a), BEFORE any edit to `PROME/tools/tests/levels_page_rig.py`.** A new episode: a different artifact (the rig) and a different defect from the page repair of 12/20 (`ACCEPTANCE_levels_page_render_repair_2026-12-20.md`, whose three reads are spent on the page and its odds reader). Purpose class: PROCESS.

## The defect, in its own terms

The rig's check "E: a filled gap that is nearest below stays selected and reads as filled" is meant to test the PAGE: when the nearest recorded level below the close is a gap its owner has marked Filled, the tile still selects it and prints its state. The fixture creates that situation by deleting ONE named level (CM-QUB-004) from the real QQQ data, on the assumption that the next level below the close is then the filled gap CM-QUB-010. That was true on the 12/18 closes. On the 12/21 close (677.99) QUBE's 50-day average (CM-QUB-012, 676.67) moved from above the close to below it, so it is now the nearest level below and the fixture no longer creates the situation it tests. The check fails (905 of 906) although the page is right: the tile shows CM-QUB-012 with its state, which is what the real data says. A check whose premise comes from the day's prices fails on a correct page, and on another day could pass without testing anything.

## Acceptance conditions

1. The fixture produces "a filled gap is the nearest level below the close" from the data it is given, whatever real levels lie between the close and that gap on the build day.
2. If the data holds no filled gap below the close (other than the one the fixture moves inside the close), the check FAILS. It never passes without a filled gap in the tile.
3. The check still fails on a page that drops a filled gap from the nearest-below tile (a page mutant).
4. No other check changes its result, and the page file `PROME/state/levels_page/index.html` is not edited by this repair.
5. The rig still passes on the 12/18 data as committed before today's build (the ordinary case it was written on).

## Neighbours considered

| Category | Case | Result |
|---|---|---|
| Ordinary | the 12/18 data (`git show HEAD:PROME/state/levels_page/`) | run before and after the edit: the same 907 of 912 both times, the same five failures (all in group A, the old-format files against the repaired page), check E passing in both |
| Overlap | the first filled gap below the close is CM-QUB-017, the gap the fixture itself moves "inside" | the fixture skips CM-QUB-017 when it looks for the nearest filled gap |
| Wrong owner | N/A: the fixture reads no owner field and the rig writes nothing outside its work folder (checked by reading the fixture line and the rig's write paths) |
| Missing information | no filled gap below the close | condition 2: fails |
| Concurrent activity | N/A: the rig reads one built folder once; a rebuild during a run is not a case this edit touches (checked: the edit is inside the in-page fixture script only) |

## Status, 2026-12-21 16:52 ET (`date`), PROME prome-4f8 (resumed context 08f03a5a)

| State | What |
|---|---|
| **IMPLEMENTED** | Two edits in `PROME/tools/tests/levels_page_rig.py`. (1) The `filled` fixture now removes every 'below price' row that comes before the first filled gap in file order, other than CM-QUB-017, which it moves inside the close as before. (2) After the read: the check itself now requires the tile's state line to read "State: Filled (", in place of the words "Filled (" anywhere in the tile. The page file is not edited. |
| **TESTED** (author's own) | The 12/21 build: 906 of 906, rc 0 (905 of 906 before the edit, the tile correctly showing CM-QUB-012). No filled gap below the close: check E fails. CM-QUB-017 ordered before CM-QUB-010: passes, CM-QUB-010 in the tile. A page whose nearest-below tile skips filled gaps: check E fails. After edit (2), the reader's own cases re-run by PROME: "Partly Filled (2026-12-19)" with no filled gap now FAILS (it passed before edit 2); CM-QUB-017 as the only filled gap fails; the reader's page that labels a filled gap "open gap" fails both E checks. |
| **INDEPENDENTLY VERIFIED** (reader, on edit 1 only) | Condition 1 MET (the 12/21 data and two layouts of the reader's own). Condition 3 MET (two page mutants of the reader's own, both caught). Condition 4 MET (every check result compared between the unedited and edited rig, on 12/21 and 12/18 data: the only difference is check E on 12/21; `index.html` unchanged). |
| **STILL UNRESOLVED** | Edit (2), the fix to the reader's one defect (condition 2: the check passed with "Partly Filled (" and no filled gap), was made AFTER the read and is NOT independently verified; PROME's re-run of the reader's case is the only evidence. Condition 5 is NOT MET AS WORDED: the rig never passed whole on the committed 12/18 files (five group A failures before and after the edit, old-format files against the repaired page); what holds is that the edit changes no result there and check E passes. Then the declared residue below. |

### Declared residue (2026-12-21 16:52 ET; the reader's four warnings, not fixed)

1. Neither the fixture nor the check requires the selected row to be a GAP: a non-gap row whose status reads "Filled (" would be accepted (reader's case `data_nonGap`). No such row has ever been written by the builder.
2. The comment on the fixture says "every level between the close and the nearest filled gap below it is removed"; the code removes rows that come BEFORE that gap in file order (the builder sorts by midpoint), so a wide zone whose top is nearer the close but whose midpoint is lower stays. The check is still sound because the page picks by the same file order. The comment is not reworded.
3. Condition 5's wording (above) is left as written and graded as not met as worded.
4. The first E check (the gap the close sits inside) still depends on the id CM-QUB-017 existing in QUBE's ledger; if QUBE retires that row the check fails loudly on a correct page. Same class as the defect repaired here, not repaired.
