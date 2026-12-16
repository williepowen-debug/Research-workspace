# Acceptance conditions, part 2: exact rounding, signed values, and a re-read that comes back worse (PROME DOCKET line 1677, CATO RC15-6 residue)

**Written before the edit:** 2026-12-15 20:24 EST, OTTO s064 (Claude Code, Opus 5.5).

| # | Condition | Category |
|---|---|---|
| B1 | CATO's case: closing dollars 167,806,000.00 on 1,609,643,527.83 (10.425041%) beside a printed 10.42% leaves the cell EMPTY with a named miss. The comparison is the cent amounts rounded half up to two decimals, equal to the printed figure, with no tolerance | boundary |
| B2 | A value printed as a negative, "(x)", "$ (x )", "-$x" or "-x", on any field of any of the three issuers, is never read as positive: EMPTY with a named miss | ordinary + class |
| B3 | Line references such as "(46 )" and "{97}" and the empty-cell em dash are not mistaken for a sign | overlap |
| B4 | CATO's case: the SAME filing re-read with a blank where the ledger holds a figure keeps the whole earlier row, names the field and the reason in the output, and the run ends with a non-zero code | missing information |
| B5 | A LATER filing (amendment) with a blank replaces the row and the blank stands, named in the output; it is never filled from the older report | wrong owner |
| B6 | The same filing re-read with a CHANGED figure still replaces (a parser repair must be able to correct history) | ordinary |
| B7 | A deliberate tightening that should blank an old figure has one explicit route (`--accept-blanks`); it is never the default | ordinary |
| B8 | An INVALID earlier row is not protected by B4 | ordinary |
| B9 | All 168 ledger exhibits, re-read at their SEC addresses, return the 840 metric cells now on file; the ledger file is not rewritten | ordinary |

Concurrent activity: one OTTO session live (process list, 20:20 ET); the ledger has one writer.

## Result, 20:25 ET (output: `part2_out.txt`)

> **CORRECTED 2026-12-16 15:31 EST (s065): B2 was NOT met on 12/15, and its test did not test it.** An independent reader (`PROME/reports/2026-12-16_reader-ledger_otto-panel-reader-second-repair.md`, findings 1 to 3) showed that a negative in parentheses was passed over and the next number in the exhibit returned, status OK, code 0. B2 is replaced by `ACCEPTANCE_3.md`. The same read confirmed B1, and B4 and B5 with limits that `ACCEPTANCE_3.md` also takes up. The exit code for a listed item is now 3, not 1.

B1 and B3 to B9 met as written; B2 not met (was: "B1 to B9 all met"). `--selftest` 63 of 63 (was 43). All 168 ledger exhibits were fetched again at their SEC addresses and returned all 840 metric cells unchanged, before and after the edit; the ledger file is byte-identical. Breaking each of the six guard lines in turn makes `--selftest` fail.

**Not covered (as written 12/15; both are covered by `ACCEPTANCE_3.md`).** A minus sign printed after the number; a same-day amendment filed by a different filing agent (accession numbers do not order across agents). Neither occurs in the 168 exhibits on file (signs) or on the ledger (same-day pairs). Part 2 is tested by OTTO only; CATO's independent read covers part 1.
