# ACCEPTANCE — broker-file reader, step 1 (WQ-717 part 2; DOCKET line 1194) — 2026-12-04

**Written BEFORE the build** (PROME prome-8d, context 1dd4e1d3, desktop; `date` at write time in the commit body).
Will's word: 2026-11-17 22:31 ET, "yes" (WQ-717). Purpose class: DOMAIN (the position record's input), not PROME process.

reads: 5
- 2026-12-04, read 1 (one Sonnet reader, read-only, its own counterexamples, on a592dfbaa5): DEFECT FOUND, 4 blocking, 5 minor. Ledger `PROME/reports/2026-12-04_broker-file-reader-read1.md`.
- 2026-12-04, read 2 (a second, fresh Sonnet reader, limited to the repair d3e55cbe88, its own neighbour counterexamples): DEFECT FOUND, 4 blocking, 7 minor. Ledger `PROME/reports/2026-12-04_broker-file-reader-read2.md`.
- 2026-12-04, read 3 (a third, fresh Sonnet reader, on the second repair 3729264627, its own counterexamples): DEFECT FOUND, 5 blocking, 5 minor. Ledger `PROME/reports/2026-12-04_broker-file-reader-read3.md`. This was the third and last read of the episode.

## What it is, in its own terms
Will posts broker screenshots; a session transcribes every cell by eye. The reader replaces the eye for Fidelity:
it reads Fidelity's two downloaded files (positions, activity) from ONE fixed folder outside the repository and writes
the transcription that `/reconcile` step 1 asks for. It reads; it never reconciles, never edits `FORGE/STATUS.md`,
never copies a raw file anywhere, and never contacts a broker. No aggregator, no credential.

## Acceptance conditions (properties)
| # | Category | Condition |
|---|---|---|
| A1 | **Ordinary** | A positions file in the known layout yields one cell row per file row: account as the last four only, as-of from the file's own "Date downloaded" line, cash, pending, and for every holding symbol, expiry, quantity, last, today's gain, total gain in dollars and percent, value, average cost, basis. |
| A2 | **Ordinary, to the cent** | Every money figure is carried as written (Decimal, no float). The written account total equals the sum of every row's Current Value in the file. Per holding: value = last × quantity × (100 if option); total gain = value − basis. Any failure prints the row and the reader writes NOTHING and exits 1. |
| A3 | **Missing information** | A required column that is absent or renamed stops the run (exit 2) naming the column; so does a header outside the known layouts, a data row with the wrong field count, a required cell that is blank or not a number, a missing "Date downloaded" line, or an option whose description and symbol code disagree. Never a silent zero, never a skipped row: rows written = data rows read, asserted. |
| A4 | **Wrong owner (privacy)** | The full account number never reaches the output or the terminal: not from the account column, not from a file NAME (Fidelity puts it in the activity file's name), not from free text in an activity row. The reader asserts this on its own output before writing (every account token seen in either file, and its digits, absent). |
| A5 | **Wrong owner (the raw file)** | The folder must resolve OUTSIDE the repository or the run stops. The raw file, if staged by mistake, is refused by `scripts/account_guard.py`: tested on the real May layout in a throwaway repository. The limit of that guard is recorded below, not hidden. |
| A6 | 🔴 **Overlap** | Two accounts in one positions file are written as two sections with separate totals. Two accounts that would share the same last four and name stop the run. An account present in the activity file and absent from the positions file is reported, not dropped. |
| A7 | **Overlap (which file)** | More than one candidate positions file (or activity file) in the folder stops the run and lists the masked names; the session names one. Selection never keys on file modification time. |
| A8 | **Missing information (activity)** | The activity file is optional; without it the output says "no activity file supplied". With it, required columns are matched by name; an unknown header stops the run. A blank amount is written as blank, counted, never as 0. Where the file carries a running cash balance, the walk is checked row to row and breaks are listed. |
| A9 | **Concurrent activity** | N/A: one reader, one session; the output path is refused if it exists (no overwrite, no merge). |
| A10 | **Existing file** | The reader never overwrites: an existing output path stops the run. |

## Known limits, stated before first use
- **The activity layout has no sample in the repository.** The activity half is written against Fidelity's layout as PROME
  knows it and is tested on a synthetic fixture only. Its first real file is its first real test; that run is done beside one
  screenshot set as the cross-check (the row's own condition). Until then: IMPLEMENTED, tested on synthetic input.
- **The positions layout is the May 2026 file's.** If Fidelity has changed a column since, the first run stops by A3 and the
  layout is extended knowingly.
- **`account_guard.py` refuses a staged raw file only through the account number it knows** (the hash list) or a labelled
  number. A raw file for an account NOT on the list would pass it. Extending the guard is a privacy-control change and is
  Will's; it is reported to him, not made here.
- One independent read is owed before first use (it feeds the position record). Not yet run at this writing.

## Test file
`PROME/tools/tests/test_broker_file_reader.py`, throwaway directories only, synthetic account numbers.

## State after the build, 2026-12-04 11:05 ET (PROME prome-8d): IMPLEMENTED · TESTED by its author · NOT independently verified
- **Suite:** count by `grep -c 'def test_' PROME/tools/tests/test_broker_file_reader.py`; all pass under the repo virtualenv.
- **The suite was falsified:** 25 deliberate breaks of the tool (masking off, privacy check off, blank cell read as zero, header check off, overwrite allowed, and so on), each run against the suite in a throwaway copy with a passing baseline. 21 were caught at once; 4 survived and each got a test (a known number inside a longer word; a positions file named with the number; the last privacy check wired into the build; a named file outside the folder); all 25 are now caught. The first harness could not pass at all (an import error read as 14 kills) and was thrown away.
- **Real layout:** run on the May 2026 positions file taken from git history into a scratch folder outside the repository (output kept out of the repository): 49 rows, 47 of 47 holdings tie on value and on gain, account total $45,566.22, which equals an independent column sum by a separate script. The May file itself is history only and was not copied forward.
- **A5, the guard, tested in a throwaway repository:** the real May file staged: `account_guard.py` exit 1, refused. A synthetic raw file for an account NOT on the guard's list staged: exit 0, NOT refused. That is the limit recorded above; it is told to Will and not changed here.
- **Five categories:** ordinary A1, A2 · overlap A6, A7 · wrong owner A4, A5 · missing information A3, A8 · concurrent activity A9 (N/A, one reader, no overwrite).
- **Not established:** the activity half against a real Fidelity file (no sample exists); today's positions layout (the first real run decides); the laptop's folder path.

## Repair after read 1, 2026-12-04 11:13 ET (PROME prome-8d): IMPLEMENTED · TESTED by its author · the repair is NOT yet independently read
Read 1 found four blocking defects. Each is fixed and each has a test built from the reader's own input:
- **B1, a data row after a blank line was dropped and the total was wrong.** The file is now parsed as one CSV text; every record after the first blank line must be a single-cell footer line, or the run stops. Same rule for the activity file.
- **B2, the account's own number passed when written with commas, double spaces or non-breaking spaces.** The last check now strips every cell and line to letters and digits before testing, so no separator can hide a known number.
- **B3, a number the reader was never told about could pass in seven cells and on the terminal.** Every text cell is now cut by shape (account name, description, activity account, action, description); every typed cell must match its shape or the run stops (type, both percentages, the as-of clock, symbols, run and settlement dates); the last check refuses any account-shaped word; a stop message is masked before it prints.
- **B4, `NaN`, `Infinity` and exponent forms were accepted and crashed with exit 1.** Only plain decimals are numbers now; any unexpected error exits 2 with no traceback.
- Also fixed, because the same lines were being rewritten: one account number with two names stops (M1); a line break or control character inside a cell stops (M2); a link in the folder is never followed and a missing output folder stops cleanly (M5).
- **The suite was falsified again:** 29 further deliberate breaks of the repaired tool, 21 caught at once, 8 survived because a second layer caught what the first let through; each layer now has its own test and all 29 are caught. Count the tests with `grep -c 'def test_'`.
- The May 2026 layout still reads the same: 49 rows, 47 of 47 on value and on gain, the same total.

### Limits added by read 1 (they stand after the repair)
- **The privacy check knows only the numbers it was told about**: the positions file's account column, the two file names, the activity file's account-number column. Any other account number is cut by shape only, and the shape is one word (a letter or none, then six or more digits, dashes allowed). **An unknown account number written with spaces or commas inside it, in free text, would pass.** Fidelity is not known to write one that way; this is unverified.
- A footer line with two or more cells stops the run, so an unquoted disclaimer that contains commas would stop it (the May file quotes them).
- A symbol with six or more digits in a row stops the run, so a bond or CD held under an all-digit identifier would stop it until the layout is extended.

### Declared residue from read 1 (minor findings NOT fixed; dated 2026-12-04 11:13 ET)
- M3: "not given" covers a blank, `--` and `n/a` alike; the output now says so in its source section, and a holding with no basis is left out of the gain tie and counted in that line.
- M4: a money-market line that carries a quantity and a price is classed as a holding, so the cash subtotal can read $0.00 while the account total is right; a duplicated row is summed twice with no flag; an activity file without an account-number column labels its accounts from text, so they read as absent from the positions file; a half-cent rounding difference at the broker would stop the run.
- M5: `--positions` accepts any file name inside the folder; `--out` may point anywhere a session names.

## Repair after read 2, 2026-12-04 11:28 ET (PROME prome-8d): IMPLEMENTED · TESTED by its author · this repair is NOT yet independently read
Read 2 found that the first repair's guess-and-cut rules could be walked around. The second repair changes the direction of the rule: **what is not plainly ordinary stops the run; nothing odd is guessed at.**
- **R1, the file's own number split by a table pipe reached the output.** A pipe or a backtick in any text cell now stops the run (text cells may hold letters, digits, spaces and `. , & ' ( ) $ % + * # : ; / -` only). The last check also tests each whole line, so a pipe cannot split a known number.
- **R2, the number in full-width (look-alike) characters reached the output.** Any character outside plain ASCII in any data cell stops the run.
- **R3, an unknown number glued to letters or odd punctuation reached the output.** A text cell that still holds seven or more digits with only spaces, commas, dots, dashes or slashes between them, after known numbers and lone account-shaped words are cut, stops the run. Calendar dates and dollar amounts with proper thousands commas are not counted. The activity file's symbol cell must be a plain symbol or an option code.
- **R4, malformed numbers were read as different numbers** (`1,00` as 100, `(5` as 5, `(-5)` as plus 5). A number cell must match one whole shape: optional brackets, optional sign, optional dollar sign, digits with thousands commas in exact threes or none; anything else stops.
- **Each has a test from the reader's own inputs** (class `ReadTwo`), and the suite was falsified again: 22 further deliberate breaks of these rules, all caught.
- The real May 2026 layout still reads the same, byte for byte apart from the one new source line: 49 rows, 47 of 47, the same total, no cell cut.
- **This is read 2 of a ceiling of three.** The next read is the last; a fix made after it is unreviewed, and a further read needs Will's named word.

### Limits after read 2 (replace the first two bullets of "Limits added by read 1")
- **An unknown account number can still pass** if it has six digits or fewer, or is broken up by characters other than space, comma, dot, dash and slash (for example brackets: `(888)777-666`), or is written as a dollar amount with thousands commas. The file's OWN numbers are caught in every separator form by the last check.
- **A lone word of six or more digits is cut to its last four whatever it is** (an order number, a phone number, a date written 20261218), visibly (`…1218`). A long number that is not one lone word stops the run. So a file that carries such numbers in its text either shows cuts or stops; it never passes them silently.
- **Text outside plain ASCII stops the run** (a registered-trademark sign or an accented letter in a description would stop it). The May 2026 file has none.
- A pipe, backtick, underscore, equals sign, square bracket or tilde in a text cell stops the run.

### Declared residue from read 2 (minor findings NOT fixed; dated 2026-12-04 11:28 ET)
- M-c: a line after the first blank line with ONE populated cell is taken as a footer whatever it holds, so a data row quoted as a single cell would be skipped. Multi-cell rows stop.
- M-d: a file NAME that carries an eight-digit date (`Portfolio_Positions_20261204.csv`) makes that date a "known number" and the run refuses every time. Fidelity's own names (`Portfolio_Positions_Dec-04-2026.csv`, `History_for_Account_X….csv`) run. Rename the file.
- M-e: a footer clock with seconds, or a word after "ET", stops the run; an activity Settlement Date written `--` or `n/a` stops it. Unknown whether real files do this.
- M-f: a quote glued to text (`"SPDR"GOLD`) is read by the CSV parser as `SPDRGOLD`.
- M-g: a percentage cell is printed as the file writes it after a shape check; `1,00%` would print as written.
- M-a and M-b of read 2 are closed as a side effect of R1 and R3 (a pipe stops; the output's source section now says what is cut).

## State after read 3, 2026-12-04 11:39 ET (PROME prome-8d): WITHHELD from use · STILL UNRESOLVED
Three reads are the ceiling for one episode (PROME/CLAUDE.md § Review budget) and each of the three found blocking defects. The tool is not cleared for first use and has been made to refuse: outside its own test suite `main` prints a WITHHELD line and exits 2 before it reads anything. That one change was made after the final read and is itself unreviewed; it only refuses. No repair of read 3's findings has been made: a repair after the final read would be unreviewed work, and a further read needs Will's named word (WILL_QUEUE 838).

### What read 3 found (ledger `PROME/reports/2026-12-04_broker-file-reader-read3.md`)
- B1: the file's own account number reaches the output when letters are written between its digits. This falsifies the bullet above that says the file's own numbers are caught in every separator form.
- B2: a number the reader was not told about passes when written in the shape of a date that is not a date, and such shapes can be chained.
- B3: the same in the Symbol cell, split by spaces, dots or slashes.
- B4: the same inside an option strike.
- B5, older than the repairs: every dollar cell is printed to the cent, so a price of $0.0049 prints as $0.00 and $12.3456 as $12.35. The arithmetic checks still use the full figure.
- Five minor findings (a percent cell with unbounded decimals; columns never read or written, a bond's accrued interest among them; ordinary bond symbols, "AT&T" and an en dash stop the run; a digit rule that admits non-Latin digits when called directly; a number split across two cells).

### What three reads did establish
- A data row is never skipped and a re-laid-out column stops the run (read 2: closed for every multi-cell shape tried).
- Malformed number cells stop the run instead of being read as different numbers (read 3: closed).
- Control characters and look-alike characters stop the run (read 3: closed).
- Per-row and per-account arithmetic ties to the cent on the May 2026 layout: 49 rows, 47 of 47 checks.
- The defects that remain are of two kinds: account-shaped numbers in odd written forms reaching an output file that would live in a public repository, and prices finer than a cent shown rounded.

### Why patching again is the wrong shape
Each repair narrowed the free-text rules and each fresh reader found another written form that passes. The free-text cells (holding description, account name, the activity file's action text) are not needed by the reconcile; symbol, quantity, price and value are. A third repair would stop writing free text at all, bound the symbol and option-strike shapes, and print prices as the file gives them. That is a proposal for WILL_QUEUE 838, not something done here.

## Repair 3 (the last), acceptance conditions written BEFORE the edit, 2026-12-05 23:42 ET (`date`), PROME session 6b63fab7, context e7058fbf (laptop)
Will's word: WILL_QUEUE 838 RULED A, 2026-12-05 23:29 ET ("I approve all those recs for those decisions"): one more repair of a different kind (stop writing free text), ONE fresh reader limited to that change (the fourth read, named by this ruling), retire on a blocking finding with no further ask. Purpose class: DOMAIN.

The defect, in its own terms: text the file gives freely (a description, an account name, an action, a file name) was written out after rules that guessed what in it was a number, and each fresh reader found a written form the rules let through. The repair removes the class instead of narrowing it.

| # | Category | Condition |
|---|---|---|
| C1 | **Wrong owner (privacy)** | No free-text cell reaches the output or the terminal in any form: not Account Name, not Description (either file), not Action, not the activity file's Account cell, not a file name, not a column name read from the file. Every character of the output comes from the program's own fixed words, from a cell that matched a closed shape, or from a value computed from such cells. |
| C2 | **Wrong owner (shape)** | A symbol is written only when it is letters only: one to six capitals, optionally one of `. / -` and one or two capitals (a cash line: one to eight capitals and up to two asterisks). An option is written as its parts: underlying (one to six capitals), a real calendar expiry, P or C, and a strike of at most five whole digits and three decimals; the raw option code is not written. Anything else stops the run. |
| C3 | **Missing information (dates)** | Every date the output carries (activity run date, settlement date, the as-of) is a real calendar date and is written in ISO form; a cell shaped like a date that is not one stops the run. The as-of clock is hours and minutes (optionally seconds) with an optional a.m./p.m. and ET, each field in range. |
| C4 | **Wrong owner (the file's own number)** | An account number the reader was told about stops the run if its digits appear in order in any output cell or line with anything at all between them removed (letters included). |
| C5 | **Ordinary (prices)** | A dollar cell is printed with every decimal digit the file gives, never rounded (at least two decimals). The arithmetic checks are unchanged. |
| C6 | **Wrong owner (percent)** | A percentage is written only with at most four whole digits and two decimals. |
| C7 | **Ordinary** | A file in the known layout still yields one output row per file row, the same totals and the same arithmetic results as before the repair. |
| C8 | **Overlap** | Two accounts that share the same last four stop the run (the account name no longer tells them apart, because it is not read). |
| C9 | **Missing information (action)** | The activity table carries an action CLASS from a fixed list (BOUGHT, SOLD, DIVIDEND, REINVESTMENT, INTEREST, EXPIRED, ASSIGNED, EXERCISED, TRANSFER, FEE, OTHER) chosen by how the Action cell begins; the cell's own words are never written. A cell that fits none reads OTHER, counted in the source section. |
| C10 | **Concurrent activity** | N/A: one reader, one session; the output path is still refused if it exists. |

Kept from before, unchanged: rows written = rows read; a re-laid-out column stops; malformed numbers stop; control and non-ASCII characters in ANY cell stop (so a description with an accented letter still stops the run although it is no longer written: fail closed, declared).
State at this writing: conditions only; nothing edited yet. The tool still refuses to run outside its suite and stays WITHHELD until the one read returns clean.

### State after repair 3, 2026-12-05 23:46 ET (`date`): IMPLEMENTED · TESTED by its author · NOT independently verified · still WITHHELD
- The tool no longer writes any free-text cell, file name or file-given column name; symbols, option parts, dates, percentages and the as-of clock are closed shapes; dollar cells print unrounded; the last check also compares digits only. The functions that cut or guessed at text (`free_text`, `scrub_known`, `mask_name`) are removed.
- Suite: 56 tests (`grep -c 'def test_'`), all pass under the repo virtualenv. 25 tests of the old contract (text is cut, or a text cell stops the run) were removed because the contract they tested no longer exists: such text is now simply not written; class `RepairThree` replaces them and plants one number in 18 written forms in every text cell of both files.
- The suite was falsified: 16 deliberate breaks of the repaired tool in a throwaway copy, compared against that copy's baseline (one folder test fails there by construction). 14 were caught at once; 2 survived the first run (an unbounded option strike, caught only by the description layer; the activity Account cell written when the file has no Account Number column) and each got a test; all 16 are now caught.
- **Changed behaviour a user will see:** no Description column; an option row shows underlying, expiry, P or C and strike; activity shows an action CLASS; dates are ISO; account sections carry the last four only; a symbol holding a digit (a bond or CD identifier) stops the run; two accounts with the same last four stop the run; stop messages no longer name files or unknown columns.
- **Not established:** the real May 2026 layout was not re-run after this repair (the file is in git history only and was not fetched tonight); the activity half against a real file; whether real Fidelity symbols all fit the letters-only shape.
- **The one read (the fourth, named by WQ-838 A) is owed before any use.** A blocking finding retires the tool with no further ask.

### State after read 4, 2026-12-05 23:56 ET (`date`): IMPLEMENTED · TESTED · INDEPENDENTLY READ, 0 blocking and 9 minor · still WITHHELD pending Will (WQ-855)
- The one read WQ-838 A named: a fresh Opus reader, 139 inputs of its own including the real May 2026 positions file (49 rows in, 49 out, 47 of 47 exact, total $45,566.22, which closes the "not re-run" gap above). Ledger: `PROME/reports/2026-12-05_broker-file-reader-read4.md`.
- Nothing blocking by the reader's classification. PROME does not lift the hold on that alone: three minors touch what is written to a public repository. M1 the Type cell's words are written as given (letters only, up to 24); M2 the Account Number cell's shape is unchecked, so its last four characters are written whatever they are; M3 condition C8 (two accounts, same last four, stop) is enforced in the positions file only, so the activity file can merge two accounts.
- STILL UNRESOLVED: M1 to M9. No fix has been made: a fix after the final read would be unreviewed, and no further read is authorized. The tool still refuses to run outside its suite.
- Declared limit, confirmed by the reader: a number the reader was never told about can be carried by any written number cell; no check stops it.

## Repair 4 (WQ-855 A, Will 2026-12-06 00:06 ET, verbatim "ok go.  855 A"): conditions, written 2026-12-06 00:07 ET (`date`) BEFORE the edit
One fix for read 4's findings, then ONE read limited to this fix's diff and time-boxed. The tool stays WITHHELD until that read returns clean; a blocking finding there retires it.
- **D1 (M1)** The Type cell is blank, Cash or Margin (any letter case), written in that fixed spelling; anything else stops the run and its words are not printed.
- **D2 (M2)** An account-number cell, in either file, is up to three ASCII letters followed by 4 to 12 ASCII digits and nothing else; anything else stops the run and the cell is not printed. So a written last four is always four digits.
- **D3 (M3)** Two different account numbers that share a last four stop the run wherever they sit: both in the positions file, both in the activity file, or one in each.
- **D4 (M4)** More than one "Date downloaded" line stops the run.
- **D5 (M5, M6)** The clock is ASCII digits only; with a.m. or p.m. the hour is 1 to 12; without, 0 to 23.
- **D6** Nothing else changes: every repair-3 test still passes unedited except where it used an input D1 to D5 now refuse, and the real-file arithmetic is untouched.
- **Neighbours considered:** ordinary (the suite's ordinary file still renders the same totals) · overlap (an activity account also in the positions file with the same number is not a clash) · wrong owner: N/A, one writer · missing information (a blank activity account cell still reads "not given") · concurrent activity: N/A, the tool is single-process and refuses to run.
- **Left as declared limits, not fixed:** M7 false stops on percentages above 9999.99% and on option underlyings with a dot; M8 unused cells are not shape-checked (nothing from them is written); M9 28-digit rounding on absurd inputs; and a number the reader was never told about can be carried by any written number cell.

### State after repair 4, 2026-12-06 00:08 ET (`date`): IMPLEMENTED · TESTED by its author · NOT independently verified · still WITHHELD
- D1 to D5 implemented; class `RepairFour` added (five tests); suite 61 tests, all pass. No repair-3 test was edited.
- Falsified with ten deliberate breaks in a throwaway copy: eight caught. Two survived and are explained, not patched with tests: (a) letting the account shape accept non-ASCII digits is still stopped by the file reader's existing non-ASCII stop; (b) a same-last-four check inside the activity reader was redundant with the check over both files together, so the redundant line was removed and the one remaining check is caught when broken.
- Not re-run by the author: the real May 2026 file (its account cells must fit D2's shape for the tool to be usable).
- The one read WQ-855 A allows is owed: this fix's diff only.

## FINAL STATE, 2026-12-06 00:12 ET (`date`): RETIRED. The tool refuses to run and is not to be repaired further without a new ruling by Will.
- Read 5 (the one read WQ-855 A allowed, limited to repair 4's diff; ledger `PROME/reports/2026-12-06_broker-file-reader-read5.md`): 1 blocking, 3 minor. Blocking: condition D4 fails. A footer cell that holds two "Date downloaded" lines inside one quoted cell runs to completion and takes the SECOND line's date as the as-of, because the more-than-one check counts one match per cell and footer cells are not checked for line breaks. It needs a hand-made file; it is still a write with a wrong date where the condition says stop.
- WQ-855 A's term, as ruled: a blocking finding there retires the tool. PROME applies it as written and does not argue the finding down.
- Five reads, four repairs. Each repair closed what the read before it named and each next read found another input class. What held throughout the last two reads: no account number, description, name or file name reached the output or the terminal in any form tried, and the real May 2026 positions file reproduced 49 rows in, 49 out, 47 of 47 exact, total $45,566.22.
- The code is left exactly as committed at b7cc36477c: it refuses outside its own suite (the refusal text still says WITHHELD 2026-12-04; not edited, because an edit after the final read is unreviewed). Broker exports stay a by-hand transcription under `/reconcile`.
- STILL UNRESOLVED and no longer worked: read 5's B1 and m1 to m3; read 4's M7 to M9.
