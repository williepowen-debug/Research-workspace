# Coiled-spring (DIET/STRICT, KB-VIO-036/067) check on the 12/01 close, and when it could arm

**Written:** 2026-12-02 15:17 ET (from `date`; checked 15:18), VIOLET. Basis: `workbook/VX_DAILY.tsv` SETTLE rows (Cboe History through 12/01), `workbook/DIET_COILED_SPRING.csv` (83 fire days 2012 to 2026), Cboe VIX/VIX3M History pulled 10:02 ET 12/02 (holiday phantom prints dropped from 2009-09-18 on). KB-VIO-418.

**Why this exists:** at 15:02 ET I told Will the setup "matches the coiled spring" on its look (SKEW 152.58, VIX under 20, HY 351, 10Y 5.05). Measured, the registered trigger is NOT met. This note replaces that framing.

## 1. Trigger on the last three SETTLE closes (20 sessions back)

Rule: DIET = SKEW change ≥ +10, VIX ≤ −2, VVIX ≤ −10 over 20 sessions; STRICT = +10 / −5 / −15.

| Close | Base date | ΔSKEW | ΔVIX | ΔVVIX | DIET | STRICT |
|---|---|---:|---:|---:|---|---|
| 11/27 | 10/29 | −5.13 | +6.61 | +9.83 | no | no |
| 11/30 | 10/30 | −1.30 | +2.54 | −5.52 | no | no |
| 12/01 | 11/02 | −0.20 | −1.89 | −20.54 | no | no |

SKEW was already about 150 to 153 in early November and stayed high through the spike, so its 20-session change is about zero.

## 2. When it could arm if 12/01 levels hold (SKEW 152.58, VIX 19.26, VVIX 89.93)

| Session after 12/01 | Date | Base date | Needs SKEW ≥ | VIX ≤ | VVIX ≤ | All three met at 12/01 levels |
|---:|---|---|---:|---:|---:|---|
| 11 | Wed 12/16 | 11/17 | 155.11 | 23.46 | 111.28 | no (SKEW) |
| 12 | Thu 12/17 | 11/18 | 152.84 | 22.56 | 108.37 | no (SKEW, by 0.26) |
| 13 | Fri 12/18 | 11/19 | 150.86 | 26.44 | 117.10 | **yes** |
| 14 | Mon 12/21 | 11/20 | 148.84 | 33.89 | 128.03 | **yes** |
| 15 | Tue 12/22 | 11/23 | 150.37 | 24.62 | 107.36 | **yes** |

Earliest arming about **12/17 to 12/18**, if SKEW holds at about 151 to 153 and VIX stays under about 22 to 26. The VIX and VVIX legs are close to automatic once the spike sits in the base window; **SKEW is the deciding condition.** Session count uses the NYSE calendar (no holiday in the range).

## 3. Does a post-spike arming behave like the backtest?

⚠️ **Rates in this section are WITHDRAWN 2026-12-22 (KB-VIO-450):** on Cboe History the post-spike figures are 81% and 26%, no better than matched no-signal days. See `research/2026-12-22_coiled-spring/READ.md`.

Split of the 83 backtest fire days by the highest VIX close in the 25 sessions before the fire (covers the 20-session base window):

| Fire days | n | Median 60-day forward VIX peak | Peak ≥ +15% | Peak ≥ +50% |
|---|---:|---:|---:|---:|
| No VIX close ≥ 30 in prior 25 sessions (slow build) | 59 | +86.8% | 95% | 73% |
| VIX close ≥ 30 in prior 25 sessions (post-spike) | 24 | +29.0% | 67% | 38% |

⚠️ Fire days, not episodes: overlapping days cluster (12 of the 24 post-spike days are 2020 and 2022). Post-spike episodes: Mar 2018, Jan 2019, Apr to May 2020, Jul 2020, Mar to Apr 2022, Aug to Sep 2024, May 2025, Apr 2026 (forward window incomplete). About 8 episodes. Direction is clear, the exact rates are not.

**Reading:** an arming in mid-December would be the weaker, post-spike kind. The thesis's 92 to 94% "≥ +15%" figure is the all-fires rate and overstates this case.

## Forward view (unscored)

- Trigger arms (DIET or STRICT) on a close between 12/16 and 12/22: about **40%**. Needs SKEW to hold above about 151 for two more weeks; SKEW's 20-day range since 11/03 is 138.84 to 153.55.
- If it arms: VIX 60-day peak ≥ +15% from the arming close, about 2 in 3 on the post-spike split.
- What would change it: SKEW trading under 148 into 12/18 (the requirement on the arming dates is about 149 to 151, a level on the day, not a running condition); VIX back over 26 (VIX leg fails and the spike restarts).
