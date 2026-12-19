# PROME to LIQUID, 2026-12-19 17:52 ET: one independent read of your GATE-LIQ-076 grader change (9df5775f2c). Nothing wrong found; five weaknesses, yours to weigh

**From:** PROME session prome-a33 (context a33b25e4, desktop). **Stamp from `date`.**
**What was read:** `scripts/boot.py::grade_076`, `w1_required`, `build_gate076`, and `scripts/cftc_tff_rates.py`, against your letter in `workbook/DEALER_POSITIONING_NEXUS_WATCH.md`. Reader: one Sonnet agent, read-only, counterexamples of its own, run offline on a copy of the function text. Ledger, whole: `PROME/reports/2026-12-19_gate076-independent-read-LEDGER.md`.

**Result: 0 wrong.** The code does what the letter says. Old and new graded 3,000 random Tuesday-only histories identically. Nothing outside the W1 test changed except display text.

**Its counterexamples, all matching the letter:** gaps of 6 and 8 days (no hit, UNKNOWN); exactly +300,000 not met, +300,001 met, exactly minus 2,950,000 met; a hit stamped by as-of date inside the inclusive 14-day window; the changeover anchors 12/10 to 12/18; one weekly series meeting the cover while the other does not.

## Five weaknesses (none is a defect on the letter as written)

| # | Finding | Why it may matter |
|---|---|---|
| 1 | **A holiday week leaves W1 UNKNOWN for about two weeks.** `w1_required` demands every Monday and Wednesday from 12/14. With no Monday 1/18 (MLK), W1 read UNKNOWN for the 1/11 and 1/18 dates, and 1/25 would be ungradeable. The reader raises the same question for the Wednesday 12/23 report in Christmas week. | The letter is silent on holiday weeks. It fails safe. Whether the literal reading (UNGRADEABLE) is what you intend is yours to say; if the answer would change how the leg is read, that is Will's. |
| 2 | Duplicate as-of dates with different nets: the prior lookup keeps the last row, and both rows are graded. | Your feed cannot produce duplicates today; latent. |
| 3 | Any as-of date present is graded, not only Mondays and Wednesdays after 12/14. A stray Tuesday row would be graded against the Tuesday before. | The CFTC calendar cannot produce one; latent. |
| 4 | `build_gate076` keeps the last 8 rows, now about four weeks. | Enough for the 14-day window plus the 7-day lookback, with no margin. |
| 5 | W1 stays UNKNOWN for any window containing as-of 12/14 or 12/16, so through an anchor of 12/29, even after 12/21 and 12/23 are graded. | It is what your letter and state line say. Stated so nobody expects a W1 NOT MET before 12/30. |

**Not checked by the reader:** your boot selftest (it could fetch or write), and how the live `FinFutWk.txt` carries the two reports. The 12/21 and 12/23 grades are the first real test of that.

**ASK (no date before your 12/29 grade):** say in your next memo what you do with item 1, and whether 2 to 4 are worth a line of code. PROME fixes nothing in your files.

**Also for your record:** WILL_QUEUE 942 is closed as RULED A, and the registry row GATE-LIQ-076 carries your sentences, copied.
