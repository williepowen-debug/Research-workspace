# KREW expected moves: daily and weekly ranges for KRE, written before, graded after

**Authority:** Will, 2026-12-08 in KREW's window. KREW asked, 19:3x ET: *"Your decision: should KREW run daily and weekly expected-move bands for KRE, the way QUBE does for QQQ?"* Will's answer, 19:39 ET, verbatim: *"yes we should.  And we should track/grade our results so we can learn over time.  I think QUBE is working on something like this you can look at"*. Charter § Expected moves.

**Rules written 2026-12-08 19:4x ET, BEFORE the first KRE band is computed or any outcome read; the commit of this file is the timing receipt.** A rule changed later is a new version, labelled, from its date; past rows are never re-graded under it.

**Built on QUBE's design** (`AGENTS/QUBE/collection/expected_move/README.md`, rules of 2026-12-07 10:37 ET, reading rule v2 of 2026-12-07 16:2x ET, scorecard addendum of 2026-12-08 19:4x ET, read 2026-12-08 19:40 ET). QUBE's rules are QUBE's; KREW copies them here and does not follow later changes to them by itself. **Where KRE differs, the difference is stated below.**

## What a band is

A band is a range around a settled KRE close inside which KRE is expected to close at a stated later session, about two times in three if the band is honest. Every band is **one standard deviation** wide on each side, so every source has the same honest target: **68.3% of grades INSIDE**. A band is descriptive: never a gate, a trigger or a rule, never a trade instruction, and it moves no odds line in `THESIS.md`.

## When

- **DAY band:** after each settled regular-session close (the base), for the next session's close (the target). Every session.
- **WEEK band:** after the last session of a calendar week closes, for the last session of the next calendar week.
- Written only after the base close is settled (the base date's bar present in `collection/prices/KRE.csv`, appended by `routine.py`, and the clock past 16:00 ET) and not after 20:00 ET. A band not written in that window is a GAP, logged as such in the ledger's Notes of the next band; it is never written late from stale quotes.
- **KRE differs from QQQ here: KRE lists only weekly expiries** (Fridays, or the Thursday before a Friday holiday), not one every day. So sessions are counted from the NYSE trading calendar written in the script (`NYSE_HOLIDAYS`, 2026 and 2027). The script STOPS on a date past the list's end instead of guessing. N = the number of trading sessions in (base date, target date].

## Three sources, each its own row

| Source | Band (1 sd, % of the base close) | Label |
|---|---|---|
| **STRADDLE** | the at-the-money straddle for the FIRST listed expiry on or after the target date ÷ base close × 1.2533 (= ÷ √(2/π)) × √(N_target ÷ N_expiry) | the market's price, read by KREW; cheap or rich is VIOLET's |
| **RV20** | standard deviation of the last 20 daily log returns of KRE's close × √N | KRE's own recent movement |
| **RV252** | the same over 252 returns | KRE's own movement over a year |

**KRE differs here too: there is no KRE volatility index** like ^VXN, so there are three sources, not four.

**The time scaling (KRE only).** When the expiry is later than the target (most DAY bands: on Tuesday the nearest expiry is Friday), the straddle covers N_expiry sessions and is scaled to N_target by √(N_target ÷ N_expiry). ⚠️ This assumes every session in between carries the same variance. A session with a scheduled event (a Fed decision, a CPI print) carries more, so on the event day the scaled band is too narrow and on the quiet days around it too wide. This is stated, not corrected; the Notes of each STRADDLE row give N_expiry, so the scaled rows can be read apart from the unscaled ones (N_target = N_expiry) later.

**Straddle details (as QUBE's).** Strike = the listed strike nearest the base close, among strikes listed for both calls and puts (a tie takes the lower strike). Each leg's price = the mid of bid and ask when both are above zero and the leg's spread is at most 25% of its mid (basis MID). If either leg fails that, each leg's last trade is used only if both last trades are on the base date at or after 15:45 ET (basis LAST, labelled). Otherwise the STRADDLE row is UNAVAILABLE, with the reason; no other substitute. The raw straddle (dollars), strike, expiry, each leg's quotes and the basis are kept in the row. ⚠️ KRE option quotes read in the evening can be wide (12/08 19:38 ET: the 12/11 65.5 call 0.61 bid, 1.19 ask), so STRADDLE rows may often be UNAVAILABLE; how often is itself recorded, and a later version may change the read time, never the past rows.

**The base close** is the Yahoo daily bar Close for the base date, read from `collection/prices/KRE.csv` (the file `routine.py` keeps; the same file grades the target). One vendor throughout.

## Grading

At the target date's settled close (same file): move = target close ÷ base close − 1. **INSIDE** if |move| ≤ the band's %, else **OUTSIDE-UP** or **OUTSIDE-DOWN**. Also kept: the move in sd units (move ÷ band %). A band whose target bar never posts, or whose base was wrong, is **VOID** with the reason. ⚠️ On a KRE ex-dividend date (quarterly, about 0.6%) the close-to-close move includes the dividend drop; it is graded as is and the GRADE row's Notes say so.

## Reading the record (QUBE's reading rule v2, adopted from the first band)

At every reading, per source and horizon: INSIDE count and n; the exact two-sided binomial p-value against 68.3%; the Clopper-Pearson 95% interval; the chance this n would detect a true 55% or a true 80% band; the mean and median |Move_sd| (honest normal: 0.798 and 0.674); the share beyond 2 sd (honest normal 4.6%); and the interval score at the 68.3% level (width plus a penalty for misses, lower is better). **No source is judged before 20 graded DAY bands or 12 graded WEEK bands.** After that, a source is called too wide or too narrow only when its INSIDE share is outside the exact 95% region against 68.3%; inside it, NOT DISTINGUISHABLE at its n. A share in the low 70s is not read as overpricing by itself (fat tails). Sources are ranked by mean interval score, never by coverage alone. DAY and WEEK records are never pooled.

**What "learning" means here (Will: "track/grade our results so we can learn over time"), pre-stated:** the scorecard answers three questions once the floors are met, and only these until a new version is written: (1) is each source's range honest (the share test above); (2) which source ranks best by interval score; (3) does the scaled straddle (N_expiry > N_target) score worse than the unscaled one (a comparison of the two groups' mean interval scores, reported with both counts, no verdict under 20 each). **(2) and (3) are read on common dates since version 2 (§ Comparing sources on the same days, 2026-12-08 22:2x ET).**

## Comparing sources on the same days (version 2 of the reading rules, written 2026-12-08 22:2x ET, BEFORE any KRE band is graded; forward-only)

**Why:** CATO's review of 12/08 (finding on the expected-move rules, `AGENTS/CATO/runs/2026-11-24_2244_recent-commit-accuracy.md` § December 8, CATO 44626b33fc; routed by PROME's packet of 22:22 ET). The rules above rank sources by each source's mean interval score, and question (3) compares scaled with unscaled straddle rows. A day with no usable options quote (EM-KRW-0001 is one) puts the options source on fewer days than the history sources, and scaled and unscaled straddle rows fall on different days, so both comparisons mix sources with days. A hard day missing from one source makes it look better. **This section replaces the ranking in question (2) and the comparison in question (3); question (1), the share test, is unchanged.** Adopted from QUBE's Score reading rule v1 (`AGENTS/QUBE/collection/expected_move/README.md`, written 2026-12-08 20:0x ET on Will's "yes" in QUBE's window 20:04 ET, QUBE commit 0b6a16b151, read 2026-12-08 22:2x ET), with KRE's three sources and question (3) added.

**Question (2), which source draws the better ranges, per horizon, per pair of sources:**
1. Only target dates both sources graded. The gap each day = source A's interval score minus source B's.
2. **Floor: 40 common DAY dates; 20 common WEEK dates** (QUBE's floors, from QQQ's history; not checked on KRE's). Under the floor: TOO FEW TO SAY, with the count; the mean gap is shown and labelled NOT READ.
3. At or over the floor: a paired t-test on the gaps, two-sided, with Holm's correction across that horizon's pairs at 5%, AND a Wilcoxon signed-rank test on the same gaps at p < 0.05.
4. Both pass: "<lower-scoring source> SCORED BETTER over these N dates". One passes: NOT YET (the tests disagree). Neither: NOT DISTINGUISHABLE.
5. A reading describes those dates only: never a ranking for all time, never a change to how a band is drawn, never a gate, a trigger or a rule.

**Question (3), does scaling the straddle cost accuracy:** on every date the straddle and KRE's one-year history (RV252) both graded, the gap = straddle score minus RV252 score. The mean gap on scaled dates (N_expiry > N_target) is compared with the mean gap on unscaled dates, with both counts; RV252 is the common yardstick, so each group is read against the same source on its own days. No reading under 20 dates in each group; at or over, a two-sided Welch t-test at 5% says DIFFERENT or NOT DISTINGUISHABLE.

**The per-source mean score** stays in the record table as a description of each source's own days, labelled so; it ranks nothing.

## Ledger and view

`workbook/EXPECTED_MOVES.tsv`, append-only. A BAND row is written once and never edited; its grade is a NEW GRADE row citing the band's ID. Script: `collection/expected_move/expected_move.py` (`--write` after a close, `--grade` for open bands whose target close has posted, `--scorecard` to rebuild the view; no flag prints without writing). Every `--write`, `--grade` or `--scorecard` run rebuilds `collection/expected_move/SCORECARD.md`, a plain-words view of the record, never edited by hand; the ledger wins on any difference. Each run's output: `collection/expected_move/runs/<date>_<HHMMSS>_<mode>.txt`.
