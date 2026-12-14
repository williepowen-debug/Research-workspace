# QQQ expected moves: the scorecard

**Rebuilt 2026-12-14 16:30 ET from `workbook/EXPECTED_MOVES.tsv` by `expected_move.py`; never edited by hand. The ledger is the record; if the two differ, the ledger wins.** Rules: `collection/expected_move/README.md`.

**How to read it.** Each evening, after the close, QUBE writes a range for the next close from each source. Every range is one standard deviation wide, so an honest range holds the next close about **2 days in 3 (68.3%)**. A source that holds far more often is drawing its ranges too wide; far less often, too narrow. **No source is judged before 20 graded days (12 weeks for weekly ranges)**, and even then only when its share is outside what chance allows. Under that, it reads TOO FEW TO SAY. **Expect TOO FEW TO SAY, or NOT DISTINGUISHABLE, for a long time, and do not read it as the ranges being fine:** at 20 days the test catches a range that is really too narrow (holds 55%) about 1 time in 4, and one really too wide (holds 80%) about 1 time in 14; at 60 days, under half. **The Score column compares the sources against each other** (narrow ranges rewarded, misses penalised), **but it is slow too**: on QQQ's own history it needs about 40 days before a gap points reliably one way (Score reading rule v1, head to head below). **Sources graded on the same day share one move:** three sources holding on one day is one day of evidence, not three. Descriptive only: a range is never a gate, a trigger or a trade instruction.

## The record

| Horizon | Source | Held / graded | Share | Typical move, in range widths (honest 0.80) | Score (lower is better) | Reading |
|---|---|---|---|---|---|---|
| DAY | options market (at-the-money straddle) | 4 of 5 | 80% | 0.70 | 5.40 | TOO FEW TO SAY, 5 of 20 |
| DAY | Nasdaq-100 volatility index (^VXN) | 2 of 3 | 67% | 1.02 | 6.92 | TOO FEW TO SAY, 3 of 20 |
| DAY | QQQ's last 20 days of moves | 4 of 5 | 80% | 0.56 | 6.06 | TOO FEW TO SAY, 5 of 20 |
| DAY | QQQ's last year of moves | 4 of 5 | 80% | 0.98 | 5.19 | TOO FEW TO SAY, 5 of 20 |

### Head to head (Score reading rule v1)

Which source draws the better ranges, compared on the same days. Gap = first source's score minus the second's: below zero, the first did better. **Not read before 40 common days (20 weeks)**: on QQQ's own history, shorter stretches point the wrong way about a quarter of the time, and the better source changes with the market.

| Horizon | Pair | Common days | Mean gap (pts) | Reading |
|---|---|---|---|---|
| DAY | options market (at-the-money straddle) vs Nasdaq-100 volatility index (^VXN) | 3 | -0.39 | TOO FEW TO SAY (3 of 40); gap NOT READ |
| DAY | options market (at-the-money straddle) vs QQQ's last 20 days of moves | 5 | -0.65 | TOO FEW TO SAY (5 of 40); gap NOT READ |
| DAY | options market (at-the-money straddle) vs QQQ's last year of moves | 5 | +0.21 | TOO FEW TO SAY (5 of 40); gap NOT READ |
| DAY | Nasdaq-100 volatility index (^VXN) vs QQQ's last 20 days of moves | 3 | +0.34 | TOO FEW TO SAY (3 of 40); gap NOT READ |
| DAY | Nasdaq-100 volatility index (^VXN) vs QQQ's last year of moves | 3 | +0.26 | TOO FEW TO SAY (3 of 40); gap NOT READ |
| DAY | QQQ's last 20 days of moves vs QQQ's last year of moves | 5 | +0.87 | TOO FEW TO SAY (5 of 40); gap NOT READ |

Typical move: the average size of the actual move, measured in the range's own half-widths (an honest range averages 0.80; well under means the range was wide, well over means narrow). Score: the range's width plus a penalty for each miss (interval score; ranks sources, coverage alone cannot).

## Day by day

| Target close | Base close → close | Move | Source | Range | Result |
|---|---|---|---|---|---|
| 2026-12-14 DAY | 640.57 → 631.80 | -1.37% (-0.70 sd) | Nasdaq-100 volatility index (^VXN) | 628.05–653.09 (±1.95%) | INSIDE |
| 2026-12-14 DAY | 640.57 → 631.80 | -1.37% (-0.68 sd) | options market (at-the-money straddle) | 627.63–653.51 (±2.02%) | INSIDE |
| 2026-12-14 DAY | 640.57 → 631.80 | -1.37% (-0.90 sd) | QQQ's last year of moves | 630.88–650.26 (±1.51%) | INSIDE |
| 2026-12-14 DAY | 640.57 → 631.80 | -1.37% (-0.52 sd) | QQQ's last 20 days of moves | 623.70–657.44 (±2.63%) | INSIDE |
| 2026-12-11 DAY | 632.60 → 640.57 | +1.26% (+0.59 sd) | Nasdaq-100 volatility index (^VXN) | 619.00–646.20 (±2.15%) | INSIDE |
| 2026-12-11 DAY | 632.60 → 640.57 | +1.26% (+0.55 sd) | options market (at-the-money straddle) | 617.99–647.21 (±2.31%) | INSIDE |
| 2026-12-11 DAY | 632.60 → 640.57 | +1.26% (+0.83 sd) | QQQ's last year of moves | 623.04–642.16 (±1.51%) | INSIDE |
| 2026-12-11 DAY | 632.60 → 640.57 | +1.26% (+0.48 sd) | QQQ's last 20 days of moves | 616.11–649.09 (±2.61%) | INSIDE |
| 2026-12-10 DAY | 653.69 → 632.60 | -3.23% (-1.77 sd) | Nasdaq-100 volatility index (^VXN) | 641.80–665.58 (±1.82%) | OUTSIDE-DOWN |
| 2026-12-10 DAY | 653.69 → 632.60 | -3.23% (-1.47 sd) | options market (at-the-money straddle) | 639.35–668.03 (±2.19%) | OUTSIDE-DOWN |
| 2026-12-10 DAY | 653.69 → 632.60 | -3.23% (-2.16 sd) | QQQ's last year of moves | 643.91–663.47 (±1.50%) | OUTSIDE-DOWN |
| 2026-12-10 DAY | 653.69 → 632.60 | -3.23% (-1.25 sd) | QQQ's last 20 days of moves | 636.80–670.58 (±2.58%) | OUTSIDE-DOWN |
| 2026-12-09 DAY | 649.73 → 653.69 | +0.61% (+0.32 sd) | options market (at-the-money straddle) | 637.24–662.22 (±1.92%) | INSIDE |
| 2026-12-09 DAY | 649.73 → 653.69 | +0.61% (+0.41 sd) | QQQ's last year of moves | 640.01–659.45 (±1.50%) | INSIDE |
| 2026-12-09 DAY | 649.73 → 653.69 | +0.61% (+0.24 sd) | QQQ's last 20 days of moves | 632.97–666.49 (±2.58%) | INSIDE |
| 2026-12-08 DAY | 644.16 → 649.73 | +0.86% (+0.48 sd) | options market (at-the-money straddle) | 632.62–655.70 (±1.79%) | INSIDE |
| 2026-12-08 DAY | 644.16 → 649.73 | +0.86% (+0.58 sd) | QQQ's last year of moves | 634.53–653.79 (±1.50%) | INSIDE |
| 2026-12-08 DAY | 644.16 → 649.73 | +0.86% (+0.32 sd) | QQQ's last 20 days of moves | 626.76–661.56 (±2.70%) | INSIDE |

## Ranges waiting for their close

| Target close | Horizon | Source | Range | Written |
|---|---|---|---|---|
| 2026-12-18 | WEEK | options market (at-the-money straddle) | 612.93–668.21 (±4.31%) from 640.57 | 2026-12-11 16:49 ET |
| 2026-12-18 | WEEK | Nasdaq-100 volatility index (^VXN) | 612.58–668.56 (±4.37%) from 640.57 | 2026-12-11 16:49 ET |
| 2026-12-18 | WEEK | QQQ's last 20 days of moves | 602.85–678.29 (±5.89%) from 640.57 | 2026-12-11 16:49 ET |
| 2026-12-18 | WEEK | QQQ's last year of moves | 618.90–662.24 (±3.38%) from 640.57 | 2026-12-11 16:49 ET |
| 2026-12-15 | DAY | options market (at-the-money straddle) | 619.35–644.25 (±1.97%) from 631.80 | 2026-12-14 16:30 ET |
| 2026-12-15 | DAY | Nasdaq-100 volatility index (^VXN) | 619.18–644.42 (±2.00%) from 631.80 | 2026-12-14 16:30 ET |
| 2026-12-15 | DAY | QQQ's last 20 days of moves | 615.14–648.46 (±2.64%) from 631.80 | 2026-12-14 16:30 ET |
| 2026-12-15 | DAY | QQQ's last year of moves | 622.23–641.37 (±1.51%) from 631.80 | 2026-12-14 16:30 ET |

Ranges not written because an input had not posted: EM-QUB-0002 DAY VXN base 2026-12-07; EM-QUB-0011 DAY VXN base 2026-12-08.
