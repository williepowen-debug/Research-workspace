# Reader ledger: base_rate.py second amendment (commit 88fd8aefd3)

Reviewer: independent reader, 2026-12-12. Scope: `git show 88fd8aefd3 -- FORGE/tools/market-data/base_rate.py` only. The working-tree file matches the commit (`git status` clean for that path). Evidence: my own offline counterexamples, using synthetic series with `pull` and `now_eastern` monkeypatched and the repo `.venv` python. Scripts and output: `/tmp/claude-1000/s/832076546842/scratchpad/final/ce.py`, `ce2.py`, `ce3.py` and `ce_out.txt`, `ce2_out.txt`, `ce3_out.txt`. Live runs: 0. The author's tests and RESULT.md were not used as evidence.

## ❌ findings

None. In every case I ran, each changed figure line printed the right level, side, signed distance, count, starting-day range and basis. Every new refusal and note fired where I expected it.

## ⚠️ findings

**W-A. A figure line copied alone still leaves out the window length or end date (Reached line), the ticker and the latest close's date (VERIFIED)**
- Claim: the brief's standard is that a line read entirely alone says what was computed. The Reached line (main and volatility-matched) does not say how many sessions the window has or what date it ends on. The Finished line gives "session H" but not the end date. No line names the ticker or the date of "the latest close $X".
- Artifact: `FORGE/tools/market-data/base_rate.py:233-235` (fig), `:279` (what), `:280-283` (Reached name).
- Command: `ce.py` CE8.
- Observed: `Reached at some daily close inside the window [$170.81 at or above, +10.00% from the latest close $155.28]: 23.8% (1,659 of 6,980 starting days from 2000-01-03 to 2026-11-12, about 349 non-overlapping windows; ...)`. Nothing in it gives 20 sessions, the end date, the ticker or the close date. The level, side and distance asked for under W1 are present and correct.
- Proposed change: add `H` and the window's end date (for `--date`) to `what`, for example `..., window 20 sessions to 2026-12-31, latest close $155.28 on 2026-12-11, XYZ`. Until that is done, a card copying a Reached line must also copy the `Window:` line. This matters most when one ticker is run at two horizons.

**W-B. At the --since boundary, the one-day-moves list is off by one session in both directions for the volatility-matched lines (VERIFIED)**
- Claim: the W3 filter `d2[i] >= since` has two problems at the edge of the sample.
  - (a) It lists a big move dated on the first sample day, but that move is in none of the main figures.
  - (b) It drops big moves in the 21 sessions before `--since`. Those moves still change which starting days the volatility-matched subset includes, and so change those figures. Each such move would need the second-source check, but the note no longer names it.
- Artifact: `base_rate.py:180-181`, `:185-186` ("Each is in the counts").
- Command: `ce.py` CE5, `ce2.py` CE10, `ce3.py` CE11.
- Observed:
  - (a) A +99% jump on 2015-01-05 with `--since 2015-01-05` is listed. The main figures are byte-identical when the jump is removed. The volatility-matched figures do change (390/2,651 vs 396/2,657).
  - (b) A jump on 2015-01-02 with `--since 2015-01-05` is not listed. The main figures are unchanged. The volatility-matched range moves from 2015-01-15 to 2015-02-02.
  - Size: at most about 21 starting days in a subset of thousands, a change of about 0.2 points in my case.
- Proposed change: list moves from 21 sessions before the first starting day. Word the note as "can affect the counts (volatility-matched selection included)", or say that moves within 21 sessions before `--since` affect only the volatility-matched lines.

**W-C. The zero-close and weekend refusals check the whole history, outside --since and including rows that would be dropped (VERIFIED behaviour; how often it happens is INFERRED)**
- Claim: three cases refuse the whole run, rc 2:
  - a single 0.0 close in 2000, with `--since 2015`;
  - a single priced Saturday row in 2005, with `--since 2015`;
  - a 0.0 bar dated today before 16:30. A NaN in the same place is dropped with a note and the run continues.

  The weekend message also says the series "trades outside NYSE sessions" even when there is only one stray row.
- Artifact: `base_rate.py:144-151`.
- Command: `ce.py` CE3 and CE4, `ce2.py` CE9.
- Observed: all three refused with rc 2. Each message names the first offending date, so the refusal can be traced. A legitimate series runs (rc 0). NaN and None closes are not treated as zero. A 1e-9 close is not refused: it runs, and the big-move note shows `+4479801560269.2%`.
- Proposed change: none needed before first use. The refusals fail safe (no figure printed, never a wrong one). Optionally, check only closes from `since` minus 22 sessions onward, and drop today's unfinished bar before the zero check. INFERRED: in yfinance 1.4.1 (`scrapers/history.py:519-525`), a row whose prices are all NaN or zero is removed when keepna is False, so stray all-NaN weekend rows are unlikely. I could not establish whether Yahoo ships priced weekend rows for US equities.

**W-D. The level and the latest close can print the same at 2 decimals, so only the distance's sign tells the side (VERIFIED)**
- Artifact: `base_rate.py:279`.
- Command: `ce.py` CE2.
- Observed: `--below 155.2754` against a close of 155.2816 prints `[$155.28 at or below, -0.00% from the latest close $155.28]` with no ALREADY BEYOND, which is correct at full precision. `--above` at the same level prints ALREADY BEYOND. The sign follows the direction in all four cases (+0.00 or -0.00), and the figures use the exact distance.
- Proposed change: none needed. Optionally print the distance to 3 decimal places of a percent, or the close to 4 decimals, when the level and the close are within 0.01%.

**W-E. Wording: "scattered between 2000-02-01 to 2026-11-12" (VERIFIED, cosmetic)**
- Artifact: `base_rate.py:233`, `:304-306`.
- Command: `ce.py` CE8.
- Observed: "between ... to" is ungrammatical. The meaning is clear and W6 is addressed.
- Proposed change: `between {a} and {b}`.

## Counterexamples (all mine, all run)

| # | Probe | Result |
|---|---|---|
| CE1 | Four levels mixed: above (normal), above (ALREADY BEYOND), below (normal), below (ALREADY BEYOND). Each figure line's bracket checked against the header, checked for carry-over of another level, and printed counts checked against an independent recount at the exact distance | PASS. All 4 brackets are right (signs +10.00, -5.00, -10.00, +5.00). No carry-over. Reached and Finished counts match the independent recount exactly |
| CE2 | A level 0.004% from the close, both sides and both flags | PASS on sign and side; W-D caution |
| CE3 | Zero close (old, with --since), NaN, None, 1e-9, zero as the latest close, and a legitimate series | PASS on behaviour (refuses only <= 0; legitimate series rc 0); W-C caution |
| CE4 | Weekend rows: a stray NaN-close Saturday, a priced Saturday outside --since, a Saturday bar dated today | All refused rc 2 with the date named; W-C caution |
| CE5 | Big move dated exactly on --since, on the day after, on a weekend --since, and on the day before. Membership in the counts checked by removing the move | Off by one at the boundary; W-B |
| CE6 | --date of 12-24, 12-25 (holiday), 12-26, 12-27, 12-28, 2027-01-01 (holiday), 01-04, 01-18 (holiday), 01-19 | PASS. A holiday on the target date or after the window's end is never listed; holidays inside the window are listed; the NOTE names the real end session |
| CE7 | NOT RUN note at 2027-12-31 17:00, 2028-01-01 Sat, 2028-01-03 09:00 and 17:00, a stale 2026 feed, and a fresh 2026 feed | PASS. It fires only when the check cannot run (2028, naming 2028). It never prints alongside STALE FEED. STALE fires only on the stale feed |
| CE8 | Volatility-matched lines carry the same bracket and "scattered between" | PASS; W-A and W-E seen here |
| CE9 | A 0.0 bar dated today before 16:30 | Refused rather than dropped; W-C |
| CE10/11 | Volatility-matched sensitivity to a move on, or just before, --since | W-B |

## Verdict

Safe for first card use: **yes, within stated limits.** On the counterexamples above, every changed line prints the right level, side, signed distance (including ALREADY BEYOND, where the sign runs against the side), count and starting-day range. The distance shown is the one `rates` applies, confirmed by an independent recount. Several levels in one run do not bleed into each other. The W5 holiday list, the W2 NOT RUN note and the two new refusals behave as claimed. The refusals fail safe and are never silent.

The limits:
- (W-A) A Reached line copied alone does not say the window length or end date, the ticker or the close date. A card must copy the `Window:` line with it.
- (W-B) With `--since`, the big-moves list is off by one at the boundary and misses moves just before it that still shift the volatility-matched figures. The effect is small.
- (W-C) One bad row anywhere in the history refuses the whole run.

## What I did NOT check

- No live run (0 of 1 used). Real Yahoo output for weekend rows, zero closes and bar timing is not established.
- The author's 34 tests.
- Code outside the diff, apart from reading the `rates` function to confirm which distance it uses.
- Whether yfinance's `.date()` on its index could ever shift a US-equity bar onto a weekend: INFERRED not, not tested.
- The W7 false-alarm cases (unscheduled closure, late-priced fund) beyond reading the note text.
- The W4 smaller-split gap, which is stated and not fixed: confirmed only that the note text says so.
- PRE-EXISTING, one line: on a holiday-table edge year, `expected_latest_session` could return None from walking back across a year boundary, and the note would then name `now_et.year` rather than the uncovered year. This cannot happen with the 2024 to 2027 table before 2028.
