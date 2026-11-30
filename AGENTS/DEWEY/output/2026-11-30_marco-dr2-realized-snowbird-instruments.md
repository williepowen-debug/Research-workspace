# MARCO-DR-2: instruments that could measure Canadian snowbirds actually present in Florida, ranked and tested
**Date:** 2026-11-30 (research 13:57–14:2x ET) | **Mode:** Thesis | **Commission:** MARCO-DR-2 (MARCO prompt 2, `AGENTS/MARCO/research/DEWEY_PROMPTS_2026-07-31.md`), run on Will's word 2026-11-30 13:52 ET (WILL_QUEUE 780; DOCKET row dated 2026-12-04). Session `dewey-dr2-2026-11-30-51110cc6`. | **Confidence:** High on availability, lag and the latest readings verified below. Low on any single instrument being a clean measure of Canadian *presence*: none exists free.

## Key finding
1. **No free public instrument counts Canadians present in Florida.** The data that would do it exists in three places, all closed:
   - **Statistics Canada's National Travel Survey** asks every respondent which US states they slept in and for how many nights. The free microdata drops the state and codes only "United States", so Florida is reachable only by a paid custom table.
   - **Florida AHCA hospital records** carry the patient's country of residence for every emergency-room visit. The file is sold under a data-use agreement.
   - **IRS Form 8840** filings (the snowbird residency form) are not published in aggregate as far as this run found.
2. **The best free instrument is one MARCO already downloads.** The federal T-100 flight file MARCO pulls for *seats* also carries *passengers* on every Canada→Florida flight:
   - **Coverage:** Florida-specific, monthly, back decades, published about 73 days after the month.
   - **Last winter** (Nov 2025–Mar 2026): **1,256,417 passengers, −14.50%** against the winter before. Canada→all-US fell **−11.01%**, so Florida fell harder.
   - **Latest month:** August 2026, 117,879 passengers, **−3.1% YoY / −19.4% vs August 2024**.
   - **First reading of this season:** November 2026, due about **2027-02-11**.
3. **County tourist-tax receipts are reachable monthly, but they are insensitive to Canadians.**
   - All six county series ran **+3.5% to +18.6% in Jan–Mar 2026** while Canadian visitors to Florida fell about 12.5% (Visit Florida's first Q1 estimate, ~1.05M vs ~1.2M [NEWS]; DR-1 found Q1 later revised to 958K, a deeper fall). Owners staying in their own homes are outside the tax.
   - **Broward's monthly series, which MARCO's open forecast TOUR-06 grades on, is reachable** in Visit Lauderdale's council papers. MARCO recorded it on 10/25 as having no verified monthly table. Latest: June 2026, **+8.9%**.
4. **No reachable series yet covers the 2026-27 season.** The earliest realized readings (Visit Florida Q4, the Lee survey's Oct–Dec quarter, T-100 November) all land in **mid-February 2027**. The only reads in hand are pre-season:
   - StatCan October: Canadian-resident car return trips −29.0% and air −19.6% vs October 2024.
   - Visit Florida Q3 2026: about −2.8% YoY [NEWS].

## What changed in the question since July 2026, and what I changed
| Change at MARCO since 2026-07-31 | Effect on prompt 2 | What I did |
|---|---|---|
| The $600M–$1.2B "winter 2026-27 snowbird hole" was **formally retracted** after DR-1 (`KB-MARCO-CAN-52`, 10/28) | The prompt's "most dated forward claim" no longer exists. What still needs a realized measure: TOUR-06 (Broward tourist tax turns negative in a month by Q1 2027, 70%), `ID-01` (land leg falling faster than air), VX-1.04 (FL airports) | Ranked instruments by what they can grade **now**: TOUR-06 and a Florida-vs-national comparison. Dropped the dollar framing |
| MARCO now pulls **BTS T-100 international segments (FJE)** for seats (`KB-MARCO-IVF-44`, 10/14) | Passengers on the same rows are a field, not a new source | Pulled and tested it (table rank 1), with a carrier-month hole check |
| DR-1 delivered the **property-roll owner floor**: 48,107 Canadian-addressed homes in 8 counties. It also established that Visit Florida counts and tourist tax both **exclude owner-snowbirds** | The "county property rolls" leg is answered: annual ownership, not presence | Kept as one row, no re-pull; the 2027 rolls give the first trend |
| `ID-01` IDENTIFIED (11/16): Canadian **land** returns falling faster than air (Oct −28.97% vs −19.63%, 2-yr) | A Florida air-passenger measure misses drive-down snowbirds, the faster-falling leg | Added border-port and Georgia-line traffic counts, and said what each misses |
| MARCO's WQ-776 B **Sanford/Daytona airport baseline** (today) for the flood | A different question | Flood note below; no duplication |

Added to MARCO's list: mobile-phone location data, RV-park REIT disclosures, AHCA hospital records, Florida deaths, the Census seasonal-vacancy count and Visit Florida welcome-centre logs. Snowbird associations are cut to one line: they measure stated intent.

## Ranked table (usability for a realized, Florida-specific Canadian measure)
"First season read" = when the first figure covering Dec 2026–Mar 2027 could exist. Lags are as observed today.

| # | Instrument | Free / paid | Cadence · lag | Geography | What it actually counts | History | Latest observation (date, source) | First season read |
|---|---|---|---|---|---|---|---|---|
| 1 | **BTS T-100 Intl Segment (FJE), Canada→FL passengers** | Free; scripted form POST | Monthly · ~73 days | **Each FL airport** (FLL, MCO, MIA, TPA, RSW, PBI, SRQ, JAX, SFB, MLB carried traffic) | Passengers on nonstop scheduled flights from Canada, **all residencies**; no stay length | 1990 onward (pulled 2024–26) | **Aug 2026: 117,879, −3.1% YoY, −19.4% 2-yr. Winter 2025-26: 1,256,417, −14.50%** (US −11.01%). FL share of Canada→US 23.9% → 23.0% [PRIMARY, DEWEY pull 13:58 ET] | **Nov 2026 ≈ 2027-02-11; Dec ≈ 03-11; Mar 2027 ≈ mid-June 2027** |
| 2 | **County visitor-tracking surveys with a Canada count** (Downs & St. Germain: Lee quarterly; Charlotte) | Free PDF | Quarterly · ~5–6 weeks | County | Survey estimate of visitors by origin, incl. day-trippers and people staying with friends. Owners in their own homes probably excluded (INFERRED) | Lee to at least 2023 | **Lee Apr–Jun 2026: 38,820 Canadians (3.9%) vs 5.5% a year earlier (~−18%); Jan–Mar 2026: 41,170 (4.1%) vs 39,100 (5.0%)**. Charlotte Jan–Mar 2026: Canada 3.0% [PRIMARY, leg C/B read] | Oct–Dec 2026 ≈ mid/late Feb 2027; Jan–Mar 2027 ≈ May 2027 |
| 3 | **Visit Florida quarterly Canadian visitors** | Free headline (studies behind partner login) | Quarterly · ~7 weeks (Q3 out ~11/17) | Florida | Person-trips; **excludes owner-snowbirds**; heavily revised | 2010s onward | **Q3 2026 ≈ 561,000, −2.8% YoY; Jan–Sep 2026 −12.9%** [NEWS: WLRN 2026-11-17; Orlando Weekly]. Not read at Visit Florida | Q4 2026 ≈ mid-Feb 2027; Q1 2027 ≈ mid-May 2027 |
| 4 | **StatCan Frontier Counts** (24-10-0053; monthly leading indicator) — MARCO's existing read | Free | Monthly · ~10–12 days | Canada-wide; Canadian residents | Return trips by car/air; duration only same-day vs overnight (no 31+-day band; vehicle length of stay dropped in the 2022 redesign) | Decades | **Oct 2026: car −29.0%, air −19.6% vs Oct 2024** [NEWS: Skift 2026-11-12, relaying StatCan; matches MARCO's own −28.97 / −19.63] | Nov ≈ Dec 10–12; Dec ≈ mid-Jan 2027 |
| 5 | **County tourist development tax monthlies** | Free (Broward only via council papers) | Monthly · 32–47 days | County | Tax on rentals of ≤6 months, **all visitors**, nominal dollars. **Owners in their own homes and leases >6 months are outside it** (F.S. 125.0104(3)(a)1; 212.03(4)) | Varies; Palm Beach since FY1998 | **Broward Jun 2026 $9,287,011 (+8.9%)** [PRIMARY, DEWEY-verified]. Palm Beach Sep stays +12.69%. Lee Sep +21.7%. Sarasota Aug +9.4%. Charlotte Sep +20.6%. Pinellas Jul +18.23%. Collier Sep +22.6% (FGCU, real SA) | Dec 2026 stays ≈ mid-Jan to mid-Feb 2027; Broward public only at the next council meeting |
| 6 | **Equity LifeStyle (ELS) seasonal RV rent**; Sun Communities transient RV | Free (SEC 8-K) | Quarterly · ~3 weeks | **Company-wide** | Rent on 1–6-month RV leases (9,800 seasonal sites), dollars; Canadian reservation pace sometimes in release text | Long | **ELS core seasonal: 9M 2026 $35.1M vs $40.1M (−12.6%); Q3 $5.8M vs $6.2M (−4.4%)** [PRIMARY: 8-K Ex 99.1 filed 2026-10-21, DEWEY-read]. Q3 2025 release: Canadian seasonal pace "−40%" [via newswire] | Q4 2026 release ≈ late Jan 2027 (reservations for the season) |
| 7 | **BTS/CBP border crossings by port** (data.bts.gov keg4-3bc2) | Free API | Monthly · ~3 weeks (Oct posted by 11/23) | Each northern port | Inbound crossings into the US, **all residencies** — catches southbound snowbirds in Oct–Nov, mixed with returning Americans | 1996 onward | **Oct 2026 personal-vehicle passengers 3,123,999: +6.92% YoY, −14.58% vs Oct 2024. Champlain NY −21.4%, Buffalo −13.0%, Port Huron −14.5%, Detroit −1.2% (2-yr)** [PRIMARY, DEWEY pull] | Nov 2026 ≈ late Dec 2026 |
| 8 | **University of Toronto "Mapping Tariffs"** (Cuebiq phone data) | Free CSV | Daily rows · **stopped 2026-03-31, no update schedule** | 19 FL metros | Canadian-home devices' trips into US metros ÷ that day's total Canadian devices (a rate) | Apr 2024–Mar 2026 | **Dec 2025–Mar 2026 vs a year earlier: FL metros −69.9%, US ex-FL −57.2%; FL share 12.6% → 9.2%** [INSTITUTIONAL; DEWEY recomputed] | None unless updated |
| 9 | **FL DOR property rolls (NAL)**, Canadian owner mailing address (DR-1) | Free | Annual (final rolls Oct) | Parcel / county | Ownership stock, not presence | 2026 only on portal | 48,107 improved homes, 8 counties, Jan 1 2026 values (DR-1) | 2027 final rolls ≈ Oct 2027 (first trend) |
| 10 | **Census ACS B25004**, units vacant "for seasonal, recreational or occasional use" | Free | Annual · ~9 months | State; 46 FL counties | Housing units (all origins), averaged over year-round interviews | 2005 onward | **FL 2025: 649,648 ±20,640 vs 2024: 741,429 ±18,938 (−12.4%)** [PRIMARY, DEWEY-verified]. **Direction ambiguous** (below) | 2026 1-year ≈ Sept 2027 |
| 11 | **StatCan NTS public microdata** | Free | Annual · ~20 months | **US only** (state dropped) | Canadian-resident trips with nights (0–334) and spending; a ≥90-night-US-trip proxy is possible | 2018–2024 | 2024 file released 2026-09-22 (Borealis) [PRIMARY, leg A] | 2026-27 season ≈ 2028–29 |

**Paid, account or request — ranked, not obtained:**

| Instrument | Why it matters | Blocker |
|---|---|---|
| **StatCan custom tabulation of NTS nights in Florida** | The only direct, Canada-wide count of Canadian person-trips and nights in Florida. The questionnaire collects state and nights per state (`VSI_Q05AA–JB`) | Paid custom request; small sample of long stays |
| **AHCA hospital limited data set** (`PTCOUNTRY`, ISO country of residence) | Canadian ED and inpatient visits by facility county and quarter, back to 2010 | Purchase plus a data-use agreement; ~6–9 month lag; snowbirds giving a Florida address are coded Florida |
| USPS change-of-address | Temporary forwarding by ZIP | Paid subscription; Canadians largely cannot forward Canadian mail through USPS (INFERRED) |
| AirDNA / Key Data | Rental occupancy | Paid; no guest origin found |
| Placer.ai | — | US-only panel; **cannot see Canadian phones** [PRIMARY, Placer's own disclaimer] |

**Not published / no count exists:**
- **IRS Form 8840:** SEARCH-NOT-FOUND (SOI Pub. 6186, SOI, TIGTA and GAO searched). A FOIA request is the only route.
- **Provincial health plans (OHIP, RAMQ, MSP, AHCIP):** no filing is required for a normal snowbird absence, so no count exists. Claims statistics are national and stale (Alberta US patients: 3,426 in FY2019-20, 296 in FY2020-21, nothing posted after the 2021-22 edition). RAMQ is UNREACHED (403).
- **CLHIA travel line:** not found.
- **Canadian Snowbird Association:** no survey or membership count.
- **Snowbird Advisor:** intent survey (~70% planned to winter in the US in 2025-26, vs 82%); the 2026-27 survey is due "end of Nov or early Dec".
- **RBC Consumer Spending Tracker:** measures spending in Canada only.
- **Visit Florida welcome centres:** no origin recorded (I-75 centre 2025: 430,161, −18%).
- **FDOT Georgia-line counters (I-75 #0112, I-95 #0132):** no plate origin.
- **Florida recorded-minus-resident deaths:** a net figure with no country (2019: +2,754). CDC WONDER excludes non-US residents.
- **DOR Form 10, kind code 39:** gross sales of lodging businesses, too lumpy (Broward Feb +43.9%, Sep −33.3%).

## Counter-evidence: why each top instrument may not measure what it seems to
- **T-100 passengers (rank 1):**
  - It counts everyone on Canada→Florida nonstops, Americans included. The return flow is about the same size: FL→Canada was 248,850 in Jan 2026 against 244,637 the other way.
  - It misses Canadians who connect through a US hub, which then shows as Canada→Atlanta.
  - It misses those who fly to Plattsburgh or Buffalo and drive, and those who drive down. **The drive leg is the one falling fastest (`ID-01`).**
  - **Carrier-month holes.** A carrier filing missing for a whole month reads as zero, with no error. Air Canada June 2026 is zero (the known hole). Air Transat's zero from July 2026 is its real US exit. The Nov–Mar winters checked clean.
- **Florida falling harder than the US is a smaller effect than the phone data implies.**
  - On official air passengers, Florida −14.5% vs US −11.0%: a 3.5-point gap.
  - The phone panel shows 69.9% vs 57.2%, but its whole-US decline (−58.8%) is about five times the official air figure. Use the phone data's direction, never its size.
- **Tourist tax:**
  - Owners are outside it.
  - Canadians are 3–5% of visitors in Lee and Charlotte.
  - Receipts are nominal: Charlotte room rates fell 13.0% while room nights rose 6.1%.
  - Hurricane rebound bases distort the comparison (Lee after Ian; Milton in October 2024).
  - Platforms remit (Airbnb $50.8M across six west-coast counties).
  - Filing timing: Collier lets winter rentals file once, in March.
  - **The winter-weak / summer-strong pattern that would signal a Canadian shortfall also appears in Seminole, the low-snowbird control county (−9.7 points).** So that pattern is not specific to snowbirds.
  - **For TOUR-06:** Broward winter 2026 ran +13% to +16% while Canadians fell. A flip to negative would require a domestic or overseas fall, not a Canadian one alone.
- **Lee survey:** small sample (967 surveys in Q1 2026). The Canadian count is the survey's share times total visitors, not an independent count. Q1 2025 is a hurricane-depressed base.
- **ELS:** company-wide. Seasonal rent also moves with pricing and with sites converted to annual leases. The Q3 2026 release carries no Canadian wording.
- **ACS seasonal vacancy:** a unit occupied more than 2 months at interview counts as *occupied*. So **fewer snowbirds could raise the vacancy count**, and sales or year-round conversion could lower it. The −12.4% does not sign the snowbird story either way.
- **Border crossings:** US residents dilute the count. In October the BTS 2-yr change (−14.58%) is about 14 points milder than StatCan's Canadian-resident car leg (−29.0%).

## The flood question (WQ-776 B, a different question)
- **County tourist tax is faster and county-specific.**
  - **Volusia** publishes by stay month about 33 days later: September 2026 tourist tax $834,829, +13.53% [PRIMARY].
  - December 2026 stays would be readable around early February 2027, about five weeks before the airport read (3/12).
  - Seminole's series appears only in quarterly council booklets.
- **But the sign is ambiguous.** Displaced residents, insurance adjusters and recovery crews fill hotels after a flood, so lodging tax can *rise*. A null or a rise would not mean no damage.
- **None of this run's instruments is a clean flood gauge.** County sales-tax gross sales (DOR Form 10) and reemployment claims by county are candidates leg C named but did not test.
- **CORAL** owns the flood counties; Volusia/Seminole tourist tax is its call to adopt or ignore.

## Source quality assessment
- **Strong (primary, DEWEY-pulled or verified at the document):**
  - BTS T-100 passengers and BTS border crossings.
  - ELS 8-K exhibit.
  - Broward June tourist-tax memo.
  - Census ACS B25004.
  - F.S. 125.0104 / 212.03 text (leg B).
- **Medium:**
  - The other county tourist-tax monthlies (primary PDFs/tables read by leg B; not re-read by DEWEY).
  - Lee and Charlotte surveys.
  - NTS codebook findings (leg A at Borealis).
- **Weak:**
  - Visit Florida Q3 2026 (news only, and one outlet's Q3 baseline conflicts).
  - StatCan October (news relay, though it matches MARCO's own pull).
  - Sun Communities figures (secondary sources conflict).
  - Every "Canadian share of RV revenue" figure (call-transcript secondaries).

## References (accessed 2026-11-30 ET)
- [PRIMARY] BTS TranStats T-100 International Segment, All Carriers (FJE): `https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=FJE&QO_fu146_anzr=Nv4%20Pn44vr45`.
  - Form POST: cboGeography=Canada, cboYear=2024/2025/2026, cboPeriod=All; fields SEATS, PASSENGERS, UNIQUE_CARRIER, ORIGIN, ORIGIN_COUNTRY, DEST, DEST_COUNTRY, YEAR, MONTH, CLASS.
  - Default curl client, no key; "Latest Available Data: August 2026".
  - Derived monthly table: `AGENTS/DEWEY/research/2026-11-30_marco-dr2/t100_canada_to_florida_passengers.tsv`; zip hashes in `sha256.txt` there.
- [PRIMARY] BTS Border Crossing Entry Data, Socrata `https://data.bts.gov/resource/keg4-3bc2.json` (rows updated 2026-11-23). Saved responses in the same folder.
- [PRIMARY] ELS 8-K Ex 99.1, 2026-10-21: `https://www.sec.gov/Archives/edgar/data/895417/000162828026066614/elsex9913q26.htm`. Investor presentation 8-K 2026-11-16 (no Canadian wording).
- [PRIMARY] Broward TDT June 2026 memo (2026-08-07): `https://assets.simpleviewinc.com/simpleview/image/upload/v1/clients/ftlauderdale/GFLCVB_Revenue_Report_Reporting_Period_2026_June_460c6b81-ab6c-4c1d-bbd1-ad1b8f312672.pdf`, via `https://www.visitlauderdale.com/about-us/tourist-development-council/meeting-agenda/`.
- [PRIMARY] County tourist-tax tables (read by leg B):
  - Palm Beach: `https://discover.pbcgov.org/touristdevelopment/pages/bed-tax-collections.aspx`
  - Lee: `https://www.visitfortmyers.com/sites/default/files/2026-11/Report%20-%20Tourist%20Tax%20-%20November%202026%20TDC%20-%20September%202026%20Data%20FINAL.pdf`
  - Sarasota: `https://www.sarasotataxcollector.gov/files/docs/ComparisonReport.pdf`
  - Charlotte: `https://bi-public.grantstreet.com/views/CharlotteTourist/Table.csv`
  - Pinellas: `https://pinellastaxcollector.gov/property-tax/tourist-development-taxes`
  - Volusia: `https://www.volusia.org/file/5938/September-2026-Comparison-Report.pdf`
  - Seminole: `https://doorlandonorth.com/wp-content/uploads/2026/08/August-20-2026-TDC-Booklet-compressed.pdf`
  - Collier (FGCU): `https://www.fgcu.edu/cob/reri/dashboard/tourist-tax-revenues`
  - Collier 2027 return form: `https://colliertaxcollector.com/wp-content/uploads/Docs/TTaxReturn2027.pdf`
  - DOR Form 10: `https://floridarevenue.com/dataPortal/Pages/TaxResearch.aspx`
- [PRIMARY] F.S. 125.0104: `https://www.flsenate.gov/Laws/Statutes/2025/125.0104` · 212.03: `https://www.flsenate.gov/Laws/Statutes/2025/212.03`.
- [PRIMARY] Lee DSG reports:
  - Jan–Mar 2026: `https://www.visitfortmyers.com/sites/default/files/2026-05/Report%20-%20DSG%20-%20Lee%20County%20VCB%20Jan-Mar%202026%20Visitor%20Tracking%20Report.pdf`
  - Apr–Jun 2026: `https://www.visitfortmyers.com/sites/default/files/2026-08/Report%20-%20DSG-Visitor%20Tracking%20Apr-Jun%202026.pdf`
  - Charlotte Jan–Mar 2026: `https://assets.simpleviewinc.com/simpleview/image/upload/v1/clients/charlotteharbor/Jan_March_2026_Visitor_Tracking_Report_Charlotte_County_rev__c2e377a5-a488-4748-8f40-bd7d2211f197.pdf`
- [PRIMARY] Census ACS 1-year B25004, Florida: `https://data.census.gov/api/access/data/table?id=ACSDT1Y2025.B25004&g=040XX00US12` (and 2024).
- [PRIMARY] StatCan NTS PUMF on Borealis: `https://borealisdata.ca/dataset.xhtml?persistentId=doi:10.5683/SP4/B6VCDY` (Trip), `…/SP4/3SVP6J` (Visit).
- [PRIMARY] Alberta AHCIP Statistical Supplement: `https://open.alberta.ca/dataset/9edefd3a-29a7-43ce-97ef-a98a107f90da` · AHCA order page and ED/AMB 2023 layout: `https://quality.healthfinder.fl.gov/researchers/order-data/order-note`.
- [INSTITUTIONAL] University of Toronto Mapping Tariffs: `https://mappingtariffs.org/mt/travel/canada-us-visits`; CSV `https://mappingtariffs.org/data/travel/us_normalized_trips_daily.csv` (sha256 81ddfebc…f2f9).
- [NEWS]
  - WLRN 2026-11-17: `https://www.wlrn.org/business/2026-11-17/domestic-travel-and-world-cup-brought-a-slight-uptick-to-tourism-in-florida-during-third-quarter`
  - Orlando Weekly: `https://www.orlandoweekly.com/?p=434886`
  - Skift 2026-11-12: `https://skift.com/2026/11/12/canadian-trips-to-u-s-up-just-3-in-october-as-recovery-slows/`
  - Travelweek (Snowbird Advisor): `https://www.travelweek.ca/?p=186861`

## Process report
**Engine and cost:**
- **Chosen: a targeted deep-dive, not the full `/deep-research` harness (~4M tokens).** The residual after the primary-pull carve-out was source discovery in three clean clusters (Canada-side records, county tourist-tax monthlies, Florida-side presence data), the same shape as DR-1.
- **Primary pulls by DEWEY (the spine):** BTS T-100 FJE (3 years), BTS border Socrata, the ELS 8-Ks on EDGAR, Census ACS, and re-reads of the Broward memo and the phone-data CSV.
- **Three Opus sub-agents, data-return:** about 525K sub-agent tokens in total (159K + 218K + 147K), about 68 web searches, plus 2 of DEWEY's own.

**Data gaps:**
- No free Florida-level count of Canadians present.
- Visit Florida Q3 2026 not read at source.
- Sarasota, Collier, Palm Beach and Pinellas survey Canadian counts unreached (403s).
- Sun Communities 10-Q not opened.
- Utilities, DHSMV and state-park reservations not searched.

**Source frustrations (403, stopped per the blocked-site rule):**
- statcan.gc.ca web pages and odesi.ca (leg A). DEWEY's own StatCan *WDS API* pulls worked on 10/28, so it is an alternative route.
- ramq.gouv.qc.ca, broward.org, paradisecoast.com, visitstpeteclearwater.com, visitsarasota.com, thepalmbeaches.com.
- Census api.census.gov now redirects to a key page; data.census.gov's table endpoint needed no key.

**Confidence in findings:** high that the ranked list is complete for free sources at this budget. Medium that no free Florida count exists (the absences are SEARCH-NOT-FOUND, not proven).

**If I had more tools:** the StatCan Florida custom tabulation (paid) and the AHCA file (paid). Both are Will's call, not proposed here.

**Suggestions:**
- A small `scripts/t100_route_pull.py` (FJE POST, passengers by route with the hole check) would let MARCO or DEWEY re-run rank 1 in seconds. It is a build-gate item, logged in BACKLOG, not built.
- The Lee DSG Oct–Dec 2026 report (~Feb 2027) is the first Florida-county Canadian count of the season.
