# Q2 study, run 2026-12-02: retesting a twice-held support zone while few banks are above their 50-day averages

**Definition:** `collection/QUESTIONS.md` § Q2, committed 5ac027a5a5 (2026-12-02 21:39 ET). The definition left ten implementation details open; they are fixed in `run.py`'s docstring, committed **before the first run** as 9f6a2b521d (22:39:58 ET). Script unchanged after that commit. Output `RESULT.txt`, `results.csv`. Data: KRE unadjusted closes, Yahoo, through 12/02 (`collection/prices/KRE.csv`); 167 member close files (`relationships/2026-12-02/constituents/`, Yahoo, one ticker at a time); membership is State Street's 12/01 file.

⚠️ **Survivorship, on every count:** participation uses the 12/01 member list applied to every past date. Banks that failed or merged (2023 included) are missing; banks that were not then in the index are present. One vendor. Neighbouring episodes' forward windows can overlap.

**Instrument check:** the script's participation matches both recorded readings: 2 of 167 on 10/09 (REGINALD's 10/12 count, 2 of 166) and 12 of 166 on 12/01 (OBS-KRW-012, 12 of 167; the one-bank difference is the 200-session history rule there vs 50 here). 12/02: 9 of 166 (5.4%).

## Result (situation days 2016-03-15 to 2026-11-02)

| Arm | Episodes (days) | Fell first (5% under zone low) | Rose first (5% over the close) | Neither in 21 | 21-session median return |
|---|---:|---:|---:|---:|---:|
| **Low participation, 20% or under** | **7** (16) | 28.6% (2) | 71.4% (5) | 0% | +2.14% |
| Middle, 20% to 50% (not graded) | 3 (11) | 1 | 1 | 1 | +5.10% |
| High participation, 50% or over | 1 (1) | 0 | 0 | 1 | −0.76% |
| All retests after an 8% decline | 8 (28) | 37.5% | 50.0% | 12.5% | +2.35% |
| Drift: every day, 5% either way from the close | 2,675 days | 37.6% | 39.7% | 22.7% | +1.04% |

Low-participation episodes (date, share above 50-day, first outcome, 21-session return): 2018-03-23 9.9% UP +5.5% · 2018-10-01 6.4% DOWN −9.0% · 2022-04-05 10.4% DOWN −5.2% · 2022-12-16 16.4% UP +2.1% · 2024-04-10 9.6% UP +7.5% · 2025-03-11 0.6% UP −4.5% (rose 5% first, then the April 2025 tariff fall) · 2025-11-17 9.0% UP +14.8%.

**Pre-stated reading: TOO FEW TO SAY.** Low participation 7 episodes, high participation 1; eight each were required. The comparison the question asks (weak vs broad participation) cannot be made: retests after an 8% decline almost never happen with broad participation, which is itself the finding. Label: TOO FEW TO SAY.

**What the low-participation arm shows, descriptively (SEEN, not graded):** 5 of 7 rose 5% before falling 5% under the zone, against 40% for an ordinary day. Seven cases, one vendor, survivorship-biased membership: that is not an edge; a single case changes the rate by 14 points.

**Today (12/02):** close 68.45, 9.1% under the 63-session high, participation 5.4%, inside zone CM-KRW-002 (68.32 to 68.54). It is **not** a situation day under this study's rule, because the 11/20 anchor is a provisional turning point until 10 sessions pass with no lower close (the 10th session is Fri 12/04). Every other condition is met. Its outcome would be in no count.

**What this does not show:** anything about bank credit; why breadth is weak; the next move.
