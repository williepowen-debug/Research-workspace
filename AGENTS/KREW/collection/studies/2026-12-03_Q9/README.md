# Q9 — a KRE put-volume spike on a down day: what followed? (run 2026-12-03 12:3x ET)

**Definition:** `collection/QUESTIONS.md` § Q9, committed bb0c9af246 at 12:26:47 ET, before this run. Script `run.py`; output `OUTPUT.txt`; per-case table `cases.csv`; arm summary `arms.csv`.
**Data:** OCC daily KRE option volume, 2024-12-02 to 2026-12-02 (primary); KRE closes with dividends (Yahoo). Eligible sessions 2025-03-03 to 2026-12-02 (442, after a 60-session warm-up).

**Graded reading: TOO FEW TO SAY.** SPIKE (KRE −2% or worse and puts at least 3 times their trailing 60-session median) gave 4 episodes (6 days before de-clustering), under the 8 the rule needs. Its 21-session median was +7.00%, against +3.13% for down days without the spike (12 episodes) and +1.00% for all days (39). Both differences are over 3 points, but n = 4.

| Arm | Episodes | 5-session median | 10-session | 21-session (up) | Further 5% fall within 21 |
|---|---|---|---|---|---|
| SPIKE (3x) | 4 | +1.04% | +1.59% | **+7.00% (3 of 4)** | 1 of 4 |
| DOWN-ONLY | 13 | +1.26% | +1.71% | +3.13% (10 of 12) | 1 of 12 |
| DRIFT | 41 | −0.04% | +0.36% | +1.00% (23 of 39) | 13 of 39 |
| SPIKE at 2x (sensitivity) | 9 | +0.29% | +0.34% | +1.98% (6 of 8) | 2 of 8 |
| SPIKE at 4x (sensitivity) | 3 | −1.43% | +0.21% | +4.78% (2 of 3) | 1 of 3 |

**The four episodes:** 2025-04-03 (−10.33%, tariff shock; 21 sessions later +9.22%), 2025-10-16 (−6.20%; +4.78%), 2025-11-17 (−3.76%; +14.77%), **2026-02-23 (−4.39%, put/call 8.17; 21 sessions later −5.87%, with a further 5% fall: 2/27 closed −5.14%)**. The one with a put/call like today's (8.6 at midday) is the one that kept falling.

**Read (descriptive):** in this two-year sample, down days generally bounced over the following month, and the put-spike days bounced more, but on four cases. Loosening the spike rule to 2x halves the edge (+1.98%), so the result depends on where the line is drawn. Nothing here is a signal.
**Limits:** two years, one regime; 4 cases; volume does not show buy or sell, open or close; the arms overlap in time with each other.
**Today:** at 12:12 ET, puts were 3.41 times their trailing 60-session median (54,355) and KRE was −2.1%. 12/03 would qualify on its settled close and OCC's posted volume. It is in no count.
