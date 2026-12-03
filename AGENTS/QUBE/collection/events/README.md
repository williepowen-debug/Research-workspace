# QUBE event-day table (SET 3B)

## Definitions (written before `build.py` read any outcome; the commit is the timing receipt)

**Dates:** `sources/event_dates.tsv` (payrolls, CPI, FOMC decisions, earnings of the five largest holdings by A2's drift weight: AAPL, NVDA, MSFT, AMZN, MU), built from primary calendars (BLS or St. Louis Fed release dates, federalreserve.gov, SEC 8-K Item 2.02), each row marked PRIMARY, OFFICIAL-SECONDARY or UNCONFIRMED. The event day is the **reaction session**: the release date for pre-open or intraday releases, the next trading day for after-close earnings.
**Return:** QQQ close-to-close % return on the reaction session (Yahoo adjusted closes, SET 2C `sources/`), 2015-01-02 to 2026-12-02. One vendor.
**Per class:** count; median absolute move; share of days up; the three largest absolute moves with dates. **Baseline:** every day in the window that is a reaction session of no class.
**Does a class differ from ordinary days?** A one-sided permutation test on the median absolute move: draw 10,000 random samples of baseline days, each the size of the class, with a fixed seed of 20261202. p = the share of draws whose median is at least the class's. A class "moves more than ordinary days" only if p < 0.05, AND the README says that 8 classes were tested (so about 0.4 false positives are expected at that level). The share-of-days-up is reported against the baseline share, without a test. Descriptive only: no gate, trigger or rule.
