# CHECK: Timeshare foreclosure notices in La Gaceta by developer, 2022 to 2026 (thread N15)

**Checked:** 2026-12-16, about 10:17 to 10:55 EST, by an independent checker (Claude Code, Opus 5.5) for PROME. Read-only except this file. No web request was made. All work files are in `/tmp/claude-1000/s/840888924019/scratchpad/n15-check/` (not in the repo).
**Target:** `REPORT.md`, `timeshare_foreclosure_notices_monthly_by_developer.csv` and `scripts/` in this folder (uncommitted at check time).
**Inputs reused:** the reader's text extracts (`scratchpad/n15/txt`, 102 issues, 2022 to 2023) and the Disney report's extracts and PDFs (`scratchpad/dvc/lag/`, 2024 to 2026). Four issues were re-extracted with a different extractor (pdfminer, not pymupdf) for an independent count.

## 0. Privacy gate: CLEAN

Every file in the folder was inspected: REPORT.md (238 lines), the csv (3,420 rows), and all 12 files in `scripts/`. No hidden files.

| Check | Method | Result |
|---|---|---|
| csv | Listed the distinct values of every column | Only month, issue count, series, developer group (10 codes), stage (5), kind (4), integer count, 2 fixed unit labels, 3 fixed notes. No free text. CLEAN |
| Name-like word pairs, REPORT.md and scripts | Every run of 2 or 3 capitalised words, counted and reviewed | All are companies, resorts, places, the newspaper, the trustee law firm's business name, or sentence starts. No individual. CLEAN |
| Contract, file or account numbers | Patterns `NN-NNNNN(N)` and any run of 6+ digits | Only issue dates in MMDDYY form (`run.sh` line 14: 061424, 082826, 111326) and a filing file-name date (REPORT.md line 190: 20251231). CLEAN |
| Hard-coded examples, fixtures, comments | Read every script in full | Regexes hold resort and company names only. `fetch.py` client string is a generic browser name with no person or e-mail. No sample notice text, no test fixture. CLEAN |
| Quoted notice text | Read REPORT.md in full | Only template phrases (headings, "The default giving rise to ...") with no party named. CLEAN |

Note, not a problem: the trustee firm's name is built from surnames of its founders. It is a law firm's public business name, used in the notices as the trustee, not a private individual.

**The folder may be committed on privacy grounds.** The scripts write their identifying intermediates (text extracts, row files) only to the scratch path given as an argument (`run.sh` line 2 says so).

## 1. Verdict: **HOLDS WITH CORRECTIONS**

The counts are real. The csv rebuilds byte-for-byte from the scripts and the saved extracts. My independent count of four issues matches the parser on Disney's loan notices of sale exactly in three issues and within one in the fourth. The scope finding stands: one trustee firm, its client list, not the industry. **The dues finding is robust.** Disney's dues notices of sale beat the others' in every window I tried. **The loan finding is window-dependent.** The headline pair, +54% against −11%, is the widest gap of the 12 two-year windows I tried. Two things inflate it: a misclassification that counts association dues notices as loans, and a 2022 spike in the others' notices. **"Disney −5% in 2026" is one month**, and the report does not disclose a format change that touches only the comparison group.

## 2. Claims tested

| # | Claim | Where in REPORT.md | What I did | What I found | Grade |
|---|---|---|---|---|---|
| 1 | The csv is what the scripts produce | §1, `run.sh` | Re-ran `parse_all.py`, `aggregate.py` and `make_csv.py` on the saved extracts, then `cmp` | Identical, byte for byte. 70,855 distinct units | CONFIRMED |
| 2 | Disney classification (lienholder Palm Financial or a Disney resort; the Disney report's filter) | §1 Developer table; `parse_all.py` Part A | Own counter on pdfminer text (a different extractor) for 4 issues, raw records per issue (first prints and reprints), compared with the parser's raw records | **Disney loan notices of sale:** 8/8 (2022-06-10), 0/0 (2023-09-15), 7 against 6 (2024-06-14), 19/19 (2026-08-28). **All Disney trustee notices:** 22/22, 51/51, 38 against 37, 142 against 136. Of the gaps: notices the parser could not stage (1 in 2024-06-14; 3 in 2026-08-28) and 1 dropped for no file number (2026-08-28); the last 2 in 2026-08-28 are extractor differences. Loan/dues split inside Disney defaults differs by 2 to 4 per issue between extractors | CONFIRMED (small undercount, see #10) |
| 3 | Vistana group classification and bundled-row unit | §1 Part B; `devs.py` | Same 4 issues, Vistana group | Totals: 175/175 (2022-06-10, single-contract notices); 237 against 235 (2023-09-15); 534 against 531 (2024-06-14); 315 against 307 + 5 unmatched (2026-08-28). Per-segment reading of the 2026-08-28 bundles: the parser's loan/dues label matches the "default giving rise to" sentence in every bundle. My differences are rows near page breaks, which the two extractors assign to different ad blocks | CONFIRMED |
| 4 | Loan/dues type in single-contract notices (Part A) comes from the heading | §1 Type; `parse_all.py` line `kind = 'MORTGAGE' if p.startswith('MORT')` | Compared the heading with the body sentence "The default giving rise to ... is the failure to ..." for every Part A record, 255 issues | **The heading is wrong for a block of notices.** Notices whose body says "failure to pay assessments as set forth in the Claim(s) of Lien" are headed as mortgage. Raw records: associations 33 (2022), 293 (2023), 23 (2024), 15 (2025); Vistana group 142 (2023), 60 (2024), 24 (2025) notices of sale. The association "loan notices of sale" (18 in 2022, 178 in 2023) are mostly dues. An association does not make loans, and the report itself says "almost all dues" (line 34). Disney is barely affected (about 2 units) | **WRONG** (comparison group's loan base inflated) |
| 5 | Disney loan sale +54% (2022–23 to 2024–25) against all others −11% | Whole story ¶2; §2d | Recomputed from csv; then rebuilt with the type taken from the body sentence | csv: Disney 552 → 852 (+54.3%); others excl. Holiday Inn 5,595 → 4,989 (−10.8%). **Corrected type: others 5,354 → 4,930 (−7.9%)**; Disney +53.8% | Arithmetic CONFIRMED; others' figure **WRONG (−8%)**; comparison **TOO STRONG** (see §2a below) |
| 6 | +39% against +16%, 24 months to Nov 2026 against the 24 before | Whole story ¶2; §2d | Same | csv: 661 → 921 (+39.3%) against 4,742 → 5,488 (+15.7%). **Corrected: others 4,457 → 5,468 (+22.7%)** | Disney CONFIRMED; others **WRONG (+23%)** |
| 7 | Disney's share: loans 8.7% (2022) to 15.7% (2025); dues 5.7% (2022) to 19.5% (2026 to date) | Whole story ¶2; §2e; §4 item 1 | Recomputed Disney ÷ (Disney + all others) | 313/3,606 = 8.7%; 474/3,011 = 15.7%; 119/2,074 = 5.7%; 478/2,448 = 19.5%. Corrected type: 8.7%, 15.8%, 5.7%, 19.5%, and 2023 loans 10.0% (was 9.1%). Note the 2026 dues share rises partly because the others' dues fell (associations −48% Jan–Nov) | CONFIRMED |
| 8 | Jan–Nov 2026: Disney loan sale −5%, others +13% | Whole story ¶2; §2a; §4 item 3 | Recomputed; then dropped each block's largest month | 451 → 428 (−5.1%); others 2,461 → 2,790 (+13.4%). **Dropping each block's largest month: Disney +0.3%**, others +19.3%. Disney's largest month in the whole series is May 2025 (118), inside the base | Disney **TOO STRONG** (say flat); others CONFIRMED |
| 9 | Dues sale: Disney +137% against others +35%, then Disney +52% against others −14% | Whole story ¶2; §2d | Recomputed; window scan | 300 → 710 (+136.7%); others 4,877 → 6,562 (+34.5%); 563 → 855 (+51.9%); 6,211 → 5,346 (−13.9%). Corrected type: others +29% and −17% | Disney CONFIRMED; others' two figures are the extremes of a range (see §2a) |
| 10 | Units with stage not found are left out | §1; `aggregate.py` | Share of raw records with stage UNKNOWN, by developer and year | Disney 0.2% to 0.5% in 2022–2025, **1.4% in 2026** (56 raw records). Others 0.0% to 0.3%. A small downward bias on Disney 2026 only, a few units per series | Not disclosed; minor |
| 11 | Every timeshare trustee notice comes from one law firm; Marriott-brand, Hilton Grand Vacations / Diamond / Bluegreen, Westgate and Wyndham have none | Whole story ¶1; §1 checks; §5 item 1 | Scanned every ad block in 255 issues that mentions timeshare, vacation ownership or interval and does not contain the firm's name; counted headings; counted brand words | 20,987 such blocks, and all start with the same firm's headings ("NONJUDICIAL PROCEEDING TO FORECLOSE ...", "TRUSTEE'S NOTICE OF FORECLOSURE PROCEEDING") or page furniture. Those blocks are the firm's notices whose signature sits in another text block. No second trustee template. Brand words inside them: Marriott 4, Westgate 2, Wyndham 2. Across all text, 2022–2026: Marriott 23, Westgate 37, Wyndham 22 mentions in total. Caveat: the parser's own firm field found no firm name in 14,974 of 38,499 Part A and 26,129 of 85,549 Part B records, so "one firm" rests on template and client identity, not on a per-notice read | CONFIRMED within this paper (SEARCH-NOT-FOUND for other firms; INFERRED from template) |
| 12 | Holiday Inn Club absent 2024 to October 2026, back from November 2026 | Whole story ¶1; §4 table; §5 item 1 | csv, by month | Present June 2026 (25 loan default units), July 2026 (6), October 2026 (20 trustee + 6 court), then November (1,585 loan default units, CONFIRMED) | **WRONG** (back from June 2026, small until November) |
| 13 | The firm's rename appears in the same months for Disney, Vistana and Hyatt (March to May 2025; only the new name from July 2025) | §4 item 4 | Parser firm field by month and developer | New name first in March 2025 (Disney, Vistana) and April 2025 (Hyatt); only the new name from June 2025 for all three | CONFIRMED (June, not July, is the first month with only the new name) |
| 14 | Disney prints here in all 60 months; fewest 4, April 2023 | §4 table | csv | No zero month; minimum 4 in 2023-04 | CONFIRMED |
| 15 | Vistana court notices of sale 205 (2024) → 741 (2025); Disney's 2023 dues default 26 is a batching gap (waves 134 + 177 in Nov–Dec 2022, 287 in Feb 2024) | §2f; §2b note | csv | 205, 741; 134, 177, 287 | CONFIRMED |
| 16 | Parse residue: kind not classed 331 / 29 / 18 / 14; 193 unmatched; 31 Palm units set apart | §5 item 6 | csv | All as stated (11 outside filter + 10 bundled + 10 no file number = 31). The 10 bundled Disney rows are not all 2026: raw records also fall in late 2024 and early 2025 (line 55 says 2026) | CONFIRMED (date wording minor) |
| 17 | Missing issues and Friday count: 258 Fridays, 255 read, 3 not found | §1 | Counted extracts by month (`make_csv.py` output) and Fridays | 102 issues in 2022–23 blocks, 103 in each later 24-month block; April 2023 and November 2025 have 3 | CONFIRMED |

### 2a. Window sensitivity (csv as built; corrected type in brackets)

24-month block against the 24 before, notices of sale, by end month:

| End month | Disney loans | Others loans | Disney dues | Others dues |
|---|---|---|---|---|
| 2025-12 (report's calendar pair) | +54% | −11% [−8%] | +137% | +35% [+29%] |
| 2026-02 | +64% | +3% [+8%] | +215% | +14% [+8%] |
| 2026-05 | +49% | +19% [+27%] | +36% | +0% [−4%] |
| 2026-07 | +40% | +23% [+31%] | +27% | +6% [+1%] |
| **2026-09** | **+31%** | **+29% [+38%]** | +25% | +2% [−3%] |
| 2026-11 (report's second pair) | +39% | +16% [+23%] | +52% | −14% [−17%] |

Over all 12 end months (2025-12 to 2026-11): Disney loans +31% to +64%; others −11% to +29% (corrected −8% to +38%). Disney leads in all 12 windows as built, by 2 to 65 points, and in 11 of 12 corrected; corrected, the September 2026 window has Disney 7 points behind. Disney dues +25% to +215%; others −17% to +35%; Disney leads in all 12, by at least 21 points (July 2026 end, +27% against +6%).

Other cuts (csv as built): 2023 against 2025, loans: Disney +98%, others +10% [+21%]. 2022 against 2025: +51% against −23%. 2024 against 2025: +25% against +4%. Inside the bundled era only (April 2023–Nov 2024 against April 2025–Nov 2026): loans +33% against +7% [+11%]; dues +92% against −30%. Dropping each developer's largest month in each block does not change any two-year sign. It changes Disney's Jan–Nov 2026 loan figure from −5% to +0.3%.

**What survives:** Disney's dues notices of sale outgrow the others' in every window. Disney's loan notices of sale outgrow the others' in most windows, by an amount that ranges from nothing to 65 points. Neither of the report's two loan pairs is representative of that range. **What does not survive:** "others fell 11%", which needs the first half of 2022 in the base, and "Disney fell 5% in 2026", which is one month.

## 3. Counterexamples (declared before running; results)

| # | Counterexample | Test | Result |
|---|---|---|---|
| A | A change in how notices are printed changes counts with no change in foreclosures | Raw records by quarter, developer and format | **Found, and not disclosed in the report.** Every comparison lender printed single-contract notices through 2022 (2022-06-10 has zero "OBLIGOR" rows). From January to March 2023 they switched to bundled lists. Vistana group raw records: single 5,940 / 4,559 / 5,351 / 2,484 in 2022 Q1–Q4; then single 402 + bundled 1,587 in 2023 Q1. Disney never switched. Dedup ratios are similar in both formats (below), so the switch does not visibly double-count. But the report's 2022–23 base straddles it, and only for the others. Windows wholly after the switch keep the gap (§2a) |
| B | The 2022 baseline is distorted by the pandemic-era pause | Half-year series | **The 2022 distortion is in the others, not Disney.** Others' loan notices of sale: 2,274 in the first half of 2022, 1,019 in the second. Disney: 116 and 197. A release of backlog in early 2022 is a candidate, not established. This high early-2022 base makes the others' 2022–23 to 2024–25 change negative. With 2023 as the base, the others' loans rise (+10%, corrected +21%) |
| C | Reprinted notices are de-duplicated differently across developers or years | Raw-to-distinct ratio by developer, format, stage, type and year | 1.6 to 2.1 almost everywhere, for Disney (1.64 to 2.07) and the others alike. Outliers: Hyatt bundled loan defaults 2024 2.37; association bundled dues defaults 2022 1.24 and 2026 1.50. No systematic Disney-vs-others or format difference. Passes |
| D | Disney counts track the number of issues published (3 missing issues) | Issues read per block; per-month means | Two-year blocks have 102, 103, 103 and 103 issues, and Jan–Nov 2025 and 2026 have 47 and 48. A missing week loses no notice, because each runs two weeks running, so it only moves notices within or across a month boundary. Passes for blocks. Unexplained observation: Disney's monthly loan notices of sale average 45.7 in five-issue months against 24.5 in four-issue months (others 237 against 221). This probably reflects batch timing, and it makes any one-month or one-year Disney figure fragile |
| E | Loan/dues type is mis-set where heading and body disagree | Heading against body sentence, all Part A records | **Found** (claim #4). It inflates the others' loan base mainly in 2023 |
| F | Disney's rise is notices moved into this paper (from another paper or from court), not more foreclosures | (i) Share of Disney sale notices whose file had a default notice printed earlier in this paper. (ii) Disney court notices alongside trustee notices. (iii) The trustee's file numbers | (i) 84% (2022, edge year), 94% (2023), 94% (2024), 99% (2025), 99% (2026). Cases arriving mid-process from elsewhere would lower this, and it rose. (ii) Disney court notices of sale rose with trustee notices in 2025 (32 → 162), so this is not a move from court to trustee within this paper. (iii) File numbers are one firm-wide sequence, with Disney and Vistana numbers interleaved within each year. Disney files printed here per opening year: 1,325 (2022), 1,376 (2023), 1,553 (2024), 1,968 (2025). Against the highest file number seen for that year (about 38,000, 31,000, 27,000 and 29,000), that is about 3.5%, 4.4%, 5.7% and 6.7%. This is a crude proxy (the firm also works other counties and other matters), INFERRED. **Result:** no sign of mid-process migration. A whole-case move into this paper (both stages together) is not excluded. Only the firm's notices in other Orange County papers, or the trustee's own counts, would exclude it |

## 4. Citation sample (operator standard: value, period, basis, source with location, class, retrieval date)

| # | Figure | Line | Missing part(s) |
|---|---|---|---|
| 1 | 255 weekly issues | 9 | Class (it is a count of files, DERIVED) |
| 2 | Disney loan sale +54%, others −11% | 11 | Source location (no pointer to §2d in the whole story), class (DERIVED, `tables.py`), retrieval date |
| 3 | +39% against +16% | 11 | Same as #2 |
| 4 | Hyatt +172%; Vistana +12% | 11 | Same as #2 |
| 5 | Jan–Nov 2026 −5% against +13% | 11 | Same as #2 |
| 6 | Dues +137% against +35% | 11 | Same as #2 |
| 7 | Share 5.7% to 19.5% | 11, 198 | Same as #2. Basis given at §2e (line 167) only |
| 8 | All §2 table cells | 60 | Block source line is complete for counts (PRIMARY, issues, dates, script). Percent-change columns and shares are DERIVED but labelled PRIMARY |
| 9 | MVW 10-K affiliation quote | 32 | Location (no page or section; the 10-K was not opened); the value rests on a search-engine summary (SECONDARY, labelled) |
| 10 | "248 of 279 sampled ad blocks" | 33 | Period (which issues), source location (no saved script), class |
| 11 | 74 of 17,661 and 304 of 68,270 rows (0.4%) | 48 | Source location (code "in the transcript, not saved"), so not reproducible from the folder |
| 12 | Firm rename months | 201 | Values (no counts given), source location (no saved script); the month is also slightly off (#13 above) |
| 13 | Disney $0.7 billion club receivables | 188 | Complete (predecessor lines 164–166, PRIMARY, read 2026-12-15; pointer verified) |
| 14 | MVW $3,108 million, $198 million 90+ days (6.4%) | 189 | Complete (predecessor line 154, verified; 198/3,108 = 6.4%) |
| 15 | Median loan age at sale 5.2 years | 210 | Source location (predecessor line 141, not cited) and retrieval date |
| 16 | Holiday Inn Club 1,585 loan defaults, November 2026 | 212 | Source (csv implied, not named), class |

## 5. What PROME should correct before quoting this (most consequential first)

1. **Do not quote "+54% against −11%" as the loan finding.** Quote the range: over 12 two-year windows ending December 2025 to November 2026, Disney's loan notices of sale rose 31% to 64%, and the other clients' rose −11% to +29% (−8% to +38% once the type error is fixed). As built Disney led in all 12, by 2 to 65 points; corrected it led in 11 and trailed by 7 points in the window ending September 2026. "Disney's loan rise is larger than the comparison group's" is TOO STRONG. Say "usually larger, by an amount that depends on the window".
2. **Fix the type error in `parse_all.py` Part A** (take loan/dues from the "default giving rise to" sentence, not the heading), and rebuild. Corrected others: −8% (not −11%) and +23% (not +16%). Association "loan" notices of sale (178 in 2023) are mostly dues.
3. **Disclose the format switch.** All comparison lenders moved from single-contract notices to bundled lists in January to March 2023. Disney did not. The 2022–23 base straddles the switch, and the others' first half of 2022 is unusually high (2,274 loan notices of sale against 1,019 in the second half). After the switch the loan gap is smaller but present: +33% against +7% (+11% corrected).
4. **"Disney fell 5% in January–November 2026" should be "flat".** Without the single largest month in each period it is +0.3%. The others' +13% holds.
5. **The dues finding can be stated more firmly than the loan finding,** and it should be quoted as such. Disney led in every window, by at least 21 points (Disney +25% to +215%; others −17% to +35%). The others' "+35% then −14%" are the two extremes of that range.
6. **Holiday Inn Club** is back in the paper from June 2026 (51 trustee units June to October), not only from November.
7. **"One firm" stays, worded as inferred.** No second trustee template appears in 255 issues, and the other brands are absent. The per-notice firm field found the name in only about two-thirds of records, so the claim rests on template and client identity. The generalisation limit stands as the report states it: this is one firm's client list in one paper. The test in §3 F argues against Disney cases migrating into this paper mid-process, but cannot exclude whole cases being moved in.
8. **Small undercount of Disney in 2026:** 1.4% of raw Disney records in 2026 could not be staged and are left out, against 0.2% to 0.5% in earlier years. Disclose; it does not change a sign.
9. **Citations:** add §2 pointers to the whole-story figures, label percentage changes and shares DERIVED (`tables.py`), and save the session-only computations (Hyatt keyword sample, missed-row count, rename counts) as scripts or drop the figures.
10. Process (disclosed by the reader, §5 item 10): two placeholder files were deleted with `rm` against root rule #11. No data loss.

## 6. Site stops

None. This check made no web request. All work used files already downloaded by the reader and the Disney report's session.

## Residue (not checked)

- Court-notice classification (Part C) was not independently re-counted; only its totals were reproduced.
- Hyatt-to-Marriott Vacations Worldwide affiliation and the Vistana 10-K wording were not verified (no filing site contacted).
- Whether the firm prints Disney or other clients' notices in other Orange County papers was not checked; this is the test that would settle §3 F.
- Kind splits for Disney default notices differ by 2 to 4 per issue between extractors. Which extractor is right was not resolved; it does not touch the notices-of-sale headlines.
