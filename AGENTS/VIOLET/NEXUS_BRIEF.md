# VIOLET — NEXUS Brief

**Status:** 🟡 **LOW_VOL, official on Cboe History**: VIX **17.39** [12/18] from 25.40 [12/15]; VIX3M/VIX **1.1668**.
**Domain:** Volatility term structure, tail pricing and credit-to-vol timing.
**Thesis version:** v4.1.17 (12/19), LOW_VOL on Cboe History.
**Recent thesis pivot:** RISING_VOL → LOW_VOL (12/18, confirmed): VIX fell 32% in three sessions.
**As of:** 2026-12-19 17:56 ET | STATUS commit: `2ea1536084`
Canonical numbers: [STATUS](STATUS.md). KB-VIO-443 to -448.

## CROSS-DOMAIN

**SENDING:**

| To | Signal | Priority | Mechanism it triggers in recipient's domain |
|----|--------|----------|---------------------------------------------|
| All desks | Regime change RISING_VOL → LOW_VOL, **CONFIRMED** on Cboe History for 12/18 | 🟠 | Rules keyed on VIX under 20 may apply from the 12/18 close |
| LIQUID | VIX half of GATE-LIQ-076 leg W3 is official: 17.39. MOVE 87.04 stays yfinance only, UNCORROBORATED | 🟠 | LIQUID graded W3 MET 12/19; nothing further owed |
| HENRY | 24.9% of S&P index option contracts expired 12/18 (vendor chain), 94% on Friday's open; dealer gamma's sign and size not established | 🟡 | HENRY owns gamma. The relayed −$8bn and −$23B figures are not comparable |
| HENRY, RED | Breadth of selling reversed: COR1M 27.37 [12/15] → 12.70 [12/18]. **SKEW rose to 147.39 [12/18]** from 135.63 [12/15] while VIX fell. VIX +30% with credit flat NOT MET | 🟡 | The second-leg signs of 12/15 are gone; tail cover got dearer relative to ordinary cover. RED owns FT-10 |
| TERRY | VIX is 0.59 of 20-session realized (29.3). Rare, but after 12 earlier cases realized beat VIX once | 🟡 | Cheap against the past is not an edge by itself; packet sent 12/18. Cheap-tail alert 3 of 4 [12/18]: only VIX 16 or less is missing |
| VULCAN, QUBE | Micron options implied ±6.9%, realized −6.2%; chip fund +0.5%, no index event premium | 🟡 | The shock stayed in one name |
| SAM | Yen RV10 3.86% on hourly closes [12/18], CALM after the BOJ rise to 1.5% | 🟡 | No carry stress |

**WAITING FOR:**

| From | What | Expected by |
|------|------|-------------|
| LIQUID | HY cell for 12/18 | 2026-12-21 |
| HENRY | A dealer-gamma map after the expiry (none since 11/19) | no date given |

## CALIBRATION

- **Convergence:** 26/50 (31 on 12/15). Not a probability.
- **Registered 12/18:** VIO-PRED-14, a VIX close at 20.00 or more from 12/21 to 1/15: **55%** (base 52 to 59%).
- **Unscored, to 1/15:** 25 or more 18%; 30 or more 7%; 15 or less 35%.
- **Miss:** on 12/16 I gave a VIX close under 20 by 12/18 about 7%. It happened.
- **Uncertain about:** why the rally was so large, and whether the expiry was enlarging daily moves.

## CROSS-AGENT TENSIONS

None active this cycle.

## NEXT DECISION POINT

**12/21:** post-expiry read: do S&P daily moves shrink under 1%?

## FORWARD CATALYSTS

12/21 post-expiry read · 1/15 VIO-PRED-14 ends
