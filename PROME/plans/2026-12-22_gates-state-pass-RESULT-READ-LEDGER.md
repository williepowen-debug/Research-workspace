❌ 0 · ⚠️ 3 · ✅ 16

Result read of the GATES state pass (s3). Written 2026-12-22 08:48:57 EST. Working file PROME/GATES.tsv, crc32 210553015 at that time; compared with HEAD:PROME/GATES.tsv. "Own script" = Python written by this reader, not the pass tool.

| # | Check | Method | Observed | Verdict |
|---|---|---|---|---|
| 1 | Removed rows are only the 13 in the spec | own script, set of gate_ids | 33 rows before, 20 after; removed set equals spec "terminal"; none added; order kept; no duplicate ids | ✅ |
| 2 | Changed cells are only column 6 of the 15 spec rows | own script, cell by cell | 15 rows changed, column 6 only; set equals spec "state" | ✅ |
| 3 | New cell = spec text + history pointer, 220 characters or fewer | own script | all 15 equal; longest is 218 characters | ✅ |
| 4 | Text before the first " — " unchanged | own script | "LIVE" before and after, all 15 | ✅ |
| 5 | 12 columns; kept + removed = before | own script | all rows 12; 20 + 13 = 33 | ✅ |
| 6 | No carriage returns; one final newline | own script, bytes | 0; exactly one | ✅ |
| 7 | Header comment only appended to | own script, prefix test | old comment is an exact prefix; the addition is one stamp naming both archives | ✅ |
| 8 | 15 old state cells in the history file | own script | each a whole byte-exact line under its own gate_id heading; crc32 and byte count right, 15 of 15 | ✅ |
| 9 | 13 removed rows in the terminal file | own script | each a whole byte-exact line, once; last-line crc32 right, 13 of 13; column header line matches | ✅ |
| 10 | GATE-BRK-OTIC new line against old cell | read | every statement is in the old cell; "pre-data at that date" is correctly bounded to 10/15 | ✅ |
| 11 | GATE-LIQ-076 new line against old cell | read | adds no fact; keeps INDETERMINATE, uncorroborated MOVE and the 300,000 caution. It drops the owner-state date (12/19), which the sibling LIQ lines keep, so the cell alone does not say how old the state is; the last_checked column does (12/19) | ⚠️ A |
| 12 | OWN: gate scans, old against new | prome_gate.scan_gates_rows and scan_gate_citability imported, both versions, date 12/22 | identical: no flags, 18 LIVE rows, 18 letters read | ✅ |
| 13 | OWN: two rows left long | own script | QQQ-BOUNCEPUT-01 and KRE-FOLLOW-01 match HEAD byte for byte | ✅ |
| 14 | OWN: will_brief.py --book-line | run | rc 0, line printed | ✅ |
| 15 | OWN: read_cap_check.py --agent PROME | run | rc 0; git status unchanged by the runs | ✅ |
| 16 | OWN: surviving GATES rows citing a removed id | own script, all cells | none | ✅ |
| 17 | OWN: open DOCKET rows citing a removed id | own script | 554 and 1179 only, as history or upkeep notes; neither needs the row live | ✅ |
| 18 | OWN: session-start files citing a removed id | grep, 13 ids | STATUS.md and HEARTBEAT.md none. SCRATCH.md line 27 names HYG-FOLLOW-01 only. ACTIVE_DECISIONS.md line 37 says PROME/GATES.tsv is "canonical for both" VLO-HELD-01 and ROLL70-EXIT, which are no longer there. Same form: FORGE/STATUS.md line 27, AGENTS/WAL/STATUS.md line 108, AGENTS/WAL/CLAUDE.md line 132. Each states the correct terminal state beside the pointer, and the GATES header names the archive | ⚠️ B |
| 19 | OWN: tools that look up a removed id | read desk_attention.py; ran its coverage() | FORGE/position_management.tsv line 17 maps VLO to VLO-SCALE and VLO-HELD-01. The tool would show "UNKNOWN — gate missing" and log an error for each. No effect today: the registry load already fails ("management schema changed"), and neither the tool nor that registry is touched by this pass | ⚠️ C |

No ❌, so no required fix. Optional:
- A: add "(LIQUID 12/19)" to GATE-LIQ-076 if it fits; the cell has 11 characters free, so something must be shortened.
- B: at the next touch of ACTIVE_DECISIONS.md line 37, point to PROME/archive/GATES_TERMINAL_ROWS_2026-12-22.tsv; the FORGE and WAL lines likewise, WAL's by its owner.
- C: drop the two terminal ids from position_management.tsv line 17 when that registry is repaired.

## Not checked
- Whether any state or grade is true at the owner's file.
- The other 13 new lines for meaning: compared to spec exactly; 6 were also read against the opening of their old cell, nothing added seen.
- The seven-day terminal rule row by row, and whether the held rows should have been held.
- The rest of the registry, the pass tool's code, and full dashboard, handbook or prome_gate runs.
- Citations of removed ids outside the files named above.
