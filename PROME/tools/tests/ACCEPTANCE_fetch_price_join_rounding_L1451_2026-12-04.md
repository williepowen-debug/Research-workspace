# Acceptance: the quote/chart price join accepts the chart endpoint's own rounding (DOCKET line 1451)

Written 2026-12-04 19:58 ET (`date`) by PROME (context 579be1f8, laptop), BEFORE the edit to `FORGE/tools/market-data/fetch.py` `futures_bar_session`.

**reads:** 1 (result read, one Sonnet reader, read-only, 2026-12-04 20:00 ET): CLEAN, 0 blocking; it compared the function at HEAD and in the working tree on 30 price pairs of its own and found the nine newly joined pairs the only differences, each carrying the rounding note. State: IMPLEMENTED, TESTED, INDEPENDENTLY VERIFIED on that read. No edit was made after the read.

## The defect, in its own terms
The session check requires the quote endpoint's price and the chart endpoint's price to be the same observation. The chart endpoint prints fewer decimals than some contracts trade in, so the same price fails the join and the day-change is withheld when it need not be. Measured 2026-12-04 about 20:15 ET, vendor, read-only: ZN=F quote 105.921875, chart 105.922; SR3=F 95.7125 against 95.713. ZT=F (101.81640625 against 101.8164) is rounded too but already passes the existing single-precision test, as its gap is 6 parts in 100 million. Ten other futures agreed to single precision (ES, 6E, 6J, HG, BZG27, CL, ZQ, GC, ZC, ZB). The chart field `priceHint` does not tell the printed decimals (ZN 6, ZT 8, 6J 4 against 3, 4 and 6 printed) and is not used.

## Conditions
1. A chart price that IS the quote price rounded to the decimals the chart price itself prints joins, when it prints 3 or more decimals.
2. A difference of one tick or more never joins: ES 7294.5 against 7295.5; ES 7294.75 against a chart 7295 (a chart price that merely lands on a round number is not a rounding of the quote); ZN 105.921875 against 105.906 (one 64th away).
3. The allowance never exceeds half a unit in the chart price's last printed decimal, and never exceeds 1 part in 100,000 of the price. The second limb keeps a small-priced contract with a very fine tick out: 6E quote 1.08205 against chart 1.082 stays a mismatch, although 1.082 is a 3-decimal rounding of it.
4. Only the chart side may be the coarse one (the only direction measured). A quote coarser than the chart stays a mismatch.
5. Every refusal that existed before still refuses with the same words: missing, boolean, non-numeric and non-finite prices; and every price pair the old test joined still joins.
6. A join made under condition 1 says so in `session_basis`, naming both figures, so a reader of the row can see it was not an exact match.

## Neighbours
- Ordinary: conditions 1 and 2.
- Overlap: a pair that passes the old single-precision test AND would pass the new one takes the old path, with no rounding note (condition 5).
- Wrong owner: N/A. One function, one caller (`fetch.py` line 1053 at this writing); desks' own price scripts do not call it (`grep -rn "futures_bar_session(" AGENTS FORGE PROME scripts`).
- Missing information: a chart price whose printed decimals cannot be determined (exponent form, more than 12 decimals) does not join.
- Concurrent activity: N/A. A pure function of its arguments; no state, no file.

## Known limit, stated and not fixed
A real difference smaller than half the chart's last printed decimal cannot be told from rounding with what the vendor gives. Under condition 3 that needs a contract priced above about 50 whose tick is under 0.0005; none is known in the fleet's list. If one appears, the join would pass with the two endpoints up to 0.0005 apart.

## Declared residue (2026-12-04 20:00 ET, from the result read; not fixed)
- A chart price whose last printed decimal is a zero loses it in print (105.920 prints as 105.92, two decimals), so a true rounding to it is refused. It fails closed: the change is withheld, as before this repair.
- The join is not tied to the tick: any two different observations closer than the limits join, if a price can move that finely.
- For prices under about 50 the 1-in-100,000 limb binds first, so the largest joined gap is smaller than 0.0005 there (about 0.0002 at a price of 20).
- A gap of exactly half a unit joins (105.9225 against 105.922).
