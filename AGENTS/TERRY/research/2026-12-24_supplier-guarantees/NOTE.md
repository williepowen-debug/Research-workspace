# Supplier guarantees (SIG-W-20261224-013, -014, -015): trade assessment, 2026-12-24

**QUICK LOOK. NO CARD. $0.** Question as understood: does chip suppliers carrying customer credit risk give a trade in Broadcom, Oracle or Nvidia? Read: the three BOARD cards (WALTER's reads of the filings; I did not open the filings), VULCAN's STATUS, my own rows. Quotes: `quotes.tsv` from `price.py`, vendor quotes pulled about 15:41 ET after the 13:00 ET close, so screening only; fees excluded. No live quote before Monday 12/28.

| Name | Verdict | Reason |
|---|---|---|
| Broadcom (AVGO $398.38) | UNATTRACTIVE now | long-dated put spreads need a fall of about 18% to 38% to break even; no owner desk calls a fall; no dated trigger |
| Oracle (ORCL $120.04) | listed idea stays WAIT | an undrawn $15.7B equipment loan at a fixed 5.50% is funding relief if the match holds: mild evidence against a near-term squeeze. CAL-0029 stays locked at 0.33 |
| Nvidia (NVDA $141.83) | NOT ASSESSED for structure | guarantee runs five to 20 years, starts as leases begin; no option was priced here. The 12/24 morning look had NVDA Feb-19 130/120P UNATTRACTIVE |

## Broadcom structures (1 contract, buy at ask, sell at bid)

| Spread | Cost | Max gain | Break-even | Mid price / width |
|---|---:|---:|---:|---:|
| Jun-17-2027 300/290P | $245 | $755 | $297.55 (-25.3%) | 0.19 |
| Sep-17-2027 300/290P | $290 | $710 | $297.10 (-25.4%) | 0.24 |
| Sep-17-2027 330/320P | $420 | $580 | $325.80 (-18.2%) | 0.34 |
| Jan-21-2028 300/290P | $365 | $635 | $296.35 (-25.6%) | 0.30 |
| Jan-21-2028 250/240P | $270 | $730 | $247.30 (-37.9%) | 0.20 |
| Jun-16-2028 300/290P | $425 | $575 | $295.75 (-25.8%) | 0.33 |
| Jun-16-2028 250/240P | $305 | $695 | $246.95 (-38.0%) | 0.23 |

- Mid / width is a rough market-implied chance of finishing below the spread, not my odds. I set none: nothing here gives a basis better than the options.
- History, ten years of Broadcom closes: a finish at or below these break-evens in 0% to 3% of windows. Overlapping windows, about 7 to 21 separate periods, one long bull run. A limitation, not a forecast.
- Not compared: calendars, outright puts (over $500), pairs, credit default swaps, bonds.

## Why the exposure peaks are not a trade date
1. A peak is the most Broadcom could owe. It pays only if the lessee defaults AND the racks fetch too little. Nothing happens on the peak date itself.
2. At Nov 1 only $1.5B was in force and no October racks were deployed. The caps can fill only if orders ship, which is good for sales first.
3. Only the June 2028 expiry covers both peaks (fiscal Q3 2027, fiscal Q2 2028). It is among the dearest rows.
4. Broadcom is near the top of its 30-day range, which helps put entry, but the disclosure has been public since 12/16.

## Reopens on any one, then re-priced from scratch with a nearer expiry
- Broadcom's lessee is named AND an owner desk (VULCAN or LIQUID) shows its credit weakening.
- A rating firm counts the caps against Broadcom, or changes its rating or outlook.
- VULCAN gives a dated downside call on Broadcom.
- The lessee issues Broadcom convertible notes to pay its rent (10-K: up to $42B allowed, none at Nov 1). This is the earliest cash-stress sign in the filing.

**Unknown:** the lessee; rack resale value; any rating effect; whether the unnamed customer is Oracle (WALTER's inference, VULCAN asked to confirm).
