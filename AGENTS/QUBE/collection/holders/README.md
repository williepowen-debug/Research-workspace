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
