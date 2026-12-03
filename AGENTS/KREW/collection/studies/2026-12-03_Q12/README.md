# Q12 — KRE trailing KBWB by a point or more in one day: does the gap close? (run 2026-12-03 12:53–12:54 ET, `date`)
**Definition:** `QUESTIONS.md` § Q12, commit 4bd81f04c7, before any outcome. `run.py` → `OUTPUT.txt`, `cases.csv`. Yahoo KRE and KBWB with dividends, 2011-11-02 to 2026-12-02; 79 de-clustered GAP episodes (165 days).

**Graded: TESTED, NO EDGE.** GAP minus DRIFT, 20-session relative median: TEST +0.27 pts (n 30), HOLDOUT +0.40 (n 49); PLACEBO +0.03. Over the next 20 sessions KRE beat KBWB after 16 of 30 gaps (TEST) and 24 of 49 (HOLDOUT): a coin flip.
**Reading:** a day of KRE trailing the big banks says nothing about whether the gap closes or persists over the next month.

**12/03 settled close (added 2026-12-03 16:3x ET):** KRE −2.09%, KBWB −1.64%: relative −0.45 pt, so 12/03 does NOT qualify (the rule needs −1.0 or worse).
