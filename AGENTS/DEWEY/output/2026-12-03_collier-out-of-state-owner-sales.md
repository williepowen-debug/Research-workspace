# Collier joins Lee and Charlotte: Canadian-addressed owners against US out-of-state owners, sale rates 2017 to 2026, and the forward measure
**Date:** 2026-12-03, 10:55–11:15 ET (`date`) | **Mode:** Thesis | **Commission:** WQ-787 lead 2 (Will 2026-11-30 22:28 ET, "go on 2 and 3"), DOCKET line 1349, Collier leg; DEWEY session spawned by PROME `prome-58` on the desktop | **Confidence:** High for Collier counts (county appraiser files, one download each today); the method is the author's own and **author-tested only, not independently read**.
**Pre-registration:** `research/2026-12-02_collier-out-of-state/PREREG_COLLIER.md` (commit `fc5625a02a`, 2026-12-02 08:38 ET, before any Collier rate), under the parent `research/2026-12-01_out-of-state-comparison/PREREG.md` (`95407aec0a`). **Parent report (Lee, Charlotte):** `output/2026-12-01_canadian-vs-out-of-state-owner-sales.md`.

## Key finding
- **Collier agrees with Lee and Charlotte on the 2025 period.** From October 2024 to September 2025, Collier's Canadian-addressed owners sold at **5.97%** (236 of 3,953 homes) while US owners with a mailing address in another state sold at **3.95%** (2,178 of 55,152), *below* their 4.09% of the year before. The pre-registered test reads **"Canadian-specific"** on both bases (D = 1.66 main, 1.53 post-boom), and again with companies removed.
- **2026 is again mixed.** October 2025 to September 2026: Canadian 5.76%, out-of-state 4.72%. Canadian-specific on the main base (D = 1.34), mixed on the post-boom base (D = 1.24, out-of-state rate up 10%). This is the same shape as Lee (on the threshold) and Charlotte (mixed).
- **Size, three counties, 2025 period:** Canadian sales above the out-of-state rate: **Lee 195 (±43), Charlotte 42 (±21), Collier 80 (±30); about 317 together.** Adjusted for each county's normal Canadian/out-of-state gap: about 284 (main bases) or 231 (post-boom bases). Roughly 1% of the three counties' sales.
- **What it does to the Lee and Charlotte finding: it CONFIRMS the 2025 reading in a third county**, measured a different way (who bought on the last deed, not the tax roll), with the same answer. **It does not settle 2026, the cause, or anything on the east coast** (below).

## Three-county table, all residential parcels, all owners
Cells: **homes held at the start of the period / qualified sales in the period / rate**. Period = October to September. Lee and Charlotte from the parent report (`research/2026-12-01_out-of-state-comparison/tables.txt`); Collier from `research/2026-12-02_collier-out-of-state/tables.txt` [PRIMARY: Collier County Property Appraiser `int_sales_csv.zip`, `int_parcels_csv.zip`, `int_values_rp_history_csv.zip`, files dated 2026-12-03, downloaded 2026-12-03 10:55 ET; DEWEY computation].

| County, period | Canadian | Other foreign | US, other state | All non-homestead | Canadian ÷ US other state |
|---|---|---|---|---|---:|
| Lee, Oct 2023–Sep 2024 | 7,099 / 296 / 4.17% | 2,387 / 114 / 4.78% | 84,194 / 3,089 / 3.67% | 4.11% | 1.14 |
| **Lee, Oct 2024–Sep 2025** | 7,015 / 470 / **6.70%** | 2,276 / 121 / 5.32% | 84,103 / 3,298 / **3.92%** | 4.23% | **1.71** |
| Lee, Oct 2025–Sep 2026 | 6,705 / 420 / 6.26% | 2,213 / 119 / 5.38% | 85,366 / 3,655 / 4.28% | 4.40% | 1.46 |
| Charlotte, Oct 2023–Sep 2024 | 1,900 / 96 / 5.05% | 424 / 26 / 6.13% | 21,133 / 913 / 4.32% | n/a in parent table | 1.17 |
| **Charlotte, Oct 2024–Sep 2025** | 1,871 / 115 / **6.15%** | 397 / 22 / 5.54% | 22,185 / 866 / **3.90%** | n/a | **1.58** |
| Charlotte, Oct 2025–Sep 2026 | 1,799 / 146 / 8.12% | 394 / 33 / 8.38% | 23,387 / 1,377 / 5.89% | n/a | 1.38 |
| Collier, Oct 2023–Sep 2024 | 3,954 / 165 / 4.17% | 3,588 / 131 / 3.65% | 54,059 / 2,210 / 4.09% | 114,860 / 5,337 / 4.65% | 1.02 |
| **Collier, Oct 2024–Sep 2025** | 3,953 / 236 / **5.97%** | 3,402 / 140 / 4.12% | 55,152 / 2,178 / **3.95%** | 115,316 / 5,113 / 4.43% | **1.51** |
| Collier, Oct 2025–Sep 2026 | 3,787 / 218 / 5.76% | 3,188 / 177 / 5.55% | 56,114 / 2,649 / 4.72% | 115,742 / 5,869 / 5.07% | 1.22 |

Collier's longer history (2017–2026, all periods in `tables.txt`): its Canadian ÷ out-of-state ratio ran **0.73 to 1.03** in every period from October 2016 to September 2024. **1.51 is the highest in ten periods.** Collier's Canadians normally sell *less* often than out-of-state owners (base mean 0.91, against Lee's 1.13), which is why D is higher in Collier than the raw ratio suggests.

## Pre-registered verdict, Collier
| Period | Base | D | L_US | Reading | Excess (simple) | Base-adjusted | ZIP × type × value-tier matched |
|---|---|---:|---:|---|---:|---:|---:|
| 2025 | 2020–24 (main) | 1.66 | 0.61 | **Canadian-specific** | 80 ±30 | 94 | 80 (156.4 expected, 236 actual) |
| 2025 | 2023–24 (post-boom) | 1.53 | 0.92 | **Canadian-specific** | 80 ±30 | 82 | 80 |
| 2026 | 2020–24 | 1.34 | 0.73 | Canadian-specific | 39 ±29 | 55 | 35 |
| 2026 | 2023–24 | 1.24 | 1.10 | **Mixed** | 39 ±29 | 42 | 35 |
| 2025, companies removed | main / post-boom | 1.72 / 1.55 | 0.61 / 0.94 | Canadian-specific | 82 | 92 / 77 | not run |

Rule (parent pre-registration): Canadian-specific if D ≥ 1.30 and L_US ≤ 1.15; absentee-wide if D < 1.15; mixed otherwise. D = (Canadian ÷ out-of-state rate) ÷ its base mean; L_US = out-of-state rate ÷ its base mean.

## The rival (every absentee owner sold more), tested in Collier
| Test | Collier 2025 period | Reading |
|---|---|---|
| Out-of-state US rate vs prior year | 3.95% vs 4.09% | Did not rise |
| All non-homestead; Florida non-homestead | 4.43% vs 4.65%; 4.84% vs 5.26% | Did not rise |
| Every large origin state (NY, OH, MI, IL, MN, MA, PA, NJ) | 3.05% to 4.61%; Minnesota highest (91 of 1,976) | None moved like Canada |
| Canadian homes matched to out-of-state owners in the same ZIP, type and value tercile | 156.4 expected, 236 actual; **base year 2024: 165.1 expected, 165 actual** | Location, type and price tier do not explain it |
| Condos / houses, Canadian ÷ out-of-state | 1.50 (138 of 2,622 vs 1,336 of 37,997) / 1.38 (85 of 1,171 vs 775 of 14,787) | In both types |
| Storm-damage field | Collier's files carry none | **Not tested** (pre-registered) |

## Checks (pre-registered; reported, not used to change the result)
1. **Reproduction of the 11/30 Collier table:** calendar 2025, 3,945 Canadian-held homes and 259 sales, against 3,947 and 259 on 11/30. Reproduces (two homes' difference from files updated since 11/28).
2. **Calibration of the deed address against today's owner address** (homes whose current owner shares a name with the last buyer): out-of-state owners recorded as Florida on the deed, 312 of about 56,000 (0.6%); the reverse, 430 (0.8%). The out-of-state group is not biased by this leak in any material way. **But 1,070 current Canadian-address owners carry a deed classed "other foreign", against 3,608 classed Canadian (about 23% missed)**, matching the 11/30 finding (24%). So Collier's Canadian group is about three-quarters of Collier's Canadian owners, and the other-foreign group holds some Canadians. If those Canadians also sold more, the Canadian excess is understated and the other-foreign rise (3.65% → 4.12%) is partly Canadian.
3. **Test slice before the run:** 1% of parcels (IDs ending 07), counted by an independent hand script: 190 Canadian-held homes, 5 sales, identical to the run script.

## What this does to the Lee and Charlotte finding
**Confirms, for October 2024 to September 2025.** Three Gulf counties, two kinds of record (roll panels; deed chain), one answer: US out-of-state owners sold at or below their usual rate while Canadian-addressed owners sold about 50–70% more often. Why "confirms" and not more:
- **Not fully independent.** Same author, same definitions, same storm season, neighbouring counties. It rules out a Lee-and-Charlotte data artefact; it does not rule out a shared Gulf-coast cause that hit Canadians harder.
- **2026 is not confirmed anywhere.** All three counties read mixed or on the threshold.
- **Cause is not tested.** A Canada-side cause (exchange rate, cross-border politics, health cover) and a stronger Canadian reaction to the same storms both fit these files.
- **East coast unmeasured.** Broward and Palm Beach hold most of Florida's Canadian-addressed homes; nothing here reads across to them.

## Forward measure: Lee's monthly parcel file
| Item | Fact |
|---|---|
| What | Lee County Property Appraiser full parcel extract: one tab-delimited row per parcel (111 fields), with current owner, mailing address (`OwnerState`, `OwnerCountry`), use code, last four sales with date, price and qualification code, just value, homestead |
| Where | `https://www.leepa.org/TaxRoll/ParcelData/LCPA_Parcel_Data_TXT.zip`, free, no account; one file replaced each month |
| Latest | Published 2026-12-01 12:07 GMT (94 MB, member `LCPA2611.txt`). **Saved today, off-repo** (`~/dewey_data/lee_monthly/`, sha256 `456ea42c…07de`). Content: 400,425 residential parcels, 6,403 with `OwnerCountry` = CANADA (6,418 in the November file); sales dated September 2026 1,883, October 1,565, November 29 |
| Next file | About **2027-01-01** (files dated 11/01 and 12/01: monthly on the 1st) |
| How it reads | Take homes whose owner is Canadian (or US other state) in one month's file; in later files count those whose owner name changed with a new qualified sale; divide by the starting stock. Recording runs four to six weeks behind, so a month is complete about two files later. **First complete monthly read: December 2026 sales, from the 2027-02-01 file.** The November file (downloaded 11/30 on the laptop) is not on this machine; whether the laptop kept it is UNKNOWN. If it did, a November-to-December read is possible now |

**Reading rule, proposed by DEWEY (not registered):** use a rolling three-month Canadian ÷ out-of-state exit ratio, Lee, because one month holds only about 35 Canadian sales (±33%); three months hold about 100 (±20%).
- **Continuing:** ratio at or above **1.46** (Lee's October 2025–September 2026 level) through the February–June 2027 selling season; **1.6 or more** reads as a second wave like spring 2025.
- **Fading:** ratio at or below **1.28** (Lee's post-boom base, the mean of the periods ending September 2023 and 2024).
- **Between 1.28 and 1.46:** cannot say yet.
- ⚠️ MARCO and CORAL recommended (12/01–12/02) **not** adopting this owner-exit series as a recurring read. This section names the measure as the row asks. It does not build it, and starting monthly reads is their call and Will's.

## Investment implication
**None.** About 317 extra sales across three counties over a year is about 1% of their sales, made at market prices (11/30 report), with Canadian buying up 13% in Jan–Sep 2026. The period ended over a year ago and 2026 is mixed. No price, credit or insurance series moves on this. The 11/30 TERRY read (no card) stands; no new TERRY packet.

## Counter-evidence and limits
- Canadian buying held up (eight counties, Jan–Sep 2026 +13%, 11/30 report): exits are partly refilled.
- Collier's Canadian group misses about 23% of Canadian owners (check 2). The direction is toward understating the excess, not inventing it.
- Collier's exit is any qualified deed (at least $10,000) in the period. Lee and Charlotte need an owner-name change too. A rate level is therefore not comparable across counties; the within-county ratio is.
- Homestead history starts in tax year 2022, so Collier's non-homestead groups exist only from the period ending September 2023.
- Current use code applied to past periods (11/30 limit). Deeds recorded after the file date (sales through late November) are missing at the end of the 2026 period, in every group alike.

## Method (short)
- **Script:** `research/2026-12-02_collier-out-of-state/collier_oos.py`, drafted 12/02 and **revised today before any rate was read** to match the pre-registration in three places: (1) value terciles county-wide over every residential home in stock (the draft used only Canadian and out-of-state homes); (2) match groups condo / house / other (the draft split co-ops and mobiles); (3) calibration restricted to homes whose owner still matches the last buyer. It also has one fallback the pre-registration does not name: matching by type only when a ZIP and type has no out-of-state homes. It was **never used** (0 homes in every period). The parent's own fallback (ZIP × type, no value tier) covered 0 to 3 Canadian homes a period.
- **Run:** `python3 -I collier_oos.py <sales dir> int_parcels.csv <value-history dir> collier_oos.json`, then `python3 -I collier_tables.py collier_oos.json summary.json > tables.txt`. Input URLs are in the script docstring; hashes in `SHA256SUMS_inputs.txt`. Raw files (with owner names, about 830 MB unzipped) are kept off-repo at `~/dewey_data/collier_2026-12-03/` on the desktop.
- **Labels:** IMPLEMENTED · TESTED (slice hand-count; reproduction of 11/30) · **NOT INDEPENDENTLY VERIFIED.**

## References
- [PRIMARY] Collier County Property Appraiser, data downloads: https://www.collierappraiser.com/Main_Data/DataDownloads.html (`int_sales_csv.zip` sha256 `7c12e835…1115`, `int_parcels_csv.zip` `eecc2eea…239f`, `int_values_rp_history_csv.zip` `311361fa…202c`; downloaded 2026-12-03 10:55 ET)
- [PRIMARY] Lee County Property Appraiser parcel extract: https://www.leepa.org/TaxRoll/ParcelData/LCPA_Parcel_Data_TXT.zip (December 2026 file, downloaded 2026-12-03)
- Parent and source reports: `output/2026-12-01_canadian-vs-out-of-state-owner-sales.md`, `output/2026-11-30_canadian-owner-sales-florida.md`

## Process report
**Searches run:** none; primary pull only (4 Collier requests: the page and one per file, each through Google Drive's "too large to scan" button; 1 Lee header check and 1 Lee download). No sub-agents, no spend.
**Data gaps:** a storm-damage field for Collier; the Lee November monthly file on this machine.
**Source frustrations:** none today. Collier did not refuse; its one-download-per-file-per-day limit was respected.
**Confidence in findings:** High on counts; the verdict is the author's, unread by anyone else.
**If I had more time/tools:** an independent reader on `collier_oos.py`; the within-building condo test named in the parent report.
**Suggestions:** keep raw county files off-repo between sessions (done today: Collier and Lee December both kept).
