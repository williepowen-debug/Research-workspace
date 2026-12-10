# M2 merge notes: KURA backlog sort, draft for SAM's ruling

**Written:** 2026-12-10 15:27 ET, by DAEDALUS. **State:** DRAFT. SAM rules on every row. Nothing here changes a SAM file.

## What these files are

| File | Rows | What |
|---|---|---|
| `M2_QUEUE_DRAFT.tsv` | 59 | every ask the two readers found still open, in the v2 queue format (10 columns), numbered Q-0001 to Q-0059 |
| `M2_CLOSED_DRAFT.tsv` | 218 | every item found closed, with the proof; reader A 130, reader B 88. The two readers' sources overlap (a Run 19 or Run 20 ask appears in both `KURA_MEMORY.md` PENDING and `KURA.md` PROPOSED ADDS), so this count holds duplicates and is not a count of distinct asks |
| `M2_A_OPEN.tsv`, `M2_A_CLOSED.tsv`, `M2_A_NOTES.md` | 53, 130 | reader A's own output: `KURA_MEMORY.md` § PENDING and § STANDING MONITORS (lines 412 to 908 read whole) |
| `M2_B_OPEN.tsv`, `M2_B_CLOSED.tsv`, `M2_B_NOTES.md` | 18, 88 | reader B's own output: `KURA.md` § PROPOSED ADDS (lines 207 to 620 read whole) |

The exact old and new text for each open ask is in the readers' notes under `### A-NNN` or `### B-NNN`; each queue row's `Ask` ends with that anchor.

## Counts

| | |
|---|---|
| Open asks after merge | 59 (56 OPEN, 3 DEFERRED with a stated condition) |
| By type | ADD 4, COLLAPSE 5, CORRECT 14, ESCALATION 12, MONITOR 19, REGRADE 4, XREF 1 |
| Opened before 2026-09-12 | 42 |
| Oldest | 2026-06-01 |
| Closed rows (with duplicates across readers) | APPLIED 165, DECLINED 9, MOOT 44 |
| By group tag | (none) 32, archive-convention 2, auto-memory 3, combo-rows 2, hedge-ratio 2, kura-spec 7, placement 2, roller 5, state-file 4 |

## What DAEDALUS did in the merge (three kinds of change, all listed)

1. **Twelve asks both readers found were merged into reader A's row**, with reader B's anchor added to the `Ask`:
   - B-018 into A-001
   - B-017 into A-002
   - B-014 into A-003
   - B-015 into A-004
   - B-016 into A-005
   - B-007 into A-020
   - B-010 into A-022
   - B-004 into A-024
   - B-006 into A-025
   - B-002 into A-026
   - B-005 into A-033
   - B-012 into A-048
   B-013 (a named defect in `subagent_memory_roll.py`) was kept as its own row beside A-049 (the roller monitor); they are related, not the same ask.
2. **State changes** (the queue's rule is that DEFERRED carries a date or a condition):
   - A-002: "DEFERRED no date given (SAM 2026-11-30)" became "OPEN"
   - A-003: "DEFERRED no date given (SAM 2026-11-30: analysis, owed)" became "OPEN"
   - A-004: "DEFERRED no date given (SAM 2026-11-30; carried 2026-12-10 as H4)" became "OPEN"
   - A-005: "DEFERRED no date given (SAM 2026-11-30)" became "OPEN"
   - A-026: "DEFERRED no date given (SAM 2026-09-29: needs a careful read)" became "OPEN"
   - A-026: "DEFERRED no date given (SAM 2026-09-29: needs a careful read)" became "DEFERRED until the 8.6K Notes get a before-image and a careful read (SAM note in KB-169)"
   Where SAM wrote "deferred" with no date or condition, the row is OPEN here until SAM names one. Reader B applied the same rule.
3. **Group tags:** A-005 moved from `combo-rows` to `placement` (it is about row order); B-013 tagged `roller`.

No ask was dropped, reworded or re-typed beyond these.

## Crosswalk

| Queue row | Reader ids |
|---|---|
| Q-0001 | A-001, B-018 |
| Q-0002 | A-002, B-017 |
| Q-0003 | A-003, B-014 |
| Q-0004 | A-004, B-015 |
| Q-0005 | A-005, B-016 |
| Q-0006 | A-006 |
| Q-0007 | A-007 |
| Q-0008 | A-008 |
| Q-0009 | A-009 |
| Q-0010 | A-010 |
| Q-0011 | A-011 |
| Q-0012 | A-012 |
| Q-0013 | A-013 |
| Q-0014 | A-014 |
| Q-0015 | A-015 |
| Q-0016 | A-016 |
| Q-0017 | A-017 |
| Q-0018 | A-018 |
| Q-0019 | A-019 |
| Q-0020 | A-020, B-007 |
| Q-0021 | A-021 |
| Q-0022 | A-022, B-010 |
| Q-0023 | A-023 |
| Q-0024 | A-024, B-004 |
| Q-0025 | A-025, B-006 |
| Q-0026 | A-026, B-002 |
| Q-0027 | A-027 |
| Q-0028 | A-028 |
| Q-0029 | A-029 |
| Q-0030 | A-030 |
| Q-0031 | A-031 |
| Q-0032 | A-032 |
| Q-0033 | A-033, B-005 |
| Q-0034 | A-034 |
| Q-0035 | A-035 |
| Q-0036 | A-036 |
| Q-0037 | A-037 |
| Q-0038 | A-038 |
| Q-0039 | A-039 |
| Q-0040 | A-040 |
| Q-0041 | A-041 |
| Q-0042 | A-042 |
| Q-0043 | A-043 |
| Q-0044 | A-044 |
| Q-0045 | A-045 |
| Q-0046 | A-046 |
| Q-0047 | A-047 |
| Q-0048 | A-048, B-012 |
| Q-0049 | A-049 |
| Q-0050 | A-050 |
| Q-0051 | A-051 |
| Q-0052 | A-052 |
| Q-0053 | A-053 |
| Q-0054 | B-001 |
| Q-0055 | B-003 |
| Q-0056 | B-008 |
| Q-0057 | B-009 |
| Q-0058 | B-011 |
| Q-0059 | B-013 |

## Rows the v2 changeover itself may close (16 rows, SAM's call at M3)

These asks are about `KURA.md`, `KURA_MEMORY.md` or the rollers. If Will rules A or B on WILL_QUEUE 890, the new brief and state file replace most of what they ask to fix. SAM decides each; this is a pointer, not a closure.

| Queue row | Group | Target |
|---|---|---|
| Q-0006 | kura-spec | AGENTS/SAM/workbook/KURA.md; KURA_MEMORY.md |
| Q-0007 | kura-spec | AGENTS/SAM/workbook/KURA.md L5, L63, L372, L117-123 |
| Q-0008 | roller | AGENTS/SAM/scripts/subagent_memory_roll.py |
| Q-0009 | state-file | AGENTS/SAM/workbook/KURA_MEMORY.md § STANDING MONITORS ### Monitors |
| Q-0010 | kura-spec | AGENTS/SAM/workbook/KURA.md L209 |
| Q-0011 | kura-spec | AGENTS/SAM/workbook/KURA.md THE JOB, DONE=, RETURN TO SAM |
| Q-0012 | kura-spec | AGENTS/SAM/workbook/KURA.md roller rule (### Why this exists / ### The rule) |
| Q-0013 | kura-spec | AGENTS/SAM/workbook/KURA.md L36 (and L63) |
| Q-0014 | kura-spec | AGENTS/SAM/workbook/KURA.md L56-58 |
| Q-0015 | state-file | AGENTS/SAM/workbook/KURA_MEMORY.md L603, L622 |
| Q-0016 | state-file | AGENTS/SAM/workbook/KURA_MEMORY.md § CALIBRATION |
| Q-0017 | state-file | AGENTS/SAM/workbook/KURA_MEMORY.md L825-843 |
| Q-0018 | roller | AGENTS/SAM/scripts/kura_proposal_roll.py; KURA.md § Run 16 |
| Q-0019 | roller | AGENTS/SAM/scripts/subagent_memory_roll.py |
| Q-0049 | roller | AGENTS/SAM/scripts/kura_proposal_roll.py; subagent_memory_roll.py |
| Q-0059 | roller | AGENTS/SAM/scripts/subagent_memory_roll.py (inferred) |

Also touched by the design: the ask to make THEME a legal grade for theme rows (reader ids A-004, B-015) is answered by rule R1 in the candidate brief, which leaves KB-SAM-265 (`MEDIUM`) and KB-SAM-261 (`FILING + ESTIMATE, tagged`) to rule; and the frozen-surface guard (A-045) is covered by the candidate's write-set.

## What was checked, and what was not

- Field counts: every row of the two draft files and the four reader files has the declared number of fields; no carriage returns.
- Conservation: each reader's per-block table adds up to its file row counts (reader A 183 = 53 + 130; reader B 106 = 18 + 88), by the readers' own check and by DAEDALUS's row counts.
- Proofs sampled by DAEDALUS at SAM's files: reader B 10 quoted strings, all found, plus two open calls confirmed (KB-SAM-183 Source still cites June; KB-SAM-259 lists five operation days, without 8/3). Reader A 9 quoted strings, 5 commits, 2 memory files and 3 row facts, all found.
- **Not checked:** the other closed rows (about nine in ten were not sampled); each open item's exact text against its source; `KURA_PROPOSALS_ARCHIVE.md` (Runs 2 to 14 survive in `KURA.md` only as one-line stubs, counted as 0 items, and their "landed" claims were made by a tool that matched IDs only); `KURA_MEMORY.md` § LAST RUN and § CALIBRATION were read as context, not sorted.
- The two readers did not read each other's output. No third reader checked either.

## Contradictions the readers reported in SAM's files (for SAM)

- `KURA_MEMORY.md` L598 says self-audit item A5 was fully applied; `KURA.md` line 5 still reads "119+ rows" and line 63 "Earned: 9 runs" (both confirmed by DAEDALUS).
- `KURA_MEMORY.md` L414 and L426 read "awaiting SAM disposition"; SAM applied Run 20 (e0994b8e2e) and Run 19.
- Every roll stub in `KURA.md` carries the roller's build date, even Run 14's; two stubs both claim KB-SAM-185; SAM's Run 20 ruling cites an "Escalation 2" the Run 20 block does not list (reader B, not re-checked).
- Reader B could not find, at `PROME/DOCKET.tsv` line 328, the note that KURA's Run 16 add-candidate 7(b) relies on (not re-checked).

crc32: `M2_QUEUE_DRAFT.tsv` ca8121e6 · `M2_CLOSED_DRAFT.tsv` f975760f
