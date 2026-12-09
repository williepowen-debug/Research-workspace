# Independent read — closeout_run v6 (BOND 35af0985d2), `self_hits_split` / `is_record`

**❌ 1 · ⚠️ 2 · ✅ 9**

- **INDEPENDENTLY VERIFIED:** E3, E4, E5 exactly as the prior reader built them are closed (v5 RAN → v6 FINDINGS, real `consumer_check.py`, unmodified copy). v6 has no regression on the 28 saved transcripts (identical to v5). Item-4 claim is true.
- **STILL UNRESOLVED:** a longer line-feed or carriage-return injection in a directory name under `closeout_runs/` (case X1/X2) still hides a live hit, with `complete=True` and RAN. The E4/E5 class is not closed, only the one shape the author tested. Reachability is the same as E4 (needs a hostile directory name inside `closeout_runs/`; practical risk low).
- **NOT TESTED / COULD NOT TEST:** the rest of `closeout_run.py`; a real fix (I did not write one); transcripts as raw producer output (they are runner summaries, see row 11); non-Linux filesystems; the author's P5 trailing-whitespace claim; performance on huge input.

Note to the lead: `report()` is not in the v6 copy. It lives in `scripts/consumer_check.py:868`.

| # | claim | exact artifact | verification command | observed | verdict |
|---|---|---|---|---|---|
| 1 | v6 requires: full hit-line layout, path taken to the last `:<digits>  [`, 11-space text slots, plain-ASCII path, first non-blank line after the block not hit-shaped | `closeout_run_v6…py:168-170,190-205` | read the diff | as stated. The after-block test (L200-203) looks at ONE line only | ✅ (description) |
| 2 | **E4/E5 closed ("hit hidden by LF/CR in a directory name")** | `closeout_run_v6…py:200-203` (only the first non-blank line after the n read pairs is tested) | `python3 -B reader_e2e.py` (case X1: path `R/q:1  [x]\n           z\n        R/r:1  [x]\n           z\n           y\nzz.md`, plus a live file) | v6 = **RAN** "2 hit(s), all in the runner's own records", `complete=True`. The real output has a third hit, `AGENTS/BOND/workbook/VX.tsv:1  [QZOLDTOKEN-A]`, never read. The first unread line is the text-shaped `           t QZOLD…`, so the guard stays quiet. X2 (CR instead of LF) is the same. v5 also RAN | ❌ |
| 3 | E3 closed (sibling `CLOSEOUT_LOG.tsv:13  [x].md`) | `…v6…py:168,206` | `reader_e2e.py` case E3 | v6 FINDINGS, v5 RAN | ✅ |
| 4 | E4 closed as originally built | `…v6…py:193-203` | `reader_e2e.py` case E4 | v6 FINDINGS, v5 RAN | ✅ (that exact shape only; see row 2) |
| 5 | E5 closed as originally built | same | `reader_e2e.py` case E5 | v6 FINDINGS, v5 RAN | ✅ (that exact shape only) |
| 6 | "odd names never exempted": outside-desk prefix, path merely containing `closeout_runs/`, `..` segments, tab, non-ASCII, NUL, U+2028, trailing space | `…v6…py:205-209` | `python3 -B reader_falsify.py` C3–C9, C24, C26, C33 | all alarm in v6. v5 wrongly RANs several of these (cases marked CHANGED in `reader_falsify.txt`) | ✅ |
| 7 | text slot 10 spaces, tab, header count off, header 0, CRLF whole input, empty input fail closed | `…v6…py:193-199` | `reader_falsify.py` C10, C12, C18-22, C31 | all alarm | ✅ |
| 8 | P6: blank line between block and an extra hit | `…v6…py:197-201` | `reader_falsify.py` C14, C15 | alarm in v6, RAN in v5 | ✅ |
| 9 | the 38-case suite: one v6 non-PASS (C16: record block, a label line, a bare hit-shaped line, expected ALARM) | `reader_falsify.txt` | `grep FAIL reader_falsify.txt` | v6 RAN. My expectation was wrong: after a block report() prints 🟠/🟡/🟢 sections with the same 8-space shape, and those are not 🔴 hits, so RAN is correct. Not a defect. v5 fails 11 of 38, v6 fails 1 (this non-defect) | ✅ |
| 10 | Item 4: CATO `reproduce.py` control "ordinary runner record" now FINDINGS because its text slot has no indent, and `report()` cannot print that | `scripts/consumer_check.py:873-874` (`print(f"           {txt}")`, 11 literal spaces); `txt` is `line.strip()[:140]` at `:599`, and the line only reaches `stale` if a needle matched, so it is non-empty and starts with a non-space (the 🟠 and 🟢 prints at `:888-889`, `:907-908` use the same 11) | read the lines | TRUE. `report()` cannot emit a non-indented text line, so the control is an impossible input and failing closed on it is acceptable. Caveat: `reproduce.py` also needs the three names added to its constant set (`reproduce.py` extracts `{"RUNNER_RECORDS","_STALE_HDR","_HIT_LINE"}`), so it silently stops loading v6 unless someone edits it (CATO's file, not mine) | ⚠️ (true, but leaves a broken preserved check) |
| 11 | Item 5: stricter v6 classes no real record as live | `AGENTS/BOND/registry/closeout_runs/` (28 files, 26 at top level) | `python3 -B reader_item5.py` | 14 files hold a 🔴 header. Path counts, v6 vs v5 IDENTICAL: 4848 record, 158 other, 14 files incomplete in both. No v6 change on real records. But these transcripts are the runner's saved summaries (truncated, re-indented), not raw `report()` output, so whole-file parsing has "other" and "incomplete" noise in v5 and v6 alike; the test shows no regression, not that the records classify correctly | ⚠️ |
| 12 | Author's record: "every text slot must have the producer layout… so E4, E5, P1, P2 closed" | `AGENTS/BOND/analysis/2026-12-09_runner-packet/RUNNER_V6.md:20` | compare with row 2 | overstated: slot checks cover only the first n pairs; lines beyond them are checked by one line | ✅ (listed under row 2's ❌, not a separate finding) |

## Fix hint (not applied)
After reading n pairs, require that NO line from there to the next section header (🟠 🟡 🟢 `──` or end) is hit-shaped or 11-space text-shaped; or, better, require the total line count of the block to equal 2n by checking that the block ends at a known section marker. Alternative: have the producer emit a final sentinel and check it.

## Files written (all in this folder)
reader_falsify.py · reader_falsify.txt · reader_e2e.py · reader_e2e.txt · reader_item5.py · reader_item5.txt · LEDGER.md
