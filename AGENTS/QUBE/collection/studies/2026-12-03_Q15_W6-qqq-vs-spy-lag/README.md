# Q15 (W6) — does QQQ's lag behind SPY reverse or persist? (2026-12-03)

**Definition:** `collection/QUESTIONS.md` § Q15, committed at c5f2bea289 (2026-12-03 13:08 ET), BEFORE this run. **Run:** 2026-12-03 about 13:11 ET, `run.py`; transcript `result.txt`. **Data:** QQQ and SPY dividend-adjusted closes, Yahoo (A1), 2004 onward. Episodes from 2006-03-29 (500 prior readings) to 2026-09-01. One vendor. **Test count:** 14th pre-defined test, past QUBE's 6–8 budget on Will's wave-2 approval.

| | n | Next 63 sessions, QQQ/SPY median | QQQ beat SPY | QQQ's own next-63 median |
|---|---|---|---|---|
| Lag in the bottom 20% (63-session QQQ/SPY change, expanding percentile) | 57 episodes (818 days) | +1.80% | 60% | +7.5% |
| DRIFT (every eligible day) | 5,139 days | +1.21% | 64% | +5.0% |

**Pre-stated reading:** +0.58 points vs drift (2.0 needed), 53% of episodes on that side (65% needed) ⇒ **TESTED, NO EDGE.** A QQQ lag behind SPY neither reversed nor persisted beyond QQQ's ordinary tendency to beat SPY.

**Description:**
- The worst follow-throughs were 2022-02/03 (−7.0% and −5.3% relative; QQQ −18% and −22%) and 2008-09 (QQQ −33%).
- The best were 2008-12 / 2009-01 (+14.3%, +12.8%) and 2026-03 (+10.9%).
- **Today** (12/01): the lag is −2.55%, at the prior 20th percentile of −2.42%, so MET.

**Caveats:**
- One vendor.
- Adjusted closes.
- Episodes are de-clustered at 20 sessions, but the 63-session windows overlap.
- REL-QUB-012's −2.72% [12/02] uses unadjusted closes, a different basis.
