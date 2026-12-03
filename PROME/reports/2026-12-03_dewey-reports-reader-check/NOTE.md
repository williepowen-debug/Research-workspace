# PROME reader check of DEWEY's two 12/03 reports (Arbor map; Nvidia backstop census)

**Written:** 2026-12-03, on Will's ask in chat at 15:55 ET ("Can you examine DEWEYs reports yourself and analyze?"). **Reader:** PROME prome-58 (context c2692a8f). Both reports read whole with the plain reader. This is one reader's check made the same afternoon, not an independent verification of the reports.

## What was checked, and how

| Check | Result |
|---|---|
| Arbor debt maturities sum (889.4 + 5,377.2 + 1,822.2 + 2,298.4 + 690.3 + 154.3) | 11,231.8, matches 11.23 billion dollars |
| Bank lines drawn and collateral (4.954 + 0.223; 6.986 + 0.237) | 5.177 on 7.223; cover 1.395 times; cushion 28.3% of collateral value. All match |
| Preferred liquidation value (26.29M x 25) and cents on the dollar | 657.25M; 23% to 28%. Match |
| Common market value and book per share (186.4M x 0.95; 1.89B / 186.4M) | 177M; 10.14. Match |
| Unencumbered cover (2.83 / (1.605 + 0.375)) | 1.43 times. Matches |
| Fannie Mae maximum loss share as a share of the book (4.72 / 24.55) | 19.2% (PROME's arithmetic; consistent with a loss-sharing cap near one fifth) |
| Live prices, FORGE vendor, about 15:56 ET 12/03 (intraday, one vendor) | ABR 0.96; ABR-PD 6.03; ABR-PE 5.75; ABR-PF 6.92. Reproduces DEWEY's 23 to 28 cents |
| Arbor filings since 10/30 (SEC submissions list, read by PROME) | 10-Q and two 8-Ks on 10/30, two 13G/A, one ABS-15G on 11/09. No 8-K since 10/30: matches DEWEY |
| Q3 release, dividend wording (8-K acc 0001253986-26-000062, exhibit read by PROME by text search) | Suspends the COMMON dividend. No sentence found on the preferred dividend |
| Nvidia guarantee lines (105.0 + 3.5 + 9.5) and neocloud agreements by year (6 + 7 + 6 + 5 + 8) | 118.0 and 32. Match. Not re-read at the 8-K by PROME (VULCAN and WALTER each re-read it today) |

No arithmetic error found in either report. **PROME's read MISSED one error DEWEY then found itself:** the lending-business bank lines number 17 (16 drawn), not 19, and the earliest lending-business maturity is December 2026, not November (corrected in DEWEY's Addendum A).

## PROME's additions (its own reading; none of this is DEWEY's)

1. **Arbor: the pinch is cash at the lender, not cover at the banks.** 2.24 billion dollars of the bank debt is open to spread-based margin calls; cash in the lending business is 117.1 million. A margin call of 5% on that slice is about 112 million (PROME arithmetic): roughly all of it. The 3.26 billion of undrawn capacity needs eligible collateral, so it is not cash.
2. **The 1.4 times cover is on Arbor's own carrying values.** The collateral is bridge loans marked by Arbor; its foreclosed apartments are about 42% occupied and it financed 98% of the price when it sold three Texas properties. A bank valuing the same loans would likely start lower. The cushion is real but softer than the ratio reads.
3. **November maturities: nothing can be read from the silence** (rewritten 2026-12-03 16:01 ET after DEWEY's Addendum A, 09a24d78f3; PROME's first version called the missing 8-K weak evidence that the first lines rolled, which was wrong). The only November 2026 line is the agency repo of 500 million dollars with 15.1 million drawn and no extension option; the first lending-business line is the 850 million dollar repo due December 2026 (304.3 million drawn, extendable to December 2027). Arbor filed no 8-K for any of its 2026 extensions, so a missing 8-K proves nothing either way.
4. **Preferred dividend: not suspended in any filing** (rewritten at the same time; DEWEY's Addendum A, not re-read by PROME). Declared at each quarter end of 2026 (March 30, June 29, September 28; 10-Q Note 16) and cumulative; the 10/30 payment rests on snippets only. The next declaration is due about December 28 to 30 by the pattern (DEWEY's inference). At about 6 dollars against a 25 dollar face that is a running yield near 27% while it is paid (Series D: 6.375% of 25 is about 1.59 a year); the late-December declaration is the next dated test of the preferred.
5. **Florida and Texas.** 17% and 23% of the loan book. On about 11.3 billion dollars of loan collateral (bank lines plus the CLOs, PROME's sum) that is roughly 1.9 billion in Florida and 2.6 billion in Texas: INFERRED, the report gives percentages only.
6. **Nvidia: the whole quarter's rise in guarantees is one new unnamed line.** 108.5 to 118.0 billion is plus 9.5 billion, the size of the new 'power and systems credit support' line with no counterparty named (PROME's inference from DEWEY's table).
7. **Nvidia: the larger moving channel is not the guarantees.** Nvidia's own cloud and data-centre lease commitments rose to 102 billion from 74 billion in a quarter, about three times the 32 billion of neocloud agreements. Receivable days rose to 64 from 60 on extended terms. These are how support reaches customers before any guarantee is called.
8. **Lenders were already asking for more before the governance shock** (Reuters 10/1: more than the 25% residual-value guarantee). So 'discounting Nvidia's support' is the wrong question; 'is the support offered big enough' is older and is what a narrower Nvidia guarantee would worsen.
9. **A late-filing notice from Nvidia on 12/04 would itself be information**, with a board investigation open. VULCAN's pre-statement governs the read.

## Limits

One reader, same afternoon, after the reports were written. The per-deal rows in the census rest on relays of Bloomberg and were not re-read. No bank is named for Arbor, so nothing here supports a read-through to any bank or to KRE. Trade construction is TERRY's.
