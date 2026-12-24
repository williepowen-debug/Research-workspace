# LEDGER: settled_bars.py repair (commit 4792b76cef), independent read, 2026-12-24
Script tested: AGENTS/REGINALD/scripts/settled_bars.py, sha256 b8da2b159b75..., working copy unmodified. Offline; sockets blocked in the harness.
Harness substitutes yf_closes, urlopen (so the real nasdaq_closes parser runs) and the clock, and calls the real main().
Prices are synthetic; the session calendar in the harness is mine (weekdays less 11/26, 12/25, 1/01, 1/18).

A. Conditions
 1 NOT MET in full. MET for an interior or latest-day gap (C02, C03, C06, C17, C27). NOT MET when Yahoo's gap is at the OLD end of the span (C19, C20, C21, C23, C24, C33) or with --days 0 (C26). VERIFIED.
 2 MET for the default 10 and for 30 (C01, C18, C25, C34). Caveat F4 for --days 79+. VERIFIED.
 3 MET. One-cent disagreement prints DISAGREE and exits 2, old and new alike (C07, C09). VERIFIED.
B. YES. Smallest input: `KRE`, default days, run Mon 2026-12-28 08:30 ET, Yahoo lacking only 2026-12-11, Nasdaq full: nine "agree" rows, exit 0 (C33). VERIFIED.

## F1 ❌ A Yahoo gap at the old end of the span is invisible (VERIFIED)
- Claim: the lower bound is Yahoo's own oldest printed date, so the short route sets the span it is checked on.
- Artifact: settled_bars.py line 70 (`min(primary) <= d`), called at line 138.
- Command: harness.py C19, C20, C21, C24; harness2.py C33 and sweep.
- Observed: exit 0, all rows "agree", missing date not named. C20: Yahoo returns ONE bar, Nasdaq 13: one "agree" row, exit 0. Sweep of every single-day Yahoo gap in the last 10 sessions, weekday runs 12/01/2026 to 1/29/2027: 13 of 407 runs exit 0, incl. run dates 12/28, 12/29, 1/04, 1/05, 1/06. Cause: 17 calendar days hold 10 or fewer sessions around holidays. With --days 18 or more (run 12/24) the oldest session is always exposed.
- Bound: with days >= 1 and at least one Yahoo bar, a gap newer than Yahoo's oldest bar, the latest settled day included, IS caught.
- Proposed change: take the last `days` dates of the UNION of both routes' settled dates and require each on both; also exit 2 if fewer than `days` sessions are available; pull more calendar days.

## F2 ❌ An incomplete (NaN) Yahoo bar at the old end also exits 0 (VERIFIED)
- Claim: same hole; the date is printed as NOT GRADED but the exit code is clean.
- Artifact: lines 141-142 (no rc change), with line 70.
- Command: harness.py C23. Observed: "2026-12-18 NOT GRADED", exit 0. (Interior NaN, C08, exits 2.)
- Proposed change: the F1 fix covers it.

## F3 ❌ --days 0 compares nothing and exits 0 (VERIFIED; unlikely input)
- Artifact: lines 113, 128, 135, 138. s is not empty, tail(0) is.
- Command: harness.py C26. Observed: header only, exit 0, with 12/22 missing on Yahoo.
- Proposed change: refuse days < 1; test the printed rows for emptiness, not s.

## F4 ⚠️ New false alarm on long spans (VERIFIED under an assumption)
- Claim: Nasdaq request has limit=60 (line 55); the repair now treats a Nasdaq-less date as exit 2 (line 132).
- Command: harness.py C29, harness2.py scan. Observed: clean data, --days 90: new 2, old 0; first alarm at --days 79. Whether the live API honours the limit: UNKNOWN (no network).
- Proposed change: scale the limit with days.

## F5 ⚠️ Author tests do not exercise the repaired exit path (VERIFIED)
- Artifact: selftest lines 73-102 calls settled_closes and missing_dates only, never main().
- Command: mutant_settled_bars.py (main's `rc = 2` after a missing date replaced by `pass`) --selftest. Observed: 8/8 PASS, rc 0.
- Also: no gap at the old end is tested; the "older-than-window" case asserts the F1 behaviour as correct. The "live rc 2 on KRE and WAL" is stated in reports/2026-12-23_after-close/README.md; no captured output found there (INFERRED from file list).
- Proposed change: add cases that run main() with substituted routes and assert exit code and named date.

## F6 ⚠️ Today's row absent on Yahoo but present on Nasdaq is silent (VERIFIED)
- Artifact: line 70 `d < today`. Command: harness.py C30 (evening 12/23). Observed: exit 0, no mention of 12/23.
- By design today is not settled; but no line says today is ungraded. Proposed change: print one NOT GRADED line for today whenever either route has it.

## F7 ⚠️ A second symbol is silently ignored (VERIFIED)
- Artifact: line 112. Command: harness.py C31 (`KRE WAL`). Observed: KRE only, exit 0; WAL never checked. Pre-existing. Proposed change: refuse extra arguments or loop over them.
- Same lines: `--days 10 KRE` takes "10" as the ticker (INFERRED from lines 108-112; C32's fixture ignores the ticker name).

## F8 ⚠️ Neighbour outside this script: thresholds.py can still read the 12/22 case clean (VERIFIED for get_settled)
- Artifact: scripts/thresholds.py lines 86-103. It uses Yahoo alone, with Yahoo's SPY as the calendar check. Yahoo dropped SPY's 12/22 bar too (nasdaq_1222_reread.txt).
- Command: harness2.py, last block, clock 12/23 08:30 ET. Observed: returns KRE 60.70 and WAL 62.88 dated 12/21 as the latest settled closes, no warning. Exit code of a full thresholds.py run: not run.
- Proposed change: use a calendar that is not Yahoo's, or the Nasdaq dates.

## F9 ⚠️ Nasdaq-side gap is shown only as "n/a —" (VERIFIED)
- Artifact: line 134; C05. Exit 2 is right and the date is on the row, but no words say MISSING. Also the docstring's exit-0 line (13) still says "every shared date". Proposed change: print "MISSING on Nasdaq"; reword.

## Set aside
- Shifted date labels: a shifted label leaves both routes with unmatched dates; only the UTC index was run (C18, 0).
- Zero on both routes: same class as the declared both-routes limit.
- Missing on both routes: declared, not re-reported.
