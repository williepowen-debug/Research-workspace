# Acceptance conditions, part 4: one batched repair of the second read's findings 1 to 4 (PROME DOCKET line 1677)

**Written before the edit:** 2026-12-17 13:07 EST, OTTO s066 (Claude Code, Opus 5.5). Script before the edit: commit 27ac16384b, unmodified. Findings: `PROME/reports/2026-12-16_reader-ledger_otto-sign-repair-second-read.md`.

**The defects, in their own terms.** (1) A row is identified by how its label ENDS, so a different row whose label ends in the same words can stand in for it. (2) The scan that says "no negative was ever printed" cannot see a sign printed after the figure. (3) What follows a figure is judged against a list of bad words, so a sign word not on the list passes. (4) A figure on file can change without being listed.

**Measured on the 168 saved exhibits before writing the rule (1,290 prints of the 19 fields):** the row's own line number stands directly BEFORE the label and again directly AFTER it, the same number both times, in 1,233 of 1,233 numbered prints; the other 57 are Santander's "Initial Purchase" row, which always follows the column heading "Pool Balance". What follows a figure is one of a short fixed set per issuer.

| # | Condition | Category |
|---|---|---|
| D1 | A row counts only if its line number stands directly before the whole label and the same number directly after it (Initial Purchase: directly after the heading "Pool Balance"). For every one of the 19 fields, in a whole real exhibit: with a "Prior period" or "Average" row of another value added AND the current row relabelled, the field is a named blank; with the extra row added and the current row intact, the current figure is read | finding 1 |
| D2 | What follows a figure must be one of the forms that issuer actually prints. Nothing is refused by being on a list of bad words. On every field: CREDIT, Credit, credit, NEGATIVE, Net Recovery, (1), (a), a star, and an unknown word after the figure give a named blank; so does a document that stops at the figure | finding 3 |
| D3 | Each test of D1 and D2 fails with its guard off, field by field | the test is tested |
| D4 | The offline scan lists every one of the trailing forms x-, x -, x CR, x (CR), x Credit, x CREDIT, x NEGATIVE, x (1) planted on every label of every issuer, and still finds 0 on the 168 exhibits | finding 2 |
| D5 | A re-read that changes or blanks a figure held on ANY earlier row, INVALID included, is listed old to new and ends with code 3; an INVALID earlier row is still not protected from replacement | finding 4 |
| D6 | Nothing that worked is lost: 690 figures and 150 blanks on the ledger equal a fresh offline reading of the 168 exhibits, 0 new misses, ledger file byte-identical | ordinary |
| D7 | A byte that is not valid UTF-8 is never dropped in silence: a Windows-1252 minus (0x96) before a figure gives a named blank through the script's own fetch() | finding 5, taken |
| D8 | The five ceiling values are pinned by a test; an unread live run ends with code 3 under test; the usage text says a dry run does not compare with the ledger | findings 7 and 9, taken |

**Neighbours judged not applicable.** Wrong owner: one writer, one ledger, no other desk writes it. Two sessions at once: one OTTO session is live, the write is atomic; unchanged here.
**Deliberately outside this batch:** the pool-factor rounding (its own commit, with a before-and-after list); finding 6's arithmetic check (accepted as a stated limit).

## Result, 2026-12-17 13:11 EST (output: `acceptance_out.txt`, `scan_out.txt` in this folder)

**D1 to D8 met, TESTED BY THE AUTHOR ONLY.** One offline command from the repository root, about a minute, exit 0 only if every check passes:

`python3 AGENTS/OTTO/research/2026-12-16_sign-repair/run_acceptance.py`

| # | Evidence |
|---|---|
| D1 | Self-test lines "row identity", one per field, 19 of 19: a "Prior period" and an "Average" row added to the whole real exhibit, with the current row left alone (read correctly) and renamed (named blank) |
| D2 | Self-test lines "unreadable cells refused", 19 of 19 (43 or 47 forms each), and "cut-off", 19 of 19. Section 4: on 34 sign and marker forms per field the version of 12/16 (27ac16384b) reads a figure in 133 of 646, the version before it 469, this one 0 |
| D3 | Section 3: line-number guard off, all 19 row-identity tests fail (the neighbour's figure is read); follow guard off, all 19 refusal tests and all 19 cut-off tests fail |
| D4 | `scan_negatives.py`: 400 of 400 planted negatives listed (16 forms, 25 labels), 12 of the 16 forms trailing; 0 of 1,686 prints in the 168 exhibits. The old pattern also held a malformed character range; rewritten |
| D5 | Section 5, three INVALID-row lines; self-test, two lines |
| D6 | Section 1: 690 figures and 150 blanks (blank because the issuer does not disclose the field) equal the ledger; ledger file byte-identical |
| D7 | Section 5, through the script's own fetch() with stubbed bytes |
| D8 | Self-test "the five ceiling values"; section 3 "ceilings"; section 5 "live run, nothing readable" |

## Findings of the second read, one line each

| Finding | Disposition | Reason |
|---|---|---|
| 1 no anchor before the label | **FIXED** | The exhibits print each row's line number on both sides of the label, so the rule requires both and requires them equal. Stricter than the proposed change, at no loss on 1,290 prints |
| 2 scan misses trailing forms | **FIXED** | Figure taken whole, trailing forms planted and listed |
| 3 CREDIT, NEGATIVE, Net Recovery, (1), (a) | **FIXED, not by the proposed change** | Ignoring letter case would still be a list of bad words. The rule now lists what each issuer prints after a figure, and refuses all else, so (1) and (a) are closed too |
| 4 silent change of an INVALID row's figure | **FIXED** | Listed, code 3; the row is still replaced |
| 5 undecodable byte dropped | **FIXED** (not asked for; same class as the sign fault) | Strict UTF-8, else Windows-1252, undefined bytes marked |
| 6 a wrong figure of ordinary size | **ACCEPTED as a stated limit** | The arithmetic identity needs new fields and a tolerance (two of 168 miss by 0.6% and 1.1%). Not worth new code before a last read; OTTO does the sum by hand on the new month's exhibit at each grade |
| 7 ceiling values and an unread live run untested | **FIXED** | Both now under test |
| 8 "840 of 840" | **ACCEPTED, wording corrected** | 690 figures and 150 blanks by design |
| 9 dry run does not compare with the ledger | **ACCEPTED as a limit**, now in the usage text | A dry run writes nothing, so it protects nothing |

## Still not covered

1. A row whose full label and both line numbers stay the same while its meaning changes.
2. A sign shown only by colour or by an image (tags are removed before reading).
3. A wrong figure of ordinary size in the right cell (finding 6).
4. A bare footnote in braces, `{1}`, directly before a section heading, would be taken for the next line's number. These issuers print no footnotes in braces.
5. A new label, a new heading after a figure or a dropped line number gives a named blank and code 3 until the pattern is changed by hand. That is the intended direction of failure.
6. The pool-factor rounding: separate commit, after this one.

**State.** IMPLEMENTED: yes. TESTED: yes, by OTTO. INDEPENDENTLY VERIFIED: no; the third and last read is PROME's to assign, bounded to this commit. STILL UNRESOLVED: items 1 to 6 above.
