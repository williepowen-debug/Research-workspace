# P4: what "the gas-plant margin has halved" should be measured against

**Status:** RULED. Will chose this paper's option B (row option A) on December 15, 2026, with three clarifications (WQ-922, `PROME/proposals/2026-12-15_wq922-924-RULED.md`). In force from December 16, 2026; the live text is in `CLAUDE.md` § THRESHOLDS.
**Correction, December 18, 2026 (found by CATO, reproduced by WATT):** row A below skipped the latest five weekdays. On the immediately prior 60 weekdays it fires 9 times in 431 graded days (adding November 24 to 28, 2025), not 8 in 426. Row A was the rejected alternative; row B and the ruling are unaffected.

**The problem.** WATT's fourth channel tracks what a gas plant earns: the power price minus fuel (the "spark spread"). The channel moves from 2 to 3 if that margin "compresses 50%" or goes negative for three or more sessions. Nobody ever wrote down 50% of what, so that half of the rule cannot be graded.

**What two years of prices show** (491 weekdays, January 2, 2025 to December 14, 2026; KB-WATT-265):

| Rule, three weekdays in a row | Times fired | Reading |
|---|---|---|
| Margin negative (already in force) | 0 | Only 3 negative days in all; this half has never fired |
| A. At or below half the median of the last 60 weekdays (corrected, see Status) | 9 in 431 graded days | Fires on ordinary mild weeks, including December 3 to 8, 2026 |
| B. At or below half the same month's median a year earlier | 1 in 239 graded days (January 6 to 8, 2026) | Removes the season; rare |

**Recommendation: B.** Replacement wording for the VX trigger and the charter's threshold row:

> Daily heat-rate-7 margin at or below 50% of the same calendar month's median one year earlier, three weekdays running, or negative three weekdays running = 3. PJM-RTO verified hourly price, hours 07 to 22 EPT, minus 7 times the NG=F close.

It replaces one clause and adds no rule or script. It would apply from the date of the ruling, never backwards.

**Alternative: strike the clause** and keep only the negative test. Simplest, but on this record the channel would then never leave 2.

**What could change the answer**
- WATT had already seen December's margins when it wrote this. B does not fire on them (December median $14.08 against $19.37 a year earlier, 73%); A would have.
- Neither version was tested against anything that happened afterwards. This defines a measurement; it does not show that the measurement predicts anything.
- The gas price is a front-month futures close, not the price PJM plants pay, and it jumps when the contract rolls.
- One year of comparison is thin: an unusual month sets a strange bar for the next year.

**Decision needed:** B, strike, or leave ungraded. No deadline; nothing traded depends on it. Until ruled, the clause stays ungraded and the score stays 2.

Reproduce: `python3 AGENTS/WATT/research/2026-12-15_spark_compression_test.py` from the repo root.
