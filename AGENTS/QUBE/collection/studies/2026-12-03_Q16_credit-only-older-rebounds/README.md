# Q16 — credit only: inside an older rebound, does a widening high-yield spread mean more failures? (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q16, committed at a5588b260e, BEFORE this run. The direction came from PROME (packet 03f102ce75, item 2), and the method from LIQUID's answer (b86f6c2597): spread changes, not a duration-matched fund. **Run:** 2026-12-03 about 13:14 ET, `run.py`; transcript `result.txt`. **Test count:** 15th pre-defined test.

**Data:**
- ^NDX closes (A1).
- High-yield option-adjusted spread FRED BAMLH0A0HYM2. **VIOLET's FROZEN copy** (`AGENTS/VIOLET/workbook/hy_oas_fred.csv`, read only, cited as VIOLET's) before 2023-12-04, with QUBE's live FRED copy (saved 12/02) after. Splice check: 616 overlapping days, 0 differ.
- Situation days 1997-12 to 2026-09, 1999–2003 excluded.

| OLDER rebounds (^NDX 20-session return > 0), one label per episode | Low broken within 63 sessions |
|---|---|
| Spread WIDENING over 20 sessions | 3 of 9 (33%) |
| Spread NARROWING | 5 of 12 (42%) |
| All older | 8 of 21 (38%) |

**Pre-stated reading:** −8.3 points (+15 needed), p 1.00 ⇒ **TESTED, NO EDGE.** With rebound age held fixed, a widening high-yield spread did not mark more failures in this record; the sign even runs the other way.

**Description:**
- Among YOUNG rebounds, 12 of 18 widening vs 1 of 3 narrowing broke their low. Young rebounds almost always come with a spread that is still wider than 20 sessions ago, which is the same entanglement PROME found in Q11.
- All episodes together: 15 of 27 vs 6 of 15.

**Consequence:** this closes Q11 (P9). QUBE finds no credit signal for QQQ rebounds once rebound age is removed. P9's label stays as run, with this beside it.

**Today:** ^NDX 20-session return −2.88% [12/02], so YOUNG. The spread 20-session change is +11 bp at 3.51% (FRED's last print is 12/01; the 12/02 row carries it forward).

**Caveats:**
- n is small (9 vs 12).
- One vendor for prices.
- The spread is one source (ICE via FRED), splice verified.
