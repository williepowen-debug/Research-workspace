# Best trade first: the plan, the list cleared, and Monday (written 2026-12-25 11:50 ET)

**Will's ask (12/25 11:45 and 11:46 ET):** quoted in `RISK_SCORING.md` § 1b, which is the rule's home.

**Diagnosis.** § 1b already required a WAIT to say what it waits for (12/11). It did not require a drop date, and several rows (CRWV, FSK, FXI, SMH, VST) waited for a desk to call a share price, which those desks do not normally do. Those waits could not come true.

**Not the first time.** Will said the same to PROME on 12/11 ("for months now we have resisted placing more trades"; `memory/auto/feedback_surface_promising_ideas_then_grade_them.md`). The rule text changed that day and the waits continued.

**Changed.** (1) the best trade is always shown, with a plain take-it or pass; (2) a WAIT needs an observable price or event, a drop date and the cost of waiting; (3) no waiting for a desk's share-price call. **Not changed:** Will approves every trade, $500 default, X1, energy STAND DOWN, day colour, loss defined first.

**List cleared:** 16 rows to 7: two candidates for Monday, five waits with drop dates, nine off (seven PASS, two already rejected by Will).

## First ranking, 12/24 close quotes (vendor, last seen; market shut)

| Trade | Cost with fees | Average past payout, days like now | Separate windows | Average, all days since 2016 |
|---|---:|---:|---:|---:|
| QQQ Jan-15 650/630 put spread | $168 | $290 (1.72x) | 71 | 0.93x |
| QQQ Jan-15 660/640 put spread | $257 | $400 (1.56x) | 71 | 0.92x |
| QQQ Feb-19 630/610 put spread | $208 | $239 (1.15x) | 35 | 0.67x |
| ORCL Feb-19 115/105 put spread | $361 | $407 (1.13x) | 16 | 0.44x |
| VST Feb-19 155/165 call spread | $341 | $316 (0.93x) | 34 | 1.06x |
| CRWV Feb-19 50/40 put spread | $279 | $236 (0.85x) | 10 | 1.18x |
| FXI Feb-19 30 put | $36 | $25 (0.70x) | 50 | 0.94x |
| HYG Feb-19 75/65 put spread | $23 | $14 (0.61x) | 39 | 1.18x |
| DIS Sep-17 120/110 put spread | $266 | $162 (0.61x) | 14 | 0.64x |

"Days like now" means 21-session realized volatility within 25% of today's. Windows overlap; past payouts are not odds. FSK is not in the history run (adjusted strike, 0.15/0.80 quote). `rank.py` is a second look on my locked odds; three of those are stale (QQQ 650/630 at 0.28, QQQ 630/610, DIS), and its options column ignores skew, which flatters put spreads, so it is not used to rank.

**Lead for Monday: QQQ Jan-15 650/630 put spread.** For: best on days like now, payrolls 1/08 and CPI 1/13 fall inside it, three weeks and not three days. Against: QUBE leans weakly up and puts a 1/15 close at or under $645.22 at 13%; on all days it returns less than it costs; the market is already pricing calmer days than the last month.

## Monday 12/28

1. Shortly after the open: live quotes for the two candidates; then a fresh search under `CLAUDE.md` § MODES, looking at trades that gain if prices rise as well as fall, because this list is nearly all bearish.
2. One trade to Will with cost, worst case, best case, odds, cost of waiting, and take it or pass. Day colour applies: puts on a green day.
3. Lock its odds and log his answer.

**Check on the plan:** Fri 2027-01-29. How many were shown, taken and passed, and how each did.
