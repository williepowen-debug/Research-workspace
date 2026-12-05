# Q32: is Q31's effect more than volatility? (Q27's method)

Definition: `collection/QUESTIONS.md` § Q32, committed e429af2db0 (2026-12-04 21:21 ET) before any volatility-matched rate was computed. Run: `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-04_Q32/run.py`. Output `RESULT.txt`; cases `cases_*.csv`.

**Result:** MA10 DOWN TESTED, INFORMATIVE: 37 hits against 22.44 volatility-matched expected, z +3.39; 1990–2026 12.5% against 6.1% (odds ratio 2.21; one hit removed 2.00), not fragile. T12 (z +2.09) and BOTH (z +2.49) INCONCLUSIVE. Applied by the committed mapping: under-$60 line 8.8% × 2.21^0.25 = 10.7%, rounds to 11% (THESIS v4). Descriptive: the calmest third of MA10 cases had 7 hits against 1.84 expected.

**Limits:** the z treats 283 month-ends as independent, but they fall in 62 runs that cluster in crises, so it overstates the evidence (as in Q27); the 10-month length was chosen by its author on past data; the bank series is calmer than KRE.
