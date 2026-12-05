# Q17 — confluence: do levels confirmed by a different-event weekly pivot or the 200-day break less often?

Definition: `collection/QUESTIONS.md` § Q17, committed eb18951353 BEFORE this run. Run 2026-12-04 evening: `.venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-04_Q17_confluence-levels/run.py` (output in `output.txt`). Data: A1 ^NDX closes (Yahoo), one vendor.

**Result: TESTED, NO EDGE (wrong direction).** Primary (1987–2026-09 ex 1999–2003): CONFLUENT broke 54.4% (37 of 68) vs SINGLE 48.8% (99 of 203); gap −5.6 points (rule: +10 needed); Fisher p 0.48. Secondary 2004–2026: 56.2% (n 48) vs 46.8% (n 126). By side, primary: support 42.9% (n 21) vs 47.1% (n 87); resistance 59.6% (n 47) vs 50.0% (n 116).
**Drift caveat:** both arms broke more often than the drift arm (pooled 40.2%), but that comparison is loose: the median test-day close sits 0.3% (support) / 0.6% (resistance) from the level, so a break needs about a 3.3–3.6% move against the drift arm's 4%. The CONFLUENT vs SINGLE comparison is like for like (median distances 0.33% vs 0.24% support).
**Limits:** daily and weekly only (hourly history too short); confluence sources are a weekly pivot of a different event (50 episodes) or the 200-day (25); Fibonacci and VWAP levels not tested; one vendor.
