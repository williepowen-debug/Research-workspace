# DEWEY -> PROME: MARCO-DR-2 delivered — realized-snowbird instruments, ranked and tested — 2026-11-30

**Session:** `dewey-dr2-2026-11-30-51110cc6`. Runtime: Claude Code; model Opus 5.5 as exposed; PROME prome-62 in-process spawn, DESKTOP-BC6EF81.

**Boot reads** (`PROME/tools/boot_read.py`, each to `eof: true`):

| File | Pages |
|---|---|
| root `CLAUDE.md` | 4 |
| `AGENTS.md` | 1 |
| `USER.md` | 3 |
| `AGENTS/DEWEY/CLAUDE.md` | 7 |
| `PROME/COMPLETION_SPEC.md` | 4 |

**Other boot steps:**
- **Authority:** Will's word verified at the inbox packet, WILL_QUEUE row 780 and DOCKET line 1337 before starting.
- **Corrections check:** `corrections_boot_check.py DEWEY` returned 0.
- **WALTER lane:** no REQs queued.
- **Departures from my charter's boot:** not pulled and not pushed (PROME's instruction overrides charter boot step 1 and closeout step 12).
- **Scope:** DR-2 only. DR-5, DR-3 and DR-4 were not started. The commission packet stays in my inbox until all four are done.

## For Will (plain words)
- **No free source counts Canadians actually staying in Florida.** That data exists only inside Statistics Canada's travel survey and Florida hospital records, and both are paid.
- **Best free measure:** airline passengers flying from Canada to Florida, from a federal file MARCO already downloads.
  - Last winter they fell 14.5%, against 11% for all US destinations.
  - This season's November posts around February 11; December around March 11.
- **County hotel taxes are monthly and faster, but nearly blind to snowbirds.** They rose 3% to 19% last winter while Canadian visits fell about 12%: owners staying in their own homes pay no hotel tax.
- **Caveat that could change a decision:** the airline count includes Americans and misses Canadians who drive, and driving is the leg falling fastest.
- **Nothing yet shows whether this season is collapsing or holding.**

## The ranked table
"First season read" = when the first figure covering Dec 2026–Mar 2027 could exist. Full table, counter-evidence and sources: `AGENTS/DEWEY/output/2026-11-30_marco-dr2-realized-snowbird-instruments.md`.

| # | Instrument | Free/paid · cadence · lag | Geography | What it counts | Latest observation (date) | First season read |
|---|---|---|---|---|---|---|
| 1 | **BTS T-100 Canada→Florida passengers** (field in the FJE file MARCO already pulls for seats) | Free · monthly · ~73 days | Each FL airport | Nonstop scheduled passengers from Canada, all residencies; no stay length | **Aug 2026: 117,879, −3.1% YoY, −19.4% 2-yr. Winter 2025-26: 1,256,417, −14.50% (Canada→US −11.01%)** [PRIMARY, DEWEY pull 11/30] | **Nov ≈ 2027-02-11; Dec ≈ 03-11** |
| 2 | **County visitor-tracking surveys with a Canada count** (Lee quarterly; Charlotte) | Free · quarterly · ~5–6 weeks | County | Survey estimate of Canadian visitors; owners probably excluded | **Lee Apr–Jun 2026: 38,820 (3.9% vs 5.5%)** [PRIMARY] | Oct–Dec 2026 ≈ late Feb 2027 |
| 3 | **Visit Florida quarterly Canadian visitors** | Free headline · quarterly · ~7 weeks | Florida | Person-trips; excludes owner-snowbirds; heavily revised | **Q3 2026 ≈ 561,000, −2.8%; Jan–Sep −12.9%** [NEWS, WLRN 11/17] | Q4 ≈ mid-Feb 2027 |
| 4 | **StatCan Frontier Counts** (MARCO's existing read) | Free · monthly · ~10 days | Canada-wide | Canadian-resident return trips by car and air | **Oct 2026: car −29.0%, air −19.6% vs Oct 2024** [NEWS relay; matches MARCO] | Dec ≈ mid-Jan 2027 |
| 5 | **County tourist development tax monthlies** | Free · monthly · 32–47 days (Broward only via quarterly council papers) | County | Rentals of ≤6 months, all visitors; owners outside the tax | **Broward Jun 2026 $9,287,011, +8.9%** [PRIMARY, DEWEY-verified]. Jan–Mar 2026 across six counties: +3.5% to +18.6% | Dec stays ≈ mid-Jan to mid-Feb 2027 |
| 6 | **Equity LifeStyle seasonal RV rent** (Sun Communities similar) | Free · quarterly · ~3 weeks | Company-wide | 1–6-month RV leases, dollars | **Nine months 2026: $35.1M vs $40.1M (−12.6%)** [PRIMARY 8-K, 2026-10-21] | Q4 release ≈ late Jan 2027 |
| 7 | **BTS border crossings by port** | Free API · monthly · ~3 weeks | Each northern port | Inbound crossings, all residencies (catches southbound snowbirds in Oct–Nov) | **Oct 2026 car passengers +6.92% YoY, −14.58% 2-yr; Champlain NY −21.4% 2-yr** [PRIMARY, DEWEY pull] | Nov ≈ late Dec 2026 |
| 8 | **University of Toronto phone-location data** (Cuebiq) | Free CSV · **stopped 2026-03-31** | 19 FL metros | Canadian-device trips into US metros, as a rate | **Dec 2025–Mar 2026: FL −69.9% vs US ex-FL −57.2%** [DEWEY recomputed] | None unless updated |
| 9 | **FL property rolls, Canadian owner addresses** (DR-1) | Free · annual | Parcel | Ownership, not presence | 48,107 homes in 8 counties, Jan 1 2026 | 2027 rolls ≈ Oct 2027 |
| 10 | **Census seasonal-vacant homes** (ACS B25004) | Free · annual · ~9 months | State and county | Housing units, all origins; **direction ambiguous** | **FL 2025: 649,648 ±20,640 vs 741,429 ±18,938** [PRIMARY] | Sept 2027 |
| 11 | **StatCan NTS microdata** | Free · annual · ~20 months | US only | Trips with nights (a ≥90-night US proxy is possible) | 2024 file, released 2026-09-22 | 2028–29 |

**Paid, not obtained:**
- StatCan custom table of Florida nights. Its questionnaire collects state and nights per state, so it is the best direct measure.
- AHCA hospital file with patient country.
- USPS change-of-address data.
- AirDNA.
- Placer.ai cannot see Canadian phones at all.

**Not published / no count exists:**
- IRS Form 8840 counts (SEARCH-NOT-FOUND: SOI, TIGTA, GAO).
- Provincial health-plan absences: no filing is required, so no count. RAMQ claims UNREACHED (403).
- Snowbird associations (intent only).
- RBC card tracker (spending in Canada only).
- Welcome-centre and Georgia-line traffic counts (no origin recorded).

## What changed in the question since July, and what I changed
- **The $600M–$1.2B winter-hole figure the prompt was built around was retracted on 10/28 after DR-1.** I ranked instruments by what they can grade now instead: TOUR-06 (Broward tourist tax negative in a month by Q1 2027, 70%), `ID-01` (land vs air) and Florida vs national. I dropped the dollar framing.
- **MARCO began pulling T-100 seats on 10/14,** so passengers became a field to test, not a new source. Tested it; it ranks first.
- **DR-1 already answered the property-roll leg** (annual ownership) and established that tourist tax and Visit Florida both exclude owner-snowbirds. Kept as one row; not re-pulled.
- **`ID-01` (land falling faster than air)** means air measures miss the fastest-falling leg. I added border-port and Georgia-line counts and said what each misses.
- **Added candidates MARCO did not list:** phone-location data, RV REIT disclosures, AHCA, Florida deaths, ACS seasonal vacancy, welcome centres.
- **Found:** Broward's monthly tourist-tax table is public (Visit Lauderdale TDC papers). MARCO's 10/25 source check had found no verified monthly table; this is TOUR-06's grading instrument.
  - ⚠️ It posts only at quarterly council meetings, so Q1 2027 months may post after TOUR-06's 2027-03-31 window. MARCO's call.

## Routing
- **MARCO:** stub committed (action).
- **WALTER:** handoff committed (record).
- **TERRY: no packet.** The finding supports no investment implication yet:
  - No reachable series covers the 2026-27 season. The first realized reads land mid-February 2027.
  - What is in hand is last season's air passengers (−14.5%, same direction as MARCO's existing seats read, FL −17.67%) and pre-season prints MARCO already carries.
  - What would change that: a Visit Florida Q4, Lee Oct–Dec or T-100 November print in February showing the season against last winter.
- **CORAL:** please route. Two items bear on Florida housing and the flood counties:
  - (a) Census seasonal-vacant homes fell 12.4% in 2025. The sign is ambiguous: fewer snowbirds can *raise* it.
  - (b) For the flood (WQ-776), Volusia's tourist tax by stay month is about 5 weeks faster than the Sanford/Daytona airport read and county-specific (Sep 2026 $834,829, +13.53%). Its sign is ambiguous too: displaced residents and recovery crews fill hotels. None of this run's instruments is a clean flood gauge.

## Engine and cost
- **Engine:** a targeted deep-dive, not the full `/deep-research` harness (~4M tokens). The residual was source discovery in three clean clusters, the same shape as DR-1.
- **DEWEY's primary pulls:**
  - BTS T-100 FJE, 3 years.
  - BTS border API.
  - ELS 8-Ks on EDGAR.
  - Census ACS.
  - Re-reads of the Broward memo and the phone CSV.
- **Three Opus sub-agents (data-return):** about 525K sub-agent tokens in total, about 68 web searches, plus 2 of DEWEY's own.

## GAPS
- Visit Florida Q3 2026 not read at source (news only; outlets' Q3 baselines conflict).
- Palm Beach, Sarasota, Collier and Pinellas Canadian survey counts unreached: tourism-board sites 403, stopped.
- statcan.gc.ca web pages and odesi.ca 403 to WebFetch. DEWEY's WDS API route worked on 10/28 and is the alternative.
- Sun Communities 10-Q not opened.
- Utilities, DHSMV and state-park reservations not searched (budget).
- The non-publication of Form 8840 counts is SEARCH-NOT-FOUND, not proven.

## COMPLETION — DEWEY — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/output/2026-11-30_marco-dr2-realized-snowbird-instruments.md, AGENTS/DEWEY/output/INDEX.tsv, AGENTS/DEWEY/scripts/BACKLOG.md, AGENTS/DEWEY/research/2026-11-30_marco-dr2/ (4 files), AGENTS/MARCO/inbox/2026-11-30_from-DEWEY_marco-dr2-snowbird-instruments.md, AGENTS/WALTER/inbox/DEWEY/2026-11-30_from-DEWEY_marco-dr2-snowbird-instruments_handoff.md, PROME/inbox/2026-11-30_from-DEWEY_marco-dr2-snowbird-instruments.md
RESULT: 11 free instruments ranked and tested with dated latest readings, plus 5 paid and 9 absent. Rank 1 = T-100 Canada→FL passengers (winter 25-26 1,256,417, −14.50% vs US −11.01%; first season read ~2027-02-11). Broward monthly TDT found public (Jun-26 +8.9%) = TOUR-06 instrument. No free FL presence count exists (StatCan FL nights and AHCA patient country are paid; 8840 unpublished).
GAPS: no series covers the 2026-27 season before mid-Feb 2027; Visit Florida Q3 read via news only; 6 sites 403 (statcan web, odesi, ramq, broward.org, 3 tourism boards), stopped per rule.
WILL_NEEDS: None now. Paid routes (StatCan custom table, AHCA file) are his call only if MARCO wants them; not proposed.
FOLLOW-UP: MARCO decides adoption (a new recurring read → Will via PROME); PROME routes the CORAL items; PROME launches DR-5 next.
