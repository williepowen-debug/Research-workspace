# Q9 — deep under the high inside a positive year (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q9 and the wave-1 common frame, committed at 66787de182 (2026-12-03 12:30 ET), BEFORE this run. **Run:** 2026-12-03 about 12:34 ET, `run.py`; transcript `result.txt`. **Data:** ^NDX daily closes, Yahoo (A1), 1987 onward, situation days in 1999–2003 excluded. One vendor. **Test count:** 8th pre-defined test.

| Arm (days 10–15% under the all-time high close) | Days / episodes | 63-session median (days / ep.) | Up at 63 (days) | Further 10% fall within 63 (days / ep.) |
|---|---|---|---|---|
| BASE | 722 / 75 | +8.4% / +9.4% | 83% | 15% / 15% |
| POS12 (trailing 252-session return > 0: today's state) | 642 / 71 | +8.8% / +9.4% | 85% | 14% / 15% |
| NEG12 (≤ 0) | 80 / 10 | +6.3% / +8.7% | 64% | 18% / 20% |
| DRIFT (any day) | 8,737 / 417 | +4.8% / +5.1% | 72% | 19% / 18% |

**Pre-stated reading:** POS12 minus NEG12 = +2.6 points on the 63-session median (5.0 needed). POS12 vs BASE = +0.4 (2.5 needed). ⇒ **TESTED, NO EDGE.** The literature's weak contradiction (Goetzmann and Kim 2017: a modest prior-year decline goes with lower next-year returns) does not show up on ^NDX at this depth over 3 months. Note that NEG12 has only 10 episodes.

**Description only, not tested (finer bins of the trailing return, BASE days):**

| Trailing 12-month | Days / episodes | 63s median (days) | Up | Further 10% fall (days / episodes) |
|---|---|---|---|---|
| ≤ −10% | none | | | |
| −10% to 0 | 80 / 10 | +6.3% | 64% | 18% / 20% |
| **0 to +10% (today: +7.99%)** | 241 / 33 | +9.5% | 85% | **25% / 21%** |
| > +10% | 401 / 54 | +8.0% | 85% | 8% / 17% |

Today's bin shows the highest further-10% rate on days (25%), above drift (19%). On episodes it is 21%, close to drift's 18%. The day figure is inflated by overlapping days, and the bin was not pre-stated. **SEEN, not a finding.** It qualifies Q8's "less tail risk than an ordinary day": that holds for depth days overall, but not clearly for today's finer bin. The episode-level further-10% rates in this table were added to `run.py` after the first run, as description. The test line is unchanged.

**Caveats:**
- None of the 722 depth days had a trailing return of −10% or worse. The likely reason (inference, not checked) is that deep losing years put the index more than 15% under its high (2008, 2022) or fall inside the excluded 1999–2003 window.
- The trailing-return and depth conditions share the same price path, so the arms are not independent of depth.
- **Today** (12/02): ^NDX trailing 252-session return +7.99%, 12.4% under its high. ^NDX's +7.99% differs from 4G's QQQ +8.46% because that figure is the fund's total return including dividends.
