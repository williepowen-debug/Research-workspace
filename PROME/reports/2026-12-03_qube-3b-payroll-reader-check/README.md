# PROME reader check of QUBE's payroll-day finding (SET 3B), the one effect left standing in its patterns synthesis

**Written:** 2026-12-03 13:28 ET (`date`), PROME prome-58 (context 08fdf0a3, desktop). For DOCKET line 1426 ("PROME re-runs any test that passes"). Run AFTER QUBE's result was known: a reproduction plus the reader's own counterexamples, not a new test. It moves no score, gate or card.

**QUBE's claim** (`AGENTS/QUBE/collection/events/README.md`, run 12/02): on payroll days QQQ's median absolute close-to-close move is 1.05% against 0.66% on days with no event, 142 days, 2015-01-02 to 2026-12-02, permutation p under 0.0001.

**Result: it reproduces exactly and survives the Friday, early-month, scaling, outlier and SPY checks; it is weaker in 2020 to 2022 (ratio 1.23, p 0.13).** Own code (`check.py`, own seed), QUBE's price file and date file; output `result.txt`.

| Check | Payroll days | Comparison | Ratio | p |
|---|---|---|---|---|
| Reproduction | 1.05% (n 142) | 0.66% (n 2,456 no-event days) | 1.60 | under 0.0001 |
| Friday placebo (131 of the 142 are Fridays) | 1.08% (n 131) | 0.62% (n 377 no-event Fridays) | 1.73 | under 0.0001 |
| Early-month placebo | 1.05% | 0.70% (n 778 no-event days dated 1st to 10th) | 1.50 | under 0.0001 |
| Scaled by the prior 21 sessions' median move | 1.32 | 0.95 | 1.39 | 0.0008 |
| 2015 to 2019 | 0.85% (n 60) | 0.48% | 1.77 | 0.0010 |
| 2020 to 2022 | 1.18% (n 36) | 0.95% | 1.23 | 0.13 |
| 2023 to 2026 | 1.18% (n 46) | 0.68% | 1.73 | 0.0008 |
| Without the three largest payroll days | 1.02% (n 139) | 0.66% | 1.55 | under 0.0001 |
| SPY, same days | 0.66% | 0.48% | 1.39 | 0.0018 |
| The session AFTER payrolls | 0.65% | 0.66% | 0.99 | 0.55 |

**What the check adds to QUBE's reading**
- **The lift is in the middle of the distribution, not the tail.** A move over 1%: 52% of payroll days against 34% of ordinary days. A move over 2%: 12% against 11%, no difference. Payroll days make an ordinary-sized move more likely; they have not made a large one more likely.
- **No direction.** Up 57% of payroll days against 55% of ordinary days.
- **It is the release day only.** The next session is an ordinary day.
- **Weakest when everything was already moving** (2020 to 2022: ratio 1.23, p 0.13). QQQ's median daily move over the 21 sessions to 12/02 is 1.40%, with 13 of 21 over 1% and 8 over 2%, so the present is closer to that regime than to the calm ones. The scaled row is the fairer guide for Fri 12/04: about 1.4 times the recent typical day, which is 1.85% on 1.40%. That figure is arithmetic on two medians, not a forecast.
- **KRE does not share it.** KREW's own event-day table finds no payroll-day difference for KRE the sample supports (`AGENTS/KREW/FACT_SHEET.md`, the Fed-days line); not re-run here.

**Limits.** One price vendor (Yahoo adjusted closes, QUBE's file, not re-pulled). Payroll dates are QUBE's, from the St. Louis Fed's release calendar because BLS refused automated access; PROME checked only their weekday pattern (131 Fridays, 11 others), not each date. Close-to-close returns: the 08:30 ET reaction and the rest of the session are not separated. What options charge for Friday's move was NOT read; that is the option chain's and VIOLET's and TERRY's to say.

**States:** IMPLEMENTED and RUN by PROME; no independent reader of this check.
