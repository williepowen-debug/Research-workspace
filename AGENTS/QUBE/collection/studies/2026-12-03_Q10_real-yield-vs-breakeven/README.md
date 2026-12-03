# Q10 — real yield vs inflation expectations in a correction (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q10, committed at 66787de182 (2026-12-03 12:30 ET), BEFORE this run. **Run:** 2026-12-03 about 12:32 ET, `run.py`; transcript `result.txt`. **Data:**
- QQQ unadjusted closes, Yahoo (A1).
- FRED DFII10 (10-year real yield) and T10YIE (10-year breakeven inflation), pulled 2026-12-03 12:31 ET by `pull.py` into `sources/` (sha256 begin f765e5cc2c3ccee6 and cf5903358ca41af6).
- Situation days 2004-04-01 to 2026-09-01. One source per series.

**Test count:** 9th and 10th pre-defined tests.

**Method:** a 63-session regression of QQQ's daily % return on the daily changes (bp) of BOTH the real yield and the breakeven at once. Each slope is QQQ's link to that part, holding the other fixed.

| Arm (QQQ 10%+ under its 252-session high) | Episodes | 63s median (mean) | Up at 63 | Rebound low broken within 63 |
|---|---|---|---|---|
| A: real-yield beta POS (today) | 57 | +8.9% (+5.5%) | 70% | 60% |
| A: real-yield beta NEG | 28 | +9.6% (+8.7%) | 79% | 61% |
| B: breakeven beta POS (today) | 70 | +9.6% (+8.0%) | 77% | 59% |
| **B: breakeven beta NEG** | **20** | **+3.5% (+0.6%)** | **60%** | **70%** |
| DRIFT-DEPTH (every depth day) | 1,122 days | +8.6% | 71% | 58% |

**Pre-stated readings:**
- **Test A (real yield):** POS minus NEG −0.7 points (5.0 needed) ⇒ **TESTED, NO EDGE.** Second reading: −1 point (15 needed) ⇒ NO EDGE.
- **Test B (breakeven):** POS minus NEG **+6.1 points, above the 5.0 bar**, with 70 and 20 episodes. But today's arm (POS) sits only +1.0 point from DRIFT-DEPTH (2.5 needed) ⇒ **TESTED, NO EDGE** under the rule as written. Second reading: −11 points (15 needed) ⇒ NO EDGE.

**What this means, in plain words (description, not a finding):**
- Today, QQQ rises with both real yields (+0.103 %/bp) and inflation expectations (+0.089 %/bp) [12/01]. That is the ordinary state, and it has ordinary outcomes.
- The split did find a weak state, and it is the one we are NOT in. When QQQ falls as inflation expectations rise (an inflation scare), corrections went worse: a +3.5% median, 60% up and 70% new lows, over 20 episodes. Those episodes come from 2004–2006 (8), 2008 (5), 2022 (5), 2021 (1) and 2026 (1).
- The rule required today's arm to differ from drift, so this does not reach INFORMATIVE. **SEEN:** "a breakeven beta turning negative during a correction" is a state worth tracking. It was not tested as a forward warning; that would be a new question, defined first.
- Q3 found the total rate sign told nothing; this split says the inflation part carries what little there is. Rates are BOND's; this is QQQ's response only.

**Caveats:**
- TIPS were illiquid in late 2008, so the real-yield and breakeven series are noisy there, and 2008 has 12 and 10 POS episodes.
- The two regressors are correlated, which makes single-window slopes unstable.
- Episodes are de-clustered at 20 sessions, but their 63-session windows overlap.
- One vendor per series.

**Method note (2026-12-03 12:51 ET, after the PROME reader check of Q11, packet 03f102ce75):** the arms here were de-clustered separately, so one rebound can count in both arms and the arms are not separate samples. The result was NO EDGE, so no label moves; it was not re-run with one label per episode.
