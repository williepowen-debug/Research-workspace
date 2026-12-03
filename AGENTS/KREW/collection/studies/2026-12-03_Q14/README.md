# Q14 — KRE around JPMorgan's earnings, against the S&P 500 (run 2026-12-03 13:0x ET, `date` 13:08)
**Definition:** `QUESTIONS.md` § Q14, commit 5334301bf9, before any outcome. `run.py` → `OUTPUT.txt`, `events.csv`, `drift5.csv`, `drift10.csv`. 48 CONFIRMED JPMorgan 8-K 2.02 sessions, 2015-01-14 to 2026-10-13 (`events/EVENT_DATES.tsv`); Yahoo KRE and SPY with dividends.

**Graded: TESTED, NO EDGE.** POST (+1 to +5 sessions) KRE minus SPY, median minus drift: TEST (2015–2020) +0.34 pt, HOLDOUT (2021–2026) +1.83 pt, n 24 each. TEST is under the 1.0 bar.
**Descriptive (medians, KRE minus SPY, points):** PRE −0.18; DAY −0.66 (SET 3's lag on the day, reproduced); POST +0.64 (27 of 48 positive); POST10 +1.00; drift −0.09 (5 sessions) and −0.31 (10). KRE's own: PRE +0.24%, DAY −0.54%, POST +1.29%, POST10 +2.09%; drift 5 sessions +0.22%. The day's lag tends to be made back over the next week or two, but not reliably enough to pass.
**A look, not a test:** in January alone (12 events, a cut chosen AFTER seeing the results), POST was negative in 8 of 12. This is not a finding. Testing it would need a new question committed first, and with n = 12 it would likely be TOO FEW TO SAY.
**Next event:** JPMorgan and Citi about Thu 1/14/2027 (EXPECTED window 1/12–1/15).
