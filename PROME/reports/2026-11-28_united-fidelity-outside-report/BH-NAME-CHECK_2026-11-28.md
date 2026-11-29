# Do the sample's borrower names match the six projects in the 2021 offering circular?

**Written:** 2026-11-28 22:51 ET (`date`), PROME (context `6f71e6dc`). **Asked by:** Will, 2026-11-28 22:49 ET, relaying an outside assistant's question. **Sample:** `PROME/reports/2026-11-11_united-fidelity-follow-up/G-matched-properties.csv` (32 rows) with `E-county-records.md`, `F-property-news.md` and `G-values-and-population.md` beside it. **Circular:** Fidelity Federal Bancorp Regulation A offering circular, sec.gov `Archives/edgar/data/910492/000110465921128946/tm2121328d2_partiiandiii.htm`, read 22:50 ET 11/28 (HTTP 200, plain client).

**Answer:** no owner name in the sample starts with "BH" and none is spelled as in the circular. Three of the six projects match a sample PROPERTY by place and size under a different entity name. The circular says four of the BH entities hold their property "through a wholly owned subsidiary", which is why a parcel owner's name would differ.

| Circular entity (bank's stake, carrying value 12/31/2020) | Circular's description | Sample row | Match |
|---|---|---|---|
| Naples SI, LLC (79.99% member, $2.880M) | 188-unit community, Naples, Florida | NAPLES 701 OWNER LLC, 3531 Plantation Way, Collier; 188 units; owner "% Pedcor Companies"; bank loans 2023 $22.3M + $4.8M | PROBABLE: same city, same unit count. Owner is INFERRED from the parcel, not from a recorded mortgage |
| BH Northlake, LLC (64.34%, $7.755M) | 348-unit community, Noblesville, Indiana, through a subsidiary | TB Northlake LLC, 1100 Northlake Dr, Noblesville; Northlake Village is 348 units (press, 2020, bought by Birge & Held); transfer 2022-11-23; bank debt $116.66M against county value $40.44M | PROBABLE: same city, name and unit count. Entity differs (TB, not BH) |
| BH Emerson II, LLC (66.27%, $4.294M) | 208-unit community, Indianapolis, through a subsidiary | EMERSON OWNER LLC, 5140 Emerson Village Pl, Marion County, at Pedcor's address; bank debt $66.81M | POSSIBLE: same city and name; the sample has no unit count to compare |
| BH Millstone, LLC (12.49%, $1.748M) | 338-unit community to be built, Noblesville, Indiana | Two Noblesville rows exist (Noblesville SI LLC; New Pebble Brook LLC) | NOT MATCHED: no name or unit count ties either row |
| BH Village Green, LLC (64.75%, $0.906M) | 200-unit community to be built, Angola, Indiana (Steuben County) | None. Steuben County appears only in the sample's list of counties with bank loans left unmatched | NOT IN SAMPLE |
| BH Grammercy, LLC (17.49%, $2.354M) | 156-unit community to be built, Denver, Colorado | None. Colorado loans ($447M) were not matched to properties. DENVER-SI LLC in the sample is Denver, North Carolina, not Colorado | NOT IN SAMPLE |

**Also in our record:** the only "BH" string is "NEW MAXWELL LLC, %BH MAXWELL LLC", a Marion County owner record at 8902 N Meridian, the suite the sample ties to Birge & Held. INFERRED: "BH" in the circular's entity names is Birge & Held.

**Limits:** the sample's owners rest on census tract, parcel owner and address, graded "probable" for all three matched rows; no recorded mortgage naming the bank as lender on these three parcels has been read (the Collier clerk's site is not drivable by automation; the Hamilton County recorder was not attempted). The circular is dated 2021 and the loans 2022 to 2023; entities may have been renamed or re-titled between. PROME read the circular's investment table, the project descriptions and the guarantee-fee table; it did not read who gives the guarantee.

## Addendum 2026-11-28 22:55 ET (`date`): the guarantee, the sister bank, and why two debt-per-unit figures are not safe

Prompted by the outside assistant's reply, pasted by Will 22:54 ET 11/28. Read at the same circular.

| Claim | Observed in the circular | Token |
|---|---|---|
| Pedcor Investments guarantees the bank's capital in these projects | Related-party note: "In 2020, FFED entered into agreements with PILLC whereas PILLC would guarantee UFB's return of capital in specific limited partnerships ... As consideration for PILLC's guarantee, FFED paid a one time 3% fee on UFB's capital contribution to PILLC." PILLC is defined in the same filing as Pedcor Investments, LLC. Table: six projects, $19.414M invested, $0.583M of fees | VERIFIED |
| A second layer of guarantee | Each project note: the bank's investment "is guaranteed by the other members within the limited liability corporation" | VERIFIED |
| The sister bank was in the same deals | International City Bank (American Capital Bancorp's statements in the same filing): BH Grammercy 17.49%, BH Millstone 12.49%, and **BH Emerson I, LLC 66.61%** | VERIFIED |

**Debt per unit.** The sample's debt is NOT built from recorded mortgages. It is the sum of the bank's federal lending-disclosure (HMDA) originations in the matched census tract and year, all liens (`G-values-and-population.md` § How debt was measured). So the risk is not a released mortgage; it is (a) a refinance counted twice, which that file checked against the combined loan-to-value, and (b) a loan in the same tract that belongs to a different property.

| Property | Debt in the sample | Units | Per unit | Safe to quote? |
|---|---|---|---|---|
| Naples | $27.04M (2023: $22.3M + $4.8M) | 188 | about $144,000 | YES. One property; bought for $24.0M in Nov 2020 (press snippet), so debt is 1.13 times the price |
| Northlake, Noblesville | $116.66M, two loan sets | 348 | about $335,000 if both sets are Northlake | NO. The sample's own caveat: the bank's two values ($83.0M + $52.0M) are 3.3 times the county value, and "one of the two loan sets" may belong to another property in the tract. Which is UNKNOWN |
| Emerson, Indianapolis | $66.81M, two loan sets (one on more than 149 units, one on 100 to 149), two parcels | 208 is Emerson II only | UNKNOWN | NO. The circular shows an Emerson I at the sister bank; the sample row probably covers both phases, so 208 is the wrong divisor |

**"Close to lending to itself"** is a fair direction and not yet established: the stakes are as of 12/31/2020 (carried at $2.9M to $7.8M), the loans are 2022 to 2023, and Northlake's parcel changed hands on 2022-11-23. Whether the bank still held equity when it lent is UNKNOWN until the deeds are read.

## Superseded in part, 2026-11-28 23:19 ET (`date`): DEWEY's county-record session

DEWEY's report `AGENTS/DEWEY/output/2026-11-28_ufb-bh-projects-county-records.md` (memo `PROME/inbox/processed/2026-11-28_from-DEWEY_ufb-county-records-equity-and-loans.md`) replaces these cells above; the text above is left as written.

| Cell above | Now (DEWEY, with its tokens) |
|---|---|
| BH Millstone "NOT MATCHED" | Matched: Millstone of Noblesville, 15001 Creek Stone Way, is the sample's Noblesville SI LLC row |
| Northlake $116.66M, about $335,000 a unit | $69.84M, about $201,000 a unit; the old figure counted a seller refinance and the buyer's purchase loan together |
| Emerson 208 units | 352 units in two phases; $52.54M (INFERRED), about $150,000 a unit, up to $190,000 if a 2022 refinance was not repaid |
| Naples debt 1.13 times the 2020 price | The property sold again in 2023 for $30.2M; the bank's 2023 loans are 0.90 times that price |
| "Whether the bank lent on a project it held equity in" | VERIFIED at the circular for Millstone and Grammercy (PROME re-read the three passages: the sister bank "purchased a participation" in loans "made by United Fidelity Bank (UFB) to the wholly-owned subsidiary" of each, $3.750M and $3.205M; and $1.940M of the sister bank's Emerson I loans "was participated out to UFB") |

All six projects changed hands August 2022 to June 2023 from the original vehicle to a Pedcor-addressed buyer, with a bank purchase loan in the same tract and year at 89% to 93% of the recorded price where one is recorded. No mortgage document was read; whether the bank still held its 2020 stakes at the sales is UNKNOWN.
