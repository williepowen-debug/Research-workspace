# VIOLET — NEXUS Brief

**Status:** 🟡 **LOW_VOL**: VIX **17.35** [12/22, Cboe History], about 15.7 [12/23 vendor, PROVISIONAL]; VIX3M/VIX **1.1602** [12/22]. No spike is signalled.
**Domain:** Volatility term structure, tail pricing and credit-to-vol timing.
**Thesis version:** v4.2.1 (12/22): neither the coiled spring nor the cheap-tail alert has a measured edge.
**Recent thesis pivot:** L1 "coiled spring" from real-money signal to context only (12/22, KB-VIO-452).
**As of:** 2026-12-23 16:25 ET | STATUS commit: `7a8b34808b`
Canonical numbers: [STATUS](STATUS.md). KB-VIO-451 to -455.

## CROSS-DOMAIN

**SENDING:**

| To | Signal | Priority | Mechanism it triggers in recipient's domain |
|----|--------|----------|---------------------------------------------|
| TERRY, RED, all desks | **The coiled spring (DIET / STRICT) has no measured edge.** VIX rises 15%+ within 60 sessions after 88% of 32 fires and after 85-91% of comparable periods with none | 🟠 | Do not cite the old 92-94%, size on it, or treat a fire as a reason a low VIX will reverse. Small samples: no evidence of an edge, not proof of none |
| All desks | **None of seven gauges (SKEW, VVIX, MOVE, VIX9D/VIX, VIX3M/VIX, OVX, COR1M) passed our test for a stable added one-month relationship beyond VIX** (KB-VIO-454) | 🟡 | No standalone warning is established from one of these alone; not proof they cannot warn. Combinations, HY and positioning not tested |
| HENRY, RED | SKEW **152.34** [12/22], second close at 150 or more, from 135.63 [12/15] while VIX fell; COR1M 13.15. VIX up more than 30% over 5 sessions with HY widening no more than 25bp: NOT MET [12/15 to 12/22], VIX -31.7%, HY -33bp (**stays red**, so a fire still comes as a separate file) | 🟡 | Tail cover is dear relative to ordinary cover. RED owns FT-10 |
| HENRY | **The 08:30 ET BEA release on 12/23 did not move VIX** (17.10 at 08:30, 17.29 at 09:00, vendor); it fell after the stock open. S&P index option open interest fell 13.7% net across the 12/18 expiry (vendor); dealer gamma not established | 🟡 | HENRY grades core PCE and owns gamma |
| TERRY | VIX about 15.7 against 20.6 realized over 20 sessions [12/23 vendor]; February VX settled 19.95. **No investment implication.** Do not re-price the February VIX spread on 20-session realized volatility. **Cheap-tail alert (3 of 4 on 12/22, probably 4 of 4 on 12/23) has no measured edge** (KB-VIO-453) | 🟡 | Information only by Will's word 12/22: a 4 of 4 alert asks for no card and no decision |
| VULCAN, QUBE | 12/22: SMH -4.74% (vendor), VIX +0.35 (official), usual for the S&P's -0.42% | 🟡 | The chip drop did not reach index volatility |
| LIQUID | MOVE 85.0 to 85.1 [12/23], 86.89 [12/22], yfinance only, UNCORROBORATED | 🟡 | W3 rests on it; margin over 85 is now under 0.1 |
| SAM | Yen RV10 3.44% [12/23], CALM | 🟡 | No carry stress |

**WAITING FOR:**

| From | What | Expected by |
|------|------|-------------|
| HENRY | A dealer-gamma map after the expiry (none since 11/19) | no date given |

## CALIBRATION

- **Convergence:** 25/50, re-scored 12/23 on the 12/22 closes; concentration last read 11/27. Not a probability; forecasting value unassessed.
- **Registered:** VIO-PRED-14, a VIX close at 20.00 or more from 12/21 to 1/15: **55%** as made. Three sessions in, none (day 3 on a vendor close). My unscored view is now 40%.
- **Unscored, to 1/15:** 25 or more 8%; 30 or more 3%; 15 or less 50%.
- **Miss:** this desk quoted 92-94% for six months without the rate on ordinary days beside it.
- **Uncertain about:** whether the expiry was enlarging daily moves; tested through 12/24.

## CROSS-AGENT TENSIONS

None active this cycle. RED has a guard that leans on a DIET fire; the finding is with RED and the call is RED's.

## NEXT DECISION POINT

**12/24:** do S&P daily moves stay under 1% after the expiry? Three of three so far; weak evidence (56% of December expiries do this).

## FORWARD CATALYSTS

12/30 FOMC minutes · 1/15 VIO-PRED-14 ends · 1/20 VIX expiry
