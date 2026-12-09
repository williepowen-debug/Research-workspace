# QUBE expected moves: daily and weekly bands, written before, graded after

**Authority:** Will, 2026-12-07 in QUBE's window. His ask, 10:35 ET, verbatim: *"I think we should do things like have daily or weekly expected moves.  Is that possible?"* His choice, 10:36 ET, verbatim: *"A"*, on QUBE's option A as worded 10:35 ET: *"I compute the QQQ straddle myself from the options data I already pull each day, labelled as the market's price. VIOLET keeps the interpretation: whether options are cheap or expensive, and what that means."* Charter § Expected moves.

**Rules written 2026-12-07 10:37 ET (`date` 10:37:27), BEFORE the first band is computed or any outcome read; the commit of this file is the timing receipt.** A rule changed later is a new version, labelled, from its date; past rows are never re-graded under it.

## What a band is

A band is a range around a settled QQQ close inside which QQQ is expected to close at a stated later session, about two times in three if the band is honest. Every band is **one standard deviation** wide on each side, so every source has the same honest target: **68.3% of grades INSIDE**. A band is descriptive: never a gate, a trigger or a rule, and never a trade instruction.

## When

- **DAY band:** after each settled regular-session close (the base), for the next session's close (the target). Written every session.
- **WEEK band:** after the last session of a calendar week closes (usually Friday), for the last session of the next calendar week.
- Written only after the base close is settled (after 16:00 ET, the vendor's daily bar for the base date present) and not after 20:00 ET. A band not written in that window is a GAP, logged as such; it is never written late from stale quotes.
- **Sessions and targets come from the QQQ option chain itself:** QQQ lists an expiry every trading day, so the DAY target is the first listed expiry after the base date, and the WEEK target is the last listed expiry in the next Monday-to-Friday week. N = the number of listed expiries in (base date, target date] = the sessions covered. This handles holidays without a calendar file.

## Four sources, each its own row

| Source | Band (1 sd, as a % of the base close) | Label |
|---|---|---|
| **STRADDLE** | at-the-money straddle for the target expiry ÷ base close × 1.2533 (= ÷ √(2/π): a fair straddle is worth about 0.80 sd) | the market's price, read by QUBE; what it says about cheap or rich is VIOLET's |
| **VXN** | ^VXN close on the base date ÷ 100 × √(N/252) | the Nasdaq-100 volatility index (an index, 30-day, NDX not QQQ), scaled; plain arithmetic |
| **RV20** | standard deviation of the last 20 daily log returns of QQQ's close × √N | QQQ's own recent movement |
| **RV252** | the same over 252 returns | QQQ's own movement over a year |

**Straddle details.** Strike = the listed strike nearest the base close (a tie takes the lower strike). Each leg's price = the mid of bid and ask when both are above zero and the leg's spread is at most 25% of its mid (basis MID). If either leg fails that, each leg's last trade is used only if both last trades are on the base date at or after 15:45 ET (basis LAST, labelled). Otherwise the STRADDLE row is UNAVAILABLE for that band, with the reason; no other substitute. The raw straddle (dollars), strike, expiry, each leg's price and the quote basis are kept in the row. ⚠️ Option quotes read after 16:00 ET are the vendor's last quotes, which may not match the 16:00 underlying close exactly; a strike off the close by up to $0.50 adds a little intrinsic value. Both are stated, not corrected.

**The base close** is the Yahoo daily bar Close for the base date, unadjusted, read from `collection/prices/QQQ.csv` after `routine.py` has appended it (the 16:00 regular-session close; D:L1435 item 4 checks it is not folded with the 23x5 night session).

## Grading

At the target date's settled close (same vendor and bar): move = target close ÷ base close − 1. **INSIDE** if |move| ≤ the band's %, else **OUTSIDE-UP** or **OUTSIDE-DOWN**. Also kept: the move in sd units (move ÷ band %). A band whose target bar never posts, or whose base was wrong, is **VOID** with the reason.

**Reading the record (pre-stated):** per source and horizon, the share INSIDE with its count. No source is called overpriced (well over 68%) or underpriced (well under) before **20 graded DAY bands** or **12 graded WEEK bands** for it. Under that, it is TOO FEW TO SAY, with the counts. Daily bands overlap nothing; weekly bands overlap nothing; DAY and WEEK records are never pooled. One vendor throughout.

## Ledger

`workbook/EXPECTED_MOVES.tsv`, append-only. A BAND row is written once and never edited; its grade is a NEW GRADE row citing the band's ID. Script: `collection/expected_move/expected_move.py` (`--write` after a close, `--grade` for open bands whose target close has posted; run with no flag to print without writing). Each run's full output is saved in `collection/expected_move/runs/<date>_<HHMM>.txt`.

## Reading rule v2 (written 2026-12-07 16:2x ET, before the first band was written or graded; forward-only)

**Why:** QUBE's research report of 2026-12-07 (`collection/literature/reports/QQQ expected moves and tracking.md`, ranks 1 and 2) showed that "well over / well under 68%" at 20 or 12 grades cannot support a verdict (at n=20, about 9 to 18 INSIDE fit an honest 68.3% band: 9–17 on the report's equal-tailed reading, 10–18 on scipy's exact two-sided test this script uses), that an honest band can land above 68.3% (fat tails: about 69–72% for history bands, higher for ^VXN), and that coverage alone cannot rank sources. Rule v1 above was written 10:37 ET today; no band existed under it, so nothing is re-read.

**At every reading, per source and horizon, the script prints:** INSIDE count and n; the exact two-sided binomial p-value against 68.3%; the Clopper-Pearson 95% interval; the chance this n would detect a true 55% or a true 80% band (the same exact two-sided 5% test; at n=20 about 25% and 7%, at n=60 about 45% against 80%); the mean and median |Move_sd| (an honest normal band: 0.798 and 0.674); the share beyond 2 sd (honest normal 4.6%); and the interval score at the 68.3% level (width + penalty for misses, lower is better; Gneiting and Raftery 2007).
**A source is called too wide or too narrow only when its INSIDE share is outside the exact 95% region against 68.3%.** Inside that region it is NOT DISTINGUISHABLE at its n, with the detection chances printed beside it. The 20-DAY and 12-WEEK minimums stay as the floor before any reading. A share in the low 70s is not read as overpricing by itself. Sources are ranked by mean interval score, never by coverage alone.

**Addendum, 2026-12-07 16:3x ET (write timing, not reading):** the first write (16:31 ET) recorded the DAY VXN band for base 12/07 as UNAVAILABLE because Yahoo had not yet posted the 12/07 ^VXN bar (on 12/04 it posted near 17:00). That row stands (EM-QUB-0002, append-only). From now on the script HOLDS a VXN row whose base bar has not posted, instead of writing it UNAVAILABLE, until 19:45 ET; a re-run of `--write` before 20:00 adds it once the bar posts; after 19:45 it is written UNAVAILABLE with the reason.

**Addendum, 2026-12-08 19:4x ET (a view and a file name, not a rule; Will in this window 19:37 ET, verbatim: "We should save or record how our expected move performance has gone.  Does that make sense?"):** every `--grade` or `--write` run, and `--scorecard` on its own, rebuilds `collection/expected_move/SCORECARD.md` from the ledger: the reading-rule v2 record in plain words, every grade day by day, and the ranges still waiting. It is a view: never edited by hand, and the ledger wins on any difference. It computes nothing the printed record does not (one function feeds both). Run files are now named `runs/<date>_<HHMMSS>_<mode>.txt`, because two runs in the same minute overwrote each other on 12/08 16:31 (the grade text was restored to `runs/2026-12-08_1631_grade.txt`).
Same evening, 19:4x ET, on a review Will relayed: a run file is now created exclusively and never overwritten (a numbered suffix if the name is taken, even within one second), and SCORECARD.md's reading note now says plainly that TOO FEW TO SAY or NOT DISTINGUISHABLE is the likely reading for a long time (detection chances at 20 and 60 days, from rule v2 above), that the Score column is the earlier comparative signal with no rule yet for when a gap in it is readable, and that sources graded on the same day share one move.

## Score reading rule v1 (written 2026-12-08 20:0x ET on Will's "yes" in this window 20:04 ET; before any grade after the first; forward-only)

**What it reads:** which of two sources draws the better ranges over the same days, by the interval score at the 68.3% level (width plus 2/0.317 times any miss, in percentage points; lower is better; Gneiting and Raftery 2007). Coverage alone cannot rank sources (rule v2); this rule is how they are ranked.

**Seen before writing it:** one graded day (12/08, all three sources INSIDE on one +0.86% move), and a historical check on QQQ's own history, `collection/studies/2026-12-08_score-readability/` (one vendor, Yahoo). That check found the Score is slow, not quick: over 20-day blocks a paired test separated two sources only 6–19% of the time, and when it did it pointed against the full-sample answer about 25–30% of the time. Over 40–60-day blocks, VXN against the one-year history separated 30–32% of the time and always the full-sample way (31 and 20 blocks). The better source also changes with the market: 20-day history against one-year history flips sign by year (one-year better most years; 20-day better in 2005, 2013–2015, 2024).

**The rule, per horizon, per pair of sources:**
1. Only target dates both sources graded. The gap each day = source A's score minus source B's.
2. **Floor: 40 common DAY dates; 20 common WEEK dates** (the WEEK floor is chosen, not checked on history). Under the floor: TOO FEW TO SAY, with the count; the mean gap is shown and labelled NOT READ.
3. At or over the floor: a paired t-test on the daily gaps (at a one-session horizon this is the Diebold-Mariano test with the Harvey-Leybourne-Newbold small-sample correction), two-sided, with Holm's correction across that horizon's pairs at 5%; AND a Wilcoxon signed-rank test on the same gaps at p < 0.05.
4. Both pass: "<lower-scoring source> SCORED BETTER over these N dates". One passes: NOT YET (the tests disagree). Neither: NOT DISTINGUISHABLE.
5. A reading describes those dates only. It is never a ranking for all time, never changes how a band is drawn, and is never a gate, a trigger or a rule. Changing how bands are drawn is a new version, written before use.
