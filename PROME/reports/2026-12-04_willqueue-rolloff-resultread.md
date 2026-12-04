COLDREADER · WILL_QUEUE.md + archive/WILL_QUEUE_ROWS_2026-12-04_rolloff.md (result) · 6 claims
SCORE: 6/6 ✅ · 0 ⚠️ · 0 ❌
1 ✅ archive row lines (288) == before-state lines 150-444 row lines, byte for byte, same order (python bytes compare); file ends in exactly one "\n".
2 ✅ queue done-section rows (76) == before lines 74-149 row lines byte for byte. Non-row lines of the done section differ only by: the 7 blank lines removed, one added "*Rolled off 2026-12-04" line (line 167).
3 ✅ above "## RECENTLY DONE" only line 44 differs; equals "- " + plan's replacement sentence (plan line 18), exact.
4 ✅ numbered-row union (queue + all archives) 721 before, 721 after, none missing; live done section and new archive share no number. (Open rows with unbolded "| 837" form not in this count; lines above the heading are byte-identical except 44.)
5 ✅ paragraph and note: 288 rows, 2026-10-04 to 11-26 (block max date 11-26, min 10-04 from my earlier scan), lines 150-444, commit 70c41f84e1, 756 down to 384: all true. Stamp 11:38 ET and session id not verifiable by me.
6 ✅ own check: sha256 of each archive row looked up in the set of before-block row hashes: all 288 present, 288 distinct, none extra; negative control (one extra space in one row) was detected.
POINTERS: before-state commit, plan l.18, archive path, DOCKET refs resolve. Git status shows only WILL_QUEUE.md modified, archive new/untracked; no older archive changed.
VERDICT: yes, the move is faithful and the open section is untouched.
