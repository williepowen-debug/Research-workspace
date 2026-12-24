# SR-1 independent read, 2026-12-24 (reader; repository read-only)
Checked: working copy of PROME/tools/forecast_report.py (sha1 d10ff5f9...) against HEAD's copy.

## Verdicts
| # | Verdict | Own evidence |
|---|---|---|
| 1 | MET | all 13 marked cells (all VIOLET) read None; none shows 2026-12-24 in any list |
| 2 | MET | 714 rows, 47 files, 14 list names: only those 13 rows differ, only in `resolved`; class and membership same everywhere; report text identical |
| 3 | MET | each stated form run through the new helper |
| 4 | MET | F-B, L2, L4, L5: decided True -> False in the marker version only; 9 typed rows stay decided (8 HIT/MISS + 1 VOID) |
| 5 | MET | Brier 0.229, n=366, VIOLET scored 7, before and after; no timing class moves |
| 6 | MET | VIOLET line same as author's before capture; 20/20; mover and validator have no uncommitted edit |
| 7 | MET | selftest PASS 82, rc 0; list test 11 OK |
| 8 | simulation behaves as expected | 5 markers replaced on a copy: exact days shown, 8 others None, validator still 12 legacy and 0 defects, no timing class moved |

## Findings
- ❌ OUTSIDE THE DIFF. AGENTS/DAEDALUS/scripts/scorecard.py DOES read this cell (line 334, any ISO date); the acceptance file's "reads status words, not this cell" is wrong. Marker -> 2026-12-24. VIOLET is unregistered, so no effect today. HAWK and ZHAO are registered: moving them in scratch made HAW-16, HAW-17, ZHA-13 count as resolved in the 12/18-12/24 window (before: date not seen).
- ⚠️ OUTSIDE THE DIFF. dark_window_check.py line 118 (replay mode only) reads the marker as 2026-12-24, so for an as-of before that day a marked closed row counts as open.
- ⚠️ Bounds in other words still become the day: `by 2026-12-24`, `prior to`, `on or before`, `pre-2026-12-24`, `<`, `≤`, `(before 2026-12-24)`, `before2026-12-24` -> 2026-12-24. None is live. Validator rejects all of them.
- ⚠️ Reader is wider than validator: `Before 2026-12-24 (x)`, ` before 2026-12-24`, `before  2026-12-24`, `before 2026-11-01` -> reader None, validator "closed with no Date_Resolved" and no historical treatment. Both say no date; the validator is loud.
- ⚠️ Exact `2026-12-24` on an old status word: reader dates it, validator flags the word. VIOLET must not fill 12/24 itself.
- ⚠️ Known date can now be later: open 12/20, closed+marker 12/28: known 12/24 -> 12/28. Unmapped word+marker 12/23, then HIT at a new 40% on 12/26: AFTER -> SAME-DAY. Fixture only; no real row does this.
- ⚠️ If the mover were run on the VULCAN archives (20 rows) and WATT archive (16), which have no date column, the Outcome-cell date read today is lost in the live row. The validator skips archive paths.

## Scripts
compare.py (rows, lists, raw cells), pinned.py (history and timing at one pinned commit; scorecard probe), counter.py (counterexamples, simulation); outputs *.out; rep_old.md, rep_new.md; old.py, new.py; VIOLET_sim.tsv

The repair does what it says and nothing else: yes
