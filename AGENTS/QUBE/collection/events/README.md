# QUBE event-day table (SET 3B)

## Definitions (written before `build.py` read any outcome; the commit is the timing receipt)

**Dates:** `sources/event_dates.tsv` (payrolls, CPI, FOMC decisions, earnings of the five largest holdings by A2's drift weight: AAPL, NVDA, MSFT, AMZN, MU), built from primary calendars (BLS or St. Louis Fed release dates, federalreserve.gov, SEC 8-K Item 2.02), each row marked PRIMARY, OFFICIAL-SECONDARY or UNCONFIRMED. The event day is the **reaction session**: the release date for pre-open or intraday releases, the next trading day for after-close earnings.
**Return:** QQQ close-to-close % return on the reaction session (Yahoo adjusted closes, SET 2C `sources/`), 2015-01-02 to 2026-12-02. One vendor.
**Per class:** count; median absolute move; share of days up; the three largest absolute moves with dates. **Baseline:** every day in the window that is a reaction session of no class.
**Does a class differ from ordinary days?** A one-sided permutation test on the median absolute move: draw 10,000 random samples of baseline days, each the size of the class, with a fixed seed of 20261202. p = the share of draws whose median is at least the class's. A class "moves more than ordinary days" only if p < 0.05, AND the README says that 8 classes were tested (so about 0.4 false positives are expected at that level). The share-of-days-up is reported against the baseline share, without a test. Descriptive only: no gate, trigger or rule.

## Result, run 2026-12-02 (`EVENT_DAYS_SUMMARY.tsv`, per-day `EVENT_DAYS.tsv`, `result.txt`)

Window 2015-01-02 to 2026-12-02. Baseline (2,456 days with no event of any class): median absolute QQQ move 0.66%, 55% up. Dates: `sources/event_dates.tsv` (630 rows). Payrolls and CPI are OFFICIAL-SECONDARY: BLS refused automated access (403), so the St. Louis Fed's ALFRED release dates were used. FOMC and earnings are PRIMARY (federalreserve.gov; SEC 8-K Item 2.02, accepted after 16:00 ET in all 240). Rebuild: `sources/scripts/build_events.py` (offline from `sources/raw/`).

| Class | n | Median abs move | Up | p (larger than baseline) | Moves more? |
|---|---|---|---|---|---|
| Payrolls | 142 | 1.05% | 57% | <0.0001 | **YES** |
| CPI | 142 | 0.73% | 61% | 0.17 | no |
| FOMC decision | 98 | 0.67% | 56% | 0.43 | no |
| AAPL earnings (next session) | 48 | 0.90% | 56% | 0.044 | YES, marginal |
| NVDA earnings | 48 | 0.55% | 65% | 0.78 | no |
| MSFT earnings | 48 | 1.05% | 50% | 0.006 | YES |
| AMZN earnings | 48 | 1.00% | 52% | 0.010 | YES |
| MU earnings | 48 | 0.71% | 65% | 0.34 | no |

**What the sample supports:** payroll days clearly move QQQ more than ordinary days, a result well beyond what 8 tests would produce by chance. MSFT and AMZN earnings sessions probably do, but they overlap: AAPL, AMZN and MSFT often report in the same week, and several reaction sessions are shared (e.g. 2022-04-29 is both AAPL and AMZN). So these three are not three independent findings. AAPL's p of 0.044 is within the false positives expected from 8 tests. CPI and FOMC days do not differ in their median, although the largest single moves sit on them (2022-11-10 +7.38% on CPI; 2020-03-16 −11.98% on an emergency FOMC). NVDA's own results have not moved QQQ more than an ordinary day (median 0.55%). Confounding: 2025-04-04, the largest payroll-day move (−6.21%), was also the second day of the tariff selloff.
**Upcoming:** payrolls Fri 12/04 08:30; FOMC Wed 12/09 14:00 (the Fed calls the date tentative until confirmed); CPI Thu 12/10 08:30; Micron 12/17 after the close, reaction 12/18 (Micron's own announcement, read on a copy because Micron's site is blocked: UNCONFIRMED). Next MSFT, AAPL, AMZN and NVDA dates are vendor estimates (UNCONFIRMED), late January to late February 2027.

## Prospective record (rule written 2026-12-03 16:11 ET, before the 12/04 release; the commit is the timing receipt)

**Rule (one line):** each payroll reaction session from Fri 2026-12-04 on is one prospective observation, logged in `PROSPECTIVE.tsv`: QQQ's absolute regular-session close-to-close move (Yahoo daily closes, re-pulled after 16:15 ET that day), counted a **lift day if it is at least 0.66%**, the ordinary-day median above; with no payroll effect about half would be lift days, and in the 142 days above 63% were (90 of 142; 74% of the 46 since 2023).
Also recorded for each, without a verdict: whether the move reached 1.00% (52% of the 142) and 1.25% (39%; TERRY's CAL-0013, p 0.50 for 12/04, is graded by TERRY in `AGENTS/TERRY/CALIBRATION.tsv`). The tally is descriptive: it moves no score, sets no gate, and no count is fixed here at which it would confirm or retire the finding (PROME's word 2026-12-03 16:10 ET on Will's 15:15 ET direction: no new test, no score). The 142 retrospective days were measured after the results were known; these are the first written in advance. 12/04 has no QQQ ex-dividend, so the adjusted and unadjusted moves agree.
