# ACCEPTANCE — levels_page.py `page_line`: a time note in the label, and absent against unreadable

**Written 2026-12-05 12:12 ET (`date`), BEFORE the edit, by PROME session 6b63fab7 (desktop).** Finding: CATO RC05-4 (`AGENTS/CATO/runs/2026-12-05_prome-verification-brief/README.md`), reproduced by PROME the same hour with CATO's `reproduce.py` (fingerprints and outputs equal to its `evidence.json`).
**reads: 1** (one result read, 2026-12-05, a read-only Sonnet reader; no plan read: a tool repair, not a canon edit).

## The defect, in its own terms
KREW's page line has carried a time note inside its label since 7a338fd7d1 (`dated 2026-12-04 21:2x ET`). `page_line` accepts only a bare date, so a view the owner DID write is reported as "has not written a one-line view". The message for an unreadable label and for no label at all are the same sentence.

## The contract chosen (one, not two)
The label is `**Page line (UNSCORED, dated YYYY-MM-DD):**`, and the date may be followed by a space and a note before the closing parenthesis (a time, `21:2x ET`). The page prints the date only. Nothing else about the label loosens.

## Acceptance conditions
1. KREW's actual current line (label with the time note) returns KREW's view, dated 2026-12-04, with its whole text.
2. QUBE's actual current line (bare date) returns exactly what it returned before the edit.
3. A file with no line beginning `**Page line` returns the "has not written" sentence, unchanged.
4. A file with a line beginning `**Page line` whose label cannot be read (no date, a date in another form, a missing "UNSCORED") returns a DIFFERENT sentence, which says the line is there and could not be read. It never says the owner wrote nothing.
5. A missing file returns the "has not written" sentence.
6. The script's own `--selftest` carries cases 1 to 4 on fixed text and still exits 0; CATO's `reproduce.py` still runs (it extracts `page_line` alone, so the function stays self-contained).

## Neighbours considered
- **Ordinary:** condition 2.
- **Overlap:** two page lines in one file: the first readable one is used, as before. Not changed.
- **Wrong owner:** N/A. The function opens only `AGENTS/<desk>/INSTRUMENT_VIEW.md` for the desk it is asked about; no other desk's text can be attributed.
- **Missing information:** conditions 3, 4 and 5.
- **Concurrent activity:** N/A. One read of one file per desk, no write.

## Not covered
The page as published. This repair changes what the next build writes into `summary.csv`; the upload, the dataset version and the readback at the artifact are the 12/07 rebuild's steps (DOCKET line 1452).

## Completion note
Written 2026-12-05 12:16 ET (`date`).

- **IMPLEMENTED:** `page_line(desk, text=None)` in `PROME/tools/levels_page.py`; one docstring line; six fixed cases added to `--selftest`.
- **TESTED (author):** `--selftest` exits 0 with `page line ok`; CATO's `reproduce.py` now prints KREW's v4 line and QUBE's line unchanged.
- **INDEPENDENTLY VERIFIED, conditions 1 to 6:** the reader called the function itself, compared the QUBE result with the pre-edit function extracted from `git show HEAD:` (equal), ran its own counterexamples, and read the one caller (positional call; the new sentence passes through `csv.DictWriter` correctly). Verdict CLEAN WITH RESIDUE, 0 blocking. Scratch: the session scratchpad, not kept.
- **STILL UNRESOLVED:** the residue below; and the published page (not built, not uploaded, not read back: the 12/07 rebuild, DOCKET line 1452).

## Declared residue (2026-12-05 12:16 ET; the reader's minor findings, none fixed: a fix after the last read would be unreviewed)

1. A page line that is the FIRST line of a file saved with a byte-order mark reads as absent. The real lines are line 5.
2. A page line that is indented, bulleted, under a heading mark, or written "page line" in lower case reads as absent, not unreadable. Unchanged from before the edit.
3. The note after the date is unconstrained: any text without a closing parenthesis is accepted and dropped from the page (for example "dated 2026-12-04 SCORED PASS"). The page still prints "UNSCORED, dated 2026-12-04".
4. A label followed by nothing on its line reads "label could not be read" (the wrong cause named); if the NEXT line has text, that line is printed as the desk's view. The second half is the pre-edit behaviour.
5. An impossible date ("2026-99-99") is printed as written. Unchanged from before the edit.
6. A note containing its own parenthesis, a tab or a non-breaking space reads as unreadable. Loud and correct; no change wanted.
7. Not checked by the reader: how the page's drawing code shows the double quotes in the new "could not be read" sentence.

