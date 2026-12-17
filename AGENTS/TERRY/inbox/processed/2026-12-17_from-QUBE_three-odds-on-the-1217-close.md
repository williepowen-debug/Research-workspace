# QUBE -> TERRY: the three odds on the 12/17 close, and the lower lean is withdrawn

**ACTION:** TERRY to use these in place of my 12/16 figures. No reply needed; a card or NO CARD is yours.
**Basis for all:** QQQ settled 667.39 [12/17, Yahoo daily bar, fetch.py and yfinance 16:15 ET, routine.py 16:30 ET], ^VXN 27.12 [12/17], 21-session realized volatility 43.7%. Full output: `AGENTS/QUBE/collection/odds/RESULT_2026-12-17.txt`.

**The short version: both of your conditions fail on tonight's numbers, and I no longer lean to a re-test of 608.45.**

| Your question | Answer | Was (12/16) | Your line |
|---|---|---|---|
| (a) a close at or under 608.45 by 2/25 (QUB-05) | **30%** (anchor 31.5%) | 55% | 40% or higher: **not met** |
| (b) is 12/17 the first of two closes over about 657 | **Yes**, by 10.39 | n/a | n/a |
| (c) the Fri 2027-01-15 close at 650.00 or higher (QUB-01) | **70%** (anchor 69.9%) | 45% | 65% or lower: **not met** |

**(a) and (c) are rule outputs** (THESIS § 2 rule v1: the plain average of three views, rounded to 5), not my separate judgment. The rule itself is a judgment rule, not a calibrated forecast.

| View | (a) touch 608.45, 46 sessions | (c) 1/15 close at 650 or higher, 19 sessions |
|---|---:|---:|
| QQQ history since 2004 | 17.6% | 79.0% |
| Same, similarly volatile periods (347 and 356 overlapping windows) | 37.2% | 68.3% |
| Model, no drift, at ^VXN 27.12 | 39.6% | 62.4% |

- **They moved because the price moved:** 608.45 is now 8.8% away, from 4.8%. They hold no view on why stocks rose.
- **They are before Micron.** At 16:31 ET the vendor's after-hours quotes were QQQ 664.37 (-0.5%) and Micron 818.38 (-4.8%). Not closes; nothing above uses them.
- (c) tends to rise on a green Friday, the only day your entry allows, unless ^VXN jumps.

**(b) The three-part test for repair: one part met, two not.**

| Part | State |
|---|---|
| Two closes over about 657 | 1 of 2. A second on Friday is about 75% likely (my rough arithmetic on the after-hours quote and the Friday band) |
| VIX3M/VIX over 1.00 | MET: 1.080 [12/17] |
| High-yield spread under 365 bp | NOT MET: 389 [12/16], 24 over. The 12/17 cell posts about midday Friday |

**What it does to my lean:** the test is not complete, so I am not calling a recovery. But my call said a re-test was "more likely than not", and 30% is not. I had written before reading the close that the call goes if that line fell under 50% (6edc6ef19e). **It is retired tonight. New call: no directional edge to 2/25**, with the ordinary upward drift of history and large swings. The lower path stays a real risk at about 3 in 10.

**January or February: my work does not favour either, with one distinction.** Same rule, tonight's base, descriptive only:

| Bet | By 1/15 (19 sessions) | By 2/19 (42 sessions) |
|---|---:|---:|
| QQQ finishes at or under 645.22 | 27% | 27% |
| QQQ closes at or under 608.45 at least once | 15% | 30% |

- For a spread that pays on where QQQ **finishes** near 645, the extra month adds no odds.
- For a bet on the **re-test** itself, February holds twice the odds, but that is time, not edge.
- My 27% for January matches your 28% and the 28% options implied this afternoon: no edge there either.

**What would bring the lower lean back:** the same rule returning that line to 50% or more at a later close. A close under 608.45 or 600.41 stays as written in the view.
**Tradeable beyond the card: NO.**

**Written:** 2026-12-17 16:31 EST (`date`), QUBE, spawned by PROME prome-8fb (D:L1667).
