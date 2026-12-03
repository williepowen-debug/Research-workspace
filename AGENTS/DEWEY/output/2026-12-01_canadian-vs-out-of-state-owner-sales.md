# Was the 2025 Canadian selling in Southwest Florida Canadian, or did every out-of-state owner sell more? Lee and Charlotte, 2019 to 2026
**Date:** 2026-11-30, 22:53–23:05 ET (`date`); filename dated 2026-12-01 as commissioned | **Mode:** Thesis | **Commission:** WQ-787 lead 2, on Will's word 22:28 ET 11/30; DOCKET row dated 2026-12-02. Session `dewey-oos-2026-11-30-70978bf5`. | **Confidence:** High for Lee and Charlotte counts (primary appraiser files, byte-identical to the 11/30 inputs; author-TESTED, not independently verified). **Collier not run** (download refused, see Method). **Nothing measured** for Broward, Palm Beach, Pinellas, Sarasota or Manatee.
**Pre-registration:** `research/2026-12-01_out-of-state-comparison/PREREG.md`, committed before any rate was computed (commit `95407aec0a`).
**Collier leg, added 2026-12-03 (receipt, changes no figure here):** run on 12/03 and reported in `output/2026-12-03_collier-out-of-state-owner-sales.md`: Collier 2025 period Canadian 5.97% vs out-of-state 3.95%, Canadian-specific; 2026 mixed. The "Collier not run" lines below are as of 11/30.

## Key finding
- **2025 was Canadian-specific.** In the year after Hurricanes Helene and Milton (October 2024 to September 2025), US owners with a mailing address in another state sold at **their normal rate** (Lee 3.92%, against 3.87% and 3.67% in the two years before; Charlotte 3.90%, against 4.32%). Canadian-addressed owners sold at 6.70% (Lee) and 6.15% (Charlotte). Both counties pass the pre-registered "Canadian-specific" test.
- **2026 is mixed.** From October 2025 to September 2026 out-of-state US owners sold more (Lee 4.28%, Charlotte 5.89%) and the Canadian gap narrowed. Lee sits exactly on the line between the pre-registered readings (D = 1.300 against a threshold of 1.30 on the main base; 1.15, "absentee-wide", on the post-boom base). Charlotte reads "mixed".
- **Size.** Canadian sales above the out-of-state rate, 2025 period: **Lee 195 (±43), Charlotte 42 (±21), together about 237 sales**. Adjusted for the Canadians' own normal premium over out-of-state owners: about 190 (Lee 160, Charlotte 30), or 149 on the post-boom base. That is about 1% of the two counties' 18,857 qualified sales.
- **The rival, tested three ways, does not explain 2025.** No US origin state moved like Canada (every large state 3.1–4.3% in Lee, Canada 6.70%). Matching each Canadian home to out-of-state owners in the same ZIP code, property type and value tier still leaves 178 excess Lee sales. Homes flagged as storm-damaged sold *less*, for every group; the Canadian excess is in undamaged homes.
- **Coverage.** This covers Lee and Charlotte only: 8,097 of the 48,107 Canadian-addressed homes in the eight counties (2026 roll). With Collier it would be 12,872. **35,235 Canadian-addressed homes (73%) in Broward, Palm Beach, Pinellas, Sarasota and Manatee are unmeasured, and this result must not be read across to the east coast.**

## Headline table: sale rate by owner's mailing address, all residential parcels, all owners
Cells: **parcels held at the start of the period / qualified sales in the period / rate**. A period runs October to September because the roll's owner is the mid-September owner (11/30 timing tests). Source: `research/2026-12-01_out-of-state-comparison/tables.txt` [PRIMARY: Lee County Property Appraiser roll archive and sales files; Charlotte County Property Appraiser rolls and `sales.zip`; downloaded 2026-11-30 ET; DEWEY computation].

**Lee**

| Period | Canadian | Other foreign | US, other state | Florida, not homestead | Canadian ÷ US other state |
|---|---|---|---|---|---:|
| Oct 2019–Sep 2020 | 7,930 / 531 / 6.70% | 3,333 / 296 / 8.88% | 81,133 / 5,245 / 6.46% | 71,828 / 5,816 / 8.10% | 1.04 |
| Oct 2020–Sep 2021 | 7,657 / 653 / 8.53% | 3,101 / 330 / 10.64% | 80,462 / 7,852 / 9.76% | 73,122 / 8,532 / 11.67% | 0.87 |
| Oct 2021–Sep 2022 | 7,301 / 546 / 7.48% | 2,836 / 320 / 11.28% | 81,857 / 5,244 / 6.41% | 72,479 / 6,889 / 9.50% | 1.17 |
| Oct 2022–Sep 2023 (after Ian) | 7,289 / 399 / 5.47% | 2,544 / 183 / 7.19% | 83,280 / 3,226 / 3.87% | 70,930 / 3,645 / 5.14% | 1.41 |
| Oct 2023–Sep 2024 | 7,099 / 296 / 4.17% | 2,387 / 114 / 4.78% | 84,194 / 3,089 / 3.67% | 73,289 / 3,354 / 4.58% | 1.14 |
| **Oct 2024–Sep 2025** (after Helene, Milton) | 7,015 / **470 / 6.70%** | 2,276 / 121 / 5.32% | 84,103 / **3,298 / 3.92%** | 77,596 / 3,366 / 4.34% | **1.71** |
| **Oct 2025–Sep 2026** | 6,705 / **420 / 6.26%** | 2,213 / 119 / 5.38% | 85,366 / **3,655 / 4.28%** | 83,875 / 3,678 / 4.39% | **1.46** |

**Charlotte** (rolls begin 2023)

| Period | Canadian | Other foreign | US, other state | Florida, not homestead | Canadian ÷ US other state |
|---|---|---|---|---|---:|
| Oct 2023–Sep 2024 | 1,900 / 96 / 5.05% | 424 / 26 / 6.13% | 21,133 / 913 / 4.32% | 20,385 / 1,108 / 5.44% | 1.17 |
| **Oct 2024–Sep 2025** | 1,871 / **115 / 6.15%** | 397 / 22 / 5.54% | 22,185 / **866 / 3.90%** | 22,188 / 1,067 / 4.81% | **1.58** |
| **Oct 2025–Sep 2026** | 1,799 / **146 / 8.12%** | 394 / 33 / 8.38% | 23,387 / **1,377 / 5.89%** | 24,469 / 1,588 / 6.49% | **1.38** |

## Pre-registered verdict
D = (Canadian ÷ out-of-state rate in the period) ÷ the same ratio's base mean. L_US = out-of-state rate ÷ its base mean. Canadian-specific: D ≥ 1.30 and L_US ≤ 1.15. Absentee-wide: D < 1.15. Mixed: otherwise. Source: `summary.json`.

| County, period | Base | D | L_US | Reading | Excess over out-of-state rate (simple) | Excess, base-adjusted | Same, ZIP × type × value-tier matched |
|---|---|---:|---:|---|---:|---:|---:|
| Lee 2025 | 2020–24 (main) | 1.52 | 0.65 | **Canadian-specific** | 195 ±43 | 160 | 161 |
| Lee 2025 | 2023–24 (post-boom) | 1.34 | 1.04 | **Canadian-specific** | 195 ±43 | 119 | 127 |
| Lee 2026 | 2020–24 | 1.300 | 0.71 | Canadian-specific, **on the threshold** | 133 ±40 | 97 | 107 |
| Lee 2026 | 2023–24 | 1.15 | 1.14 | Absentee-wide, on the threshold | 133 ±40 | 54 | 73 |
| Charlotte 2025 | 2024 | 1.35 | 0.90 | **Canadian-specific** | 42 ±21 | 30 | 26 |
| Charlotte 2026 | 2024 | 1.18 | 1.36 | **Mixed** | 40 ±24 | 22 | 21 |

± is a rough 95% band (1.96 × √ Canadian sales). The Lee "main" base includes the 2020–22 boom, when out-of-state owners sold at 6–10%, which is why L_US is far below 1; the post-boom base is the cleaner comparison for L_US.

## The outside reader's Lee figures
They **reproduce exactly** from the saved 11/30 `lee_turnover.json` and from tonight's re-run: all non-homestead parcels 4.11% (6,628 of 161,415), 4.23% (7,012 of 165,654), 4.40% (7,607 of 172,820); Canadian 4.17%, 6.70%, 6.26%. Their reading also holds with the fairer group: out-of-state US owners went 3.67%, 3.92%, 4.28%.

## Who else moved, and who did not
**US out-of-state owners by origin state, Lee** (stock / sales / rate). The five named states plus every state with at least 4% of Lee's out-of-state stock on the 2024 roll (IN, PA, NJ, MA, WI; chosen by the pre-registered rule).

| State | Oct 2023–Sep 2024 | Oct 2024–Sep 2025 | Oct 2025–Sep 2026 |
|---|---|---|---|
| New York | 8,499 / 246 / 2.89% | 8,177 / 278 / 3.40% | 8,193 / 290 / 3.54% |
| Ohio | 8,007 / 306 / 3.82% | 7,958 / 283 / 3.56% | 8,153 / 327 / 4.01% |
| Michigan | 7,436 / 288 / 3.87% | 7,448 / 299 / 4.01% | 7,564 / 318 / 4.20% |
| Illinois | 8,979 / 306 / 3.41% | 8,977 / 317 / 3.53% | 8,776 / 352 / 4.01% |
| Minnesota | 4,748 / 155 / 3.26% | 4,794 / 207 / 4.32% | 4,832 / 223 / 4.62% |
| Indiana | 4,650 / 194 / 4.17% | 4,603 / 192 / 4.17% | 4,690 / 216 / 4.61% |
| Pennsylvania | 4,431 / 184 / 4.15% | 4,333 / 182 / 4.20% | 4,362 / 161 / 3.69% |
| New Jersey | 4,288 / 123 / 2.87% | 4,279 / 133 / 3.11% | 4,331 / 166 / 3.83% |
| Massachusetts | 4,052 / 157 / 3.87% | 3,978 / 164 / 4.12% | 3,961 / 156 / 3.94% |
| Wisconsin | 3,491 / 137 / 3.92% | 3,543 / 146 / 4.12% | 3,626 / 155 / 4.27% |
| Midwest + Northeast | 66,700 / 2,431 / 3.64% | 66,176 / 2,555 / 3.86% | 66,756 / 2,746 / 4.11% |
| South + West | 17,494 / 658 / 3.76% | 17,927 / 743 / 4.14% | 18,610 / 909 / 4.88% |
| **Canada** | 7,099 / 296 / 4.17% | **7,015 / 470 / 6.70%** | 6,705 / 420 / 6.26% |

- **No US snowbird state moved like Canada in 2025.** Minnesota rose most (3.26% → 4.32%; about 50 sales above its prior rate, out of 207), still well below Canada. In Charlotte all states rose together in 2026 (4.35–5.86%), which is the absentee-wide part of that year (`tables.txt`).
- **Other foreign owners did not jump in 2025.** Lee other-foreign ÷ out-of-state: 1.30 (2024), 1.36 (2025), 1.26 (2026), against 1.09–1.86 in 2020–23. **After Hurricane Ian (Oct 2022–Sep 2023) both foreign groups rose against US owners (Canada 1.41, other foreign 1.86). After Helene and Milton only Canada did.**

**Condos and houses, Canadian ÷ out-of-state rate** (counts in `tables.txt`)

| County | Type | 2024 | 2025 | 2026 |
|---|---|---:|---:|---:|
| Lee | Condos | 1.09 | **1.87** (211 of 3,108 vs 1,325 of 36,544) | 1.57 |
| Lee | Houses | 1.23 | **1.56** (224 of 3,354 vs 1,667 of 38,855) | 1.27 |
| Charlotte | Condos | 1.25 | 1.49 (27 of 467) | 1.44 |
| Charlotte | Houses | 1.11 | **1.71** (62 of 915) | 1.33 |

The excess is in both types. Against the fairer group, Lee condos run further above than houses, unlike the 11/30 market comparison.

## The hurricane rival, tested
| Test | Lee 2025 | Charlotte 2025 | Reading |
|---|---|---|---|
| Out-of-state US owners' rate vs prior year | 3.92% vs 3.67% | 3.90% vs 4.32% | Absentee owners as a class did not sell more |
| Florida non-homestead (landlords, companies, Florida second homes) | 4.34% vs 4.58% | 4.81% vs 5.44% | Same |
| Companies removed from every group | Canadian 6.88% vs out-of-state 3.90% | 6.15% vs 3.83% | Not a company effect |
| Expected Canadian sales at out-of-state rates in the same ZIP × type × value tercile | 292.5 expected, 470 actual (base year 283.2 vs 296) | 78.1 vs 115 (base 84.6 vs 96) | Location, type and price tier do not explain it |
| Storm-damage code on the 2025 roll (`DisasterCode`; Lee code 2 on 30,799 residential parcels) | Damaged: Canadian 4.02% (28 of 697), out-of-state 2.11%. Undamaged: Canadian **7.09%**, out-of-state **4.31%** | Damaged: 1 of 60 Canadian | Canadians are *less* often in damaged homes (Lee 10.1% vs 14.3%); the excess is in undamaged homes |

## What would still be consistent with the rival
1. **Canadians may react more strongly to the same storm shock.** After Ian, Lee's Canadian ratio also rose (1.41). That cannot be separated from Canada-side causes (exchange rate, cross-border politics, cross-border health cover) with these files. Against it: after Ian every foreign group rose, after Helene and Milton only Canadians did, and the 2025 ratio (1.71) is larger.
2. **Building-level effects.** The match is by ZIP code, type and value tier, not by building. A condo building's post-storm special assessment or structural-inspection bill is not seen. **This is testable next:** Lee's parcel ID carries the condominium project, so a within-building comparison is feasible from the same files. Not run tonight.
3. **Damage flag scope.** The code is read as "a disaster code is set on the 2025 roll"; the meaning of each code value was not re-read tonight. It covers recorded damage, not insurance cost, which falls on every absentee owner alike.

## Forward measure: Lee's monthly parcel file
- **Exists and is free:** `leepa.org/TaxRoll/ParcelData/LCPA_Parcel_Data_TXT.zip`, HTTP 200, 115 MB, last modified 2026-11-01, no account or key; downloaded 2026-11-30 about 23:00 ET (sha256 `0e1829ab…aa16`).
- **Carries:** one tab-delimited row per parcel (`LCPA2610.txt`, 803 MB unzipped); current owner name, mailing address, `OwnerState` and `OwnerCountry`; DOR use code and condo type; the last four sales with date, price, qualification code and deed locator; just value and homestead amount.
- **Content check (residential codes 01–08):** 399,360 parcels; `OwnerCountry` = CANADA on 6,418; blank country on 390,749 (303,938 Florida, 86,811 other US state). Latest sale dates: 1,729 in September 2026 and 314 in October, so a month's sales are mostly recorded within about four to six weeks.
- **What a monthly read looks like:** save each month's file; next month, take parcels whose owner was Canadian (or other-state US) in the earlier file, count those whose owner name changed with a new qualified sale, and divide by that month's stock. Report Canadian and out-of-state rates side by side, with counts, and read the month two months back as complete. The first such read needs two saved files (for example 12/1 and 1/1). **Not built here**, as instructed.

## Forward view (unscored, not registered)
- **Expectation for October 2026 to September 2027 in Lee:** Canadian owners keep selling above out-of-state owners, but the ratio keeps narrowing toward its pre-2025 range (about 1.1–1.4). Rough odds: about 60% that Lee's ratio ends below 2026's 1.46.
- **Why:** the 2026 gap is already smaller than 2025's; out-of-state rates are rising toward the Canadian one; Collier's Q2 2026 Canadian share was back at base (11/30 report); and Canadian buying in the eight counties rose 13% in Jan–Sep 2026 (11/30 report).
- **Alternative:** a second spring wave like April–June 2025, driven by a Canada-side shock (exchange rate or cross-border politics) or by a storm season that again hits Canadian owners harder.
- **What would change my mind:** monthly reads for February–June 2027 showing Canadian exits at 1.6 times the out-of-state rate or more.

## Counter-evidence and limits
- **Canadian buying held up** (11/30 report): the exits are partly offset by entries.
- **2026 does not confirm 2025.** Lee 2026 sits on the line; Charlotte 2026 is mixed.
- **A mailing address is not nationality.** Canadians using a US address, an LLC or a trust count as US owners. That would push the comparison group *toward* the Canadian rate, so the gap is if anything understated.
- About 5,300 Lee parcels with an out-of-state address carry a homestead (6% of the group); they are kept, as pre-registered. PO boxes are 5.4% of Lee's out-of-state stock and are kept.
- Owner-change test and qualified-sale filter as 11/30: a sale between relatives sharing a surname is missed in every group alike.
- Charlotte has one base year; its 2025 ±21 band is wide.
- **Collier not run.** Its file was refused tonight (below). Collier holds 4,775 Canadian-addressed homes, the third measured county.

## Method (short)
- **Data:** Lee rolls 2019–2026 and sales 2019–2026; Charlotte rolls 2023–2026 and its nightly sales file. Re-downloaded 2026-11-30 22:48–22:51 ET; Lee and Charlotte rolls are sha256-identical to the 11/30 inputs; Charlotte's sales file has been updated since (Canadian counts unchanged; Charlotte's all-parcel 2026 rate moved 5.02% → 4.96%). Hashes: `research/2026-12-01_out-of-state-comparison/SHA256SUMS_inputs.txt`. Monthly-file field check: `lee_monthly_fields.py` → `lee_monthly_fields.txt`.
- **Definitions** exactly as pre-registered and as 11/30: owner from roll y−1; sale = owner name change plus a qualified sale (code 01/02, at least $10,000) in October y−1 to September y; groups by the roll's `State` field (CANADA; other foreign; the 50 states and DC other than Florida; Florida with and without homestead).
- **Collier refused:** at 22:52 ET the appraiser returned HTTP 429, "Today's download limit for this file ... has been reached ... A tool that keeps asking today loses access". The 11/30 session had used the day's download and did not keep the file. Stopped at the first refusal, as instructed.
- **Labels:** IMPLEMENTED and TESTED by the author (Canadian, all-parcel and non-homestead figures reproduce the 11/30 run exactly in Lee). NOT independently verified.

## Reproduce
From `AGENTS/DEWEY/research/2026-12-01_out-of-state-comparison/`: `python3 -I oos_panel.py lee <dir> lee_oos.json`, the same with `charl`, then `python3 -I oos_tables.py lee_oos.json charl_oos.json summary.json > tables.txt`. Input URLs are in the `oos_panel.py` docstring. Raw files (about 0.5 GB, with owner names) are not committed.

## Process report
- **Engine:** primary pull only. No web search, no sub-agents, no paid source.
- **Pulls:** 21 appraiser files (Lee, Charlotte), 1 Collier page, 2 refused Collier files, 1 Lee monthly file. Compute: about 3 minutes.
- **Lesson:** the 11/30 session did not keep its Collier download, and Collier allows one per file per day, so this run lost Collier. Keep raw county files outside the repository between sessions.
- **Not done:** Collier; the within-building test; Sarasota and Manatee forward snapshots.
