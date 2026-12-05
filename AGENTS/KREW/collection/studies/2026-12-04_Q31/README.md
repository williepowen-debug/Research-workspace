# Q31: slow trend readings and deep further falls (bank stocks 1926–2026; KRE descriptive)

Definition: `collection/QUESTIONS.md` § Q31, committed 019b9f1405 (2026-12-04 21:19 ET) before any outcome. Run: `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-04_Q31/run.py` from the repo root. Output `RESULT.txt`; month tables `months_S1.csv`, `months_S2.csv`.

**Bug found and fixed before any figure was used (21:20 ET):** the first run's counts all read 1, because numpy booleans in an object column add by OR (True + True = True). The fix casts to float; the definition is unchanged. The first, wrong output was never published.

**Result:** INFORMATIVE on all three readings by the committed bar (MA10 z +7.90, T12 +6.64, BOTH +7.34; holdout 1990 on the same sign at well over half). Its odds-line mapping (×2 cap, 18%) was replaced by Q32, the volatility check defined before its own run. Mean returns after DOWN months were about 1 point lower than average, and the median month after was still up: a tilt toward deep falls, not a direction call.
