# QQQ expected moves: the scorecard

**Rebuilt 2026-12-24 16:31 ET from `workbook/EXPECTED_MOVES.tsv` by `expected_move.py`; never edited by hand. The ledger is the record; if the two differ, the ledger wins.** Rules: `collection/expected_move/README.md`.

**How to read it.** Each evening, after the close, QUBE writes a range for the next close from each source. Every range is one standard deviation wide, so an honest range holds the next close about **2 days in 3 (68.3%)**. A source that holds far more often is drawing its ranges too wide; far less often, too narrow. **No source is judged before 20 graded days (12 weeks for weekly ranges)**, and even then only when its share is outside what chance allows. Under that, it reads TOO FEW TO SAY. **Expect TOO FEW TO SAY, or NOT DISTINGUISHABLE, for a long time, and do not read it as the ranges being fine:** at 20 days the test catches a range that is really too narrow (holds 55%) about 1 time in 4, and one really too wide (holds 80%) about 1 time in 14; at 60 days, under half. **The Score column compares the sources against each other** (narrow ranges rewarded, misses penalised), **but it is slow too**: on QQQ's own history it needs about 40 days before a gap points reliably one way (Score reading rule v1, head to head below). **Sources graded on the same day share one move:** three sources holding on one day is one day of evidence, not three. Descriptive only: a range is never a gate, a trigger or a trade instruction.

## The record

| Horizon | Source | Held / graded | Share | Typical move, in range widths (honest 0.80) | Score (lower is better) | Reading |
|---|---|---|---|---|---|---|
| DAY | options market (at-the-money straddle) | 8 of 13 | 62% | 0.89 | 5.35 | TOO FEW TO SAY, 13 of 20 |
| DAY | Nasdaq-100 volatility index (^VXN) | 9 of 11 | 82% | 0.89 | 5.77 | TOO FEW TO SAY, 11 of 20 |
| DAY | QQQ's last 20 days of moves | 11 of 13 | 85% | 0.59 | 6.23 | TOO FEW TO SAY, 13 of 20 |
| DAY | QQQ's last year of moves | 9 of 13 | 69% | 0.98 | 5.54 | TOO FEW TO SAY, 13 of 20 |
| WEEK | options market (at-the-money straddle) | 1 of 2 | 50% | 0.78 | 11.25 | TOO FEW TO SAY, 2 of 12 |
| WEEK | Nasdaq-100 volatility index (^VXN) | 1 of 2 | 50% | 0.74 | 11.94 | TOO FEW TO SAY, 2 of 12 |
| WEEK | QQQ's last 20 days of moves | 2 of 2 | 100% | 0.54 | 11.44 | TOO FEW TO SAY, 2 of 12 |
| WEEK | QQQ's last year of moves | 1 of 2 | 50% | 0.93 | 14.18 | TOO FEW TO SAY, 2 of 12 |

### Head to head (Score reading rule v1)

Which source draws the better ranges, compared on the same days. Gap = first source's score minus the second's: below zero, the first did better. **Not read before 40 common days (20 weeks)**: on QQQ's own history, shorter stretches point the wrong way about a quarter of the time, and the better source changes with the market.

| Horizon | Pair | Common days | Mean gap (pts) | Reading |
|---|---|---|---|---|
| DAY | options market (at-the-money straddle) vs Nasdaq-100 volatility index (^VXN) | 11 | -0.12 | TOO FEW TO SAY (11 of 40); gap NOT READ |
| DAY | options market (at-the-money straddle) vs QQQ's last 20 days of moves | 13 | -0.88 | TOO FEW TO SAY (13 of 40); gap NOT READ |
| DAY | options market (at-the-money straddle) vs QQQ's last year of moves | 13 | -0.19 | TOO FEW TO SAY (13 of 40); gap NOT READ |
| DAY | Nasdaq-100 volatility index (^VXN) vs QQQ's last 20 days of moves | 11 | -0.63 | TOO FEW TO SAY (11 of 40); gap NOT READ |
| DAY | Nasdaq-100 volatility index (^VXN) vs QQQ's last year of moves | 11 | -0.24 | TOO FEW TO SAY (11 of 40); gap NOT READ |
| DAY | QQQ's last 20 days of moves vs QQQ's last year of moves | 13 | +0.68 | TOO FEW TO SAY (13 of 40); gap NOT READ |
| WEEK | options market (at-the-money straddle) vs Nasdaq-100 volatility index (^VXN) | 2 | -0.69 | TOO FEW TO SAY (2 of 20); gap NOT READ |
| WEEK | options market (at-the-money straddle) vs QQQ's last 20 days of moves | 2 | -0.19 | TOO FEW TO SAY (2 of 20); gap NOT READ |
| WEEK | options market (at-the-money straddle) vs QQQ's last year of moves | 2 | -2.93 | TOO FEW TO SAY (2 of 20); gap NOT READ |
| WEEK | Nasdaq-100 volatility index (^VXN) vs QQQ's last 20 days of moves | 2 | +0.50 | TOO FEW TO SAY (2 of 20); gap NOT READ |
| WEEK | Nasdaq-100 volatility index (^VXN) vs QQQ's last year of moves | 2 | -2.24 | TOO FEW TO SAY (2 of 20); gap NOT READ |
| WEEK | QQQ's last 20 days of moves vs QQQ's last year of moves | 2 | -2.74 | TOO FEW TO SAY (2 of 20); gap NOT READ |

Typical move: the average size of the actual move, measured in the range's own half-widths (an honest range averages 0.80; well under means the range was wide, well over means narrow). Score: the range's width plus a penalty for each miss (interval score; ranks sources, coverage alone cannot).

## Day by day

| Target close | Base close → close | Move | Source | Range | Result |
|---|---|---|---|---|---|
| 2026-12-24 WEEK | 677.90 → 680.84 | +0.43% (+0.15 sd) | Nasdaq-100 volatility index (^VXN) | 657.80–698.00 (±2.96%) | INSIDE |
| 2026-12-24 WEEK | 677.90 → 680.84 | +0.43% (+0.20 sd) | options market (at-the-money straddle) | 663.30–692.50 (±2.15%) | INSIDE |
| 2026-12-24 WEEK | 677.90 → 680.84 | +0.43% (+0.14 sd) | QQQ's last year of moves | 657.04–698.76 (±3.08%) | INSIDE |
| 2026-12-24 WEEK | 677.90 → 680.84 | +0.43% (+0.08 sd) | QQQ's last 20 days of moves | 640.24–715.56 (±5.55%) | INSIDE |
| 2026-12-24 DAY | 677.26 → 680.84 | +0.53% (+0.40 sd) | Nasdaq-100 volatility index (^VXN) | 668.27–686.25 (±1.33%) | INSIDE |
| 2026-12-24 DAY | 677.26 → 680.84 | +0.53% (+0.75 sd) | options market (at-the-money straddle) | 672.48–682.04 (±0.71%) | INSIDE |
| 2026-12-24 DAY | 677.26 → 680.84 | +0.53% (+0.34 sd) | QQQ's last year of moves | 666.84–687.68 (±1.54%) | INSIDE |
| 2026-12-24 DAY | 677.26 → 680.84 | +0.53% (+0.29 sd) | QQQ's last 20 days of moves | 664.71–689.81 (±1.85%) | INSIDE |
| 2026-12-23 DAY | 669.19 → 677.26 | +1.21% (+0.81 sd) | Nasdaq-100 volatility index (^VXN) | 659.19–679.19 (±1.49%) | INSIDE |
| 2026-12-23 DAY | 669.19 → 677.26 | +1.21% (+1.05 sd) | options market (at-the-money straddle) | 661.47–676.91 (±1.15%) | OUTSIDE-UP |
| 2026-12-23 DAY | 669.19 → 677.26 | +1.21% (+0.79 sd) | QQQ's last year of moves | 658.91–679.47 (±1.54%) | INSIDE |
| 2026-12-23 DAY | 669.19 → 677.26 | +1.21% (+0.63 sd) | QQQ's last 20 days of moves | 656.41–681.97 (±1.91%) | INSIDE |
| 2026-12-22 DAY | 677.99 → 669.19 | -1.30% (-0.91 sd) | Nasdaq-100 volatility index (^VXN) | 668.29–687.69 (±1.43%) | INSIDE |
| 2026-12-22 DAY | 677.99 → 669.19 | -1.30% (-1.37 sd) | options market (at-the-money straddle) | 671.55–684.43 (±0.95%) | OUTSIDE-DOWN |
| 2026-12-22 DAY | 677.99 → 669.19 | -1.30% (-0.85 sd) | QQQ's last year of moves | 667.58–688.40 (±1.54%) | INSIDE |
| 2026-12-22 DAY | 677.99 → 669.19 | -1.30% (-0.54 sd) | QQQ's last 20 days of moves | 661.84–694.14 (±2.38%) | INSIDE |
| 2026-12-21 DAY | 677.90 → 677.99 | +0.01% (+0.01 sd) | Nasdaq-100 volatility index (^VXN) | 667.85–687.95 (±1.48%) | INSIDE |
| 2026-12-21 DAY | 677.90 → 677.99 | +0.01% (+0.01 sd) | options market (at-the-money straddle) | 670.25–685.55 (±1.13%) | INSIDE |
| 2026-12-21 DAY | 677.90 → 677.99 | +0.01% (+0.01 sd) | QQQ's last year of moves | 667.47–688.33 (±1.54%) | INSIDE |
| 2026-12-21 DAY | 677.90 → 677.99 | +0.01% (+0.00 sd) | QQQ's last 20 days of moves | 659.07–696.73 (±2.78%) | INSIDE |
| 2026-12-18 WEEK | 640.57 → 677.90 | +5.83% (+1.33 sd) | Nasdaq-100 volatility index (^VXN) | 612.58–668.56 (±4.37%) | OUTSIDE-UP |
| 2026-12-18 WEEK | 640.57 → 677.90 | +5.83% (+1.35 sd) | options market (at-the-money straddle) | 612.93–668.21 (±4.31%) | OUTSIDE-UP |
| 2026-12-18 WEEK | 640.57 → 677.90 | +5.83% (+1.72 sd) | QQQ's last year of moves | 618.90–662.24 (±3.38%) | OUTSIDE-UP |
| 2026-12-18 WEEK | 640.57 → 677.90 | +5.83% (+0.99 sd) | QQQ's last 20 days of moves | 602.85–678.29 (±5.89%) | INSIDE |
| 2026-12-18 DAY | 667.39 → 677.90 | +1.57% (+0.92 sd) | Nasdaq-100 volatility index (^VXN) | 655.99–678.79 (±1.71%) | INSIDE |
| 2026-12-18 DAY | 667.39 → 677.90 | +1.57% (+0.92 sd) | options market (at-the-money straddle) | 656.00–678.78 (±1.71%) | INSIDE |
| 2026-12-18 DAY | 667.39 → 677.90 | +1.57% (+1.02 sd) | QQQ's last year of moves | 657.11–677.67 (±1.54%) | OUTSIDE-UP |
| 2026-12-18 DAY | 667.39 → 677.90 | +1.57% (+0.56 sd) | QQQ's last 20 days of moves | 648.63–686.15 (±2.81%) | INSIDE |
| 2026-12-17 DAY | 638.94 → 667.39 | +4.45% (+2.32 sd) | Nasdaq-100 volatility index (^VXN) | 626.66–651.22 (±1.92%) | OUTSIDE-UP |
| 2026-12-17 DAY | 638.94 → 667.39 | +4.45% (+2.47 sd) | options market (at-the-money straddle) | 627.40–650.48 (±1.81%) | OUTSIDE-UP |
| 2026-12-17 DAY | 638.94 → 667.39 | +4.45% (+2.94 sd) | QQQ's last year of moves | 629.26–648.62 (±1.52%) | OUTSIDE-UP |
| 2026-12-17 DAY | 638.94 → 667.39 | +4.45% (+1.70 sd) | QQQ's last 20 days of moves | 622.16–655.72 (±2.63%) | OUTSIDE-UP |
| 2026-12-16 DAY | 626.53 → 638.94 | +1.98% (+0.98 sd) | Nasdaq-100 volatility index (^VXN) | 613.88–639.18 (±2.02%) | INSIDE |
| 2026-12-16 DAY | 626.53 → 638.94 | +1.98% (+1.06 sd) | options market (at-the-money straddle) | 614.83–638.23 (±1.87%) | OUTSIDE-UP |
| 2026-12-16 DAY | 626.53 → 638.94 | +1.98% (+1.31 sd) | QQQ's last year of moves | 617.06–636.00 (±1.51%) | OUTSIDE-UP |
| 2026-12-16 DAY | 626.53 → 638.94 | +1.98% (+0.77 sd) | QQQ's last 20 days of moves | 610.35–642.71 (±2.58%) | INSIDE |
| 2026-12-15 DAY | 631.80 → 626.53 | -0.83% (-0.42 sd) | Nasdaq-100 volatility index (^VXN) | 619.18–644.42 (±2.00%) | INSIDE |
| 2026-12-15 DAY | 631.80 → 626.53 | -0.83% (-0.42 sd) | options market (at-the-money straddle) | 619.35–644.25 (±1.97%) | INSIDE |
| 2026-12-15 DAY | 631.80 → 626.53 | -0.83% (-0.55 sd) | QQQ's last year of moves | 622.23–641.37 (±1.51%) | INSIDE |
| 2026-12-15 DAY | 631.80 → 626.53 | -0.83% (-0.32 sd) | QQQ's last 20 days of moves | 615.14–648.46 (±2.64%) | INSIDE |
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
| 2026-12-28 | DAY | options market (at-the-money straddle) | 674.99–686.69 (±0.86%) from 680.84 | 2026-12-24 16:31 ET |
| 2026-12-28 | DAY | Nasdaq-100 volatility index (^VXN) | 672.20–689.48 (±1.27%) from 680.84 | 2026-12-24 16:31 ET |
| 2026-12-28 | DAY | QQQ's last 20 days of moves | 668.31–693.37 (±1.84%) from 680.84 | 2026-12-24 16:31 ET |
| 2026-12-28 | DAY | QQQ's last year of moves | 670.37–691.31 (±1.54%) from 680.84 | 2026-12-24 16:31 ET |
| 2026-12-31 | WEEK | options market (at-the-money straddle) | 667.87–693.81 (±1.90%) from 680.84 | 2026-12-24 16:31 ET |
| 2026-12-31 | WEEK | Nasdaq-100 volatility index (^VXN) | 663.56–698.12 (±2.54%) from 680.84 | 2026-12-24 16:31 ET |
| 2026-12-31 | WEEK | QQQ's last 20 days of moves | 655.78–705.90 (±3.68%) from 680.84 | 2026-12-24 16:31 ET |
| 2026-12-31 | WEEK | QQQ's last year of moves | 659.90–701.78 (±3.08%) from 680.84 | 2026-12-24 16:31 ET |

Ranges not written because an input had not posted: EM-QUB-0002 DAY VXN base 2026-12-07; EM-QUB-0011 DAY VXN base 2026-12-08.
