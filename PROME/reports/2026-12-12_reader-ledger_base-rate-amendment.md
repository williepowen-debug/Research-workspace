# Reader ledger: base_rate.py amendment (diff bd682cdd32, FORGE/tools/market-data/base_rate.py only)

Reader: independent, diff-bound, read-only. Date 2026-12-12. Live runs used: 0 (all probes offline: module imported under `.venv/bin/python`, `pull` and `now_eastern` monkeypatched, synthetic series).
Scratch scripts: /tmp/claude-1000/s/832076546842/scratchpad/ce/ce.py and /tmp/claude-1000/s/832076546842/scratchpad/ce/ce2.py

## ❌ findings

None. No changed line printed a wrong number, wrong date, wrong refusal or wrong exit code in any counterexample.

## ⚠️ findings (ranked)

**W1. A figure line "copied alone" still does not name its level or, for Reached, its direction (VERIFIED)**
- Claim: `fig()` docstring "One figure line that can be copied alone", and DAEDALUS's addendum to TERRY: "so a line copied alone still says what it is".
- Artifact: base_rate.py:213-216 (fig), :260-271 (Reached/Finished names), :284-286 (vol-matched names).
- Command: `ce2.py` run 3: `XYZ --below 20.73 --above 21.71 --sessions 10 --since 2020-01-01`.
- Observed: two Reached lines whose text differs only in the number and the ALREADY BEYOND aside, e.g. `Reached at some daily close inside the window: 3.1% (55 of 1,774 starting days 2020-01-01 to 2026-11-27, ...; level taken as a percentage distance from each starting close)`. Neither the $ level, the +9.98% distance, nor "above/below" is on the line; they are only on the LEVEL header above it. The basis phrase "level taken as a percentage distance from each starting close" also reads two ways: correct (the latest close's distance re-applied from each start) or the absolute-level reading (the $ level measured from each start). CE4 shows the two bases differ greatly on a trending series: 614 vs 0 of 2,806 starting days.
- Proposed change: put the level, side and distance into every fig line, e.g. `...; level $21.71 at or above = +9.98% from the latest close 2026-12-11, applied to each starting close)`. This removes both the which-level risk and the ambiguous basis. Borderline ❌ if TERRY relies on the packet's "copied alone" sentence on a multi-level run.

**W2. STALE FEED goes silent, with no note, once the clock passes the holiday table (VERIFIED)**
- Claim: "a feed behind the last completed session is flagged".
- Artifact: base_rate.py:110-122 (`expected_latest_session` returns None when `d.year not in years`), :176-180.
- Command: `ce.py` CE1 and CE2: `expected_latest_session(2028-01-03 10:00 ET)`, and `clean()` on a series ending 2027-12-31 with now = 2028-06-01 17:00 ET.
- Observed: None, and no STALE note on a feed five months behind. The check also returns None at 2024-01-02 09:00 (walks into 2023). Nothing tells the reader the check did not run.
- Proposed change: when `exp is None`, append a note "STALE FEED check not run: today is outside fetch.py's holiday table (2024 to 2027)". It is not reachable before 2028-01-01, so this is a dated caution, not a current error.

**W3. ONE-DAY MOVES note says "Each is in the counts" for moves outside the --since sample (VERIFIED)**
- Artifact: base_rate.py:169-175 (computed in `clean()` on the full history, before --since is applied in `report()`).
- Command: `ce2.py` run 3 (`--since 2020-01-01`, synthetic unadjusted 2:1 split dated 2014-05-26).
- Observed: `ONE-DAY MOVES of 30% or more: 1 (latest: 2014-05-26 -50.0%). Each is in the counts as a real move.` With --since 2020-01-01 that close is never read by `rates()`, so the sentence is false. It errs toward over-warning (safe direction), but it can send TERRY to second-source a date that does not matter. A pre-since move enters nothing, except the 21-session realized volatility of starting days within 21 sessions after it (INFERRED from line 184-192).
- Proposed change: list only moves at or after the first starting day minus 21 sessions, or reword to "in the history read; in the counts only if on or after the first starting day".

**W4. ONE-DAY MOVES shows only the latest 5; threshold misses 5-for-4 and 4-for-3 splits (VERIFIED for the 5-cap by reading line 172 and CE6 output; threshold INFERRED)**
- Artifact: base_rate.py:37, :169-175.
- Command: `ce.py` CE6 (6 moves listed as count 6, 5 shown).
- Observed: count 6, 5 dates shown; the oldest flagged date is not printed, so it cannot be second-sourced from the output. An unadjusted 5:4 split is -20% and a 4:3 split is -25%, below the 30% bar, and is not listed. This is inside the PARTLY disposition (6) and is stated here only so the limit is written down.
- Proposed change: print all dates when there are 10 or fewer; say in the note that splits smaller than 10-for-7 are not caught.

**W5. "holidays skipped" lists a holiday after the window's last session (VERIFIED)**
- Artifact: base_rate.py:87-95, :330-331.
- Command: `ce2.py` run 2: `--date 2026-12-26` with latest close 2026-12-11.
- Observed: `Window: 9 NYSE sessions after the latest close, ending at the close of 2026-12-24 (--date 2026-12-26; holidays skipped: 2026-12-25). NOTE: ...` The session count (9) and end date are correct; 2026-12-25 lies after the window, so "skipped" may be read as inside it. Harmless to the figure.
- Proposed change: only list holidays on or before `end`, or say "holidays between the latest close and --date".

**W6. Volatility-matched span reads like a contiguous range (VERIFIED)**
- Artifact: base_rate.py:283-286.
- Command: `ce2.py` "VM lines, no since".
- Observed: `961 of 961 starting days 2014-02-06 to 2026-08-25` — the span is exactly the first and last matched day (matches my independent computation), but the line alone does not say the 961 are scattered inside that range; only the preceding header line says so.
- Proposed change: "961 scattered starting days between 2014-02-06 and 2026-08-25".

**W7. STALE FEED may alarm on days the market really was closed but the table does not list, and for funds whose NAV posts after 16:30 (INFERRED, not run)**
- Artifact: base_rate.py:38, :110-122, :176-180.
- Observed by reading: an unscheduled NYSE closure (weather, mourning day announced late) or a mutual fund whose daily NAV bar appears in Yahoo after 16:30 ET would raise STALE FEED. Direction is "do not use" (safe), so it costs a re-run, not money.
- Proposed change: none required; optionally name these two causes in the note.

PRE-EXISTING (outside the diff, one line each): a zero close crashes `realized_vol` and `rates` with ZeroDivisionError (the new ONE-DAY guard avoids it, the rest does not); `check_symbol` accepts 7-day series such as BTC-USD, whose closes are counted as NYSE sessions.

## Checks that passed (VERIFIED, own counterexamples)

| # | Counterexample | Result |
|---|---|---|
| CE1 | `expected_latest_session` at Mon 09:00 (→ Fri 12-11), Fri 16:29 (→ 12-10), Fri 16:30 (→ 12-11), Thanksgiving 17:00 (→ 11-25), 2027-01-01 10:00 (→ 2026-12-31), 2027-01-04 09:00 (→ 2026-12-31), 2027-12-31 17:00 (→ itself) | PASS; 2028-01-03 and 2024-01-02 → None (W2) |
| CE2 | STALE FEED: Thu feed at Fri 17:00 fires; at Fri 16:00 silent; at Mon 09:00 fires; fresh feed silent; today's bar before 16:30 dropped and not flagged stale | PASS; silent past table end (W2) |
| CE3 | `sessions_to`: Fri → Sun refused rc-class; Fri → Mon n=1; 12-24 → 12-25 refused; 12-23 → Sun 12-27 n=1 end 12-24; 2024-01-02 → 2025-12-31 n=501; → 2026-01-06 n=504 allowed; → 2026-01-07 n=505 refused; → 01-08 refused | PASS (MAX boundary exact) |
| CE4 | Printed span vs independently computed first/last starting day, with and without --since 2019-03-15; percentage vs absolute basis comparison | PASS on spans; basis wording W1 |
| CE5 | New Sample branch: --since after last date; s0 = len-H (0 days); s0 = len-H-1 (1 day, normal branch); H = len and H > len with and without --since (old branch, correct wording) | PASS |
| CE6 | ONE-DAY MOVES with a 0 close and a negative close: no crash; -100%, +100%, -105% listed; negative-to-positive step skipped by the `> 0` guard | PASS (W4 on cap) |
| CE7 | `main()` end to end: Saturday run, --date Sunday → REFUSED rc 2; --date Sat 12-26 → Window names 2026-12-24, NOTE present, rc 0; ALREADY BEYOND wording on the Reached line itself and on the vol-matched Reached line; vol-matched span equals independently computed span (2014-02-06 to 2026-08-25, 961) | PASS (W3, W5, W6 seen here) |

Repository consumers of the old text: grep found no code parsing the output other than the author's own test (`test_base_rate.py:181`, counts the Reached string; the new ALREADY BEYOND name changes that string only when a level is beyond). TERRY's packet says to copy the script's own words, so the changed names reach cards by eye, not by parser.

## Verdict

Safe for first card use: **yes, within stated limits.** Every changed computation I probed (zero-session refusal, 504/505 boundary, weekend and holiday --date naming, STALE FEED timing around 16:30, Monday mornings and holidays, start-day spans with --since and for the volatility-matched subset, the new empty-sample branch, the big-move guard on zero and negative closes) produced the right number, date, refusal and exit code. The limits: (W1) a figure line does not carry its level or, for Reached, its direction, so on a multi-level run TERRY must copy the LEVEL header with it, despite the packet's "copied alone" sentence; (W2) the stale-feed check silently stops at 2028-01-01; (W3) with --since, the big-move note can name dates that are not in the counts.

## Not checked

No live run of the script (0 of 2 used); Yahoo's real bar timing around 16:30 ET and for mutual funds (W7 inferred); unscheduled closures; the author's tests and RESULT.md were not used as evidence; the NVDA second-source check (out of scope per brief); lines of the script outside the diff beyond the two PRE-EXISTING one-liners.
