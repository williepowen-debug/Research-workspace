# Naples: the recorded chain, read by PROME at the six county documents

**Written:** 2026-11-29 00:28 ET (`date`), PROME (context `6f71e6dc`). **Checks:** `ASSISTANT-RESULTS-4_as-received.md` beside this file. **Sources:** six unofficial copies from the Collier County Clerk's Official Records, downloaded by Will in his browser (the site refuses automation) to his Windows Downloads folder, not copied into the repository. PROME read: page 1 of every instrument; pages 1 to 3 of the 2023 deed; pages 1 to 2 of the 2020 first mortgage; pages 1 to 2 and the signature page of the 2023 first mortgage. Parcel 61841280002, 3531 Plantation Way, 188 units.

## The chain (all VERIFIED at the recording stamps and text)

| Recorded | Instrument | Parties | Amount on the stamp | Read at the document |
|---|---|---|---|---|
| 2020-10-29 | Deed 5946039, OR 5837/1715 | JWC Naples 701 LLC to Naples SI, LLC | Consideration $24,000,000 (documentary tax $168,000) | Prepared by "Christin Conner, Esq., Pedcor Bancorp, One Pedcor Square" |
| 2020-10-29 | Mortgage 5946040, OR 5837/1719 | Naples SI, LLC to United Fidelity Bank | $21,686,614 | See "what the 2020 mortgage says" below |
| 2020-10-29 | Subordinate mortgage 5946042, OR 5837/1760 | Naples SI, LLC to United Fidelity Bank | $4,251,781 | "secures certain obligations under the Reimbursement Agreement" |
| 2023-06-29 | Deed 6422793, OR 6263/1968 | Naples SI, LLC to Naples 701 Owner, LLC | Consideration $30,200,000 (documentary tax $211,400) | Prepared by "Christin Conner, Esq., Pedcor Financial Bancorp"; return to "Naples 701 Owner, LLC c/o Pedcor Companies, One Pedcor Square"; signed for the seller by Margaret S. Hungate, Manager, notarized in Vanderburgh County, Indiana |
| 2023-06-29 | First mortgage 6422794, OR 6263/1972 | Naples 701 Owner, LLC to United Fidelity Bank | $22,260,000 | Borrower's address 532 Dorset Boulevard, Carmel; signed "JAB Naples 701, LLC, its Manager", by James S. Birge, Manager, notarized in Hamilton County, Indiana, 2023-06-27; prepared by Michael Bivens, Esq., One Pedcor Square; § 52: interest "may include, without limitation, deferred or capitalized interest to the extent provided in the Note" |
| 2023-06-29 | Second mortgage 6422797, OR 6263/2031 | Naples 701 Owner, LLC to United Fidelity Bank | $4,770,000 | Prepared by Michael Bivens, Esq., same address |

The other assistant's figures all match. Not read by PROME: the two release instruments (6422789, 6422790), the maturity date (15 July 2033) and note types, the index exports.

## What the 2020 mortgage says (page 2, not in the assistant's reading)

Verbatim in substance: "certain bonds ... Taxable Variable Rate Demand Multifamily Housing Revenue Bonds (Naples 701 Apartments), Series 2020 ... in the aggregate principal amount of ... ($25,622,500) being issued by the Borrower ... and sold publicly"; the mortgage secures "draws ... upon a certain Irrevocable Letter of Credit No. 17370001 ... to be issued by Beneficiary [United Fidelity] at the request of the Borrower in favor of U.S. Bank National Association as Trustee, in the amount of $21,686,614 as and for credit enhancement and back up payment for the Bonds", with a "Series 2020 Demand Note" of the same amount, and "Bank Bonds" held by the bank after an unreimbursed draw.

So in 2020 the cash came from outside bond buyers and the bank supplied a letter of credit it issued ITSELF; in 2023 the bank released that and lent $27.03M of its own money to the buyer.

## What this changes in our record

1. **Naples is no longer a tract match: it is a recorded chain.** The bank held 79.99% of the 2020 buyer (circular), backed that buyer's bonds with its own letter of credit, then lent the 2023 buyer 89.5% of a $30.2M price. DEWEY's $30.2M and 0.90 times are confirmed.
2. **The letters of credit are the bank's own.** This ties to DEWEY's 11/28 finding of $166.7M of standby letters of credit ISSUED by the bank, $166.4M "conveyed to others" (`AGENTS/DEWEY/output/2026-11-28_sponsor-creditors.md`), more directly than to the $228.6M "issued by another party on the bank's behalf". INFERRED: the second item may be a higher-rated institution standing behind the bank's letters so that money funds could hold the bonds, which fits DEWEY's Federal Home Loan Bank finding. Not established.
3. **Hypothesis for how the loan book grew and why the margin went negative (INFERRED, one property):** projects financed with floating-rate public bonds under the bank's letter of credit were moved onto the bank's balance sheet as fixed-rate ten-year loans (this one at 4.0% per the bank's own lending disclosure) as rates rose in 2022 and 2023, funded by deposits that cost more. Test, NOT run (the FDIC data service timed out at 00:3x ET): the bank's issued letters of credit by quarter against its apartment loans, and DEWEY's money-fund holdings of Pedcor bonds over the same quarters.
4. **"Pedcor" in our sample is an address, not control.** The buyer is mailed care of Pedcor and its papers were drawn at Pedcor's address, but its manager is a Birge company (JAB Naples 701, LLC; James S. Birge). The sample's group label for the nine owners at Pedcor's address, and DEWEY's "Pedcor-addressed buyers", say where the mail goes. Who controls each buyer decides whether these were insider loans, and is UNKNOWN for the other properties.
5. **Maturity:** the assistant reads 2033; our sample row already says 4.0% for 120 months from 2023. "Mostly due 2028" belongs to the wider Florida list and is CORAL's to check.

No trade recommendation. No level, gate, grade or card moves on this file.

## Addendum 2026-11-29 00:36 ET (`date`): the test in item 3 has been run, and the hypothesis is small

Run by Will's other assistant (`ASSISTANT-RESULTS-5_as-received.md`) and re-pulled by PROME from the FDIC BankFind financials for certificate 29566 at 00:36 ET 11/29 (HTTP 200): every cell of its table matches.

| Quarter end | Financial standby letters of credit issued by the bank | of which conveyed to others | Apartment loans | Brokered deposits |
|---|---|---|---|---|
| 12/2020 | $94.9M | $94.0M | $50.7M | $25.5M |
| 12/2021 | $294.5M | $0 | $717.6M | $224.0M |
| 9/2022 (peak) | $581.1M | $578.8M | $2,431.1M | $1,596.8M |
| 12/2022 | $330.1M | $328.9M | $3,008.0M | $1,998.3M |
| 12/2023 | $208.0M | $205.8M | $3,304.3M | $2,525.9M |
| 9/2026 | $166.7M | $166.4M | $2,721.6M | $1,006.5M |

- **Item 3 above is downgraded.** The letters fell $414M from their peak ($251M of it in the fourth quarter of 2022) while apartment loans grew by about $3.3B. Moving bond-financed projects onto the bank's books explains roughly an eighth of the growth on the net change. INFERRED limit: the net change can understate deals that were issued and converted inside a quarter, but total letters ever outstanding cap it near $0.5B. Most of the growth was new lending funded by brokered deposits, and that, not the bond conversions, is the main source of the negative margin.
- **Item 2's inference gains support.** From early 2022 nearly all of the bank's issued letters are reported as "conveyed to others", and the assistant reads the holding company's "issued by another party on the bank's behalf" line at $328.8M for end-2022 against $328.9M conveyed. The 9/30/2026 figures differ ($228.6M against $166.4M), so the two lines are related, not identical. Who the other party is remains UNKNOWN.
