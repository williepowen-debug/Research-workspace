# 4C — Who holds QQQ: 13F filings, periods 2026-06-30 and 2026-09-30 (SET 4, topic 5)

**Status:** RULES ONLY. Committed before any table; the commit is the timing receipt.

## Limits (these stay on the face of every result)
- **Quarterly and late:** a 13F shows holdings on the quarter's last day and is filed up to 45 days later. The newest period is 2026-09-30.
- **Only managers over the SEC threshold file.** Individuals and most small holders are missing.
- **Long positions and listed options only, never shorts.** An option line counts the UNDERLYING shares, and does not say whether the filer bought or wrote it.
- **A dealer's line is inventory, not a view** (market makers, bank broker-dealers, prime-brokerage and swap-hedge books).
- **Reported longs can exceed shares outstanding:** lent shares are counted by both the lender and the buyer of the borrowed share, and one position can appear in a parent's and a subsidiary's filing. KREW found 2.06x for KRE (`AGENTS/KREW/collection/holders/README.md`).

## Rule
- **Security:** Invesco QQQ Trust, Series 1, CUSIP 46090E103. Source: SEC EDGAR only, with the declared contact string (`SEC_CONTACT` in `FORGE/tools/market-data/.env`: compliance with SEC's stated access policy, not evasion). Rate at or under SEC's 10 requests a second. A refusal is a stop, named.
- **Method, first choice:** SEC's structured Form 13F data sets (the quarterly bulk files), filtered to CUSIP 46090E103, if a published set covers the filing window. Otherwise KREW's method (full-text search for the CUSIP, then each filing's information table), read from KREW's README and scripts and never edited.
- **Filer = one CIK; one period = its report date.** Amendments: a restatement replaces the original; a new-holdings amendment adds to it; counts of each are printed.
- **Outputs:** (1) the twenty largest common-share holders at 2026-09-30, with shares, % of shares outstanding, shares at 2026-06-30 and the change; the same twenty's total; (2) the June quarter's own top twenty's total; (3) the sum of all reported common shares against shares outstanding, per period; (4) filers reporting PUT and CALL lines, count and underlying shares, with the largest of each; (5) each top-twenty filer typed as DEALER/MARKET MAKER, ASSET MANAGER, or OTHER by its name only, said to be a name-based reading.
- **Shares outstanding:** the fund's own published figure for each date (Invesco), with its source and date; if none can be read, the substitute is named.
- **Storage:** commit the pull script, the build script and the derived tables. Raw filings are NOT committed; the README says where the raw copy sits and its size.
- **Reading:** descriptive only. No ownership "trend" claim is made from two quarters.

## RESULTS

Built 2026-12-03 by a QUBE-spawned agent under the rule above (commit f3c143ce2f, before any data). Source: SEC EDGAR only. Every figure below is printed by `build.py` (transcript: `build_run.txt`) unless it says otherwise. Result type: **reproduced from filed documents**; the filings are filer-reported and unaudited.

**Run times (from `date`, Eastern):** EDGAR reads 2026-12-03 09:32:00 to 09:49:49 (each read's time is in the raw folder's `MANIFEST.tsv`); `build.py` 09:50:49 to 09:51:10.

### Sources and method

| Period | Route | Source | Dated |
|---|---|---|---|
| 2026-06-30, filings dated 2026-06-01 to 2026-08-31 | **SEC Form 13F data set** (rule's first choice) | `01jun2026-31aug2026_form13f.zip`, linked from sec.gov/data-research/sec-markets-data/form-13f-data-sets | read 2026-12-03 09:32 |
| 2026-06-30, filings dated 2026-09-01 or later (85 filings) | KREW's method | EDGAR full-text search for `"46090E103"` (forms 13F-HR), then each filing's information table | read 2026-12-03 |
| 2026-09-30, all filings | KREW's method | same | read 2026-12-03 |

- **Why two routes:** on 2026-12-03 the newest published data set covered filings to 2026-08-31 (`pull.py datasets` printed "a set covering filings 2026-09-01..2026-11-30 published: False"). So the data set covers the June quarter and nothing of the September quarter.
- **Search window:** 2026-07-01 to 2026-12-03, split by date until each slice held 400 hits or fewer (paging fails past 500, as KREW found). The busiest single day was 2026-11-16 with 439 hits, under that limit. Hits were grouped by each filing's own `period_ending`.
- **Requests:** the raw folder's `MANIFEST.tsv` has 4,593 rows (status 200: 4,562; HTTP 500 from full-text search: 31, each retried; every page ended with an HTTP 200 copy). Not in the manifest: 13 requests before `pull.py` existed (1 read of the data-set page, 11 full-text-search probes to size the job, 1 read of the fund's EDGAR filing list), counted from this session's command log. Rate: at most 6 requests a second, all threads together.
- **Refusals: none.** No HTTP 403, 429 or challenge page from any SEC endpoint (`BLOCKED.tsv` was never created). Invesco's site was not contacted (see shares outstanding).
- **Completeness check of the search route.** For 2026-06-30 filings dated to 2026-08-31, both routes exist: data-set filings with a QQQ line 4,177; search hits 4,177; in both 4,177; missed by the search 0; found only by the search 0. This is a direct test of the method used for 2026-09-30, on the prior quarter.
- **CUSIP check:** 13,188 QQQ-CUSIP lines across both periods; the most common issuer and title pair was "INVESCO QQQ TR / UNIT SER 1" (10,341). Nine lines carry another security's name on the QQQ CUSIP (for example "iShares China Large-Cap ETF", "SELECT SECTOR SPDR TR"); the CUSIP was taken as decisive, per the rule. Counted common shares on those lines: 35,452 at 2026-09-30 and 20,214 at 2026-06-30, too small to move any figure below.

### Shares outstanding: a SUBSTITUTE, not Invesco's figure

Invesco's own share count for these dates was not read. Invesco's fund-data endpoint refused automated access on 2026-12-02 (HTTP 406, recorded in `collection/DATA_MAP.md`) and was not tried again; its site gives a current figure only, not one for 6/30 or 9/30. The fund's EDGAR filing list (read 2026-12-03 09:37) holds no annual report for the year to 2026-09-30 yet (latest periodic report: N-CSRS for 2026-03-31). **Substitute used:** N-PORT-P net assets on the period date (the fund's own filing, `collection/2026-12-02_A4_flows/net_assets_nport.csv`) divided by QQQ's market close that day (`collection/prices/QQQ.csv`, vendor), with the close standing in for NAV per share.

| Date | N-PORT net assets | Close | Shares (substitute) |
|---|---|---|---|
| 2026-09-30 | $498,945,995,904.00 (filed 2026-11-30) | 739.77 | 674,460,958 |
| 2026-06-30 | $490,103,179,941.66 (filed 2026-08-28) | 736.40 | 665,539,331 |

### Filings, originals, amendments

| Period | Filings | Originals | Amendments | Distinct filers (CIK) | With common shares | With PUT | With CALL | With PUT or CALL |
|---|---|---|---|---|---|---|---|---|
| 2026-09-30 | 4,230 | 4,172 | 58 (53 restatements, 5 new-holdings) | 4,171 | 4,046 | 246 | 137 | 281 |
| 2026-06-30 | 4,262 (data set 4,177; search 85) | 4,163 | 99 (88 restatements, 11 new-holdings) | 4,167 | 4,045 | 260 | 114 | 278 |

Lines not counted: at 2026-09-30, 76 superseded by a restatement, 19 PRN, and 3 from earlier originals of 4 filers that filed two or more originals (the later original counts; this removed 92,229 common shares); at 2026-06-30, 216 superseded by a restatement and 20 PRN. Value-unit flag (`VALUE_LOOKS_THOUSANDS`, value apparently in thousands): 129 filers at 9/30, 139 at 6/30. Shares, the only figure used for ranking, are left as filed.

### Sum of all reported common shares against shares outstanding

| Period | Reported common shares, all filers | Shares outstanding (substitute) | Ratio |
|---|---|---|---|
| 2026-09-30 | 249,838,929 | 674,460,958 | 0.3704 |
| 2026-06-30 | 246,313,010 | 665,539,331 | 0.3701 |

Unlike KRE (2.06 times), QQQ's reported 13F longs come to about 37% of its shares. Most QQQ shares sit with holders who do not file a 13F (individuals, small advisers, foreign holders who trade through others), and double counting from share lending is small beside a fund this size.

### Twenty largest common-share holders, 2026-09-30

Full table: `TOP20.tsv`. Percentages are of the substitute share count. **Type is read from the filer's name only** (`build.py` TYPE_RULES, written before the table was read): a name-based reading, not a verified business line.

| # | Filer | Shares 9/30 | % of outstanding | Shares 6/30 | Change | Type (by name) |
|---|---|---|---|---|---|---|
| 1 | Morgan Stanley | 21,828,160 | 3.24 | 21,150,784 | +677,376 (+3.2%) | DEALER/MARKET MAKER |
| 2 | Bank of America Corp | 16,716,397 | 2.48 | 16,936,698 | −220,301 (−1.3%) | DEALER/MARKET MAKER |
| 3 | LPL Financial LLC | 10,626,150 | 1.58 | 10,606,761 | +19,389 (+0.2%) | ASSET MANAGER |
| 4 | Goldman Sachs Group | 9,702,241 | 1.44 | 6,412,861 | +3,289,380 (+51.3%) | DEALER/MARKET MAKER |
| 5 | Susquehanna International Group | 8,686,058 | 1.29 | 5,825,227 | +2,860,831 (+49.1%) | DEALER/MARKET MAKER |
| 6 | Wells Fargo & Company | 7,237,896 | 1.07 | 7,242,173 | −4,277 (−0.1%) | DEALER/MARKET MAKER |
| 7 | UBS Group AG | 6,180,400 | 0.92 | 5,688,712 | +491,688 (+8.6%) | DEALER/MARKET MAKER |
| 8 | Alkeon Capital Management | 5,408,257 | 0.80 | 1,608,257 | +3,800,000 (+236.3%) | ASSET MANAGER |
| 9 | Raymond James Financial | 4,345,222 | 0.64 | 4,219,030 | +126,192 (+3.0%) | ASSET MANAGER |
| 10 | Royal Bank of Canada | 4,096,452 | 0.61 | 4,259,282 | −162,830 (−3.8%) | DEALER/MARKET MAKER |
| 11 | Ameriprise Financial | 3,709,999 | 0.55 | 3,865,407 | −155,408 (−4.0%) | ASSET MANAGER |
| 12 | Citigroup | 3,585,000 | 0.53 | 3,023,282 | +561,718 (+18.6%) | DEALER/MARKET MAKER |
| 13 | Northwestern Mutual Wealth Management | 3,144,117 | 0.47 | 3,173,768 | −29,651 (−0.9%) | ASSET MANAGER |
| 14 | Envestnet Asset Management | 2,963,383 | 0.44 | 3,038,610 | −75,227 (−2.5%) | ASSET MANAGER |
| 15 | Rokos Capital Management | 2,897,997 | 0.43 | 5,719,724 | −2,821,727 (−49.3%) | ASSET MANAGER |
| 16 | PNC Financial Services Group | 2,832,813 | 0.42 | 2,886,618 | −53,805 (−1.9%) | OTHER |
| 17 | Cetera Investment Advisers | 2,304,895 | 0.34 | 2,264,534 | +40,361 (+1.8%) | ASSET MANAGER |
| 18 | JPMorgan Chase | 2,268,112 | 0.34 | 2,912,061 | −643,949 (−22.1%) | DEALER/MARKET MAKER |
| 19 | Osaic Holdings | 1,949,425 | 0.29 | 2,022,603 | −73,178 (−3.6%) | OTHER |
| 20 | Analyst IMS Investment Management Services | 1,940,278 | 0.29 | 1,787,559 | +152,719 (+8.5%) | ASSET MANAGER |
| | **Top 20 total** | **122,423,252** | **18.15** | **114,643,951** (same 20 filers) | **+7,779,301 (+6.8%)** | |

By name-based type, the top 20 split as: DEALER/MARKET MAKER 9 filers, 80,300,716 shares; ASSET MANAGER 9 filers, 37,340,298 shares; OTHER 2 filers, 4,782,238 shares. **Caveat on the typing:** several names typed ASSET MANAGER by keyword (LPL Financial, Raymond James, Ameriprise, Cetera, Envestnet) and both OTHER names (PNC, Osaic) are wealth and brokerage platforms whose lines are mostly their clients' advisory accounts. The name rule cannot see that; it is a reading of names only.

**The June quarter's own top 20** held 118,617,252 shares, 17.82% of that date's 665,539,331 (largest five: Morgan Stanley 21,150,784; Bank of America 16,936,698; LPL Financial 10,606,761; Wells Fargo 7,242,173; Goldman Sachs 6,412,861).

### Options (full table: `OPTIONS.tsv`; underlying shares, not contracts)

| Period | Filers with PUT or CALL | Put underlying shares | Call underlying shares |
|---|---|---|---|
| 2026-09-30 | 281 (246 put, 137 call) | 415,934,601 (0.617 times shares outstanding) | 278,747,223 (0.413 times) |
| 2026-06-30 | 278 (260 put, 114 call) | 335,325,235 (0.504 times) | 231,614,568 (0.348 times) |

| Period | Five largest PUT lines | Five largest CALL lines |
|---|---|---|
| 2026-09-30 | Susquehanna 61,485,000; Jane Street 59,855,600; Citadel Advisors 39,135,400; Barclays 29,874,500; Alkeon Capital Management 27,137,000 | Susquehanna 62,934,400; Jane Street 46,078,200; Citadel Advisors 26,537,900; Goldman Sachs 23,877,600; Barclays 16,956,500 |
| 2026-06-30 | Jane Street 49,238,200; Susquehanna 49,115,100; Citadel Advisors 36,059,900; Barclays 23,478,500; Alkeon Capital Management 22,880,000 | Susquehanna 55,463,200; Jane Street 38,838,400; Citadel Advisors 31,899,300; Barclays 14,271,100; UBS Group 9,693,688 |

A put or call line does not say whether the filer bought or wrote the options. The largest lines belong to market makers (Susquehanna, Jane Street) and a firm whose filing can include a market-making arm (Citadel), whose option books are inventory and hedges. Value columns on option lines are not comparable across filers.

### What this can and cannot say

In plain words: about 4,000 institutions reported holding QQQ at each quarter-end, and together they reported about 250 million shares, roughly 37% of the fund's roughly 674 million shares (that share count is an estimate from the fund's net assets and the closing price, not Invesco's own figure). The largest reported holders are dealer banks and the big brokerage and wealth platforms (Morgan Stanley, Bank of America, LPL, Goldman Sachs, Wells Fargo, UBS, Raymond James, Ameriprise). Most of their lines are client accounts, prime-brokerage books and market-making inventory, not a house view on QQQ. The twenty largest together reported 18.15% of the shares, so no single holder or small group dominates the reported list. Among names that look like discretionary managers, Alkeon Capital Management added 3,800,000 shares and also reported the fifth-largest put line (27,137,000 underlying), and Rokos Capital Management roughly halved its line (−2,821,727). The filings do not say why, or whether the puts hedge the shares. The options lines are dominated by market makers and cannot be read as bets in either direction. **What it cannot say:** anything about the roughly 63% of shares held outside 13F filers, anything between the two quarter-ends, any short position, or a trend: two quarters are two points, and the rule makes no ownership trend claim from them. The newest data is 2026-09-30; the filings for 2026-12-31 are due by mid-February 2027.

### Deviations from the rule and from KREW's method

1. **Two routes for 2026-06-30.** The data set covers filings to 2026-08-31; the 85 later filings for that period (late filers and amendments) came from the search route. Both routes feed the same amendment logic per CIK.
2. **Restatements without a QQQ line (data-set route only).** In the data set every filing of the period is visible, so a restatement that drops QQQ would still replace the filer's earlier QQQ lines. None occurred at 2026-06-30. The search route cannot see such a restatement (the limit KREW recorded).
3. **Repeated originals.** A filer with two or more original 13F-HR filings for one period: the latest counts, the earlier are marked superseded (KREW summed them). At 2026-09-30, 4 filers, 92,229 common shares removed; none at 2026-06-30.
4. **Raw storage.** Information tables are kept whole and gzipped (KREW cut tables over 1.5 MB to excerpts). Raw files are not in the repository.
5. **Shares outstanding** is the substitute above, not Invesco's figure.

### Files and rebuild

| File | What |
|---|---|
| `pull.py` | EDGAR pulls; subcommands `datasets`, `search`, `retry`, `estimate`, `tables`, `amendments`. User-Agent from `scripts/sec_contact.py` only |
| `build.py` | builds every table from the raw folder and two repository files, no network; prints every figure above |
| `build_run.txt` | the printed output of the run quoted here |
| `TOP20.tsv` | twenty largest common-share holders at 2026-09-30, with 2026-06-30 shares, change and name-based type |
| `OPTIONS.tsv` | every filer with a PUT or CALL line, both periods |
| `HOLDERS_2026Q3.tsv`, `HOLDERS_2026Q2.tsv` | one row per QQQ information-table line: filer, CIK, accession, filing date, form, amendment type, route, kind, shares, value, in_count and reason |

**Raw copy (not committed):** `/tmp/claude-1000/s/595923372169/scratchpad/qqq_13f_raw/`, 200,915,271 bytes on disk (`du -sb`, 2026-12-03 09:51): the data-set zip (100,719,015 bytes), 4,315 gzipped information tables, 92 amendment cover pages, the search pages, and `MANIFEST.tsv` with each read's URL, status, time and the sha256 of the uncompressed bytes. That folder is a session scratchpad and can be cleared by a reboot: a rebuild needs `pull.py` run again first. Rebuild from the repository root: `.venv/bin/python -I AGENTS/QUBE/collection/holders/build.py` (set `QUBE_13F_RAW` to use another raw folder).

**QUBE's check at commit (2026-12-03 09:53 ET).** Rules section unchanged (additions only). The shares-outstanding substitute here (N-PORT net assets / market close: 674,460,958 at 9/30, 665,539,331 at 6/30) agrees within 0.02% with 4D's derivation from Invesco's own NAV (674,600,000 and 665,500,000; `../liquidity/out/shares_outstanding_points.csv`). Invesco's NAV and fund-data endpoints answered 200 on 2026-12-03 (4D); the 406 noted above was the 12/02 holdings endpoint. The NAV-based counts are round, as creation units imply, and are the better denominator; no ratio here moves at the shown precision (0.370 either way). Raw filings are NOT in the repository: `/tmp/claude-1000/s/595923372169/scratchpad/qqq_13f_raw/` (about 201 MB, scratchpad; a reboot can clear it, then `pull.py` rebuilds it).
