# Read 4 — broker_file_reader.py, repair 3 (commit 1c831c0d5d), independent counterexample read

Reader: fresh agent, did not write the tool. Repository not modified (git status clean after the read; the one
`__pycache__` file under PROME/tools predates this read, 23:43 ET, author's run). All inputs, outputs and scripts are in
this folder: `harness.py`, `t1_freetext.py` … `t7_real.py`, one sub-folder per input under `cases/`, and `real/`.
Interpreter: /home/willi/Research-workspace/.venv/bin/python, `-B`, BROKER_FILE_READER_UNDER_TEST=1, every run via
`broker_file_reader.main(['--dir', <case>/in, '--out', <case>/out.md, ...])` with stdout and stderr captured.

Marker used for leak tests: unknown number `864209753` (never in the tool's token set) and the word `QZXJ`; a leak is
counted if the marker's digits appear in the digits-only form of the written file or of the terminal text, or the word
appears verbatim. Known-number tests use the file's own account number `777123456` (and `Z55559999`).

**Distinct counterexample inputs run: 139** (138 synthetic case folders + the real May 2026 positions file).

## Verdict: CLEAN WITH MINORS — 0 blocking, 9 minor

---

## Blocking findings

None.

---

## Minor findings

| # | Input (minimal) | Call | Observed | Condition / why minor |
|---|---|---|---|---|
| M1 | positions holding row, `Type` = `QZXJ FIRSTNAME LASTNAME` | `case('p-type-words')` | rc 0, written; Type column reads `QZXJ FIRSTNAME LASTNAME` | C1. `Type` is matched only by `[A-Za-z ]{0,24}`, so any 24 letters the file gives are written verbatim: the one file cell whose words still reach the output. Digits cannot ride (`Type`=`864209753` stops), so the account-number class is closed; a name could ride. The real file's Type values are blank, `Cash`, `Margin`. Fix: a fixed list. |
| M2 | activity `Account Number` = `FIRSTNAME LASTNAME` (also any positions Account Number cell) | `case('a-acctnum-words')` | rc 0; account shown as `•NAME` in the arithmetic and activity tables, reported as "not in the positions file" | C1 overclaims slightly: the Account Number cell is not shape-checked, so the last four letters or digits of whatever text it holds are written. At most four characters; same masking design as before. |
| M3 | activity file with two rows: `Account Number` `777123456` (in positions) and `Z99993456` (not in positions) | `case('a-c8-same-last4')` | rc 0, written; both rows shown as account `•3456`; arithmetic row "activity rows 2 … sum of amounts +$130.32" mixes both accounts; the "account in the activity file and not in the positions file" line for the second account is NOT printed; one balance-walk break is listed | C8 says two accounts sharing a last four stop the run; that is enforced only in the positions file. In the activity file they merge silently and a foreign account is labelled as a positions account. Classified minor, not blocking: pre-existing (unchanged by this diff), and reachable only when an account absent from the positions file (positions already stops when both are present) shares a last four with one present. It IS a mis-attributed sum if it occurs. Fix: apply the same last-four collision stop across the union of positions and activity account numbers. |
| M4 | footer with two lines: `Date downloaded Dec-04-2026 4:15 p.m ET` then `Date downloaded Jan-01-2020 9:00 a.m ET` | `case('asof-two')` | rc 0; title and as-of read `2020-01-01`, default file name would be `2020-01-01_…` | C3 / item 6: a second as-of line silently overrides the first (last wins). Pre-existing; Fidelity writes one line. Fix: stop on more than one. |
| M5 | `Date downloaded Dec-04-2026 4:١٥:٥٩ p.m ET` (Arabic-Indic digits); also full-width `４:１５` | `case('asof-unicode')`, `case('asof-fullwidth')` | rc 0; output carries `4:١٥:٥٩ p.m. ET` and `4:１５ p.m. ET` raw | C3 ("closed shape") and the kept rule that non-ASCII stops: `CLOCK` uses `\d`, which matches any Unicode digit, and the minute and second groups are written as given (the hour goes through `int`). At most four digits; footer lines are not under the cell ASCII check. Fix: `[0-9]` or `re.ASCII`. |
| M6 | `Date downloaded Dec-04-2026 23:59 p.m. ET` | `case('asof-23pm')` | rc 0; as-of written `23:59 p.m. ET` | C3 "each field in range": an hour of 13 to 23 with a.m./p.m. is accepted; the as-of clock is then ambiguous. Fix: hour 1 to 12 when a.m./p.m. is present. |
| M7 | `Total Gain/Loss Percent` = `1,234.50%`; `Percent Of Account` = `12345%`; option symbol `-BRK.B…` | `case('f-pct-comma')`, `case('f-pct-5digits')` | rc 2, "not a percentage in the known shape" | New false stops from the tightened shapes (repair 3 dropped the comma allowance and the 7-digit limit; option underlyings lost the dot). Safe direction; a large option gain could stop a real run. The real May file has none. |
| M8 | activity `Accrued Interest ($)` = `NaN QZXJ`; positions cash row `Total Gain/Loss Dollar` = `864209753`; `Last Price Change` = marker | `case('a-accrued-bad')`, `case('p-cash-unread-num')`, `case('p-hold-Last_Price_Ch')` | rc 0, written; nothing from those cells in the output | Malformed numbers stop only in cells the reader uses; cells it never reads (Accrued Interest, Exchange columns, Last Price Change, Today's percent, cash and pending rows' gain, basis, quantity and price) are not validated. Not written, so no leak and no wrong figure; pre-existing. |
| M9 | holding value `$10000000000.00` plus cash value `$0.123456789012345678901234567` | `case('r-ctx-sum')` | account total printed `$10,000,000,000.12345678901234568` (exact sum has 27 decimals) and the "subtotals add" check passes | C5 says no figure is rounded. The computed total is rounded silently to 28 significant digits (the Decimal default), and the cross-check uses the same rounding. Only with absurd precision; cash and pending values have no digit cap. Fix: cap decimals on input or use a wider context. |

---

## Item 2 — carriers for an UNKNOWN number that remain by construction (not findings; stated plainly)

Every number cell the reader writes can hold any number, and the arithmetic stops none of them. Each line was run
with `864209753` and the output carried it:

| Carrier | Input | Output | Arithmetic check that applies |
|---|---|---|---|
| Quantity | qty `864209753`, last `$1.00`, value `$864209753.00` | `864,209,753` (also in the terminal total) | value = last × qty: ties, because the values were chosen to |
| Last Price decimals | last `$0.864209753`, qty 1, value `$0.86` | `$0.864209753` (contiguous, now that prices are not rounded) | ties (checked to the cent) |
| Today $ | `+$864209753` | `+$864,209,753.00` | none |
| Avg cost | `$864209753` | `$864,209,753.00` | none |
| Total G/L $ when Basis is blank | `+$864209753`, basis blank | `+$864,209,753.00` | skipped (needs both) |
| Cash or pending Current Value | `$864209753` | `$864,209,753.00` (and in the terminal) | only the sum, which agrees by construction |
| Every activity number cell (qty, price, commission, fees, amount, balance) | qty `864209753`; price `0.864209753` | `864,209,753`; `$0.864209753` | none (the balance walk lists breaks, never stops) |
| Percent cells | up to 6 digits each (`8642.09%`) | written | none |
| Option strike | up to 8 digits (`86420.975`) | written | must match the description only |
| Option expiry | 6 digits, must be a real date | ISO date | — |

The `account_shaped` last check never fires on any of these, because every written number carries commas, a point,
a `$` or a `%`. For an unknown number, therefore, the only protection is that the cell is meant to hold a figure. A
real Fidelity number cell holds a figure, so I do not count this as a defect of the repair; it is the limit of a
transcription that writes figures.

**Known numbers (C4) held:** `777123456` in quantity, last-price decimals, Today $, Avg cost, Total G/L with basis
blank, cash value, activity Amount, activity Fees with no Account Number column, strike `77712.345` + qty `6`
(digits run across the cell boundary), Avg cost `$0.7771` + Basis `$23456` (across the boundary), and `$55559999` for
account `Z55559999`: every one stopped with "privacy check … nothing written", rc 2, nothing written. Outside C4's
letter and not counted: a known number whose digits are interleaved with other digits in the same line (e.g. percent
`7771.23%` and `456%` with the Value cell between) or split across two lines is not detected; this needs a deliberately
built file.

---

## Item 3 — figures

- Diff check: `check_positions`, `check_activity` and `money()` are unchanged by the repair; `percent()` is only
  tightened; `parse_option` now returns the strike as text, used only for display. No arithmetic check changed.
- Unrounded output held: `$0.0012345` → `$0.0012345`; Avg cost `$.0020` → `$0.0020`; Today `-$0.001` → `−$0.001`;
  `$1.5` → `$1.50`; `$3` → `$3.00`; qty `1.500` → `1.500`; `$2.0000` → `$2.0000`; value `$7201.800` → `$7,201.800`
  (ties, Decimal equality); `$12345678901234567890123.45` printed whole; option `$1.255` × −2 × 100 = `−$251.00` ties.
- `$7201.801` value: rc 1, "value is not last × quantity", nothing written (sub-cent value does not tie, as before).
- 27-digit value: rc 2 "unexpected InvalidOperation; nothing written" (no cell in the message).
- Negative zero `(0.00)`, `-0`, `-$0.00` print `$0.00`.
- Only exception: M9 (computed total at 28 significant digits).

## Item 4 — earlier properties re-checked after the repair (all held)

Data row after a blank line stops; renamed column (`Qty`) stops naming only the missing known column and counting the
unknown one; duplicate column stops; `1,00` and `$7,201.8.0` stop; ESC control in Account Name stops; `®` in a
Description and NBSP in a Symbol stop (cells no longer written, still fail closed); quoted line break in a Description
stops; blank required Current Value stops; no data rows stops; account id shorter than four stops; positions C8
(`777123456` / `Z99993456`, and `777123456` / `777-123456`) stops; digit symbol `912828XY7` and lower-case `gld`
stop; lower-case option description stops; arithmetic failure → rc 1 and no file; privacy failure → rc 2 and no file;
existing output → rc 2, file content still `PRE-EXISTING`; `--check` → rc 0 and no file.

## Item 1 — free text, file names, headers, messages (all held)

No marker reached the output or terminal from: Account Name, Sleeve Name, Description (holding, cash with `HELD IN`
prefix, pending), Last Price Change, Today's percent — in each of the four row kinds; cash/pending unread number cells;
a footer line; a prefix before `Date downloaded` (the line is parsed, the prefix dropped); activity Action (also
`YOU BOUGHT <marker>` → class `BOUGHT`), Description, Account, Type, Accrued Interest, the four Exchange/Currency
columns; activity with no Account Number column and the number in Account (`not given` written); positions and
activity file names with letters and digits; an unknown header column (count only); a wrong first header cell (fixed
message). A suffix after the clock, an out-of-range clock, a two-cell footer line, bad Run or Settlement dates, ISO
Run Date, a 9-digit Settlement Date, a non-date option expiry and a digit activity symbol all stop with fixed messages.
Every stop message read carries only fixed words, row numbers and known column names. Exceptions surface as the class
name only. Exceptions to "held": M1, M2, M5.

## Item 5 — ordinary files (held)

- Synthetic: 4 rows in → 4 table rows out, account total `$8,566.30` = holdings `$7,576.80` + cash `$1,000.00` +
  pending `−$10.50`, 2 of 2 exact on value and on gain; activity 2 rows, sum `+$629.32`, 1 of 1 balance pairs tie.
- **Real May 2026 positions file** (from git history, `b05c2b1091`, extracted to `real/in/` in this scratch folder,
  output kept here): rc 0, 49 position rows in → 49 table rows out, 47 of 47 exact on value and on gain, account total
  `$45,566.22` — the same figures the acceptance record gives for earlier repairs. This closes the record's "not
  established: the real May 2026 layout was not re-run after this repair". Type values seen: blank, Cash, Margin;
  3 rows now print prices with more than two decimals (C5 working as intended); every non-ASCII character in the output
  is one of the program's own glyphs (§ × • − ① ② ③).

## Item 6 — other notes (not counted as findings)

- The action class is chosen by prefix, so `FEE REBATE` reads `FEE` and `FEDERAL TAX WITHHELD` reads `OTHER`; this is
  C9 as written.
- Run Date `1/1/0001` is accepted and written `0001-01-01` (a real calendar date, as C3 requires).
- An option strike keeps the file's leading zeros (`060.500`).
- The real-file copy and its output were moved to the trash at the end of this read; `real/` is empty.
