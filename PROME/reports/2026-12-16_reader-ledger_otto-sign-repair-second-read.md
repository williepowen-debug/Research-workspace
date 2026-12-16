# Reader ledger: OTTO's sign repair, the second independent read (DOCKET line 1677)

**Filed 2026-12-16 15:43 ET (`date`) by PROME session prome-20e.** The reader was a general-purpose agent on Opus (label otto-fix3-reader-20e, ORCH_LOG touch 24-OTTO-SIGN-REPAIR-READ-2), a different agent from the first reader, read-only, no network, bounded to OTTO commit 27ac16384b. Its text follows below the rule, unedited apart from its last paragraph (where the test scripts were). **PROME's own check:** PROME re-ran the reader's `replay.py` offline in the scratch copy: 840 of 840 cells match the ledger (690 figures, 150 blanks by design), no differences, and old against new identical on all 1,083 shared field values. PROME re-ran nothing else. **State of the repair after this read:** the reported defect (an unreadable cell returning the next number) is INDEPENDENTLY VERIFIED closed; no figure on file is wrong or lost, by two independent replays and two independent scans. STILL UNRESOLVED, OTTO's: findings 1 to 4 (❌) and the limits in 5 to 9 (⚠️); none of their routes occurs in the 168 exhibits. This was read two of three on this repair. Sent to OTTO: `AGENTS/OTTO/inbox/2026-12-16_from-PROME_second-read-holds-with-limits.md`. The reader's memo-location remark ("still in PROME/inbox/") was true when it read; the memo is now in `PROME/inbox/processed/`.

---

# Independent read of OTTO commit 27ac16384b (`AGENTS/OTTO/scripts/panel_10d.py`, the own-cell sign repair)

Written 2026-12-16 15:42 EST. Read-only on the repository. Every run used a scratch copy with networking switched off at the operating-system level. The commit and files are as described. The memo is still in `PROME/inbox/`. Statements are VERIFIED (run or read by me) unless marked.

## Verdict: HOLDS WITH LIMITS

The reported defect is closed: a cell the script cannot read no longer returns the next number in the document, on any of the 19 fields. No figure on file is wrong or lost. 840 of 840 cells match the ledger through the script, and 840 of 840 match through a reader I wrote separately. **A wrong number can still be written with status OK and code 0**, by three routes, none of which occurs in the 168 exhibits: (a) a different row whose label ends in the same words, if the current row is relabelled; (b) a sign carried by something the script ignores, such as `CREDIT`, `(1)` or a dropped byte; (c) any wrong figure of ordinary size. **I found no path that loses a real number silently**: every loss carried a named miss and code 3.

## The rule the code implements

- **Locating a figure** (`SPECS`, `_row`, `_brow`, `parse`): find every print of the label, in any letter case, followed by one `{n}` (Bridgecrest `(n)`; Santander's Initial Purchase row uses a count and two dates). The figure must start right there, be unsigned with exactly two decimals (the pool factor is cut to four), and be followed by the end of the text, `{digit`, `(1 to 3 digits)`, `(one lower-case letter)` or a word starting with a capital, other than CR, DR, Cr, Dr, Credit, Debit. If any print fails, or two prints differ, the field is blank with a named miss. Nothing checks what stands BEFORE the label.
- **Ceiling** (`read_exhibit`): after the five metrics are computed, a value below 0 or above 35 / 60 / 55 / 80 / 30 (60+ delinquency, cumulative loss, annualised loss, recovery, extensions) is blanked with a miss. A value equal to the ceiling is kept. Inputs are not bounded.
- **Exit codes** (`main`): 0 nothing listed; 2 bad argument, or the seasoning check refused the write; 3 a row was unread, kept, changed, blanked, partial or INVALID; 1 only a Python crash. A dry run returns 3 only for rows not read clean. It never compares with the ledger.

## Findings, most serious first

| | Claim tested | Artifact | Test | Observed | Proposed change |
|---|---|---|---|---|---|
| ❌ 1 | C1: the figure is the field's own cell or blank; a "whole label" is matched | `_row()`, `_brow()`: no left anchor | `cex.py`: real October Exeter 2024-1 and November Santander 2024-1 exhibits, with a "Prior period ..." or "Average ..." row added and the current row relabelled | Cumulative loss 19.53 reads 17.90; extensions 5.85 reads 4.10; Santander 60+ rate 10.09 reads 9.50. All status OK, code 0. It needs both changes at once: if the current label stays, the result is a named blank. Santander's cumulative loss is safe (cross-check). The old version does the same, so this is not new. It is the same class as the 12/15 opening-balance fault | Require a line reference directly before the label. Measured: 1,233 of 1,290 real prints have one; the other 57 are Santander's Initial Purchase row. It rejects both Exeter cases |
| ❌ 2 | Scan pass 1: "anything else is listed" | `scan_negatives.py`, `PLAIN` | `scanblind.py`: 14 forms planted on 19 fields | Trailing forms are never listed: `x-`, `x -`, `x CR`, `x (CR)`, `x Credit`, 0 of 19 each. For `x-`, the pattern gives back the last digit and passes. The author's "100 of 100 planted" used leading forms only. **The conclusion is still right**: my scan catches trailing forms and finds 0 | Stop the pattern giving back digits; plant trailing forms |
| ❌ 3 | Limits note: a word after the figure is a gap "other than CR, DR, Credit or Debit" | `_NEXT` | `final.py`, `cex.py` | `4,117,999.94 CREDIT` is read as a positive, code 0. So are `NEGATIVE`, `Net Recovery`, `(1)` and `(a)`. Removing DR, Credit and Debit from the code leaves the author's run at ALL PASS, so those words are untested | Ignore case for the credit words; state the `(1)` and `(a)` gap; add tests |
| ❌ 4 | Code 0 means "no figure on file changed" | `merge()` | `codes2.py`: earlier row INVALID but holding 9.99, then a clean re-read | 9.99 is replaced by 5.85, code 0, nothing listed. Replacing it is right; the silence contradicts the usage text. No row on file is INVALID today | List it, or reword |
| ⚠️ 5 | A minus in any print form is refused | `fetch()`: `decode("utf-8", "ignore")` | `cex.py`, through the script's own `fetch()` with stubbed bytes | A minus sent as the single Windows-1252 byte 0x96 is deleted before parsing; the figure reads positive, code 0. `&#150;` and U+2212 are refused correctly. The archive was saved AFTER this step, so it cannot show a dropped byte, and "as filed at the SEC" overstates it. All 168 saved files are plain ASCII. Whether the SEC would accept such a byte: UNKNOWN. Older than this commit | Decode strictly, falling back to cp1252 |
| ⚠️ 6 | Can anything see a lost minus of ordinary size? | `derive()`, `CEILING` | `cex.py`, `ident.py` | In general no: Bridgecrest at 4,200,000.00 reads 22.00, code 0. One partial catch: in a true Exeter net-recovery month, recovery exceeds 100%, is refused and gives code 3, but the wrong loss rate (4.61) is still written. Figures too small also pass (net loss in thousands reads 0.02) | The exhibits hold a check: net loss equals the change in cumulative loss (Santander, Bridgecrest) or liquidated minus proceeds (Exeter). It holds within $1.00 in 166 of 168; the other two differ by 0.6% and 1.1% |
| ⚠️ 7 | The acceptance run protects the ceilings | `run_acceptance.py`, `selftest_cells` | `mutants.py` | Ceiling check removed: the run fails, as it should. All five ceilings multiplied by 10: ALL PASS. The check is tested, its values are not. Dropping "unread" from the live exit code also passes; I tested that case and it returns 3 | Pin the five values; add an unread live case |
| ⚠️ 8 | "840 of 840 cells" | Ledger | `replay.py` | True, but 150 of the 840 are blank by design. The evidence is 690 figures | Say 690 figures and 150 blanks |
| ⚠️ 9 | Dry run code 0 | `main()` | `codes.py` | A dry run whose figure differs from the ledger returns 0 | Say so in the usage text |
| ✅ 10 | No real figure lost | Parser on 168 exhibits | `replay.py`; `own.py` (my table-row reader, imports nothing of the author's) | 840 of 840 both ways. No cell differs or is newly blank. 0 of 1,290 prints refused | None |
| ✅ 11 | 0 negatives on a read field | 168 exhibits | `own.py`, loose keywords, 11 negative forms including trailing | 0. Finding 6's arithmetic also supports a positive net loss in all 168 | None |
| ✅ 12 | Acceptance run passes and its main guards are really tested | `run_acceptance.py` | Run offline; guards removed by me | ALL PASS, code 0, self-test 95 of 95; matches the saved output apart from missing-contact warnings. Cell guard off: self-test 74 of 95. Follow check off: 76 of 95. Ceiling off: 89 of 95. Each ends non-zero | None |
| ✅ 13 | Nothing that worked is broken | Old and new on 168 exhibits | `replay.py` | All 1,083 shared field values identical; misses and metrics identical. The only difference is the three delinquency buckets, removed on purpose (396 values) | None |
| ✅ 14 | Exit codes | `main()` | `codes.py`, real child processes | Clean 0; listed 3; crash while writing 1; crash while parsing 1; unknown flag 2; clean dry run 0; refused dry run 3. The author's crash test catches the error and supplies the words "exit 1" itself; the behaviour is right | None |
| ✅ 15 | Ceilings have room | Ledger maxima | `replay.py`, `cex.py` | Highest on file against ceiling: 16.67/35, 28.91/60, 26.93/55, 38.18/80, 7.85/30. None within 20 percent. Through `main()`, each ceiling value is kept and 0.01 above is refused by name | None |
| ✅ 16 | Pool factor: 10 of 57 cells 0.01 high | Santander exhibits | `own.py` | Confirmed, all 10 high by 0.01: 2022-6 (2025-11, 2026-02, 2026-05, 2026-11), 2023-1 (2025-10, 2025-11, 2026-07), 2024-1 (2025-09, 2026-05, 2026-11) | None, as asked |

## Other counterexamples, all through `main()`

| Case | Outcome |
|---|---|
| Summary line without a reference (17.90%) above the detail line | Correct: detail figure read, summary ignored, not mentioned |
| Same summary line with a reference | Real number lost, named miss |
| References `{95a}`, `[95]`, `(95)`, `{ 95 }`, `{95}*`, `{95} 1`, `{95} (1)`, `{95}{96}` | Real number lost, named miss (0 such cases in the 168) |
| Figure split after a comma, before the cents or after the first digit; page-break text before it | Real number lost, named miss |
| Label wrapped by a line break | Correct; with an added non-breaking space, lost with a named miss |
| Labels `Extension Rate (%)`, `Extension Ratio`, `Net losses during the period` | Real number lost, named miss |
| Second (prior-month) column, or one decimal (19.5%) | Real number lost, named miss. The old version read both: stricter, and visible |

## Not tested

- **Live SEC fetch, filing lookup, and whether the saved exhibits equal the SEC's bytes:** no network allowed. I checked only the saved files.
- **How likely an issuer is to make the label change in finding 1:** UNKNOWN. It appears in none of the 168.
- **Proposed changes:** only finding 1's anchor and finding 6's arithmetic were measured on the exhibits. None is a tested repair.
- **`collection_period()` and `months_seasoned()`:** they still take the first match in the document. The values match the ledger in the author's replay; I did not attack them.
- **The rest of the desk, and deals outside the panel:** out of scope.

Scripts were beside the reader's original file in a session scratchpad (not kept): `common.py`, `replay.py`, `own.py`, `ident.py`, `mutants.py`, `cex.py`, `codes.py`, `codes2.py`, `scanblind.py`, `final.py`. In `cex_out.txt` the label "correct" on the CREDIT, NEGATIVE, Net Recovery, `(1)`, `(a)`, 0x96 and image-minus lines means only that the number was unchanged; with the sign lost, those are wrong readings.
