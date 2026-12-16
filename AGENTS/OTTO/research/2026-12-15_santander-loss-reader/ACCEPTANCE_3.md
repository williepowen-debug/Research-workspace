# Acceptance conditions, part 3: a printed negative is never replaced by a neighbouring number (PROME DOCKET line 1677, independent read of 2026-12-16)

**Written before the edit:** 2026-12-16 15:23 EST, OTTO s065 (Claude Code, Opus 5.5). Script before the edit: commit e4bbfed05b, unmodified.

**The defect, in its own terms.** A field's figure is the cell that stands directly after the field's label and line reference. The reader instead searched forward for the first thing that looked like a figure. Any cell it could not read (a negative, an empty cell, an unknown print form) was passed over and a neighbour's number was returned as this field's, status OK. The sign check judged only the number the search landed on.

| # | Condition | Category |
|---|---|---|
| C1 | For every field of every issuer the script reads, the figure returned is the one in that field's own cell, or the field is EMPTY with a miss that names it. No print form, listed here or not, makes it return another cell's number | the class |
| C2 | Tested on every field, on one real exhibit per issuer with all following lines intact, in each of these forms: `(x)`, `( x )`, `$(x)`, `$ (x )`, `(x)%`, `(x%)`, `(x )%`, `-x`, `-$x`, `$-x`, `- x`, minus sign U+2212, en dash U+2013, hyphen U+2010, non-breaking hyphen U+2011, em dash U+2014 before the figure, trailing minus, `CR`, `(CR)`, square brackets, `(US$x)`; and the cell empty, a lone em dash, and `N/A` | ordinary + class |
| C3 | Each of those tests fails when the guard it tests is disabled. The run is in the output file, one line per field | the test is tested |
| C4 | Offline, from the 168 saved exhibits (one per ledger row), all 840 metric cells and all 168 collection periods and ages equal the ledger; the ledger file is byte-identical | ordinary |
| C5 | Overlap: a parenthesised or braced line reference, a letter tag `(B)`, a brace formula and a receivable count standing before a real value do not stop the value being read; and a small negative that looks like a line reference, `(50 )`, is not read as one | overlap |
| C6 | A legitimately negative monthly net loss leaves the loss rate EMPTY, the miss shows the printed text, and the run does not end with code 0 | missing information |
| C7 | A label that is missing, or printed twice with different figures, gives EMPTY with a named miss. A refused figure is never filled from a differently defined one | missing information |
| C8 | Same filing re-read while the ledger holds the row: a lost figure keeps the whole earlier row and is listed; a changed figure replaces it and is listed old and new. Neither ends with code 0. A refusal in the first re-read and a good second re-read leaves the good row | concurrent / re-read |
| C9 | A figure outside the stated bound is not written as a figure: EMPTY, named miss showing the number, code not 0. The bound is tested with the sign guard disabled, so it does not depend on the patterns | backstop |
| C10 | Code 0 means every row asked for was read clean and nothing on file changed. "Listed" has its own code, different from Python's crash code 1 | ordinary |

**Neighbours judged not applicable.** Wrong owner: the panel has one writer and one ledger, no other desk writes it. Two sessions writing at once: one OTTO session is live, the write is atomic, and there is no lock; unchanged by this repair.

## Result, 2026-12-16 15:31 EST (output: `../2026-12-16_sign-repair/acceptance_out.txt`)

**C1 to C10 met, TESTED BY THE AUTHOR ONLY.** One offline command from the repository root, about 30 seconds, exit 0 only if every check passes:

`python3 AGENTS/OTTO/research/2026-12-16_sign-repair/run_acceptance.py`

| # | Evidence |
|---|---|
| C1, C2 | `--selftest` 95 of 95: 19 fields, one real exhibit per issuer, 30 or 34 unreadable cells planted in each; every one refused by a miss naming the field, with no other field or metric changed. Section 4: on 22 negative prints per field the earlier version (commit e4bbfed05b) returns a figure for 241 of 418 |
| C3 | Section 3: with the "figure stands directly after its row" guard off, the test of every one of the 19 fields fails; the same for the "what follows the figure" guard; seven other guards, each off in turn, each fail the test that names them |
| C4 | Section 1: 168 rows, 840 metric cells and 504 others equal the ledger; ledger file byte-identical |
| C5 to C7 | Section 2, the named lines |
| C8, C10 | Section 5: 18 runs of `main()` on a copy of the ledger, the 14 frozen controls run for real from the archive |
| C9 | Section 5: with the forward search put back, the neighbour's number gives a loss rate of 1,004.98 and the ceiling refuses it |

**What changed in the design.** The sign list is gone. Each field is now its whole label plus one line reference, and the figure must stand directly after it, be plain and positive, and be followed by the start of another item. Everything else is refused, so the rule does not depend on knowing how a negative is printed. All prints of a row must agree. The 61 to 120+ day buckets and the fallback that used them are removed.

**Not covered.**
1. A negative shown only by colour, or by a word after the figure other than CR, DR, Credit or Debit. No exhibit of the 168 uses red text.
2. The ceiling cannot see a wrong figure of ordinary size (the NOTE line in section 5 shows one with both cell guards off).
3. An issuer that changes a label or layout gives a named miss and a blank, never a guess; the pattern then has to be changed by hand.
4. Known and NOT repaired here, because C4 forbids it: the Santander pool factor is cut to four decimals, as it always has been, which puts 10 of 57 Santander annualised-loss cells 0.01pp high.

**State.** IMPLEMENTED: yes. TESTED: yes, by OTTO. INDEPENDENTLY VERIFIED: no; a second reader is owed. STILL UNRESOLVED: items 1 to 4 above.
