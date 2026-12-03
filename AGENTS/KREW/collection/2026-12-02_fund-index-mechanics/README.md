# KRE fund and index mechanics, as sourced facts (A4)

**Written 2026-12-02 by KREW** (tranche A, PROME's packet `inbox/2026-12-02_from-PROME_data-buildout-assignment.md`, Will's word 21:18 ET). Hashes in `MANIFEST.tsv`. Re-fetch: `build.sh <new folder>`.

| Fact | Value | Source, date | Basis |
|---|---|---|---|
| Index | S&P Regional Banks Select Industry Index (total return ticker SPSIRBKT); the Regional Banks sub-industry of the S&P Total Market Index | fund page read 2026-12-02; factsheet as of 9/30/2026 | issuer, primary |
| **Index change in the fund's history** | KRE tracked the **KBW Regional Banking Index from inception to 10/24/2011**, the S&P index after. Any KRE history before 10/24/2011 is a different index's basket | factsheet as of 9/30/2026 ("Index Change") | issuer, primary |
| Weighting | Modified equal weight: equal at each quarterly rebalance, capped by liquidity and size; weights drift with price between rebalances | prospectus (485BPOS filed 2026-10-26); REGINALD's 10/12 methodology record (May 2025 PDF) | primary + secondary agree |
| **Rebalance** | Rebalances and reconstitutes quarterly **on the third Friday of the quarter-end month**; a secondary reweighting on the **third-to-last business day** of that month. Membership reference date: the close of the last trading day of the prior month | prospectus, KRE section | primary |
| → December 2026 | **Fri 12/18/2026** (third Friday; VERIFIED from the rule) and secondary reweighting **Tue 12/29/2026** (third-to-last business day, Christmas Fri 12/25 a holiday); membership reference date 11/30/2026. Which names change: UNKNOWN until S&P announces | rule applied to the calendar by KREW | derived from primary |
| Membership rules | US companies; float-adjusted market cap and liquidity screens (new: about $500M+ with a liquidity ratio of 90%+, or $400M+ with 150%+; existing removed under $300M or a ratio under 50%); at least 22 stocks | prospectus | primary |
| Index count | 159 stocks as of 7/31/2026 (prospectus); fund held 169 lines (167 banks plus 2 cash lines) on 12/01 per State Street (corrected 2026-12-02 21:4x ET; first written as 167 lines, 165 banks). The two counts are at different dates and not reconciled here | prospectus; `../2026-12-02_holdings/` | primary, open question |
| Expense ratio | 0.35% gross and total (management fee 0.35%, other 0.00%) | prospectus 10/26/2026; fund page | primary, two agree |
| Portfolio turnover | 43% of average value, most recent fiscal year | prospectus | primary |
| Creations and redemptions | In kind, in Creation Units; the prospectus says the unit size "may change" and gives no number in the text read | prospectus | primary |
| Creation unit size | **50,000 shares, inferred**: every nonzero daily change in State Street's official share count since 10/24/2011 (3,565 changes) is a multiple of 50,000 | `../refresh_2026-12-02/source/kre_navhist.xlsx` | interpretive |
| Distributions | Quarterly. Recent ex-dates are the Monday after the third Friday of March, June, September and December: 12/22/2025 ($0.418), 3/23/2026 ($0.364), 6/22/2026 ($0.417), 9/21/2026 ($0.412). Next expected **Mon 12/21/2026**, not announced | Yahoo dividends read 2026-12-02 (80 rows since 2006); fund page "Distribution Frequency Quarterly" | one vendor for dates and amounts; pattern inferred |
| Listing | NYSE Arca, 6/19/2006; CUSIP 78464A698 | fund page | issuer |
| Fund statistics (12/01) | NAV $68.88; 56.60M shares; assets $3,898.65M; 167 holdings; P/E 11.63, FY1 10.98; P/B (fund page) | fund page | issuer |

## Sources and what failed

- **S&P methodology PDF** (`spglobal.com/spdji/.../methodology-sp-select-industry-indices.pdf`): **403 to automated access, 2026-12-02 21:23 ET.** Stopped; not retried. The rebalance rule above comes from the fund's own SEC prospectus instead.
- **State Street distribution schedule PDF** (linked from the fund page): 404 (moved), not a block.
- **Prospectus:** SEC EDGAR, SPDR Series Trust 485BPOS filed 2026-10-26, `https://www.sec.gov/Archives/edgar/data/1064642/000119312526432200/d147434d485bpos.htm`, sha256 `e6c2670f9a75439e39430d74b018a934d496c95fadbd939063e184c612f44ed7`, 22,978,129 B. The whole filing covers 100+ funds and is not kept (size); the KRE section is saved as text in `source/485bpos_2026-10-26_KRE_section.txt`.

**What this does not show:** the names joining or leaving on 12/18 (S&P's announcement, early December); the size of the rebalance trade; any bank's condition. An ex-date price drop is not a return.
