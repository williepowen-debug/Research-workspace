# KRE expected moves: the scorecard

**Rebuilt 2026-12-24 16:31 ET from `workbook/EXPECTED_MOVES.tsv` by `expected_move.py`; never edited by hand. The ledger is the record; if the two differ, the ledger wins.** Rules: `collection/expected_move/README.md`.

**How to read it.** Each evening, after the close, KREW writes a range for KRE's next close (and on the week's last session, for the next week's last close) from each source. Every range is one standard deviation wide, so an honest range holds the close about **2 times in 3 (68.3%)**. A source that holds far more often draws its ranges too wide; far less often, too narrow. **No source is judged before 20 graded days (12 weeks for weekly ranges)**, and even then only when its share is outside what chance allows. Under that it reads TOO FEW TO SAY. KRE lists options for Fridays only, so most daily options ranges are scaled down from the Friday straddle, which spreads an event day's risk over quiet days; those rows are scored apart. Descriptive only: a range is never a gate, a trigger or a trade instruction.

## The record

| Horizon | Source | Held / graded | Share | Typical move, in range widths (honest 0.80) | Score (lower is better) | Reading |
|---|---|---|---|---|---|---|
| DAY | options market (at-the-money straddle) | 4 of 5 | 80% | 0.66 | 3.30 | TOO FEW TO SAY, 5 of 20 |
| DAY | KRE's last 20 days of moves | 7 of 12 | 58% | 1.05 | 4.18 | TOO FEW TO SAY, 12 of 20 |
| DAY | KRE's last year of moves | 7 of 12 | 58% | 0.85 | 3.97 | TOO FEW TO SAY, 12 of 20 |
| WEEK | options market (at-the-money straddle) | 1 of 1 | 100% | 0.22 | 5.12 | TOO FEW TO SAY, 1 of 12 |
| WEEK | KRE's last 20 days of moves | 2 of 2 | 100% | 0.57 | 4.70 | TOO FEW TO SAY, 2 of 12 |
| WEEK | KRE's last year of moves | 2 of 2 | 100% | 0.49 | 5.41 | TOO FEW TO SAY, 2 of 12 |

Typical move: the average size of the actual move in the range's own half-widths (an honest range averages 0.80; well under means the range was wide, well over means narrow). Score: the range's width plus a penalty for each miss (interval score). **The Score column covers each source's own days, which differ (no options range on a day without a usable quote), so it ranks nothing; the ranking is the head-to-head below, on the same days.**

### Head to head (same days only)

Which source draws the better ranges, compared on the days both were graded. Gap = first source's score minus the second's: below zero, the first did better. **Not read before 40 common days (20 weeks)** (QUBE's floors, from QQQ's history: shorter stretches pointed the wrong way about a quarter of the time). Sources graded on the same day share one move.

| Horizon | Pair | Common days | Mean gap (pts) | Reading |
|---|---|---|---|---|
| DAY | options market (at-the-money straddle) vs KRE's last 20 days of moves | 5 | -0.52 | TOO FEW TO SAY (5 of 40); gap NOT READ |
| DAY | options market (at-the-money straddle) vs KRE's last year of moves | 5 | -0.36 | TOO FEW TO SAY (5 of 40); gap NOT READ |
| DAY | KRE's last 20 days of moves vs KRE's last year of moves | 12 | +0.21 | TOO FEW TO SAY (12 of 40); gap NOT READ |
| WEEK | options market (at-the-money straddle) vs KRE's last 20 days of moves | 1 | +0.44 | TOO FEW TO SAY (1 of 20); gap NOT READ |
| WEEK | options market (at-the-money straddle) vs KRE's last year of moves | 1 | -0.01 | TOO FEW TO SAY (1 of 20); gap NOT READ |
| WEEK | KRE's last 20 days of moves vs KRE's last year of moves | 2 | -0.71 | TOO FEW TO SAY (2 of 20); gap NOT READ |

Options range, DAY, against KRE's last year of moves on the same days: 5 days scaled from a later expiry (mean gap -0.36), 0 from an expiry on the target date (mean gap none); TOO FEW TO SAY (20 each).
Options range, WEEK, against KRE's last year of moves on the same days: 0 days scaled from a later expiry (mean gap none), 1 from an expiry on the target date (mean gap -0.01); TOO FEW TO SAY (20 each).

## Day by day

| Target close | Base close → close | Move | Source | Range | Result |
|---|---|---|---|---|---|
| 2026-12-24 WEEK | 61.19 → 61.54 | +0.57% (+0.22 sd) | options market (at-the-money straddle) | 59.62–62.76 (±2.56%) | INSIDE |
| 2026-12-24 WEEK | 61.19 → 61.54 | +0.57% (+0.22 sd) | KRE's last year of moves | 59.62–62.76 (±2.57%) | INSIDE |
| 2026-12-24 WEEK | 61.19 → 61.54 | +0.57% (+0.24 sd) | KRE's last 20 days of moves | 59.76–62.62 (±2.34%) | INSIDE |
| 2026-12-24 DAY | 61.01 → 61.54 | +0.87% (+0.68 sd) | KRE's last year of moves | 60.23–61.79 (±1.28%) | INSIDE |
| 2026-12-24 DAY | 61.01 → 61.54 | +0.87% (+0.83 sd) | KRE's last 20 days of moves | 60.37–61.65 (±1.04%) | INSIDE |
| 2026-12-23 DAY | 60.61 → 61.01 | +0.66% (+0.52 sd) | options market (at-the-money straddle) | 59.84–61.38 (±1.27%) | INSIDE |
| 2026-12-23 DAY | 60.61 → 61.01 | +0.66% (+0.51 sd) | KRE's last year of moves | 59.83–61.39 (±1.28%) | INSIDE |
| 2026-12-23 DAY | 60.61 → 61.01 | +0.66% (+0.65 sd) | KRE's last 20 days of moves | 59.99–61.23 (±1.02%) | INSIDE |
| 2026-12-22 DAY | 60.70 → 60.61 | -0.15% (-0.13 sd) | options market (at-the-money straddle) | 59.99–61.41 (±1.17%) | INSIDE |
| 2026-12-22 DAY | 60.70 → 60.61 | -0.15% (-0.12 sd) | KRE's last year of moves | 59.92–61.48 (±1.28%) | INSIDE |
| 2026-12-22 DAY | 60.70 → 60.61 | -0.15% (-0.13 sd) | KRE's last 20 days of moves | 60.00–61.40 (±1.16%) | INSIDE |
| 2026-12-21 DAY | 61.19 → 60.70 | -0.80% (-0.63 sd) | options market (at-the-money straddle) | 60.41–61.97 (±1.28%) | INSIDE |
| 2026-12-21 DAY | 61.19 → 60.70 | -0.80% (-0.62 sd) | KRE's last year of moves | 60.41–61.97 (±1.28%) | INSIDE |
| 2026-12-21 DAY | 61.19 → 60.70 | -0.80% (-0.69 sd) | KRE's last 20 days of moves | 60.47–61.91 (±1.17%) | INSIDE |
| 2026-12-18 WEEK | 62.54 → 61.19 | -2.16% (-0.76 sd) | KRE's last year of moves | 60.76–64.32 (±2.84%) | INSIDE |
| 2026-12-18 WEEK | 62.54 → 61.19 | -2.16% (-0.91 sd) | KRE's last 20 days of moves | 61.06–64.02 (±2.36%) | INSIDE |
| 2026-12-18 DAY | 61.33 → 61.19 | -0.23% (-0.18 sd) | KRE's last year of moves | 60.54–62.12 (±1.28%) | INSIDE |
| 2026-12-18 DAY | 61.33 → 61.19 | -0.23% (-0.19 sd) | KRE's last 20 days of moves | 60.60–62.06 (±1.19%) | INSIDE |
| 2026-12-17 DAY | 60.54 → 61.33 | +1.30% (+0.80 sd) | options market (at-the-money straddle) | 59.55–61.53 (±1.64%) | INSIDE |
| 2026-12-17 DAY | 60.54 → 61.33 | +1.30% (+1.02 sd) | KRE's last year of moves | 59.76–61.32 (±1.28%) | OUTSIDE-UP |
| 2026-12-17 DAY | 60.54 → 61.33 | +1.30% (+1.19 sd) | KRE's last 20 days of moves | 59.87–61.21 (±1.10%) | OUTSIDE-UP |
| 2026-12-16 DAY | 60.24 → 60.54 | +0.50% (+0.39 sd) | KRE's last year of moves | 59.47–61.01 (±1.28%) | INSIDE |
| 2026-12-16 DAY | 60.24 → 60.54 | +0.50% (+0.46 sd) | KRE's last 20 days of moves | 59.59–60.89 (±1.08%) | INSIDE |
| 2026-12-15 DAY | 61.55 → 60.24 | -2.13% (-1.20 sd) | options market (at-the-money straddle) | 60.46–62.64 (±1.77%) | OUTSIDE-DOWN |
| 2026-12-15 DAY | 61.55 → 60.24 | -2.13% (-1.67 sd) | KRE's last year of moves | 60.77–62.33 (±1.27%) | OUTSIDE-DOWN |
| 2026-12-15 DAY | 61.55 → 60.24 | -2.13% (-2.04 sd) | KRE's last 20 days of moves | 60.91–62.19 (±1.04%) | OUTSIDE-DOWN |
| 2026-12-14 DAY | 62.54 → 61.55 | -1.58% (-1.25 sd) | KRE's last year of moves | 61.75–63.33 (±1.27%) | OUTSIDE-DOWN |
| 2026-12-14 DAY | 62.54 → 61.55 | -1.58% (-1.50 sd) | KRE's last 20 days of moves | 61.88–63.20 (±1.06%) | OUTSIDE-DOWN |
| 2026-12-11 DAY | 63.75 → 62.54 | -1.90% (-1.48 sd) | KRE's last year of moves | 62.93–64.57 (±1.28%) | OUTSIDE-DOWN |
| 2026-12-11 DAY | 63.75 → 62.54 | -1.90% (-1.86 sd) | KRE's last 20 days of moves | 63.10–64.40 (±1.02%) | OUTSIDE-DOWN |
| 2026-12-10 DAY | 65.15 → 63.75 | -2.15% (-1.69 sd) | KRE's last year of moves | 64.32–65.98 (±1.27%) | OUTSIDE-DOWN |
| 2026-12-10 DAY | 65.15 → 63.75 | -2.15% (-2.24 sd) | KRE's last 20 days of moves | 64.52–65.78 (±0.96%) | OUTSIDE-DOWN |
| 2026-12-09 DAY | 65.63 → 65.15 | -0.73% (-0.57 sd) | KRE's last year of moves | 64.79–66.47 (±1.27%) | INSIDE |
| 2026-12-09 DAY | 65.63 → 65.15 | -0.73% (-0.76 sd) | KRE's last 20 days of moves | 65.00–66.26 (±0.96%) | INSIDE |

## Ranges waiting for their close

| Target close | Horizon | Source | Range | Written |
|---|---|---|---|---|
| 2026-12-28 | DAY | KRE's last 20 days of moves | 60.87–62.21 (±1.09%) from 61.54 | 2026-12-24 16:31 ET |
| 2026-12-28 | DAY | KRE's last year of moves | 60.75–62.33 (±1.28%) from 61.54 | 2026-12-24 16:31 ET |
| 2026-12-31 | WEEK | KRE's last 20 days of moves | 60.20–62.88 (±2.17%) from 61.54 | 2026-12-24 16:31 ET |
| 2026-12-31 | WEEK | KRE's last year of moves | 59.96–63.12 (±2.57%) from 61.54 | 2026-12-24 16:31 ET |

Options ranges not written because no quote met the rules (10): EM-KRW-0001 DAY base 2026-12-08; EM-KRW-0006 DAY base 2026-12-09; EM-KRW-0011 DAY base 2026-12-10; EM-KRW-0016 DAY base 2026-12-11; EM-KRW-0019 WEEK base 2026-12-11; EM-KRW-0030 DAY base 2026-12-15; EM-KRW-0041 DAY base 2026-12-17; EM-KRW-0069 DAY base 2026-12-23; EM-KRW-0077 DAY base 2026-12-24; EM-KRW-0080 WEEK base 2026-12-24.
