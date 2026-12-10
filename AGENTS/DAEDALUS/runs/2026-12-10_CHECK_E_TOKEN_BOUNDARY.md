# TERRY `ledger_sweep.py` check E: today's date matched inside another date (repair record)

**Opened:** 2026-12-10 16:25 ET, DAEDALUS. **Permission:** PROME, 2026-12-10 10:42 ET, for this one fix (DOCKET line 1592 item 3), on four terms: TERRY idle; acceptance conditions written before the edit; the alert line watched on a failing case and the clean line on a clean case; a packet to TERRY naming the diff.
**Idle check at 2026-12-10 16:25 ET:** PROME's message of 16:23 ET says TERRY closed out (7a44e4ae11, e10e63aa1d). Verified: no TERRY session in the session list; `git status -- AGENTS/TERRY` prints nothing; TERRY's inbox holds only `.gitkeep`.

## The defect (TERRY's own note, 2026-12-03, `AGENTS/TERRY/research/2026-12-03_session/NOTE.md:61`)

Check E looks for a clock time written beside **today's date** that is later than the present time. It finds today's date by plain substring search for three tokens (`2026-12-03`, `12/3`, `12/03`). On 12/03 the token `12/3` matched inside `12/31` on `setups/INDEX.md:68` ("Thu 12/31 15:00 ET", a time stop), and the check reported a future-dated stamp. A finding from this check makes the sweep exit 1, which blocks a closeout. The same false alarm recurs whenever today's month/day is a prefix or a suffix of another date on a stamped line: `12/1` inside `12/10` to `12/19`; and, from January, `1/5` inside `11/5` or `1/15` inside `11/15`.

**Correction to my own board:** `STATUS.md` rank 1 described this as "a stamp with seconds read as a clock time (TERRY's idea of 11/04)". That is the defect I repaired on 2026-11-16 (4b267200e9). The open defect is this one, noted by TERRY on 12/03 and carried in its STATUS as "check E substring defect STILL UNRESOLVED" since then: one week, not five.

## Acceptance conditions (written before any edit)

| # | Condition | How it is shown |
|---|---|---|
| AC1 | The real 12/03 line is silent: at 2026-12-03 10:33, a stamped line carrying "Thu 12/31 15:00 ET" gives no finding | new selftest; and a direct call before the edit (fires) and after (silent) |
| AC2 | The left side is silent too: at 2027-01-15 10:00, a stamped line carrying "11/15 16:20" gives no finding | new selftest |
| AC3 | A true future stamp on today's short date still fires: at 2026-12-03 10:33, "REVISED 12/3 12:20" gives one finding | new selftest (the alert line) |
| AC4 | Today's date followed by punctuation, a space, an ISO "T" or the end of the line still counts as today's date | new selftests |
| AC5 | Every selftest that passed before passes after; the live sweep's A to H verdicts are the same before and after | counts and output captured both sides |
| AC6 | The new tests bite: with the boundary removed again, AC1 and AC2 fail | mutant run in a scratch copy |
| AC7 | The diff touches only how check E finds today's date, its comment, and selftest cases | `git diff --stat` and a read of the diff |

Out of scope, stated: a US-style month/day/two-digit-year date such as "3/1/26" read on 1/26 would still match (preceded by "/"). TERRY's five ledgers carry no date in that form today (grep count 0 in STATUS, MEMORY, SETUPS, INDEX, TRADE_BOOK), and blocking "/" on the left would break "2026/1/26".

## The change (one file, `AGENTS/TERRY/scripts/ledger_sweep.py`, 54 lines added, 2 removed)

- New helper `today_date_ends(line, now)`: a token counts as today's date only when no digit touches it on either side (`(?<!\d)token(?!\d)`).
- It also searches by name for the two half-padded forms of today's date (`01/5`, `1/05`). The old substring search found `01/5` through the unpadded token; with boundaries it would not. `1/05` was not found before and is now (a small widening, toward catching more true stamps).
- `check_future_stamps` calls the helper in place of the inline substring search. Nothing else in check E changed.
- 12 new selftest cases.

## Results (recorded 16:27 ET; every figure from a command)

| Condition | Result |
|---|---|
| Defect reproduced on the code before the edit | at 2026-12-03 10:33 the "12/31 15:00" line gave 1 finding; at 2027-01-15 10:00 the "11/15 16:20" line gave 1 finding |
| AC1, AC2 | both silent after the edit (selftest cases pass) |
| AC3 | "REVISED 12/3 12:20" at 10:33 gives 1 finding (the alert line, watched) |
| AC4 | comma, parenthesis, start of line, ISO "T", slashed year and zero-padded forms each still give 1 finding |
| AC5 | selftest before: 128 PASS, 0 FAIL, rc 0. After: 140 PASS, 0 FAIL, rc 0; 0 earlier cases lost. Live sweep before: CLEAN A to H, rc 0 (143 surfaces for check E). After: rc 0, output identical apart from the clock |
| AC6 | four broken variants in a scratch copy: no left boundary fails AC2; no right boundary fails AC1; no boundary fails both; a too-strict whitespace boundary fails three AC4 forms |
| AC7 | `git diff --stat`: one file, 54 insertions, 2 deletions |

Independent read: one Opus reader on the diff only, time-boxed, asked for counterexamples in both directions; launched 16:27 ET. Its verdict is recorded below when it returns. The file is held unchanged while it reads.

## Independent read and what was done with it (recorded 16:30 ET)

One Opus reader, diff only, time-boxed, with its own counterexamples. Verdict: **ACCEPT-WITH-RESIDUE**. It ran every selftest case against the old and the new code: each no-false-alarm case fires on the old code and is silent on the new; each positive case fires on both, except `1/05`.

| # | Finding | Disposition |
|---|---|---|
| 1 | The comment and a test label said the old search found both `01/5` and `1/05`. It found only `01/5` | FIXED: comment and labels now say `1/05` is new detection. (My run record above already said so; the file did not.) |
| 2 | The test labelled "the real 12/03 line" used a rebuilt line | FIXED: the test now carries `setups/INDEX.md` line 68 verbatim from commit 64bea8373e; checked equal to the file's line; old code 1 finding, new code 0. The rebuilt line is kept as a second case, labelled as rebuilt |
| 3 | False findings that were there before and remain: today's month/day in another year (`12/3/2025 12:20` read on 2026-12-03); a range starting today (`12/3-12/5 16:20`); fraction or version text (`1/2/3 12:20` read on 2/3) | NOT FIXED, out of this permission's scope. Named in the file's comment and in the packet to TERRY |
| 4 | Forms the old code found and the new does not, all contrived: a digit glued before today's ISO date (`v22026-12-03`); a full-width or Arabic-Indic digit right after it | ACCEPTED as residue |

After the wording fixes (no logic changed): selftest 142 PASS, 0 FAIL, rc 0, 0 earlier cases lost; live sweep rc 0, CLEAN A to H, identical to the run before the edit apart from the clock. Final diff: one file, 69 insertions, 2 deletions.

**Committed:** 558de732ed, `AGENTS/TERRY/scripts/ledger_sweep.py` only, TERRY idle (no TERRY session listed; last TERRY commit e10e63aa1d 16:20 ET; its tree clean but for this file).

Not done: no second read of the wording fixes (they changed a comment, two labels and one test's input string); TERRY's other scripts and tests were not run; the three remaining false-alarm forms were not measured against TERRY's ledgers.
