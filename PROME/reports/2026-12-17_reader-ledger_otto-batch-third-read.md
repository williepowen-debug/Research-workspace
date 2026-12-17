# Third independent read: OTTO commit 0e13b43adb, `AGENTS/OTTO/scripts/panel_10d.py`

Written Thu Dec 17 13:26:07 EST 2026. Read started Thu Dec 17 13:20:16 EST 2026. Read-only on the repository; every run used an export (`new/` = 0e13b43adb, `old/` = 27ac16384b) with networking off at the operating-system level (`unshare -rn`). Scope: `git diff 27ac16384b 0e13b43adb`. Commit bf2cce7d8f was not read.

**What I ran:** `run_acceptance.py` (read first; `fetch()` is replaced by the archive) and `scan_negatives.py` from the export; my own `ctx.py` (every real print), `cex.py` and `cex2.py` (counterexamples through `main()`, both versions, as a re-read and as a new month), `scanx.py` (the author's scan with new planted forms). Outputs: `acc_out.txt`, `scan_out.txt`, `cex_out.txt`, `cex2_out.txt`, `scanx_out.txt`, all in this folder.

**Marks.** ❌ = wrong output the author's record does not disclose, or a false claim. ⚠️ = a limit, a disclosed gap, or a refusal. ✅ = held. "Script" = `AGENTS/OTTO/scripts/panel_10d.py` at 0e13b43adb. None of the ❌ inputs occurs in the 168 saved exhibits.

## Defects

| # | Claim | Artifact | Command | Observed | Proposed change |
|---|---|---|---|---|---|
| ❌ 1 ACTION, VERIFIED | Finding 3: only what the issuer "really prints there" may follow a figure | Script 206-210 (`NEXT`), 218 (`cell_pattern`) | `cex2.py` A1, A2, A4 | The list is per ISSUER, not per FIELD. `Total <digit>` really follows only Santander's Initial Purchase figure, but is accepted after every Santander field. If Santander adds a Total column, the first component is read as the figure: 60+ rate 10.09 reads **4.00**; net loss `2,000,000.00 Total 3,143,885.16` gives annualised loss **5.96** against 9.37. As a new month: status OK, no miss, **code 0**. Exeter refuses the same shape (A4), though its `Collection Period principal amounts` leaks the same way (`cex.py` A3). 12/16 did the same: not new, but not closed as claimed | Make `NEXT` per field. `ctx.py` shows each field has only one or two following forms in all 1,290 prints |
| ❌ 2 ACTION, VERIFIED | Finding 3: `(1)` and sign words after a figure are refused | Script 209; ACCEPTANCE_4.md line 59 (gap 4) | `cex.py` B, `cex2.py` B1, B2 | On Bridgecrest a footnote has the same shape as a line number. `4,754,697.17 (1) Net Recovery`, `(1) CR`, `(1) Credit` and `(1) Negative: ...` are all read as a positive: OK, **code 0**. Only a bare `(1)` is refused. Gap 4 discloses the brace form `{1}` only and calls it harmless because these issuers print no brace footnotes; it omits the parenthesis form, the ordinary footnote style | Require the next number to be the row's own number plus one, or per-field words (change 1 closes this too) |
| ❌ 3 ACTION, VERIFIED, **NEW IN THIS COMMIT** | ACCEPTANCE_4.md line 60 (gap 5): "a dropped line number gives a named blank and code 3" | Script 198-199 (`_row`), 524 (`parse`) | `cex.py` C1 to C6, `cex2.py` C1, C1b, C4 | False for a field printed twice: Santander net loss, Exeter opening balance, Exeter liquidated. A print without its left number is now skipped in silence, and the other print is returned. With one Santander net-loss print reading `(3,143,885.16 )` and lacking its left number: 12/16 refused, code 3; this version reads **+3,143,885.16**, OK, **code 0**. Same for a conflicting value (4,900,000.00; Exeter 7,339,510.42) and for mismatched numbers `{91}...{92}`. The figure returned is wrong only if the skipped print was the right one, but the cross-check between the two prints is lost | Pin the number of prints: it is constant in every exhibit (2 for those three fields, 1 for the rest). Fewer means a named miss |
| ❌ 4 ACTION, VERIFIED, older than this commit | Finding 1: the un-numbered Santander rows are "tied to their column heading" | Script 246; `derive()` Santander branch | `cex2.py` D6 | The heading has no left anchor, so `Prior Pool Balance Initial Purchase ...` passes. The cross-check blanks cumulative loss and gives code 3, but the annualised loss is still computed on the refused pool and written: **4.68** against 9.37. The miss names cumulative loss only | When the cross-check fails, blank the annualised loss too. Anchor the heading on `Closing Date` |
| ❌ 5 ACTION, VERIFIED; likelihood UNKNOWN, low | Script 394: "No byte is ever dropped" | Script 393 (`decode`), 417 (`flatten`) | `cex.py` G | Byte 0x1E (Word's non-breaking hyphen) before a figure counts as white space, and `&#30;` is deleted by the HTML unescape. Both read as a positive with no miss. Condition D7 as worded (bytes that are not valid UTF-8) is met. Whether the SEC accepts such a byte: UNKNOWN | Replace control characters with a visible mark before collapsing white space |
| ❌ 6 BASIS, VERIFIED | Finding 2, and `scan_negatives.py` line 4: "anything else is listed" | `scan_negatives.py` 35-36 (`WORD`) | `scanx.py` | For Exeter and Santander the scan still uses a list of bad words. With 13 new forms it lists 161 of 325. Not listed on any label: `Net Recoveries`, `RECOVERIES`, `Recovery`, `Reversal`, `Gain`, `Deficit`, `{1} Net Recovery`; on Bridgecrest `(1) CR`, `(1) Net Recovery`. The conclusion (0 negatives on a read field) still stands: the stricter reader accepts all 1,290 prints and I listed what follows each one | Use the reader's fixed following forms, or reword the claim |

## Limits

| # | Claim | Artifact | Command | Observed | Proposed change |
|---|---|---|---|---|---|
| ⚠️ 7 VERIFIED | Finding 1 closed | Script 198 | `cex2.py` D1; `cex.py` D2 | `Prior period {97} Cumulative net loss ratio {97} 17.90%`, with the current row reworded, reads **17.90** for 19.53, OK, code 0. The qualifier stands before the number, so the anchor holds. This falls under the author's gap 1, which does not give this example. D2, a formula ending in the row's own number, also misreads; 12/16 refused that one | Add the example to gap 1 |
| ⚠️ 8 VERIFIED | A new heading after a figure is refused (gap 5) | Script 206-210 | `cex.py` E3 to E6 | As disclosed. Correct reports are refused if Exeter's `X.` becomes `XI.`, its signature block no longer starts `By:`, Santander writes `There were no material changes`, or a prefunded deal adds a `Subsequent Purchase` row. 12/16 read all four. Each is a named blank with code 3 | None; expect it on a new deal |
| ⚠️ 9 VERIFIED | Undecodable bytes handled | Script 393 | `cex2.py`, stray byte | One stray 0x92 in a UTF-8 page with literal non-breaking spaces turns the whole page into Windows-1252: all six fields lost, where 12/16 read them all. Fails closed. All 168 files are plain ASCII (second reader) | Fall back byte by byte, not page by page |
| ⚠️ 10 VERIFIED | An empty cell is refused | Script `parse()` | `cex2.py` E1 | A true zero printed as a dash gives a blank and code 3. Unchanged from 12/16; likely in a new deal's first months. `0.00` reads correctly | State it |
| ⚠️ 11 VERIFIED | `changed` lists "any later filing for a period already on file" | Script 688, 726 | `cex.py` F1, F2 | Not when the earlier row is INVALID and the figures match: a later filing, or another agent's, replaces it with code 0 and no line. No figure changes | Reword |
| ⚠️ 12 VERIFIED | One offline command | `run_acceptance.py` section 4 | First run from the export | It needs the repository root (`scripts/sec_contact.py`) and git history (`git show` of two commits). From an export of `AGENTS/OTTO` alone it crashes. I added that one file and pointed `GIT_DIR` at the repository | Say so in the usage line |

## Held

| # | Claim | Artifact | Command | Observed | Proposed change |
|---|---|---|---|---|---|
| ✅ 13 VERIFIED | Self-test 138 of 138; acceptance passes | `run_acceptance.py` | `python3 -I`, network off | 138 of 138; 114 PASS lines, 0 FAIL, ALL PASS, code 0. Output equals the saved one apart from Python's syntax warnings | None |
| ✅ 14 VERIFIED | Each guard off fails its test on all 19 fields | Section 3 | Same | 19 of 19 for each of: left number, following text, cut-off, direct cell. The 11 other switches also fail their tests | None |
| ✅ 15 VERIFIED | 646 planted prints: 133 read by 12/16, 0 by this version | Section 4 | Same | 133 of 646 and 469 of 646 reproduced. The 0 comes from the self-test, which uses the same forms | None |
| ✅ 16 VERIFIED | 400 of 400 planted signs listed; 0 of 1,686 real | `scan_negatives.py` | Run offline | Both reproduced; output identical to the saved one. See ❌ 6 for forms not planted | None |
| ✅ 17 VERIFIED | Same number both sides in 1,233 of 1,233 numbered prints | 168 exhibits | `ctx.py` | 1,290 prints by the old rule and 1,290 by the new, equal in every exhibit and field; less 57 Initial Purchase rows = 1,233 | None |
| ✅ 18 VERIFIED | No figure on file changed | `workbook/PANEL_10D.tsv` | `git rev-parse` of both blobs; `cex2.py` cell comparison | Same git blob 4d89f4b439 at both commits; 0 of 2,520 cells differ over 168 rows; 690 figures and 150 blanks by my count. A fresh read with the new version matches every metric cell | None |
| ✅ 19 VERIFIED | Ordinary reports still read | `main()` | `cex2.py` ORDINARY; `cex.py` D5, G | One real report per issuer as a new month: identical, code 0. All line numbers shifted by 7: identical. An ordinary Windows-1252 page: identical | None |
| ✅ 20 VERIFIED | Finding 4: a change on an INVALID row is listed | Script 716-726 | Section 5; `cex.py` F3, F4 | Change and loss together: listed, code 3. Three runs in sequence give codes 3, 3, 0 and end on the right figure | None |
| ✅ 21 VERIFIED | Finding 5: byte 0x96 | Script 393 | `cex.py` G | 0x96 and 0x97 are refused by name; 12/16 read both as positives | None |
| ✅ 22 VERIFIED | Wrong owner or a new issuer | `parse()`, `SPECS` | `cex.py` H1 to H4 | Each report read under another issuer's rules gives no figure. A new issuer with no following list stops with a crash, not a figure; with no formula branch it gives named blanks | None |

## C. Closed or open on input it does not recognise

| Guard changed | Direction |
|---|---|
| Line number before the label | CLOSED for a field printed once. **OPEN for the three fields printed twice** (❌ 3): the only loosening in the diff |
| Text after the figure (`NEXT`) | CLOSED, and tighter than 12/16 on every form tried, but OPEN to another field's following text (❌ 1) and to a numbered note (❌ 2) |
| Initial Purchase heading | Tighter than 12/16; open to a word before the heading (❌ 4) |
| `decode()` | CLOSED for bytes that are not UTF-8; control characters pass as before (❌ 5) |
| `merge()` listing | CLOSED: more is listed, nothing less |
| `scan_negatives.py` | Tighter than 12/16; still open to words not on its list (❌ 6) |

## Neighbour classes

Ordinary: ✅ 19, ⚠️ 8, ⚠️ 10. Overlap: ❌ 3, ⚠️ 7. Wrong owner: ❌ 1 (one field's following text on another), ✅ 22. Missing information: ❌ 3, ⚠️ 10. Repeated activity: ✅ 20, ⚠️ 11. Two processes writing at the same moment was not run: the write step is not in the diff.

## Not done

- No live SEC fetch or filing lookup; exhibits were not compared with the SEC's copies.
- No report from a deal outside the nine on the panel was available, so behaviour on a new deal is tested only with altered panel reports.
- `collection_period()` and `months_seasoned()` were not attacked: unchanged in the diff.
- The proposed changes were not built or tested.
- How likely each ❌ layout is: UNKNOWN.

**HOLDS WITH LIMITS.** Before running this on a new issuer's report: status OK with code 0 does not prove the figure is the right one. An added Total column (Santander) or a numbered note after the figure (Bridgecrest) can still give a wrong or unsigned figure silently, so check every figure against the exhibit by eye the first time, and give each field its own list of what may follow it.
