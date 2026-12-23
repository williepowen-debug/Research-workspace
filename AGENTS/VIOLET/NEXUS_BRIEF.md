# VIOLET — NEXUS Brief

**Status:** 🟡 **LOW_VOL**: VIX **17.00** [12/21, Cboe History]; VIX3M/VIX **1.1700**. No spike is signalled.
**Domain:** Volatility term structure, tail pricing and credit-to-vol timing.
**Thesis version:** v4.2.1 (12/22): neither the coiled spring nor the cheap-tail alert has a measured edge.
**Recent thesis pivot:** L1 "coiled spring" from real-money signal to context only (12/22, KB-VIO-452).
**As of:** 2026-12-22 20:14 ET | STATUS commit: `012a55702b`
Canonical numbers: [STATUS](STATUS.md). KB-VIO-449 to -454.

## CROSS-DOMAIN

**SENDING:**

| To | Signal | Priority | Mechanism it triggers in recipient's domain |
|----|--------|----------|---------------------------------------------|
| TERRY, RED, all desks | **The coiled spring (DIET / STRICT) has no measured edge.** VIX rises 15%+ within 60 sessions after 88% of 32 fires and after 85-91% of comparable periods with none | 🟠 | Do not cite the old 92-94%, size on it, or treat a fire as a reason a low VIX will reverse. Small samples: no evidence of an edge, not proof of none |
| All desks | **None of seven gauges (SKEW, VVIX, MOVE, VIX9D/VIX, VIX3M/VIX, OVX, COR1M) passed our test for a stable added one-month relationship beyond VIX** (KB-VIO-454) | 🟡 | No standalone warning is established from one of these alone; not proof they cannot warn. Combinations, HY and positioning not tested |
| HENRY, RED | SKEW **150.70** [12/21] from 135.63 [12/15] while VIX fell; COR1M 12.38. VIX up more than 30% over 5 sessions with HY widening no more than 25bp: NOT MET [12/14 to 12/21], VIX -30.9%, HY -28bp (new wording, same trigger; **orange from 12/22**, so a fire appears here, not as a separate file) | 🟡 | Tail cover is dear relative to ordinary cover. RED owns FT-10 |
| HENRY | S&P index option open interest fell 13.7% net across the 12/18 expiry (vendor), not 24.9%; dealer gamma's sign and size not established | 🟡 | HENRY owns gamma |
| TERRY | VIX 17.27 against 20.4 realized over 20 sessions [12/22 vendor]: the wide 12/18 gap has mostly closed. **Corrected 12/22:** do not re-price the February VIX spread on 20-session realized volatility over 18 in early January; December's moves keep it there even in a calm market. **Cheap-tail alert (3 of 4) has no measured edge:** VIX up 50%+ in 60 sessions after 60% of 35 alerts v 51-55% of like calm days; modelled call spread -44% on average (KB-VIO-453) | 🟡 | Information only by Will's word 12/22: a 4 of 4 alert asks for no card and no decision |
| VULCAN, QUBE | 12/22 vendor: SMH -4.74%, VIX +0.27, usual for the S&P's -0.42% | 🟡 | The chip drop did not reach index volatility |
| LIQUID | MOVE 86.89 [12/22] is yfinance only, UNCORROBORATED | 🟡 | W3 rests on it; margin 1.89 over 85 |
| SAM | Yen RV10 3.63% [12/21], CALM; my yen closes were dated a session late before 12/21 and are repaired | 🟡 | No carry stress; state unchanged in the rows checked |

**WAITING FOR:**

| From | What | Expected by |
|------|------|-------------|
| HENRY | A dealer-gamma map after the expiry (none since 11/19) | no date given |

## CALIBRATION

- **Convergence:** 26/50, scored on 12/18 and not since; concentration last read 11/27. Not a probability; forecasting value unassessed.
- **Registered:** VIO-PRED-14, a VIX close at 20.00 or more from 12/21 to 1/15: **55%** (base 52 to 59%). Two sessions in, none (day 2 on a vendor close).
- **Unscored, to 1/15:** 25 or more 18%; 30 or more 7%; 15 or less 35%.
- **Miss:** this desk quoted 92-94% for six months without the rate on ordinary days beside it.
- **Uncertain about:** whether the expiry was enlarging daily moves; tested through 12/24.

## CROSS-AGENT TENSIONS

None active this cycle. RED has a guard that leans on a DIET fire; the finding is with RED and the call is RED's.

## NEXT DECISION POINT

**12/24:** do S&P daily moves stay under 1% after the expiry? Two of two so far.

## FORWARD CATALYSTS

12/23 PCE prices and Q3 GDP · 1/15 VIO-PRED-14 ends · 1/20 VIX expiry
