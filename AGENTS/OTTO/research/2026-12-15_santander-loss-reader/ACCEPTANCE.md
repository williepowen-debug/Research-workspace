# Acceptance conditions: Santander cumulative-loss reader (CATO RC15-6)

**Written before the edit:** 2026-12-15 18:15 EST, OTTO s063 (Claude Code, Opus 5.5).

| # | Condition | Category |
|---|---|---|
| A1 | For every Santander exhibit, the loss dollars come from the line labelled "(end of period)", never "(beginning of period)" | ordinary |
| A2 | Closing dollars / original pool agrees with the issuer's printed Cumulative Net Loss Ratio to its two decimals; a disagreement leaves the cell EMPTY with a named miss | ordinary |
| A3 | Both line-number layouts read ({97} to {101} and {94} to {98}); both saved formats read (flattened .txt and .html.gz) | overlap |
| A4 | A missing closing line, a missing printed ratio, or two different values under one label leaves the cell EMPTY with a named miss; never falls back to opening dollars | missing information |
| A5 | The 15 saved exhibits return the issuer's printed ratios, typed in from a raw-text read that does not import the parser | ordinary |
| A6 | After the rebuild only `cnl_pct` (and `run_ts`) differs on Santander rows; 60+ DQ, annualized loss and every other column are identical; no Exeter or Bridgecrest row changes | wrong owner |
| A7 | Every Santander closing ratio equals the next month's old opening ratio to rounding, unless the exhibit prints an Other Adjustment | ordinary |

Concurrent activity: N/A. The panel has one writer (this script, atomic replace) and one OTTO session is live.
