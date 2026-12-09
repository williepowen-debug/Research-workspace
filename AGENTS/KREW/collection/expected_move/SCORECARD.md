# KRE expected moves: the scorecard

**Rebuilt 2026-12-09 16:31 ET from `workbook/EXPECTED_MOVES.tsv` by `expected_move.py`; never edited by hand. The ledger is the record; if the two differ, the ledger wins.** Rules: `collection/expected_move/README.md`.

**How to read it.** Each evening, after the close, KREW writes a range for KRE's next close (and on the week's last session, for the next week's last close) from each source. Every range is one standard deviation wide, so an honest range holds the close about **2 times in 3 (68.3%)**. A source that holds far more often draws its ranges too wide; far less often, too narrow. **No source is judged before 20 graded days (12 weeks for weekly ranges)**, and even then only when its share is outside what chance allows. Under that it reads TOO FEW TO SAY. KRE lists options for Fridays only, so most daily options ranges are scaled down from the Friday straddle, which spreads an event day's risk over quiet days; those rows are scored apart. Descriptive only: a range is never a gate, a trigger or a trade instruction.

## The record

| Horizon | Source | Held / graded | Share | Typical move, in range widths (honest 0.80) | Score (lower is better) | Reading |
|---|---|---|---|---|---|---|
| DAY | KRE's last 20 days of moves | 1 of 1 | 100% | 0.76 | 1.92 | TOO FEW TO SAY, 1 of 20 |
| DAY | KRE's last year of moves | 1 of 1 | 100% | 0.57 | 2.55 | TOO FEW TO SAY, 1 of 20 |

Typical move: the average size of the actual move in the range's own half-widths (an honest range averages 0.80; well under means the range was wide, well over means narrow). Score: the range's width plus a penalty for each miss (interval score). **The Score column covers each source's own days, which differ (no options range on a day without a usable quote), so it ranks nothing; the ranking is the head-to-head below, on the same days.**

### Head to head (same days only)

Which source draws the better ranges, compared on the days both were graded. Gap = first source's score minus the second's: below zero, the first did better. **Not read before 40 common days (20 weeks)** (QUBE's floors, from QQQ's history: shorter stretches pointed the wrong way about a quarter of the time). Sources graded on the same day share one move.

| Horizon | Pair | Common days | Mean gap (pts) | Reading |
|---|---|---|---|---|
| DAY | KRE's last 20 days of moves vs KRE's last year of moves | 1 | -0.63 | TOO FEW TO SAY (1 of 40); gap NOT READ |


## Day by day

| Target close | Base close → close | Move | Source | Range | Result |
|---|---|---|---|---|---|
| 2026-12-09 DAY | 65.63 → 65.15 | -0.73% (-0.57 sd) | KRE's last year of moves | 64.79–66.47 (±1.27%) | INSIDE |
| 2026-12-09 DAY | 65.63 → 65.15 | -0.73% (-0.76 sd) | KRE's last 20 days of moves | 65.00–66.26 (±0.96%) | INSIDE |

## Ranges waiting for their close

| Target close | Horizon | Source | Range | Written |
|---|---|---|---|---|
| 2026-12-10 | DAY | KRE's last 20 days of moves | 64.52–65.78 (±0.96%) from 65.15 | 2026-12-09 16:31 ET |
| 2026-12-10 | DAY | KRE's last year of moves | 64.32–65.98 (±1.27%) from 65.15 | 2026-12-09 16:31 ET |

Options ranges not written because no quote met the rules (2): EM-KRW-0001 DAY base 2026-12-08; EM-KRW-0006 DAY base 2026-12-09.
