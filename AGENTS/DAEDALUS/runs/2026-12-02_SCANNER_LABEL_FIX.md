# Falsification scanner label fix — run record

**Written:** 2026-12-02 16:14 ET (`date`). **Authority:** Will "yes go" 2026-12-02 15:52 ET to the boot order (item 1). **Owed since:** run #5 ruling 3 (2026-10-30), 33 days; named again by run #6 (2026-11-30) and PAT-143. **Files:** `scripts/falsification_scan.py`, `scripts/tests/test_falsification_scan_labels.py` (new, 42 tests), `BLUEPRINTS/market-agent.md` §4 (one descriptive sentence), `EVOLUTION.md` 2026-12-02 (a). **Evidence folder:** `runs/2026-12-02_SCANNER_LABEL_FIX/`.

## What changed

| # | Change | Why |
|---|---|---|
| A | Month-name dates with a year are read ("December 2, 2026", "Nov 29 2026") | VIOLET's changelog headings were unreadable |
| B | Nine freshness words desks already write are read in a rail header: re-graded, graded, newest entry, restated, amended, reconciled, reviewed, re-checked, re-read. Tight form: no letter, digit or hyphen before the word; the date directly after it on the same line; no scheduling or negation in the clause before it; a bare month/day followed by a word is a count | Run #6 over-flagged 11 of 15, mostly on these words |
| C | An in-STATUS rail's stamp line may carry a later claim after the stamp (refreshed, re-checked, re-graded, reviewed, same tight form). The verdict prints both dates and says the later one is the owner's claim, not verified | MIDAS: letters derived 8/7, levels refreshed 11/30, flagged at 115 days |
| D | A bare month/day more than 183 days ahead is read as last year's | In January every bare July to December date would have been dropped |

**Design choice:** run #5 recommended one blueprint label and a fleet re-label. The scanner was taught to read the field instead, so no desk owes anything (Will 10/31: fewer checkers and rules). The older label group (updated, as of, refreshed, revised and the rest) keeps its looser form unchanged.

## Results

| Test | Old scanner | New scanner |
|---|---|---|
| Today's tree (41 rows) | 14 flags | 8 flags: CYPHER, FLG, ISHM, LIQUID changelog, MARCO, REGINALD STATUS:103, WAL STATUS:113, WATT |
| 11/30 tree replay, clock set to 11/30 (40 rows) | 15 flags, identical to the recorded run #6 list | 11 flags |
| Run #6's 4 REAL findings (VULCAN, LIQUID kill memo, HANS, REGINALD changelog) | all flagged | all still flagged (HANS at 2026-11-06, LIQUID at 2026-10-19) |
| Run #6's 11 over-flags | 11 | 7 (GIBBS, HOMER, MIDAS, VIOLET dropped) |
| Unit tests | new file fails 27 checks against the old scanner | 42 pass; the two older test files (11 tests) pass |

Today's six rows that go from flagged to current, each opened by the independent reader and judged a genuine owner claim: GIBBS ("R0 premise restated 2026-11-19"), HANS ("Last re-graded: 2026-12-02"), HOMER ("Formally graded 2026-11-20"), LIQUID kill memo ("graded 2026-12-01"), MIDAS ("Levels refreshed 2026-11-30"), VIOLET ("## December 2, 2026"). WAL and WATT stay flagged on corrected dates (10/28, 9/25). FALCON and VULCAN keep verdict and date and lose the INFERRED caveat.

## Independent read (Opus helper, three passes; `READER_REPORT.md`)

| Pass | Verdict | Outcome |
|---|---|---|
| 1 | ACCEPT-WITH-RESIDUE, 7 findings | F1 (an event date on a stamp line rescued a stale rail, six made-up lines) fixed; F2 wording fixed; F3 to F5 fixed; F6 stated as a limit; all added as tests |
| 2 (fix diff only, 10 min) | ACCEPT-WITH-RESIDUE | N1 (scheduled or negated claims, "to be refreshed 11/30") and N3 (counts read as dates) fixed and added as tests; N2 stated as a limit |
| 3 (fix diff only, 5 min) | ACCEPT-WITH-RESIDUE | Six limits recorded in the code, not fixed (below). No live row changed between passes |

## Stated limits (all in the code comments)

| # | Limit | Direction |
|---|---|---|
| 1 | An event in exact label form reads as a label ("Credit agreement amended 2026-11-20") | false fresh |
| 2 | One leg's claim dates the whole rail ("K3 re-graded 11/28; K2, K4 not reviewed") | false fresh |
| 3 | Scheduling or negation outside the guard list reads as a claim ("must be refreshed", "hasn't been reviewed") | false fresh |
| 4 | A guard word more than 28 characters before the label is not seen | false fresh |
| 5 | A count followed by punctuation reads as a date ("reviewed: 11/12.") | false fresh |
| 6 | The older label group has no scheduling or negation guard | false fresh, pre-existing |
| 7 | In January a bare month/day meant for next December reads as last December | false fresh, same class as before |
| 8 | A real claim followed by prose with a bare month/day, a negation earlier in the clause, day-month order | false stale (loud) |

None of 1 to 7 occurs on the live fleet on 2026-12-02 (reader's statement, pass 3). **A label is the owner's claim. It never proves the look was right; the sweep's readers still own that.**

## What this does not fix

- Fewer flags means fewer accidental reader catches: two of run #6's REAL findings (LIQUID, REGINALD) were append-log omissions a stamp check cannot see. Both are still flagged today, but for the same accidental reason.
- CYPHER (an event date in a sub-block) and MARCO (nothing new to log) stay over-flagged.
- LIQUID `thesis/CHANGELOG.md` is flagged by both old and new scanners today (its thesis is now bannered). An item for the next sweep, not caused by this change.
- The first-pass round shipped six false-fresh paths that only the reader found; the tests written before the read had no negative case for an event date on a stamp line.
