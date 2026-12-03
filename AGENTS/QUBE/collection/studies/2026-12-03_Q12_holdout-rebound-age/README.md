# Q12 — holdout: does a young rebound break its low more often? (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q12, committed at c133f09e5e (2026-12-03 12:52 ET), BEFORE this run. It was sent on PROME's reader check of Q11 (packet 03f102ce75). **Run:** 2026-12-03 about 12:54 ET, `run.py`; transcript `result.txt`. **Data:** ^NDX daily closes, Yahoo (A1), read only through 2007-07-31 (situation days to 2007-04-10, the day before HYG's first bar). These years were untouched by Q11 and by PROME's check. One vendor. **Test count:** 12th pre-defined test.

**Method:** the situation (Q1's: 10%+ under the 252-session high and 5%+ over the prior 20-session low) is de-clustered FIRST, and each episode is labelled once, on its first day. YOUNG = the index's 20-session return ≤ 0; OLDER = > 0. Outcome: the rebound's 20-session low broken within 63 sessions.

| Reading | YOUNG | OLDER | ALL | Gap | p (Fisher, not in the rule) | Label |
|---|---|---|---|---|---|---|
| **Primary: 1986-11 to 2007-04, ex 1999–2003** | 7 of 14 (50%) | 6 of 18 (33%) | 41% of 32 | +16.7 (15 needed); YOUNG vs ALL +9.4 (7.5 needed) | 0.47 | **TESTED, INFORMATIVE (barely)** |
| Secondary: 1999–2003 included | 24 of 35 (69%) | 13 of 32 (41%) | 55% of 67 | +27.9 | 0.028 | TESTED, INFORMATIVE |

**Reading.** The in-sample direction (2008–2026: a rebound still down over 20 sessions breaks its low more often) holds out of sample. On the primary years it clears the bar by 1.7 points, with 14 and 18 episodes, and could easily be chance. The 2000–2002 bust makes it strong.

**Checked after the result (description, does not change the label): at TODAY's depth it mostly disappears.**

| Depth at the episode | YOUNG | OLDER |
|---|---|---|
| 10–15% under the 252-session high (today: 11.8% on 12/01) | 3 of 7 (43%) | 4 of 11 (36%) |
| Deeper than 15% | 4 of 7 (57%) | 2 of 7 (29%) |
| Deeper than 15%, 1999–2003 included | 21 of 28 (75%) | 9 of 20 (45%) |

The effect lives in deep bear-market rebounds. At today's depth the gap is 7 points on 18 episodes, which is consistent with Q8: at 10–15% under the high, being a rebound did not change the tail odds.

**What it means for QQQ now:**
- On 12/01, QQQ was a YOUNG rebound (20-session return −1.63%, 6 sessions after the 11/20 low close of 608.45).
- The state will turn OLDER as the window rolls past early-November closes. That is mechanical, not news.
- At today's depth, history gives no reliable extra warning from rebound age.
- **Nothing here enters the instrument view.** Per the consequence stated in the definition, the result goes to TERRY as rebound age, not credit, and into the synthesis.

**Caveats:**
- One vendor.
- 22 of the 32 primary episodes are 1986–1992.
- Forward windows of neighbouring episodes can overlap.
- The depth split was not pre-stated.
