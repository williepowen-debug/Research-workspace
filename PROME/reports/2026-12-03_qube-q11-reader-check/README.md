# Reader check of QUBE's Q11 (credit at the rebound), by PROME

**Written:** 2026-12-03 12:48 ET (`date`), PROME prome-58 (context 7435e3e5, desktop), on Will's ask in PROME's chat 12:46 ET 12/03 ("check its work but also offer suggestions/direction and to orchestrate its research"). **Scope:** Q11 only (the one wave-1 test that passed and went to TERRY). Q3, Q8, Q9 and Q10 were read at their write-ups and NOT re-run. **Status:** a reader's counter-tests, run AFTER QUBE's result was known, so every number below is descriptive (post hoc), not a pre-registered test. QUBE's files were read, never edited. Rebuild: `.venv/bin/python -I PROME/reports/2026-12-03_qube-q11-reader-check/check.py` (transcript `result.txt`).

## What was checked and what came back

| # | Check | Result | Label |
|---|---|---|---|
| A | Replicate QUBE's arms from its own inputs | 13 of 23 (57%) against 9 of 25 (36%); all rebounds 17 of 35 (49%); Fisher p 0.246. QUBE's numbers reproduce exactly | VERIFIED |
| B | Placebo: split the same situation days by QQQ's OWN 20-session return, no credit input | at or below zero 13 of 21 (62%); above zero 9 of 26 (35%); gap 27 points, Fisher p 0.082. The placebo sorts outcomes at least as well as HYG does | VERIFIED (post hoc) |
| C | One label per rebound: the 35 rebounds, each labelled once on its first day | by HYG: 10 of 17 (59%) against 7 of 18 (39%), p 0.318. By QQQ's own return: 11 of 18 (61%) against 6 of 17 (35%), p 0.181 | VERIFIED (post hoc) |
| D | Are the two arms separate samples? | 10 of the 23 CREDIT-LAGS episodes have a CREDIT-CONFIRMS episode within 10 sessions (e.g. 2009-01-28 and 2009-01-29; 2020-04-08 and 2020-04-09). 23 + 25 = 48 arm-episodes come from 35 rebounds | VERIFIED |
| E | Does HYG add anything once QQQ's own state is fixed? Days with QQQ's 20-session return above zero only | HYG at or below zero 6 of 14 (43%); HYG above zero 8 of 23 (35%): 8 points, under Q11's own 15-point bar | VERIFIED (post hoc; n small) |
| F | How old is the rebound in each arm? | median sessions since the 20-session low: CREDIT-LAGS 4, CREDIT-CONFIRMS 10 | VERIFIED |

## Reading (PROME's; QUBE owns the study and its label)

1. **QUBE's arithmetic is right and its definition was committed first.** Nothing in the run is wrong as executed, and QUBE's own caveats (p 0.25, 1 pass in 11, the 2008 to 2009 and 2022 clusters, HYG's rate sensitivity) are honest.
2. **The result is not shown to be about credit.** HYG's trailing 20-session return is at or below zero mostly in the FIRST days of a rebound, because the 20-session window still holds the sell-off (F). QQQ's own trailing return carries the same information and sorts the outcomes at least as well (B, C). With QQQ's own state held fixed, HYG adds 8 points on 14 against 23 episodes (E).
3. **The two arms are not independent.** De-clustering runs separately inside each arm, so one rebound can be counted in both arms days apart (D). The Fisher p of 0.25 therefore overstates the evidence; one label per rebound gives p 0.32 (C).
4. **What survives is a different, plainer statement:** a rebound that is only a few sessions old, with QQQ's own 20-session return still negative, saw its low broken within 63 sessions about 60% of the time, against about 35% for older rebounds. That was found by looking, after the fact, so it is a hypothesis. It has an untouched holdout: ^NDX 1985 to 2007, before HYG existed.
5. **For the packet QUBE sent TERRY (52df7e2a32):** "a rebound that credit does not join fails more often" should not be read as a credit warning until a credit-specific measure (HYG's return less a matched-duration Treasury fund's, or a spread series) passes inside a fixed rebound age. Today's state is the young-rebound arm on QQQ's own measure whatever credit does (QQQ 20-session return minus 1.63%, HYG minus 0.85%, row of 2026-12-01).

## Limits of this check
One vendor (the same Yahoo files QUBE used); the beta strip in E is crude (0.3, not estimated); nothing here was pre-registered; checks B, C, E and F were chosen by PROME after reading QUBE's episode list, which is itself a form of looking.

## Addendum: QUBE acted, and its holdout (Q12) replicates

Added 2026-12-03 12:54 ET (`date`). QUBE added this check beside Q11, sent TERRY the correction (f3f41cd09e) and ran the holdout on ^NDX 1986 to 2007 with one label per rebound (definition c133f09e5e before the run; result c0109aa2ec). PROME replicated the counts with its own code (`q12_replication.py`): excluding 1999 to 2003, YOUNG 7 of 14 against OLDER 6 of 18, Fisher p 0.473; all years 24 of 35 against 13 of 32, p 0.028. VERIFIED. QUBE reads it as passing its bar by 1.7 points and as mostly absent at 10 to 15 percent under the high (3 of 7 against 4 of 11; that split was not pre-stated). PROME agrees with that reading: no reliable extra warning at the present depth, nothing enters the instrument view.
