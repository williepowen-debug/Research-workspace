# MARCO-DR-3: can labor scarcity from immigration enforcement be seen outside payroll surveys?
**Date:** 2026-11-30 | **Mode:** Thesis | **Confidence:** High on the primary pulls (OFLC, JOLTS, Indeed, NASS); Medium on surveys and disclosures; Low on any 2026 causal estimate (none exists)
**Commission:** MARCO-DR-3 (MARCO `research/DEWEY_PROMPTS_2026-07-31.md` prompt 3), run on Will's word 2026-11-30 13:52 ET (WILL_QUEUE 780; DOCKET row dated 2026-12-04). Session `dewey-dr3-2026-11-30-51110cc6`.
**Basis rule (MARCO's standing warning):** every figure below carries unit, denominator, geography and vintage. The Adverse Effect Wage Rate (AEWR) is never used as scarcity evidence; only offers above the effective floor are.

## Key Finding
**Verdict on MARCO's claim: CHALLENGED in its letter, and the challenge strengthens MARCO's null.** Off-payroll and undocumented workers *can* be observed outside payroll data: a household-survey design (Cox and East, NBER WP 35129, 2026) and phone-location data (Hernandez, SSRN 6759278, 2026) both see them withdrawing from work where arrests surged. A San Francisco Fed letter (2026-05) finds payroll employment moved about one-for-one with unauthorized inflows through March 2025. But every reachable instrument that measures *price* (wages, offered wages, time-to-fill, firm labor cost) shows no break-out in 2025–26. The best wage study finds no wage response. In H-2A farm work, 82% of crop positions filed January to June 2026 were offered exactly the new, lower floor. So the July nulls look like **a real absence of measurable price transmission, not instrument blindness.**

## The split this is framed against (MARCO's files, read 2026-11-30; not re-derived)
| MARCO read | What it measures | State today | Source |
|---|---|---|---|
| `SDL-01` foreign-born labor force YoY | Household survey (CPS) count of foreign-born people in the labor force, any payroll status, if they respond | **NORMAL on the letter**: Sep +206K YoY (first increase); Oct context +842K m/m to 33,121k (no grade). Next gradable print 2026-12-04 (`MAR-29`, 90%). ⚠️ Jan-2026 population controls do not control nativity (`KB-WFD-19`) | MARCO `STATUS.md` L8, L33 |
| Mexico remittances (Banxico) | Count of remittance transactions (not unique senders) and dollars | **CRITICAL**: Sep count 12,577.0k, −6.27% YoY; 2-yr −9.63%; 6-month run ≤−5%. ⚠️ Multi-causal check not passed (average transfer $426, +8.4%; 1% cash excise) | MARCO `STATUS.md` L31 |
| Channel 1 transmission | Wages/costs/prices downstream of the quantity | **UNDEMONSTRATED** after three pre-registered nulls (produce CPI, wage divergence, floor-controlled DID); "no fourth instrument hunt"; reopening evidence = direct observation of affected workers or employer vacancies, offers above the floor, or firm cost disclosures | MARCO `thesis/THESIS.md` § Channel 1 |

For each instrument below, the "split" column says which side it could confirm or break. Almost nothing reachable reaches September to November 2026 on quantity; the price instruments reach 2026 and speak to transmission, not to the split.

## What changed in the question since July (and why)
1. **MARCO's own pre-registered secondary test was never run.** `thesis/PREREG_2026-07-31_floor_controlled_channel1.md` §5 named the H-2A offer premium above the floor; the RESULTS file says "NOT run this session" (mixed pay units). DEWEY ran it (P1), because it is exactly MARCO's named reopening evidence.
2. **The floor itself moved.** A DOL interim final rule (90 FR 47914, effective 2025-10-02) replaced the cancelled farm-survey basis with an OEWS two-skill-level method plus a housing deduction. A federal court held it arbitrary and capricious on 2026-08-26, left it in force, and ordered a new rule by **2026-12-30** (leg C; CRS IF12408; Fisher Phillips). "Offers above the floor" must now be measured against the effective floor = max(AEWR at skill level, state minimum wage), case by case.
3. **MARCO already carries H-2A certifications (`VX-MARCO-H2A-01`) and DOL processing lag/lead/missed-cycle (`H2A-02`).** Leg 3 was narrowed to indicators MARCO does not carry: denials, withdrawals, returned certifications, visas vs certifications, the H-2B lottery, litigation.
4. **The premise was tested, not assumed.** Added: does payroll data in fact see unauthorized workers (SF Fed 2026-05)? Does the household survey still see them (St. Louis Fed 2025-12 on CPS nonresponse)?
5. **LABOR's lane was not duplicated.** LABOR carries total JOLTS (Sep openings 7,523K, hires 5,402K; LABOR `STATUS.md` L49–51), ICE worksite → WARN layoffs (row 11, floor) and the TX/FL construction employment proxy (graded NOT MET, KB-LAB-219). DEWEY used JOLTS *by industry* only, which LABOR does not carry. The November jobs report (2026-12-04) was not read.

## Ranked instruments (by usability for MARCO's question)
| # | Instrument | Free? | Cadence · lag | Occupation · geography | What it actually observes | Sees off-payroll? | Latest observation (vintage) | Split side it could speak to |
|---|---|---|---|---|---|---|---|---|
| 1 | **OFLC H-2A disclosure microdata: offers vs effective floor** (DEWEY P1) | Free | Quarterly cumulative · ~6 weeks | SOC × worksite state × case | Offered hourly wage per certified job, against the modal offer (floor proxy) | No (legal guestworkers) | Jan–Jun 2026 filings: **82.0% at the new floor**; mean crop offer **$17.53 → $14.55 (−17.0%)** vs Jan–Jun 2025 (FY2026 Q4 file, pub. ~2026-11) | Transmission only: no scarcity premium |
| 2 | **Cox and East household-survey design** (NBER WP 35129) | Free (study) | One-off; data to Nov 2025 | Sector · local areas | CPS employment, hourly wage, weekly earnings of likely-undocumented and US-born | **Partly** (respondents incl. undocumented; status proxied) | Likely-undocumented employment **−1.3 pp**; men in high-impact sectors **−3.5 pp**; **no wage effect** for either group (App. Table A1) | Confirms 2025 withdrawal (remittance side); no price |
| 3 | **Phone-location foot traffic at workplaces** (Advan; Hernandez SSRN 6759278) | Paid data; free study | Weekly · study to Feb 2026 | POI type · metro | Device visits to construction sites, warehouses, farms | **Partly** (any device, any status) | Construction POIs **−5.33%**/week in raided metros; agriculture +5.32% (n.s.) | Confirms withdrawal through early 2026; no price |
| 4 | **JOLTS openings ÷ hires by industry** (DEWEY P3) | Free | Monthly · ~5 weeks | Industry (no farms) · national | Employer's unfilled posts vs hiring flow (vacancy-duration proxy) | No (payroll jobs) | 3-mo to Sep 2026 (prelim): construction **0.84** (0.72 a year earlier; 2015–19 mean 0.61); accommodation & food **0.84** (1.19); nondurable mfg **2.20** (1.50); total 1.39 (1.36) | Neither side directly; construction/hospitality show no rising duration; nondurable mfg (incl. meat) rising, undifferentiated |
| 5 | **AGC/NCCER Workforce Survey** | Free | Annual · ~1 month | Trade · region | Firms reporting enforcement effects, incl. subcontractor crews | **Partly** (subcontractor losses) | 2026 (Jul–Aug, 1,830 resp., pub. 2026-09-03): **29%** any enforcement impact; 12% workers left; 16% subs lost workers; delays 42% | 2026 reach; flat vs 2025 (28%) leans to "no worsening" (SDL-01 side) |
| 6 | **Indeed Hiring Lab postings and posted wages** (DEWEY P4) | Free (GitHub) | Daily/monthly · ~2 weeks | ~45 categories · national | Online ads and their posted wages | No | Posted-wage growth Oct 2026 (3-mo YoY): construction 2.96%, food prep 2.77%, personal care/home health 2.49% vs median of 19 sectors 2.61% | No break-out in offered wages |
| 7 | **Dallas Fed TBOS special question** | Free | ~Semiannual | Texas; mfg vs services (excl. construction, ag) | Firms whose hiring/retention of foreign-born workers is affected | Partly | Jul 2026: **14.0%** (Jan 2026: 16.2%) | 2026 reach; easing |
| 8 | **Fed Beige Book** | Free | 8/yr | District, anecdotal | Contact reports | Partly | Nov 2026 (pub. 2026-11-25): **2** immigration mentions, none in scope sectors (Nov 2025: 11) | 2026 reach; fading |
| 9 | **H-2B lottery oversubscription** | Free (CRS, DOL notices) | Semiannual | National | Positions requested at the Jan 1 window vs cap | No | Jan 2026: **162,603** positions vs 33,000 (4.9×); Jan 2020: 3.0× | Demand for legal substitutes; possibly over-filing |
| 10 | **Grower, restaurant, hotel surveys** (CA Farm Bureau/MSU; NRA; AHLA; Fruit Growers News) | Free | One-off/annual | Sector, some state | Self-reported losses | Partly | CA farms: <1% lost workers to direct enforcement, ~15% to fear, ~14% cut production (pub. 2026-02-25) | Weak; self-selected |
| 11 | **NFIB unfilled openings** | Free | Monthly · ~1 week | No industry split in monthly PDF | Owners with openings they cannot fill | Partly | Oct 2026: **36%** SA (Oct 2025: 32%) | General tightness, no immigration question |
| — | Lightcast / LinkUp / ZipRecruiter posting duration | **Paid** | Monthly | Occupation × metro | Time-to-fill by occupation | No | Not obtained (paid) | The one direct time-to-fill instrument; out of reach |
| — | USDA NASS Agricultural Prices "Wage rates" component | Free | Monthly | National | Frozen since the farm-survey cancellation | n/a | **174.4** in Sep 2025, Aug 2026 and Sep 2026 (release 2026-10-30) — do not use | Dead instrument |
| — | Census BTOS | Free | Biweekly | Sector, state | No hiring-difficulty question exists (VERIFIED in Sector.xlsx) | No | — | Not usable |

## DEWEY primary pulls (2026-11-30; free; recipes, no scratch paths)

### P1. H-2A offered wages against the effective floor
Recipe: DOL OFLC `H-2A_Disclosure_Data_FY2024_Q4.xlsx`, `…FY2025_Q4.xlsx`, `…FY2026_Q4.xlsx` (dol.gov performance page; pulled with the session settings of MARCO's `tools/h2a_pull.py`, honest client name; no refusal). Certified and partially certified cases (incl. "(Expired)"), `PER == Hour`, offers $5–$60, deduplicated on CASE_NUMBER. Floor proxy = modal hourly offer within worksite state × SOC × quarter received (groups ≥8 cases), weighted by TOTAL_WORKERS_H2A_CERTIFIED. SOC 45-2092 (crop, nursery, greenhouse farmworkers) = 81.3% of FY2026 certified positions.

| Applications received | Crop workers certified | Share of workers offered above effective floor | Mean premium where above | Median hourly offer |
|---|---|---|---|---|
| 2024 H1 | 207,026 | 0.5% | $1.12 (7.1%) | $16.54 |
| 2024 H2 | 112,420 | 8.0% | $0.74 (4.6%) | $16.08 |
| 2025 H1 | 207,231 | 0.8% | $1.05 (6.0%) | $16.83 |
| 2025 H2 | 128,983 | 14.1% | $3.09 (24.2%) | $15.25 |
| 2026 H1 | 218,110 | 17.6% | $2.85 (22.0%) | $14.00 |
| 2026 H2 (Jul–Sep) | 44,502 | 25.3% | $1.96 (15.3%) | $14.45 |

Effective floor (modal crop offer), filings Jan–Jun 2025 → Jan–Jun 2026: GA $16.08 → $12.27 (−23.7%) · NC $16.16 → $12.78 (−20.9%) · MI $18.15 → $13.78 (−24.1%) · TX $15.79 → $11.81 (−25.2%) · LA $14.83 → $9.59 (−35.3%) · CA $19.97 → $16.90 (−15.4%) · WA $19.82 → $17.13 (−13.6%) · FL $16.23 → $14.00 (−13.7%; Florida's $14 minimum wage binds above the new AEWR; $15.00 from 2026 Q3) · NY $18.83 → $18.75. Cross-check: leg C's published new-floor values match for CA $16.90, WA $17.13 and the 2025 values for CA $19.97, WA $19.82, FL $16.23 (Choices 2026 Q2).

Decomposition, crop positions filed Jan–Jun 2026 (217,959 workers): **82.0% at the new floor**, 13.4% between the new and the 2025 floor, 4.7% at or above the 2025 floor.

Reading: the rise in "share above floor" from about 1% to 18% is created by the floor falling while a minority kept part of the old rate, plus second mass points that look like the rule's Skill Level II (e.g., TX $12.29, MI $17.47: INFERRED, not matched to the published table, which sits on flag.dol.gov, 403). It is not a scarcity premium. Four of five crop positions followed the floor down and certified positions still rose 9.5%. ⚠️ H-2A supply is recruited abroad and elastic: this prices imported farm labor, not the off-payroll domestic market. ⚠️ The court-ordered new rule (due 2026-12-30) and possible back-wage liability could raise the floor retroactively; DOL's September 2026 notice saying no back-pay obligation exists "at this time" was seen only in a search snippet [UNVERIFIED].

### P2. H-2A and H-2B program statistics (OFLC Selected Statistics FY2024–FY2026 Q4 PDFs; microdata for returns and H-2B wages)
| Indicator | FY2024 | FY2025 | FY2026 | Reading |
|---|---|---|---|---|
| H-2A applications received | 22,630 | 24,725 | 24,280 (−1.8%) | flat |
| H-2A positions requested | 391,590 | 415,496 | 448,629 (+8.0%) | demand rising |
| H-2A positions certified | 384,900 | 398,258 | 435,980 (+9.5%) | MARCO's `H2A-01` |
| H-2A denied (share of processed) | 158 | 148 (0.6%) | 162 (0.7%) | no stress |
| H-2A withdrawn | 291 | 954 (3.9%) | 387 (1.6%) | no stress (FY25 Q1 672 a one-quarter spike) |
| H-2A processed timely (≥30 days before start) | — | 98.0% | 97.9% | no DOL bottleneck; MARCO's `H2A-02` lag/missed-cycle leg was ELEVATED through Q3 |
| H-2B applications received | 16,737 | 17,530 | 20,754 (+18.4%) | demand rising |
| H-2B positions requested | 301,881 | 319,205 | 355,550 (+11.4%) | ~5.4× the 66,000 annual cap |
| H-2B positions certified | 243,798 | 232,434 | 266,330 (+14.6%) | |
| H-2B withdrawn (share of processed) | 1,883 (10.7%) | 2,396 (13.6%) | 3,749 (18.1%) | rising; cap/lottery, not proven scarcity |
| H-2B certifications returned (microdata) | — | 351 | 1,343 | employers handing back certifications they could not use |

H-2B certified hourly offers, worker-weighted, FY2025 → FY2026: construction laborers $21.77 → $22.90 (+5.2%) · restaurant cooks $18.30 → $19.16 (+4.7%) · dishwashers $15.36 → $16.05 (+4.5%) · housekeepers $16.36 → $16.94 (+3.6%) · landscapers $18.41 → $18.95 (+2.9%) · meat/poultry trimmers $14.89 → $15.07 (+1.2%). These track the OEWS prevailing-wage floor, reset each July; the case-level prevailing wage is not in the file, so no premium can be computed.
H-2A visas issued ÷ positions certified: **64%** in H1 FY2025 (140,431 ÷ 218,523; Hawaii Dept. of Agriculture citing State and DOL), vs ~82% in FY2024 — consular friction, not scarcity. Monthly State Department issuance: UNREACHED (travel.state.gov 403).

### P3. JOLTS openings ÷ hires by industry (BLS API v1; Sep 2026 preliminary, released 2026-11-03; revises 2026-12-01)
| Industry | 2015–19 mean (sd) | 2024 avg | 2025 avg | 2026 Jan–Sep | 3-mo to Sep 2024 | to Sep 2025 | to Sep 2026 |
|---|---|---|---|---|---|---|---|
| Construction | 0.61 (0.16) | 0.87 | 0.72 | 0.82 | 0.82 | 0.72 | 0.84 |
| Accommodation & food services | 0.88 (0.10) | 1.13 | 1.09 | 0.93 | 1.01 | 1.19 | 0.84 |
| Health care & social assistance | 1.83 (0.12) | 2.08 | 1.95 | 2.10 | 1.91 | 1.82 | 2.12 |
| Nondurable goods mfg (incl. food and meat processing) | 1.28 (0.16) | 1.73 | 1.56 | 1.98 | 1.68 | 1.50 | 2.20 |
| Total nonfarm | 1.15 (0.08) | 1.42 | 1.35 | 1.38 | 1.36 | 1.36 | 1.39 |
Series `JTS{230000,720000,620000,320000,000000}000000000{JOL,HIL}`, SA levels. Ratio = months of hires needed to fill the stock of openings. JOLTS excludes farms; 721000/722000 do not exist in the API.

### P4. Indeed Hiring Lab (GitHub `hiring-lab/job_postings_tracker`, `hiring-lab/indeed-wage-tracker`)
Postings index (Feb 2020 = 100), 2026-11-13 vs 2025-11-14: aggregate SA 106.2 vs 101.0 (+5.2%) · Construction 132.1 vs 125.5 (+5.3%) · Food Preparation & Service 98.3 vs 98.5 (−0.1%) · Hospitality & Tourism 85.7 vs 87.6 (−2.2%) · Cleaning & Sanitation +10.3% · Personal Care & Home Health 168.9 vs 148.6 (+13.7%) · Production & Manufacturing 131.2 vs 111.0 (+18.2%). No agriculture category. Posted-wage growth (3-mo avg YoY), Oct 2026 (Oct 2025): construction 2.96% (3.14%) · food prep 2.77% (2.26%) · cleaning 2.69% (2.46%) · personal care/home health 2.49% (3.24%) · production 3.06% (2.70%) · median of 19 sectors 2.61% (2.70%).

## H-2 stress indicators other than certifications (latest values)
| Indicator | Latest | Comparison | Reading |
|---|---|---|---|
| H-2A denial rate | 0.7% of processed, FY2026 | 0.6% FY2025 | no stress |
| H-2A withdrawal rate | 1.6%, FY2026 | 3.9% FY2025, 1.3% FY2024 | no stress |
| H-2A timely processing | 97.9% FY2026 | 98.0% FY2025 | no DOL bottleneck |
| H-2A visas ÷ certified | 64%, H1 FY2025 | ~82% FY2024 | consular friction |
| H-2B withdrawn / returned | 18.1% / 1,343, FY2026 | 13.6% / 351 FY2025 | rising, cap-driven |
| H-2B Jan-window oversubscription | 4.9× (162,603 vs 33,000), Jan 2026 | 3.0× Jan 2020 | demand for legal substitutes |
| H-2B first-half cap reached | FY2027: final receipt 2026-09-04 | FY2026: 2025-09-12 | 8 days earlier |
| Litigation | *UFW v. DOL* (E.D. Cal.): AEWR IFR held unlawful 2026-08-26, remand without vacatur; new IFR due **2026-12-30** | 2024 Farmworker Protection Rule enjoined (17 states), enforcement suspended 2025-06-20; no final rescission found | administrative risk to the floor |
| Debarments (active list) | H-2A 13 starting in 2026; H-2B 12 | 14 / 14 starting in 2025 (expired entries dropped) | not a scarcity measure |
| Shutdown | OFLC halted 2025-10-01 to ~2025-10-31; deadlines extended 33 days | — | friction; no backlog count published |

## Studies (2025–2026), ranked by credibility
| Study | Data (sees off-payroll?) | Method | Finding | Strongest objection |
|---|---|---|---|---|
| Cox & East, NBER WP 35129 (Apr 2026, rev. Jun 2026) [ACADEMIC] | ICE arrests × CPS to Nov 2025 (**partly**) | Event study / DID, surge areas vs others | Likely-undocumented employment −1.3 pp (men in high-impact sectors −3.5 pp); **no pay effect** for likely-undocumented; US-born hourly wage null; "no evidence that employers increase wages to attract U.S.-born workers" (VERIFIED in text); US-born weekly earnings −$22.65* (A1) | CPS nonresponse (non-naturalized respondents −16.6% Jan–Nov 2025); status proxy; demand confound; not peer reviewed |
| Hernandez, SSRN 6759278 (May 2026) [ACADEMIC] | Advan visits to 5.4M POIs, card spend, 5,388 raids to Feb 2026 (**partly**) | Shift-share 2SLS, 100 vs 835 metros | Workplace visits −4.87%, construction −5.33%, agriculture +5.32% (n.s.); spending −6.18% | Media-sourced raid list; pre-trends; instrument exclusion; read via a news-site mirror of the PDF |
| Brookings, Escobari, Seyal & Beach (May 2026; update Sep 2026) [INSTITUTIONAL] | Lightcast city employment (QCEW) (**no**) | Staggered DID, 86 vs 255 cities | Employment −0.73% (−1.48% after 6+ months); construction −2.2% | Cannot separate exit from informality; data end Sep 2025 |
| Wilson & Zhou, FRBSF EL 2026-05 (Feb 2026) [PRIMARY] | Immigration-court flows (**partly**: recent entrants) × payroll | Shift-share across commuting zones | Payroll employment +0.92 to +1.16% per 1% inflow (not different from 1): **payroll does see unauthorized flows** | Covers the border-flow slowdown to Mar 2025, not 2025 interior enforcement |
| Sojourner & Rosenthal (Upjohn summary Jul 2026) [INSTITUTIONAL] | Small-business timekeeping platform (**partly**) | Synthetic DID, Twin Cities vs 49 metros | Employees −2.8%, hours −1.9%; no significant statewide private-sector effect | Union-backed sponsor; 3-month window; no wage rates |
| Howard, Wang & Zhang (ABFER 2025) [ACADEMIC] | ACS, permits, RSMeans union wage index (**partly**) | Secure Communities rollout 2008–13 | Construction wages +4.6% by year 3; new-construction prices +18% | Earlier era; non-random timing; the only credible measured construction wage/cost response |
| Dallas Fed Southwest Economy (Oct 2025) [PRIMARY] | TBOS (**partly**; excludes construction, ag) | Survey | 13% affected; ~40% of affected report absences | Self-report, not causal |
| CA Farm Bureau / MSU (Feb 2026) [INSTITUTIONAL] | 500+ growers (**partly**) | Survey | <1% lost workers to direct enforcement; ~14% cut production | Self-selected; advocacy sponsor |
| Homebase Main Street report (Aug 2026) [INSTITUTIONAL] | Small-business timesheets (**partly**) | Descriptive | Hourly wages +6.2% YoY; employees working −6.3% vs Jan | No enforcement design |
**Null or contrary:** Cox & East (wages null); Wilson & Zhou (payroll sees it); Sojourner & Rosenthal (no statewide effect); Hernandez agriculture (n.s.); Dallas Fed WP 2413 (2024: worksite enforcement raised industry employment and lowered average wages; summary only). **"Cannot be measured":** Kolko (PIIE, Sep 2025: CPS drop "implausibly large"); Bick & Bloodworth (St. Louis Fed, Dec 2025: non-naturalized CPS respondents −16.6%, subgroup levels unreliable); Brookings (Jan 2026: 2025 net migration −295K to −10K). No study measures **wages of off-payroll workers themselves** in 2025–26; no Florida SB 1718 study found.

## Firm and industry cost disclosures (2026)
- **Explicitly ties scarcity to enforcement:** Lennar Q3 FY2026 call (2026-09-17): "Immigration enforcement and enthusiastic data center construction continue to create tightness in certain geographies"; ~20% of divisions see pressure. **But** Lennar's own construction cost ~$80/sq ft, **−6% YoY**, cycle time 116 days vs 126. AGC 2026 (29%). Kansas/Texas/Oklahoma cattle groups via AP (2026-09-26): absences, cattle-shipment delays, no counts. Home-care employers via AP (2026-07-31): TPS terminations (lawful payroll workers losing authorization).
- **Easing or silent in filings:** Tyson FY2026 10-K (filed 2026-11-16): domestic retention **+3.3 pp**; immigration appears as a risk factor, not an effect. BrightView FY2026: frontline turnover −~600 bp; **H-2B workers ~800 vs ~1,500** (no reason given). KB Home 10-Q (Q3 2026): build times −19% to −24%, lower construction costs, no "labor" or "immigration" in MD&A. Texas Roadhouse: labor 33.7% of sales (33.6%), wage inflation 4.1%, 2027 guide ~3%. Darden: labor −30 bp. Host Hotels: wages ~+5% (2025 ~6%). Addus: service percentage improving. USDA ERS (2026-09-03): farm labor spending forecast to fall in 2026. Pilgrim's: silent.

## Counter-Evidence (to the CHALLENGED verdict and to any scarcity reading)
- **For scarcity:** JOLTS nondurable-mfg openings ÷ hires 2.20 vs 1.50 a year earlier (food/meat processing inside, not separable); Indeed production postings +18.2% and home-health +13.7%; NFIB unfilled 36% vs 32%; NAHB trade shortages 47% vs 42% (Sep 2026 vs Apr 2025); Lennar; Homebase hourly wages +6.2%; Howard et al. (+4.6% construction wages, 2008–13 era).
- **Against the verdict's letter:** the off-payroll observers are one-off studies with data ending Nov 2025 to Feb 2026, not monthly series; none reaches the Sep–Nov 2026 window of MARCO's split. MARCO could fairly say the *monthly instrument class* still cannot see this population.
- **Against "no transmission":** a null in offered wages can coexist with real costs in absences, overtime, lost output (CA growers ~14% cut production; cattle shipment delays) that no wage series records. The −17% H-2A offer fall is policy-made and could reverse after 2026-12-30.

## Source Quality Assessment
Primary pulls (OFLC, BLS, Indeed GitHub, NASS) are direct and reproducible. Studies are working papers, none peer reviewed. Surveys are self-reported and several are sponsored by interested parties (UFW, NRA, másLabor, union-backed North Star). Two load-bearing items verified at source this session: the Cox & East wage null (text and Appendix A1) and NASS's frozen wage component (174.4, release 2026-10-30). AGC's 29% read from the AGC PDF by two legs independently.

## Verdict and what would settle it
**CHALLENGED.** Instruments outside payroll do observe the population (Cox & East; Hernandez; AGC subcontractor items), and a Fed letter finds payroll itself tracked unauthorized inflows. Those instruments show **withdrawal without a wage or cost response**. So MARCO's three nulls are better read as "the price effect is absent or too small to detect" than as "the instruments are blind." **What would settle the remaining doubt:** (1) a monthly time-to-fill series by occupation (Lightcast, paid); (2) the H-2A offer test re-run on filings after the 2026-12-30 rule, against the case-level floor; (3) an extension of Cox & East's design through 2026 with nonresponse-corrected weights; (4) NFIB's quarterly industry split of unfilled openings. MARCO decides whether any of this meets its reopening conditions; DEWEY moves no state.

## References (accessed 2026-11-30)
- DOL OFLC performance data (H-2A/H-2B disclosure files and Selected Statistics FY2024–26): https://www.dol.gov/agencies/eta/foreign-labor/performance
- BLS JOLTS API: https://api.bls.gov/publicAPI/v1/timeseries/data/
- Indeed Hiring Lab data: https://github.com/hiring-lab/job_postings_tracker ; https://github.com/hiring-lab/indeed-wage-tracker
- USDA NASS Agricultural Prices, 2026-10-30: https://esmis.nal.usda.gov/sites/default/release-files/796128/agpr1026.txt
- Cox & East, NBER WP 35129: https://www.nber.org/papers/w35129
- Hernandez, SSRN 6759278 (mirror PDF): https://www.wkrn.com/wp-content/uploads/sites/73/2026/09/ssrn-6759278.pdf
- Brookings: https://brookings.edu/articles/ice-enforcement-employment-effects-us-cities/
- FRBSF EL 2026-05: https://www.frbsf.org/wp-content/uploads/el2026-05.pdf
- Upjohn: https://www.upjohn.org/research-highlights/immigration-crackdown-minneapolis-how-operation-metro-surge-affected-local-economy
- Howard, Wang & Zhang: https://abfer.org/media/abfer-events-2025/annual-conference/papers-real-estate/AC25P6011_Cracking-Down-Pricing-Up_Housing-Supply-in-the-Wake-of-Mass-Deportation.pdf
- St. Louis Fed (Bick & Bloodworth): https://www.stlouisfed.org/on-the-economy/2025/dec/what-is-affecting-cps-data-shifts-immigration-native-born-populations
- PIIE (Kolko): https://www.piie.com/blogs/realtime-economics/2025/seeing-economic-data-through-fog-immigration-estimates
- Dallas Fed: https://www.dallasfed.org/research/swe/2025/swe2515 ; https://www.dallasfed.org/research/surveys/tbos/2026/2607q
- AGC 2026 Workforce Survey: https://www.agc.org/sites/default/files/users/user21902/2026%20Workforce%20Survey%20Analysis%20(4).pdf
- Beige Book 2026-11-25: https://www.federalreserve.gov/monetarypolicy/files/BeigeBook_20261125.pdf
- NFIB Oct 2026: https://www.nfib.com/wp-content/uploads/2026/11/NFIB-October-2026-Jobs-Report.pdf
- CA Farm Bureau/MSU: https://www.agalert.com/california-ag-news/archives/february-25-2026/survey-finds-raids-impacted-california-farm-production/
- AEWR IFR 90 FR 47914: https://www.govinfo.gov/content/pkg/FR-2025-10-02/html/2025-19365.htm ; CRS IF12408: https://www.everycrsreport.com/reports/IF12408.html ; Fisher Phillips: https://www.fisherphillips.com/en/insights/insights/new-h-2a-adverse-effect-wage-rates-up-in-air-as-court-orders-dol-to-try-again ; Choices 2026 Q2: https://www.choicesmagazine.org/choices-magazine/submitted-articles/potential-wage-bill-implications-of-the-new-aewr-methodology-for-h-2a-workers
- CRS R44306 (H-2B): https://www.everycrsreport.com/files/2026-05-14_R44306_9c5435ffeac32c0e0f406f536bf41bedf240d100.html
- HDOA Farm Labor Stats 2025 H1: https://dab.hawaii.gov/add/files/2025/05/Farm-Labor-Stats-2025_1st-Half_05.27.2025.pdf
- Tyson FY2026 10-K: https://www.sec.gov/Archives/edgar/data/100493/000010049326000079/tsn-20261003.htm ; BrightView FY2026 10-K: https://www.sec.gov/Archives/edgar/data/0001734713/000119312526455474/bv-20260930.htm ; Lennar Q3 FY2026: https://earningswhispers.com/transcript/LEN/Q32026 ; KB Home 10-Q: https://s21.q4cdn.com/462588783/files/content_files/KBH-Q3-2026-10Q.pdf ; Texas Roadhouse 10-Q: https://www.sec.gov/Archives/edgar/data/0001289460/000162828026071362/txrh-20260929.htm ; Darden: https://s27.q4cdn.com/308865545/files/doc_earnings/2027/q1/transcript/Q1-FY2027-Transcript.pdf

## Process Report
**Engine:** targeted deep-dive. Primary pulls (OFLC microdata and statistics, JOLTS by industry, Indeed GitHub, NASS) plus four data-return sub-agent legs (vacancy instruments; cost disclosures; H-2 stress and floor facts; studies) and one verification fetch. About **654K sub-agent tokens** (legs 167K, 160K, 162K, 153K; verify 13K); legs ran ~6–12 minutes in parallel. Four legs instead of three because leg 3 (H-2 stress) and leg 4 (studies) each needed their own budget, and the primary pull took the AEWR-premium test off the fan-out. The full harness was not used: the residual was focused, not broad.
**Searches:** ~92 searches and ~130 fetches across legs; no leg re-fetched after a refusal.
**Data gaps:** monthly State Department H-2 visa issuance; the 2026–27 AEWR state table; OFLC pending-case counts; Lightcast/LinkUp duration (paid); NFIB industry split; Florida SB 1718 studies; meatpacking and home-care outcome studies.
**Source frustrations (refused at first contact, not retried):** travel.state.gov, flag.dol.gov, epi.org, thepacker.com, roic.ai, builderonline.com, benzinga.com, restaurantbusinessonline.com (all 403); nasdaq.com timeouts; FSU paper TLS certificate error (not bypassed). sec.gov and dol.gov served normally.
**Confidence:** High that no reachable price instrument breaks out; Medium that the off-payroll population is observable (one-off studies, data ending 2025 to early 2026).
**If I had more time/tools:** case-level floor matching for the H-2A test (the 2026–27 table); the Cox & East design on 2026 CPS months; Lightcast duration.
**Suggestions:** a `scripts/oflc_offer_floor.py` (mode-floor premium by state × SOC × quarter) is a build candidate (1st hit) — MARCO's named reopening evidence can be re-run each quarter in seconds.
