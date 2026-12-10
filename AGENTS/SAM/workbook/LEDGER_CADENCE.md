# SAM ledger cadence declaration

**Table refreshed 2026-12-10 10:5x ET (SAM, from KURA Run 20: each value derived from the ledger's own last rows; 20 root workbook TSVs, OIL_IN_YEN.tsv added). Original source audit: September 14 ET / September 15 JST, 2026; its 19-ledger table is in Git history. Owner: SAM.**  All root workbook TSVs were inspected on September 14 for schema and source cadence. [Machine-readable inventory](../research/outputs/2026-09-14_stale-sweep/ledger-inventory.tsv) contains row counts, vintage and next check for every ledger. Frozen/archive rows are deliberately historical.

| Ledger | Class | Latest observation | Next check |
|---|---|---|---|
| `BIS_GLI.tsv` | LIVE quarterly | 2026-Q2 (pulled 2026-11-25; ¥70.01T total) | 2026-Q3 BIS release, about late February / March 2027 (INFERRED, not checked) |
| `BOJ_MEETING_OIS.tsv` | LIVE reviewed image | 2026-12-10 15:15 JST (valid_until 2026-12-18) | Next reviewed chart; STATUS sets a four-day age limit (~12/14); expiry at the 12/18 decision |
| `BOJ_OIS.tsv` | FROZEN 2026-09-08 | 2026-09-03 historical | None |
| `CFTC_JPY.tsv` | LIVE weekly | 2026-12-01 positions (net +90,615) | Fri 2026-12-11 release, 12/8 positions |
| `CPI.tsv` | LIVE monthly | National 2026-10 (pulled 11/25) / Tokyo 2026-11 (pulled 11/29), 2025 base | National November 2026-12-18; Tokyo December 2026-12-25 |
| `FLOW.tsv` | FROZEN 2026-08-17 | Historical | None |
| `FLOW_ARCHIVE.tsv` | ARCHIVE | Historical | None |
| `FXY_OPTIONS.tsv` | LIVE snapshot | 2026-12-10 | Next boot snapshot |
| `GPIF_FLOWS.tsv` | LIVE quarterly | FY2026 Q2, 2026-09-30; released 2026-11-06 | FY2026 Q3, about early February 2027 (INFERRED from the 8/07 and 11/06 releases) |
| `JGB_AUCTIONS.tsv` | LIVE per auction | 2026-12-10 5Y (#190) | 2026-12-17 20Y (MPM day 1) |
| `JGB_YIELDS.tsv` | LIVE daily | 2026-12-09 | Next MOF business-day release |
| `KB.tsv` | LIVE event knowledge | Newest row date 2026-11-29; members appended through 2026-12-10 | Material evidence or correction |
| `KB_ARCHIVE.tsv` | ARCHIVE | Historical | None |
| `MOF_FLOWS.tsv` | LIVE weekly | 2026-11-29 through 2026-12-05 | Thu 2026-12-17 08:50 JST (usual Thursday cadence, INFERRED) |
| `OIL_IN_YEN.tsv` | LIVE event-driven (customs release) | 2026-10 kakusoku; header `Last real data refresh: 2026-12-08` | November customs 2026-12-16 08:50 JST |
| `RATE_DIFFERENTIAL.tsv` | LIVE daily | 2026-12-09 | Next common US/JP source date |
| `TRADE_BALANCE.tsv` | LIVE monthly | 2026-10 kakusoku (pulled 11/29) | November sokuho 2026-12-16 08:50 JST |
| `USDJPY.tsv` | LIVE daily | 2026-12-09 completed session (C 161.083) | Next completed London-labelled session |
| `VX.tsv` | FROZEN 2026-08-17 | Historical | None |
| `XCCY_BASIS.tsv` | FROZEN expired 2026-09-14 | 2026-09-10 | None; replacement feed not activated |

## GPIF accounting scope — necessary when using the existing schema

`asset_size_jpy_bn` is the GPIF headline total. The four allocation balances and percentages in the Q1 report include GPIF **and the Pension Special Account**. At June 30, headline ¥317,759.6B differs from the composition total ¥320,373.2B; approximately ¥2.6T of special-account assets explains the difference. Displayed components sum to ¥320,373.1B because of rounding. Do not “repair” either total to force equality. Hedged foreign bonds can be classified as domestic bonds; this table cannot identify UST holdings or transactions. See the [sweep assessment](../reports/2026-09-14_stale-sweep.md).

## Historical declaration

The September 1 disposition table, including then-open defects and obsolete next-release dates, is preserved in [the before-image](../research/outputs/2026-09-14_stale-sweep/before/workbook/LEDGER_CADENCE.md). A STATUS-write count is not a quarterly freshness clock. Missing an actual scheduled release still requires investigation.

**BIS revision control, September 14 sweep:** Q1 total ¥65.91T / loans ¥42.01T / debt securities ¥23.90T. The loader now upserts same-quarter revisions; USD values explicitly state the conversion convention. A matching quarter label alone does not establish freshness.
