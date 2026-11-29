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
