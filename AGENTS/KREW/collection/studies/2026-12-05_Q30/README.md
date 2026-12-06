# Q30: KRE put open interest on the first calm day after the record put day (12/03 close to 12/04 close)

**Run:** 2026-12-05 21:58 EST (`date`), KREW in Will's window ("ok go ahead with both", 21:51 ET). Definition: `collection/QUESTIONS.md` § Q30, committed e527caa129 on 2026-12-04 17:36 ET, before this file was fetched. Script `q30.py`; output `RESULT.txt`.

**Data:** OCC series search for KRE, read 2026-12-05 21:56 ET by `options/build.py --fetch` (one plain-curl request), folder `options/2026-12-04_2/`. Compared line by line with the 12/03-close file in `options/2026-12-04/`. Standard symbol KRE only; the non-standard `2KRE` lines are kept out (see the correction below). Expiries on or before 12/04 are left out of both sides.

**Vintage check first (as the definition requires):** the new file is the 12/04 close. 257 of the 286 lines that traded on 12/04 differ from the 12/03-close file; recorded in `options/history/oi_vintage.tsv`.

## Result

| Measure | 12/03 close | 12/04 close | Change | State (thresholds fixed 12/04) |
|---|---:|---:|---:|---|
| M1: all KRE puts expiring after 12/04 | 1,843,184 | 1,887,548 | **+44,364** | **FLAT** (BUILD needs +50,000) |
| M2: expiries 12/11 to 1/15, strikes $62–66 | 326,821 | 344,440 | **+17,619** | **SHORT-DATED BUILD** by the letter (+15,000 or more) |

**The informed-bet sign (BUILD and SHORT-DATED BUILD together): does NOT show.** By the mapping fixed on 12/04: no odds line moves (rung 3, weight 0); no ASK to REGINALD; the informed reading is recorded as weakened (FLAT). The state goes to TERRY as context.

**Descriptive (not graded):** OCC put volume on 12/04 was 103,581 (calls 25,527; put/call 4.06), so about 43% of the day's put volume became new open positions, the same share as on 12/03. The build was spread out. Biggest by expiry: January 15 2027 +15,402, Sept 2027 +5,657, Dec 31 +5,871, Dec 11 +4,865. Biggest lines: Mar-27 $60 +4,409, Jan-27 $56 +3,674, Dec-31 $70 +3,419, Sep-27 $50 +3,285, Jan-27 $66 +3,055. Biggest fall: Dec-18 $67 -5,686. So puts kept building on a calm day, more slowly than on 12/03, and not concentrated in short-dated near-the-money lines.

## Correction found in this run (to OBS-KRW-078 and to this question's own reference figure)

The 12/04 hand read of the 12/03 open interest put the non-standard `2KRE` January 15 2027 $66 put (15,000 contracts, first listed in the 12/03 file, with an equal call line) in place of the standard KRE line (23,041). So **"January $66 puts closed -8,012" was wrong: the standard line rose by 29.** January $68 puts did close (-12,269). The "roll down and out" reading now rests on the $68 line alone. Recomputed by script (standard symbol, expiries after 12/03): puts 1,734,867 to 1,864,579 (**+129,712**; the hand figure was +129,427), calls +21,250 (hand +37,893). By expiry: Mar-27 +53,538, Jan-27 +31,189, Dec-18 +15,436, May-27 +11,406. Q30's own reference ("on 12/03 this bucket changed +30,259 to 341,821 open") carried the same error: it is **+38,271 to 326,821**. Half of that is 19,136, so the +15,000 threshold set on 12/04 sits below "half the 12/03 change"; 12/04's +17,619 is a SHORT-DATED BUILD by the number written, not by the reasoning beside it. The verdict does not depend on this: M1 is FLAT, so the sign does not show either way.

## Limits

One day; thresholds are judgment, not ranked against an open-interest history (KREW holds four OCC files). Open interest counts both sides of a contract: a market maker's hedge and an investor's bet look the same. Grade: SEEN only.
