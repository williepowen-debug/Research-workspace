# Q3 study — QQQ moving WITH the 10-year yield during a correction (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q3. The original text was committed at e10869ac25 (2026-12-02); its run specification (arms, cases, pre-stated reading) was committed at b0afd0fa33 (2026-12-03 12:10 ET), BEFORE this run. **Run:** 2026-12-03 about 12:10 ET, `run.py` here; transcript `result.txt`. **Data:** QQQ unadjusted daily closes, Yahoo (A1 `sources/yahoo_QQQ.csv`, sha256 begins 3fa034d861f33bdb) and FRED DGS10 by observation date (`studies/2026-12-02_SET2C_relationships/sources/fred_DGS10.csv`, sha256 begins 4260368a3d1e09e1). Situation days run from 2004-04-01 to 2026-09-01. One source per series. Beta uses REL-QUB-007's method.

| Arm | n | 21-session median | 63-session median (mean) | up at 63 | rebound low broken within 63 |
|---|---|---|---|---|---|
| POS-BETA (today's state: QQQ rises with yields) | 62 episodes (815 days) | +4.6% | +10.4% (+6.5%) | 73% | 60% |
| NEG-BETA (QQQ falls when yields rise) | 23 episodes (307 days) | +2.9% | +7.8% (+7.4%) | 78% | 61% |
| DRIFT-DEPTH (any day 10%+ under the high) | 1,122 days, overlapping | +3.1% | +8.6% (+5.5%) | 71% | 58% |
| DRIFT (any day) | 5,599 days, overlapping | +1.7% | +4.5% (+3.8%) | 72% | 52% |

**Pre-stated reading (returns):** the POS-BETA median minus the NEG-BETA median is +2.6 points (5.0 needed). POS-BETA vs DRIFT-DEPTH is +1.8 points (2.5 needed). ⇒ **TESTED, NO EDGE.** **Second reading ("another decline", Q1's rule):** −1 point (15 needed) ⇒ **TESTED, NO EDGE.** The sign of QQQ's link to the 10-year did not sort what came next in this record.

**Description only, not tested:**
- A positive link is the ordinary state in a correction: 62 of 85 episodes. The negative-link episodes cluster in 2006 and 2022–2023, the rate-driven drawdowns. 2026 has two of them (03-27, 07-29), and both recovered.
- POS-BETA's mean (+6.5%) sits well under its median (+10.4%). That gap is 2008. All 2008 episodes were positive-link (stocks and yields falling together, a growth scare), and they carry the worst outcomes in the table (−36.0%, −27.6%, −24.2% at 63 sessions). So a positive link can mean "growth is fine and yields rise with it" or "growth is breaking and both fall". The sign alone cannot tell them apart. SET 3C found that today's positive link has come mostly from days when yields fell.
- By era, the 63-session median for POS-BETA was +7.7% (2004–2012, n=35) and +11.0% (2013–2026, n=27). For NEG-BETA it was +5.2% (n=7) and +8.1% (n=16).

**Caveats:**
- Episodes are de-clustered at 20 sessions, but their 63-session windows overlap. 2008–2009 alone gives 20 of the 62 POS-BETA episodes (counted from `result.txt`).
- Beta is measured on daily changes and sign only. A sub-cut by beta size (today +0.101 %/bp) was not pre-stated, so it is not reported as a result. It would be a new question.
- Two episodes print beta +0.000: they are positive by under 0.0005.
- The data ends at 2026-12-01 (A1's 12/02 ETF bar was blank). On that day the situation is MET: QQQ 11.8% under its 252-session high close, beta +0.101.
- pandas prints a deprecation warning on the concat sort. Both inputs are date-sorted, so the result is unaffected.

**Method note (2026-12-03 12:51 ET, after the PROME reader check of Q11, packet 03f102ce75):** the arms here were de-clustered separately, so one rebound can count in both arms and the arms are not separate samples. The result was NO EDGE, so no label moves; it was not re-run with one label per episode.
