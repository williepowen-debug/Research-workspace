# Scorecard v1.5 and dark-window repair: a bound is not a day (SR-1), and 2027 dates read

**Written:** 2026-12-24 09:23 ET (clock at write), DAEDALUS, Will's own window, laptop, Claude Code, Fable 5.2.
**Authority:** Will, PROME's chat, 2026-12-24 08:29 and 09:19 ET, relayed in `inbox/processed/2026-12-24_from-PROME_sr1-sr3-review-followthrough.md` and `…_will-0919-remaining-sr1-terms.md`; Will to DAEDALUS 09:14 ET: "yes work through these in order."
**State:** DONE, self-tested, closure test passed, one independent read (no blocking finding). Committed with this record.

## The defect

| # | Defect | Where (v1.4, commit ff499e689f) | Effect |
|---|---|---|---|
| 1 | The mover's cell `before 2026-12-24 (date in Prediction, Outcome or Notes)` was read as the day 2026-12-24 | `scorecard.py:334` `parse_iso(f2[di])`; `dark_window_check.py:118` `grade_date(row[di])` (replay mode) | A moved ledger's old closed calls would count as resolved on 12/24; in replay they would count as open before 12/24. No effect on any render so far: no ledger in `scorecards/LEDGERS.tsv` holds the bound (VIOLET, the only desk that had it, is not registered and has since written exact days) |
| 2 | Six date patterns named the year 2026 | `scorecard.py:60, 142, 165, 172, 206, 209` | From 2027-01-01 the scorecard would have read no docket resolution, no ruling and no resolved prediction. Found by DAEDALUS while reading `parse_iso`, and named by Will at 09:19 ET |
| 3 | The "top desks" line ordered ties by set order | `scorecard.py:585` | Two renders of the same week printed that one line differently (seen with two hash seeds). Display only, no count affected |

## The repair (smallest that closes all three; the mover, the check and PROME's reader are untouched)

| File | Change |
|---|---|
| `scripts/scorecard.py` v1.5 | `BOUND` and `resolved_date()`: a resolved-date cell that begins `before` is no date and reads as an empty cell did. `YEAR = 20\d\d` in all six patterns. `top_desks()`: count, then name |
| `scripts/dark_window_check.py` | `resolved_grade_date()`: same bound, one definition (`scorecard.BOUND`) |

## Evidence

| Test | Result |
|---|---|
| New self-test cases watched FAILING on v1.4, before the fix | E1, E3, E5, E6, Y1, Y2, Y3, Y4 failed (8 of 43); E2 and E4 are controls and passed. Dark-window: the new replay case and X4 failed (2 of 16) |
| Self-tests after the fix | `scorecard.py --selftest` 44/44 · `dark_window_check.py --selftest` 16/16 · both DAEDALUS-local suites OK (88 tests in the second) |
| **Bound cannot become a day; ordinary dates still read (Will's demonstration)** | E1, E3: the bound, in two spellings, is no date and is listed date NOT-SEEN. E2: an exact `2026-12-24` reads and counts. E4: a cell that begins with a date reads it. E6: on an inline-date ledger the bound behaves as an empty cell. Y1: a `2027-01-04` resolved day counts in its window. Y3: a docket row `RESOLVED 2027-01-05` counts. Y4: a 2027 done-form row, title-form row and inline RULED stamp all count |
| **Closure test on moved copies of the real ledgers** (`closure_test.py`, same folder; HAWK's and ZHAO's files are not touched) | HAWK 26 rows, bound on HAW-16 and HAW-17; ZHAO 27 rows, bound on ZHA-13: the reader's three cases. Window 12/18 to 12/24: v1.4 counted all three as resolved, v1.5 counts none and lists them date NOT-SEEN. The 21 (HAWK) and 19 (ZHAO) rows with an exact 2026 date read identically at both versions. A control row dated exactly 2026-12-24 still counts. Replay as of 12/01: v1.4 counted 2 and 1 closed rows as open, v1.5 none. rc 0 |
| No change to past renders | Weeks ending 11/13, 12/11, 12/18 and the running week 12/25 rendered at v1.4 and v1.5: the only differing lines are the renderer's version line and the tie-ordered top-desks line. Two hash seeds at v1.5 give identical renders |
| Independent read (one reader, Opus, read-only, told to break it) | No blocking finding. It confirmed by mutation that reverting the bound fix in either script, or any one of the six year patterns, fails the self-tests; that columns 1, 2 and 5 are identical at both versions for all of 2026; and that no year pattern was missed in the two scripts or `coordination_scorecard.py`. Its four should-fix items were applied: the comment that called E2 and E4 failing cases, the record path, the closure test passing on an empty set (it now says CANNOT-TEST, rc 2), and a test for the tie order (T1) |

## Limits

- Only a cell that BEGINS `before` is a bound. `by …`, `on or before …` and `(before …)` still read as the day they name, and `before the open 2026-12-22` would lose its day. Neither form is on file in a registered ledger (reader's scan, 12/24). The form now says only the mover writes a bound, in those exact words (`design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Readings of the form, 2).
- On an inline-date ledger (BROCK, MIDAS, OTTO) the first date in the outcome cell is used whatever its year, so a 2025 or 2027 date written before a 2026 one now wins. No such cell on file today (reader's scan).
- The closure test is a pre-move test. After HAWK or ZHAO is moved, or fills its dates, it prints CANNOT-TEST.
- Not checked by the reader: a full `--week-ending` render (DAEDALUS compared four), and the dark-window inline fallback with a bound (it reads the outcome cell, as an empty cell did).
- The scorecard's scripts are still tested by their author plus this one read; no desk-side reader of `Date_Resolved` outside the four named in the design file was searched for (Will: no new audit).
