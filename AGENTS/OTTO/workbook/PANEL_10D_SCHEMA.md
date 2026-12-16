# PANEL_10D.tsv — reading basis

Adopted 2026-10-19 (s030), implementing CARL's October 14/15 ruling (a).

`months_seasoned` uses the **distribution-date clock**. EART and SDART figures are issuer-printed `Months Seasoned` values. For **BLAST / Bridgecrest only**, the value is **COMPUTED**, not issuer-printed: distribution month minus closing month, using the exhibit's Distribution Date and the Sale and Servicing Agreement's dated-as-of date. Never describe a BLAST label as issuer-stated. Never join this column to CRL-29's elapsed-cutoff age without a separate conversion.

`collection_period` is the economic period; `filing_date` is publication availability. A report's signature/distribution date is not its EDGAR filing date. Compare YoY collection months; no blending of unlike vintages into a market index. Pair `dq_60plus_pct` with `ext_rate_pct` where disclosed. A missing extension field is not zero. Falling extensions can raise reported DQ without isolating borrower deterioration. See ML-OTTO-300.

CARL independently checked 16 EART value/label cells and the SDART age-32 pair; that does not validate every legacy parser branch. Source: `inbox/processed/2026-10-15_from-CARL_seasoning-repair-verified-BLAST-ruled-a.md`. The parser's existing calculation is unchanged.

## `cnl_pct` is month-END on every shelf (corrected 2026-12-15, s063, CATO RC15-6)

| Shelf | Source in the exhibit |
|---|---|
| EART | issuer's printed Cumulative net loss ratio |
| SDART | issuer's printed Cumulative Net Loss Ratio, written only if closing dollars "(end of period)" / Initial Purchase pool balance reproduces it to two decimals; otherwise EMPTY with a named miss |
| BLAST | dollars "as of the last day of the current Collection Period" / Original Pool Balance |

Until 2026-12-15 18:17 ET every SDART `cnl_pct` was the OPENING balance ratio, 0.06 to 0.39pp low. Any copy of this ledger from before that time is wrong in that column: the 57 old values are in `research/2026-12-15_santander-loss-reader/panel_before.tsv`, for the record only.

## A blank never silently replaces a figure (2026-12-15, s064, CATO RC15-6 residue)
A re-read of the SAME filing that loses a figure keeps the earlier row, lists the loss and ends with code 1; `--accept-blanks` is the one override. A later filing's blank stands and is listed, never filled from the report it amends. A value printed as a negative is refused on every field (named miss), and Santander's `cnl_pct` must equal closing dollars / original pool rounded to two decimals, with no tolerance.
