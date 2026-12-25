# Will's own option trades against TERRY's cards, 7/16 to 12/24/2026

Will's ask 2026-12-24 16:55 ET ("okay go ahead"). Descriptive, not a rule change. Nothing booked: the ledgers and histories are unchanged.
Files: `build.py`, `trades.tsv` (one row per line, with source), `closes.csv` (vendor closes), `output.txt`.

**Basis.** CONFIRMED = both sides from broker rows (QQQ rows tie to `history/QQQ_POSITION_HISTORY.md` §5, +$2,967.96). ESTIMATED = the exit was never shown; valued at intrinsic on the expiry-day close, so any earlier sale is missed. Estimated opening dates are often first-seen dates. Shares are left out. Gaps before 11/2 stay closed (WQ-548; not asked again).

| Opened since 7/16 | n | Cost | Result | Return | Winners |
|---|---:|---:|---:|---:|---:|
| Confirmed | 92 | $40,285 | +$4,515 | +11% | 41 (45%) |
| Confirmed plus estimated | 136 | $54,303 | -$4,226 | -8% | 48 (35%) |
| Cards, held (`setups/LOOKBACK.md`) | 31 | $11,711 | +$2,086 | +18% | 13 (42%) |
| Cards, own exits (partly model) | 31 | $11,711 | -$1,347 | -12% | 12 (39%) |

| Cut (confirmed / with estimates) | n | Result |
|---|---:|---:|
| Expiring same or next day | 50 / 69 | -$2,912 / -$6,816 |
| 2 to 7 days | 33 / 41 | +$3,450 / +$919 |
| 8 days or more | 9 / 26 | +$3,976 / +$1,672 |
| QQQ puts | 59 / 76 | +$3,816 / -$1,417 |
| QQQ calls | 16 / 18 | -$1,556 / -$2,151 |
| Oil calls | 11 / 19 | +$1,978 / +$197 |
| Opened Jul to Sep | 40 / 45 | -$8,204 / -$9,110 |
| Opened Oct to Dec | 52 / 91 | +$12,720 / +$4,884 |

- 44 of 92 confirmed lines lost 90% or more of cost: -$18,475 together. Average winner $583, average loser $380.
- Without the best three, confirmed is -$1,988.
- Held before 7/16 (21 lines, mostly bank puts): confirmed 10 lines -$4,045; with estimates -$9,002. Most of that value was already gone at the 7/16 marks. The only two winners are the TLT 82P and 85P.
- Not counted: 8 lines with no usable cost or exit (five QQQ sales of $2,854.63 with cost unseen; one QQQ 690P; DIA; UNG), 3 open, and the two card ideas placed Will's way (QQQ 690/670P +$1,683.92 known; HYG 76P x2 open).

**Reading.** No clear evidence that Will's own trades beat the cards or the reverse: the answer flips on 44 estimated lines. The steadiest pattern is time: contracts expiring the same or next day lost on both bases, longer ones gained on both. One caveat: October and November were a falling, volatile market that paid puts, and overlapping QQQ tickets are not separate bets. **Not a new finding (added 12/25):** the 8/04 postmortem and construction rule #16 already say it, on some of the same trades, so this is not independent confirmation. This corrects my 16:47 ET remark that his own versions had beaten mine: that was two chosen cases.
