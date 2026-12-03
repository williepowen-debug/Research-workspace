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

---

## RESULTS (run 2026-12-03 09:27 ET, after the rules commit; `scripts/run.py` → `out/run.txt`, `out/readings.csv`, `out/prices_adjusted.csv`)

QQQ and SPY dividend-adjusted closes 1999-03-10 to 2026-12-02 (6,977 sessions), Yahoo, one vendor. 38 tests on the FULL span, 10,000 permutations, seed 20261203. One fix before these figures: the first run counted December 2026 (2 sessions so far) as a December; it is now excluded (`run.py`, "the current month is incomplete").

**One of 38 readings survives the correction, and only just; one more is NOMINAL. QQQ has no calendar pattern worth acting on.**

| Reading | Series | n | Median | Positive | Baseline median / positive | p | Label | 2004 on: median / positive |
|---|---|---|---|---|---|---|---|---|
| First 10 sessions of the year | QQQ − SPY | 27 | +1.51 pp | 63% | +0.18 pp / 54% | 0.0013 | TESTED, INFORMATIVE ⚠️ SPAN-DEPENDENT | +0.28 pp / 55% (n 22) |
| First 10 sessions of the year | QQQ | 27 | +2.30% | 70% | +0.87% / 60% | 0.09 | TESTED, NO EDGE | +0.84% / 64% |
| October | QQQ | 28 | +4.49% | 61% | +1.42% / 59% (all months) | 0.022 | NOMINAL | +4.00% / 57% |
| December | QQQ | 27 | +0.45% | 52% | +1.42% / 59% | 0.46 | TESTED, NO EDGE | +0.53% / 55% |
| December | QQQ − SPY | 27 | −0.75 pp | 44% | +0.33 pp / 56% | 0.07 | TESTED, NO EDGE | −0.30 pp / 50% |
| Last 10 sessions of the year | QQQ − SPY | 27 | −0.44 pp | 37% | +0.18 pp / 54% | 0.12 | TESTED, NO EDGE | −0.32 pp / 36% |
| 5 sessions around the Dec reconstitution | QQQ | 27 | +0.04% | 52% | +0.50% / 57% | 0.43 | TESTED, NO EDGE | +0.27% / 55% |
| Turn of month | QQQ | 332 | +0.83% | 63% | +0.54% / 58% | 0.11 | TESTED, NO EDGE | +0.83% / 65% |
| Expiry week, quarterly | QQQ | 111 | +0.44% | 59% | +0.50% / 57% | 0.83 | TESTED, NO EDGE | +0.56% / 62% |
| Expiry week, other months | QQQ | 222 | +0.14% | 52% | +0.50% / 57% | 0.09 | TESTED, NO EDGE | +0.07% / 52% |

Every other month and both series: TESTED, NO EDGE (full table in `out/run.txt`).

⚠️ **The one survivor is fragile.** Its p-value is 13 of 10,000 random draws against a cut-off of 13.2 (0.05/38): one draw more and it fails. And it lives in 1999–2003: from 2004 the early-January lead over SPY is +0.28 pp, 55% of years, ordinary. By the rule, it is reported as span-dependent; nothing a decision rests on uses it.

**Pattern SEEN, not tested as a pair:** QQQ tends to lag SPY in December (median −0.75 pp, 12 of 27 years ahead) and lead it in early January (+1.51 pp). In the 2004-on span both halves shrink toward zero (−0.30 and +0.28 pp).

### December 2026: base rates beside QUB-01 (history, not a revision)

From the close of the 2nd December session (2026: 12/02, 666.26):

| Span | To year-end: n / median / up | To 1/15: n / median / up | Years at or above −2.44% by 1/15 (QUB-01's line) |
|---|---|---|---|
| FULL 1999– | 27 / +0.58% / 52% | 27 / +2.31% / 63% | 78% (21 of 27) |
| 2004– | 22 / +0.89% / 55% | 22 / +2.40% / 68% | 77% (17 of 22) |

The unconditional calendar base rate for QUB-01's line is about 77–78%. QUB-01 stands at 65% because its inputs are conditional (chips lagging, the recent V-rebound failures, rates); the calendar adds nothing that would move it.
