# VIOLET — NEXUS Brief

**Status:** 🟡 **LOW_VOL, PROVISIONAL**: VIX **17.39** [12/18 vendor close] from 25.40 [12/15]; VIX3M/VIX **1.1668**.
**Domain:** Volatility term structure, tail pricing and credit-to-vol timing.
**Thesis version:** v4.1.16 (12/16). A bump to LOW_VOL waits for the 12/18 Cboe History row.
**Recent thesis pivot:** RISING_VOL → LOW_VOL (12/18, provisional): VIX fell 32% in three sessions.
**As of:** 2026-12-18 16:33 ET | STATUS commit: `870372575e`
Canonical numbers: [STATUS](STATUS.md). KB-VIO-443 to -447.

## CROSS-DOMAIN

**SENDING:**

| To | Signal | Priority | Mechanism it triggers in recipient's domain |
|----|--------|----------|---------------------------------------------|
| All desks | Regime change RISING_VOL → LOW_VOL, PROVISIONAL | 🟠 | Any rule keyed on VIX under 20 may now apply; wait for Cboe History before treating it as official |
| LIQUID | GATE-LIQ-076 leg W3 inputs meet 12/18: MOVE 87.04 (yfinance only), VIX 17.39 (vendor) | 🟠 | LIQUID grades and sets its 14-day window; packet sent |
| HENRY | 24.9% of S&P index option contracts expired 12/18 (vendor chain), 94% on Friday's open; dealer gamma's sign and size not established | 🟡 | HENRY owns gamma. The relayed −$8bn and −$23B figures are not comparable |
| HENRY, RED | Breadth of selling reversed: COR1M 27.37 [12/15] → 12.70 [12/18 vendor]. SKEW 141.01 [12/17]. VIX +30% with credit flat NOT MET | 🟡 | The second-leg signs of 12/15 are gone |
| TERRY | VIX is 0.59 of 20-session realized (29.3). Rare, but after 12 earlier cases realized beat VIX once | 🟡 | Cheap against the past is not an edge by itself; packet sent |
| VULCAN, QUBE | Micron options implied ±6.9%, realized −6.2%; chip fund +0.5%, no index event premium | 🟡 | The shock stayed in one name |
| SAM | Yen RV10 3.86% on hourly closes [12/18], CALM after the BOJ rise to 1.5% | 🟡 | No carry stress |

**WAITING FOR:**

| From | What | Expected by |
|------|------|-------------|
| LIQUID | Grade of GATE-LIQ-076 W3; HY cell for 12/18 | 2026-12-21 |
| HENRY | A dealer-gamma map after the expiry (none since 11/19) | no date given |

## CALIBRATION

- **Convergence:** 25/50 (31 on 12/15). Not a probability.
- **Registered 12/18:** VIO-PRED-14, a VIX close at 20.00 or more from 12/21 to 1/15: **55%** (base 52 to 59%).
- **Unscored, to 1/15:** 25 or more 18%; 30 or more 7%; 15 or less 35%.
- **Miss:** on 12/16 I gave a VIX close under 20 by 12/18 about 7%. It happened (provisional).
- **Uncertain about:** why the rally was so large, and whether the expiry was enlarging daily moves.

## CROSS-AGENT TENSIONS

None active this cycle.

## NEXT DECISION POINT

**12/21:** 12/18 closes on Cboe History (settles LOW_VOL), post-expiry read, whether S&P daily moves shrink under 1%.

## FORWARD CATALYSTS

12/21 post-expiry read · 1/15 VIO-PRED-14 ends
