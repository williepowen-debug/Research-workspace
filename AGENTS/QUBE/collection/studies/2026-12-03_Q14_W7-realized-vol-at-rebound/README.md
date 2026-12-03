# Q14 (W7) — a rebound that starts with realized volatility still extreme (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q14, committed at c5f2bea289 (2026-12-03 13:08 ET), BEFORE this run. **Run:** 2026-12-03 about 13:10 ET, `run.py`; transcript `result.txt`. **Data:** ^NDX daily closes, Yahoo (A1), episodes from 1989-10-13 (the first day with 1,000 prior volatility readings), 1999–2003 excluded. One vendor. **Test count:** 13th pre-defined test. It runs past QUBE's 6–8 budget, on Will's wave-2 approval (12:29 ET).

**Method:**
- Rebound episodes: 10%+ under the 252-session high close and 5%+ over the prior 20-session low, de-clustered first, labelled once on the first day.
- HIGH-VOL = 21-session realized volatility at or above the 90th percentile of all earlier readings (no look-ahead).
- Outcome: the rebound's 20-session low broken within 63 sessions.

| Arm | Episodes | Low broken within 63 sessions | 63s median, up | RV21 on the day → 21 sessions later (median) |
|---|---|---|---|---|
| **HIGH-VOL** | 17 | **70.6%** | +8.6%, 71% | 42.5% → 29.2% |
| NORMAL-VOL | 40 | 37.5% | +9.1%, 78% | 26.1% → 22.3% |
| ALL | 57 | 47.4% | +8.8%, 75% | 28.8% → 24.7% |

**Pre-stated reading:** gap +33.1 points (15 needed), 17 and 40 episodes, HIGH vs ALL +23.2 (7.5 needed) ⇒ **TESTED, INFORMATIVE**; Fisher p 0.041 (not part of the rule). **Second reading (returns):** −0.6 points (5 needed) ⇒ TESTED, NO EDGE.

**Pre-stated descriptions:**

| Cut | HIGH-VOL | NORMAL-VOL |
|---|---|---|
| (a) today's depth, 10–15% under the high | 6 of 8 broken (75%); 63s +16.1%, 88% up | 5 of 16 (31%); +8.5%, 88% up |
| (b) placebo, older rebounds only (20s return > 0) | 3 of 5 (60%) | 6 of 21 (29%) |
| (b) placebo, young rebounds only | 9 of 12 (75%) | 9 of 19 (47%) |

Rebound age (placebo) splits 58% vs 35% on its own, but volatility still separates the arms within each age group. The effect does not reduce to rebound age, unlike Q11's credit split.

**What it means:**
- A rebound that begins while realized swings are in their top decile has usually gone back down through its low within 3 months: 12 of 17, and 6 of 8 at today's depth.
- **It did not end worse.** The 3-month median return is the same (+8.6% vs +9.1%), and at today's depth it was better (+16.1%, 7 of 8 up).
- In plain words: extreme volatility predicts a choppy path with a re-test of the low, not a failed recovery. Volatility halves over the next month but stays elevated.

**Today's episode:**
- It began on 2026-11-23, the first ^NDX close 5%+ above its 20-session low (+6.86%).
- That day was 14.3% under the 252-session high, with RV21 in the top decile (12/02: 46.2% vs a prior-90th of 37.8%). So it is a HIGH-VOL episode.
- Its low is the 11/20 close: ^NDX 25,028.98, which is QQQ 608.45 (CM-QUB-002). The 63-session window runs to about 2027-02-24.
- Through 12/02 the low has held: the nearest was ^NDX 26,046.90 on 11/25, 4.1% above it. The index is now 9.3% above it.
- The 70.6% is measured from the episode's first day. A rebound that has held 7 sessions and risen further was not studied (that would be a new question, defined first).

**Bearing on QUB-01** (1/15 close at or above 650, 65%; description, not a re-mark): this is the first pre-defined test today that points toward the alternative path, a move back to or below about 608. But the same episodes recovered by 3 months. Whether QQQ is above 650 on 1/15 depends on where in that choppy path 1/15 falls, which this test does not grade.

**Caveats:**
- 13th test of the day; at that count, one pass at p 0.04 is not rare by chance.
- HIGH-VOL is relative to each era: 1990–1994 readings of 27–31% counted as high then.
- 10 of the 17 HIGH episodes are 1990–1998.
- One vendor.
- Windows can overlap.
- Implied volatility is VIOLET's; this is realized only.

## Reader check (TERRY, terry-2e message 2026-12-03 13:12 ET; TERRY NOTE §17, 09ca7b3dea), reproduced by QUBE at 13:12 ET. Post-result, so descriptive; the label above stands as run

TERRY: most of the 71% is what the volatility implies on its own. QUBE checked it in two ways.
- **TERRY's arithmetic reproduces:** with no drift, a close at or below 608.45 by 2/19/2027 from 673.40 has about a 0.63 chance at 46% volatility and about 0.39 at 26%.
- **Per-episode baseline:** QUBE computed each episode's own driftless random-walk chance of touching its 20-session low within 63 sessions, at that day's RV21.
  - HIGH-VOL: observed 71%, random walk 74%.
  - NORMAL-VOL: observed 38%, random walk 62%.

**So the gap is volatility arithmetic, not a pattern.** High-volatility rebounds re-tested their low about as often as their volatility alone predicts. Normal rebounds re-tested *less* often than theirs predicts. The test lacked a volatility-scaled baseline; future tests on touching a level will carry one.

**Consequence:** the instrument view does NOT move toward a re-test on this result. Whether 608.45 is touched by February depends on whether realized volatility stays near 46% or falls toward the about 26% that options imply (implied is VIOLET's). After past lows, realized volatility fell in 26 of 34 cases (4F).
