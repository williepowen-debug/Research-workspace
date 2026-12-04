# Independent read — broker_file_reader.py (commit a592dfbaa5)
Reader: independent, read-only. All inputs synthetic (invented numbers 777123456, Z55559999, 888777666). Scripts: /tmp/claude-1000/s/845455575685/scratchpad/broker_read1/t1..t6.py (+h.py).

**4 blocking · 5 minor**

## BLOCKING
**B1. A data row after a blank line is silently dropped; account total is wrong and nothing stops (A3 "never a skipped row", A2 total). VERIFIED.**
- Input: header, cash row, a BLANK line, a holding BIG (value $100,000.00), then the normal footer incl. "Date downloaded".
- Command: `B.build()` on that file (t5.py). Result: OK, bad=[]; "Account total $1,000.00 … (1 rows)". BIG absent. A second variant (rows, blank, row, blank, footer) also dropped the later holding silently.
- Cause: table_block ends data at first blank line; the rest becomes "footer" and is only searched for "Date downloaded". "rows written = data rows read" is tautological (compares kept rows to the already-truncated list).
- Change: after the data block, require every remaining non-blank line to be either the Date-downloaded line or a quoted single-cell disclaimer (≤1 field); anything shaped like a data row (field count == header) → Stop.

**B2. Own account number leaks when written with separators the privacy check does not treat as separators. VERIFIED.**
- Input: holding description `ACCT 777,123,456` (also `777  123  456` two spaces, and `777<NBSP>123<NBSP>456`; same in activity Description). The account is in the file as 777123456.
- Command: `B.build()` (t3.py). Result: OK, number present in output text. privacy_check RUN regex allows only a single of `[ .\-/_–—]` between digits; comma, double space, NBSP, tab, parentheses pass. Dot/slash/single-dash variants were caught.
- Change: in privacy_check normalise by deleting every non-alphanumeric char from the whole output (and from each token) and test containment for tokens ≥6 chars; accept false positives (fail closed).

**B3. Any account number the reader has not been told about passes to the output, and to the terminal. VERIFIED.**
- A4 says free text is scrubbed; the scrub is shape-only (one contiguous word of ≥6 digits) and privacy_check only knows tokens from the Account Number cells and file names. Cells that are copied raw or with scrub_known only:
  - positions: Account Name, Description, Type, Percent Of Account, Total Gain/Loss Percent, the footer clock text (all with 888777666 → output contains it);
  - activity: Symbol, Settlement Date, Description/Action with spaced digits (`888 777 666`), Account column with spaces, comma form `888,777,666`, 5+4 split `88877 7666`.
  - Terminal: positions symbol `888777666` with a value that does not tie → stderr prints `•3456 row 2 888777666: value is not last × quantity` (bad lines bypass privacy_check; exit 1).
- Realistic case: an account number of a second/ transfer-related account (journal text) formatted with spaces or in the Symbol/Settlement cell. The own account is caught only if in the known-token set.
- Change: (a) run the same shape scrub + privacy detection (any run of ≥8 digits after stripping separators, not just known tokens) over EVERY text cell and the footer clock, not just activity Action/Desc; (b) route the stderr "bad" lines through scrub/mask or print only row number + mask; (c) treat any 8+-digit separator-stripped run in output that is not a dollar amount/date as Stop.

**B4. Crash with traceback and exit code 1 on `NaN` / `Infinity` / `sNaN` in any numeric cell; exit 1 is the code defined for "arithmetic did not tie". VERIFIED.**
- Input: Quantity `NaN`. `money()` accepts it (Decimal("NaN") parses); fmt() then raises decimal.InvalidOperation uncaught (check_positions comparisons also raise). Exit 1, no "nothing written" message, traceback to terminal. Nothing wrong is written, but contract (exit 2 = stopped, never silent) breaks, and an unhandled exception path means the privacy_check is not the last gate (an exception text can carry cell content in other builds). Also `1E1` accepted and rendered `1E+1`.
- Change: reject non-finite (`not v.is_finite()`) and exponent notation in money(); wrap main in a catch-all that prints a masked message and returns 2.
(Counted blocking because it violates A3 "stops (exit 2)". Downgrade to minor if the owner accepts it.)

## MINOR
- **M1. Second Account Name for the same account number is dropped silently** (first name wins; row with name "Roth" appears under "Traditional IRA"). VERIFIED. Stop on name change within one account number.
- **M2. Quoted newline inside a cell is silently glued** ("LINE1\nLINE2" → "LINE1LINE2") because text is split with splitlines() then csv-read line by line; `splitlines()` also splits on \x0b \x0c \x85   inside cells (INFERRED). Read with csv.reader over the whole text (io.StringIO(newline='')) and handle blank-line ending on parsed records.
- **M3. "not given" hides three different inputs** (blank, `--`, `n/a`) and, for the pct cells, a blank. Also a holding giving no basis is excluded from the total-gain tie (disclosed in the table line, but the "2 of 2 exact" reads as complete). Label should say "blank in file". VERIFIED.
- **M4. Misleading rows:** a money-market line that DOES carry quantity and price (SPAXX qty 1000, $1.00) is classed "holding" and the summary line shows "cash $0.00"; a duplicate row (same row twice) is summed twice with no flag; value tie uses quantize() with ROUND_HALF_EVEN (a half-cent broker round-up would give a false stop; fail-closed). Activity: if the file has no Account Number column, every account in it is labelled "…9999"/name text and so is reported as "in the activity file and not in the positions file" (mask form differs from •). VERIFIED for the last.
- **M5. Folder/file selection:** a symlink named Portfolio_Positions_x.csv pointing into the repository is opened (is_file follows links; only the folder is resolved) — VERIFIED (stopped only by header check). `--positions notes.csv` accepts any filename in the folder (VERIFIED, by design?). `--out` with a missing parent directory → uncaught FileNotFoundError traceback, exit 1 (VERIFIED); `--out` may point inside the public repo with no check (INFERRED, that is the default).

## A1–A10
| # | Verdict | Basis |
|---|---|---|
| A1 | VERIFIED for rows present; FAILS if a blank line precedes any data row (B1) | t5 |
| A2 | VERIFIED per-row ties and total for kept rows; total "equals sum of every row in the file" FAILS under B1 | t4, t5 |
| A3 | FAILS: skipped row (B1); NaN/Inf crash not exit 2 (B4); other cases VERIFIED (blank cell, non-number, wrong field count, renamed column, header-only, option mismatch, missing date line) | t4 |
| A4 | FAILS as worded for own number with comma/double-space/NBSP (B2) and for terminal output (B3). Holds for dashes, dots, slashes, single spaces, acct in Name/Desc/Type/Symbol/footer when it is a KNOWN token, file names | t1–t3, t6 |
| A5 | VERIFIED folder in repo / symlinked folder into repo stops; symlinked FILE into repo not refused (M5). Guard limit is as the acceptance file states (not re-run; INFERRED) | t5 |
| A6 | VERIFIED two sections, same last-four+name stops; activity-only account reported (but see M4 form mismatch) | t4, t3 |
| A7 | VERIFIED (read from code + author test; selection sorted set, no mtime) INFERRED for a mix of the two activity patterns (both are globbed into one set) | code |
| A8 | VERIFIED unknown header stops; blank amount → not given; INFERRED balance walk (own test only) | code |
| A9 | N/A accepted | |
| A10 | VERIFIED `open(...,'x')` and exists check; --out dir/existing stop (exit 2); missing parent is a traceback (M5) | t5 |

## Counterexamples run (outcome)
Handled correctly: acct dashed / spaced in Account Number col (masked •3456, no leak); own number in Name, Desc, Type, Symbol, footer (privacy Stop); dot/slash/5+4 forms (Stop); negative quantity short (parsed, ties); parenthesised negatives (parsed); thousands separators properly quoted (ties); blank Current Value (Stop); fractional shares (ties); option with 1-digit day and decimal strike 60.5 and 62.50 (ties); BRK.B and numeric symbol (holding rows fine); BRK.B option (fine); option with digit in underlying (Stop, fail closed); second cash line (summed, shown); cash line not "HELD IN" (Stop); header only (Stop); Windows-1252 bytes (Stop "not UTF-8"); quoted blank line inside a cell (Stop on field count); pipe in description (rendered raw inside table; cosmetic); symlinked folder into repo (Stop); directory named like file (ignored, "no positions file"); --out existing dir/file (Stop exit 2); --positions with path or absolute (Stop).
Defects found: B1 (row after blank), B2 (comma/2-space/NBSP/paren own number), B3 (unknown numbers in 7 cells, terminal via symbol), B4 (NaN/Infinity), M1 (second name), M2 (quoted newline glued), M4 (MM line with qty; duplicate row; activity mask form), M5 (symlink file, --out parent).

## Limits in the acceptance file — missing from the list
1. The privacy check knows only numbers it was told about (positions Account Number cells, the two file names, the activity Account Number column); any other account number is scrubbed by one-word shape only (B3). State this.
2. Data after a blank line is not read (B1) until fixed.
3. A symlinked raw file inside the folder is followed.
4. A positions file named with `--positions` can have any name.
5. Unhandled exceptions exit 1 with a traceback (collides with the "did not tie" code).
6. Activity balance walk and blank-line behaviour assume newest-first order; unverified on a real file (partly stated).
