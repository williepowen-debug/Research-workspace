# TLT: BOND's yield ranges against option prices. NO CARD

**Written:** 2026-12-22 14:48 ET (`date`), TERRY, Will's window. Answers PROME's three TLT packets and BOND's range packet of 12/22 (DOCKET 1805).
**Question:** would any TLT option pay on the move BOND expects, over BOND's horizons, including yields barely moving?

**Answer: NO CARD.** Options price almost the same move BOND expects, and no desk holds a direction. PASS on concrete grounds: cost about equals payoff, with no direction to tip it. This is not "no proven edge" standing alone.

| Expiry | Move priced by the 80 straddle, 1 sd | BOND's 1 sd | Holds the 1/26-27 Fed meeting |
|---|---:|---:|---|
| Jan-15 | about 19 bp | 20 | no |
| Jan-29 | about 24 bp | 24.7 (TERRY's interpolation; BOND gave none) | yes |
| Feb-19 | about 32 bp | 29 | yes |

Dollars per one, bought at ask and sold leg at bid, opening fees in, held to expiry (sensitivity 14.4):

| Structure | Cost | Yields up, 80% edge | Unchanged | Yields down, 80% edge | Average result | Chance of any profit |
|---|---:|---:|---:|---:|---:|---:|
| Jan-15 80/76 put spread | 76 | +203 | -76 | -76 | +7 | 36% |
| Jan-29 80/76 put spread | 89 | +243 | -89 | -89 | +5 | 35% |
| Jan-29 80/84 call spread | 109 | -109 | -75 | +284 | +3 | 37% |
| Feb-19 78 put | 61 | +142 | -61 | -61 | -11 | 21% |
| Feb-19 82 call | 78 | -78 | -78 | +171 | -15 | 21% |
| Feb-19 80 straddle | 292 | +110 | -264 | +157 | -27 | 38% |

All nine structures by three expiries: `out.txt`.

- **The averages are zero within error.** Raising TERRY's sensitivity stress to 15.5 (not measured) moves them by about +4 to +20; BOND's wider spread lifts most of them. Neither is evidence of an edge. Closing costs before expiry are not in them.
- **Agrees with PROME's table.** Independent regression: -14.42% of price per 1.00 point (142 sessions to 12/18), -14.16% (last 60). PROME's 14.4 stands. PROME's Feb result (nothing clearly worth more than cost) is confirmed; January is new.
- **Selling on a touch (Feb-19, 20 sessions in, model, volatility unchanged):** yields +20 bp: 80/76 put spread about +87, 78 put +38. Yields -20 bp: 80/84 call spread +100. Unchanged: -34, -37, -13. BOND's touch odds by 2/19 are 47% up and 40% down, at any time, not at day 20.
- **Sorting.** UNATTRACTIVE (poor payoff at BOND's range): Feb-19 single options, straddle and strangle. PROMISING BUT UNCERTAIN, only if someone holds a direction: Jan-29 80/76 put spread for higher yields, 80/84 call spread for lower. NOT ASSESSED: Mar-19 (no BOND range), calendars, TLT shares, other bond funds.
- **Now against waiting.** Waiting costs a move on core PCE (12/23 08:30 ET) or the 12/28-29 auctions if either breaks the range. Buying now pays full price with no view.
- **Reopens on:** BOND or Will naming a direction with a horizon, or BOND's own revisit line (20-year close outside 5.27 to 5.60).

**Basis and limits:** vendor chains saved 14:43 ET 12/22, TLT 79.89, option quote age unknown, not broker prices. Ranges are BOND's judgment, unregistered; its history has about 72 separate 17-session and 30 separate 40-session windows since 2022, overlapping. Normal curve, 400,000 draws, so sudden moves are understated. Carry = 5.43% accrual less one $0.31 distribution before Feb-19 (assumed), close to the forward implied by put-call prices. Convexity 330 assumed. Early assignment not modelled. No approved-but-unfilled TLT card exists; no TLT holding is known. No odds locked: nothing was listed.
**Files:** `look.py`, `sens.py`, `out.txt`, eight saved chains.

## Joint answer with BOND: NO CARD TODAY (2026-12-22 14:54 ET, `date`)

Will asked PROME at 14:52 ET that BOND and TERRY work this together; he may trade before 16:00.

- **Direction: none.** BOND, by message about 14:54 ET: nothing makes the move larger or more one-sided than its range, to 1/29 or 2/19. Judgment, unregistered. Its 1/29 standard deviation is 25 bp, centre +1.5; TERRY's 24.7 stands.
- **Odds to finish past break-even, Jan-29:** about 40% for each spread on BOND's figures at the +8 and -5 bp TERRY sent it. Those left out carry. With carry (+$0.45 of price by 1/29) break-evens are about +11 bp (80/76 put spread, $79.11) and -6 bp (80/84 call spread, $81.09), so 35% and 37%.
- **Touch at a daily close by 1/29 (BOND):** +15 bp 49%, +20 bp 37%; -15 bp 45%, -20 bp 33%. A touch is not a profit by itself.
- **TLT base rate** (`base_rate.py`, daily closes, 26 sessions after $79.98 to 2027-01-29, 6,113 starting days from 2002-07-30, about 235 separate windows): at or below $79.11 reached 68.8%, finished 38.0%; at or above $81.09 reached 64.1%, finished 35.6%.
- **Core PCE 12/23 08:30 ET:** any purchase today sits in front of it. BOND: inside 5 bp 73%, up 5 or more 13%, down 5 or more 14%; PCE days since 2022 quieter than average (4.8 bp against 5.7, n=58). Consensus about +0.2% month on month (search summary, page not opened).
- **Later events inside Jan-29:** note sales 12/28 and 12/29, 30-year 1/13, 20-year 1/20, Fed 1/27. The 2/03 refunding falls outside.
- **Yields unchanged at expiry:** put spread -$89, call spread -$75 (14:43 vendor quotes, fees in).
- **Day colour (root rule #6):** TLT $79.88 at 14:53 ET, red by about 0.1%: puts would need the break test, calls fit.
- **PASS reason:** cost about equals payoff and neither desk holds a direction. If Will states his own view, that is a named view and TERRY writes the card with broker quotes.
