# Independent read: AGENTS/CARL/scripts/test_board_gap.py (D:L1294 item b)

**ACCEPT WITH RESIDUE**: fixture error fixed; parser gaps.

Reader: independent subagent of PROME context cf672e9c, 2026-11-30 ~01:11 EST. Read-only on the repo; all runs in scratch dir `/tmp/claude-1000/-home-willi-Research-workspace-PROME/cf672e9c-6d29-4d00-8b50-2e3c2994b8f0/scratchpad/carlread.7nYL` (a `git init` copy holding `board_gap.py`, `test_board_gap.py`, a copy of `BOARD/INDEX.md` and of `AGENTS/CARL/board/BOARD_LOG.tsv`), with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`. `git status --short AGENTS/CARL AGENTS/RED BOARD FORGE` was empty after the runs.

**Write trace (before running):** the test writes only to `tmp_path` (`test_fail_closed`). `test_live_clean` calls `board_gap.main()`, which only reads `INDEX` and `LEDGER`. `INDEX`/`LEDGER` are resolved from `git rev-parse --show-toplevel` of the *current working directory*, so running from the scratch git root makes it read the scratch copies. No live file can be written.

**The defect, in my words:** pytest collects `test_*` functions. `test_fail_closed(tmp)` asked for a fixture named `tmp` that does not exist, so pytest gave a setup ERROR. The other two "passes" were hollow: `check()` only printed and appended to a list, never asserted, so under pytest a wrong value still passed. The script form (`python test_board_gap.py`) was not affected.

## Claims

| # | Claim | Artifact | Command | Observed | Token | Proposed change |
|---|---|---|---|---|---|---|
| 1 | Pre-fix file gives 2 passed, 1 error | `git show 140d6f1f80^:AGENTS/CARL/scripts/test_board_gap.py` | pytest on the pre-fix copy in scratch | `E fixture 'tmp' not found` / `2 passed, 1 error in 0.04s` | VERIFIED | none |
| 2 | Fix: fixture renamed to `tmp_path`, `check()` now asserts | commit 140d6f1f80, test lines 26-27, 45-46 | `git show 140d6f1f80 -- AGENTS/CARL/scripts/test_board_gap.py` | Diff is exactly that, plus a script-form runner (`_with_tmp`, loop catching AssertionError). No skip, no xfail, no expectation changed, no check removed | VERIFIED | none |
| 3 | Current file passes under pytest | `AGENTS/CARL/scripts/test_board_gap.py` | `.venv/bin/python -m pytest -p no:cacheprovider -v AGENTS/CARL/scripts/test_board_gap.py` (scratch root) | **3 passed, 0 failed, 0 errors** | VERIFIED | none |
| 4 | Script form still works | same | `.venv/bin/python AGENTS/CARL/scripts/test_board_gap.py` | `ALL PASS`, rc 0 | VERIFIED | none |
| 5 | The fix addressed the cause, not just the symptom: the new assert bites | test line 27 | Mutant 2 in scratch: zero-row guard in `main()` replaced by `if False:` | pytest `1 failed, 2 passed` (`AssertionError: zero parsed rows fails closed: got=0 want=2`); script form `FAILURES: zero parsed rows fails closed`, rc 1 | VERIFIED | none |
| 6 | The test suite would catch removal of the `info:` split | board_gap.py line 61 | Mutant 1: line 61 replaced by `pass` | 3 passed: the mutant survived. The `·` split on line 60 makes line 61 redundant for every test input. INFERRED to be a near-equivalent mutant (an `info:` name without `·` comes out as `INFO: CARL`, which is not `CARL`), so not a defect | VERIFIED (survival) / INFERRED (harmless) | none |
| 7 | `test_live_clean` is a real check | test line 63-64 | ran pytest from `/tmp` (not a git repo) on the scratch copy | `1 failed, 2 passed`: ROOT goes to `""`, INDEX is not found, `main()` returns 2. The result depends on the cwd, and the 0-or-1 acceptance is a smoke test only | VERIFIED | Residue: run it from the repo root. No change asked |
| 8 | Live INDEX uses none of the forms in the counterexamples below | `BOARD/INDEX.md` (copy 2026-11-30 ~01:00 EST, 2,453 signal rows) | Python scan of column 5 for `->`, uppercase `AND`, `&`, `·` or `info:` inside an open parenthesis; grep for ID cells not matching `SIG-W-\d{8}-\d{3}` and for 4-digit sequences | all 0. Max sequence seen: 080 | VERIFIED | none. The misses are latent, not live |
| 9 | Script-form runner change | test lines 73-79 | read | After the first failing `check` in a function, that function's later checks no longer run in script form (before the fix they all ran). FAILS and rc 1 are still correct. Cosmetic | VERIFIED | none |
| 10 | RED's `AGENTS/RED/scripts/test_board_gap.py` is the same code | RED file | `diff` against CARL's; ran a scratch copy | **Different code.** It tests RED's `boot.py` `_red_addressed` and ledger reader through module-level code, and there is no `AGENTS/RED/scripts/board_gap.py`. Script form: `ALL PASS (14/14)`, rc 0. Under pytest it does **not** have CARL's fixture fault. It has a different one: module-level `sys.exit(0)` during collection gives `INTERNALERROR ... SystemExit: 0` and `no tests ran`, which would abort a fleet pytest run that collects it | VERIFIED | One line for RED/WQ-717 owner: wrap in `if __name__ == "__main__":` or exclude from collection. RED's call |

## Counterexamples: a real gap between the board and CARL's own log, reported as no gap

Fixture used for every case (scratch, `cx/run_cx.py`): the INDEX has two rows. Row 1, `SIG-W-20261201-001` (routed `WALTER → BRENT`), is logged in the ledger. Row 2 is **not** logged and is addressed to CARL for action in the form shown. **Expected for every case:** `main()` rc 1, "UNRECORDED signal(s) carry action:[CARL]".

| Case (row 2) | Parsed action names | Observed |
|---|---|---|
| CONTROL `WALTER → CARL · info: RED` | `CARL` | rc 1, gap reported (correct) |
| `WALTER -> CARL · info: RED` (ASCII arrow) | `WALTER -> CARL` | **rc 0**, "1 unrecorded, NONE with action:[CARL]" |
| `WALTER → HOMER AND CARL` (uppercase AND; the split is case-sensitive) | `HOMER AND CARL` | **rc 0** |
| `WALTER → HOMER & CARL` / `HOMER + CARL` | one fused name | **rc 0** |
| `WALTER → BRENT (ACTION · urgent) / CARL · info: RED` (`·` inside a parenthetical) | `BRENT (ACTION` | **rc 0** |
| `WALTER → BRENT (ACTION; info: see KB) / CARL · info: RED` | `BRENT (ACTION` | **rc 0** |
| `WALTER → CARL — action needed · info: RED` | `CARL — ACTION NEEDED` | **rc 0** |
| `WALTER → CARL: ACTION · info: RED` | `CARL: ACTION` | **rc 0** |
| nested `WALTER → CARL (ACTION — see (a) and (b))` | `CARL`, `)` | rc 1 (survives) |
| ID cell `**SIG-W-20261201-002**` | n/a | **rc 0, "✅ no unrecorded ids"**: the row is dropped from the parse entirely. INDEX rows 1. The zero-row guard does not fire because another row parsed |
| ID `SIG-W-20261201-1000` (4-digit sequence) | n/a | **rc 0, "✅ no unrecorded ids"**: same silent drop |

Severity: in the routing-form cases the row still counts in the 🟠 backlog line, but rc is 0 and the owed action is not named. On live data that backlog is 1,373 rows, so a missed action row is invisible in it. The ID-cell cases are fully silent. None of these forms occurs in the live INDEX today (claim 8), and the INDEX is generator-written. So these are latent exposures, not missed live signals. They concern `board_gap.py` (not changed by this repair), not the test repair.

Neighbour categories:
- **Ordinary:** claims 3 and 4.
- **Overlap:** ID-cell drift on one row while the others parse. Found the silent drop above.
- **Wrong owner:** info-only CARL, and another desk only. These are covered by the author's tests and pass. I also checked that CARL's second ledger (`AGENTS/CARL/board_log.tsv`, 109 ids) holds no id missing from `board/BOARD_LOG.tsv` (0), so there is no hidden false-positive inflation.
- **Missing information:** missing, empty and zero-row INDEX are covered by the author's tests. Mutant 2 confirms the zero-row case.
- **Concurrent activity:** N/A. The tool and the tests are read-only. A row appended mid-run can only make the count stale by one, not wrong in direction.

## Completion states for this repair (140d6f1f80, test file only)
- **IMPLEMENTED:** yes. Fixture `tmp_path`, an asserting `check()`, and a script runner (commit 140d6f1f80).
- **TESTED:** yes, by the author (3 passed, per their memo) and again here.
- **INDEPENDENTLY VERIFIED:** yes. The re-run here gives 3 passed / 0 failed / 0 errors. The pre-fix error was reproduced. My own mutant fails the suite under both pytest and the script form. This repeats PROME prome-9b's 11/29 11:21 ET verification already annotated on DOCKET L1294.
- **STILL UNRESOLVED:** none for the repair itself. Residue (not blocking, not asked): (1) the routing-form and ID-cell counterexamples in `board_gap.py`; (2) `test_live_clean` depends on the cwd; (3) RED's same-named file aborts a pytest collection (a different fault).

## What in the brief or launch message was wrong
- Launch message: "CARL's memos dated 2026-11-29: catch-up, fix-now and sunday-night". There is **no CARL fix-now memo** in `PROME/inbox/processed/` (SEARCH-NOT-FOUND. The 2026-11-29 fix-now memos there are from other desks). The repair is described in the catch-up memo (line 53) and in commit 140d6f1f80.
- Launch message: "PROME owes an independent re-run". DOCKET L1294's annotation of 2026-11-29 11:21 ET (prome-9b) already records one, with four mutants. This read is a second, consistent one.
- Brief step 1 says `git log -p --since=2026-11-28`. That works here, since the fix commit is dated 2026-11-29 01:35 EST.
