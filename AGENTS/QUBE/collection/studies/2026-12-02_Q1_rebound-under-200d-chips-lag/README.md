# Q1 study — a rebound still under the 200-day while chips lag (2026-12-02)

**Definition:** `collection/QUESTIONS.md` § Q1, committed at e10869ac25 BEFORE this run (timing receipt: `git log -- AGENTS/QUBE/collection/QUESTIONS.md`). **Run:** 2026-12-02 ~21:35 ET, `run.py` here; transcript `result.txt`. **Data:** QQQ and SMH unadjusted daily closes, Yahoo (A1 sources, sha256 in that folder's README), situation days 2004-01-02 to 2026-09-01. One vendor.

| Arm | n | 63-session median return | up | rebound low broken within 63 sessions |
|---|---|---|---|---|
| CHIPS-LAG (the situation) | 13 episodes (87 days) | +1.2% | 54% | 38% |
| LEAD (chips confirming) | 21 episodes (159 days) | +7.7% | 62% | 43% |
| ALL-REBOUND | 30 episodes (336 days) | +5.0% | 60% | 57% |
| DRIFT-DEPTH (any day ≥10% under the high) | 1,131 days, overlapping | +8.5% | 71% | 58% |
| DRIFT (any day) | 5,702 days, overlapping | +4.4% | 71% | 52% |

**Pre-stated reading:** decline-rate gap CHIPS-LAG minus LEAD = −4 points (needed ±15 with ≥8 episodes each) ⇒ **TESTED, NO EDGE.** Chips lagging did not make another leg down more likely in this record.
**Reported, not tested (no pre-stated rule on returns):** the chips-lag arm's median 3-month return (+1.2%, 54% up) sits under LEAD, ALL-REBOUND and both drift arms. n=13, 4 of them from 2022 and 4 from 2008–2009; label SEEN, not a finding. A return test would be a new question, defined first.
**Caveats:** episodes de-clustered at 20 sessions but 63-session windows overlap; the "rebound low broken" outcome fires on about half of ALL days, so it is a noisy outcome; ALL-REBOUND is not the union of the two arms (the −3% to 0% chip band is in neither).
**Today:** the situation is MET on 2026-12-01 (QQQ 11.8% under its 252-session high close, 10.1% over its 20-session low, under its 200-day; SMH/QQQ 20-session −6.58%). The rebound low to break is 608.45 (CM-QUB-002).

**Method note (2026-12-03 12:51 ET, after the PROME reader check of Q11, packet 03f102ce75):** the arms here were de-clustered separately, so one rebound can count in both arms and the arms are not separate samples. The result was NO EDGE, so no label moves; it was not re-run with one label per episode.
