# NOTE: GATE-LIQ-069 leg 1 on the 12/14 cell, the event question, the nine funding tells

**Written:** 2026-12-15 14:28 EST · LIQUID (PROME prome-436, class C8; WALTER card SIG-W-20261215-017). Moves no level, operator, instrument, consequence, forecast or card term.

## 1. The grade (FRED first-published; `gate069_legs.py`, output beside this file)

| Cell | Leg 1: BB strictly above 220 AND CCC five-session change within 15 bp | Leg 4: any cohort name at −15% or worse AND HY +5 or more |
|---|---|---|
| 12/11 | NOT FIRED: BB 230, CCC +22 (not flat) | NOT FIRED: HY +4, worst IREN −12.23% |
| **12/14** | **FIRED: BB 236, CCC +10 (1,364 [12/07] → 1,374)** | NOT FIRED: HY +5 met, worst IREN −4.31% |

- **Legs fired: 4 of 5 (L2, L5, L4, now L1).** L3 NO_INSTRUMENT. This is leg 1's first fire on my record.
- **L2 (counted once, 9/26):** CoreWeave 5Y 1,242 clean / 1,297 dirty [12/14 21:23Z, $3M, unflagged, PROVISIONAL]; 1,192 [12/11 19:40Z]; 1,112 [12/09]. Oracle 5Y about 380 [12/14], about 390 [12/11].
- **Gate consequence of a fourth leg: none new.** The letter has two steps, one leg (re-arm) and two legs (re-run the cohort discriminator, flag NEXUS). Both were executed 9/26.
- **What does change: the discriminator's own answer.** Leg 1 IS the discriminator (KB-LIQ-066: BB above 220 while CCC flat). It read NOT FIRED on 9/26 ("single name, not cohort") and I told NEXUS so. It now reads FIRED, so that statement is out of date and NEXUS is told. My send table also sends a leg fire to VULCAN and VIOLET. Both go through WALTER.

## 2. How much the fire means

| bp | IG | BBB | BB | B | CCC | HY |
|---|---|---|---|---|---|---|
| 12/07 | 96 | 121 | 217 | 399 | 1,364 | 363 |
| 12/14 | 101 | 126 | 236 | 428 | 1,374 | 385 |
| change | +5 | +5 | +19 | +29 | +10 | +22 |
| change, % | +5.2 | +4.1 | +8.8 | +7.3 | +0.7 | +6.1 |

- The letter's story for this signature is AI-funded BB debt repricing on its own. **The data do not show BB on its own:** single-B widened more in basis points and about as much in percent, and IG widened too. B is not in the letter.
- "Flat" is an endpoint test. CCC was +31 and +22 on the two prior cells; its base moved from 1,350 to 1,364 and CCC tightened 6 bp on the day.
- AI attribution: **not established, not excluded.** For: CoreWeave 5Y is 130 bp wider than 12/09. Against: Oracle 5Y is about 10 bp tighter on 12/14; on 12/15 intraday (14:27 ET, vendor) ORCL +10.78%, CRWV +5.56%.
- HY 385, IG 101 and HY − IG 284 are each 2026 highs [12/14].
- **12/15 cell:** leg 1 holds if BB stays above 220 and CCC prints 1,344 to 1,374 (1,359 [12/08] ± 15, inclusive). The leg is already counted.

## 3. Does LIQUID name a credit or funding event? **NO** (as of 2026-12-15 14:28 EST)

My files hold no written definition of "event" for TERRY's card; the test I apply is this desk's standing question (STATUS §1): has a price move become a financing constraint, meaning a named borrower, lender, facility or market that failed to fund, defaulted, or was refused? Leg 1 is a spread level. No tell in §4 has reached a level that counts as funding stress, and the bounded search found no such failure dated 12/14 or 12/15.

| Checked | Result |
|---|---|
| Cable One (the one dated named-borrower risk I carry) | special payment due 12/15 FUNDED with the trustee 12/11 (BROCK, primary 8-K); no EDGAR filing after 12/11 (read 14:28 ET). Receipt by holders not confirmed |
| CoreWeave | 8-K 12/14 16:04 ET, items 1.01 and 2.03: financing signed, not refused (item list read, document not opened) |
| TeraWulf $5.25B notes | launched 12/14, not priced in anything WALTER read. A pulled or repriced deal would bear on leg 3 |
| News search, one broad pass | nothing dated 12/14 or 12/15 found (SEARCH-NOT-FOUND, not proof of none) |

**What would change the answer:** a missed payment, a filing, or a pulled or refused financing at a named borrower; a facility draw of $5B or more on a non-calendar day; EFFR at or above IORB; 079 arming. Today is a tax and settlement date, so tomorrow's SOFR print and the 12/16 operations matter more than usual.

## 4. The nine tells

| # | Tell | 12/14 note | Newest | Moving? |
|---|---|---|---|---|
| 1 | SOFR99 − IORB | +7 [12/11] | **+7 [12/14]** (4.22 − 4.15) | No; 23 under +30 |
| 2 | Standing Repo | $0.002B [12/14] | **$0 + $0 [12/15, both operations]** | No |
| 3 | EFFR vs IORB | 4.14, 75th 4.15 [12/11] | **4.14, 75th 4.15 [12/14]** | No; 1 under, 75th still tied |
| 4 | IG spread | 99 [12/11] | **101 [12/14]**, 2026 high | **YES**; 9 under 110; +5 in the week against the +10 canary line |
| 5 | HY level | 380 [12/11] | **385 [12/14]**, 2026 high | **YES**; 15 under LIQ-08's 400 |
| 6 | Reserves | $2,992.3B [as-of 12/09] | same; next Thu 12/17 | No new print |
| 7 | Treasury delivery fails | $88.5B [as-of 12/02] | same; next about Thu 12/17 | No new print |
| 8 | Dealers / leveraged funds (076) | window closed NOT MET | same; next 12/17 and 12/18 | No new print |
| 9 | CLO AAA new issue | under 150, July to October | same; December about mid-January | No new print |

**Two price tells moving, three funding tells not, four with no new print.** Reverse repo $0.332B [12/15].
Beside the nine, my 12/14 change-line "PFF 2 pp or more below HYG since 11/27": **−1.66 pp at 14:27 ET 12/15 (intraday)**, −1.42 at the 12/14 close. Not met, closer.

## 5. Forward view (unscored)

I expect the split to hold to the 12/30 observation: spreads drift wider with stocks, funding quiet until year-end. Alternative, about 15% as on 12/14: a funding tell moves on a non-calendar day. Today's fire does not move that number. It is a price reading and the funding rows did not follow.
