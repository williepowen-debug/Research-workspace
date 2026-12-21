# Acceptance: reads_check grades a desk charter at the 50,000 B charter ceiling (DOCKET line 1798)

**Written:** 2026-12-21 14:01 ET (`date`), PROME prome-4f8 (resumed context 08f03a5a, desktop), BEFORE any edit to `PROME/tools/reads_check.py`.
**Origin:** WALTER's packet `PROME/inbox/processed/2026-12-21_from-WALTER_WQ849-G-landed-close-L1467.md`.

reads: 1

- Read 1, 2026-12-21 14:13 ET: independent Opus reader, read-only, its own counterexamples and four undo-mutants; ledger `PROME/reports/2026-12-21_reader-ledger_reads-check-charter-ceiling.md`. Result: 2 ❌ (F1, F2), 8 ⚠️ (F3 to F10). Both ❌ fixed after the read; those fixes are not read.

## The defect, in its own terms

`PROME/tools/reads_check.py` grades every cap-bearing READ row against the 32,550 B boot-read budget. Root `CLAUDE.md` § Data Hygiene (Read-cap byte budget) says that for a desk's `AGENTS/<NAME>/CLAUDE.md` the ceiling is 50,000 B **in place of** 32,550 B. `scripts/read_cap_check.py` already applies that (`CHARTER_CEILING_BYTES`, `is_desk_charter`); reads_check does not. So two instruments disagree about the same file, and reads_check prints a false FINDING (rc 1) for any desk whose declared charter sits between the two numbers.

Observed before the edit (13:58 to 14:02 ET 12/21): false FINDING on three charters, WALTER 33,024 B, CORAL 32,603 B, AEOLUS 49,219 B. `--agent WALTER` exits 1. **Corrected 2026-12-21 14:13 ET (reader F2):** three was the number looked at, not the number affected. The fleet run before and after shows NINE desk charters carried the false FINDING: AEOLUS 49,219 · CORAL 32,603 · FALCON 44,830 · HOMER 39,026 · OSPREY 49,934 · OTTO 47,079 · VULCAN 35,562 · WALTER 33,024 · ZHAO 32,796 B. The desk verdict changes to clean for WALTER and ZHAO only; the other seven stay not clean for other reasons (the reader's statement for ZHAO and the seven; WALTER re-run by PROME).

## Acceptance conditions

| # | Property |
|---|---|
| A1 | A cap-bearing READ row whose path is a desk charter, as `read_cap_check.is_desk_charter` decides it (the one owner of that definition), is graded against `CHARTER_CEILING_BYTES` imported from `scripts/read_cap_check.py`, never a retyped number: under the ceiling is no finding; at or over it is a finding (rc 1); at or over the single-read cap it is still OVER THE PHYSICAL CAP |
| A2 | The row's printed line says it was graded at the charter ceiling, so a clean line is never read as "under the 32,550 B budget"; the percent shown is of the ceiling |
| A3 | Every non-charter row grades exactly as before. Root `CLAUDE.md`, `PROME/CLAUDE.md` and a sub-agent's `CLAUDE.md` are NOT desk charters and keep the budget |
| A4 | No rotation band under the ceiling (read_cap_check's reading: the ruling names a ceiling and no band) |
| A5 | The same limit is used wherever this tool compares one file's size with the budget: the cap-bearing loop, the excused-by-mode list, the declared-not-bearing notes, and each match of a class (glob) row |
| A6 | The exit-code contract (0 / 1 / 2) is unchanged; the attestation and staleness logic is untouched |
| A7 | The new selftest cases use synthetic sizes, not live file sizes (fixture rule: no assertion reads the live tree) |

## Neighbour classes

| Class | Case |
|---|---|
| Ordinary | charter at 33,024 B: no finding; non-charter at 33,024 B: finding |
| Overlap | a size that is over the budget AND under the ceiling (the defect itself); a size at or over the ceiling AND under the cap; the boundary values 49,999, 50,000, cap minus 1, cap |
| Wrong owner | a desk charter declared by ANOTHER reader (the root sentence keys on the file, as read_cap_check does: graded at the ceiling); `CLAUDE.md`, `PROME/CLAUDE.md`, `AGENTS/X/sub/CLAUDE.md` must NOT get the ceiling |
| Missing information | a path that does not resolve inside the repo gets the budget, never the ceiling; a missing file stays a MISSING finding |
| Concurrent activity | N/A: the tool reads file sizes once and writes nothing |

## Known before the edit, separate defect

The tool's own `--selftest` reads 21 of 29 before any edit (run 14:02 ET 12/21): eight cases return rc 2 because their fixture attestations are dated 2026-08-31 and the live basis files they name have been committed since (a test pinned to a live surface). It is recorded here so the baseline is not mistaken for damage from this repair.

## Completion note

Written 2026-12-21 14:13 ET (`date`) by PROME prome-4f8 (resumed context 08f03a5a, desktop).

| State | What it covers |
|---|---|
| IMPLEMENTED | A1 to A7 in `PROME/tools/reads_check.py`: `limit_for`, `grade_bearing`, and their use at four places (the cap-bearing loop, the excused-by-mode list, the declared-not-bearing notes, each match of a class row). READS row 177 (WALTER's attestation) transcribed from its packet. The selftest's fixture date no longer decays |
| TESTED | `--selftest` 54 of 54, exit 0 (21 of 29 before the edit). Four undo-mutants, each putting the budget back at one of the four places, now each fail exactly one case (53 of 54, exit 1); the control passes. Fleet run before and after: nine false charter FINDINGs removed and no other grading line changed. `--agent WALTER` exits 0 |
| INDEPENDENTLY VERIFIED | By read 1, as the code stood BEFORE the two fixes below: A1, A3, A4, A6, A7 met; A5 met in code; A2 met for file rows and NOT met for class rows (F3); row 177 matches WALTER's packet byte for byte, 8 cells, the carried-forward Gmail declaration identical to the 12/20 row |
| NOT INDEPENDENTLY VERIFIED | The two fixes made after the read. F1: four end-to-end selftest cases through `report_agent` with faked sizes, and the fake-size and must-not-contain support in the selftest loop. F2: the count in the `limit_for` docstring and in this file. PROME's own mutant run is the author's test, not a reader's |
| STILL UNRESOLVED | The residue below. F3 means A2 is not met for a class row |

## Declared residue (2026-12-21 14:13 ET; the reader's ⚠️ flags, not fixed in this repair)

| Flag | What | Disposition |
|---|---|---|
| F3 | A class (glob) row that matches desk charters is graded at the ceiling and the summary line still says "under budget" with no charter note. No live registry row does this today (every charter row names its path) | DOCKET line 1801 |
| F4 | On a non-bearing class row with mixed limits, the info line can name the largest match when a different match is the one over its limit | DOCKET line 1801 |
| F8 | The excused-by-mode banner says "over-budget" where the limit is the charter ceiling. Wording only | DOCKET line 1801 |
| F9 | No warning band under the ceiling: a charter 66 B under it prints a plain pass. By design (A4) | accepted, no change |
| F7 | `is_desk_charter` accepts any `AGENTS/<anything>/CLAUDE.md`, the non-desk directories `_archive` and `.claude` included. Neither file exists. The definition is read_cap_check's | sent to DAEDALUS with F6 |
| F6 | `scripts/read_cap_check.py` given a FILE argument grades a desk charter at the budget (`AGENTS/WALTER/CLAUDE.md`: 101% of budget, exit 1), while its `--agent` path grades it at the ceiling. Re-run by PROME 2026-12-21 14:13 ET, same result. So "the two instruments agree" holds for `--agent` only | DAEDALUS's tool: packet to DAEDALUS; DOCKET line 1801 |
| F5 | This repair changed a file on WALTER's boot BASIS list after WALTER's 12/21 attestation. WALTER's own check now prints `REVIEW REQUIRED: PROME/tools/reads_check.py`; reads_check cannot see a same-day change. WALTER's clean verdict rests on an attestation that predates this edit | packet and doorbell to WALTER |
| F10 | This note was empty at the read | written above |
| Fixture | The clean-path fixtures now depend on the tool accepting a future attestation date (2099-12-31). A future-date check, if ever added, breaks them together | accepted |
