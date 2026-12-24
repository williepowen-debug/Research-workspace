# Old trade cards: what each would have done

**TERRY**, Claude Code, Opus 5.6, Will's window, written 2026-12-24 14:35 EST. Will's ask 14:33 ET: "investigate the older trade cards, analyze, and report thoughts". $0 moved; no rule, card term or approval changed.

## Method
- 31 priced structures (`replay.py`, `replay.tsv`, `output.txt`, `closes.csv`): bought once at the card's own limit on or near its write date, trigger ignored. Fees excluded.
- **HOLD** = intrinsic at expiry on the vendor daily close, or the vendor option midpoint pulled 12/24 after the early close.
- **EXITS** = the card's own harvest, kill and time stop. Eleven rows use figures recorded in the 11/26 and 12/11 reviews (rows marked REC); the rest are a one-volatility Black-Scholes path on daily closes, so MODEL, not quotes. Credit-spread and owner-named exits were not replayed.
- A fill at the limit was doubtful on several (MRNA, CF, QQQ 650/635P, KRE 62/58P).
- Not priced: Nvidia call spread (strikes never set; 11/26 review: about -$58 to -$95), Fed contract, Vistra shares, cards with no structure.

## Results
| | n | Debit at risk | HOLD | EXITS |
|---|---:|---:|---:|---:|
| All | 31 | $11,711 | +$2,086 | -$1,347 |
| Bearish | 17 | $6,336 | +$597 | -$427 |
| Bullish | 14 | $5,375 | +$1,489 | -$920 |
| Waited for proof of cause | 8 | - | +$925 | +$43 |

- HOLD top three (QQQ 730/710P +$1,510, MRNA +$1,230, KRE 65P +$741) = $3,481; the other 28 sum to -$1,395.
- The 12/11 audit's "proof conditions cost about $2,440 against $1,525 saved" was a screen at QQQ 632.60. With each card's own exits the eight proof cards come to about zero. ORCL alone went from +$618 at the 12/11 screen to -$440 at expiry.
- Exits against holding, both ways: ORCL +$1,026 better; QQQ 730/710P $890, KRE 65P $1,041, MRNA $1,765 worse.

## Bank puts: right by December, never collected
| Card | Cost | What stopped it | Worth at the 12/18 close (KRE 61.19, WAL 62.37) |
|---|---:|---|---:|
| KRE Dec 68P x2 (7/30, paper, PB-0004) | $422 | KRE closed 77.93 against a 77.92 kill, 8/14 | $1,362 |
| KRE Dec 65P x3 (9/30, not armed) | $402 | replay: kill at 72.74, 10/29 | $1,143 |
| WAL Dec 70P x1 (filled 9/02) | $220 | gone from the account view by 11/05, price UNKNOWN | $763 |

One move, one group: this is about one observation, not three. The owner desks grade the bank-credit thesis itself WRONG or UNRESOLVED (POSTMORTEMS.md, 11/21 table), so price paid for a cause that was not confirmed.

## Record
38 cards in CARD_LEDGER.tsv plus the two 12/22 cards (added today) = 40. Placed: 6, of which 4 on card terms (TLT -$84.53, VIX -$111.60, VLO -$45.33 = -$241.46; WAL UNKNOWN) and 2 Will's own way (QQQ put wall +$1,683.92 known, one leg UNKNOWN; HYG 76P x2, $152 paid, about $28 at the 12/24 midpoint 0.14).
Card forecasts graded: 15, Brier 0.123 against 0.249 for always guessing the base rate. Most score a trigger or event, not a payoff.

## Reading
1. No evidence that TERRY's cards as a group make money, bought at once under their own exits. No evidence that waiting costs money overall either.
2. Few cards carry the result, and which ones was not visible in advance.
3. Exit design moved the result more than entry conditions on the biggest rows. Bank kills sat 2% to 5% above the stock.
4. One falling-then-rebounding market; bets overlap. Not a basis for a rule change; none made.
