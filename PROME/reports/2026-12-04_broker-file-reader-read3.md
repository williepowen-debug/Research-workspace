# Third independent read: broker_file_reader.py second repair (d3e55cbe88 → 3729264627)
All inputs synthetic (own numbers 777123456 and Z55559999 as the file's Account Number cells; unknown 888777666). Scripts and folders: /tmp/claude-1000/s/845455575685/scratchpad/broker_read3/ (h.py helpers, t1…t9.py, cli/, cli2/). Nothing in the repository touched. Every claim VERIFIED by a run unless marked.

**5 blocking · 5 minor**   (blocking 1-4 are in the second repair's own claims; blocking 5 is PRE-EXISTING, not introduced by the repair)

## BLOCKING
**B1. The file's OWN number leaks when its digits are separated by letters. VERIFIED.**
- Claim broken: "The file's OWN numbers are caught in every separator form by the last check." (Limits after read 2, first bullet); privacy_check's docstring says the same.
- Input: positions row 2 Description `NOTE 777x123x456 END` (also `777q123456`, Account Name `IRA 777x123x456`, activity Description, and lettered number `Z5555q9999`). Own number is 777123456 (the Account Number cells).
- Command: `python3 PROME/tools/broker_file_reader.py --dir cli --out cli/o.md` → exit 0, "✓ wrote o.md"; `grep -c 777x123x456 cli/o.md` → 1. Direct: `B.privacy_check('777x123x456', {…})` → PASS; also `5555x9999` and `Z5555 x 9999` PASS.
- Cause: alnum() keeps letters, so a letter inside the number defeats the substring probe; the cell rules do not cut it either (scrub_known is exact text; the long-number rule splits on every letter).
- Change: also probe digits-only of each cell (letters dropped) against the digit-only probe, not just alnum; the false-alarm cost is small (see Item 3b). Or add letters to the long-number joiner set. Also list "separated by letters" in the limits if left.

**B2. An unknown number passes written as a date-shaped token that is not a date, and the date exemption can be chained. VERIFIED.**
- Claim: limits say only a "calendar date" is exempt; the code exempts any `\d{1,2}[/-]\d{1,2}[/-]\d{2,4}` or `\d{4}-\d{1,2}-\d{1,2}` shape with no calendar check.
- Input: Description `REF 88-87-7766 5` (also `8887-77-66`, `88/87/7766`, `99-99-9999`, `13/45/2026`, `2026-99-99`, `REF 12-31-2026 12-31-2026 9`). Each date-shaped token carries up to 8 digits and is replaced by "x", which also cuts the digit run, so 9 digits (`88-87-7766` + ` 5`) get through.
- Command: CLI on cli2 → exit 0; `grep 88-87 cli2/o.md` → `| 2 | GLD | REF 88-87-7766 5 |`. Same in activity Description/Action.
- Change: exempt only strings that parse as a real date (datetime), and count the digits of the whole cell around the exempt tokens (replace each with a non-joining marker only after validation); or drop the exemption (a Fidelity description rarely needs it, and a stop on `12/18/2026` in a bond description is rare to see).
- Not named in "Limits after read 2" (it names "a dollar amount with thousands commas", not date-shaped numbers).

**B3. An unknown number passes in the SYMBOL cell with space, dot or slash separators, in both files. VERIFIED.**
- The Symbol cell uses its own rule (PLAIN_SYMBOL plus `\d{6,}` / ACCT_SHAPE), not the long-number rule, so the "space, comma, dot, dash, slash are caught" claim does not hold there.
- Input: positions Symbol `888 777 666`, `888.777.666`, `888/777/666`, `88/87/77/666`, `8887 7766 6`, `88.87.7766` (cell is ≤15 chars of `[A-Za-z0-9.*/ \-]`); same strings as activity Symbol. Cut or stopped correctly: `888-777-666`, `888777666`, `8 8 8 7 7 7 6 6 6` (too many chars? no: not in known shape).
- Command: `B.build(positions(d, rows=[pos_row(A,'IRA','888 777 666',…)]))` → OK, output Symbol column ` 888 777 666 `; activity row with Symbol `888 777 666` → OK, shown.
- Change: run the same long-number test (seven or more digits across space/comma/dot/dash/slash) on Symbol cells before accepting them; an ordinary symbol has at most 5 digits.

**B4. An unknown number passes inside an option strike. VERIFIED.**
- The option path writes `raw_sym` and `raw_desc` straight out after parse_option; the strike is `[\d.]+` of any length and is never passed through free_text. The repair's rule, "any other long number in a text cell stops the run", is not true of this cell.
- Input: Symbol `-KRE261218P888777666` with Description `KRE DEC 18 2026 $888777666 PUT` (also `P60.888777666`, `$888777666.0`). Own number as the strike is caught by privacy_check (VERIFIED), unknown is not.
- Command: `B.build(...)` → OK, both cells printed.
- Change: bound the strike (at most 6 digits before the point, at most 4 after) in parse_option.
- Severity note: a strike is an unrealistic carrier; blocking because the declared limit and the new source-section text both say a long number in a text cell stops the run.

**B5. PRE-EXISTING (not from the second repair), silent altering of a price. VERIFIED.**
- fmt() quantizes every dollar cell to the cent. Last Price `$0.0049` and Average Cost `$0.0049` print as `$0.00`; the value tie passes (1000 × 0.0049 = 4.90). `$12.3456` prints `$12.35`. Real OTC and fund prices carry four decimals.
- Command: `tryb(rows=[pos_row(A,'IRA','OTC','OTC CO','1000','$0.0049','$4.90',…)])` → row prints `| 1,000 | $0.00 | … | $0.00 |`.
- Change: print dollars with the decimals the file gave (at least two), or stop when a cell has more than two decimals.

## MINOR
- **m1. Unknown number hidden in a percent cell.** `+88.8777666%` and `+8887776.88%` in Total Gain/Loss Percent print as written (shape `\d{1,7}(\.\d+)?%`, unbounded decimals). The percent column is a cell the long-number rule never sees. Limit decimals to 4. VERIFIED.
- **m2. Three positions columns are neither validated nor written** (Sleeve Name, Last Price Change, Today's Gain/Loss Percent): `888777666` or garbage there is accepted and dropped. In the activity file Accrued Interest ($), Exchange Quantity, Exchange Currency, Currency, Exchange Rate, Type are never read or written; a bond purchase's accrued interest is a real dollar figure dropped without a word. The output's source section does not say these columns are omitted. VERIFIED (sleeve/lpc/pct runs; activity columns by reading read_activity, INFERRED for behaviour on a real file).
- **m3. Stops on ordinary retail content.** Treasury or bond symbols that start with six digits (CUSIP `912828ZT6`, `912797XX1`) stop with "long run of digits" (pre-existing check); `AT&T` as a Symbol stops (`&` is not in the symbol set); an en dash in an account name (`Individual – TOD`) stops; a double quote or `!`/`@`/`=` in a description stops. Not widespread for Fidelity but a bond holder stops every run. VERIFIED.
- **m4. money() direct accepts Unicode digits** (`١٢٣` → 123) because `\d` is Unicode; the pipeline is protected only by the earlier ASCII check in table_block. Use `[0-9]`. VERIFIED (direct call).
- **m5. Unknown number split across two text cells of one row passes** (Account Name `IRA 888 77`, Description `7766`; activity Action `FEE 8887`, Description `77 7666`). Each piece is under seven digits. VERIFIED. Inside the declared "six digits or fewer" only if read per cell; the limit does not say per cell.

## Table
| Item | Verdict | Basis |
|---|---|---|
| R1 (pipe split) | CLOSED for the pipe and backtick; CLOSED-WITHIN-DECLARED-LIMITS for unknown numbers split by `( ) $ % + * # : ; & '` (pass, as the limits say brackets etc. pass); NOT CLOSED for the file's OWN number split by a letter (B1). Own number split by each of those 11 characters is caught in all five cells (desc, name, activity Action/Description/Account): VERIFIED t1 | VERIFIED |
| R2 (look-alike characters) | CLOSED: DEL, tab, form feed, ESC, NUL stop (via CONTROL); non-ASCII stops in positions and activity data cells; a non-ASCII header cell fails the layout check in both files; the footer clock is ASCII-only by regex; other footer cells are never written; a non-ASCII file NAME is not checked but only its digit runs are masked (a full-width digit ends up in the printed name; harmless) | VERIFIED t2 |
| R3 (unknown number, odd forms) | NOT CLOSED: date-shaped tokens (B2), the Symbol cell (B3), the option strike (B4). Dollar exemption: CLOSED-WITHIN-DECLARED-LIMITS (named in the limits; `$888,777,666` passes) | VERIFIED t3, t4, t9 |
| R4 (number cells) | CLOSED. `1,234`→1234, `1,234,56`, `01,234`, `1,234.5,6`, `-($5)`, `( 5)`, `$ 5`, `$-5`, `(+5)`, `(-5)`, `1,00`, `1,2345`, `.`, `+` all stop; `00`→0, `+.5`→0.5, `(.5)`→−0.5, `($1,234.56)`→−1234.56, `5 `→5, a 40-digit string→accepted as given (fine); percent cells use a separate rule (m1, M-g) | VERIFIED t5 |

## Item 2: what the repair broke (realistic content)
Ordinary content that runs: activity action `YOU SOLD CLOSING TRANSACTION PUT (KRE) SPDR S&P REGIONAL BKG DEC 18 26 $60 (100 SHS) (Cash)` with Symbol `-KRE261218P60`; a SPXW option symbol with decimal strike `-SPXW261218C5800.5`; BRK.B, BRK/B, BF.B, T, VOO with `S&P`, `1/10 OZ`, `5.5% PFD`, `(REG)`; `FDIC 50% + 1`; fractional quantity `0.5432`; `"1,234.5"` quantity; negative option quantity `-3` with negative value; value `$0.00`; money-market and Pending Activity rows; account names ROTH IRA, Individual - TOD, Health Savings Account, BrokerageLink, My Acct 2, Joint WROS - TOD, Roth IRA (2), Kids 529 #1, 401(k), John's IRA. No silently altered cell was found among these. Over-eager stops: m3. A word of six digits or more (`ORDER 123456`, `TEL 800-555-0199`, `CONTRACT 1000000 SHS`) is cut visibly to its last four, as declared.

## Item 3: privacy_check
- (a) A known number it still misses with the cell rules bypassed: letter-separated, `777x123x456`, `5555x9999`, `Z5555 x 9999` all PASS (B1). Caught: `777.123.456`, `777123 4 56`, a split across a line break, a split across pipes, `456123777`, `Zx55559999`, `Z 5 5 5 5 9 9 9 9`, lower-case, a missing or different leading letter.
- (b) Deterministic false alarm on a realistic output: none found beyond the declared file-name date (M-d). The whole-line test joins every numeric cell of a row (Qty, Last, Today, Total, Value, Avg, Basis, % run together), so a 8–9 digit own number appears by chance with probability about rows × 25 / 10^8 per run; I found no fixed case (INFERRED; a search for one was not exhaustive). Note the false-alarm direction is safe.

## Item 4: limits and declared residue, honest and complete?
Not complete. Add to "Limits after read 2": (1) a known number separated by letters is not caught (B1); (2) date-shaped tokens that are not dates, up to 8 digits each and chainable, pass (B2); (3) the Symbol cell and the option strike do not use the long-number rule (B3, B4); (4) a percent cell may carry up to 7 integer digits plus any decimals (m1); (5) an unknown number split across cells passes (m5); (6) columns never written or never checked (m2), and dollar cells are shown to the cent only (B5); (7) a bond CUSIP symbol starting with six digits, `AT&T`, and an en dash stop the run (m3). The existing bullets are accurate as worded, except "The file's OWN numbers are caught in every separator form" which B1 falsifies for letters, and "Any other long number in a text cell stops the run" in render()'s source line, which B2–B4 falsify. Residue M-c to M-g stand.

## Counterexamples run
Handled correctly: own number split by 11 punctuation characters × 5 cells; own number split by pipe, line break, dots, spaces, letter-lead variants; DEL/tab/FF/ESC/NUL; non-ASCII header cell (positions and activity), non-ASCII footer clock, non-ASCII activity row; Type with digits; percent `888777666%`; `$888777666` and `1/2/20265` in a Description; Description `$888,777.66` style (passes by declared exemption); symbols `888-777-666`, `888777666`; own number as option strike; money() list in the R4 row; short option, zero price, fractional and comma quantity; the realistic option/equity/account-name list in Item 2.
Defects: B1–B5, m1–m5.
Not run: a real activity file (none), a real positions file (forbidden).
