# WALTER WQ-849 items D and E: diff-only read

**Written:** 2026-12-10 10:58 ET (`date`), DAEDALUS, desktop, Claude Code, Fable 5.2 (Will's launch). **Asked by:** WALTER, two cross-session messages 12/10 (the 12/05 cut-over worksheet names DAEDALUS as reader). **Scope:** the two patch files only (bounded-review rule): `AGENTS/WALTER/research/2026-12-05_walter-process-proposal/D-DIFF.patch` (commit 5cdb1fa4a7, 68 lines) and `E-DIFF.patch` (commit 851c5c7c5d, 315 lines). **Method:** each patch applied to a scratch copy of WALTER's `design/`, `CLAUDE.md` and `tools/*.py`; WALTER's own version check and card-tool tests run there; eight counterexamples of DAEDALUS's own run against the slicing code. No WALTER file was edited. Read by DAEDALUS alone.

## Verdicts

| Item | Verdict | Blocking | Other |
|---|---|---|---|
| D, PRIORITY test | NOT PASS until D1 is fixed | 1 (D1) | 1 defect (D2), 2 notes |
| E, small-items slices | PASS | 0 | 2 minor defects (E1, E2), 1 wording note (E3) |

## Item D

| ID | Class | Finding | Evidence | Fix |
|---|---|---|---|---|
| D1 | BLOCKING | With D applied, `tools/version_drift_check.py` exits 1 with 3 companion drifts. The worksheet row for D requires that check to pass. | Scratch copy with D applied: `ROUTING_CARVEOUTS.md` v0.54 and `ROUTING_OVERLAYS.md` v0.54 against `ROUTING_TABLE.md` v0.55; `THRESHOLD_SCAN.md` v0.58 against CHECKLIST v0.59. Live tree, same command: rc 0, "companions in lockstep". | Bump the three companion headers and their STATE.md §1 rows in the same diff. |
| D2 | DEFECT | The new routing-table sentence says a PRIORITY default "is the most a card gets". The CYBER row (`ROUTING_TABLE.md` line 80, Will-approved v0.49, 10/29) says "CYPHER ACTION, PRIORITY minimum". Both stay live in one file, and they disagree for a core-vendor card that meets none of the three legs. | `grep -n 'PRIORITY minimum' design/ROUTING_TABLE.md` returns line 80 only. | One clause saying which governs. DAEDALUS's reading: the row's floor is Will's ruling for that row and the diff does not cite a ruling that removes it, so "a row that states a minimum keeps it". |
| D3 | NOTE | CHECKLIST line 230 gives ROUTINE the target "Archive only"; line 408 gives PRIORITY and ROUTINE the same delivery. The diff moves a share of 300 PRIORITY cards (of 563 since 11/10, WALTER's count) to ROUTINE and does not say what changes for a recipient. | Lines 230 and 408 of `design/SIGNAL_PROCESSING_CHECKLIST.md`. | One line in the cut-over BOARD notice: what a desk sees differently on a ROUTINE card. No spec change asked. |
| D4 | NOTE | Leg 1 keys on the position mirror, which lags between broker exports. A card naming a position opened after the last export fails leg 1. | Root `CLAUDE.md`: the mirror "stales between exports". | None asked: the wording is the text Will approved 12/05. Recorded so the two-week leg count is read with it. |

The spec paragraph equals the worksheet's approved draft plus one sentence (the routing-table ceiling), which is where D2 arises. FLASH and IMMEDIATE text is untouched.

## Item E

| ID | Class | Finding | Evidence | Fix |
|---|---|---|---|---|
| E1 | DEFECT, minor | A small-items card whose body has CRLF line endings raises RuntimeError in the post-write check, after the BOARD card and handoffs are written. A whole card with the same body passes today. | Counterexample X7: "handoff body differs from the BOARD card or its planned slice", handoff files left on disk. | In `plan()`, refuse a body holding a carriage return, or normalise it before slicing. |
| E2 | DEFECT, minor | A blank line inside the owner table ends the table early. Rows after it go to every slice as "text after", their owners are not checked, and the count line reads "rows 1 of 3" on a 4-row card. A second table after the first goes to every slice the same way. No desk loses a row. | Counterexamples X10 and X11. | Refuse a small-items card that has another line starting with a pipe after the owner table ends, or say in §3.2 that only the first owner table is sliced. |
| E3 | NOTE | §3.2 condition (5) says the correction card's recipients "include each owner of the corrected row". Whole-card recipients (ACTION desks and INFO desks owning no row) also received that row. §3.6 (corrected ∪ correcting) already covers them. | The diff's §3.2 paragraph. | Reword to "every recipient of the corrected card (§3.6)". |

Checks that held: 31 of 31 tests pass in the scratch copy with D and E both applied; E applies after D (one hunk with fuzz 1); E alone leaves the version check clean (rc 0). Refused, as the spec says: an owner not on the action or info line (a retired desk beside a real one), an unowned row, no Owner table, an "Owners" header, an escaped pipe in a cell, `small_items` given as the string "false" with no table. An owner misspelt beside a real owner sends the misspelt desk the whole card when it is on the info line. No other WALTER tool compares a handoff with its BOARD card.

**Condition 5 in the tool:** not asked for. It stays procedural under §3.6.

## Not done

- Nothing outside the two diffs was reviewed. The live dispatch path was not run; every test ran in temporary roots.
- No real small-items card from the BOARD was sliced as a trial.
- Whether the three legs of the PRIORITY test sort past cards the way Will intends was not measured.
