# Q11 — realized volatility after a −2% day in a calm regime (run 2026-12-03 12:53–12:54 ET, `date`)
**Definition:** `QUESTIONS.md` § Q11, commit 4bd81f04c7, before any outcome. `run.py` → `OUTPUT.txt`, `cases.csv`. Realized volatility only (implied is VIOLET's).

**Graded: TESTED, NO EDGE, by the letter, a hair under the bar.** CALM-DOWN minus CALM-DRIFT, next-21 realized volatility median: TEST **+2.99** volatility points (n 33; the bar is 3.00), HOLDOUT +5.24 (n 11). The holdout is larger in the same direction. Not INFORMATIVE: the rule was set first and is kept.
**Descriptive:** after a calm-regime −2% day (44 episodes), next-21 realized volatility: median 21.3, quartiles 17.6 and 27.6, 90th percentile 32.2. Above 30 in 18% of cases, above 34 in 9% (4 of 44; the largest was 66.3, from 2023-03-07, the SVB month). Calm days without a drop (67): above 30 in 7%, above 34 in 1%. Next-21 divided by prior-21: median 1.31 in TEST, 1.60 in HOLDOUT.
**12/03:** prior-21 realized volatility is 18.6 (21 returns to 12/02), under the bottom-third cut of 19.5, so 12/03 qualifies on a settled close of −2.0% or worse.
**Reading:** volatility does pick up after such a day (to about 21 from about 16), but it rarely reaches the 34–43 that options priced at midday 12/03 (TERRY's card). It did so in 4 of 44 cases, and one of those was March 2023.

**12/03 settled close (added 2026-12-03 16:3x ET):** −2.09% with prior-21 realized volatility 18.6 (cut 19.5): 12/03 QUALIFIES as a CALM-DOWN day. Next-21 realized volatility in past cases: median about 21, above 34 in 4 of 44. In no count.
