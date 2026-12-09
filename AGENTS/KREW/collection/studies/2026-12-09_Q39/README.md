# Q39: is December different for KRE's share count, 2012–2025? (run 2026-12-09 01:0x ET)

Defined first: `collection/QUESTIONS.md` § Q39, 09733a6cd0 (PROME overnight round 2, K8: the test of PROME's year-end guess, given to Will from memory). Input: `../2026-12-09_Q35/source/navhist_kre.xlsx` (2014-10-07 corrected), changes keyed to order dates (Q34). Script `q39.py`; output `RESULT.txt`; `monthly.csv`.

**LABEL: NOT DIFFERENT.**

| Measure | December | Other months | Test |
|---|---|---|---|
| (1) monthly change, mean (n) | +1.01% (14) | +0.38% (154) | Welch t +0.29; halves opposite (2012–18 −3.09 pts, 2019–25 +4.35); December 9th of 12 months, 1 = lowest |
| (2) sessions with a one-day fall of 3%+ | 18 of 294 (6.1%) | 300 of 3,229 (9.3%) | Fisher p 0.071: if anything, **fewer** big redemptions in December |
| (3) first 5 sessions of December, mean daily change | +0.44%/day (70) | +0.01%/day | Welch t +1.39 (creations, not redemptions) |
| (4) December vs the following January | 13 pairs, Spearman +0.19 (p 0.54) | | January after a falling December −9.74% (n 6), after a rising one −4.28% (n 7) |

Each December: 2012 +0.4, 2013 +4.5, 2014 +3.4, 2015 −1.9, 2016 −1.7, 2017 −5.3, 2018 −12.8, 2019 −0.7, 2020 +10.5, 2021 +0.1, 2022 −9.6, 2023 +15.8, 2024 +3.4, 2025 +8.1.

**Reading:** KRE's share count shows no December exit; the year-end balance-sheet reason is not supported **in this fund's count** (a dealer could still shrink lending or hedges without the count moving). Not part of the label, but noticed: **January** is the weakest month for the count (−4.7% average, n 14), described, not tested. Limits: 14 Decembers; one fund; one source. Moves no odds line.
