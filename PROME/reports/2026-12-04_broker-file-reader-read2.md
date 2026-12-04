> PROME's note on this copy (2026-12-04): the reader's ledger, copied whole, except that where it wrote the label "acct" directly against its own invented test number, that number is written `<n>` here (n = the invented unknown number named in the ledger's second line). The repository's account-number guard refuses that label-plus-digits form whatever the number is. Nothing else differs from the scratch original.

# Second independent read — broker_file_reader.py repair (a592dfbaa5 → d3e55cbe88)
All inputs synthetic (own numbers 612345098 and X7654321, unknown 888777666). Scripts: /tmp/claude-1000/s/845455575685/scratchpad/broker_read2/h.py, t1…t9.py. Nothing in the repository touched.

**4 blocking · 7 minor**

## BLOCKING

**R1. B2 NOT CLOSED: the file's own number leaks when a table pipe splits it. VERIFIED.**
- Claim (acceptance, B2): "no separator can hide a known number". Cause: privacy_check cuts each line on `|` before stripping, so `612|345|098` becomes three cells of 3 digits and is never contained.
- Input: positions row 2 description `NOTE 612|345|098` (also `612 | 345 | 098`, and for a lettered account `X7654|321` in Description or in Account Name). Own number is 612345098 (row 1 Account Number).
- Command: `python3 PROME/tools/broker_file_reader.py --dir <folder> --out <folder>/out.md` (t8.py "pipeleak").
- Observed: exit 0, "✓ wrote out.md"; the file contains `| 2 | GLD | NOTE 612|345|098 END |`. The Account Name form printed `Roth X7654|321` in the accounts line and heading.
- Change: test the probe against the alnum of the WHOLE line as well as each cell (and the whole text), or drop `|` splitting. Also escape or stop on `|` inside any text cell (see M-a).

**R2. B2 residue: a known number written in full-width characters reaches the output. VERIFIED.**
- Input: Account Number `X7654321`, Account Name `Roth Ｘ７６５４３２１` (full-width letter and digits). Result: exit-path OK, output heading `account •4321 (Roth Ｘ７６５４３２１)`. Cause: ACCT_SHAPE is `[A-Za-z]?\d{6,}`; the full-width X is not in A–Z so the word is not account-shaped; the privacy probe uses ASCII-only alnum, so full-width digits are stripped away and nothing matches. (Full-width digits alone are cut to `…４３２１`, so the hole is the full-width letter; superscript/circled digits are the same class, INFERRED.)
- Change: `unicodedata.normalize('NFKC', …)` on every cell before scrubbing and before the privacy test; stop on any non-ASCII letter/digit in Account Name.

**R3. B3 NOT CLOSED: an unknown account number reaches the output in forms the declared limit does not name. VERIFIED.**
- The acceptance limit says only "spaces or commas inside it" pass. These single-word forms also pass, uncut, in Description, Account Name, activity Action, Description and Symbol: `ACCT<n>`, `888777666ACCT`, `AB888777666`, `acct:<n>`, `acct=888777666`, `[888777666]`, `~888777666`, `888777666x`, `888777666/`, `888/777/666`, `888_777_666`. (Cut correctly: plain, `-888777666`, `888-777666`, `888777666-1`, `(…)`, `#…`, `*…*`, trailing `.` `;` `:`, `x888777666`.)
- Command (t3.py, t9.py): build with the number in description `NOTE acct:<n> END`; output contains `888777666`. Activity Symbol `acct:<n>` also passes (only a whole-cell account shape stops).
- The repair replaced the digit-run scan with a one-word shape; EDGE strips only `().,;:#"'*`, and the regex allows at most one leading letter.
- Change: cut every maximal run of 7+ ASCII/Unicode digits (after NFKC) anywhere in a free-text cell, whatever surrounds it, and list the cut count in the source section (see M-b); or stop on any such run.

**R4. B4 NOT CLOSED: money() silently turns malformed cells into wrong figures. VERIFIED (money() direct; activity Amount end to end, t4.py, t5.py).**
- `(-5)` → **+5** (sign flipped); `(5` and `5)` → 5 (a truncated negative becomes positive); `+-5` → −5; `1,00` → **100**; `12,34` → 1234; `1,,5` → 15; `,5` → 5; `5,` → 5; `$5%` → 5.
- Input: activity row Amount `"1,00"` → output `+$100.00`; `(-5.00)` → `+$5.00`; `(5.00` → `+$5.00`; `"12,34"` → `+$1,234.00`. In positions, the value tie catches most of these; Amount, Commission, Fees, Price, Quantity in activity, and Today/Total gain in positions where there is no basis, have no tie, so nothing stops them. (A cell that fails the plain-decimal shape does stop: `--5`, `1.`, `−5`, `NaN`, `Infinity`, `1e3`, `0x10`.)
- Change: accept only `^[+-]?\$?[+-]?(\d{1,3}(,\d{3})+|\d+)(\.\d+)?$` and `^\(\$?…\)$` with matched parens and no inner sign; stop on anything else.

## MINOR
- **M-a.** A `|` in any text cell is written raw into the markdown table and shifts every later column (`A | B` in Description puts Value under Avg cost). VERIFIED. Escape as `\|` or stop.
- **M-b.** The scrub alters legitimate descriptions with no counter or flag, while the output header still says "Written by the reader, unedited": `ORDER 20261218`→`ORDER …1218`, `1000000 SHARES`→`…0000 SHARES`, `FUND 2025-2026`→`…2026 FUND`, `CALL 1-800-555-0199`→`…0199`, `1234567-1`→`…5671` (check digit folded into the last four), CUSIP all-digit `037833100`→`…3100`, `AS OF 12-18-2026`→`AS OF …2026`. Visible by the ellipsis, not silent, so minor; the header claim is false. VERIFIED. Add "N cells cut" to the source section and soften the header.
- **M-c.** Data after the first blank line is skipped silently when it is a single populated cell: a data row quoted as one cell (`"BIG,CO,1000,…"`), or a row with only one non-empty cell (`,,,,,,,,,,,,,$99999,,,,`) after a blank line or after the "Date downloaded" line passes as a footer. VERIFIED. Unrealistic shapes for Fidelity; B1 itself CLOSED for every multi-cell shape tried. Declare it or stop on a footer cell that holds 3+ commas or a `$` figure.
- **M-d.** False alarm: a token taken from a file name that is a date. `Accounts_History_20261204.csv` or `Portfolio_Positions_20261204.csv` makes `20261204` a "known account", the output title has `2026-12-04`, and privacy_check refuses every run (VERIFIED, t7.py). Real names `Portfolio_Positions_Dec-04-2026.csv`, `Accounts_History.csv`, `History_for_Account_X…csv`, `Accounts_History (1).csv` run. Ignore file-name digit runs that parse as dates (8 digits, 20xxxxxx).
- **M-e.** Over-eager stops on plausible Fidelity text: footer clock with seconds (`11:59:30 p.m ET`), `p.m. ET (delayed)`, and activity Settlement Date `--`, `n/a` or ISO (the file is unseen; UNKNOWN whether real activity files write `--`). `11:59 p.m ET`, `4:15 PM EST` run. Settlement `--` is in NOT_GIVEN for every other cell; make it consistent.
- **M-f.** csv quirk: `"SPDR"GOLD` is read as `SPDRGOLD` (quote glued to text), silently. VERIFIED, unrealistic for Fidelity.
- **M-g.** Percent cells are passed through as the file's string after shape check: `1,00%`, `1,2,3%`, Arabic-Indic digits `٣%` print as written, so a decimal-comma percent reads as a different figure. VERIFIED, display only.

## Table
| Defect | Verdict | Basis |
|---|---|---|
| B1 | CLOSED for all multi-cell rows (two blanks, comma-only blank then row, data after Date-downloaded, whitespace line, short and long rows, unterminated quote, multi-line footer cell). Residue M-c (single-cell shapes) | VERIFIED t1, t1b |
| B2 | NOT CLOSED (R1 pipe, R2 full-width). Closed for comma, NBSP, thin space, zero-width, soft hyphen, bidi, combining, slash, underscore, dot, em dash, lower-case, reversed word order, digits-only of a lettered number, backticks | VERIFIED t2, t2c |
| B3 | NOT CLOSED (R3) for single-word forms outside the shape; closed for typed cells (Type, percentages, symbol with 6+ digits, dates) | VERIFIED t3, t9 |
| B4 | NOT CLOSED (R4); NaN/Infinity/exponent/hex/unicode minus closed; catch-all exit 2 works | VERIFIED t4, t5 |
| M1 | CLOSED (whitespace-only name difference stops, which is fail-closed) | VERIFIED t9 |
| M2 | CLOSED for LF, CR, VT, FF, NEL, LS, PS, FS, tab; NBSP and zero-width space pass unchanged (not line breaks) | VERIFIED t9 |
| M5 | CLOSED: broken link in folder, link to the positions file as --out, missing --out folder all stop exit 2 | VERIFIED t8 |

## Item 3 answers
- **False alarm on every run:** a file name that carries an 8-digit date (M-d): deterministic refusal. I found no false alarm in content from the real May layout; a probe longer than 6 digits only collides with a figure by chance.
- **Known number still missed:** R1 (split by `|`) and R2 (full-width letter + digits).

## Item 4 — Limits and declared residue: not complete
Missing from "Limits added by read 1": (1) unknown numbers glued to letters or bracket/colon/slash/tilde punctuation pass (R3), not only spaced or comma forms; (2) the scrub alters legitimate digit runs of 6+ (order numbers, dates 20261218, year ranges, phone, all-digit CUSIP) and the header says "unedited" (M-b); (3) a pipe in a text cell breaks the table and hides a number (R1, M-a); (4) a footer line with one populated cell is accepted whatever it holds (M-c); (5) footer clock with seconds, a trailing word after "ET", and Settlement `--` stop the run (M-e); (6) money cells accept decimal-comma, one-sided parentheses and `+-` (R4); (7) the as-of clock rule (≤4 digits) is not mentioned. Declared residue M3–M5 is accurate as far as it goes; M5's "`--out` may point anywhere" stands.

## Counterexamples run (outcome)
Handled correctly: two blank lines; comma-only blank then row; whitespace-only line then row; data after Date downloaded; row 16 and 19 fields; unterminated quote; multi-line footer cell; own number with letters around it, dashes, dots, slash, underscore, NBSP, thin space, zero-width, bidi, combining, soft hyphen, backticks, reversed letter order, digits-only of lettered number; unknown number plain/dashed/leading dash/trailing -1/parens/hash/stars/quotes/trailing punctuation; 5-digit+letter (not cut, correct); `--5`, `1.`, `−5`, NaN, Infinity, 1e3, 0x10; control and line-separator characters in cells; two names for one account; two accounts with the same last four; broken link, link as --out, missing --out folder; activity symbol that is a 9-digit or dashed number; clocks `4:15 p.m ET`, `11:59 p.m ET`, `4:15 PM EST`; `+1,190.07%`, `-0.00%`, `0%`, `+0.00%`; negative `-$5`, `($5.00)`; descriptions with `11:59 p.m ET`, ISIN, `IRA 2026 PLAN`.
Defects: R1–R4, M-a to M-g above.
Not run: a real activity file (none exists; INFERRED behaviour from synthetic rows only).
