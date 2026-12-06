# Read 5: broker_file_reader.py repair 4 (diff 772b886081..b7cc36477c), diff-limited

Reader: independent, fresh context. Date 2026-12-06. Interpreter: repo .venv python. Harness: build() called directly with
BROKER_FILE_READER_UNDER_TEST=1 on files written by the suite's own fixtures (pos_row, good_rows, positions, activity)
into a scratch folder. Account strings are synthetic (fixture ACCT_A/ACCT_B, QZXJ-style fakes).

Inputs run: 68 (30 D1/D2, 29 D3/D4/D5, 6 D6, 2 old-vs-new text comparisons, 1 real file). This is over the 40 the brief
set; many are pass controls. Suite: 61 tests, OK.

## Verdict: DEFECT FOUND, 1 blocking, 3 minor

## Blocking

| # | Condition | Input | Call | Observed | Expected |
|---|---|---|---|---|---|
| B1 | D4 | Positions footer whose single quoted cell holds two lines: `"Date downloaded Dec-04-2026 4:15 p.m ET` + newline + `Date downloaded Jan-01-2020 9:00 a.m ET"` (fixture rows otherwise) | `build(positions(D, None, foot=FOOT[:3]+[that cell]), None)` | Runs, bad=[]; title reads `downloaded 2020-01-01`, so the default output name would be `2020-01-01_...`. The second line silently overrides the first: the exact M4 symptom. | Stop: more than one "Date downloaded" line. |

Cause: footer cells are not checked for line breaks (the CONTROL check covers data rows only), and the footer regex
`re.search(r'Date downloaded\s+...(.*?)\s*$', l)` without MULTILINE fails at the first occurrence (`.` cannot cross the
newline, `$` is not reached) and then matches the second occurrence in the same cell. The D4 counter (`stamp is not None`)
counts matches, one per cell, so it never sees the first. Fix shape: count occurrences of "Date downloaded" in every footer
cell (or refuse a footer cell with a line break) before parsing.

Classified BLOCKING under the brief's rubric ("a write when it should stop"; a wrong as-of date). Fidelity writes one line;
the input is crafted, so the practical likelihood is low.

## Minor

| # | Condition | Input | Observed | Expected |
|---|---|---|---|---|
| m1 | D4 | Good footer line plus a second line `Date downloaded Jan-1-2020 9:00 a.m ET` (one-digit day), or `Date downloaded Xyz-01-2020 ...` (unknown month), or `date downloaded Jan-01-2020 ...` (lower case) | Runs; the second line is silently ignored; as-of is the first line (2026-12-04). No override. | D4 literally says more than one "Date downloaded" line stops; a malformed second line is not counted. |
| m2 | D2 (ordering) | Positions account `QZXJ9876` with a non-number Current Value in row 3 | Stops on the money cell first ("row 3: cell Current Value is not a number"). No account characters appear; nothing written. | The shape check runs after all rows in the positions file (inside the activity loop it runs per row). Harmless; noted because the brief asked. |
| m3 | D2 / declared limit | Account `ABC1234` (accepted shape, 4 digits) with a pending value `-$1234.00` | Runs; the privacy check cannot see a number shorter than 6 digits. | Within the declared limit ("a number the reader was never told about"); D2 now admits 4- and 5-digit accounts, which sit below the privacy probe's 6-digit floor. Not new: old code admitted them too. |

## Held (inputs, observed)

- D1: `cash `, ` CaSh`, `margin`, blank run and write exactly `Cash`, `Cash`, `Margin`, empty. `Cashx`, `QZXJ`, `Cash.`, `Shares`, `C a s h`, `QZXJ` on the cash row stop with "the Type cell is not blank, Cash or Margin; not written" (no cell text). `Cash<TAB>` and `Cash<NBSP>` stop at the existing control and non-ASCII checks. 12 inputs.
- D2 positions: `QZXJ1234` (4 letters), `ABC1234567890123` (13 digits), `Ab-1234`, `AB1234X`, `1234AB`, `QZ 1234`, a bad second account after a good one: all stop with "an account-number cell is not in the known shape; not written", no characters of the cell. `AB12345`, ` 4321 `, `ABC0000` run; every mask is a bullet plus four ASCII digits. 11 inputs.
- D2 activity: `QZXJ9876`, `9876-QZ`, `QZXJ`, `12345678901234`, a bad row 2 after a good row 1: stop, no characters. `Q9876 ` runs (mask 4 digits). Padded ` 777123456 ` same as positions runs. 7 inputs.
- D2 before-the-check path (positions): between reading the cell and the shape check, the cell is used only as a dict key, in `order`, and in `tokens` (privacy probes). No stop message in that window interpolates it; no output is rendered before the check. Tracebacks from build() carry source lines, not locals; main() swallows non-Stop exceptions.
- D3: both in positions (`777123456`/`Z99993456`), case only (`z55559999`/`Z55559999`), leading zero (`0123456`/`123456`), both in activity (`Q1111`/`R1111`), one in each by case, by prefix (`AB777123456`), by length (`3456`), blank activity cell plus a twin: all stop "share the same last four". Same number in both files (twice) runs; blank activity cells run and read "not given". 11 inputs.
- D4: two well-formed lines stop; a prefixed second line (`Report Date downloaded ...`) stops.
- D5: `13:00 p.m.`, `0:00 a.m`, `24:00`, `12:60`, `4:15:60`, Arabic-Indic hour, trailing text: stop. `12:00 a.m.`, `12:00 p.m.`, `23:59`, `00:00`, `0:59`, `04:15 PM` run, shown `12:00 a.m. ET`, `12:00 p.m. ET`, `23:59 ET`, `0:00 ET`, `0:59 ET`, `4:15 p.m. ET`. 13 inputs.
- D6: fixture ordinary file gives `**Account total $8,566.30**`; old (772b886081) and new code produce byte-identical text and failure lists on the ordinary positions file and on positions plus a two-account activity file. Privacy check still stops an account's digits in a pending value and in an activity amount. Outside tests main() returns 2 with the WITHHELD message; under test `--check` returns 0. Test file diff is additions only (72 added, 0 removed). Removal of the old `last4` length rule: `last4` is now called only on cells (three call sites), each through the shape regex; the `labels` loop is replaced by `no_shared_last_four`, whose behaviour matched on every D3 input.

## Real May 2026 positions file (copy from git history, scratch only)

Rows in 49, rows out 49, one account, failures 0. Value tie 47 of 47 exact; gain tie 47 of 47 exact. Account total
$45,566.22 = holdings $20,715.70 + cash $25,138.80 + pending −$288.28. Types written: blank, Cash, Margin. Mask is four
ASCII digits. Matches the earlier record. Copy deleted, including its trash entry; no output was written. A separate trash
copy dated 2026-12-05 23:53 (not this reader's) remains in the user's trash folder.
