# 4B — QQQ calendar effects (SET 4, PROME packet 2026-12-03, topic 4)

**Status:** RULES ONLY. Written and committed before any return is computed; the commit is the timing receipt.

## Data
- QQQ and SPY daily closes from Yahoo, **dividend-adjusted** (`auto_adjust=True`), pulled at run time and saved to `out/` with the pull time. QQQ starts 1999-03-10; the last bar used is the last complete regular session before the run. One vendor.
- **Two spans, always shown side by side:** FULL (1999-03-10 on) and EX-BUBBLE (2004-01-02 on). The test is run on FULL, as PROME asked. EX-BUBBLE is the charter's default for anything a decision rests on (`collection/RESEARCH.md` § 1). If the two disagree, the result is reported as span-dependent.

## Readings (each one is a recurring window; one return per occurrence)

| # | Reading | Occurrence return |
|---|---|---|
| 1–12 | Each calendar month | close of the prior month's last session → close of the month's last session |
| 13 | Turn of month | close 4 sessions before month-end → close of the 3rd session of the next month (the last 3 and first 3 sessions, 6 sessions) |
| 14 | Monthly options-expiry week, non-quarterly months | close of the session before the week's Monday → close of the third Friday (or the last session that week if Friday was closed) |
| 15 | Quarterly-expiry week (Mar, Jun, Sep, Dec) | same, in the quarterly months |
| 16 | Five sessions around the December reconstitution | effective date E = first session after the third Friday of December (the methodology's rule, applied to every year); close of E−3 → close of E+2 |
| 17 | Five sessions around the March, June and September rebalances | same construction, first session after the third Friday |
| 18 | Last ten sessions of the year | close of the 11th-last session → close of the last session |
| 19 | First ten sessions of the year | close of the prior year's last session → close of the 10th session |

Each reading is computed for **QQQ** and for **QQQ minus SPY** (pp): **38 tests** on the FULL span.

## Baseline and test (fixed now)
- **Baseline:** every window of the same number of sessions, starting on any day in the span (overlapping). Calendar months (1–12) are compared with all calendar months instead.
- **Per reading:** count, median, share positive, the same for QQQ minus SPY, and the baseline's median and share positive.
- **Test:** a permutation test. Draw 10,000 random sets of baseline windows (months for readings 1–12), each set the same size as the reading's occurrences, and compare their medians with the reading's median, two-sided. The random seed is fixed in the script.
- **Labels:** TESTED, INFORMATIVE only if p < 0.05/38 = 0.0013 (Bonferroni for 38 tests) AND the reading has at least 20 occurrences. **NOMINAL** = p < 0.05 without surviving the correction (named, never counted as an edge). Otherwise TESTED, NO EDGE. Under 20 occurrences: TOO FEW TO SAY. The number surviving the correction is stated in one line.

## December 2026 application (base rates beside QUB-01, never a change to it)
- **Calendar point:** the close of the 2nd session of December in each past year (2026-12-02 was the 2nd session; its close is 666.26).
- **To year-end:** that close → the last session of December. **To 1/15:** that close → the last session on or before January 15.
- **Reported, per span:** count, median, share up; and the share of years in which the return to 1/15 was at or above −2.44%, which is QUB-01's line (650.00 from 666.26). It is shown beside QUB-01's 65%, as history, not a revision.
