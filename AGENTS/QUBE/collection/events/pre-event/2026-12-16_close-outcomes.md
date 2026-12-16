# What each 12/16 QQQ close means, written before the close (D:L1667)

**Written before the 12/16 close** (stamp at the foot). No grade here. Base: the settled 12/15 close **626.53** [Yahoo daily bar]. Intraday at 14:26 ET: 639.49, +2.07% (vendor; not a close). Read the settled 12/16 daily bar Close at or after 16:15 ET, two decimals. Every level below already exists in the card, the ledgers or `THESIS.md`; none is new.

## 1. One table, by where QQQ closes

| 12/16 close | Card (TERRY grades) | DAY bands 0051 straddle / 0052 VXN / 0053 RV20 / 0054 RV252 | Zone CM-QUB-005 | Anything else |
|---|---|---|---|---|
| 672.16 or higher | **VOID (up)** | all four OUTSIDE-UP | no break; session 4 of 5 | QUB-04 HIT |
| 664.01 to 672.15 | nothing (above the band) | all OUTSIDE-UP | same | over ~657 once; zone CM-QUB-004 (661.73 to 670.01) MET if inside it |
| **652.00 to 664.00** | **TRIGGER** (any such close is above 626.53). Entry is Thu 12/17 only, while QQQ is green, at a broker debit of $4.85 or less | all OUTSIDE-UP | same | a close over ~657 is the first of the two the repair line needs; zone CM-QUB-004 MET from 661.73 |
| 642.71 to 651.99 | nothing | all OUTSIDE-UP | same | none |
| 639.18 to 642.70 | nothing | RV20 INSIDE; other three OUTSIDE-UP | same | none |
| 638.23 to 639.17 | nothing | VXN, RV20 INSIDE; straddle, RV252 OUTSIDE-UP | same | none |
| 636.00 to 638.22 | nothing | only RV252 OUTSIDE-UP | same | none |
| 621.34 to 635.99 | nothing | all four INSIDE | same | none |
| 617.07 to 621.33 | nothing | all four INSIDE | **BROKE today**: write the row today, not Thursday | none |
| 614.84 to 617.06 | nothing | only RV252 OUTSIDE-DOWN | BROKE | none |
| 613.89 to 614.83 | nothing | RV252, straddle OUTSIDE-DOWN | BROKE | none |
| 610.36 to 613.88 | nothing | only RV20 INSIDE; other three OUTSIDE-DOWN | BROKE | under 611.50: CM-QUB-002 is MET |
| 608.46 to 610.35 | nothing | all OUTSIDE-DOWN | BROKE | CM-QUB-002 MET |
| exactly 608.45 | **not void** (the card needs under 608.45) | all OUTSIDE-DOWN | BROKE | QUB-03 and QUB-05 HIT (their line is at or under) |
| under 608.45 | **VOID (down)** | all OUTSIDE-DOWN | BROKE | QUB-03, QUB-05 HIT; zone CM-QUB-006 MET from 600.41 to 608.45; under 600.41 the view is re-cut |

- **Trigger or void: tell PROME and TERRY the same minute.** The voids apply only because nothing has been filled (no order is reported).
- The script grades the bands on the unrounded percentage; these edges are the cent values that percentage gives.
- If the vendor close is within $0.20 of any edge, check a second source before saying anything (the two displays differed by $0.19 on 12/15).

**Odds of a trigger today:** about 1% to 5% as of last night's close (normal arithmetic, straddle and RV20 bands). From 639.49 at 14:26 ET it needs another 1.96% by the bell: about 2%, rough.

## 2. Thursday 12/17: the CM-QUB-005 outcome row (zone 627.61 to 635.77)

MET first on 12/10 (632.60). The test: no close more than 1.0% under 627.61, which is 621.3339, through the fifth session after. **A close of 621.33 is itself a break; 621.34 is not.**

| 12/16 close | 12/17 close | Row to append |
|---|---|---|
| 621.33 or lower | any | `TESTED-BROKE 2026-12-16 close <x>`, written 12/16 |
| 621.34 or higher | 621.33 or lower | `TESTED-BROKE 2026-12-17 close <x>` |
| 621.34 or higher | 621.34 or higher | `TESTED-HELD 2026-12-17 close <x>` (a close above the zone also counts as held) |

HELD would say only that buyers defended the old resistance for five sessions. It moves no odds line.

## 3. What the close does to the odds (direction only; rule v1 sets the numbers)

A close near 640 with ^VXN near 31 looks most like the 12/11 anchor (640.57 at 31.02): then, 30% for 608.45 by 12/31, 30% for 672.16 by 12/31, 50% for the 1/15 line and 55% for 608.45 by 2/25. With three sessions fewer, the two 12/31 lines would come out somewhat lower. A close back under about 630 leaves them near v7.

## 4. After 16:15 ET, in order

1. `fetch.py price QQQ` and a yfinance daily bar; compare; read the card column above; same-minute message if TRIGGER or VOID.
2. Positioning: `gamma_flip.py` without `--publish`, spot = the settled close, into `collection/positioning/2026-12-16_close/`. Options snapshot: `options_daily.py`.
3. `routine.py --append` (from about 16:30 ET, when ^VXN has posted). Then `expected_move.py --grade`, then `--write`.
4. Stack: `build_stack.py --out AGENTS/QUBE/collection/stack/2026-12-16 --events NEUTRAL`, citing `EVENTS_VOTE.md` in that folder, after one check for a newer VULCAN grade.
5. `base_odds.py` with 10 sessions to 12/31, 20 to 1/15 and 47 to 2/25; THESIS; the view; STATUS; packet.

**Written:** 2026-12-16 14:28:25 EST (`date`)
