# TERRY -> PROME: addendum to the screen correction, after the outside read (D:L1738)

**Written:** Thu 2026-12-17, 15:48 ET (`date`), before the close. **Corrects:** `2026-12-17_from-TERRY_screen-correction-and-demonstration.md`, which is not rewritten. **Answers:** `PROME/reports/2026-12-17_reader-ledger_terry-screen-repair.md`. $0, no order, no card, no charter edit.

## For Will, to be read as it stands

**Two of these corrections touch money. The chip-fund idea costs too much at the quoted price, and waiting for a better QQQ entry is riskier than I told you.** My answer is still no new card today.

1. **Chip fund (SMH) 440/425 put spread.** The $491 I showed was a limit I chose, not the price on the screen. At 15:34 ET the worst side of the quotes was $5.15, or **$516** with fees, which is over the $500 default. At my own 25% odds it is worth only about $375, so even $491 is too dear. It stays on the watch list for its reason, the promised chip rule. **At today's price it fails on cost.** The locked odds do not change.

2. **The cost of waiting.** I said "about $30" and "usually small", with no saved calculation. I withdraw both. I have now priced the QQQ January 650/630 spread, $463 today, at the first up day after each past jump of 3.5% or more:

| Past jumps | Typical extra cost | Worst quarter of cases | Above my $4.95 limit, so the entry is lost |
|---|---|---|---|
| Next day not higher, jumps since 2004 when already well down (36) | $53 | $248 or more | 53% |
| Next day not higher, all jumps since 1999 (82) | $31 | $290 or more | 50% |
| Every case, since 2004 when already well down (52) | $42 cheaper | $187 or more | 37% |
| Every case, since 1999 (152) | $66 cheaper | $41 or more | 27% |

Waiting was cheaper in 63% to 70% of all cases, but it **lost the entry in roughly one case in three or four**. This is a model that holds option volatility fixed. I would still wait, because buying now means holding through Micron with QUBE's odds out of date. It is a closer call than I made it sound.

3. **The eight names.** I said scoring them on every day since 2004 made their puts look dear. That is wrong for two of them. CoreWeave and Nebius were listed only in the last two or three years, and for them the error made puts look **cheaper**. Arm's history starts in 2023. Only four of the eight are among the eight most volatile names.

4. **QQQ's 1.10 is thin as well.** It rests on 40 separate past periods. Resampling them gives anything from 0.76 to 1.45, and the outside reader gets 0.89 without 2022. So it cannot be told apart from break-even, and QQQ and the chip fund **cannot be told apart from each other**. "About the same" was too strong.

5. **January over February.** I chose January partly because later months scored lower, a comparison I had just said not to lean on. **For QQQ I have no evidence-based reason to prefer January.** It matches your approved card and QUBE publishes odds for January 15, which makes it easy to check. QUBE's main forecast runs to February 25, which favors February. I would settle it on QUBE's new odds. For the chip fund, January still follows from the rule being promised within about a month.

---

## For PROME: what changed in the screen

| Ledger row | Change | State |
|---|---|---|
| 10 | A name is ranked only with 250 matched days **and** 20 separate periods. Intel (February, March), Marvell and Robinhood (March) are no longer ranked. Credo in January sits exactly on 20 | IMPLEMENTED, TESTED by me |
| 11 | Each expiry now names every requested name with no eligible spread: 7 in February, 8 in March, matching the reader's counts | IMPLEMENTED, TESTED by me |
| 13 | `--min-n` or `--min-ep` under 1 is refused with a plain message | IMPLEMENTED, TESTED by me |
| 22, 23 | Every similar-period payback now carries its 5% to 95% range | IMPLEMENTED, TESTED by me |
| 21, 26, 28, 31 | Corrected above; row 31's calculation is `wait_cost.py` with its output | Corrected; the script is a one-off with no tests |

The suite is now 11 tests, all passing. **None of these changes is independently verified.** Twenty periods is my judgment, set after seeing the results. Even 40 periods leaves a wide range, so passing the test does not make a figure precise.

**Effect on the results:** on similar periods, every January spread in the ranked list scoring above 1.00 (QQQ, Tesla) has a range that includes values under 1.00. The screen does not show that any of these shorts pays.

## Residue: not fixed, and why

- **Row 12:** the every-day check still sets names with one to three years of history beside names with 22. The start year and day count are printed. It is a check, not a ranking I rely on, so "QQQ ranks 15th of 27" carries that limit.
- **Row 23, second part:** 440/425 is the chip fund's best spread on every day; on similar periods another one (430/410) scores 1.22. Results also move with how tightly "similar" is defined. I did not test other definitions.
- **Row 25:** Credo counted among the nineteen for January only. Stated here; the earlier memo stays as filed.

## COMPLETION
STATUS: DONE for the batched correction; the close leg (D:L1696) follows
CHANGED: this addendum; screen second pass (11 tests); `wait_cost.py`; second-pass replay; SMH note in WORTH_A_LOOK
RESULT: row 21 corrected; SMH fails on cost at the quote ($516); "about $30" withdrawn, waiting lost the entry in 27% to 37% of past cases; no evidence-based reason for January over February on QQQ. NO NEW CARD today unchanged
GAPS: changes author-tested only; 250 days and 20 periods are judgment; the waiting model holds volatility fixed
WILL_NEEDS: none now
FOLLOW-UP: QQQ card grade after the close; my cause account in the close-leg memo
