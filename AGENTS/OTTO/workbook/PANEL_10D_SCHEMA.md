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
A re-read of the SAME filing that loses a figure keeps the earlier row, lists the loss and ends with code 3 (code 1 until 12/16); `--accept-blanks` is the one override. A later filing's blank stands and is listed, never filled from the report it amends. Santander's `cnl_pct` must equal closing dollars / original pool rounded to two decimals, with no tolerance.

## A figure is read only from its own cell (2026-12-16, s065; replaces the 12/15 sign rule, which did not hold)
Each field is its whole printed label with the row's own line number directly before AND after it, the same number (since 12/17; Santander's Initial Purchase row has none and must follow the heading "Pool Balance"); the figure must stand directly after it, plain and positive, and be followed by something that issuer really prints there (`NEXT` in the script; since 12/17, no list of bad words). Anything else there (a negative in any print form, an empty cell, text) leaves the cell EMPTY with the miss `<field>-cell-refused[what was printed]`. A genuinely negative month of net loss therefore shows as a blank loss rate with the printed figure in `parse_misses`. A figure above its ceiling (60+ DQ 35, CNL 60, ANL 55, recovery 80, extensions 30) is refused as `-implausible`. The 60+ rate is the issuer's own or blank: the bucket-sum fallback is gone. Exit codes: 0 clean, 2 not written, 3 something is listed. A figure changed or lost on any earlier row, INVALID included, is listed. A dry run does not compare with the ledger. Conditions and limits: `research/2026-12-17_reader-batch/ACCEPTANCE_4.md`.

Santander `anl_pct` uses the pool factor as printed, six decimals (until 2026-12-17 it was cut to four, which put 10 of 57 cells 0.01pp high; before and after in `research/2026-12-17_reader-batch/POOL_FACTOR.md`).
