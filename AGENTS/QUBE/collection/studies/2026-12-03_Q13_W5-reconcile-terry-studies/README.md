# Q13 (W5) — reconciling TERRY's panic-bounce and −5%-day studies (2026-12-03)

**Plan:** `collection/QUESTIONS.md` § Q13, committed at 981022bf80 before the rebuild. **DESCRIPTIVE by design:** both results were known beforehand, so nothing here is a test and the test count does not move. **Run:** 2026-12-03 about 13:08 ET, `run.py`; transcript `result.txt`. **Data:**
- QQQ dividend-adjusted closes (A1).
- ^VIX and ^VIX3M closes, Yahoo, pulled 13:06 ET by `pull.py` (sha256 begin 19ae2f6aa9623d5f, f89329ed431ba3d6).
- Common window 2006-07-17 to 2026-12-01. One vendor.

**(1) Both reproduce exactly.**
- A (panic bounce: first red QQQ close with VIX > 30 and VIX3M/VIX < 0.95, no signal in the prior 20 sessions, to 11/19): 17 episodes, +20 sessions median +6.0%, 76% up. This matches TERRY's 11/20 note, date for date.
- B (QQQ ≤ −5% days, 10-session gap, to 11/04): 11 episodes, +10 median −4.2% (18% up), +20 median −2.2% (45% up). This matches TERRY's 11/05 note.

**(2) On one frame** (both de-clustered at 20 sessions, one label per episode, full window):

| | Episodes | +5 sessions | +10 | +20 |
|---|---|---|---|---|
| A panic bounce | 21 | +2.0%, 67% up | +2.5%, 62% | +5.6%, 76% |
| B −5% day | 9 | +1.2%, 56% | −4.2%, 22% | −4.6%, 33% |
| Any day | 5,106 | +0.6%, 60% | +1.1%, 63% | +1.9%, 66% |

**(3) They are not different populations:** 6 of 9 B episodes have an A signal within ±5 sessions (2008-09, 2008-10, 2008-11, 2011-08, 2020-02, 2025-04).

**(4) What separates them is the VIX curve on the −5% day.**

| B episodes | n | +10 | +20 |
|---|---|---|---|
| curve inverted (panic) | 6 | −1.1%, 33% up | −0.6%, 50% up |
| curve NOT inverted | 3 (2020-09-03, 2022-05-05, 2022-09-13) | −7.1%, 0% up | −4.6%, 0% up |

**Reconciliation, in plain words:**
- The studies do not contradict each other; they measure different moments of the same events.
- A enters on the first red day of a panic. It also catches the short scares that healed fast (2007, 2015, 2018, 2024), so its average is good.
- B enters on the single worst days. These cluster inside the bad crises (four in 2008 alone), so its average is poor.
- **The one distinct case is a −5% day WITHOUT panic in the VIX curve: an orderly, grinding selloff (2020-09, 2022-05, 2022-09). It was down at +20 sessions all three times.** n = 3, so it is SEEN, not a finding.
- Both studies' losers are the credit-led crises (2008-09, 2020-02), as TERRY noted.

**Today:** 2026-11-20 met BOTH conditions. QQQ closed 608.45, −5.67% (A1, Yahoo), with VIX 35.89 and VIX3M/VIX 0.862, so it was a panic day and a −5% day on an inverted curve. ⚠️ TERRY's handover quotes "$627.32 [11/20 close]". The vendor close is 608.45; 627.32 is most likely an intraday price from TERRY's 11:24 ET note (inference). QUBE has told TERRY. From 608.45 to 666.26 [12/02] is +9.5% in 7 sessions (Thanksgiving closed). The +10 and +20 windows are not complete (they end 12/07 and 12/21), so 11/20 is not in the tables above, because they end at 2026-12-01 minus 20 sessions. Since then: no −5% day, and VIX 19.26 on 12/01 (VIOLET's brief).

**Caveats:**
- Small n everywhere.
- The windows overlap inside 2008.
- The B split was chosen after both results were known.
- One vendor.
