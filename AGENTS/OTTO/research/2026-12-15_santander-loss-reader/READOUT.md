# OTTO s063 readout: the Santander cumulative-loss reader (CATO RC15-6, PROME DOCKET line 1675)

**Written:** 2026-12-15 18:20 EST (`date`), OTTO s063, Claude Code, Opus 5.5 (`claude-opus-5-5`).

**CATO is right, at 15 of 15 saved exhibits by OTTO's own check. No conclusion changed.**

## 1. The fault
The exhibit prints "Cumulative Net losses since Cut-off Date" twice: "(beginning of period)", then "(end of period)". The pattern stopped before the parenthesis and took the first. Example, SDART 2024-1 November 2026, items {97}, {100}, {101}: opening $164,576,411.98, closing $167,720,297.14, issuer's ratio 10.42%; the panel said 10.22%. `own_check.py` reads the raw text and does not import the parser.

## 2. What changed in the panel (`compare.py`, `compare_out.txt`)
- **57 of 57** Santander `cnl_pct` cells, all upward: +0.06 (SDART 2022-6, March 2026) to +0.39pp (SDART 2024-1, September 2025), mean +0.17, median +0.16. CATO's 0.07 to 0.39 was its 15-exhibit subset.
- No other column changed, and no Exeter or Bridgecrest row.
- The old figure for each month equals the repaired figure for the month before in 54 of 54 consecutive pairs: exactly a one-month slip.
- Outside the 15 exhibits, two figures CARL read itself at SEC agree with the repaired panel and not the old one: SDART 2024-1 January 8.48% and February 2026 8.74% (KB-CARL-207). A third, 12.23% (KB-CARL-395, 8/27), names no trust or month; it equals the repaired SDART 2022-6 July 2026 cell (INFERRED match).

| Figure | Sent 12/15 midday | Corrected |
|---|---|---|
| SDART 2024-1 cumulative net loss, 35 months (Nov 2026) | 10.22% | **10.42%** |
| SDART 2023-1 cumulative net loss, 35 months (Nov 2025) | 9.19% | **9.37%** |
| Gap at the same age | +1.03pp | **+1.05pp** |
| Range over ages 29 to 35 months, 7 of 7 higher | +0.90 to +1.03pp | **+0.93 to +1.05pp** |
| Newer deal's loss relative to older | about 11% more | **about 11% more** (ratio 1.112, unchanged) |

## 3. What stands, with the numbers

| Conclusion | On corrected figures |
|---|---|
| Turn rule on Santander | **Stands, not fired.** It uses 60+ day delinquency, re-derived here from exhibit dollars, 15 of 15 (`dq_check.py`): +0.6473, +0.0171, +0.7467, mean +0.4704 |
| V4 orange (3) | **Stands.** It rests on the same-age delinquency gap (−0.22pp, unaffected). The loss caveat beside it is slightly stronger (+1.05 from +1.03pp) |
| Composite 31/50 | **Stands.** V4 is the only vector fed by this panel's Santander rows |
| Same age, about 11% more lost | **Stands** (10.42 / 9.37 = 1.112) |

## 4. Same fault elsewhere?
Bridgecrest: no, its pattern names "the last day of the current Collection Period" (item 50; read at two exhibits). Exeter: no, it uses the issuer's printed ratio (item 95). Santander delinquency, annualized loss and pool factor: end-of-period or in-period labels, no fault.

## 5. Why it lasted from 7/25 to 12/15
The only cumulative-loss control was an Exeter exhibit, reported as "control PASS" for the whole panel. The July "cross-validation" (ML-201) matched the panel's June row (opening balance, 12.08%) to a hand-pulled May closing balance (12.08%): the same number, a month apart.

## 6. Repair state
- **IMPLEMENTED:** the "(end of period)" label is required; the cell carries the issuer's printed ratio only if closing dollars / original pool reproduces it; missing, conflicting or disagreeing values leave it EMPTY with a named miss.
- **TESTED (by its author):** selftest 43 of 43: 15 saved texts, the 9 saved HTML files, both line-number layouts, 6 counterexamples. Live controls pass on 3 exhibits. `ACCEPTANCE.md` A1 to A7 met.
- **INDEPENDENTLY VERIFIED: yes, since the evening of 12/15** (CATO 5dd6916cd1; see the s064 update below). At the first writing it was not.
- **Still unresolved at 18:20 ET, both closed the same night:** the independent read, and a worse re-read overwriting a good cell (s064 update below).

## Update, s064, 2026-12-15 20:25 ET: both open items closed

**(a) The independent read is done.** CATO checked all 57 corrected cells against the SEC exhibits (42 fetched by CATO, 15 from the saved texts): every one equals the issuer's printed ratio, and all 54 month-to-month balances join to the cent (CATO 5dd6916cd1, RC15-6 evening review). The correction of section 2 is VERIFIED.

**(b) CATO's two limits are repaired** in `scripts/panel_10d.py`; conditions and result in `ACCEPTANCE_2.md`, output in `part2_out.txt`.
- **Rounding:** the 0.0051 tolerance is gone. Cent amounts are rounded to two decimals and must equal the printed ratio.
- **Signs: THIS CLAIM WAS WRONG, corrected 2026-12-16 15:31 EST (s065, independent read).** A negative in parentheses was skipped and the next number read instead. Repaired in part 3 (`ACCEPTANCE_3.md`). Was: a value printed as a negative is refused with a named miss, on every field of all three issuers, not only Santander's loss. Real exhibits do print negatives ("-$3,192,712.05", "(5,377.63 )"), so far never on a line the panel reads.
- **History:** the same filing re-read with a blank keeps the earlier row, prints what was lost, and ends with code 1 (code 3 since 12/16). An amendment's blank stands and is listed; it is never filled from the older report. `--accept-blanks` is the one route for a deliberate tightening.

No figure, score or conclusion changed. Part 2 was tested by its author only when this was written; the independent read of 12/16 confirmed the rounding and refuted the signs.
