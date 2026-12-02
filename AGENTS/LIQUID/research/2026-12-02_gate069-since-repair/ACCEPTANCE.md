# Acceptance conditions: `scripts/gate069_legs.py --since` repair (KB-LIQ-164 episode; D:L1302)

**Written before any edit:** 2026-12-02 00:17 ET (`date`), LIQUID, session liquid-2026-12-02-2f739602. Pre-repair code = commit 60a6b6b83c (byte-identical to what independent reads 1 [11/27] and 2 [11/30] read). Findings being repaired: read 1 items 1 to 7 (`inbox/processed/2026-11-27_from-PROME_gate069-since-independent-read-UNRESOLVED.md`) and read 2's two new items (`inbox/2026-11-30_from-PROME_independent-read-gate069-since-second.md`; ledger `PROME/reports/2026-11-30_overnight/reads/LIQUID_gate069_since_read2.md`).

**Scope:** the `--since` path only (`grade_since`, its CLI block, its fetch, its argument). No level, operator, instrument or consequence of GATE-LIQ-069 moves. The default run (no `--since`) is not touched.

## Conditions, in the defect's terms

| # | Property the repaired code must have | Finding(s) |
|---|---|---|
| A1 | **The session list comes from the calendar, never from which series carry data.** With `--since S`, every date d with S < d ≤ E that is an NYSE session OR a bond-market session is listed, where E = the latest of (every fetched HY, BB, CCC and equity date; the last completed NYSE session before the run date). A date on which every series is missing is still listed. | read 1 #1, #4, #5 |
| A2 | **No session row carries None, a dash or a blank verdict.** Each listed session has an L1 verdict and an L4 verdict from {FIRED, NOT FIRED, INSTRUMENT-FAULT, UNGRADEABLE (with reason), UNGRADEABLE-PENDING-PUBLICATION}. A missing HY cell on a bond session gives L4 INSTRUMENT-FAULT naming the session; a missing BB or CCC cell gives L1 INSTRUMENT-FAULT; a bond-market closure on an NYSE session (Veterans Day) gives UNGRADEABLE: bond-market closure, on its own row; a session after the newest published cell gives UNGRADEABLE-PENDING-PUBLICATION. | read 1 #2, #4, #5 |
| A3 | **A since date older than the fetched data never drops sessions silently.** The `--since` fetch reaches back far enough for S (observation start before S by at least the L1 lookback), and any listed session whose grade needs data before the earliest fetched row is INSTRUMENT-FAULT "outside the fetched window", never absent. | read 1 #3 |
| A4 | **`--since` is validated.** Only a canonical `YYYY-MM-DD` that round-trips through `date.fromisoformat(...).isoformat()` is accepted; `2026-11-1`, `11/19/2026`, `2026-11-25T00:00` exit with an argparse error (rc 2) and grade nothing. | read 1 #7 |
| A5 | **An empty or failed window is said in words.** If S is on or after E, the block prints a line saying no session after S was available to grade. If a FRED pull fails or comes back short, the block prints an INSTRUMENT-FAULT line naming the series, and every listed session's affected leg is INSTRUMENT-FAULT. A header with zero rows never appears. | read 2 new item 1 |
| A6 | **The basis label is true.** The `--since` block grades FIRST-PUBLISHED FRED cells (FRED output_type=4 via `fetch.py fred_fetch_vintage`), which is the gate's vintage convention (WQ-162), and its header says so. A short or errored first-published pull is a fault (A5), never a silent fallback to latest-revised. | read 2 new item 2 |
| A7 | **No regression.** The default run's printed output, on stubbed vendor and FRED data (a normal week and the 11/20 common-gap week), is byte-identical before and after the repair. The existing selftest cases pass unchanged in meaning, including: the 11/20 hidden fire behind later NOT FIRED sessions is FIRED; no later bar leaks into an earlier session (`newer == []`). | read 1 "what holds" |
| A8 | **Finding 6 (CCC lookback across a CCC gap) — owner decision: KEEP the letter, DISCLOSE the stretch.** The KB-LIQ-069 notes (9/29) put sessions "on each series' own consecutive observations", so the CCC five-session change stays on CCC's own observations and no grade changes. The `--since` row says so whenever the lookback spans more than five bond sessions. Anchoring it to the bond calendar instead would change a grade in a gap case; that would be a reading of the letter, and it goes to PROME, not into this repair. | read 1 #6 |

## Neighbours considered (WQ-229 five categories)

- **Ordinary:** a normal week with no gap (selftest, plus the 11/23 to 12/01 live run on first-published cells).
- **Overlap:** a common HY+BB+CCC gap in the same week as two fires; a bond closure next to a gap.
- **Wrong owner:** N/A for the grade logic (series IDs are fixed constants; the ticker identity guard is unchanged). The one wrong-source case that applies, latest-revised values standing in for first-published, is A6.
- **Missing information:** A1 to A5 (gaps, since too old, pending publication, failed pull, empty window).
- **Concurrent activity:** FRED posts HY minutes before BB and CCC (11/30: HY at 10:21:56 ET, BB/B/CCC at 10:26:12 ET). A run in that gap must show L1 UNGRADEABLE-PENDING-PUBLICATION for the newest date, not a stale-date grade (covered by A2).

## Completion states (never merged)

IMPLEMENTED · TESTED are mine to claim. INDEPENDENTLY VERIFIED needs read 3 of 3, which PROME arranges on the repaired code. Until then the 11/26 instruction stands: no grade rests on `--since` output alone.

## Result (written after the edit, 2026-12-02 00:2x ET)

| # | Test | Observed |
|---|---|---|
| A1, A2 | selftest `since_repair_checks`: common HY+BB+CCC gap on 11/20; HY-only gap; Veterans Day; equity bar after the newest HY row; HY posted before BB/CCC; `end=` with no data | 11/20 listed with L1 and L4 INSTRUMENT-FAULT; no row carries None; 11/11 listed UNGRADEABLE (bond-market closure); 11/25 and the `end=` date PENDING-PUBLICATION; HY-before-BB gives L1 PENDING, L4 graded |
| A3 | since 11/04 against data from 11/12 (pure and stubbed CLI) | 11/05 to 11/10 listed, each INSTRUMENT-FAULT "outside the fetched window"; the first fetched session's L4 faults on its unfetched previous session. Live fetch starts 45 days before since |
| A4 | `2026-11-1`, `11/19/2026`, `2026-11-25T00:00`, `20261119`, `2026-02-30` | all refused, argparse rc 2, nothing graded; `2026-11-19` accepted |
| A5 | stubbed `fred_fetch_vintage` returning HTTP 500 for HY; since on the newest date | named INSTRUMENT-FAULT line, no L4 graded on any row; "NOTHING GRADED" printed |
| A6 | header text; SHORT first-published CCC pull | header names FIRST-PUBLISHED, output_type=4; SHORT faults L1 on every row, no fallback |
| A7 | `a7_harness.py` (this folder): default run, pre (60a6b6b83c) vs post, stubbed normal and 11/20-gap weeks | byte-identical both scenarios (1,732 B each, `cmp`); hidden 11/20 fire still FIRED, `newer == []` |
| A8 | CCC missing 11/17 | 11/20 L1 graded on CCC's own observations (from 11/12), stretch of 6 bond sessions disclosed; no note without a gap |
| guard | falsification: the new checks run against the PRE-repair `grade_since` | FAIL (A1 got None, then TypeError on None); a disabled `since_arg` makes `--selftest` return rc 1 |
| live | `--since 2026-11-24` at 00:19 ET 12/02 on first-published FRED | 11/25, 11/27, 11/30 L1 and L4 NOT FIRED (agrees with the default run and the hand grade); 12/01 PENDING-PUBLICATION both legs; 11/26 (NYSE and bonds shut) correctly not listed |

**A defect found in my own test while testing (fixed):** the first wiring wrote `ok &= since_repair_checks(...)`; Python reads `ok` before the call, so a failing new check was overwritten and the selftest printed PASS with a ✗ in it. Now a statement; the falsification row above proves a failing check fails the run.

**State: IMPLEMENTED · TESTED (author's tests only) · NOT INDEPENDENTLY VERIFIED.** Read 3 of 3 is PROME's to arrange on this commit. Until it returns, no grade rests on `--since` output alone.

## Independent read 3 of 3 (PROME, 2026-12-02 10:05 ET; recorded by LIQUID 2026-12-02 10:11 EST)

**Verdict: ACCEPT WITH RESIDUE, blocking 0, minor 6.** Report `PROME/reports/2026-12-02_liquid-gate069-since-read3.md`; packet `inbox/processed/2026-12-02_from-PROME_independent-read-3-gate069-since-ACCEPT-WITH-RESIDUE.md` (aa165919ac). Live first-published `--since` output matched the registered grades (L4 FIRED 10/14, 11/05, 11/20; NOT FIRED 11/25, 11/27, 11/30). **State: IMPLEMENTED · TESTED · INDEPENDENTLY READ (ACCEPT WITH RESIDUE).** The hold "no grade rests on `--since` alone" is lifted for sessions from the gate's rulings (9/3) forward.

**DECLARED RESIDUE (dated 2026-12-02 10:11 EST; read budget spent 3 of 3; not fixed, because a fix now would be unreviewed work; a further read needs Will's named word):**

| # | Residue (line numbers at 75b776bf56) | Effect on a grade | How I work around it |
|---|---|---|---|
| F2 | The session after a bond-market closure (10/13, 11/12) prints L4 INSTRUMENT-FAULT; the letter and my record say UNGRADEABLE (`grade_since` 267 → `grade_l4` 152) | Label only | Read INSTRUMENT-FAULT on the session after a `BOND_CLOSED` date as UNGRADEABLE |
| F3 | No guard on a `--since` date before the calendars (2023-11-23 bond, 2025-01-02 NYSE) or before the rulings (9/1 WQ-114, 9/3 WQ-170): pre-letter sessions print FIRED or NOT FIRED unlabelled; pre-2025 L4 reason text is wrong | None at normal use | Run `--since` only from 2026-09-03 or later (normal use is the last graded date) |
| F4 | BB and CCC windows starting on different dates: the edge session reads "CCC cell missing" (lines 234 to 238) | Fault is right, reason wrong | Treat an edge-session "cell missing" as the window edge; re-run with an earlier `--since` |
| F5 | A short first-published pull faults the whole leg on every row even when the missing date is a weekend row (lines 589 to 591; stub only, not seen live) | Fails closed | On a whole-leg fault, read the raw `missing` list before calling it a data gap |
| F6 | A future `--since` prints a reversed header; every fault or nothing-graded case exits rc 0 | Label and exit code | Read the printed rows, never the exit code |

**F1 (pre-existing, outside this repair; my decision, 2026-12-02 10:11 EST):** the default block reads LATEST-REVISED cells and names no basis; the `--since` block reads FIRST-PUBLISHED (the gate's WQ-162 convention). The reader's disagreeing case (BB 221 revised vs 219 first-published) was a stub; no live revision across a line has been seen. **Decision: no code change. Grades come from the `--since` block; the default block's output is LATEST-REVISED and is never quoted as a grade without that basis named by hand.** A repair (label or move the default block to first-published) would be a new episode with its own reads; not proposed now.

