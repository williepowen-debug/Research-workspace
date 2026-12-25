# CORAL — STATUS evidence detail (dashboard · pillars · FL bank exposure)

**SPLIT OUT OF `STATUS.md` 2026-09-02 ~22:2x ET** under the fleet READ-CAP remedy (`AGENTS/DAEDALUS/BLUEPRINTS/READ_CAP.md`, rule 4b — hot/cold split). `STATUS.md` keeps the **hot** one-line-per-channel dashboard and every owed action; this file keeps the **full evidence rows**: every source tag, vintage, basis caveat, publisher-framing warning and reconcile note behind those lines.

**Content = `STATUS.md` lines 102–159 as they stood at commit-time 2026-09-02, VERBATIM and CONTIGUOUS** (SIGNAL DASHBOARD · WHOLE-FLORIDA PILLARS · FL BANK EXPOSURE). Nothing edited, reordered, summarised or dropped.

**Receipt (recomputed at write time over the extracted slice — not copied from a banner, READ_CAP rule 11):** **23,566 B · crc32 `43f1a95a`**

## How to read this file
- **`STATUS.md` is canonical for STATE** (the colour, the current level, what is owed). **This file is canonical for EVIDENCE** (why that level, on what basis, from which vintage). On any disagreement the hot file wins on state; this file wins on provenance — and a disagreement is a defect to fix, not a choice to make.
- **On-demand / sectional read — NOT a boot read whole.** Grep or read the one channel you are working (`grep -n "Citizens" STATUS_DETAIL.md`). It is deliberately outside the boot budget; reading it whole at boot would re-create the breach this split fixed.
- ⚠️ **Rows carry their own dates and several are STALE-marked in place** (Palm Beach condo inventory still Apr; SE-FL vintage $/sf 6/16–7/13; condo-blacklist count vintage Apr-2025). **A row's date is part of the row** — never lift a figure out of here without it.

⚠️ **DATED RE-TRIGGER (READ_CAP rule 7 — this is not a leanness claim):** **re-measure this file and `STATUS.md` at ANY append, or on 2026-10-02, whichever comes first** — `python3 scripts/read_cap_check.py --agent CORAL`. A split that runs once and boasts disarms the next check; the header does not become false by being wrong, it becomes false by being left.

---

## SIGNAL DASHBOARD (rows individually dated; **housing / Citizens / hurricane rows refreshed 2026-08-23**, remainder ≤7/21 EVE)

| Channel | Latest reading | Source / date | Status |
|---------|----------------|---------------|--------|
| FL foreclosure rate (H1-2026, CUMULATIVE) | ⚠️ **RANK-vs-LEVEL QUALIFIER ADDED 8/3 (HOMER publisher-side correction, ACCEPTED):** "#1" is a **RANK** claim, NOT a level claim. **FL's 2025 rate 0.435% is ~31% BELOW its own 2019 level (0.63%); FL ranked #8 as recently as 2023; FY2026 projects ~0.58%, still short of the 0.63–0.72% pre-COVID normal band.** FL is #1 because every other state fell further and stayed lower. Even Lakeland (worst US metro 2025, 0.69%) is below its own 2019 (0.81%). **What is genuinely anomalous is SPEED, not level:** timelines **563d = lowest since 2013** (−13% YoY), REO **+33% H1**. ⚠️ **Four non-convertible bases circulate** (ATTOM annual / H1-cumulative / quarterly / monthly + MBA-style *% of LOANS in foreclosure inventory*) — a FL figure near **3–4% is the loans basis**, never set it against these. **#1 of 50 states, 0.27% (1 in 373 HU), 27,494 properties** (+0.01pp over SC #2; +32.7% YoY filings). **Rate-RANK rose #3(Q1)→#1(H1)** = relative deterioration. **Trajectory (reconciled w/ HOMER, pipeline owner): FL is a LEVEL leader (#1), NOT among fastest-YoY-risers; national flow-GROWTH is DECELERATING (Q1 +26%→H1 +21%; Q2 filings 115,714 < Q1 118,727) while CONVERSION ACCELERATES (avg timeline 563d = lowest since 2013, −13% YoY; REO +33% H1).** High plateau, not a fresh spike. FL metros: **Punta Gorda 0.50% #1-US, Lakeland 0.48% #2-US**, Cape Coral 0.35%, Jax 0.31% NEW, Ocala 0.31% NEW (5 of top-10 US metros). Grid → `GRID_PER_METRO.md`; primary → `sources/ATTOM_H1_2026_foreclosure.md` | ATTOM Mid-Year 2026 (pulled 7/17) | 🔴 (FL's hardest-confirmed distress leg; ATTOM frames NAT'L aggregate as "gradual normalization" off suppressed lows) |
| FL foreclosure rate (May, MONTHLY — window ref) | #1 nationally, 1 in 2,110 HU; starts 2nd-highest. *Monthly ≠ the H1 cumulative above; ~0.047%/mo consistent, no step-change.* | ATTOM May 2026 (pub Jun 11) | 🔴 |
| FL REO completions | H1-2026 national REO 27,983 (+33% YoY); FL Q1 2026 1,014, +108% YoY (was 487) | ATTOM Q1 + Mid-Year 2026 | 🟠 |
| Condo/TH **median SALE PRICE** (statewide, BLENDED — ⚠️ **MIX STATISTIC**) | ⚠️ **THE FLIP DID NOT HOLD. July: median $295K, 0.0% YoY** (June was $305K/+1.7%, the "first flip"; Apr −6.1%, May −1%). Closed sales **8,194, +11% YoY**; new pending +3.8%; **11th straight month of statewide YoY sales gains**. ⚠️ **BASIS LABEL ADOPTED 8/23 (HOMER):** this is a **median SALE PRICE — a mix statistic**, the midpoint of *what transacted*, NOT a price-level trend. **ZHVI (mix-controlled) has all six FL top-50 counties NEGATIVE for June**, and statewide Q2 condo/TH **$1M+ sales ran +29.5%** against total closings of +9.3%. ⭐ **A median that rises because the vintage/assessment-hit low end stops clearing IS the Coral Bleaching mechanism seen through a mix statistic** — same phenomenon as the vintage row below, from the other angle. ⚠️ FL Realtors' own warning: *"June 2025 was a particularly weak sales month."* | FL Realtors July 2026 (pub 8/17, PRIMARY) | 🟠 |
| SE FL vintage (30+yr) condo pending $/sf | **$313, −9%** (was $342 Apr 28) — re-confirmed 7/21, no fresher SE-FL-wide read; NEW Broward cut: vintage asking $246/sf vs **transaction $216/sf** (Jul 13) | Zalewski/Condo Vultures, Jun 16 + Jul 13 2026 | 🟠 |
| Condo inventory (statewide) | ⭐ **7.8 mo (July)** — **FOURTH straight tightening** (Apr 8.9 → May 8.6 → Jun 8.1 → **Jul 7.8**); condo/TH inventory down ~13% YoY. MARCO MAR-08 (>9.0 = distress re-engage) decisively NOT met. ⚠️ **But read it with the price row above and the metro row below: sales +11%, inventory −13%, months-supply falling, price flat-to-down = the market is CLEARING BY CUTTING PRICE**, which is the 🔴 supply-side leg showing up in statewide data. ⭐ **CORAL-canonical — supersedes the 8.1mo June figure HOMER cites; refresh routed to HOMER 8/23.** | FL Realtors July 2026 (pub 8/17, PRIMARY) | 🟡 |
| Condo inventory (Miami-Dade / Broward / PB) | ⭐ **Miami-Dade 12.0 mo, 86 median DOM (July 2026)** — MIAMI REALTORS via HOMER 8/23. ⚠️ **THREE DIFFERENT COMPILERS, LEVELS ONLY — NEVER A DELTA ACROSS THEM** (HOMER 8/23): 12.0 = MIAMI REALTORS · CORAL's prior 12.3 (7/23) · HOMER's earlier 12.9 = Steadily/RESF. **Do not read 12.9→12.3→12.0 as a trend; it is three instruments.** Broward **10.1 mo (June)**, PB **8.2 mo still Apr — STALE-marked**. ⭐⭐ **THE COMPOSITION POINT (HOMER 8/23, accepted): the FL condo story is a METRO story that the statewide figure averages away. Statewide 7.8mo TIGHTENING while Miami-Dade sits at 12.0mo and is the #1 buyer's market in the nation — not in tension, and it locates where FL stress actually is.** | MIAMI Realtors July 2026 via HOMER; Broward/PB June-Apr | 🟠 |
| DOM (Miami-Dade / Broward condos) | **Miami-Dade 85 / Broward 71 days (June 2026)** — REFRESHED 7/23 to a dated primary (supersedes the stale-ish untagged Labros 95/102 ~spring-26). ⚠️ source/measure differs from Labros — do not read the 95→85 / 102→71 gap as a clean MoM decline; treat as a source change to the county-board primary. MARCO May Miami-Dade days-to-sale 106 = different measure, do not merge | MIAMI Realtors June 2026 (pulled 7/23) | 🟠 |
| Special assessments (reserve mandate) | **$25K–$100K/unit typical; up to $400K**; ~40% of owners w/in 3 yrs. **✅ Timing texture STATUTE-VERIFIED 7/23 (primary: FL Stat. 718.112(2)(g) + 553.899):** SIRS default deadline **12/31/25**, BUT §718.112(2)(g) expressly lets an association *required to complete a milestone inspection on or before 12/31/26* complete the SIRS **simultaneously with the milestone** — hard cap "in no event after **December 31, 2026**." PLUS a **2-consecutive-budget reserve-funding PAUSE/reduction to fund milestone repairs, effective through 12/31/28.** → the carried "≤12/31/26 rolling wave into 2027 budgets" read is **CONFIRMED and HARDENED** (pause extends the tail toward 2028), not moved. Reinforces the winter-26/27 composite window (KB ML-CORAL-043/-046). | Zalewski/LongYield 2026 + **FL Statutes 718.112(2)(g) & 553.899 (primary, leg.state.fl.us, pulled 7/23)** | 🔴 (mandate live 1/1/26; compliance tail ≤12/31/26; funding-pause tail ≤12/31/28) |
| Fannie/Freddie condo blacklist + **project-review regime (LIVE TODAY 8/3)** | ⭐ **THE FINANCING CHANNEL IS THE MECHANISM, NOT THE COUNT (reframed 8/3).** **Effective for applications dated on/after 2026-08-03: Limited/Streamlined Review ELIMINATED**; projects **>10 units** → mandatory **Full Review** regardless of down payment, and Full Review interrogates precisely **reserves, deferred maintenance, open special assessments, litigation and master insurance**. **NEW second gate 2027-01-04: required reserve funding 10% → 15%** of budgeted assessment income. ⭐ **Load-bearing arithmetic:** unfunded repairs **>$10,000/unit due within 12 months** flag a project non-warrantable — CORAL's tracked assessments are **$25K–$100K/unit typical, to $400K** = **2.5–40× that threshold**, so the post-Surfside SIRS cohort is non-warrantable **by construction**. Non-warrantable ≠ unfinanceable (Non-QM/portfolio/DSCR survive at higher rate/down-payment) → a **buyer-pool and price effect**. Testable instrument (HOMER, adopted): **widening warrantable-vs-non-warrantable spread in DOM / cash-share / price from Aug onward**, not a uniform statewide move. ⚠️ **SOURCE TIER: PRESS-TIER, primary NOT retrieved** — attributed to Fannie/Freddie **LL-2026-03 (2026-03-18)**, consistent across many independent outlets + HOMER's independent packet, but `singlefamily.fanniemae.com` Cloudflare-403'd (curl + WebFetch) and Selling Guide **B4-2.2-01 still shows pre-change text dated 04/02/2025**. **Open verification item — do not cite as primary.** ⚠️ **Also unverified and cutting the OTHER way:** a search summary of **SEL-2026-05** indicates Fannie *expanded* the project-review **waiver** to ≤10-unit projects, **retired the Florida-specific PERS submission requirement** for new attached projects, and retired the 50% investor-concentration limit — **if true this is partial FL-specific LOOSENING** and the "screw only tightens" framing is wrong. **Effective dates unknown; flagged OPEN, not adopted.** Count leg (unchanged): **~1,438 FL assoc. / 696 tri-county — no precise fresher public count exists (re-searched 7/23; list is non-public by construction).** Aug-2025 data corroborates "more than 1,400 FL developments" (~700 South FL) = stable, not a fresh spike. Policy tightens: **"limited review" ELIMINATED for most condo loans eff Aug 3 2026** (all full review); Mar-2026 GSE transparency/standards update also in train — both widen blacklist-cascade intake without a headcount jump | MPA/Kelley Grant (Apr-2025 count) + Aug-2025 corroboration, re-searched 7/23 [count vintage Apr-2025, STALE-marked; no more-precise figure public] | 🟠 (tightening) |
| Termination / receivership test | *Biscayne 21*: **100%-consent ruling STANDS (FL Sup Ct denied cert 10/14/25 — appellate path exhausted)**; Jan-26: ~$61M restoration order vs Two Roads; late-Jan: NEW **"economic waste" equitable-termination suit** = potential new exit avenue, unresolved. No other FL buildings found in termination/receivership (re-confirmed 7/21) | Bisnow/NBC Miami, pulled 7/21 | 🟡 watch (new suit = live variable) |
| FL property-cat reinsurance | 6/1: **−15-20% risk-adjusted** (Guy Carpenter, confirmed 7/21); 7/1: global property-cat ROL **−16% YTD** (Artemis); **Citizens own placement: net ROL 8.46% vs 11.95% 2025 = −29.2% YoY** | GC Jun 2026 + Artemis/Citizens 6/23 release, pulled 7/21 | 🟢 EASING (soft-market asymmetry per AEOLUS) |
| Citizens policies in force (CANONICAL, scope-resolved 7/21; **REFRESHED 8/23**) | ⭐ **MONTH-END SERIES: 278,196 as of Jul 31 2026** (citizensfla.com primary, pulled 8/23) — personal **273,822** / commercial **4,374** (sums exactly). ⭐ **Separate CURRENT-SNAPSHOT series: 277,902 as of Aug 14 2026** — a DIFFERENT basis, do not mix. Trajectory: 392,689 (1/31) → 278,246 (6/30) → 278,196 (7/31) → 277,902 (8/14) = **−29% in five months, then SIX WEEKS FLAT (−344, −0.12%)**. ⭐ **The flat total conceals a SIGN SPLIT: personal +138 (+0.05%, it GREW) while commercial −188 (−4.1%). Personal-lines depopulation has STOPPED.** ⚠️ 8/18 assumption round #2 **not yet observable in any published series** — the 8/14 snapshot predates it and the 8/31 month-end is unpublished; next observable ≈ early Sep. | citizensfla.com (PRIMARY) 8/23 | 🟠 |
| Citizens commercial / condo-assoc layer | **Commercial Lines +10.4% capped, eff on/after 7/1/26** (⚠️ +18.8% uncapped indication remains un-re-confirmed — lean on capped only). **NEW 7/21 (press-tier):** 91% of FL associations report unexpected 2026 expense increases; master-policy premiums $15-50K/yr small-inland → **$300K-$2M+/yr large-coastal**; insurance = 25-35% of association operating budgets; no clean YoY % found, directionally UP. Carried threads: $1.6B Damac construction-insurance availability block; flood-uninsured tail (FL ~18% of NFIP, $375B *modeled*, landfall-gated); **NFIP authorized through 9/30/26 = next cliff** | Citizens/OIR filings (primary) + association-market press, pulled 7/21 | 🟠 COST AMPLIFIER (diverging worse vs personal) |
| Recent-vintage negative equity | **~18-20% of 2024-vintage financed FL buyers underwater**; 84%+ of underwater loans originated in last ~3.5 yrs; Cape Coral #1 nationally, **10.1%→11.1%** (ICE thru May-26, 2nd source vs Parcl); **2024-vintage cohort 35.4% underwater**; Lakeland 10.8% (2nd major >10%) | Parcl/Lewris + Cotality via SIG-002 (Jun 19); ICE refresh via SIG-702-006 (Jul 2); DEWEY inflection-read via SIG-628-002 (Jun 28) | 🟠 UPSTREAM COLLATERAL |
| Bankruptcy filings | **M.D. Fla #2 / S.D. Fla #6 by volume** (12mo ended 3/31/26), true but population-weighted; FL ~190/100k vs national ~168-173; **+22.2% YoY acceleration**, consumer-led | AOUSC F-2 packet via WALTER SIG-008, Jun 19 2026 | 🟠 CONSUMER CANARY |
| 2026 hurricane season — LIVE (**REFRESHED 8/23**) | ⚠️ **NOT "empty" any more, and the season count moved: 3 named / ZERO hurricanes.** NHC TWO 2:00PM EDT 8/23: **no active Atlantic named storm**; AL95 (400mi SE of Bermuda) 40%/48h+7d tracking **N/NNE well NE of Bermuda, no FL threat**; E-Atlantic wave off Africa **0%/48h, 50%/7d** moving W 15-20mph — *formation ≠ track; at 15-20mph it is still mid-Atlantic at day 7.* **TS CRISTOBAL (AL032026) formed 8/12 while CORAL was dark** — 36.7N 43.0W, 880mi W of the Azores, moving **EAST at 25mph away from the US**, dissipated 8/13; **both first and final advisories: "HAZARDS AFFECTING LAND: None."** Zero FL relevance. **CSU 8/5 held the forecast EXACTLY at 7/8: 9 NS / 4 H / 1 MH / ACE 50 / ACE-W60 25 / NTC 60%** (~40% of the 1991-2020 average; analogs 1965/82/87/97/2009/2015). **NOAA 8/6: 7-13 / 2-6 / 0-2, 75% below-normal.** **CSU 8/19 two-week (Aug 19–Sep 1): below-normal 70% / near 28% / above 2%.** ⭐ **NEW — CSU remainder-of-season MAJOR-hurricane landfall probability: US East Coast incl. FLORIDA PENINSULA 7% (climo 21%) · Gulf Coast FL panhandle→Brownsville 9% (climo 27%) · entire US coastline 16% (climo 43%).** ⇒ **AEOLUS soft-market asymmetry unchanged in kind, now quantified in degree — a 7-9% FL tail onto a −15/−30%-priced market; the PRICING makes it expensive, not the frequency.** | NHC / CSU / NOAA (all PRIMARY) 8/23 | 🟡 |
| Sargassum (SE FL Atlantic) — *2nd-order overlay* | **~38M MT July outlook — CROSSES the >37.5M record-tier bar** (Jun 33.6M → Jul ~38M; carried May 28.9M); ≥2nd-largest belt year on record; USF: SE FL beaching "will continue and likely increase" through July. NOAA SIR SE-FL band not retrievable 7/21 (last: "high," Jun 16). $2.7B/yr *modeled*; NOT an insurance peril, NOT a bank signal. → MARCO owns tourism-$ side | USF Optical Oceanography July outlook (via NOAA NCCOS), pulled 7/21 | 🟠 (record band) |

---

## WHOLE-FLORIDA PILLARS (built 6/19; **pillar 2/3 rows refreshed 8/23**, remainder 7/21 — full detail in `COVERAGE.md` + `research/SWEEP_2026-06-19.md`)

The dashboard above is pillars 1/3/5/10 (condo, insurance, climate). The rest of the state:

| Pillar | Read (as of 2026-06-19) | Signal |
|--------|--------------------------|--------|
| **Migration (7)** | Net domestic **+22,517 (−93% from peak, now #8, 2025 annual Census, STALE — canonical per MARCO commit `a95631b7`)**; intl **+178,674 (2025 annual Census vintage — Census Vintage 2025 state population estimates, components of change; stamped 2026-09-13 per DAEDALUS 9/5 reconcile)**, ~~**−57% YoY** off MARCO-canonical **+411K (2024)** — the two desks CORROBORATE: 178,674/411,000 = −56.5%~~ ⛔ **CORRECTED 2026-09-28 (MARCO packet 9/24, re-verified by CORAL at `NST-EST2025-ALLDATA.csv`): that was a CROSS-VINTAGE comparison — 411K is Vintage 2024's estimate; Vintage 2025 revises 2024 to +283,664 ⇒ same-vintage change = 178,674/283,664 = −37.0%.** V2025 series: 2022 +287,845 · 2023 +333,449 · 2024 +283,664 · 2025 +178,674. The 9/13 'corroboration' checked a baseline against itself (both desks inherited MARCO's cross-vintage base) (−75% projected); **natural change negative**; out-migration ~510K → GA/TX/NC, driven by insurance/assessments/cost. **⚠️ 7/9 documented divergence:** BofA-internal Q1'26 claims Miami(4th)/Orlando(6th)/Tampa(>Chicago) net-negative — different vintage/basis, directionally corroborating but NOT merged into the canonical count (see 7/9 EVENING block #7). *Demand engine failing.* | 🔴 |
| **Tourism/snowbird (8)** | 2025 record 143.3M but Q1'26 **−1.0%**; **Canadian −12.1%** + airline capacity deleted (worst SW-FL); overseas **+8.5% record** offsets. **Orlando leg ELECTRIC (7/21 refresh): TDT June ~$34M record-June +10% YoY [CORRECTED 12/16 per MARCO 12/15: +10% is June 2025; June 2026 $33.56M, −0.4%, B3; KB ML-CORAL-247], May $32.8M +9.3%, 14-month YoY streak, Mar $42.9M all-time record — Epic Universe driver.** VISIT FLORIDA Q2 not yet published (Q1 stands); no fresh Canadian read. Note 7/21: FL leisure/hosp *added* jobs in June — mildly counter to tourism-collapse, reconcile sent → MARCO | 🟠 (bifurcated: Orlando strong / Canadian-SW-FL weak) |
| **Single-family (2)** | ⚠️ **Median SALE PRICE $425K, +3.7% YoY (July, FL Realtors — DECELERATING from June $432K/+4.9%)**, **4.5mo supply**, closed 23,870 **+5.1%**, new pending **+2.4% (12th straight)**. ⚠️ **BASIS LABEL (HOMER 8/23): a MIX statistic, not a price-level trend** — ZHVI mix-controlled has all six FL top-50 counties negative for June (PB −1.3 / Miami-Dade −1.6 / Duval −1.7 / Orange −2.2 / Hillsborough −2.6 / Broward −3.6), with the luxury tier at +29-38% against total closings +9.3%. ⭐ **🟠 Parcl MSI supply-side leg — FIRED 7/23 (Will-ratified), STOOD DOWN 🔴→🟠 on 2026-09-13** when the 8/23 condition was met on readings #5 (9/2, 3-of-5) and #6 (9/13, 4-of-5), 11 days apart. **9/13 levels: Tampa 7.15 · Punta Gorda 6.59 · North Port 6.27 · Cape Coral 5.91 · Lakeland 6.01.** ⛔ **This leg ONLY — bank rail and overall state untouched, both directions.** ⚠️ **The stand-down fired on a strengthening series (3 of 5 rose; Tampa a series high); breadth failed on Cape Coral alone, 0.09 under.** ⚠️ **Price-cut share 46-51% is an 8/23 figure and is NO LONGER RETRIEVABLE** (Parcl moved it client-side) — do not carry it as current. **Canonical letter → `STATUS.md` OQ §A; full grading record → § "2026-09-13 session evidence" above.** Gulf-Coast-concentrated correction. Builder cross-check: **LGI Q2 FL ASP −6.5% YoY on +14.7% closings** (SEC 8-K primary, via HOMER). | 🟠 |
| **CRE non-condo (4)** | **Condo/residential-specific, not commercial-wide:** Miami office 12.5% (tightest in US); retail/industrial mostly healthy. **New (7/9):** Blackstone $115M JPM refi on FLL W Hotel = trophy-hospitality window open (top-tier only); **MF rent concessions 16.9%** (highest since 2014) bifurcating within-state — Jax/Tampa oversupply-driven rises vs Miami tightening. | 🟢 |
| **Labor (econ)** | **June 4.7% SA (−0.1pp MoM, FIRST decline since 2024; +0.9pp YoY vs Jun-25 3.8%)** — the ~7-straight-rise streak REVERSED (BLS LAUS June 2026, 7/21); still US +0.5pp. FL **+11,100 jobs MoM** (leisure/hosp, health care, transport/warehousing). Construction in ICE labor squeeze (immigrants 37.9% of FL constr.; national construction-hiring rate series-record-low 3.5%, WALTER SIG-704-006); permits −6.1% (Lennar −53%). **Labor leg mildly softened this print — see 7/21 pre-reg block (UNGRADED texture, not a rail move).** | 🟠→🟡-leaning (one-month; 525K unemployed +107K YoY) |
| **State fiscal (9)** | **🔴 Property-tax Amendment 3/HJR 1F CERTIFIED for Nov-3-2026 ballot** (verified primary, DEWEY 7/9 — see EVENING block #1): homestead $50K→$150K(2027)→$250K(2028), ~$8.4B is the FY28-29 terminal figure; non-homestead cap 10%→5% (CRE/rental easing); 5yr new-resident gate (anti-migration by design); **NEW: CRE/MF/business burden-shift headwind** (levy reallocated off homesteaders onto commercial/apartments); muni-fiscal tail (protection fund stripped, S&P warning); **polling now FRAMING-DEPENDENT (UNF 7/20, n=848, ±3.8): 61/32 neutral = passes; 45/47 with budget-impact disclosure = FAILS** (supersedes Sachs 64% as latest); **ballot-language lawsuit escalated to 3 consolidated challenges, hearing 7/29** (rewrite risk, not removal). Budget deficits FY28-29 −$8.1B; condo HB913 relief valves (loans/2yr pause) soften the assessment cascade; DBPR 2026 reserve-study threshold $25,675; no 2026-session SIRS rollback (re-confirmed 7/21). | 🟠 |

**Convergence flags:** (a) SW-FL Gulf Coast = snowbird loss + SF correction + migration drop + recent-vintage negative equity stacking on the *same* metros; (b) household cost-stack (commercial/condo insurance + assessment + HOA + property tax) is both the out-migration *driver* and what the property-tax vote would *partially relieve*; (c) **USCB** is the cleanest condo→bank wire (direct condo-association lender). **Per-metro convergence grid → `GRID_PER_METRO.md` (BUILT 7/17 off the ATTOM H1 print — core SW/Central Gulf Coast hardened, FC channel broadened to NE-FL [Jax/Ocala] but no new multi-channel metro).**

---

## FL BANK EXPOSURE (Q2 WINDOW **CLOSED 7-of-7 BENIGN**, final sync 0-of-≥2; leading-bucket 10-Q detail **closed by REGINALD 8/10, 4-of-4 REVERT**; → REGINALD; expanded watchlist → `FL_BANK_WATCHLIST.md`)

**Headline (8/3 — WINDOW COMPLETE): none of the FL-exposed banks is breaking on credit. Q1 clean, and ALL SEVEN Q2 prints are BENIGN anti-data (CCBG 7/21, BKU 7/22, VLY 7/23-BMO, USCB + AMTB 7/23-AMC, SSB graded 7/24, SBCF graded 8/3). Final synchronization count 0-of-≥2 — empirically closed, not merely mathematically closed. ⭐ The sharpest pre-registered tell (SBCF nonaccrual 3rd rise >$95M) is FALSIFIED: nonaccrual REVERSED to $86.5M with the entire aging ladder falling together. CRE stress remains rate-shock reclassification with high collateral cushions, not loss content — and criticized buckets are accumulating WITHOUT converting across the cohort. USCB condo-assoc wire clean (Garrido 1st print). Zero HOA/condo/association/SIRS disclosure in any of the 7 releases = the wire is structurally unobservable. Rail NOT met, NOT armed; next re-test Q3 ~late Oct, nearer observable = three ~Aug 10-Qs. Prices below = 7/23 ~4:15PM ET EXCEPT the 8/3 live pulls marked as such (detail → `FL_BANK_WATCHLIST.md` rows 4-7).**

| Bank | Px (date) | CET1 | NCO | NPL/NPA | CRE / FL note | Q1 read |
|------|-----------|------|-----|---------|---------------|---------|
| **SSB** (SouthState) | **$100.52 (7/23 intraday, −1.63%)** | — | **9 bps** ($10M) | NPA **0.66%** | Investor CRE 37%/$18.3B; classified $2.5B/3.6% assets, **88% accruing, problem-loan LTV 56% / 98% current** ("little/no loss content"); FL & SC ~$640M production each; watchlist = consumer + SBA, **not FL CRE** | EPS **$2.28 beat**; NIM 3.79%; loan growth 7.5%; PT $115, Buy. **Short thesis broken.** |
| **SBCF** (Seacoast) — **Q2 GRADED 8/3** | **$35.20 (8/3 close, +4.6% off the 7/28 print)** | — | **10 bps** ($3.199M, vs 11bps Q1) | **NPL 0.66%** ($86.5M, **−8.9% QoQ from $95.0M**); NPA/assets 0.42% (was 0.47%); **30-89d $28.2M→$20.1M** | 100% FL; **CRE 230% / C&D 40% of bank-level RBC (UP from 224%/35% — exposure growing under improving credit)**; ACL 1.38% (−1bp); **criticized/classified 2.82%→2.88% (+6bps = accumulating without converting)**; loans +16% ann. organic | **Q2 (7/28): BENIGN 0-of-4 — and the sharpest pre-registered tell FALSIFIED (nonaccrual reversed, whole ladder down). Strictest reading 2-of-4, bar ≥3.** See 8/3 block |
| **BKU** (BankUnited) | **$46.05 (7/23 intraday, +0.24%)** (7/22 close $45.94 post-print −4.43%) | **12.3%** | **11bps ann. Q2** (vs 61bps Q1) | NPA **0.66%** (was 0.79%) | Criticized/classified CRE **−14% QoQ**; ACL 0.91% (+4bps); ACL/NPL 97.1% | **Q2 (7/22): EPS $0.97 miss (cons ~$1.00–1.03) but credit BENIGN — graded 1-of-4 axes, anti-datum.** Tape −4.43% = earnings line, not credit |
| **VLY** (Valley Natl) | **$14.19 (7/23 intraday, −2.31%)** — post-print (graded benign, EPS-miss reaction) | **11.37% (Q2, ↑ from 10.91%)** | **~17 bps Q2** ($22.0M vs $17.5M Q1) | non-accrual **0.88%** ($462.6M, +3bps); NPA $467.8M | **criticized/classified 8.1%→7.3% (DOWN, mgmt-guided)**; 3 collateral-dependent CRE loans →non-accrual ($49.6M, no allocated reserves); ACL 1.16% (−2bps); MF 2.6%; **no FL cut disclosed**; CRE/RBC 329% is Q1 (10-Q pending) | **Q2 (7/23-BMO): BENIGN/does-not-count — 1-of-4 axes, no FL attribution. Adj EPS $0.30 vs $0.31 cons.** See 7/23 block |
| KRE (ETF ref) | **$74.45 (7/23 intraday, −1.52%)** | — | — | — | Above REGINALD's $60 stress line | 🟢 |

*SSB/SBCF/VLY all reported the same pattern: CRE criticized/classified rose on the 2024-era 3%-rate-shock underwriting vs higher rates, but LTVs and payment performance remain intact → reclass, not realized loss. This is the crux of why the bank leg hasn't transmitted.*

---


---

# 2026-09-13 FL enrollment verification (SIG-W-20260911-002 — the primary-source record)

**Ask:** WALTER routed *"Orange County FL schools −7,600 students YoY on ~191,000; district names housing affordability + immigration law."* CORAL↔MARCO must reconcile FL migration figures to ONE number, so the figure had to be established at a primary before publication.

## Sources reached 2026-09-13

| URL | HTTP | Figure? |
|---|---|---|
| `files.smartsites.parentsquare.com/8070/enrollment_summary_09_15_25.pdf` | 200 | ✅ District Total **201,652** (Trad 180,282 + Charter 18,686 + ESE/Alt-Ed 2,684 — ⛔ the third term was missing until MARCO's 9/17 correction; Trad+Charter alone = 198,968); footer verbatim `Monday, September 15, 2025` |
| `files.smartsites.parentsquare.com/6888/enrollment_summary_05_15_26.pdf` | 200 | ✅ District Total **199,368** (Trad 178,409 + Charter 18,000); footer `Friday, May 15, 2026` |
| `files.smartsites.parentsquare.com/6888/fy27_adopted_budget_summary.pdf` | 200 | ✅ Table 1 *Full Time Equivalent Pupil Enrollment FY18–FY27*: **2026-27 = 228,198**, `Annual Increase 1,864`, `% Annual Increase 0.82%`; 2025-26 = 226,335. Board-adopted **2026-09-08** |
| `ocps.net/enrollment-summary` | 200 | index of 182 PDFs, no inline figures |

## Clean negatives (SEARCH-BLOCKED / absent — recorded, not passed over)

- **No 2026-27 enrollment summary exists.** Series ends 5/15/2026. Probed `08_24_26`, `08_25_26`, `08_31_26`, `09_01_26`, `09_02_26`, `09_08_26`, `09_15_26` against both folder ids (`6888`, `8070`) — **all 403**, which is that store's response for an absent file. ⇒ **re-check after mid-Sep for `09_15_26`; that is the first primary on the new year.**
- **FLDOE fully blocked**, curl AND WebFetch: `fldoe.org/` **403** · `…/students.stml` **403** · `2526MembBySchool.xlsx` / `2627MembBySchool.xlsx` **403** · `edstats.fldoe.org` **connection failed (000)**. **No FL Survey 2 figure obtained.**
- **BoardDocs gated:** `ocps.net/134073_2` → 302 → `go.boarddocs.com/fla/orcpsfl/Board.nsf/Public` **403**; tenant guesses `fl/ocps`, `fl/ocpsfl`, `fl/ocpsb`, `fl/orangefl` all 404. **Sept-8 hearing agenda backup not reached.**
- `ocps.net/departments/*` is a **JS-only SPA shell** — `/student_enrollment` and `/budget` returned **byte-identical** bodies (md5 `1c04017d…`, both 374,245 B). ⚠️ **A byte-identical body across two different paths is the tell that a scrape is reading a shell, not content.**

## ⛔ Why the routed figures cannot be published as fact

| Check | Result |
|---|---|
| `201,652 − 7,672` | **= 193,980**, not ~191,000 |
| Is 191,000 a plausible traditional-only base? | **No — it EXCEEDS the traditional-only 180,282** |
| Is FTE differenceable against headcount? | **No — 228,198 FTE > 201,652 headcount** ⇒ different/weighted population (charter + dual-enrollment weighting) |
| Is `−7,672` in any district document? | **No.** Press-attributed to Supt. Maria Vazquez's **10-day count** report to the board (~late Aug 2026); **primary not yet published** |
| Is the causal quote in a district document? | **No.** Press-only. No hit for `hiring freeze`, `8.5 million`, `7,672` in the FY27 budget summary |

⚠️ **Do NOT quote `193,248` or `191,383` from the FY27 budget PDF as enrollment — they are DOLLAR AMOUNTS in financial tables.** A number of the right magnitude in the right document is exactly how a wrong figure gets sourced convincingly.

⭐ **Three distinct instruments, none sharing a basis — the 10-day count, the 9/15 headcount series, and budget FTE.** The routed *"−7,600 on ~191,000 ≈ −3.8%"* divides one instrument's delta by another's base.

⭐ **The fiscal tell that is more interesting than the enrollment number: the FY27 budget was ADOPTED 2026-09-08 — AFTER the late-August 10-day count — and still carries `+1,864 (+0.82%)`.** A budget book projecting growth against an actual count below it is exactly the shape of *"lost more than projected ⇒ $8.5M extra cuts."* **The narrative is coherent; the numbers are not comparable.**

## Inference audit (step 13a) — why pillar 7 does not move

1. **RIVAL MECHANISM, same direction, named by the district itself:** *"expansion of taxpayer-funded vouchers."* A voucher-driven shift from public to private schooling produces a **public-school enrollment decline with ZERO net out-migration.** **Declining birth rates** do the same. ⇒ **the statistic cannot separate migration from substitution, so it is not evidence for the migration pillar.**
2. **What would REFUTE a migration reading:** private/voucher enrollment rising by a comparable magnitude in the same county-year, or FLDOE Survey 2 showing the decline concentrated in grades inconsistent with household relocation.
3. **Confounds by SIGN:** the voucher and birth-rate confounds both cut **against** a migration reading; the immigration-enforcement confound cuts **toward** it. Both directions named rather than stopping at the flattering one.
4. **Unweighted causes:** the district listed four causes and assigned **no share to any**. Assigning one is the reader's inference, not the district's claim.

⇒ **Published as a press-tier claim with a named resolution path (OQ T), NOT as a CORAL finding. Pillar 7 UNCHANGED.**

---

# 2026-09-13 session evidence (GATE-CORAL-MSI-01 reading #6 — the grading record)

**Why here:** `STATUS.md` keeps the 9/13 *grade and obligations*; this is the *evidence* — the raw stamps, the verification legs, the full series and the instrument-integrity finding.

## The pull

| | |
|---|---|
| **Pulled** | 2026-09-13 ~12:0x ET (Sun), direct `curl` + browser UA |
| **URLs** | `https://www.parcllabs.com/research/markets/fl/{tampa,punta-gorda,north-port,cape-coral,lakeland}/metro` |
| **HTTP** | **200 on all five** (44,127 / 44,258 / 44,241 / 44,241 / 44,189 B) |
| **Page self-stamp** | **`Updated: 9/13/2026`** — identical verbatim string on **all five** pages |
| **Prior stamp (reading #5)** | `Updated: 9/3/2026` ⇒ **the vintage CHANGED; this is a new observation, not a re-read of the same one** |

⚠️ **Stamp-extraction gotcha, recorded because it fails silently:** the rendered DOM is `Updated: <!-- -->9/13/2026`. A naive `grep -o 'Updated:[^<]*'` stops at the intervening HTML comment and returns **an empty stamp** — a false negative that would read as "the page carries no date." The date must be read across the comment node.

## Per-metro readings and verification

| Metro | MSI 9/13 | `<title>` | `og:description` | JSON `"value"` | 3-way agree | vs 9/2 |
|---|---:|---:|---:|---:|:--:|---:|
| Tampa | **7.15** | 7.15 | 7.15 | 7.15 | ✅ | +0.14 |
| Punta Gorda | **6.59** | 6.59 | 6.59 | 6.59 | ✅ | +0.07 |
| North Port | **6.27** | 6.27 | 6.27 | 6.27 | ✅ | −0.02 |
| Cape Coral | **5.91** | 5.91 | 5.91 | 5.91 | ✅ | −0.04 |
| Lakeland | **6.01** | 6.01 | 6.01 | 6.01 | ✅ | +0.04 |

**Every value read three independent ways from the fetched HTML; all agree to the hundredth on all five metros.**

## Full series — 7/8 → 9/13 (six readings)

| Metro | 7/8 | 7/23 | 8/3 | 8/23 | 9/2 | **9/13** |
|---|---:|---:|---:|---:|---:|---:|
| Tampa | 6.90 | 6.96 | 6.99 | 7.05 | 7.01 | **7.15** ⭐ series high |
| Punta Gorda | 6.90 | 6.82 | 6.75 | 6.58 | 6.52 | **6.59** |
| North Port | 6.45 | 6.45 | 6.43 | 6.39 | 6.29 | **6.27** |
| Cape Coral | 6.12 | 6.20 | 6.07 | 6.02 | 5.95 | **5.91** |
| Lakeland | 6.09 | 6.09 | 6.04 | 6.03 | 5.97 | **6.01** ⭐ re-crossed above |
| **Breadth >6.0** | 5/5 | 5/5 | 5/5 | 5/5 | **3/5** | **4/5** |

## The grade, leg by leg against the frozen 8/23 letter

| Leg of the letter | Required | Observed 9/13 | ✅ |
|---|---|---|:--:|
| Breadth, reading 1 | <5-of-5 | 9/2 = **3-of-5** | ✅ |
| Breadth, reading 2 | <5-of-5 | 9/13 = **4-of-5** | ✅ |
| Spacing | **≥10 days** after reading 1 | **11d** observed (9/2→9/13); **10d** by page vintage (9/3→9/13) — ≥10 on **both** clocks | ✅ |
| Consecutive | no countable reading between | none taken or logged: KB ends **ML-CORAL-074** (9/2); no CORAL commit between `53dc298b6` and this session | ✅ |

**⇒ ALL FOUR LEGS MET ⇒ 🔴→🟠, SUPPLY-SIDE PRICE-DISCOVERY LEG ONLY.**

## ⚠️ Instrument integrity — the listings field (ML-CORAL-079)

| | 9/2 | **9/13** |
|---|---|---|
| Active-listing count in server HTML | **absent** (SEARCH-NOT-FOUND) | **present, renders `Total Active Listings · 0`** on all five |
| Backing numeric field in payload | none | **none** — zero matches for any `*listing*` numeric key |
| Truth | unknown | **still unknown.** Tampa had **26,801** on 8/23; a true 0 is impossible |

⇒ **A hydration placeholder, not a measurement.** ⛔ **Never carry "0 listings."** The absence got **worse by becoming present**: a field that was honestly missing is now dishonestly filled, so a downstream presence/completeness check **passes** while the value is fabrication. Price-cut share likewise absent (prose only, no number). **This is the discriminator the MSI inference audit needs** — see OQ L.

---

# 2026-09-02 session evidence (moved here from `STATUS.md` at write time, VERBATIM — read-cap rule 4b)

**Why here:** `STATUS.md` keeps the 9/2 *findings and obligations*; this is the *evidence* behind them — the MSI per-metro series, the Freddie methodology quote, the four-perimeter table and the instrument-integrity limits. **Receipt: 9,146 B at extraction.**

## 9/2 (Wed) — MSI BREADTH BREAKS (reading 1 of 2) · THE STATEWIDE SIGN QUESTION DISSOLVES · PEAK SEASON WITH ZERO HURRICANES — READ FIRST

**1. 🔴 GATE-CORAL-MSI-01 — reading #5, and breadth BREAKS for the first time since the leg fired.** Parcl metro pages pulled direct 2026-09-02 ~22:0x ET; **all five pages self-stamp `"Updated: 9/3/2026"`** (recorded verbatim — the stamp is one day AHEAD of the ET pull date, consistent with the site stamping in UTC; 22:0x ET = 02:0x UTC 9/3).

| Metro | MSI 9/2 | vs 8/23 | >6.0? |
|---|---:|---:|:--:|
| Tampa | **7.01** | 7.05 → −0.04 | ✅ |
| Punta Gorda | **6.52** | 6.58 → −0.06 | ✅ |
| North Port | **6.29** | 6.39 → −0.10 | ✅ |
| **Cape Coral** | **5.95** | 6.02 → **−0.07** | ❌ |
| **Lakeland** | **5.97** | 6.03 → **−0.06** | ❌ |

**⇒ 3-of-5 >6.0. Breadth condition NOT met.** Full series (7/8 → 7/23 → 8/3 → 8/23 → 9/2): Tampa 6.9 → 6.96 → 6.99 → 7.05 → **7.01** (rolls over after 4 straight rises) · Punta Gorda 6.9 → 6.82 → 6.75 → 6.58 → **6.52** (−0.38 cumulative) · North Port 6.45 → 6.45 → 6.43 → 6.39 → **6.29** · Cape Coral 6.12 → 6.2 → 6.07 → 6.02 → **5.95** · Lakeland 6.09 → 6.09 → 6.04 → 6.03 → **5.97**. **ALL FIVE now fall together — the first reading with no riser.**

⛔ **GRADED ON THE FROZEN LETTER, NOT RE-FITTED: this is sub-threshold reading ONE of the two the rule requires. The leg stays 🔴. The clock starts. Nothing else changes in either direction.** The 8/23 rule anticipated exactly this and the anti-noise leg is doing exactly its job — Cape Coral and Lakeland went sub-threshold by **0.05 and 0.03**, which is the rounding-error de-fire the spacing leg exists to refuse. **Second reading must be ≥10 days after this one ⇒ earliest 2026-09-13** (taken off the **9/3** page vintage, not the 9/2 pull, per the rule's own symmetry note that spacing moves toward MORE, never less).

⚠️ **Instrument-integrity note, stated as a limit rather than passed over:** the per-metro **active-listing counts and price-cut shares were NOT retrievable this reading** — Parcl now renders them client-side (server HTML shows `Total Active Listings · 0` and `Loading…`), so prior readings' companion figures (e.g. 8/23 Tampa 26,801 listings / 51% cutting) have **no 9/2 counterpart**. **SEARCH-NOT-FOUND, not zero.** The MSI values themselves are **VERIFIED twice independently** — the rendered page and the raw `<title>` element of the curl'd HTML agree to the hundredth on all five metros. ⭐ **The graded quantity is intact; only its context is missing.** Do not carry "0 listings" anywhere.

**2. ⭐⭐ THE THREE-STATEWIDE-SIGN QUESTION IS RESOLVED — and the answer is that there was never a sign conflict, because one instrument cannot see condos at all.** PROME routed HOMER's FMHPI FL +1.68% SA (July) on 8/31 as *"a THIRD statewide sign"* against ZHVI-negative and CORAL's median. **Checked at the Freddie primary, methodology verbatim:**

> *"Data are limited to single-family detached and townhome properties that are financed by first-lien conventional and conforming loans. The FMHPI further excludes planned unit developments (PUDs), condominium, and cooperative properties."*

⇒ **FMHPI is blind to the Florida condominium stock by construction.** It cannot corroborate, contradict, or bear on CORAL's core subject. **Composition before contradiction — and here composition dissolves the contradiction entirely.** Naming the three perimeters side by side:

| Instrument | Basis | Geography | Property types | Vintage | Reading |
|---|---|---|---|---|---|
| **FMHPI FL** | Repeat-sales, **constant-quality**, SA | **Statewide** | SF-detached + townhome; **condo/co-op/PUD EXCLUDED**; conforming conventional only | **Jul 2026** | **+1.68% YoY** |
| FL Realtors SF median | **Mix statistic** (midpoint of what transacted) | Statewide | Single-family, all financing | Jul 2026 | **+3.7% YoY** |
| FL Realtors condo/TH median | **Mix statistic** | Statewide | Condo/townhouse, all financing | Jul 2026 | **0.0% YoY** |
| ZHVI, FL counties in the US top-50 | Mix-controlled, **full stock** (transacted or not) | **County subset — NOT statewide** | All types | **Jun 2026** | every one **negative YoY** |

⭐ **Once the perimeters are named there is no three-way disagreement.** On **single-family** both statewide instruments point the **same way** (+1.68% constant-quality, +3.7% mix) — the gap between them is the mix premium, not a sign conflict. The **condo** leg (0.0%) has **no constant-quality counterpart in hand at all**. The **ZHVI** leg is a **county subset on a different month** and was never a statewide sign — it belongs with the metro cut, not in this comparison.

⛔ **VINTAGE CORRECTION owed back to PROME/HOMER:** the routed packet set FMHPI July against *"your median +4.9%"*. **+4.9% is the JUNE single-family figure.** CORAL's July SF median is **+3.7%** (FL Realtors July, pub 8/17, PRIMARY). The comparison as routed was July-vs-June; corrected like-for-like the gap narrows from 3.2pp to **2.0pp**.

⭐ **THE ONE FIGURE THE DESK PUBLISHES** *(the one-figure rule binds per METRIC; "FL house prices" and "FL condo prices" are two metrics, and collapsing them to one number would be the error, not the fix)*:
> **FL statewide single-family, constant-quality: `+1.68% YoY SA, July 2026` (FMHPI FL, Freddie issuer master file).** Cite the perimeter with it — **excludes condo/co-op/PUD, conforming conventional only.**
> **FL statewide condo/townhouse: `$295,000 median, 0.0% YoY, July 2026` (FL Realtors, PRIMARY), published EXPLICITLY as a mix statistic** — because **no constant-quality statewide FL condo index is in hand.** That absence is now a named gap with a resolution path (below), not a silence.

⚠️ **And the caveat that matters most for this desk, because it cuts at CORAL's own mechanism:** FMHPI covers **only conforming conventional financed** transactions. FL cash share was **51.0% in July** (FL Realtors) — so **FMHPI sees under half the FL market by count, and the half it cannot see is precisely the cash channel CORAL identified as the price-discovery mechanism** (ML-CORAL-049: cash end-user capitulation-clearing marks collateral DOWN via appraisal comps). **A rising FMHPI is therefore not evidence against the capitulation-clearing read — the instrument is structurally blind to it.** `[[finding_instrument_measures_a_superset_of_the_thesis_subject]]` in its mirror form: here the instrument measures a **subset**, and the excluded part is the thesis.
⛔ **Nothing in this reconcile changes a colour, a gate, a band or the thesis.** It settles which number the desk publishes and on what basis. **No threshold set or moved.**

**3. Hurricane — peak season, and the tail keeps NOT arriving.** NHC Tropical Weather Outlook **8:00 PM EDT Wed Sep 2 2026** (PRIMARY): *"Tropical cyclone formation is not expected during the next 7 days."* One system in the basin — **TD Edouard, inland over eastern Texas**, final NHC advisory issued, handed to WPC as a flood threat. **Season = 5 named / ZERO hurricanes** (NHC 2026 archive: Arthur · Bertha · Cristobal · Dolly · Edouard — **all five archived as Tropical Storm**). Two formed while dark: **Dolly** (~8/28, degenerated to an open wave near the Leewards) and **Edouard** (TX landfall). ⇒ **NO FL LANDFALL. The 🔴 insurance flip did NOT fire — graded on its own letter, which is landfall-gated; no advisory names Florida.** ⭐ **A 7-day no-formation outlook at the ~9/10 climatological peak, with zero hurricanes through five named storms, HARDENS the AEOLUS soft-market asymmetry** — CSU's remainder-of-season **7% FL-Peninsula / 9% FL-panhandle-Gulf** major-landfall probabilities are being run down by the calendar onto a market priced −15/−30%. **The pricing makes the tail expensive, not the frequency.**

**4. Mail DRAINED 7-of-7** (CREED · RED · DAEDALUS ×2 · PROME ×3) — dispositions in `board_log.tsv`, files in `inbox/processed/`. Substantive outcomes: **pillar 4 stays 🟡 and its REASON is rewritten** on CREED's evidence (the feed is structurally thin, not stale — CREED's monthly PDF class has **no geographic layer at all**, so "FL-metro CMBS delinquencies" is **permanently undeliverable** from it; a 🟢 there would have re-created the exact defect the 🟡 was raised for) · **RED's two rows CONFIRMED** on CORAL's word · **DAEDALUS mtime flag ENCODED** · **WQ-86 join rule wired** into the fire procedure.

**5. READ-CAP remedy EXECUTED** (DAEDALUS P1, Will-ruled 8/28). STATUS was **95,195 B = 292% of the 32,550 B budget / 175% of the 54,250 B cap** — over the cap, a boot Read returns a **partial file with no error**, and what vanishes is whatever sits LAST: **this desk's Will-facing BOTTOM LINE**. Remedy = **hot/cold split + rotation**, verbatim, crc-verified by recomputation. **Obligation audit run before and after: 34 owed actions/watches in, 34 out** — audited by OBLIGATION, not by byte, because a byte check passes while an owed action silently disappears.

---


---

# OPEN QUESTIONS — full text as at 2026-09-02 (elaboration; the OWED TABLE in `STATUS.md` is canonical for WHAT IS OWED)

⚠️ **`STATUS.md` carries the canonical MSI stand-down letter and the owed-item table. This copy is the reasoning behind each item — resolution paths, prior failed routes, discriminators. On any disagreement about WHAT IS OWED, `STATUS.md` wins.** Receipt: 8,279 B at extraction.

## OPEN QUESTIONS / NEXT SESSION

**A. 🔴 [RULED 2026-08-23 — WILL, IN-SESSION, VERBATIM "accept" — CANONICAL LETTER LIVES HERE]** The 🔴 supply-side price-discovery leg fired 7/23 on a Will-ratified breadth+sustain condition with **no falsifier ever registered**. That gap is closed. **This is the canonical text; `PROME/GATES.tsv` `GATE-CORAL-MSI-01` is a POINTER — on any disagreement, this surface wins and the GATES row is the copy to fix (PAT-006).**

> ### 🔴 MSI SUPPLY-SIDE LEG — REGISTERED STAND-DOWN CONDITION (Will-ruled 2026-08-23, adopted unamended)
> **Breadth <5-of-5 FL metros with Parcl MSI >6.0, on TWO CONSECUTIVE readings ≥10 DAYS APART ⇒ 🔴→🟠.**
>
> ⛔ **BOTH LEGS BIND — neither is decorative:**
> 1. **A single sub-threshold reading does NOT stand the leg down.** One reading below 5-of-5 changes nothing; it starts a clock, it does not ring a bell.
> 2. **Two readings closer than 10 days do NOT count as two.** The second reading must be **≥10 days after** the first sub-threshold reading. A pair taken 3 days apart is ONE observation for this purpose, however many times the pages are pulled.
>
> ⭐ **The spacing is the ANTI-NOISE leg and it is the load-bearing one.**
> **Scope, unchanged in both directions: the SUPPLY-SIDE PRICE-DISCOVERY LEG ONLY.** The bank-transmission rail and CORAL's overall 🟠 state are untouched whether this fires or stands down.
> **Symmetry note (why this form):** the leg FIRED on persistence (breadth sustained ~15d), so it stands down on persistence too. Any future amendment should move the spacing **toward more**, never less.

**⏱️ CURRENT STATE UNDER THE RULE — THE CLOCK IS RUNNING (started 2026-09-02).**
- **Sub-threshold reading 1 of 2: 2026-09-02** (page vintage self-stamped `"Updated: 9/3/2026"`) — **3-of-5 >6.0**; Cape Coral 5.95, Lakeland 5.97.
- **Reading 2 of 2: NOT BEFORE 2026-09-13** (≥10 days after the 9/3 page vintage — the later of the two candidate dates, per the rule's own "toward more, never less").
- **Leg state today: 🔴 HOLDS.** ⛔ A pull before 9/13 is **the same observation** and cannot be counted, however many times the pages are fetched.
- **If reading 2 is also <5-of-5 ⇒ 🔴→🟠 on the supply-side leg ONLY.** If reading 2 is back to 5-of-5, the clock **resets** and the next sub-threshold reading starts a fresh one.
- ⚠️ **Do not re-fit at the second reading.** The rule was written before the data turned; grade it as written.

**B. [CARRIED] The Miami discriminator — needs a SUBMARKET cut before it can discriminate.** Miami for-sale loosest in the nation (154% more sellers than buyers) while rental concession share (28.6%) is among the tightest — the signature of an **ownership-specific** cost shock rather than demand loss. **But a supply-composition reading is at least as good** (concessions concentrating in Brickell/Downtown/Edgewater new-build while ~7% MF vacancy means older stock is not discounting), and **HOMER weakened its own hypothesis.** ⇒ **A QUESTION with a named resolution path: a submarket-level concession cut.** Metro levels **single-sourced**; only the *relationship* is second-sourced. Coordinate HOMER (Miami metro theirs, statewide mine).

**C. [SHARPENED 9/2 — the search is CLOSED, the question is not] The Orlando/FL hotel portfolio.** ✅ **CREED independently re-extracted the Trepp primaries (8/27) and confirmed the trace exactly** — a second independent read, so the relayed claim is upgraded to VERIFIED. ⛔ **Identity now ruled out STRUCTURALLY, not by a failed search:** every monthly Delinquency Report is 5 pages, exactly two tables, **both national, neither geographic**; the July Special Servicing report has **zero** geographic mentions. **Close "is it in Trepp's monthly?" permanently.** Only path = **CMBS deal-level remittance (Trepp/DBRS)**. **July names no FL asset ⇒ no re-default through July** *(limit: one outside the top five is invisible here)*. ⚠️ **CREED's noise caveat ADOPTED, and it cuts against over-reading this:** national lodging DQ moves **|MoM| mean 72bp, max 137bp (n=6)**, so the FL-cure month's −79bp is **1.10× typical — and Mar→Apr was ALSO −79bp with no FL asset named.** ⇒ **The portfolio is identifiable because Trepp NAMED it, not because the move was unusual; one named asset in four months is NOT evidence FL drives the national series.** Does not reopen the bank window.

**D. [CARRIED] The warrantability spread cannot be measured yet.** Earliest honest read **~Oct–Nov** (August-application loans have not closed); anything earlier is anticipation, not measurement. **Sub-question owed: how many FL associations already carry a per-unit master-policy deductible >$50,000?** — a direct, countable insurance→warrantability wire CORAL owns both ends of. **Second GSE gate dated 2027-01-04: required reserve funding 10% → 15%.** ⚠️ **SEL-2026-05 loosening (≤10-unit projects, FL PERS retirement): effective dates still UNKNOWN — flagged OPEN, not adopted.**

**E. [CARRIED — OLDEST UN-WORKED ITEM] Amendment 3 ruling — still unlocated.** Judge **David Frank, 2nd Judicial Circuit (Leon County)** heard three consolidated ballot-language challenges **7/29**, did not rule from the bench, set an August briefing deadline whose date has **never been confirmed**. ⛔ **Pre-registration ML-CORAL-042 stays UNRESOLVED — do not score any branch.** Remedy sought is a **rewrite, not removal**. ⚠️ **The news-outlet path has now failed three times (8/3, 8/23, not re-tried 9/2) — try COURT-DOCKET routes, not outlets.** Feeds falsify criterion 6 and the **Nov 3** prior.

**F. [CARRIED] Ocala June-2026 metro UR — still owed.** BLS bot-blocked, FRED 403, deptofnumbers retired; a promising article was a **June-2025 decoy**. **Next route: FloridaCommerce LMS primary** (`lmsresources.labormarketinfo.com`). ⭐ Baseline salvaged: Marion County's *normal* June shape is **+0.6pp**, so a ~+0.5-0.6pp rise is **not** signal.

**G. [CARRIED] Citizens 8/31 month-end — OWED NOW, and it is the first series that can show the 8/18 assumption round.** Base **278,196 (7/31)**. ⭐ **Watch the personal/commercial SPLIT, not the total.**

**H. [CARRIED — BUILD BEFORE 11/15] Bankruptcy tripwire instrument.** Ch.7 per capita M.D.+S.D. Fla (AOUSC quarterly), tripwire **>~230/100k**. ⛔ **Falsify criterion 5 scored UNGRADED (0) because it went untracked June→August. An unobserved criterion is a defect, not a pass** — with no instrument by 11/15 it scores 0 again for the same reason.

**I. [CARRIED] Receivership/termination count** — no FL building in active termination/receivership beyond *Biscayne 21*; NEW variable = Two Roads' "economic waste" equitable-termination suit, unresolved.

**J. [CARRIED] The condo price-band test — required before the composition claim can EVER go load-bearing.** Pull **condo unit sales by price band, sub-$300K especially — UNITS, never SHARE** (a high-end surge cuts the low end's share with zero low-end units lost, so a share test confirms the thesis whether or not it is true). Not in the monthly summary; a separate report.

**K. ⭐ [NEW 9/2] No constant-quality statewide FL CONDO price index is in hand — and that gap is now load-bearing.** FMHPI **excludes condos by construction**, so the desk's only statewide condo price signal is a **mix statistic** (FL Realtors median). Every composition argument this desk makes about condos therefore rests on an instrument that cannot control for composition. **Resolution paths to test, in order:** FHFA **expanded-data** HPI (includes condos in some series) · Case-Shiller condo indices (Miami-area, not statewide) · FL Realtors band-level cut (OQ J). **Until one lands, publish the condo median AS a mix statistic and never as a price-level trend.**

**L. ⭐ [NEW 9/2] The Parcl sub-metrics went client-side.** Active-listing counts and price-cut shares are no longer in the server HTML. The MSI grade is unaffected (title element), but **the companion context is gone** and the second reading (≥9/13) will face the same wall. **Owed: find a retrieval route for listings/price-cut share before 9/13**, or record their absence explicitly on that reading rather than silently.

---


---

# BOTTOM LINE — full text as at 2026-09-02 (pre-compaction, verbatim)

## BOTTOM LINE

Florida is repricing as the "Coral Bleaching" mechanism predicts, and the call stays **🟠 overall with the supply-side price-discovery leg 🔴** — but **the leg's own falsifier started running today**, and the honest restatement of the split is unchanged from 8/23: **VOLUME is improving, PRICE is not.**

**The single most important thing that happened: the 🔴 leg's breadth broke for the first time since it fired, and the rule held.** All five metros fell together — the first reading with no riser — and Cape Coral (5.95) and Lakeland (5.97) crossed below 6.0 by **0.05 and 0.03**. ⭐ **That is precisely the rounding-error de-fire the 8/23 anti-noise leg was written to refuse, and it refused it: the leg stays 🔴 and a second confirming reading cannot legally arrive before 9/13.** Asking Will for a pre-registered falsifier ten days before the data turned is the reason today was a mechanical grade rather than an improvisation. ⚠️ **Do not pre-judge the second reading in either direction** — three metros remain comfortably above (Tampa 7.01, Punta Gorda 6.52, North Port 6.29), and a single metro recovering 0.05 resets the clock entirely.

**The statewide price question turned out to be a perimeter question, and that dissolved it.** Of the three "statewide signs," **FMHPI excludes condominiums by construction** (verbatim at the Freddie primary) so it never had standing on CORAL's subject, and **ZHVI is a county subset on a different month** — never statewide. What remains is a single-family pair that **agrees in sign** (+1.68% constant-quality, +3.7% mix) and a condo median at 0.0% with **no constant-quality counterpart in existence at this desk** — the more useful output being that **new named gap**. ⚠️ **The sharpest caveat cuts at my own mechanism, so it is stated loudest: FMHPI covers only conforming conventional financed sales while FL cash share is 51% — it is structurally blind to the cash capitulation-clearing channel this desk says is doing the price discovery.** A rising FMHPI is not evidence against that read; it is an instrument that cannot see it.

**What did not move, and it is still the thing that matters. Bank-loss transmission remains unconfirmed** — Q2 closed **7-of-7 benign**, the sharpest pre-registered tell **falsified**, and REGINALD's leading-bucket close (4-of-4 REVERT) graded the last owed observable. Rail **NOT met, NOT armed**; next re-test **Q3 ~late Oct**. **Household and collateral stress must still not be read as banks breaking.**

**The hurricane tail keeps not arriving, and that is now a positioned fact rather than a wait.** Five named storms, **zero hurricanes**, no FL landfall, and a **7-day no-formation outlook at the climatological peak.** The residual is a low-probability landfall onto a −15/−30%-priced market — **the pricing, not the frequency, is what would make it expensive.**

⚠️ **Carried as gaps, not findings:** the **Miami discriminator** (a question until a submarket cut exists) · the **FL hotel portfolio's identity** (search now closed structurally — deal-level remittance only — and CREED's noise check says one named asset in four months is not a signal about Florida) · the **Amendment 3 ruling** (unlocated on three attempts; switch to court dockets) · the **bankruptcy instrument** (unbuilt, and criterion 5 scores 0 again on 11/15 if it stays that way).

**Next:** **≥9/13 — the MSI second reading, the one that can stand the leg down** (do not pull earlier and count it) · **Citizens 8/31 month-end, owed now — watch the personal/commercial split** · **~9/10 peak hurricane season** · **~9/17 FL Realtors August** — does the condo median go negative after 0.0%, and does supply tighten a 5th time? Read price and volume as **separate legs** · **9/8 Canadian counter-tariffs** (MARCO owns the fold) · **~Oct–Nov: first honest read on warrantability friction** · **late Oct: Q3 bank prints** · **Nov 3 Amendment 3**, still the biggest two-sided forward variable · **Sun Nov 15 — the pre-registered falsify grade** (baseline 1.5 of 6; ⛔ do not re-derive the decision rule and do not reword a criterion).

*CORAL: tracking the bleaching of Florida's condo market. Evidence detail → `STATUS_DETAIL.md` · session history → `archive/STATUS_SESSIONS_20260721-20260823.md` · prior dashboard → `workbook/STATUS_archive_20260325.md`.*

---

# 2026-09-13 STATUS hot-surface blocks — ROTATED OUT OF `STATUS.md` 2026-09-28 (read-cap rule 5 remedy)

**Why:** `STATUS.md` stood at 32,493 B = 100% of the 32,550 B budget at the 9/28 boot (DAEDALUS PR#6 ask: rotate to <22,785 B, not to the band). **Content = the five blocks below, VERBATIM from `STATUS.md` at commit `7035b2b3b`**, each headed with its source line range. Nothing edited, reordered or summarised. **The Will-ruled MSI-01 letter (STATUS OQ §A, the quoted block) was NOT rotated — it stays canonical in `STATUS.md`.**

**Receipt (recomputed over the concatenated extracted segments at write time):** **17,678 B · crc32 `5ff2d9aa`**

## [rotated] 9/13 READ-FIRST block — STATUS.md L10–L42 @ 7035b2b3b

## 9/13 (Sun) — 🟠 MSI LEG STANDS DOWN ON A RULE THAT FIRED AGAINST THE DATA'S DIRECTION — READ FIRST

⭐ **Full evidence — per-metro series, verbatim stamps, the triple-verification legs, the listings-placeholder finding → `STATUS_DETAIL.md` § "2026-09-13 session evidence".** *(The 9/2 session block that stood here is preserved VERBATIM at `STATUS_DETAIL.md` § "2026-09-02 session evidence".)*

**1. 🟠 GATE-CORAL-MSI-01 — reading #6. The stand-down condition is MET.** Parcl metro pages pulled direct 2026-09-13 ~12:0x ET, HTTP 200 on all five; **all five self-stamp `Updated: 9/13/2026`** (verbatim) — a **NEW** vintage vs the 9/3 pages of reading #5, so this is a new observation, not a re-read.

| Metro | MSI 9/2 | **MSI 9/13** | Δ | >6.0? |
|---|---:|---:|---:|:--:|
| Tampa | 7.01 | **7.15** | **+0.14** | ✅ |
| Punta Gorda | 6.52 | **6.59** | +0.07 | ✅ |
| North Port | 6.29 | **6.27** | −0.02 | ✅ |
| **Cape Coral** | 5.95 | **5.91** | −0.04 | ❌ |
| **Lakeland** | 5.97 | **6.01** | **+0.04** | ✅ |

**⇒ 4-of-5 >6.0. <5-of-5 ⇒ SUB-THRESHOLD READING 2 OF 2.**

⛔ **GRADED ON THE FROZEN 8/23 LETTER, NOT RE-FITTED.** All three legs check out independently: reading 1 (9/2) 3-of-5 **<5-of-5** ✅ · reading 2 (9/13) 4-of-5 **<5-of-5** ✅ · spacing **11 days** by observation and **10 days** by page vintage, both **≥10** ✅ · **CONSECUTIVE** — no MSI reading was taken or logged between 9/2 and 9/13 (KB ends at ML-CORAL-074; no CORAL commit between) ✅. **⇒ 🔴→🟠 ON THE SUPPLY-SIDE PRICE-DISCOVERY LEG ONLY.**

⛔⛔ **SCOPE, RESTATED BECAUSE THIS IS THE CELL SOMEONE ACTS ON: CORAL's OVERALL STATE STAYS 🟠 AND THE BANK-TRANSMISSION RAIL IS UNTOUCHED — NOT MET, NOT ARMED, in BOTH directions.** A supply-side leg standing down is **not** a Florida all-clear and is **not** evidence about bank transmission. Next bank re-test is still **Q3, ~late Oct**.

**⚠️⚠️ THE FINDING THAT MATTERS MORE THAN THE GRADE: the rule stood the leg down while its own underlying series moved the OTHER way.** Between the two readings **three of five metros ROSE**, **Lakeland re-crossed ABOVE the threshold** (5.97 → 6.01), and **Tampa printed the highest MSI in the whole series** (6.9 → 6.96 → 6.99 → 7.05 → 7.01 → **7.15**). Breadth fails on **Cape Coral alone, 0.09 under the line.** ⭐ **The 8/23 anti-noise leg guarded the TIME dimension and left the LEVEL dimension unguarded** — it was written to refuse a rounding-error de-fire and it has now produced one by a different route: a single metro a rounding-distance below 6.0 can hold the stand-down open indefinitely while the other four strengthen. **That is a rule defect, and it is Will's to rule on PROSPECTIVELY — CORAL proposes and does not self-apply, exactly as on 8/23 when the fire had no falsifier.** ⛔ **The defect does NOT change today's grade.** Re-fitting a rule at the grading table because the result is inconvenient is the precise failure the pre-registration exists to prevent, and the rule was written on 8/23 **before** the data turned.

**⛔ WHAT I AM NOT CLAIMING — inference audit (step 13a).** A rising MSI is **not** published here as "seller stress is intensifying." **RIVAL MECHANISM, same direction:** MSI can rise because the *remaining listing pool* is more distressed (composition) rather than because *more sellers* are motivated (breadth) — both push the index up, so **the index level cannot separate them.** ⭐ **The discriminator is UNIT VOLUME — active listing counts — and that is exactly what is no longer retrievable (OQ L).** So the MSI moves are published as **measured values only**, with the causal upgrade **explicitly declined**. This makes OQ L matter *more*, not less.

**2. ⚠️ INSTRUMENT INTEGRITY — the Parcl listings field got WORSE, not better, and in the way that evades review.** On 9/2 the per-metro active-listing count was **absent** from the server HTML (SEARCH-NOT-FOUND). On 9/13 it is **present and renders as a literal `0`** (`Total Active Listings · 0`) on **all five** metros — with **no backing numeric field anywhere in the payload** (verified: zero matches for any `*listing*` numeric key). **Tampa carried 26,801 active listings on 8/23; a true 0 is impossible.** ⇒ **It is a hydration placeholder, not a measurement.** ⛔ **DO NOT carry "0 listings" and do not let it satisfy a presence check** — a required field satisfied by a placeholder passes every presence audit while being pure fabrication downstream. **OQ L remains UNRESOLVED and is now higher-priority**, because it is also the discriminator the inference audit above just named. Price-cut share likewise absent (prose only, no number).

**3. Verification legs (detail → `STATUS_DETAIL.md`):** every MSI value read **three independent ways** — `<title>`, `og:description`, embedded JSON `"value"` — **all agree to the hundredth on all five metros.** Stamps read verbatim across an intervening HTML comment node (the naive grep returns an empty stamp — a silent false negative).

**4. STILL LIVE FROM 9/2, unchanged and not re-derived** *(full text → `STATUS_DETAIL.md`)*: **FMHPI excludes condominiums by construction**, so the "three statewide signs" conflict dissolved — it was a perimeter question. ⭐ **THE ONE FIGURE THE DESK PUBLISHES** *(binds per METRIC — FL house prices and FL condo prices are two metrics)*:
> **FL statewide single-family, constant-quality: `+1.68% YoY SA, July 2026` (FMHPI FL, Freddie issuer master file)** — **excludes condo/co-op/PUD; conforming conventional only.**
> **FL statewide condo/townhouse: `$295,000 median, 0.0% YoY, July 2026` (FL Realtors, PRIMARY), EXPLICITLY a mix statistic** — no constant-quality statewide FL condo index is in hand (OQ K).
> ⚠️ **The caveat that cuts at my own mechanism: FMHPI sees only conforming conventional financed sales while FL cash share was 51.0% in July** — structurally blind to the cash capitulation-clearing channel this desk says is doing the price discovery. **A rising FMHPI is not evidence against that read.**


## [rotated] OQ A resolved-state bullets — STATUS.md L105–L111 @ 7035b2b3b

**✅ RESOLVED STATE — THE CLOCK RAN AND THE CONDITION WAS MET (2026-09-02 → 2026-09-13).**
- **Sub-threshold reading 1 of 2: 2026-09-02** (page vintage `Updated: 9/3/2026`) — **3-of-5 >6.0**; Cape Coral 5.95, Lakeland 5.97.
- **Sub-threshold reading 2 of 2: 2026-09-13** (page vintage `Updated: 9/13/2026`) — **4-of-5 >6.0**; **Cape Coral 5.91 the only metro under.** Spacing **11 days** observed / **10 days** by page vintage — **≥10 on both clocks.** No reading taken in between ⇒ **CONSECUTIVE.**
- **⇒ CONDITION MET. LEG STATE: 🟠 (stood down 2026-09-13 from 🔴).** ⛔ **Supply-side price-discovery leg ONLY** — CORAL overall **🟠 unchanged**, bank-transmission rail **NOT met, NOT armed, unchanged in both directions.**
- **The leg did NOT stand down because Florida improved.** It stood down because breadth is a **count**, and one metro (Cape Coral) sits **0.09** below 6.0 while the other four are above and three of five ROSE. ⭐ **Registered as a rule defect for Will to rule on PROSPECTIVELY** — the 8/23 letter guards SPACING but not LEVEL, so a single laggard can hold a stand-down open while the signal strengthens. ⛔ **CORAL proposes; CORAL does not self-apply, and did not re-fit the rule at the grading table.** → escalated to PROME 9/13 (OQ S).
- **Re-fire:** the 8/23 letter registers a stand-down and **no re-fire condition**. ⚠️ **That is the mirror of the gap closed on 8/23 and it is now the live one** — if breadth returns to 5-of-5 there is no registered rule to take the leg back to 🔴. **Named, not self-answered** (OQ S).


## [rotated] FL ENROLLMENT (9/13 version, pre-MARCO reconcile) — STATUS.md L140–L152 @ 7035b2b3b

## FL ENROLLMENT — the one figure, for MARCO to reconcile against (SIG-W-20260911-002)

⛔ **THE ROUTED HEADLINE DOES NOT RECONCILE AT PRIMARY. CORAL DOES NOT PUBLISH IT AS A FACT.** WALTER routed *"Orange County FL schools −7,600 students YoY on ~191,000, district names housing affordability + immigration law."* **Primary verification run 9/13 at OCPS direct** (full table, URLs and clean negatives → `STATUS_DETAIL.md` § "2026-09-13 FL enrollment verification").

⭐ **THE ONE FIGURE CORAL PUBLISHES:** **OCPS district total enrollment `201,652` — headcount, vintage `2025-09-15`, source: OCPS "Enrollment Summary by School/Grade" PDF (PRIMARY).** Same series **`199,368` at 2026-05-15.** ⛔ **No 2026-27 file exists yet** (every 2026-27 filename probed returns 403 = absent), **so no comparable-basis YoY is available at all.**

⛔ **THREE INSTRUMENTS, NO SHARED BASIS — do not difference them.** (a) the **headcount** series above · (b) **FY27 Adopted Budget K-12 FTE `228,198, +0.82%`** (PRIMARY, adopted **2026-09-08**) · (c) the **−7,672** claim, off the district's **10-DAY COUNT** (~late Aug 2026), **press-tier, primary unpublished.** `201,652 − 7,672 = 193,980`, **not ~191,000**; 191,000 **exceeds** the traditional-only 180,282; **FTE ≠ headcount.**
⭐ **The sharper fiscal tell than the enrollment number: the FY27 budget was ADOPTED 2026-09-08 — AFTER the late-Aug 10-day count — and still carries a +0.82% INCREASE.** A budget projecting growth against an actual count below it is exactly what *"lost more than projected ⇒ $8.5M extra cuts"* looks like. **The narrative is coherent; the numbers are not comparable.**

⛔ **INFERENCE AUDIT — THIS DOES NOT MOVE PILLAR 7 (MIGRATION), AND THE REASON IS NOT THE SOURCING.** **Rival mechanism moving the statistic the SAME direction, named by the district itself: "expansion of taxpayer-funded vouchers."** A voucher-driven shift from public to private schooling produces a **public-school enrollment decline with ZERO net out-migration**; declining birth rates do the same. ⇒ **Public-school enrollment cannot separate migration from substitution.** Causes are published **unweighted**, and the causal quote is **in no district-published document reached — press-only.** **Pillar 7 UNCHANGED; no colour moves.**
⚠️ **Correction to WALTER:** the signal's limit says *"single local-TV outlet"* — **it is multi-outlet** (WKMG · Spectrum 13 · CF Public Media · FOX 35), all sourcing 7,672 to Supt. Vazquez's 10-day report. Still press, not primary.
**Resolution path → OQ T:** the 2026-27 OCPS headcount file (re-check after mid-Sep), or **FLDOE PK-12 Survey 2 (October membership)**, the canonical FL count. ⚠️ **FLDOE, EDStats and OCPS BoardDocs were ALL 403/unreachable 9/13 — SEARCH-BLOCKED, never absent.**


## [rotated] FEEDS TO (9/13) — STATUS.md L153–L164 @ 7035b2b3b

## FEEDS TO

- **PROME** — 🟠 **MSI reading #6 GRADED: 4-of-5 >6.0 ⇒ second consecutive sub-threshold reading ≥10d apart ⇒ GATE-CORAL-MSI-01 STANDS DOWN 🔴→🟠, supply-side price-discovery leg ONLY.** Stamps `Updated: 9/13/2026` verbatim ×5, HTTP 200 ×5, MSI triple-verified. ⛔ **CORAL overall 🟠 and the bank rail are UNTOUCHED in both directions.** 🔴 **Two governance items for Will (OQ S): (a) the rule stood the leg down while 3 of 5 metros ROSE and Tampa hit a series high — it guards spacing, not level; (b) there is NO registered RE-FIRE condition.** Both **prospective** — today was graded as written. **PROME owns GATES.tsv; CORAL edited no PROME file.**
- **HOMER** *(via PROME — HOMER dark)* — **FMHPI cannot bear on the FL condo question: the Freddie methodology excludes condominiums verbatim.** ⛔ **Vintage correction: the FMHPI-vs-median comparison used CORAL's JUNE median (+4.9%); the July figure is +3.7%** — like-for-like the gap is 2.0pp, not 3.2pp. On single-family the two statewide instruments **agree in sign**; there was never a three-way conflict.
- **REGINALD** — bank rail **UNCHANGED: NOT met, NOT armed.** Q2 closed 7-of-7 benign; your 8/10 leading-bucket close consumed as owner-read, not re-derived. ⚠️ **Upstream-of-the-bridge correction to my 9/2 send: the MSI stand-down CLOCK has now RESOLVED — the leg is 🟠, not 🔴.** ⛔ **Do not read that as FL supply stress easing** — breadth failed on one metro 0.09 under while Tampa printed a series high 7.15. **Nothing about bank transmission changed.** Next re-test Q3 ~late Oct.
- **CREED** — ✅ **§5 ask GRANTED: pillar 4 STAYS 🟡, reason rewritten to yours** — "feed live but structurally thin; no FL geographic layer; named-loan prose only, ~1 event per 2 months." **A 🟢 would have re-created the defect the flag was raised for.** Your −79bp noise caveat **adopted into OQ C**; it materially weakens what CORAL was carrying. **Send the empty months — the zeros are the cadence.**
- **RED** — ✅ **BOTH ROWS CONFIRMED, not superseded** (KB-RED-046 · KB-RED-052): the **~70/30** split and its **~winter** anchoring **STAND on summer data**, and the summer evidence pushed **toward the 70% leg**: Q2 closed 7-of-7 benign with the sharpest pre-registered tell falsified. **Re-date Stale_By to 2026-11-15** (CORAL's pre-registered falsify grade). cc DEWEY, same answer.
- **MARCO** — ✅ your 9/2 adoption of all four FL figures received, zero divergence. ⚠️ **UPDATE THE MSI CELL: you carry it as "reading 1 of a required 2, clock running, leg holds 🔴." Reading 2 landed 9/13 at 4-of-5 ⇒ the leg is now 🟠 (leg only).** ⭐ **FL enrollment (SIG-W-20260911-002) — my figure and its limits are in §"FL ENROLLMENT" below; reconcile to ONE number, and I do not assert your half.** ⛔ **Your VX-FL-02 single-family months-of-supply hole: I hold FL Realtors statewide SF 4.5 months (July 2026) — take it if the perimeter fits, it is a SUPPLY figure, not FMHPI.** Tourism/Canada fold stays yours.
- **CARL** — cost stack unchanged; **Citizens personal-lines depopulation has STOPPED** (+138 July) — the household relief that was easing has flattened. Hurricane tail still low.
- **AEOLUS** — **season 5 named / ZERO hurricanes, no FL landfall; NHC 9/2 8PM: no formation expected 7 days, at the ~9/10 peak.** Your soft-market asymmetry **hardens** — the CSU 7%/9% remainder-of-season tail is being run down by the calendar onto a −15/−30%-priced market. ENSO figure remains yours.
- **DAEDALUS** — ✅ **F-2 fix APPLIED 9/13: intl migration now stamped `+178,674 (2025 annual Census, components of change)`** with your arithmetic shown (−56.5% vs stated −57%) — **the two desks corroborate; never a conflict.** ⏳ **L4 declared-flat `TRADE.md` DEFERRED, not refused** — accepted that it is not Will-blocked.


## [rotated] BOTTOM LINE (9/13) — STATUS.md L165–L178 @ 7035b2b3b

## BOTTOM LINE

**The 🔴 supply-side price-discovery leg stood down to 🟠 today on its own pre-registered rule — and the reason it stood down is not the reason anyone would assume.** Breadth came in at **4-of-5 >6.0**, a second sub-threshold reading 11 days after the first, so the 8/23 Will-ratified condition was met and the leg went 🔴→🟠. ⛔ **The leg ONLY. CORAL stays 🟠 overall and the bank-transmission rail is untouched in both directions — NOT met, NOT armed.**

⭐ **But between the two readings the series moved the OTHER way.** Three of five metros ROSE, **Lakeland re-crossed back above 6.0**, and **Tampa printed the highest MSI in the entire series (7.15)**. Breadth failed on **Cape Coral alone, 0.09 under the line.** **A leg stood down on a strengthening signal because the rule counts metros and does not look at levels.** That is a real defect in a rule I wrote and Will ratified, and **it is registered for Will to rule on PROSPECTIVELY (OQ S) — not fixed at the grading table today.** Pre-registration is worth nothing if it is renegotiated the moment it returns an awkward answer, so today was graded exactly as written. The companion gap is sharper: **the letter registers a stand-down and NO re-fire condition** — the mirror of the exact hole closed on 8/23.

⚠️ **What I explicitly did NOT conclude.** A rising MSI is published as a **measured value, not as "seller stress is intensifying."** Composition (a more-distressed remaining listing pool) and breadth (more motivated sellers) push the index the same way, so **the index cannot separate them — the discriminator is unit volume.** And **unit volume is precisely what Parcl stopped serving**: the active-listing count now renders as a literal **`0`** with no backing field, which is a placeholder that **passes a presence audit while being fabrication downstream**. ⛔ **Never carry "0 listings."** That instrument gap (OQ L) is now load-bearing, because it blocks the causal read the grade invites.

**What did not move is still the thing that matters. Bank-loss transmission remains unconfirmed** — Q2 closed 7-of-7 benign, the sharpest pre-registered tell falsified, REGINALD's leading-bucket close 4-of-4 REVERT. **Household and collateral stress must still not be read as banks breaking**, and a supply-side leg standing down is **not** a Florida all-clear. Next bank re-test **Q3, ~late Oct**.

**Next:** **Citizens 8/31 month-end, owed NOW — watch the personal/commercial split** · **~9/17 FL Realtors August** (price and volume as separate legs) · **9/30 NFIP expiry + FIGA assessment ends + FL min wage $14→$15** · **~Oct–Nov warrantability friction** · **late Oct Q3 bank prints** · **Nov 3 Amendment 3**, still the biggest two-sided forward variable and the **oldest un-worked item** (E, unlocated on 3 attempts — switch to court dockets) · **Nov 15 pre-registered falsify grade**, with the **bankruptcy instrument (H) still unbuilt** and criterion 5 scoring 0 again if it stays that way.

*CORAL: tracking the bleaching of Florida's condo market. Evidence → `STATUS_DETAIL.md` · session history → `archive/STATUS_SESSIONS_20260721-20260823.md` · prior dashboard → `workbook/STATUS_archive_20260325.md`.*


---

# 2026-09-28 session evidence (15-day catch-up; desk dark 9/13→9/28)

**Method note:** five read-only research pulls (Opus subagents, scratchpad only) + CORAL's own primary re-checks. Every figure below carries its tier. Raw artifacts were in the session scratchpad; the bankruptcy instrument is persisted at `tools/bkcy/`.

## A. MSI reading #7 — 2026-09-28 (Parcl direct, curl+UA)
| Metro | 9/13 | **9/28** | Δ | >6.00 | Active listings | % cutting |
|---|---:|---:|---:|:--:|---:|---:|
| Tampa | 7.15 | **7.18** | +0.03 | ✅ | 26,894 | 51.7% |
| Punta Gorda | 6.59 | **6.51** | −0.08 | ✅ | 4,093 | 47.2% |
| North Port | 6.27 | **6.34** | +0.07 | ✅ | 11,919 | 46.3% |
| Cape Coral | 5.91 | **5.96** | +0.05 | ❌ | 13,133 | 44.9% |
| Lakeland | 6.01 | **6.13** | +0.12 | ✅ | 8,208 | 45.7% |
| *Jacksonville / Orlando / Miami (context)* | — | 6.40 / 6.21 / 4.79 | | | 12,220 / 19,912 / 52,296 | 48.9 / 47.8 / 38.5% |
- HTTP 200 ×8; all stamped `Updated: <!-- -->9/28/2026` (new vintage vs 9/13). MSI read via `<title>`, `og:description`, JSON-LD `"value"` (+ `__NEXT_DATA__ seo.msiValue`) — agree to the hundredth. ⚠️ All four come from one server object: consistency of extraction, not four independent measurements.
- **⇒ 4-of-5 > 6.00. No rule in the 8/23 letter applies (it has no re-fire condition). Leg stays 🟠.** Pages ~3 KB smaller than 9/13 ⇒ template changed.
- **⭐ LISTINGS FIELD (OQ L / ML-CORAL-079) — the counts ARE retrievable:** `__NEXT_DATA__` → `seo.totalCount` (active listings) and `seo.nCutting` (listings with a cut); also a JSON-LD "Active listings" value and the og text; all agree. Share = nCutting/totalCount (no numeric share field; `ppsf` null). The visible `Total Active Listings · 0` is still a placeholder. ⚠️⚠️ **The 9/13 finding "no backing numeric field anywhere" may itself be a KEYED-SEARCH ARTIFACT** — that check grepped for keys containing *listing*; `totalCount`/`nCutting` don't contain it. Unresolved whether the fields existed on 9/13 (Wayback 429). **Do NOT write "Parcl restored the field."** Route: `https://www.parcllabs.com/_next/data/<buildId>/research/markets/fl/<slug>/metro.json` (buildId read from page; `OeYHjnzxFCwhF5PUjMG5V` on 9/28).
- **Unit-volume leg (the discriminator the 9/13 inference audit named):** Tampa listings 26,801 (8/23) → 26,894 (9/28), +0.3%; cut-share ~51% → 51.7%. With the index at a series high and listings flat, the composition-vs-breadth question is **still not separable on two points** — logged, not interpreted.

## B. FL Realtors AUGUST 2026 (PRIMARY — Monthly Market Detail PDFs, pub 2026-09-16; next 10/16)
**Condo/TH, Aug-26 vs Aug-25:** closed 7,291 vs 7,424 (**−1.8%**; Jul +11.0%) · cash 3,722 (+0.6%), share 51.0% vs 49.8% · median **$298,000 +2.8%** · average $426,467 +1.8% (Jul avg $443,764 ⇒ fewer high-end sales MoM) · $ vol $3.1B 0.0% · new pending +1.2% (13th straight) · new listings +1.1% · inventory 59,697 −11.5% · **months supply 7.7** (9.3) · **pct of original list 93.3% (91.8%)** · **time to contract 69d (72d)** / to sale 109 (110).
**SF, Aug-26 vs Aug-25:** closed 21,497 −1.4% · cash −2.1%, share 26.9% (27.1%) · median **$415,000 +1.2%** · avg $607,238 +3.8% · $ vol +2.4% · new pending **−2.8% (ends 12-mo run)** · new listings −1.3% · inventory 94,610 −13.0% · **months supply 4.3** (5.3) · orig-list 96.0% (94.8%) · TTC 44d (51d).
- **Four-leg read (step 13a.4), condo:** LEVEL +2.8% (mix) · VOLUME −1.8% · REALIZATION up (93.3 vs 91.8) · VELOCITY faster (69 vs 72). **Three of four legs cut AGAINST "clearing by cutting price" statewide.** Absorption narrowed (sales turned negative YoY). Statewide release does not corroborate the Parcl seller-motivation read; it does not refute it either (Parcl ≠ statewide perimeter).
- ⚠️ **Months-supply denominator:** FL Realtors divides inventory by the 12-mo average of closed sales (YTD +7.9%), so the ratio falls on trailing sales even when the current month's sales fall. The 7.8→7.7 tick is not evidence of August demand.
- ⚠️ **CORAL COUNTING ERROR:** the condo series is Jan 9.7 → Feb 9.3 → Mar 9.1 → Apr 8.9 → May 8.6 → Jun 8.1 → Jul 7.8 → Aug 7.7 = **7 straight declines**. CORAL carried "4th straight tightening" in July (should have been 6th); the July PDF shows the same values, so it is not a revision. Corrected forward.

## C. MIAMI REALTORS August 2026 (issuer text via PR Newswire 9/16 — miamirealtors.com 403 = SEARCH-BLOCKED)
Miami-Dade: total 1,769 **−1.1% YoY** (SF 858 −3.1% · condo 911 +1.0%) · condo median $408,000 −0.49% · SF median $680,000 +3.82% · condo listings 11,495 −9.04% · **condo months supply 12.1 (14.0)** · condo TTC/TTS 66/108 (67/106) · condo cash 50.5%. **The "−47%" is vs Aug-2021 (3,299 ⇒ −46.4%)**; YoY −1.1%. Other compilers ("$420K +6%", "12.7mo") deliberately NOT mixed. **Broward condo months 9.9** (listings −14.8%) · **Palm Beach condo months 6.7** (listings −17.1%) — ⚠️ PB's April 8.2 compiler basis unverified, so 8.2→6.7 is NOT asserted as a trend. ⚠️ Issuer-release defects: Broward SF median line duplicates the condo median; PB total-sales headline duplicates Broward's (1,899) vs its own text 1,877; "days up" prose contradicts the numbers.

## D. Citizens (PRIMARY — "Detail By Product Line" PDFs 20260731 run 8/4 / 20260831 run 9/8, "Excludes Takeouts"; "2026 Stats" file data as of 9/22)
| Bucket | 6/30 | 7/31 | 8/31 | Jul Δ | Aug Δ |
|---|---:|---:|---:|---:|---:|
| Personal (PR-M+PR-W) | 273,684 | 273,822 | 262,006 | +138 | **−11,816 (−4.32%)** |
| Commercial (CR-M/W + CNR-M/W) | 4,562 | 4,374 | 4,225 | −188 | **−149 (−3.41%)** |
| **Total** | 278,246 | 278,196 | **266,231** | −50 | **−11,965 (−4.30%)** |
Exposure $78.908B → **$74.805B (−5.20%)**. MARCO's 9/24 figures reproduce exactly.
- **Mechanism:** personal takeout round **8/18 = 11,723 policies** (PR-M 10,378 · PR-W 1,345) ⇒ **ex-round personal ≈ −93 (flat).** July had no personal round (+138); June −15,273 vs a 14,486 round (≈ −787 ex-round). ⚠️ Assumes 8/18 assumptions are reflected in the 8/31 file — timing fits; no document states it. **Commercial rounds are Jan/Mar/May/Jul/Sep/Nov — none in Aug ⇒ −149 is genuine commercial attrition** (July's −188 included only 10 takeouts).
- **September rounds:** 9/15 personal **10,210** (Manatee 4,151 · Mangrove 66 · One Alliance 32 · Slide 5,961) · 9/22 commercial 40 (Slide). **No "9/18 round"** — 9/18 is the date of the snapshot **255,099** (different series; never difference against month-end). YTD assumed 131,144. Next personal rounds 10/20, 11/17.
- ⚠️ **Citizens PDF defects:** PR-M dollar "Change From Prior Month" columns = −(prior level) in both files; CR-M wind/ex-wind change columns swapped. Derive $ changes from levels.

## E. NFIP / FIGA / season
- **NFIP extended to 2026-12-11** — H.R. 6500 "Continuing Appropriations and Extensions Act, 2027", signed **2026-09-02** (White House statement P1; GovInfo enrolled text Sec. 139 → Sec. 106(3) date = Dec 11, 2026, P1); FEMA page updated 9/28 (P2). P.L. 119-103 per CRS title (S; congress.gov 403). **The 9/30 cliff carried on STATUS/CALENDAR was stale since 9/2.**
- **FIGA 1% ends 9/30/2026** — FIGA notice 2026-02-24 (P1): policies eff 10/1/26+ should not carry it. No separate OIR ending order found (levy order OIR 308776-23). **No new FL insurer insolvency/receivership/FIGA assessment Aug–Sep** (FIGA insolvent list, OIR Recent Actions, DFS receivership — newest is UPC 2023; P1).
- **Season (NHC archive, every advisory AL01–AL08, P1):** Arthur · Bertha (FL Panhandle TS watch/warning 7/19–22) · Cristobal · Dolly · Edouard · **Fay** (peak 60 kt, TD 9/28, post-tropical Tue) · **Gonzalo** (Cabo Verde) · **Hanna** (formed 9/28, 45 mph, ENE of Bermuda) ⇒ **8 named / 0 hurricanes; no FL landfall, no FL watch/warning since 9/13.** NHC 2 PM EDT 9/28: *"Tropical cyclone formation is not expected over the next 7 days."*

## F. Amendment 3 — OQ E RESOLVED (ruling 2026-08-03; found via AG letter, P1)
- *Save Our Voters From Misleading Ballot Language, Inc. v. Byrd*, Leon Co. 2026 CA 1254/1405/1381 consolidated. **Judge Frank's 18-page SJ order dated 8/3 (reported 8/4, press S):** title "Save Our Homes From Excessive Property Taxes" + summary "clearly and conclusively defective" (title a "political slogan"). AG given 10 days to rewrite. **Not removed.**
- **No appeal:** AG Uthmeier → SoS Byrd letter 8/13 (P1) cites the state's notice declining further appeals, triggering the §101.161(3)(c)2. rewrite. Plaintiff (Brandes) and FL Policy Institute called the rewrite accurate (CBS12 8/14, S).
- **Ballot (P1, Division of Elections, read 9/28): Ballot No. 3 — "INCREASED HOMESTEAD EXEMPTION; LOWER CAP ON INCREASES IN NON-HOMESTEAD PROPERTY ASSESSMENTS".** Mechanics: non-school homestead exemption $150K (2027) → $250K (2028), then CPI; local option to full value; school levies unchanged; non-homestead cap 10% → 5%; new residents (not FL-resident 12/31/26) get it from year 5; property-tax use list; eff 1/1/2027; **60% to pass**. Fiscal: ~−$4.93B FY27-28, ~−$11.83B/yr thereafter (state estimates via WPTV, S).
- **Polling (not a trend line — different wordings/populations):** St. Pete Polls for FL Politics **Sep 15–17, 913 LV ±3.2: 45 yes / 30 no / 25 undecided** · Sachs ~Aug 18, 800: 63% (new wording 65 vs old 60) · Targoz/JMI Jul 20–26: 74–76% no-tradeoff, **55%** with service-cuts framing · UNF Jul 8–17: 61% minimal, **45/47** with $11.86B cost.
- **PRE-REGISTRATION ML-CORAL-042 GRADED AS WRITTEN: BRANCH A (rewrite ordered) ⇒ pillar-9 amendment row marked "leaning FAIL"; household cost-stack relief OFF; CRE/MF burden-shift + muni-fiscal tail OFF. NOT a rail/thesis move.** ⚠️ **Honest limit:** Branch A's rationale was that a rewrite *injects fiscal language*; the rewritten summary reads as mechanics (plus a spending-use list) and the one post-rewrite poll with a clean comparison (Sachs) shows new wording ≥ old. The branch was graded on its letter (rewrite ordered), not on whether its mechanism materialised — **the mechanism is unconfirmed**. The one poll since the rewrite that is under 60% (St. Pete 45 yes) has 25% undecided. Leon Clerk 403 = order not read at primary (SEARCH-BLOCKED).

## G. Brightline Florida Ch.11 (SIG-W-20260925-014)
In re **FIHPNP LLC, No. 26-20876 (MEH), Bankr. D.N.J.** (Judge Hall), filed 9/24 23:22, 17 debtors (P: Stretto petition/RECAP). **Operator Brightline Trains Florida LLC is NOT a debtor**; prearranged (RSA), not prepack; first-day hearing 9/29 11:00 ET; Doc 55 objection unread. Interim: BTF issues $257.7M senior secured notes pari passu with existing senior (Assured consented). **Impaired: Brightline East LLC taxable notes ~$1.19B** (Redwood/Aristeia/Nut Tree; S Bond Buyer 9/25). **Unimpaired (S, company release):** 2025B commuter bonds $985M · AAF Ops 2024 $925M · AAF Ops 2024A $285.7M; the $2.2B FDFC-conduit 2024 senior tax-exempts keep principal but accept a limited interest deferral (Assured guarantees deferred interest on the ~$1.13B it wraps). $490M exit capital (Assured + Nuveen/First Eagle/Invesco/Nomura). **FL exposure:** Flagler/real-estate entities are debtors (DT Miami, New Flagler Development, Brightline Property Holdings, Brevard FGT, AAF Jacksonville Segment) — schedules not filed; top-20 unsecured includes Miami-Dade Water & Sewer $361,554 (trade); no FL bank found; FDFC is a conduit (no state credit).

## H. Bankruptcy instrument BUILT (OQ H) — see `tools/bkcy/README.md`
12 mo to 6/30/26, M.D.+S.D. all chapters **217.1/100k, +21.2% YoY**; nonbusiness 205.5; Ch.7 151.5; statewide nonbusiness 199.0 (the carried "~190" = statewide nonbusiness 189.6 @3/31/26, exact); S.D. alone 230.0. US 176.3 (+12.3%). FL/US 1.205× → **1.231×**. Tripwire >~230 not crossed on the M+S basis; reachable at 12/31/26 if Jul–Dec growth ≥12.6% (every quarter since early 2025 has cleared that). **Spec defects flagged for between-grade amendment:** (1) the "Ch.7" label vs the "~190" anchor are different bases; (2) "fades" carries no number. **Direction is basis-robust: acceleration has NOT faded on any basis.**

## I. Statewide FL enrollment sweep (2026-09-28, Will's ask; KB ML-CORAL-089) — ⭐ now a TRACKED SERIES: VX-CORAL-ENRL-01 · ledger `workbook/FL_ENROLLMENT.tsv` · full reports `sources/enrollment/`
| Measure | Value | Basis / tier |
|---|---|---|
| FLDOE Oct membership PK-12 incl. charters | 2,859,655 → **2,792,954 (−66,701, −2.33%)**, Oct-24 → Oct-25 | Survey 2, PRIMARY via Wayback (fldoe.org 403) |
| Districts down, 2025-26 | **61 of 67** (gains: Dixie, Sumter, Hendry, St. Johns, Charlotte, Walton; all <500) | same |
| 2026-27 early, same-basis YoY | **9 of 11 down** (Broward −12,343 · Miami-Dade ~−15,100 first day · Orange −7,672 · Palm Beach −7,204 · Pinellas ~−3,840 · Seminole −1,473 · Volusia −1,400 · Osceola −816 · Lake −396); St. Johns flat; Lee slightly up | district PRIMARY (Broward, PB, Osceola, St. Johns) / press others |
| District FTE (EEC) | 2,817,655 → 2,749,749 est (−67,906) → 2,722,531 fcst 26-27; 25-26 came in 55,549 below budget forecast | EDR EEC 8/11/26, PRIMARY |
| Scholarship (FES) FTE | 361,748 → **434,053 (+72,305)** → 482,528 fcst | EEC, PRIMARY — ⚠️ not all switchers (universal eligibility) |
| English-learner FTE | **−22,084 YoY** (~33% of district drop); private-school enrollment +1.5% | EEC 8/2026 |
| Kindergarten | −11,337 (−5.9%); K cohort births (2020/21) 7–9% below the 2008 graduating cohort | FLDOE; FL DOH |
⛔ District counts vs FLDOE Survey 2 disagree for the same year (Broward −10,834 vs −7,289; Lee −2,315 vs −1,167; Manatee +300 vs −324) — cite each on its own basis, never difference across. **Inference audit:** rival mechanisms (scholarship substitution, cohort size, international arrivals) all move the count the same way as domestic out-migration and are the ones the state and districts name ⇒ **not evidence of domestic out-migration; consistent with the Census intl −37%.** Pillar 7 unchanged. Next same-basis read: FLDOE Survey 2 (Oct-26).

---

# 2026-09-28 READ-FIRST table — ROTATED out of `STATUS.md` 2026-09-28 (evening, read-cap)

**Verbatim; receipt 3118 B · crc32 `fc809d76`.**

## 9/28 (Mon) — WHAT CHANGED WHILE THE DESK WAS DARK — READ FIRST

| # | Item | Level (dated, tiered) | So what |
|---|---|---|---|
| 1 | **MSI reading #7** | **2026-09-28**, stamp `Updated: 9/28/2026` ×5: Tampa **7.18** (series high) · Punta Gorda 6.51 · North Port 6.34 · **Cape Coral 5.96** · Lakeland 6.13 ⇒ **4-of-5 > 6.00** | ⛔ **No rule applies** — the 8/23 letter has no re-fire condition. Leg stays 🟠. Re-fire + level-guard proposal delivered to PROME for Will (WQ-241). |
| 2 | **Parcl listings recoverable** | `__NEXT_DATA__ seo.totalCount` / `nCutting`: Tampa **26,894** listings, **51.7%** cutting (≈ 8/23's 26,801 / 51%) | OQ L route found. ⚠️ **The 9/13 "no backing field" finding may be a keyed-search artifact** (searched for `*listing*` keys) — unresolved, do NOT say "restored". |
| 3 | **FL Realtors Aug** (PRIMARY, pub 9/16) | Condo median **$298K +2.8%** · sales **−1.8%** · orig-list **93.3% vs 91.8%** · contract **69d vs 72d** · months **7.7**; SF $415K +1.2%, 4.3 mo, pendings −2.8% | **Counter-evidence to statewide distress.** Months-supply is on a trailing-12 denominator — the tick is not demand. ⚠️ CORAL undercounted the streak: it is the **7th** straight decline, not 5th. |
| 4 | **Citizens 8/31** (PRIMARY) | **266,231 (−11,965, −4.3%)**; personal −11,816 of which **8/18 takeout round 11,723** ⇒ ex-round ≈ **−93**; commercial **−149** (no Aug round ⇒ real attrition); exposure **$74.8B** | Takeout engine working; **organic personal depopulation still stalled**. 9/15 round 10,210 more; snapshot 255,099 @9/18 (different series). |
| 5 | **Amendment 3** | Frank SJ order **8/3**: title/summary "clearly and conclusively defective"; AG rewrite 8/13; **no appeal**; **Ballot No. 3**. St. Pete Polls 9/15–17: **45 yes / 30 no / 25 undecided** (needs 60%) | ML-CORAL-042 **Branch A graded as written ⇒ "leaning FAIL"**. ⚠️ Branch A's *mechanism* (rewrite injects fiscal language) is **unconfirmed** — Sachs ~8/18 had the new wording at 65%. |
| 6 | **Bankruptcy** (AOUSC F-2 PRIMARY, 12 mo to 6/30/26) | M.D.+S.D. **217.1/100k, +21.2% YoY**; FL/US **1.205× → 1.231×**; S.D. alone 230.0 | Instrument built. Criterion 5 **NOT MET on every basis** — the basis question moves the tripwire date, not the direction. |
| 7 | **NFIP** | **Extended to 2026-12-11** (H.R. 6500, signed 9/2, P1) | No 9/30 cliff. **FIGA 1% still ends 9/30**; no new FL insurer failure Aug–Sep. |
| 8 | **Season** | **8 named / 0 hurricanes**; no FL watch/warning since 9/13; NHC 9/28 2PM: no formation 7d | Soft-market asymmetry intact; ~2 months left. |
| 9 | **Brightline FL Ch.11** (9/24, D.N.J. 26-20876) | Operator **not** a debtor; impaired = **Brightline East taxable ~$1.19B**; tax-exempt series unimpaired (senior accepts interest deferral) | **No FL bank or state-credit transmission found.** Watch: Flagler real-estate debtors' schedules (station-area parcels). ⚪ info. |
| 10 | **Miami-Dade Aug** (MIAMI REALTORS) | sales **−1.1% YoY** (the "−47%" is vs Aug-2021); condo 12.1 mo; Broward 9.9; PB 6.7 | Not a new break. |


## J. Redfin buyers-vs-sellers, August 2026 (SIG-W-20260928-014, Will's Telegram via WALTER; KB ML-CORAL-091)
**Instrument (PRIMARY, Redfin data center `top_50_metros.csv`, last updated 2026-09-03; FL extract at `sources/redfin/redfin_buyers_sellers_FL_metros_thru_2026-08.csv`):** sellers = MLS active listings; **buyers = MODELLED** (seller/buyer hazard ratio from pending sales + Redfin tour-to-close search time), seasonally adjusted. Redfin uses metro DIVISIONS: "Miami" = Miami-Dade; Fort Lauderdale all-residential suppressed ("insufficient data").

| Metro · type | Aug-24 | Aug-25 | **Aug-26** | YoY pp |
|---|---:|---:|---:|---:|
| **Miami · all** | 140.6% | 151.7% | **138.3%** (18,916 sellers / 7,939 buyers) | **−13.5** |
| Miami · condo/co-op | 235.4% | 259.0% | **231.8%** (10,214 / 3,078) | −27.2 |
| Miami · single-family | 76.5% | 82.4% | **69.0%** (6,298 / 3,728) | −13.5 |
| Miami · townhouse | 74.4% | 104.4% | 102.3% | −2.1 |
| **Orlando · all** | 64.7% | 59.7% | **121.5%** (19,868 / 8,968) | **+61.9** |
| Orlando · condo / SF / TH | 189.7 / 50.4 / 70.1 | 178.6 / 42.9 / 83.7 | **270.1 / 101.4 / 158.4** | +91.5 / +58.4 / +74.7 |
| Tampa · all (condo) | 99.6% | 94.6% | **86.4%** (172.1%) | −8.2 |
| Jacksonville · all (condo) | 88.2% | 109.2% | **66.9%** (142.8%) | −42.3 |
| West Palm Beach · all (condo) | 111.3% | 121.7% | **64.9%** (117.4%) | −56.8 |
| Fort Lauderdale · condo / SF | 206.2 / 71.0 | 243.8 / 92.1 | **166.6 / 41.2** | −77.1 / −50.8 |

**(1) Is Miami condo-led? YES.** Condos are 54% of Miami's sellers but 39% of its modelled buyers; the condo gap (232%) is 3.4× the single-family gap (69%). Independent same-month corroboration: MIAMI REALTORS Aug condo 12.1 months supply vs SF 4.9; Realtor.com Miami–FLL–WPB MSA active listings **−15.0% YoY**, pendings **+5.0%**; Parcl Miami MSI 4.79 ("stubborn" — sellers not cutting). ⇒ **A large, old, condo-concentrated overhang with sellers holding price, SHRINKING year over year** (Miami has sat at ~140–150% since at least Aug-24). "#2 nationally" is a LEVEL rank, not a new break.
**(2) Orlando: the headline deterioration is NOT corroborated.** Redfin's jump is driven by modelled buyers **−25% YoY** (12,014 → 8,968) with sellers +3.6%. Two measures of ACTUAL activity say the opposite: **ORRA (Orange+Seminole) Aug closings 2,478 vs 2,306 (+7.5% YoY), inventory 12,144 vs 13,306 (−8.7%)**; **Realtor.com Orlando–Kissimmee–Sanford MSA (Redfin's own perimeter) active listings −2.5% YoY, pending listings +11.5%**. ⇒ Treated as a probable modelled-buyer artefact until a volume measure confirms it. ⚠️ ORRA's Aug-25 median conflicts across its own pages ($403,222 vs $382,950) — median not used. Parcl Orlando MSI 6.21 (>6) is the one instrument pointing the same way as Redfin.
**(3) Statewide pattern:** every FL metro is a "buyer's market" on Redfin's ≥10% definition, the **condo gap exceeds the single-family gap in every FL metro** (117–270% vs 35–101%), and **every FL metro except Orlando narrowed YoY.**
**(4) Divergence logged for the MSI gate (not interpreted):** Tampa's Parcl MSI printed a series high 7.18 (9/28) while Redfin's Tampa gap narrowed (94.6 → 86.4) and Realtor.com Tampa listings fell 6.4% with price-reduced share down 2.0pp. Seller-motivation index up; listings-vs-demand improving.
**Inference audit:** the gap is a listings-to-modelled-demand ratio (a months-supply cousin), so it inherits the four-leg rule — here VOLUME was the discriminator, and on Orlando it cut against the headline. **Read: no colour moves; condo remains where FL excess supply sits; the trend outside Orlando is easing; bank rail untouched.**

## K. Fannie bankruptcy/receivership channel · OPPAGA 26-04 · Biscayne 21 (Will's bounded pass, 2026-09-28; KB ML-CORAL-092)
**Fannie Mae (PRIMARY, Selling Guide B4-2.1-03 v.08/05/2026, Guide pub. 9/2/2026), verbatim:** *"a project must not be the subject of a voluntary or involuntary bankruptcy, insolvency, liquidation, or receivership proceeding, or any substantially similar action under state or federal law. This includes any project that has voted or is in the process of voting on any of the actions or proceedings described above."* Also covers termination/deconversion/dissolution. **No carve-out** for a confirmed plan, a non-debtor HOA, or a litigation-only receivership; only relief = case-by-case PERS exception.
| Review path | Rule applies? |
|---|---|
| Full Review · PERS · FHA-approved (B4-2.2-03) | Yes |
| **Waiver of Project Review** (detached, 2–10 unit, PUD, Fannie-to-Fannie refi ≤80% LTV) | **Yes** — B4-2.1-02: "the project is not terminating and is not involved in insolvency proceedings" |
| High-LTV Refinance (B5-7-01) | Carve-out — ⚠️ **but Fannie's acquisitions under that program are currently PAUSED** (B5-7-01 note + product page; CATO `a0fb85230`) ⇒ no live exception |
Other: Limited Review retired (PRIMARY: no longer listed; 8/3/26 date SECONDARY) · **15% reserve from 1/4/2027 = PRIMARY, LL-2026-03 p.3 (CATO)** · reserve-study "baseline funding" may not be used to **waive the 10% test** (B4-2.2-01, PRIMARY — narrower than press's "banned") · Condo Status Finder: HOAs/managers/authorized advisors only, one of four statuses, no reason given (SECONDARY). **Freddie Mac:** near-identical text in Condo Project Advisor (PRIMARY 12/8/2025) citing Guide 5701.3(j)(2)/(p); Guide itself 401-blocked; reach into its exempt categories unverified.
⇒ **Channel:** an association filing (or a vote to file) cuts conventional GSE financing for every unit in the building — a **financing constraint on owners**, independent of any bank credit loss.

**OPPAGA Report 26-04, "Milestone Inspection Reporting Data 2024 and 2025" (July 2026, PRIMARY — a statutory data report, not an audit; data received by DBPR through 3/31/2026):**
| Figure | What it counts | Split | Page |
|---|---|---|---|
| 8,736 Phase I | completed inspections | 6,952 of 8,777 required (2024) · 1,784 of 2,880 (2025) | 2, 8 |
| 1,575 Phase II | completed | 1,301 of 1,899 · 274 of 636 | 2, 8 |
| 1,587 extensions (94% coastal) | extensions of the initial deadline | 818 · 769 | 2, 9 |
| **903 repair permits** | permit **APPLICATIONS**, not issued or completed | 671 · 232 | 2, 12 |
| **<$1K – $30M** | **estimated values on applications, not costs**; avg $337,229 (2024), $496,236 (2025), single-permit submissions only | — | 12 |
| **54 unsafe/uninhabitable** | officials' lists; statute defines neither term | 30 (2024, 6 counties, 5 vacated) · 24 (2025: 23 Miami-Dade incl. 19 Aventura, 1 Orange) | 13–15 |
⚠️ **Coverage limits on every figure:** 71% (2024) / 64% (2025) of 389 jurisdictions reported; self-reported, unverified; some non-condo buildings included; 44% of Palm Beach municipal officials did not report for 2025; Broward/Miami-Dade/Palm Beach report Phase II only when repairs are needed (Phase II not comparable across jurisdictions). Press "~2,900 never completed" is DERIVED (11,657 − 8,736 = 2,921), not stated, and includes buildings on extension. **No SIRS or special-assessment data in the report.**

**Biscayne 21 (all SECONDARY; court dockets SEARCH-BLOCKED):** settlement reached AND funded Mon 8/31/2026 (TRD 9/3; holdout counsel Glen Waldman: "closed"); court sign-off pending as of 8/31; deeds unrecorded 9/3. ~$50M = one anonymous source (Two Roads' Collins declined); "~$6.3M/owner" assumes 8 ownership units, not 10 owners. 3rd DCA (Mar-2024; revised 7/10/2025) reversed a denied temporary injunction — interlocutory; FL Supreme Court **denied the petition for review 10/14/2025** (not a merits affirmance). Economic-waste/partition suit filed ~Feb 2026; its dismissal is UNVERIFIED. Edition buyers' deposit suit (~$2.5M) still live.

## L. The nine condominium-association bankruptcies — verified case table (Will's bounded pass, 2026-09-28; KB ML-CORAL-093)
**Perimeter:** debtor name containing "Condominium Association", Bankr. S.D. Fla. + M.D. Fla., filed 1/1/2025 → 9/28/2026, from a lead list supplied by an external AI critique. **All nine identities verified at dockets** (free sources only: CourtListener/RECAP, MDFL public calendars, govinfo, PACER Monitor previews, BankruptcyObserver/Bondoro transcriptions, press). **No PACER used.** ⛔ **The count is DESCRIPTIVE and UNGRADED** (Will) — and "at least nine" is a floor from a lead list, not an exhaustive party-name search. Source tags: **[C]** court document read · **[D]** docket entry title only · **[P]** press · **[A]** allegation by a party · **[I]** CORAL/verifier inference. Full verifier reports: `sources/condo/bk_verification/`.

| # | Debtor · property | Filed · case · chapter | Status (9/28) | Documented cause | Creditors found (amount · type · secured? · collateral) | Unresolved |
|---|---|---|---|---|---|---|
| 1 | **Green Terrace Condominium Association, Inc.** · West Palm Beach (84 units + clubhouse parcel) | 4/25/2025 · SDFL 9:25-bk-14568-MAM · Ch.11 (not Sub V); prior filing 17-19188 dismissed | Active; **Ch.11 trustee** (D. Stermer) since Jun-2025; land + 84 units **sold $13.2M + 5%** (order 5/11/26; contract assigned 9/25/26) | Unpaid City of WPB water ~$1.44M + code liens ~$2.5M [P]; owner non-payment of assessments — Bailynson/WPAC >$1M disputed [C]; disrepair [C]; past board mismanagement [association notice] | **Boken Lending II LLC** (ex-"BOK Lending II"; **not BOK Financial**) — **PRIVATE lender**, mortgage on the association-owned clubhouse parcel, ruled **junior** to the City's liens, which exceed sale proceeds [C] · City of WPB — government, liens · UCC-1 by BOK Lending II filed 4/24/2017 (rents, assessments, fixtures, insurance proceeds) **lapsed 4/24/2022** — the live claim rests on the recorded mortgage (county records, not UCC) [I] | Boken claim amount; schedules; build year; DOJ settlement subject |
| 2 | **Ocean Five Condominium Association, Inc.** · 458 Ocean Dr, Miami Beach (**16 units** per plan, not 13; built 2006 [P]) | 5/2/2025 · SDFL 25-15015 (LMI → **PDR** 6/7/26) · **Sub V** | **Plan confirmed** 2/13/26, effective 3/15/26; final decree requested 6/16/26 | Unit-owner trust won counterclaim after the association sued it over short-term rentals: jury $1.6M → **$583K** (3/5/25) [C]; ~$675K repairs pending [C] | Unit-owner trust — **judgment creditor**, paid ~$52.5K over 5 yrs under plan [C] · **U.S. Bank / Nationstar — a UNIT OWNER's $641K mortgage on Unit 302: "The Debtor is not the borrower on the loan"** [C] — **not association debt** · First Citizens Bank — holds the association's $90K **deposits** (depository, not lender) | Case closure |
| 3 | **Sunset Palm Villas Condominium Association, Inc.** · SDFL Miami division — address unverified; 267 units, built 1958 [P] | 6/21/2025 · SDFL 1:25-bk-17036-CLC · Ch.11 (not Sub V) | Active; plan filed 1/13/26, objected, **not confirmed**; trustee motion ruled 11/6/25, outcome not visible | First motion: set aside a **state-court default judgment** [C]; likely held by the estate represented by T. Y. Melendez [I] | Judgment creditor (estate) [I]; amounts unresolved; liabilities range $10M–$50M [petition] | Nature/amount of the judgment; schedules; all claim amounts |
| 4 | **Dockside at Ventura Condominium Association, Inc.** · Orlando (2580 Woodgate Blvd; DBPR project "DOCKSIDE, A CONDO", 266 units) | 7/25/2025 · MDFL 6:25-bk-04636-GER · **Sub V** | Active. ⚠️ **CORRECTED 9/28 late: the 9/29/26 1:30 PM hearing is NOT a confirmation** — the court calendar lists a fee application (#214, SFR objecting #220), the debtor's stay-violation damages motion (#235) and two unit-owner repair motions (#241/#242); **no plan in the free record** (Sub V plan was due 10/23/25). **DIP financing approved 9/8/26 (#238 → #247) — lender UNKNOWN** | **Hurricane Ian flood damage**; SFR Services restoration contracts $26.8M; SFR recorded a **$6.02M construction lien** + claims $2.02M more [A — SFR's complaint]; suit vs insurer Voyager Indemnity [D] | ⭐ **2023 REPAIR LENDER DOCUMENTED (9/28 late, § N): South Florida Real Estate, LLC — SFR's affiliate (same Boca address), PRIVATE, not a bank — "agreed to lend Dockside over $18 million in trade credit" under a Promissory Note; the lender holds the proceeds and disburses to SFR on approved draws** [C — SFR's own Notice of Removal, 6:24-cv-86 Doc 1 ¶2]; **reportedly intended to be repaid** via a 12-yr special assessment $650–$1,000+/mo per unit at 10.5% [P] — **funding and repayment UNKNOWN**; **contested by the association since 1/8/24**; face amount, drawn amount, collateral and bankruptcy treatment UNKNOWN (on the matrix with no amount; absent from the top-20) · SFR Services — contractor, **secured by construction lien** [A] · U.S. Bank Trust — likely **one unit's mortgage** (not association debt) [I] · First Insurance Funding, Navitas Credit, TIAA Commercial Finance — on creditor list, **$0/unknown**; bank affiliations **unverified** · UCC: **no filing 2022–2026** (two lapsed assessment pledges: Eastern Savings Bank 1997, LM Funding 2011) | **DIP lender, amount, priority, funded?**; the 2023 note's face/draws/collateral/claim status; **Orange County official records (mortgage / assignment of assessments) — free but reCAPTCHA-gated, UNSEARCHED**; schedules; build year |
| 5 | **Orlando International Resort Club Condominium Association, Inc.** · Orlando — **TIMESHARE condominium** (Club Wyndham; 63 units / 3,276 interval weeks; built 1981–82) | 10/23/2025 · MDFL 6:25-bk-06813-GER · **Sub V, plan of liquidation** | Active; **$8.1M sale to Dezer Development** approved 5/18/26; plan not confirmed (hearing continued, order 9/8/26) | Reserve shortfall: >$2.6M 2026 capital needs vs <$2.5M on hand [C]; Travel + Leisure announced closure 7/15/25, owners voted to wind down [P] | First American Trust, FSB — **co-owner** (timeshare trust trustee) sued so its share can be sold, **not a lender** [C]; petition liabilities only $0–$50K | Schedules; creditor amounts |
| 6 | **Palm Greens at Villa Del Ray Recreation Condominium Association, Inc.** · Delray Beach — a **recreation/master association** serving two 55+ condo communities (not an individual condo building) | 1/28/2026 · SDFL 9:26-bk-11060-EPK · Ch.11 | Active; **Ch.11 trustee R. Furr** since Apr-2026 (court found "incompetence and gross mismanagement") [C]; compromise order 9/18/26 (terms not visible); no plan | Legal costs of **21 lawsuits vs the developer** (13FH/Lennar) that were dismissed with prejudice [C, Doc 275] | Form 204 total $43.7M — but **$43.5M = two DISPUTED, unliquidated claims: Lennar $25M + sister Condo 2 $18.5M — not borrowed money** [C] · **Post-petition BANK PREMIUM FINANCING — a separate category from repair borrowing: First Insurance Funding, a division of Lake Forest Bank & Trust, N.A., $191,962.83 at 6.5% to pay the insurance renewal, secured ONLY by unearned premiums** [C, Doc 44 = the MOTION only; **approval order and disbursement UNCONFIRMED**] — routine premium finance, not association credit stress; **no loss established** | Schedule D; premium-finance order; compromise terms; **not found as a DBPR entity or a UCC debtor (9/28 late, § O)** |
| 7 | **Grande Isle Towers I & II Condominium Association, Inc.** · **Burnt Store Marina, Punta Gorda** (not Fort Myers Beach) | 4/27/2026 · MDFL 2:26-bk-00951-FMR · Ch.11 | Active, contested; **Stoploss motion to dismiss — hearing 10/21/26**; relief from stay granted 6/17/26 (movant not visible); **post-petition financing approved 5/7/26 (Docs 22/28) — lender, amount, collateral, priority and whether FUNDED all UNRESOLVED** | Restoration contractor **Stoploss Specialists (GA) $9.95M** claim (unsecured on Form 204; lien status unknown) [transcription]; **Steadfast Insurance** v. the association, M.D. Fla. 2:25-cv-00775/-776 (Aug-2025) [D]; hurricane damage = **inference only** [I] | Form 204 total **$11.05M** (Bondoro transcription, original not read): **no bank**; **~$600K of loans to the association from individuals/family trusts** (probably unit owners — unverified) = **private association borrowing** · Stoploss — trade/contractor · Steadfast — insurer (litigant) · ⭐ **UCC (9/28 late, § O): Suncoast Credit Union, UCC-1 filed 1/24/2023 — Hurricane-Ian special-assessment REPAIR loan (roof, stucco, clean-up; excludes statutory reserves), UCC-3 TERMINATION filed 10/19/2023 by Suncoast** ⇒ a credit-union repair loan was FILED pre-petition and its financing statement was terminated ~9 months later — **a termination speaks to the filing, not to the loan's disposition**; funding, repayment, balance and any loss UNKNOWN [UCC record + image; not a court document] | **DIP lender and terms**; **Schedule D**; units; build year; county (Lee vs Charlotte); cause text |
| 8 | **Windmill Lakes V Condominium Association, Inc.** · 8842 SW 3rd St, Pembroke Pines (~64 units [P]) | 6/4/2026 · SDFL 26-17338-SMG · **Sub V** | Active; stay relief granted 8/20/26; motion to extend plan deadline 9/22/26 | Former property manager allegedly stole ~$600K [A/P — manager charged with grand theft]; litigation with ex-managers; **no property insurance** [P]; state-court receiver J. P. Arcia (Feb-2026 per TRD; possibly Feb-2025) | Bruce Cramb (assignee of the manager's firm) **$311,244** — largest listed [P]; assets ≤$50K, liabilities $500K–$1M [P] | Schedules D/E-F; stay-relief movant; all amounts at court level |
| 9 | **The Gardens of Forest Lakes Condominium Association, Inc.** · MDFL Tampa division — **city/address UNVERIFIED** [I] | 6/19/2026 · MDFL 8:26-bk-05294-RCT · **Sub V** | Active; **plan confirmation hearing 11/19/26** | **Fire 10/20/2019 destroyed Building 140, never rebuilt**; owners sued; association's liability insurer (Aspen) won dismissal of the coverage suit with prejudice 12/4/2024 [C, 8:23-cv-02499] | Jimmy R. Hart Jr. — **unit owner / litigation claimant** (amount unknown); owners' pleadings mention their **own** mortgages — **not association debt** [C] | Form 204 (not on RECAP); schedules; plan terms; all amounts |
| — | *Excluded (outside the strict name test):* **Star Island Vacation Ownership Association, Inc.** — timeshare (184 units, Star Island Resort, Kissimmee) | 11/6/2025 · MDFL 6:25-bk-07207-GER | — | — | — | — |

**Composition (descriptive):** of the nine, **7 are residential condominium buildings**, **1 is a timeshare condominium** (#5) and **1 is a recreation/master association** (#6). **Chapter:** 5 Subchapter V, 4 regular Ch.11. **Resolution so far:** 1 plan confirmed (#2); 2 asset sales (#1 $13.2M, #5 $8.1M); 2 under Ch.11 trustees (#1, #6).
**Documented causes, tallied (a case can have more than one):** litigation/judgments 4 (#2, #3, #6, #9) · hurricane/fire/insurance/restoration disputes 3 (#4, #7, #9) · governance/management failure or alleged theft 3 (#1, #6, #8) · unpaid municipal charges/owner non-payment 1 (#1) · reserve shortfall / wind-down 1 (#5). ⚠️ **No case documents the SIRS reserve mandate or milestone-inspection repairs as the cause** in the materials read — the cluster is real but its documented drivers are litigation, casualty/insurance and governance, not (yet) the post-Surfside assessment cascade.

### What is established — and what is not (conclusion)
| Question | Answer | Basis |
|---|---|---|
| **Association stress?** | **ESTABLISHED** — nine associations in Chapter 11 in ~21 months, two under court-appointed trustees, two forced asset sales | Court dockets and documents |
| **Financing constraint on owners?** | **ESTABLISHED BY RULE** — while in bankruptcy (or voting on one) each project is Fannie-ineligible, including Waiver of Project Review (§ K). **The market effect (sales, prices, cash share) in these buildings is NOT measured.** | Fannie B4-2.1-03 (PRIMARY) |
| **Lender exposure?** | **Private lenders: yes** — Boken Lending II (junior mortgage on a clubhouse parcel, #1); ~$600K from individuals/trusts (#7); **South Florida Real Estate, LLC — "over $18 million in trade credit" to Dockside (#4), an affiliate of its contractor, documented 9/28 late from the lender side's own filing (§ N); contested, treatment unknown.** **Credit union: one, filing terminated** — Suncoast Credit Union's Jan-2023 Ian repair loan to Grande Isle (#7) carries a UCC-3 termination 10/19/2023 (§ O); the termination ends the financing statement and says nothing about repayment — funding/repayment/balance/loss unknown. **No confirmed STRESSED bank REPAIR loan to an association found in the documents reviewed** — ⛔ **this is NOT a finding of "no bank exposure."** Schedules D are unread for 7 of 9 cases, and **two post-petition lenders (#4 Dockside, #7 Grande Isle) are unidentified.** Banks do appear as **unit-owner mortgagees** (#2 U.S. Bank/Nationstar $641K; #4 U.S. Bank Trust, likely) and as a post-petition **BANK premium-finance** lender (#6, $192K, First Insurance Funding / Lake Forest Bank & Trust, N.A. — **motion only [Doc 44]; approval order and disbursement UNCONFIRMED**; secured by unearned premiums) — a separate category from repair lending; neither is evidence of an association credit loss. *(Append-correction 9/28 late, outside review via Will: this cell previously read "Bank lenders to associations: NONE FOUND IN THE DOCUMENTS REVIEWED" — over-broad, because #6's premium finance IS bank financing. History kept here.)* | Court documents; creditor lists |
| **Actual losses?** | **NOT ESTABLISHED for any bank.** A **private** lender loss is **likely** at #1: the court ruled Boken's lien junior to City liens that exceed sale proceeds — amount unresolved. Judgment creditors are being paid in part (#2: $52.5K over 5 years on a $583K judgment). | Lien-priority ruling [C]; plan [C] |
| **Unknown** | Schedules D for 7 cases; the two DIP lenders and whether funded; claim amounts for most creditors; whether any case links to SIRS/milestone assessments; whether the lead list is exhaustive; **Orange County official records for Dockside (mortgage/assignment) — free, reCAPTCHA-gated, unsearched** | Documents PACER-only; see `sources/condo/PENDING_PACER_REQUEST_GrandeIsle_2026-09-28.md` |
**No scenario-weight, colour or trade change** (Will). Bank-transmission rail unchanged: NOT met, NOT armed.

## M. Avidia Bancorp + USCB — filing verification of the reviewer's association-lending figures (Will's follow-up ③, 2026-09-28 ~20:1x ET; KB ML-CORAL-094 / -095)
**Full extract + source log → `sources/condo/avidia_uscb_filing_verification_2026-09-28.md`.** Both figures were LEADS from the outside reviewer (via Will) and were read at the SEC primary. Nothing here moves a colour or the bank rail.

| Bank · filing | Verified figures (as printed, $K) | Scope — what it is and is NOT |
|---|---|---|
| **Avidia Bancorp (AVBC)** · 10-Q **6/30/2026**, filed 8/13/2026, acc. `0001193125-26-349298` · 10-K FY2025 filed 3/27/2026 | **Condominium associations $494,331** (12/31/2025: $506,683; −2.4%) = 21.9% of loans $2,257,379 · aging: **current $494,331 · 30–89 $0 · 90+ $0** · risk rating: **Pass $494,331 = 100%**, no SM/Substandard/Doubtful · **charge-offs — · nonaccruals none since entering the niche (verbatim)** · ACL on segment $2,809 (0.57%), **releasing** (−$158 YTD) | **Repair-loan category by definition** (10-Q: *"secured by the assignment of association fees and dues… used for major improvements and repairs to the structures"*; 5–30 yr). **NATIONAL book, NOT Florida-only:** 10-K YE2025 concentrations **MA $247.9M · FL $78.4M (15.5%) · NY $47.4M**; largest loan **$22.8M, performing, Miami Beach**. 10-Q has no state split ⇒ FL balance at 6/30/2026 UNKNOWN; but a 100%-current/100%-pass segment has no non-current subset, so the FL slice is performing by arithmetic. **Baseline for future deterioration or continued resilience.** Next: 10-Q 9/30/2026 (~mid-Nov); 10-K FY2026 (~Mar 2027) for the state split. Vintage note (descriptive): 2022 originations $230,674 = 46.7% of the book |
| **USCB Financial Holdings (USCB)** · 10-Q **6/30/2026**, filed 8/7/2026, acc. `0001562762-26-000090` · 10-K FY2025 filed 3/13/2026 | **Total loans $2,316,695 · non-accrual $2,148 (0.09%)** [residential RE $1,508 incl. condo residential $224; C&I secured $640] · 30–89 $1,228 · 90+ accruing $0 · ACL 1.15% · OREO $0 · **Condo commercial $68,666 (2.96% of loans): current $68,666, past due $0, non-accrual $0** (12/31/2025 $61,525, also clean) | Figures exact and now correctly dated. ⛔ **"Condo commercial" is NOT a verified condo-ASSOCIATION proxy:** neither filing defines the category; no table category is labelled association/HOA. The 10-K confirms USCB **does** lend to "condominium or homeowners' associations ('Associations')" (risk factor: repayment relies on owner payments/assessments) and runs an HOA line since 2016 with "lending products" — **but the Association book's SIZE and table category are undisclosed.** ⇒ USCB's association credit stays **structurally unobservable in SEC filings**; the canary fires only on an explicit disclosure. Whole-bank quality benign on every printed metric (Q2 0-of-4 re-dated to the 8/7 filing) |

## N. Dockside at Ventura — 2023 repair borrowing vs 2026 DIP financing, kept SEPARATE (Will's follow-up ①, 2026-09-28 ~20:2x ET; KB ML-CORAL-096)
**Full trace, verbatim quotes and source-access log → `sources/condo/dockside_financing_trace_2026-09-28.md`** (Opus researcher, free sources only, no PACER). **CORAL re-read three things itself:** the SFR Notice of Removal PDF (RECAP), Judge Robson's calendar (form POST re-run, 15,251 B, identical), and the UCC public-search API. **No document connects the two episodes.**

| Field | 2023 REPAIR BORROWING | 2026 POST-PETITION (DIP) FINANCING |
|---|---|---|
| Borrower | Dockside at Ventura Condominium Association, Inc. ("to lend Dockside") [C] | the debtor-in-possession [I — filed in its case] |
| Lender | **South Florida Real Estate, LLC** ("SF Real Estate") — affiliate of the Ian contractor SFR Services L.L.C. (same Boca Raton address); **PRIVATE, not a bank** [C: SFR's Notice of Removal, 6:24-cv-00086 Doc 1 ¶2; ¶7 *"The only entities that are involved in the transactions with Dockside are SFR and SF Real Estate"*] | **UNKNOWN** — free index carries short titles only: #238 "Motion for Approval of Post-Petition Financing" (9/1/26) · #247 "Approval of Post-Petition Financing" (9/8/26) · #246 "Certification" same day [I: possibly a no-objection certification] |
| Committed amount | **"agreed to lend Dockside over $18 million in trade credit"** under a Promissory Note [C ¶2]; *"a purported $18 million loan"* [C ¶14]; press "$18 million" / "more than 18 million" [P]. Exact face UNKNOWN (the Note = Exhibit A, not free). [I] SFR's own complaint (6:24-cv-777 ¶9) puts the contract balance at $18,278,238.04 as of 8/31/23 — fits a note sized to it; no document says so | UNKNOWN |
| Documented funding | **UNKNOWN.** Structure per the Note [C ¶2]: *"SF Real Estate would retain the loan proceeds and would disburse the proceeds to SFR as needed and after Dockside approved a draw on the funds."* SFR's complaint records $9.3M received from Dockside 12/2022–12/2023 — source of those payments not stated | UNKNOWN (MOR #269 filed 9/28/26, not free) |
| Collateral | **UNKNOWN.** Called "trade credit"; **reportedly intended to be repaid** via a 12-yr special assessment ($650–$1,000+/mo per unit; 10.5% [P]) — an intended repayment source per press, not a documented pledge; **whether it was funded or repaid is UNKNOWN**. **UCC: no filing 2022–2026** (CORAL-verified: 2 exact matches, both LAPSED — Eastern Savings Bank 1997, LM Funding 2011, assessment pledges). **Orange County official records (mortgage / assignment of assessments): free but reCAPTCHA-gated — UNSEARCHED** | UNKNOWN (§364 priority unknown) |
| Date / status | Board approved Sept 2023; owner payments from 10/1/2023 [P]. **Contested since 1/8/24** — the association sued SFR, Restoration and SF Real Estate to invalidate the contract and stop enforcement of the Note (Orange Co. 2024-CA-000189-O → removed as 6:24-cv-86); adversaries 6:25-ap-190/191/192 dismissed 12/30/25; **6:26-ap-156 Dockside v. SFR live — PI hearing 11/17/26 9:30 AM** | Approved **2026-09-08**; **no DIP matter on the 9/29 calendar** |
| Bankruptcy treatment | **UNKNOWN.** SF Real Estate is on the creditor matrix **with no amount** and **absent from the Form 204 top-20**; Schedules D/E-F (#28/#33), the claims register and the secured-status motion (#89) are paywalled. [I, weak] petition liabilities $1–10M sit oddly beside an ~$18M note at face — disputed/contingent, or undrawn; both rival readings open | UNKNOWN — no plan or disclosure statement in the free record |

**Corrections to the 9/28 afternoon record (each verified by CORAL at the source):**
- **C1.** The verifier line *"South Florida Real Estate LLC is not shown to be a lender"* is **superseded** — the lender side's own filing says it agreed to lend. The afternoon read was a claim about the bankruptcy docket titles and a foreclosure notice; the answer sat in the related **district-court** docket, one free PDF away. Pointer added on the verifier record; § L row 4 corrected.
- **C2.** **The 9/29/26 1:30 PM hearing is NOT a plan confirmation.** Court calendar (Judge Robson, re-fetched): 1) fee application #214 + SFR objection #220 · 2) debtor's stay-violation damages motion #235 + Shelters responses #264–266 · 3)–4) Shelters emergency repair motions #241/#242; *"Sub V Plan Due: 10/23/25"*; no plan, confirmation or financing line (the next case's row shows exactly those words, so their absence is informative). The earlier "limited objection to confirmation 9/24/26" has **no footprint** in the 220-of-239 title index (12 entry numbers missing from the index — absence is not proof). § L, CALENDAR and KB corrected.
- **C3.** The "$2.7M bank loans / $13.9M liabilities" Dockside in web results is **Dockside, Charleston SC** — a false name match. It is **not** in the reviewer's document on file (grep: no hit); noted so nobody imports it.

**What this settles:** the reviewer's "~$18M borrowing" and CORAL's "unknown DIP lender" are **two episodes** — one now documented (private, contractor-affiliated, contested; face/draws/collateral/treatment unknown), one still unidentified. **Neither is a bank loan on any document read. Nothing here establishes a loss to anyone.** Count stays descriptive and UNGRADED.

## O. DBPR + UCC small-sample test — can association LENDING be matched from Florida public records? (Will's follow-up ④, 2026-09-28 ~20:2x ET; KB ML-CORAL-097)
**Full test → `sources/condo/dbpr_ucc_sample_test_2026-09-28.md`** (Opus researcher, read-only; nothing submitted, no charges, no accounts). **CORAL re-verified:** the UCC API for Dockside (2 lapsed) and Grande Isle (Suncoast UCC-1 #202300207980 "Filed" + linked filing #202302876669 exist), s. 718.501(3)(c) at flsenate.gov (*"maintains accounts"*, *"is limited to"*), and the DBPR bulk CSV (HTTP 200, text/csv). **Row 10 — an ordinary press-named repair borrower — NOT RUN:** ~15 min of searching found no article naming both a Florida association and its lending bank.

| Question | Answer |
|---|---|
| **Can records be matched?** | **Yes — by NORMALIZED NAME only.** 8 of 9 associations exist in both DBPR (as a "Managing Entity" **MA#** record, separate from the building's **PR#** record) and the UCC registry. **0/9 join on exact name; 0/9 on a shared ID** (UCC carries no MA#/PR#; DBPR carries no FEIN/Sunbiz number). **8/9 join after** CONDO→CONDOMINIUM / ASSN→ASSOCIATION / drop-THE normalization; an address corroborates 3/9. **Palm Greens Recreation is in NEITHER system.** |
| **Does DBPR name a lender?** | **No surface observed does.** s. 718.501(3)(c)3 collects the *"Name of the financial institution or institutions with which the association **maintains accounts**"* — depository banks, not lenders; "reserves collected" (Building & Assessment form) is an **annual flow**, not a balance — the SIRS form DOES ask the current reserve balance; the statute limits what the Division may require to contacts, buildings, assessments and a SIRS copy — **no loan field**. The SIRS Reporting Form asks whether the reserve schedule results in a *"special assessment, loan, or line of credit"* and the amount — **planned funding, no lender name**; whether that field appears in the public SIRS Qlik database is **UNKNOWN (data socket 403 to every non-browser client)**. No public dataset of the Building & Assessment form; the one published financial CSV is timeshare-only in practice. |
| **Does DBPR have a bulk export?** | **Yes, free:** ~28,000 condo project rows in five county CSVs (Project Number · Condo Name · Units · Managing Entity Number/Name/address…; coverage "approved, acknowledged and recorded" projects) — the **spine** for any statewide join. |
| **Does UCC name lenders?** | **Yes, when one filed — and only HISTORICALLY in this sample:** 18 association filings, **all lapsed or terminated.** Notables: **Suncoast Credit Union → Grande Isle I & II, UCC-1 1/24/2023, Hurricane-Ian special-assessment repair loan (roof, stucco, clean-up; excludes statutory reserves), UCC-3 termination 10/19/2023 — terminates the financing statement only; loan disposition not stated** · **BOK Lending II → Green Terrace, 2017, lapsed 4/2022** (the one lender that also appears in a bankruptcy; its live claim rests on a recorded MORTGAGE = county records, not UCC [I]) · LM Funding assessment pledges (Ocean Five 2010, Dockside 2011) · Executive National Bank, BankAtlantic, Mercantile, Premier Community Bank, Fidelity Federal — 1998–2007, released. **Collateral text lives only in the filing image** (7 filings pledge assessments). Sister associations surfaced: Windmill Lakes IV (Mutual of Omaha Bank 2019, Filed), Grande Isle III & IV (SBA 2023, Filed) — outside the sample. |
| **Which lending facts remain UNAVAILABLE?** | **Lender identity: partial** (UCC, only if filed; mortgages and unfiled lenders invisible) · **committed amount · funded amount · outstanding balance · default status · maturity: UNAVAILABLE from both systems** · planned loan/LOC amount: partial, unconfirmed (SIRS form; display blocked) · **reserve BALANCE: collected on the SIRS form ("how much does the association currently have in reserves"), display unconfirmed — DBPR does collect a balance, just not a LOAN balance** · collateral: available where a UCC exists (image only) · termination: partial (a UCC-3 ends the financing statement; it does not state whether the loan was repaid, refinanced or remains outstanding). **A UCC-1 proves no balance, funding or default, and Florida permits filing before a security agreement exists.** |

**⇒ A DBPR/UCC build would deliver a NAME-and-COLLATERAL map on a normalized-name join, plus DBPR's self-reported reserve balances and planned financing amounts — but NO funded-loan balance, funding, default or loss.** It can say who pledged assessments to whom and when, and who planned to borrow how much; not what was drawn or whether it performs. **No statewide build tonight (CATO review, Will-adopted 9/28 late, § Q): the draft request is re-scoped to schema + the nine-entity sample FIRST → `sources/condo/DRAFT_DBPR_request_2026-09-28.md` — NOT sent, no charges; Will's call.** County official records (mortgages) are a third system and were not tested.


## P. STATUS hot-surface blocks — ROTATED 2026-09-28 LATE (read-cap rule 7: STATUS hit 78% after the § M/N/O appends). Verbatim; receipt **2230 B · crc32 `184f7f51`**

### RECONCILE WITH MARCO — shared figures (9/28)

## RECONCILE WITH MARCO — shared figures (root canon: ONE number; where we differ, both bases shown)

| Figure | CORAL | MARCO | State |
|---|---|---|---|
| Citizens PIF 8/31 | **266,231**; exposure $74.8B | same | ✅ ONE number (CORAL owns; MARCO's figures reproduced exactly) |
| Citizens Aug **mechanism** | takeout-driven: 8/18 round 11,723 ⇒ ex-round personal ≈ −93 (organic exit still stalled) | "depopulation resumed" | ⚠️ **SAME LEVEL, DIFFERENT READING** — true on the total, not on organic attrition. Packet sent |
| FL intl migration | +178,674 (2025), **−37.0%** same-vintage | same | ✅ MARCO's correction adopted, re-verified at Census |
| OCPS enrollment | **193,656 (9/15/26), −3.97%** | same | ✅ re-verified at primary (md5 `79f25c95…`) |
| FL airports (June) | uninformative — Spirit confound; MIA the clean tell | same (corrected 9/19b) | ✅ adopted as MARCO-owned |
| Condo / SF months supply | **7.7 / 4.3 (Aug)** | 7.8 / 4.5 (Jul) | ⏳ vintage update sent |

### Closed 9/28 line

*Closed 9/28 (evidence → `STATUS_DETAIL.md` § 2026-09-28): **E** Amendment 3 ruling located, Branch A graded · **G** Citizens 8/31 · **H** bankruptcy instrument built · **Q** FL Realtors Aug · **T** enrollment reconciled to ONE figure (193,656, verified at primary by CORAL) · **R** Canadian tariffs 9/8 passed, nothing fired (MARCO/HAWK own) · **P**'s 9/30 date superseded by 12/11. **DAEDALUS L4: `TRADE.md` declared flat.***

### Header headlines (1)–(5), 9/28 afternoon

Headlines: **(1) Statewide FL condo market FIRMED in August** — median +2.8%, sellers got MORE of their ask, faster contracts; 3 of 4 legs cut against "clearing by cutting price." **(2) Citizens −11,965 in Aug is a TAKEOUT round, not organic exit** — ex-round personal ≈ −93 (flat). **(3) Amendment 3 ruling FOUND (8/3, rewritten, no appeal, on ballot as No. 3)** — pre-reg Branch A ⇒ "leaning FAIL"; latest poll 45 yes. **(4) Bankruptcy instrument BUILT — FL filings +21% YoY, pulling away from the US; falsify criterion 5 reads NOT MET on every basis.** **(5) NFIP was extended to 12/11 on 9/2 — the 9/30 cliff this desk carried was stale.**

### FEEDS TO (9/28 afternoon) — rotated 9/28 late, verbatim; receipt **745 B · crc32 `b7073f8c`**

## FEEDS TO

- **PROME** — memo at closeout naming the commit; WQ-241 proposal + cadence (WEEKLY) + watch terms committed `df4e9f1a6`.
- **MARCO** — Citizens mechanism, Aug months-supply vintage, Amendment 3 ruling, NFIP 12/11 (packet).
- **REGINALD** — rail UNCHANGED; Brightline: no FL-bank exposure found; Citizens is takeout-driven not stress-driven. Via NEXUS_BRIEF.
- **CARL** — bankruptcy instrument: FL consumer filings +21% YoY, 1.23× US and widening; NFIP no longer a 9/30 cost cliff. Via NEXUS_BRIEF.
- **DAEDALUS** — STATUS rotated below 70%; L4 `TRADE.md` declared flat; criterion 5 instrumented; criterion 6 instrument named + dated (packet).
- **CREED** — cycle 3 consumed as counter-evidence; keep sending the zeros.

### Two more STATUS sentences — rotated 9/28 late, verbatim; receipt **663 B · crc32 `c0e2ba29`**

### OQ §A State — reading #7 graded under the amended letter

**Re-fire + level guard: INSTALLED 2026-09-28 (Will-ruled, amended letter above) — prospective; reading #7 is neither a re-fire nor a stand-down reading under it (Cape Coral 5.96 in the band), so the leg stays 🟠. Nothing re-graded.**

### THESIS RAILS — directional notes for 11/15 (9/28)

**Directional notes for 11/15 (not grades):** criterion 5 now instrumented and pointing NOT MET; criterion 6 leaning toward NOT MET (Amendment 3 "leaning FAIL"); criterion 3's first two clauses strengthened (inventory 7.7, median +2.8%) but its third ("without forced-sale acceleration") is unchanged.

## Q. CATO review (relayed by Will, 2026-09-28 late) — three bounded corrections APPLIED; round CLOSED
The reviewer independently read Dockside's lender-side filing (pp. 2–3) and Suncoast's termination image, accepted the research, and asked for three wording/scope corrections. Will adopted the direction verbatim: *"Make those wording and request-scope corrections, preserve the unknowns, and close out. Keep the DBPR request unsent. No further broad search or statewide build is needed tonight."*

1. **Retrievals are NOT written off.** CORAL's closing brief had said the DBPR/UCC route "cannot change it at all" and that paid retrievals "cannot make the conclusion stronger" — too absolute. Corrected everywhere: **further retrieval — the seven unread Schedules D, the two post-petition motions/orders (Dockside #238/#247; Grande Isle 22/28), Dockside's note and its claims — could reveal bank debt, or strengthen a limited negative finding by improving coverage, or clarify funding, purpose and treatment. Neither outcome proves statewide absence.** UCC already produced the Suncoast lead.
2. **Termination ≠ repayment.** Suncoast's UCC-3 terminates the financing statement and says nothing about the loan's disposition; every "released"/"payoff" reading replaced (§ L rows 7 + conclusion, § O, STATUS, NEXUS_BRIEF, the DBPR/UCC report). Dockside "repaid via" → "reportedly intended to be repaid via" (§ L row 4, § N, KB ML-CORAL-096, the trace report). **Funding and repayment remain UNKNOWN for both.**
3. **DBPR draft narrowed; "never a balance" corrected.** DBPR's SIRS form collects a current reserve BALANCE and planned financing AMOUNTS (DBPR instructions p. 6) — not funded loan balances or losses. The draft now asks for the schema and field metadata (reporting period, submission/update timestamps, amended-record status) plus the nine-entity sample FIRST; a statewide extract is a later, separate step, not requested. **Still NOT sent.**

**Defensible conclusion (substance unchanged):** association distress is documented; bank repair-loan losses are NOT established in the reviewed evidence; **seven unread secured-creditor schedules and two unidentified post-petition lenders materially limit that conclusion**; Avidia is counterevidence, not a Florida-wide verdict. Count descriptive, ungraded. PACER limits unchanged.

## R. 2026-10-01 (Thu) session evidence — catch-up 9/28 late → 10/1

### R1. Parcl MSI pull 2026-10-01 13:34 ET — ⛔ NOT A READING (mixed stamps, amended MSI-01 letter)
| Metro | MSI | Stamp | Active listings | % cutting |
|---|---:|---|---:|---:|
| Tampa | 7.17 | 9/30/2026 | 27,105 | 51.7% |
| Punta Gorda | 6.45 | **10/1/2026** | 4,123 | 46.6% |
| North Port | 6.31 | 9/30/2026 | 11,972 | 46.1% |
| Cape Coral | 5.94 | 9/30/2026 | 13,139 | 44.5% |
| Lakeland | 6.12 | **10/1/2026** | 8,204 | 46.0% |
| *Jax / Orlando / Miami (context, 10/1)* | 6.39 / 6.19 / 4.78 | 10/1 | 12,199 / 19,894 / 52,508 | 48.9 / 47.7 / 38.6% |
- HTTP 200 ×8, curl+UA; MSI from `<title>` and `__NEXT_DATA__ seo.msiValue` (one server object). **Five graded pages carry two stamps ⇒ per the letter "the pull is not a reading — re-pull later."** Values logged as context only; had they been one stamp, 4-of-5 > 6.00 with Cape Coral in the 5.90–6.00 band ⇒ no rule would apply. % cutting = nCutting/totalCount.

### R2. Columbus Center (CREED CASE-CREED-005) — CLOSED by receiver sale; CORAL holds the case (KB ML-CORAL-098)
Receiver sale deed 2025-03-05, **$76,000,000**, Coral Gables Associates → Alhambra Acquisitions LLC c/o Tourmaline, OR Bk 34662 Pg 4122, qualification "Forced sale; under duress; foreclosure prevention"; assessed 2024 $76.3M · 2025 $64.6M · 2026 $85.0M — **PRIMARY, Miami-Dade PA folio 03-4108-007-2210, re-read by CORAL 10/01.** Filing Oct-2024 ($68.9M loan, $77.4M claimed), receiver Trigild, buyer loan $71.6M Banesco USA — PRESS (TRD, Bisnow). Deficiency: press CONTRADICTS (TRD "doesn't satisfy" vs Bisnow "appears to satisfy") — unresolved. Case no. not found (clerk needs a browser). Reply → `AGENTS/CREED/inbox/2026-10-01_from-CORAL_Columbus-Center-outcome-receiver-sale.md`.

### R3. Dockside at Ventura — 9/29 hearing outcome + CORRECTION (KB ML-CORAL-099; extends § N)
- **Doc 271 (9/29 4:25 PM, hearing memo, docket text re-read by CORAL at PacerMonitor):** #214 Merlin Law contingency-fee application **continued to 10/27/2026 2:30 PM**; #235 stay-violation damages **under advisement**; #241/#242 (Shelters, Unit #207 structural repair) **under advisement**; ore tenus stay-relief motion (#270) **under advisement**. Nothing decided. No entries 9/30–10/1.
- ⚠️ **CORRECTION to § N / CALENDAR 9/29 ("no plan in the free record"):** **#261 (9/24) "Limited Objection to Confirmation of Amended Plan" (creditor Rebecca A. Stelow), related to #222** — an amended plan IS pending; #222 sits between #220 (8/17) and #223 (8/18) ⇒ filed ~8/17–8/18 (by docket position, not read). No confirmation hearing date in the free record. The 9/28 statement was a docket-title read that missed #222.
- **2026 DIP lender: still UNKNOWN** (#238/#247 not free; PACER spend not authorized).
- **The 2023 lender label STANDS.** A researcher called it "unsourced" after searching the bankruptcy docket only; the source is SFR's own Notice of Removal, 6:24-cv-86 Doc 1 ¶2 (civil docket, read 9/28) — the exact perimeter error recorded 9/28 (MEMORY). Not downgraded.

### R4. Brightline (In re FIHPNP LLC, 26-20876 D.N.J.) — first day 9/29
Minutes (9/29): claims agent, extension of schedules deadline, utilities (interim; final 10/29 10:00 AM) granted; joint admin + complex-case 9/28. **DIP: PRESS only** — Bond Buyer 9/29: interim **$258M** approved over CK Opportunities Fund's objection; $190M to non-debtor Brightline Trains Florida LLC; final hearing **10/29**. **No schedules filed** for the FL real-estate debtors (Brightline Property Holdings, New Flagler Development, Flagler Management, DT Miami, etc.). **No FL bank** in the top-20 unsecured list or appearances. ⚪ info, unchanged.

### R5. New FL condo/HOA Chapter 11s, 9/26–10/1 — NONE FOUND
Perimeter: CourtListener, S.D./M.D./N.D. Fla., association-type names from 9/20 + every Ch.11 from 9/26 (8 cases, none an association). Near-miss: *Anderson v. Haven House No. 4, Inc., a Condominium* (S.D. Fla. adv. 26-01346, 9/30) — association is a removed-suit DEFENDANT, not a debtor. Lag risk: feed may trail filings. Count stays **≥9, descriptive, ungraded.**

### R6. News sweep 9/28 → 10/1 (researcher; ⭐ = re-read by CORAL at primary)
| Line | Change | Figure (dated) | Tier |
|---|---|---|---|
| ⭐ Citizens PIF | Weekly headline below Aug month-end | **254,918 as of 9/25/26** (citizensfla.com/news, re-read 10/1) vs 266,231 (8/31) = **−11,313**. Less the 9/15 round (10,210 personal + 40 commercial) ⇒ **≈ −1,063 ex-round in 25 days** vs Aug ex-round ≈ −242 (personal −93, commercial −149). ⚠️ **PRELIMINARY: weekly TOTAL headline vs monthly product-line report — basis not confirmed equal; round may not be fully removed by 9/25.** 9/30 month-end not posted (404, 10/1). Year-end ~248K projection = PRESS (FL Realtors) | PRIMARY count / derived ex-round |
| ⭐ Case-Shiller July (pub 9/29) | Tampa negative YoY | **Tampa −0.73% YoY, −0.09% MoM (NSA, 374.05); Miami +3.53% YoY, +0.39% MoM**; National +1.93%, 20-city +2.47% (press.spglobal.com 2026-09-29, re-read). ⛔ **Single-family repeat-sales — blind to condos** (same perimeter limit as FMHPI) | PRIMARY |
| Realtor.com Sept (Tampa) | Asking price falling | median list **$385,398 −6.6% YoY**; $/sf −6.0% (2nd-worst of top 50); **27.5% of listings cut** (US 20.8%); active −3.8%, new listings −2.1% | PRESS (realtor.com blocked) |
| FL OIR | Atlantic Coast Life (A-CAP, SC) licence suspended eff 10/1 after SC rehabilitation — **LIFE insurer, not property** | — | PRIMARY |
| Property insurer failures | **None new**; DFS receivership list unchanged (UPC, FedNat, Weston, Southern Fidelity); no new FIGA assessment; no Demotech action found | — | PRIMARY (DFS/OIR) |
| NHC 10/1 8 AM | No active storms; "formation is not expected over the next 7 days"; season 8 named / 0 hurricanes | — | PRIMARY |
| Amendment 3 | Yes-side **$18M (all FL Realtors)** vs opposition **$537,357** (~33:1, as of 9/25); Common Cause FL joins opposition; a "Pioneer Institute 74%" poll (504 RV) is press-reported with no original found — **NOT ADOPTED** | — | PRESS |
| VLY | 8-K: acquiring Bluevine (fintech) **$340M** (~$255M cash + 6.3M sh), signed 9/27 — acquisition, not credit | — | PRIMARY (EDGAR) |
| Q3 dates | **BKU 10/21 BMO** (company release 9/22); SSB ~10/26, AMTB ~10/22 = aggregator estimates | — | PRIMARY (BKU) / PRESS |
| Biscayne 21 | No court sign-off found; holdout count conflicts (10 Bisnow vs 6 Armstrong Teasdale) | — | PRESS |
| Searched, nothing new | condo bankruptcies/receiverships/terminations · Fannie/Freddie/DBPR condo rules · bank 8-Ks (EDGAR since 9/20, except VLY) · ATTOM Aug (not out) · VISIT FLORIDA / Census · NFIP (12/11 unchanged) · FIGA 1% ended for policies eff 10/1+ · min wage $15 from 9/30 (legal/press) | — | — |
- **Inference audit (13a) on Tampa:** asking-price falling (Realtor.com −6.6%) + repeat-sales SF slightly negative (C-S −0.73%) + MSI series-high is CONSISTENT with the supply-side leg. Rival: mix shift in listings (asking median is a mix statistic; C-S is not but excludes condos). Velocity/realization legs not in hand → not a mechanism claim. Logged, not interpreted.

### R7. Fort Lauderdale apartments lead (SIG-W-20260929-013, Will-directed, n=1 anecdote) — DATA CHECK RUN (KB ML-CORAL-100)
Full report → `sources/ftl_broward_multifamily_check_2026-10-01.md` (researcher; ⭐ C&W re-read by CORAL at the PDF).
| Claim | Data | Verdict |
|---|---|---|
| "Vacancy everywhere" | ⭐ **C&W/CoStar Broward Q2-26 stabilized occupancy 94.2% (+20bp YoY, highest in 2+ yrs)**; Yardi Matrix Jul-26 94.9% flat (A 95.3%, **C 93.0%, −2.0pp**); FTL-West 91% | **CONTRADICTED for established stock**; weak pockets = Class C, FTL-West |
| Renewals raised aggressively | Yardi Jul-26: renewals **+3.1%** vs new leases **−1.9%** | **SUPPORTED** (the renewal/new-lease gap) |
| New building ~75% vacant after 7 mo | Untestable (unnamed). ⛔ **Every headline occupancy EXCLUDES lease-up by construction** (C&W also excludes <18-mo deliveries). National pace 10–11 leases/mo ⇒ 25% at 7 mo ≈ normal for ~300 units, fast for 500+ | **UNTESTABLE — and outside every instrument** |
| $2,100 / 480 sf studio ($4.38/sf) | RentCafe downtown FTL studio $2,342 / 585 sf = $4.00/sf (Aug-26) | **IN LINE** (small units price higher per sf) |
| "Maturity wall" | No 2026 distress on an operating Broward MF asset found (press only; loan-level data paywalled); one Sunrise 144-unit loan to SS Apr-2025 | **UNTESTED** |
- ⭐ **What the data DOES say:** pricing, not occupancy — ⭐ **C&W effective rent $2,386, −1.5% YoY; Class A −2.2% to $2,706, lowest since 2021; 6 of 9 submarkets down**; Yardi concessions 7.0% of units (~1.1 mo). ⭐ **Supply wave:** C&W H1-26 completions ~2,700 = strongest H1 in market history; *"vacancy is expected to rise, likely approaching the market's 2023 peak"*; Yardi 2026 completions forecast 7,078 vs 3,432 absorbed T12 (forecasts disagree by compiler: M&M 3,300 / C&W ~6,400 est. / Yardi 7,078 — not mixed).
- **CORAL read:** the anecdote's mechanism (empty buildings) is NOT in the data for stabilized stock; the real FL MF stress is **rent concession under a record delivery wave** — a NOI/valuation channel for lease-up loans, not an occupancy collapse. No colour moves; CRE pillar stays 🟡. **No threshold registered** (Will 9/28: no trigger without a written basis); researcher's "occupancy <93.5% / Class A < −3%" are suggestions, NOT adopted. Next observable: C&W/Yardi Q3-26 (~late Oct–Nov). Related, in WALTER's queue (not consumed): CREED 10/01 — Trepp FL MF insurance cost 2025 **−6.2%** median YoY (vs +42.1% in 2023).

### R8. CREED Florida CRE packet (10/1 13:53, `7d0147db8`, Will-routed direct; INFO, no ask) — KB ML-CORAL-101
| # | Item | CORAL disposition |
|---|---|---|
| 7 | ⭐ **FL securitized-MF property-insurance cost, median YoY: 2023 +42.1% (rest of US +16.0%) · 2024 +7.7% (+11.1%) · 2025 −6.2% (+3.4%)** — first negative FL reading in the six-year series | **VERIFIED by CORAL at Trepp 2026-08-27 (PRIMARY-compiler).** Trepp's own caveat kept: *"a pullback after several years of outsized increases, not … evidence that insurance expenses have returned"* to prior levels. ⚠️ **Perimeter:** CMBS-securitized multifamily only — NOT condo-association master policies, and NOT Citizens commercial (+10.4% capped is a RATE, this is a realized COST). Two-sided for falsify criterion 4 (commercial layer): **evidence the private MF commercial layer eased in 2025**; condo master-policy layer still unmeasured. Not graded before 11/15. |
| 5 | ⭐ **Doral Center** (8750 NW 36th St & 3750 NW 87th Ave, Doral; suburban office, 292,229 SF, built 1985/1990, reno 2020): **$53.5M at 7.35000%**, IO, 60-mo, originated **7/30/2026** (WFB), $183.08/SF; NCF $5,355,515; **DSCR 1.34× NCF; debt yield 10.1% NOI / 10.0% NCF; appraised $78.3M as-is (5/18/26); LTV 68.3%**; 6.9% of BMO 2026-5C16 | **VERIFIED by CORAL at the SEC Annex A** (`sec.gov/…/000153949726002080/n6057_x3-annexa.htm`). New-issue cost-of-refi datum for FL suburban office, performing. ⚠️ "Highest coupon of 47 sampled 2026 conduit office loans" = CREED-agent sample claim, **not verified**. |
| 6 | Other FL 2026 conduit coupons (1688 Meridian 6.187% … Marriott Tampa Westshore 6.613%) | Noted, NOT verified (agent sample); not entered as figures. |
| 1–4, 8 | Bacardi ~100K SF lease (Plaza Coral Gables) · Tideline Palm Beach $150M ($1.12M/key; Madison Realty upsized assumed mortgage $55M → $108M) · Monroe Hotel $89M stack incl. $44M C-PACE · 1691 Michigan Ave refi $114.3M · S. FL industrial trades | Noted, SECONDARY (Trepp newsletter citing SFBJ / unnamed newsletter). **Leasing / refi / capital-raising, not distress** — CORAL agrees with CREED's reading. Context for the CRE pillar's 🟡; no row created. |

### R9. ⭐ Florida OIR "Affiliated Fee Analysis" (Risk & Regulatory Consulting; published by Sun Sentinel/Orlando Sentinel 9/25) — Will's three links, 10/1. KB ML-CORAL-102 / -103
**Sources:** report PDF (159 pp; Phase 1 memo **3/31/2021**, Phases 2–4 + exec summary **3/31/2022**; data **2017–19**; 53 FL domestic property insurers reviewed of 57 selected) — https://www.propertyinsurancecoveragelaw.com/wp-content/uploads/2026/09/florida-affiliated-fee-analysis.pdf — **PRIMARY document, read by CORAL** (OIR calls it an unfinished, "incredibly flawed and outdated" draft; insurers dispute methodology). Press: Sun Sentinel 9/19 ("How Florida fights to hide insurers' finances"), 9/25 (publication), 9/28 (Jolly). Full outcome test → `sources/insurance/affiliate_fee_analysis_outcome_test_2026-10-01.md` (researcher; key lines re-read by CORAL).

**What the report says (PRIMARY, exec summary):** insurers net **−$432M** 2017–19 ex one outlier; affiliates **+$1.8B** ex two national outliers; affiliates **forgave $208M** of fees and contributed **~$951M** capital — "several of these infusions were done to replenish lost capital and prevent regulatory intervention"; **MGA fees 20–34% of premium**, total affiliate fees <1% to 63%; 19 of 35 single-state/regional and 1 of 18 national "not fair and reasonable" (= 20). ⚠️ **The test is inconsistent across phases: Phase 1 threshold = affiliate NI > max($2M/yr, 15% of insurer NI); Phases 2–4 = 115%** (re-read at L690–694 vs L3870–3874).

**⭐ OUTCOME TEST (CORAL's question: did the flag predict the 2021–23 failures?) — NO.**
| All 53 reviewed | Failed (FL receivership 2021→10/1/26) | Survived | Rate |
|---|---|---|---|
| Presumed NOT fair & reasonable | 3 (Avatar, FedNat, Gulfstream) | 22 | 12% |
| Undetermined / no verdict | 3 (St. Johns, Weston*, United P&C) | 20 | 13% |
| Fair & reasonable | 0 | 5 | 0% |
- Base rate 6/53 = 11%; flagged vs rest Fisher p = 1.0. Phase 1 only (the one ex-ante memo): flagged 3/13 vs unflagged 2/3. **What predicted failure was review ORDER: Phase 1 5/16 failed vs Phases 2–4 1/37 (p = 0.007)** — OIR evidently reviewed its most worrying carriers first. *Weston match via 2022 merger unverified.
- **Rival tested (inference audit 13a):** the criterion mechanically flags loss-makers (20 of 25 flagged had a 3-yr net loss). Losses alone don't separate failures either (5/37 vs 1/16, p = 0.66). Large loss-makers survived — Heritage −$80.9M, State Farm FL −$152M, ASI −$102M, Security First −$26.8M — **what visibly separated them is a deep-pocketed parent, which the report does not measure.** Weston (failed) had surplus "materially overstated" by a $9M receivable from its own MGA (L3611–3615, re-read).
- ⚠️ Verdict count does NOT reconcile to the summary's 20 (researcher: 25 per company / 18 per group) — not forced. n = 6 failures: no cell supports a statistical claim.
- ⚠️ **CORAL CORRECTION (same session):** I first told Will "UPC (UPCIC) later failed." Wrong — the report's UPCIC is **Universal** P&C (with American Platinum; MGA ERA), still operating; the failed carrier is **United** P&C (no verdict). Caught by the 9/19 article before it entered any record.

**Current carriers (where the report reaches):** flagged NOT-F&R and still operating — American Integrity, HCI/Homeowners Choice, Universal, Heritage, Security First, FL Peninsula/Edison, Tower Hill, Florida Family, Safe Harbor, Cypress; TypTap = enhanced monitoring/business-plan review; People's Trust = no verdict, own filing admitted commissions above fair rate (fees 48–63% of premium). **The Citizens takeout carriers CORAL tracks (Slide, Manatee, Mangrove, One Alliance) did not exist in 2017–19 — the report is silent on them; 21 insurers have entered FL since tort reform (Sun Sentinel 9/19, PRESS).** Sun Sentinel's own review: key FL insurers' 2025 affiliate payments still **20–35% of direct premium** (PRESS, affiliate profits not public).

**CORAL read:** a STRUCTURAL finding, not a signal. Florida-domestic carrier economics sit in the MGA/holding company; the risk-bearing insurer is thin on paper and survives on parent top-ups ($951M in three years). ⇒ **solvency of a takeout carrier = its parent's willingness to recapitalize, which no Demotech rating or statutory filing shows** (sharpens VX-CORAL-TKOUT-01's FedNat/UPC lesson). The regulator's own flag did NOT predict failure — do not use "flagged by the 2022 report" as a fragility marker. No colour moves.

**Policy-regime fork, Nov 3 governor's race (PRESS, campaign statements, 9/28):** Jolly (D) — executive action to define "fair and reasonable", cap + disclose affiliate payments, **FHCF as primary wind insurer** funded by insurer taxes and possibly tourist / **real-estate-transaction taxes**. Donalds (R) — insurer scorecard, continued tort reform, **keep shrinking Citizens**. Berfield fair-and-reasonable bill passed the House 2026, **died in the Senate**. Two-sided for CORAL: a cap squeezes the MGA-funded domestics that absorbed Citizens' book (capital-flight → Citizens re-growth risk) while FHCF-wind could cut household premiums; a transaction tax hits housing. Campaign plans ≠ policy; statute and Senate bind. **Odds are ORACLE's domain — not asserted here.**

## S. 2026-10-08 (Thu) — Isaias pre-landfall wake (coral-1008, PROME WQ-369 C8) — PARTIAL, written 2026-10-08 11:56 ET under PROME's closeout ask

### S1. Parcl MSI reading #8 (stamp 10/8/2026) — evidence
| Metro | Pull 1 11:52:22 ET (stamp · MSI) | **Pull 2 11:53:09 ET = READING #8** | Listings | % cutting |
|---|---|---:|---:|---:|
| Tampa | 10/5 · 7.18 | **7.17** | 26,571 | 51.3% |
| Punta Gorda | 10/6 · 6.36 | **6.42** | 4,103 | 45.5% |
| North Port | 10/8 · 6.32 | **6.32** | 11,795 | 45.6% |
| Cape Coral | 10/8 · 5.91 | **5.91** | 13,086 | 44.1% |
| Lakeland | 10/8 · 6.12 | **6.12** | 8,168 | 46.0% |
- Pull 1 = mixed stamps = NOT a reading (letter: re-pull later). Pull 2 = all five `Updated: <!-- -->10/8/2026` = reading #8. Headers pull 2: `x-vercel-cache: HIT`; `age` 47–48 s on Tampa/Punta Gorda/Lakeland (regenerated by pull 1), 52,836 s North Port, 49,048 s Cape Coral. ⇒ INFERRED: the page stamp is the page BUILD date under Vercel incremental regeneration, not a Parcl data-vintage label; a mixed-stamp pull is usually a cache artifact, cured by a re-pull (10/1's two pulls 15 min apart stayed mixed — a page younger than the revalidate window does not regenerate). Changes nothing in the letter. Context (pull 1, 10/8 stamps unless noted): Jacksonville 6.42 · Orlando 6.25 (10/5) · Miami 4.86.
- Grade: 4-of-5 > 6.00; Cape Coral 5.91 in the band ⇒ re-fire reading fails; stand-down N/A (leg 🟠). No rule applies.
- Storm rule S1–S4 → STATUS OQ §A (canonical).

### S2. Pre-landfall frame — what was read before the closeout ask (rest = GAP)
- **NHC Adv #8 (10/8 15Z, read at nhc.noaa.gov):** 85 mph / 975 mb; forecast 95 kt 10/9 12Z, **85 kt at 29.6N 87.4W 10/10 00Z** (just off Perdido Key/Pensacola), inland 32.3N 87.8W 10/10 12Z. Hurricane Warning Ocean Springs MS → Bay/Gulf County line; Surge Warning to the Suwannee River; Surge Watch Suwannee → Yankeetown. **PWS #8: Pensacola 34/50/64 kt 84/44/14%** · Whiting Fld 77/34/9 · Destin 67/25/7 · Panama City 52/13/3 · Apalachicola 34 kt 27%. No Tampa Bay/SW-FL location in the table.
- **(a) Insurance — Insurance Journal 10/8 (Rabb), READ AT SOURCE by CORAL:** 10 Panhandle counties, wind policies, commercial + residential, OIR end-July: American Bankers 10,630 / $267M · **Citizens 8,882 / >$3.2B** · FL Farm Bureau 8,351 / $6.1B · Castle Key (Allstate) 7,465 / ~$1.7B · Cypress (Berkshire) ~4,900 / ~$2.2B. ⚠️ **FLOOR:** State Farm Florida, Universal P&C and Slide do not report to OIR. **Michael 2018 — OIR primary (floir.gov HurricaneMichaelClaimsData, read 10/8): 158,991 claims; total estimated insured losses $9,132,526,254; paid $8,510,860,259; Bay County 95,184 claims (county table as of 12/13/2019; line table as of 11/2/2020).** ⚠️ **Vintage CORRECTED 10/9 → § T6** (that county table sums to the 11/2/2020 total; the Dec-2019 PDF has Bay 88,303). **Sally 2020 — OIR page 404 at floir.gov; figures $576,943,637 / 71,998 claims are SEARCH-RELAYED (IJ: "<72,000 claims, ~$577M"), NOT re-read at primary;** Wayback snapshots 2020-10-20 → 2024-02-26 exist (CDX), unread = GAP. FHCF/Citizens reinsurance attachment: not read = GAP. Citizens new-business suspension (secondary site, per WALTER): not verified = GAP.
- **(b) Bank rail: UNTOUCHED in both directions until a registered observation** (Q3 prints from BKU 10/21). A landfall is a collateral/insurance event, not a bank-credit observation. Panhandle bank names (CCBG etc.) from the REGINALD-shared list: not enumerated = GAP.
- **(c) MSI leg:** storm rule pre-registered (STATUS OQ §A). The five graded metros are 250–400 mi from the warnings; the Panhandle metros carry their own 10/8 baseline.
- **Analog (item 3), working view, not finished:** Sally is the closer comparator on landfall point and intensity (Cat 2, 110 mph, just west of Pensacola); Michael (Cat 5, Mexico Beach) is the tail case. Sally was slow and very wet; Isaias is forecast faster (ENE 10 mph, accelerating). Housing-series figures for Sally: not pulled = GAP.

## T. 2026-10-09 (Fri) — Isaias POST-LANDFALL WAKE (coral-1009pm, PROME prome-1e spawn on DOCKET L638) — evidence

### T1. Landfall and the warning set — read at primary by CORAL (NHC feed 21:38 ET) + researcher sweep of all 20 advisories (21:37–21:40 ET, each re-checked by grep)
- **NHC TCU WTNT64 KNHC 100130, 830 PM CDT Fri 10/9:** *"...ISAIAS MAKES LANDFALL NEAR DESTIN FLORIDA..."* · *"NWS Doppler Radar data indicate that Hurricane Isaias made landfall near Destin, Florida, around 830 PM CDT (0130 UTC) with maximum sustained winds of 105 mph (165 km/h). The estimated minimum central pressure is 971 mb"* · 30.4N 86.5W, ~40 mi E of Pensacola, ~50 mi WNW of Panama City, N at 19 mph · Panama City Beach NOS gauge **5.6 ft above MHHW** · Santa Rosa Sound WeatherFlow 91 mph sustained / 116 mph gust · Pensacola WeatherSTEM gust 100 mph. **ONE FIGURE (agreed with AEOLUS by message 21:40 ET): landfall near Destin (Okaloosa Co.), 8:30 PM CDT, 105 mph per the TCU. The 90 kt / Category 2 conversion and the C1 NOT-FIRED grade are AEOLUS's (KB-AEO-189) — cited, not restated.**
- **NHC Intermediate Adv 13A, 700 PM CDT:** 110 mph, 967 mb, 30.1N 86.6W; hurricane-force winds to 35 mi, TS-force to 205 mi; *"Weakening is expected after landfall, and Isaias is forecast to become post-tropical on Saturday."* Rain 4–8 in, locally 15, southern AL / FL Panhandle and Big Bend / SW GA. Surge AL/FL border → Grayton Beach **6–9 ft**; Grayton → Indian Pass 4–7; Indian Pass → Steinhatchee 4–6; Steinhatchee → Suwannee 3–5; Suwannee → Yankeetown 2–4. Adv 14 (10 PM CDT) not out at 21:40 ET.
- **Warnings in force (unchanged Adv 8 → 13A; "CHANGES WITH THIS ADVISORY: None"):** Hurricane Warning Ocean Springs MS → Bay/Gulf County Line · Storm Surge Warning Mouth of the Mississippi → Suwannee River · TS Warning east of Bay/Gulf line → Aucilla River · Storm Surge **Watch** Suwannee River → Yankeetown. **County set from the NWS local statements (PRIMARY, zone-level):** KMOB 13A (714 PM CDT): Surge + Hurricane Warning *"Escambia Coastal … Okaloosa Coastal, and Santa Rosa Coastal"*, Hurricane Warning the inland zones of all three · KTAE 13 (532 PM EDT): Surge + Hurricane Warning *"Coastal Bay and South Walton"*; Hurricane Warning Central/North Walton, Inland Bay, Holmes, Washington; Surge + TS Warning Coastal Franklin, Gulf, Jefferson, Wakulla; Surge Warning Coastal Dixie, Coastal Taylor; TS Warning Calhoun, Gadsden, Jackson, Leon, Liberty and the inland Franklin/Gulf/Jefferson/Wakulla zones · KTBW 13 (512 PM EDT): *"A Storm Surge Watch is in effect for Coastal Levy"* — and, ⚠️ NOT a watch or warning, *"prepare for locally hazardous surge having possible limited impacts across coastal Citrus, Hernando, Pasco, Pinellas and Hillsborough Counties."*
- **History (researcher, all 20 advisory texts, VERIFIED by grep for the nine counties + Tampa/Anclote = 0 hits):** Adv 4–5A (10/7): Surge Watch Mouth of the Mississippi → Yankeetown, Hurricane Watch Bay St. Louis → Indian Pass · Adv 6 (10/7 10 PM CDT): watches → warnings, Surge Warning to the Steinhatchee, Surge Watch Steinhatchee → Yankeetown · Adv 8 (10/8 10 AM CDT): Surge Warning extended to the Suwannee. Southernmost Isaias product at any time = the Surge Watch ending at Yankeetown (Levy).
- **FEMA (PRIMARY, OpenFEMA v2):** 0 Florida declarations dated ≥2026-10-01; 0 with "ISAIAS" in the title; dataset `lastRefresh` **2026-10-09T13:10:07Z** ⇒ anything declared after 9:10 AM EDT Friday is invisible to this read. fema.gov/disaster/declarations HTTP 403 (not read). **KNOWN-UNKNOWN, not "no declaration."**
- **Florida state emergency (PRIMARY, flgov.com PDFs, EO 26-211 re-read by CORAL 21:41 ET):** EO 26-202 (10/6) 25 counties; **EO 26-211, signed 10/7, amends it to 27 — adds Citrus and Levy.** ⚠️ Corrects the carried "Levy outside EO 26-202 / no EO after 26-202" (AEOLUS 10/8 probe of 26-203/204 only) — AEOLUS accepted and owns the record: **KB-AEO-190** (KB-AEO-175 marked CORRECTED, `81a66a315`). Cite KB-AEO-190 for the 27-county set. None of the nine graded-metro counties is in either EO. *(The state EO is not an S2 trigger; recorded for completeness.)*

### T2. Storm rule S1–S4 applied (letter in STATUS OQ §A, pre-registered 10/8 11:56 ET, `cc14b3ac3` — applied as written, nothing reworded)
- **S1:** reading #8 (stamp 10/8) stands as graded 10/8 — no change.
- **S2 test at landfall (as of 21:4x ET 10/9):** none of Hillsborough · Pinellas · Pasco · Hernando · Charlotte · Sarasota · Manatee · Lee · Polk was under an NHC Hurricane or Storm Surge **Warning** at any advisory (nor a watch); no FEMA major-disaster declaration names any (none exists in OpenFEMA at its 13:10Z refresh). **⇒ A reading stamped 10/10–10/23 is, on tonight's facts, graded as normal with NO storm flag.** ⚠️ **The S2 window stays OPEN on the FEMA leg:** a later Isaias DR naming any of the nine counties *between the prior reading's stamp and the new one* makes that reading storm-affected. Check OpenFEMA at every reading through 10/23. (Idalia 2023's DR named Tampa Bay counties on surge; the TBW "limited impacts" line keeps this from being an idle check — INFERRED analog, not a forecast.)
- **S3:** nothing flagged; no clock exists to report (reading #8 failed the re-fire test — Cape Coral 5.91 in band).
- **S4:** Panhandle metros are not graded instruments; their 10/8 baseline stands (Pensacola 6.02 · Panama City 6.14 · Tallahassee 5.42; Crestview–FWB–Destin slug 404). **No Parcl pull tonight** — no reading is due (next = first single-stamp pull; review_by 10/15), and a post-landfall pull would show pre-storm listings anyway.

### T3. Citizens — Panhandle exposure, reinsurance attachment, FHCF, binding (researcher pulls 21:37–21:45 ET; county rows, statewide totals, binding notice and weekly headline RE-READ by CORAL)
**By county — Citizens "Detail by County" as of 8/31/2026 (PRIMARY, pub 9/8; `citizensfla.com/documents/20702/38830519/20260831+Detail+by+County.pdf`). Excludes takeouts. Exposure = total insured value, not loss.** CORAL re-summed Escambia and Okaloosa across all six product lines (PR-M · PR-W · CR-M · CR-W · CNR-M · CNR-W) and the statewide total (**266,231 = the 8/31 month-end already carried**; exposure $74.81B).
| County (warning class) | PIF | Exposure | of which wind-only (PR-W+CR-W+CNR-W) |
|---|---:|---:|---|
| Escambia (HU+SS) | 2,792 | $1,289M | $996M |
| Santa Rosa (HU+SS) | 1,126 | $412M | $172M |
| Okaloosa (HU+SS; landfall) | 1,285 | $496M | $75M |
| Walton (HU+SS) | 1,360 | $621M | $535M |
| Bay (HU+SS) | 1,764 | $486M | $235M |
| **Hurricane-Warning 5** | **8,327** | **$3,304M** | — |
| Gulf · Franklin · Wakulla · Jefferson · Taylor · Dixie (SS warning) | 1,251 | $321M | — |
| **11 warning counties** | **9,578** | **$3,625M** | — |
| Levy (SS watch) | 586 | $97M | — |
| 12 counties | 10,164 | $3,722M | wind-only = 55.5% of exposure |
- **Condo-association layer (CR-M + CR-W, commercial residential) in the HU-Warning 5: 55 policies, ~$140M** (Okaloosa 16 / $46.1M · Walton 22 / $12.2M · Escambia 4 / $38.4M · Bay 8 / $35.5M · Santa Rosa 5 / $7.7M) ⇒ **the Panhandle condo-tower master-policy risk is NOT at Citizens in size** — it sits with private/surplus-lines carriers CORAL cannot see (GAP; same blind spot as the OIR table, which excludes State Farm FL, Universal P&C, Slide).
- **12/31/2025 → 8/31/2026 the 12 counties fell 17,111 → 10,164 PIF (−40.6%), $6.245B → $3.722B (−40.4%)** — takeout-era depopulation reached the Panhandle; Citizens' storm exposure there is ~60% of what it was in January.
- **Reconcile vs the OIR table (WALTER -019 / Insurance Journal 10/8): "Citizens 8,882 policies / >$3.2B, 10 Panhandle counties, wind policies, end-July"** = a different perimeter (unnamed 10 counties, wind-coverage policies, July). **ONE figure CORAL carries for Citizens: Citizens' own by-county file, 8/31/2026 — HU-Warning 5 = 8,327 / $3.30B; 11 warning counties = 9,578 / $3.63B.** The OIR table stays the multi-carrier floor, quoted only with its label.
- **Weekly headline (PRIMARY, re-read 21:51 ET):** *"Policies in Force as of October 02, 2026: 254,736"* (9/25: 254,918; −182 w/w). vs 8/31 266,231 ⇒ −11,495; less the September takeout round ⇒ ≈ −1,2xx ex-round, ⚠️ PRELIMINARY (weekly-vs-month-end basis still unconfirmed; STATUS carries the 9/15 round as both 10,250 and 10,210 — DISCREPANCY, unresolved, see SCRATCH). **9/30 month-end and county file NOT-YET-PUBLISHED** (404; 8/31 file posted 9/8 ⇒ expected ~mid-Oct, INFERRED).
- **Binding suspension (PRIMARY, re-read 21:51 ET):** *"Policy binding has been suspended statewide as a result of Tropical Storm Isaias as of 11:05 a.m. ET, on October 7, 2026."* Standard rule (any NWS TS/hurricane watch or warning for any part of the state) — confirms WALTER's secondary item. ⚠️ **Weekly PIF prints from 10/7 until the lift are suspension-affected** (no new binds) — do not read them as organic exits or retention.
- **Isaias claims (Citizens, OIR data call): NOT-YET-PUBLISHED** (OIR catastrophe page no Isaias entry; newsroom latest 10/7).

**Reinsurance attachment (Citizens FIC/Board materials, PRIMARY per researcher; key lines re-read by CORAL in the extracted text):**
- 2026 program **$2.82B** ($691M traditional + $2.13B cat bonds; $1.29B new placement + $1.53B multi-year from 2025), cost **$276.5M**, board-approved 5/8/2026. ⚠️ **Basis note for the carried "net ROL 8.46% vs 11.95%":** 8.46% is the **new 2026 placement** only; the whole $2.82B program's weighted net ROL is **9.52%** (FIC exec summary 6/23/26, p.2 lines 86–92) — both correct, different denominators.
- Tower (FIC 9/23/26 layer chart, read from an image by the researcher — NOT re-read): Citizens retains the first **~$0.842B** from surplus; FHCF reimburses *"$1.170 Billion (90.0% of $1.301 Billion xs $0.745 Billion)"* on preliminary retention estimates; private layers above to ~1-in-120 ($5.568B incl. commercial non-residential). *"Approximately 27% of surplus is exposed in a 1-in-100 year event"* (re-read). Per-account (PLA/CLA/Coastal) retentions not published separately (one combined residential tower).
- Surplus **$5.455B at 6/30/2026** (Q2 statutory statement, researcher). ⇒ **Isaias attaches nothing above Citizens' own retention unless its Citizens loss exceeds ~$0.84B** — against **$3.6B of total insured value in the 11 warning counties**, a >23% loss ratio on TIV would be needed. INFERRED arithmetic, not a loss estimate: **Citizens' surplus absorbs Isaias; no assessment path is in sight.**
- **FHCF 2026-27 (May 2026 claims-paying-capacity report, PRIMARY per researcher; re-read):** *"$11.93 B – Industry Retention"* · *"$12.08 B Projected 2026 Year-End Fund Balance"*; $17B statutory limit; FHCF pays on insurer loss reports (*"no later than December 31 … and quarterly thereafter"*, s.215.555) — **an industry event far below $11.93B never reaches the Fund.** October 2026 capacity report NOT-YET-PUBLISHED.


### T4. Panhandle bank list — DEPOSIT FOOTPRINT, not loan exposure (FDIC SOD as of **6/30/2026**, api.fdic.gov, pulled 21:38 ET; totals and the four named ratios re-computed by CORAL from the raw JSON)
⚠️ **What this is and is not:** branch deposits locate a bank's local franchise. They are **not** local loan exposure (loans book elsewhere; non-bank and credit-union lenders — Navy Federal, Eglin FCU — are outside SOD), and they say nothing about damage. **Bank-transmission rail: UNTOUCHED — NOT met, NOT armed.** A landfall is a collateral/insurance event, not a bank-credit observation; the rail's instrument stays the 7-name FL watchlist and its first Q3 print, **BKU 10/21**.
| County (core 5) | Deposits 6/30/26 | #1 (share) |
|---|---:|---|
| Escambia | $6,285.8M | Regions 16.1% |
| Santa Rosa | $1,860.4M | Regions 34.5% |
| Okaloosa (landfall) | $5,250.7M | Pinnacle 14.1% |
| Walton | $3,092.6M | Regions 20.1% |
| Bay (right-front) | $4,737.0M | Regions 20.0% |
| **Core 5** | **$21,226.5M** | Regions 18.3% |
Secondary: Gulf $881.9M / Franklin $321.9M, Centennial (HOMB) 89.5% / 76.9%.

| Listed name (≥2% of domestic deposits in core 5) | Core-5 deposits | Total domestic | Share | Q3 print (company release via Finviz repost — SECONDARY) |
|---|---:|---:|---:|---|
| Trustmark (TRMK) | $1,444.1M | $16,217.0M | **8.90%** | Tue 10/27 AMC |
| Hancock Whitney (HWC) | $2,316.1M | $29,883.6M | **7.75%** | **Tue 10/20 AMC** |
| ServisFirst (SFBS) | $794.8M | $14,573.4M | **5.45%** | **Mon 10/19 4:00 ET** |
| SmartFinancial (SMBK) | $266.7M | $5,393.7M | 4.94% | — |
| Home BancShares (HOMB) | $716.7M | $19,562.0M | 3.66% (8.96% with Gulf+Franklin) | — |
| Renasant (RNST) | $739.7M | $22,166.2M | 3.34% | — |
| Regions (RF) | $3,885.1M | $131,776.0M | 2.95% (largest $) | — |
| Ameris (ABCB) | $471.2M | $22,694.5M | 2.08% | — |
| United Bancorporation of Alabama (UBAB, OTC) | $210.3M | $1,224.4M | 17.18% | — |
- **CORAL's own watchlist is essentially OUTSIDE the landfall zone:** CCBG 1.68% ($64.2M of $3,817.1M) · SSB 0.32% · SBCF / BKU / VLY / USCB / AMTB **0** branches in the core 5. ⇒ The Panhandle exposure sits with **Gulf Coast regionals (REGINALD's national/regional perimeter)**, not with the SE/SW-FL condo-wired names the Coral Bleaching rail grades. ⭐ **The first Panhandle-footprint prints (SFBS 10/19, HWC 10/20) land BEFORE BKU 10/21** — descriptive reads for storm commentary only; they are not rail instruments and adding them would change an instrument (Will's call, not proposed).
- Private local franchises most exposed: FNBT Bank (Fort Walton Beach) $555.9M, ~100% local, 9.0% of Okaloosa · Five Flags Banks (Pensacola) $277.6M, ~100% · Gulf Coast Bank & Trust 12.2% of its deposits, 13.0% of Walton.
- Since SOD 2025: Synovus branches report as **Pinnacle** (PNFP, 1.75%); Cadence's as Huntington.
- Live 10/9 close (FORGE `fetch.py`, 21:38 ET — context only, no trade view): TRMK $44.21 −0.76% · HWC $72.40 −0.43% · SFBS $38.41 −0.49% · CCBG $48.10 −1.05% · KRE $69.01 −0.83%.

### T5. Insurers — the 10/7 rally question (AEOLUS ask 2) and flood vs wind (ask 4)
**Filings (SEC EDGAR, researcher 21:38–21:43 ET; UVE/AII/HCI retention lines re-read by CORAL in the filing text):**
| Co | FL concentration disclosed (as-of) | First-event retention 2026-27 | Program | Isaias statement (EDGAR since 10/6, 21:42 ET) |
|---|---|---|---|---|
| UVE | FL **<50% of TIV** (3/31/26, renewal PR) / 47.1% (6/30/26 10-Q); 10-K: concentration *"in Broward, Palm Beach and Miami-Dade counties"* | *"combined $45 million first event statutory retention"* (+ a $66M captive layer at the parent per researcher, not re-read) | $2.623B, FHCF 90% | NONE |
| HCI | no regional TIV table; Tower 3 covers HCPCI *"policies issued throughout the remaining northern Florida region"* + all Tailrow and CORE (condo-owners reciprocal) policies | Tower 3: *"$2.8 million for both first and second event"* | Tower 3 *"up to $431.5 million"* single event; *"$649.7 million"* all occurrences (8-K 6/1/26) | NONE |
| HRTG | FL 29.2% of TIV / 47.4% of premium (12/31/25, researcher calc) | ~$50M Southeast, to its captive | SE $1.865B, retention to 1-in-100 | NONE |
| AII | top-11 counties by TIV include **no Panhandle county**; "Others" 41% (12/31/25) | *"$35.0 million for the first event, $20.0 million for the second"* | $2.25B, 1-in-130 | NONE |
| SLDE | SE 28% / W-Central 11% / Central 10% / SW 17% of TIV (12/31/2024 — stale, predates its Citizens takeouts) | $166.8M first event | $3.981B first event | NONE |
**Answer (separating record from inference):** *Filings:* none of the five publishes a Panhandle exposure figure; what they disclose puts the weight in South/Central/Southwest Florida, and first-event retentions ($2.8M–$166.8M) are small against single-event towers ($0.43B–$3.98B). *Inference (not established):* a Category 2 landfall in Okaloosa most plausibly costs each no more than its retention — a capped, budgeted loss — while the track missed the South-Florida concentration the market prices; that fits the 10/7 rise and the modest 10/9 declines (UVE −2.38%, HRTG −1.14%, AII −0.74%, HCI −0.34%, SLDE −0.63%; `fetch.py` 10/9 close). **The filings cannot separate "small Panhandle exposure" from "inside retention."** ⚠️ Name-collision trap: Universal's 2020 "full retention event" ($15M) is the 2020 Isaias.
**Flood vs wind (ask 4):** the wind-policy perimeter (Citizens, the OIR Panhandle table, the primaries) is **not** where surge and inland-rain loss lands. Surge (6–9 ft Pensacola–Grayton; PCB gauge 5.6 ft MHHW) and 4–8 in rain (locally 15) on a Panhandle that went in wet (NWS TAE 10/2) fall on **NFIP or go uninsured**. NFIP is authorized only to **2026-12-11** (H.R. 6500) — claims from this storm will be adjusting across that date. Big Bend surge (Dixie/Taylor warnings) = a fourth surge event on the Idalia/Debby/Helene coast in ~38 months (AEOLUS HURDAT2) — repetitive-loss exposure there is not yet quantified by CORAL (GAP).

### T6. Analog — Sally / Michael / Ivan from FL OIR primaries (Wayback snapshots of floir.com/floir.gov; Sally page and Michael page RE-READ by CORAL)
| Storm (FL landfall context) | OIR claims | Est. insured loss | Paid | Data as of (days after landfall) | Snapshot |
|---|---:|---:|---:|---|---|
| **Sally 2020** (Cat 2, Gulf Shores AL, ~105 mph; Pensacola right-front) | **71,998** | **$576,943,637** | — | **Oct 26, 2020 (~40 d)** | `web.archive.org/web/20240226175331/https://www.floir.com/Office/HurricaneSeason/HurricaneSallyClaimsData.aspx` |
| Sally, first release | 56,852 | $300,715,784 | — | Sep 28, 2020 (~12 d) | snapshot 20201020200117 |
| **Ivan 2004** (Cat 3, Gulf Shores AL; Pensacola right-front) | **210,900** | $4,790,251,466 expected gross | $2,954,587,700 | Aug 15, 2005 (~336 d) | `…/20060325044708/http://www.floir.com/pdf/CY2004HurricaneBriefing_082005.pdf` |
| **Michael 2018** (Cat 5, Mexico Beach) | **158,991** | **$9,132,526,254** | $8,510,860,259 | **Nov 2, 2020 (~25 mo)** | `…/20260118072057/https://floir.gov/Office/HurricaneSeason/HurricaneMichaelClaimsData.aspx` |
| Michael, Dec-2019 PDF | 149,815 | $7,856,069,561 | $7,440,971,939 | Dec 13, 2019 (~14 mo) | `…/20210126112006/https://floir.com/siteDocuments/HurricaneMichaelClaimsData12132020.pdf` |
- ✅ **Sally's $576,943,637 / 71,998 now VERIFIED at primary-via-archive** (was SEARCH-RELAYED on 10/8) — but it is a **40-day** figure that **nearly doubled (+92%) from the 12-day release**; OIR never posted a later Sally call. Sally lines: residential 57,373 · commercial 3,649 · private flood 207 · BI 50 · other 10,719. **No Sally county table was ever published.**
- ⚠️ **CORRECTION to § S2 (10/8):** "Bay County 95,184 claims (county table as of 12/13/2019)". The page heads its county table *"Claims Data as of December 13, 2019, by County"*, but the table's **TOTAL row = 158,991 = the Nov 2, 2020 total**; OIR's actual Dec-13-2019 PDF gives **Bay 88,303 of 149,815**. ⇒ 95,184 is the Nov-2020 vintage under a stale page heading (INFERRED from the sums, which CORAL re-read). Michael's Escambia/Santa Rosa/Okaloosa/Walton are not broken out (inside "Rest of the State" 9,671).
- **Ivan by county (OIR CY2004 summary, paid, as of 8/15/2005; rows sum to the statewide total ±$2):** Escambia 101,715 claims / $1,698M · Santa Rosa 43,785 / $668M · **Okaloosa 32,297 / $312M** · Walton 4,564 / $48M. Opal 1995 (Okaloosa landfall): NOT FOUND at any primary.
- **Working analog view (not a loss estimate):** Isaias (105 mph at landfall, centre over Okaloosa, Pensacola–Destin on the west/left side and Walton–Bay on the right-front) sits **between Sally and Ivan**: Sally's intensity, a landfall ~70 mi further east, and the strongest quadrant over the Walton/Bay beach-condo corridor rather than Pensacola. The OIR perimeter = FL-regulated carriers + Citizens only; **NFIP, surplus lines and uninsured losses are outside it**, and the three storms sit at different development points (40 d · 336 d · 25 mo) — compare like with like when the Isaias data call prints. **AEOLUS's perimeter flag adopted:** OIR figures are Florida-only; Sally's industry-wide figure (AL landfall) is a different, larger perimeter.

### T7. Panhandle condo / coastal and MARCO overlap
- Condo exposure in the landfall corridor is visible only at Citizens (CR-M/CR-W 55 policies, ~$140M TIV in the HU-Warning 5) — **the Destin/30A/PCB condo towers' master policies are mostly outside Citizens and outside OIR's reporting perimeter.** Whether they carry >$50K/unit master deductibles (the binding GSE warrantability constraint, OQ D) is unobserved. **No Panhandle condo figure is asserted.**
- Panhandle tourism (beach rental season, TDT) is **MARCO's** frame; WALTER put MARCO on info. **No shared FL figure produced tonight ⇒ nothing to reconcile.** MARCO dark (~15 d at boot.py).
- Ports: Pensacola and Panama City at USCG Condition YANKEE 10/8 (WALTER -046, USCG primary per WALTER; not re-read).

### T8. Inbox drain + housekeeping (coral-1009pm)
- **26 of 26 items logged** in `board_log.tsv` (17 `inbox/WALTER/` + 9 legacy: 4 PROME · 3 AEOLUS · 2 DAEDALUS), moved to `processed/` with `consume:CORAL`. Dispositions: acted 17 · noted 5 · info-only 3 · deferred 1 (SIG-W-20261008-040 Pembroke Lakes Mall foreclosure — unverified, next normal session). coral-1008's 13 read-but-unlogged are inside this count.
- SWFWMD (SIG-W-20261002-030 ask, PRIMARY, read 21:40 ET): *"Modified Phase III … one-day-per-week water shortage restrictions were extended through March 31, 2027"*; 12-month deficit **15.4 in** through Aug; Tampa Bay Water's reservoir 7.87B gal (9/20) ≈ half capacity. Touches no registered CORAL item (water = AEOLUS).
- DBPR **W212505-100226** recorded → `sources/condo/DBPR_request_W212505-100226_log.md`; draft header now says SENT.
- WQ-399 receipt form installed in `CLAUDE.md` step 9b (C4 own-charter edit).
- CALENDAR: 21 resolved Jul 17 → Sep 16 rows rotated verbatim → `archive/CALENDAR_RESOLVED_ROTATED_20261009.md`.

## T0. STATUS hot-surface blocks — ROTATED 2026-10-09 (coral-1009pm; read-cap rule 5: STATUS was 27,947 B = 86% of budget before this session). Verbatim, unedited; receipts via `python3 PROME/tools/measure.py` on this file. State disagreement ⇒ STATUS wins.

### T0 · Header `Last Updated` line (as of 10/8 11:56 ET)

**Last Updated:** 2026-10-08 11:56 ET (Thu, coral-1008, Isaias wake — PARTIAL: MSI reading #8 graded, no rule applies, leg 🟠; Isaias storm rule pre-registered in OQ §A; pre-landfall frame + analog + inbox drain incomplete → `STATUS_DETAIL.md` § S). Prior: 2026-10-01 ~14:xx ET (Thu) — **CATCH-UP 9/28 late → 10/1, Will-launched.** No colour moves: no new FL insurer failure, no new association Ch.11, no storm, no watchlist credit 8-K. New: Citizens **254,918 (9/25, prelim)** · Case-Shiller **Tampa −0.73% YoY** (Jul, SF) · Dockside **amended plan pending** (correction) · Columbus Center = **closed 2025 receiver sale** · Fort Lauderdale apartments lead **checked: occupancy holds, rents soften** · Parcl pull **NOT a reading** (mixed stamps). Evidence → `STATUS_DETAIL.md` § R. *(Prior: 9/28 ~20:xx late pass, § M–Q.)*

### T0 · § "9/28 (Mon) — READ FIRST" pointer + one-line state

## 9/28 (Mon) — READ FIRST: the catch-up table is ROTATED → `STATUS_DETAIL.md` § "2026-09-28 READ-FIRST table — ROTATED" (verbatim, crc `fc809d76`)

**One-line state:** Aug statewide condo market firmed (counter-evidence) · Citizens drop = takeout round · Amendment 3 on ballot, Branch A "leaning FAIL" · bankruptcy +21% YoY, 1.23× US (level trigger retired, WQ-322) · NFIP to 12/11 · 8 named / 0 hurricanes · MSI #7 4-of-5 in the policy buffer (amended letter, WQ-241) · enrollment now tracked (VX-CORAL-ENRL-01) · **Redfin: Miami's buyer's-market gap is condo-led and NARROWING; Orlando's jump is NOT corroborated by actual sales (ML-CORAL-091).**

### T0 · Dashboard row "Association bankruptcies (verified 9/28)"

| **Association bankruptcies (verified 9/28)** | **≥9** condo-association Ch.11s, SDFL+MDFL since 1/2025 — **DESCRIPTIVE, UNGRADED**. Causes: litigation, casualty/insurance, governance — **none documented as SIRS/milestone**. **No confirmed STRESSED bank REPAIR loan to an association found in documents reviewed ≠ no bank exposure** (Schedules D unread for 7; DIP lenders unknown; Palm Greens' $192K bank premium finance = separate category, motion only). **9/28 late: Dockside's 2023 Ian repair lender DOCUMENTED — South Florida Real Estate LLC, a PRIVATE contractor affiliate ("over $18M in trade credit", contested; face/draws/treatment unknown); Grande Isle had a Suncoast Credit Union repair loan (UCC-1 1/2023, terminated 10/2023; repayment unknown). DBPR/UCC: names, collateral, reserve balances, planned financing — never a funded-loan balance or loss (§ N–Q).** Table → `STATUS_DETAIL.md` § L **10/1: no new FL association Ch.11 9/26–10/1 (CourtListener). Dockside 9/29: nothing decided (fee app → 10/27; rest under advisement); ⚠️ CORRECTION — an amended plan (#222, ~8/17) IS pending, #261 objects (§ R3).** | ⚪ |

### T0 · Dashboard row "Hurricane season 2026"

| Hurricane season 2026 | **8 named / 0 hurricanes; no FL landfall**; NHC 9/28: no formation 7d | 🟡 |

### T0 · FL BANK EXPOSURE paragraph, 9/28-late tail

⭐ **9/28 late — filing-verified BASELINE (follow-up ③): Avidia Bancorp's $494.3M condo-association REPAIR-loan book is 100% current · 100% pass · 0 charge-offs · reserve releasing at 6/30/2026 (10-Q filed 8/13) — a NATIONAL book with a Florida slice ($78.4M of $506.7M at YE2025; largest loan $22.8M Miami Beach, performing), so counterevidence, not a Florida-only result. USCB 6/30/2026 10-Q: non-accrual $2.148M on $2,316.7M; 'condo commercial' $68.7M clean — ⛔ NOT a verified association-loan proxy (category undefined; Association book size undisclosed).** → `STATUS_DETAIL.md` § M.

### T0 · Dashboard row "Citizens policies in force" (as of 10/1)

| Citizens policies in force | **266,231 (8/31)**, −4.3% — **takeout-driven** (8/18 round 11,723); ex-round personal ≈ −93; commercial **−149** real. ⭐ **254,918 (9/25 weekly headline, PRIMARY)** = −11,313; less 9/15 round (10,250) ≈ **−1,063 ex-round** — ⚠️ PRELIMINARY (weekly total vs monthly basis unconfirmed). 9/30 month-end not posted (10/1) | 🟠 |

### T0 · OWED rows H2 · I · S (closed)

| H2 | ✅ **Criterion 5 operationalized (WQ-321) + level trigger RETIRED (WQ-322), both Will-ruled 2026-09-28:** leg A absolute scored (M.D.+S.D. all-chapter per-capita 12-mo YoY ≥5pp below its preceding four-table max, two consecutive tables); leg B relative reported only — prospective policy choices. The ~230/260 level trigger is retired, not replaced; the growth-warning rule is retained unchanged and unvalidated | next F-2 table ~late Oct–Nov | ✅ closed |
| I | ✅ **Biscayne 21 / Two Roads — SETTLED 8/31/26** (press; ~$50M one anonymous source; court sign-off pending). ⚠️ Whether the Feb-2026 "economic waste" suit was dismissed is **unverified** (inference only) | watch for dismissal filing | closed-pending |
| S | ✅ **MSI re-fire + level guard INSTALLED 2026-09-28** (WQ-241, Will-ruled with two amendments) — next reading is graded on the amended letter | next Parcl stamp | ✅ closed |

### T0 · OWED row X (9/28 round, closed)

| X | ✅ **Association→lender follow-ups (Will 9/28) — RUN 9/28 late, all four; CATO's 3 corrections APPLIED (§ Q):** ① Dockside 2023 lender = **South Florida Real Estate LLC** (private SFR affiliate, "over $18M" trade credit, contested; face/draws/collateral/treatment UNKNOWN); 2026 DIP lender UNKNOWN; **9/29 hearing ≠ confirmation** · ② Palm Greens reworded (bank premium finance = separate category, motion only) · ③ Avidia baseline + USCB re-dated, 'condo commercial' ≠ association proxy (§ M) · ④ DBPR/UCC: names, collateral, reserve balances + planned financing — no funded-loan balance/default; join = normalized name 8/9, shared ID 0/9; **DBPR request DRAFTED, re-scoped to schema + 9-entity sample, NOT sent**. ⚠️ 7 Schedules D + 2 DIP docs unread — retrieval could still reveal bank debt (§ Q). Count UNGRADED | ✅ 9/29 read 10/1 (nothing decided; amended plan #222 pending — § R3) · Will on the DBPR draft | ✅ run; round closed |

### T0 · OWED row U (as of 10/1)

| U | Citizens **9/30 month-end** (not posted 10/1; 9/25 headline 254,918 → § R6) — will carry the **9/15 round (10,210)**; read ex-round | **~early Oct** | dated |

### T0 · BOTTOM LINE paragraphs (10/1 + 9/28 + late pass + Next)

**10/1 catch-up: three quiet days, nothing moved a colour.** No Florida property insurer failed, no new condo association filed Chapter 11, no storm is forecast, and no watchlist bank filed a credit event. The two new prints lean the same way as before: **Tampa single-family prices turned slightly negative (−0.73% YoY, July Case-Shiller)** while Miami rose (+3.53%), and **Citizens' count fell ~1,060 beyond its scheduled takeout in September** (preliminary). Will's Fort Lauderdale apartments lead **does not hold for occupancy (94.2% stabilized) but does for rents**, which are softening under a record supply wave. *The 9/28 bottom line follows.*

**Fifteen days dark, and most of what landed cuts AGAINST acute Florida housing distress — but nothing touched the bank bridge in either direction.** Statewide condo prices firmed in August (+2.8%), sellers got more of their asking price, contracts came faster, and Citizens' August drop turns out to be a scheduled takeout, not households fleeing. CREED again found no Florida name in national CMBS distress. **Against that, household stress kept building where it counts for the mechanism: FL bankruptcy filings are up +21% a year and running 1.23× the national rate, widening** — the new instrument makes that the one thing I can now measure that points toward the thesis. The Parcl supply-side read also stayed hot (Tampa series high 7.18), but on a count rule that can't currently re-fire.

**Amendment 3 is on the ballot, rewritten, and my pre-registered read says "leaning FAIL"** — though the reason the rule gave (fiscal language in the new wording) is not visibly what happened, and one September poll sits at 45 yes with a quarter undecided. **The bank-transmission rail is untouched: NOT met, NOT armed. Next test: Q3 prints, late October.**

**Late pass (Will's four follow-ups + CATO review, 9/28 evening):** two documented lenders, both **private** (Dockside's "over $18M" contractor-affiliate note; Green Terrace's Boken mortgage), plus Grande Isle's credit-union repair loan whose UCC filing was terminated 10/2023 (repayment unknown). **No bank repair loan to any of the nine is documented in the evidence reviewed — and seven Schedules D plus two post-petition lenders are unread, so further retrieval could reveal bank debt or tighten the negative; neither proves statewide absence.** Avidia (above) is counterevidence, not a Florida verdict. DBPR/UCC give names, collateral, reserve balances and planned financing, never a funded-loan balance; the draft request is re-scoped and unsent. Bank rail unchanged.

**Next:** ~early Oct Citizens 9/30 month-end (read ex-round; confirm basis vs the 9/25 weekly) · **10/16 FL Realtors September** · **10/21 BKU Q3 (BMO)** + Grande Isle dismissal hearing · **10/27 Dockside fee app** · **10/29 Brightline final DIP** · late Oct other Q3 bank prints + AOUSC 9/30 table · ~Oct–Nov warrantability read · C&W/Yardi Broward Q3 MF · **Nov 3 Amendment 3** (yes-side $18M vs $0.54M) · **Nov 15 falsify grade** · **Dec 11 NFIP**. Next Parcl reading = first single-stamp pull.
### T0 · OQ §A "State:" paragraph + "Reading #8" paragraph (graded 10/8)

**State:** sub-threshold readings 9/2 (3-of-5, stamp 9/3) and 9/13 (4-of-5, stamp 9/13) ⇒ condition MET ⇒ **🟠 since 2026-09-13, leg only.** **Reading #7, 2026-09-28: 4-of-5 > 6.00 (Cape Coral 5.96) — no rule applies; leg stays 🟠.** ⛔ The leg stood down on a count, not because Florida improved (9/13: 3 of 5 rose, Tampa series high). **Reading #7 graded under the amended letter (neither re-fire nor stand-down; Cape Coral 5.96 in the band) → § P.** Full 9/13 resolution text → `STATUS_DETAIL.md` rotated blocks.

**⭐ Reading #8 — stamp `10/8/2026` — GRADED 2026-10-08 11:56 ET (coral-1008):** Tampa **7.17** · Punta Gorda **6.42** · North Port **6.32** · Cape Coral **5.91** · Lakeland **6.12** ⇒ **4-of-5 > 6.00; Cape Coral in the 5.90–6.00 band ⇒ the re-fire reading FAILS (no clock); stand-down N/A (leg already 🟠). No rule applies — leg stays 🟠.** Pull 11:53:09 ET, HTTP 200 ×5, all five `Updated: 10/8/2026`; MSI agrees across `<title>` · og · JSON-LD · `seo.msiValue` (one server object). The first pull 11:52:22 ET was mixed (10/5 · 10/6 · 10/8) = not a reading: Parcl pages are Vercel-cached (`x-vercel-cache: HIT`, `age` up to 52,836 s) and a request regenerates a stale page, so an immediate re-pull returned one stamp (mechanism INFERRED from headers). Evidence → `STATUS_DETAIL.md` § S.

### T0 · Pillar row "CRE (4)" (as of 10/1)

| **CRE (4)** | ⭐ **Broward MF (10/1 check of Will's lead): stabilized occupancy 94.2% (C&W Q2) — rents, not vacancy, are the soft spot: effective −1.5% YoY, Class A −2.2% (lowest since 2021) under a record delivery wave; lease-up stock excluded from every occupancy series** (§ R7). Columbus Center (Coral Gables office) = **closed** 3/2025 receiver sale $76M (§ R2). CREED cycle 3: **Aug special-servicing names NO FL asset**; 110 Tower Ft Lauderdale sold **$89M, −21% vs 2016 — performing sale, not distress**. Feed live but structurally thin — ⛔ do not revert to 🟢 on "the feed landed" | 🟡 |

### T0 · FL BANK EXPOSURE paragraph, head (as of 10/1)

**UNCHANGED since 8/23.** Q2 closed **7-of-7 benign**, sync **0-of-≥2**; SBCF's pre-registered nonaccrual tell **falsified** ($95.0M→$86.5M); REGINALD's 10-Q leading-bucket close **4-of-4 REVERT**. CRE criticized rose on 2024-era rate-shock underwriting with LTVs/payment intact ⇒ **reclassification, not realized loss.** **Zero HOA/condo-association disclosure in any release = the wire is structurally unobservable.** Brightline Ch.11: no FL bank exposure found. **Next re-test Q3, ~late Oct.** Avidia/USCB filing baseline (9/28 late) → `STATUS_DETAIL.md` § M (sentence rotated § T0).

### T0 · Dashboard row "Citizens commercial / condo-assoc" (as of 10/1)

| Citizens commercial / condo-assoc | Commercial **+10.4% capped** eff 7/1/26 (a RATE). ⭐ Counter-datum 10/1 (Trepp, PRIMARY, verified): **FL securitized-MF insurance COST −6.2% median 2025** (2023 +42.1%) — private MF layer eased; **condo master-policy layer still unmeasured** (§ R8) | 🟠 amplifier |

### T0 · Dashboard row "FIGA / insolvency" (as of 10/1)

| FIGA / insolvency | 1% assessment **ends 9/30**; **no new FL insurer failure Aug–Sep** (FIGA/OIR/DFS lists 9/28; re-checked 10/1). ⭐ **10/1: OIR's 2022 affiliate-fee report (published 9/25) — its 'not fair & reasonable' flag did NOT predict the 2021–23 failures; takeout-carrier solvency = parent willingness to recapitalize, unobservable** (§ R9) | 🟡 |

### T0 · Dashboard row "Redfin sellers-vs-buyers" (as of 9/28)

| **Redfin sellers-vs-buyers (Aug, modelled buyers)** | Miami (Miami-Dade) **138% — #2 US but NARROWING** (152% Aug-25); **condo 232% vs single-family 69%** ⇒ condo-led. Orlando **122% (+62pp YoY)** — ⚠️ **NOT corroborated**: actual closings +7.5% (ORRA), Realtor.com pendings +11.5%. All other FL metros narrowing YoY | 🟠 |

### T0 · Dashboard row "Termination / receivership" (as of 9/28)

| Termination / receivership | *Biscayne 21* **SETTLED 8/31/26 (press):** Two Roads paid the holdouts ~$50M (single anonymous source); court sign-off pending as of 8/31. Makes forced terminations **dearer/slower**, not faster. *Biscayne 21* 100%-consent reading stands (FL Sup. Ct. **declined review** 10/14/25 — not a merits affirmance) | 🟡 |

### T0 · Dashboard row "Special assessments" (as of 9/28)

| Special assessments | **$25K–$100K/unit typical, to $400K**; SIRS tail ≤12/31/26, funding-pause ≤12/31/28 · **OPPAGA 26-04 (Jul-26, PRIMARY): 903 repair-permit APPLICATIONS from Phase II inspections (2024–25), estimated values <$1K–$30M; 54 buildings listed unsafe/uninhabitable** — ⚠️ 64–71% of jurisdictions reported; self-reported; estimates not costs | 🔴 |

### T0 · Dashboard row "GSE warrantability" (as of 9/28)

| GSE warrantability | **PRIMARY-TIER.** Full Review live 8/3; binding FL constraint = pass/fail inspection + **>$50K/unit master deductible**. ⭐ **9/28: an HOA in bankruptcy/insolvency/receivership (or VOTING on one) makes the project ineligible (B4-2.1-03, v.08/05/2026) — incl. Waiver of Project Review; only carve-out is High-LTV Refi, whose acquisitions are PAUSED.** First honest read ~Oct–Nov | 🟠 |

### T0 · OWED row L (as of 10/1)

| L | ⭐ **Parcl listings: route FOUND** (`seo.totalCount`/`nCutting`). Open residual: **did the fields exist on 9/13?** If yes, ML-CORAL-079 was a keyed-search error and gets corrected, not deleted | next session (Wayback) | route ✅, record ⚠️ |

## U. 2026-10-15 (Thu) — crash recovery + GATE-CORAL-MSI-01 reading #9 + storm rule S2 / EM-3655 + Redfin September (coral-1015, PROME prome-73 WQ-184 Tier-1 spawn; prior session coral-a5 died ~03:08 ET with the machine) — evidence

### U1. Parcl MSI reading #9 (stamp 10/15/2026) — evidence
| Metro | Pull 1 08:05:00–01 ET (stamp · MSI) | **Pull 2 08:05:33–34 ET = READING #9** | Listings | % cutting |
|---|---|---:|---:|---:|
| Tampa | **10/14** · 7.21 | **7.21** | 26,753 | 51.5% |
| Punta Gorda | 10/15 · 6.43 | **6.43** | 4,152 | 44.8% |
| North Port | 10/15 · 6.35 | **6.35** | 11,926 | 45.7% |
| Cape Coral | 10/15 · 5.91 | **5.91** | 13,379 | 43.5% |
| Lakeland | 10/15 · 6.11 | **6.11** | 8,268 | 46.4% |
- `https://www.parcllabs.com/research/markets/fl/<slug>/metro`, HTTP 200 ×10, curl+UA. MSI read twice per page — `<title>` and `__NEXT_DATA__ seo.msiValue` — identical on all five in both pulls; stamp = `Updated: <!-- -->M/D/YYYY`; % cutting = `seo.nCutting / seo.totalCount`.
- **Pull 1 = mixed stamps (Tampa 10/14) ⇒ NOT a reading** (letter: re-pull later). Tampa pull-1 headers: `x-vercel-cache: STALE`, `age` 98,905 s, `date` Wed 14 Oct 08:36:33 GMT — the stale serve triggered regeneration; pull 2 Tampa `HIT`, `age` 32 s, `date` 15 Oct 12:04:58 GMT, stamp 10/15. Punta Gorda / North Port / Lakeland `date` 15 Oct 03:52:56–57 GMT (= 23:52 ET 10/14, coral-a5's pull minute — INFERRED regenerated by that pull); Cape Coral 15 Oct 01:43:41 GMT (= 21:43 ET 10/14). ⇒ INFERRED: **the stamp is the page's UTC build date** (a page built 21:43 ET 10/14 carries 10/15). Refines § S1's INFERRED note; changes nothing in the letter.
- **No earlier reading carries stamp 10/15:** coral-a5's 23:52/23:53 ET pulls were mixed-stamp (Tampa 10/14) per its ACK relayed in PROME's brief (`AGENTS/CORAL/inbox/processed/2026-10-15_from-PROME_crash-recovery-MSI01-EM3655.md`); no on-disk record of their values. ⇒ pull 2 is the first single-stamp pull on 10/15 and is the reading.
- **Grade (amended letter, WQ-241): 4-of-5 > 6.00; Cape Coral 5.91 in the 5.90–6.00 band ⇒ re-fire reading FAILS (a band metro fails a re-fire reading) ⇒ re-fire clock stays at zero; stand-down N/A (leg 🟠; no metro < 5.90). No rule applies; leg 🟠.** Storm rule: S2 NOT met (§ U2) ⇒ unflagged.
- Context, not grade: Tampa 7.21 = highest on CORAL's reading record (prior 7.18, 9/28 and 10/8 pull 1). Cape Coral 5.91 on readings 9/13 (8/23 letter) · 10/8 · 10/15; 5.96 on 9/28. No qualifying re-fire reading exists ⇒ the earliest conceivable confirmation is ≥10 days after whichever reading first qualifies.

### U2. Storm rule S2 / EM-3655 — applied to reading #9 (letter STATUS OQ §A, `cc14b3ac3`, applied as written)
- **Window:** stamp 10/15 ∈ 10/10→10/23 ⇒ S2 applies. Storm-affected only if Hillsborough · Pinellas · Pasco · Hernando · Charlotte · Sarasota · Manatee · Lee · Polk was under an NHC **Hurricane or Storm Surge Warning** for Isaias, or named in a **FEMA major-disaster declaration** for Isaias, between the prior reading's stamp (10/8) and 10/15.
- **NHC leg — NOT MET (VERIFIED):** advisories 1→13A grepped 10/9 (§ T1); **14, 14A, 15–20 read 10/15 08:06 ET at `nhc.noaa.gov/archive/2026/al09/`**, graded-county + Tampa + Anclote grep = 0 hits in each. Adv 14 (10 PM CDT 10/9): Surge Warning Dauphin Island → Suwannee River; Hurricane Warning MS/AL border → Bay/Gulf line. Adv 14A (1 AM CDT 10/10, post-tropical): Surge Warning Santa Rosa/Okaloosa line → Suwannee River. **Adv 15 (4 AM CDT 10/10): "All Storm Surge and Tropical Storm Warnings have been discontinued."** Adv 16–20 = WPC, inland flood/wind products only; **Adv 20 (11 AM EDT 10/11): "This is the last public advisory."** Southernmost NHC warning at any time = the Suwannee River.
- **FEMA leg — NOT MET (VERIFIED):** OpenFEMA v2 `DisasterDeclarationsSummaries`, query rundate **2026-10-15T12:05:17Z**, `DataSets` lastDataSetRefresh 2026-10-15T11:48:51Z. FL declarations dated ≥ 10/1: **27 rows, all `EM-3655-FL`** — declarationType **EM**, title HURRICANE ISAIAS, declared 10/9, incident begin 10/6, **PA only** (IA/IH/HM false), counties Baker · Bay · Calhoun · Citrus · Columbia · Dixie · Escambia · Franklin · Gadsden · Gilchrist · Gulf · Hamilton · Holmes · Jackson · Jefferson · Lafayette · Leon · Levy · Liberty · Madison · Okaloosa · Santa Rosa · Suwannee · Taylor · Wakulla · Walton · Washington. **Graded-county hits: 0.** Isaias-titled declarations, all states: EM-3655-FL (27) · EM-3656-AL (4) · EM-3657-GA (76); **no DR anywhere.**
- ⚠️ **DR vs EM (travels verbatim): S2's FEMA leg keys on a MAJOR-DISASTER declaration (DR). EM-3655 is an EMERGENCY declaration (EM) — it cannot meet S2 even had it named a graded county, and it names none.** Both conditions fail independently.
- **⇒ S2 NOT MET: reading #9 graded as normal, NO storm flag.** Window stays open to readings stamped ≤ 10/23: an Isaias DR naming a graded county dated between 10/15 and the next reading's stamp flags that reading — re-check OpenFEMA at the 10/22 reading. Agrees with coral-a5's 10/14 23:57 ET read (rundate 2026-10-15T03:53Z, EM-3655 only) — re-verified on a fresh pull, not carried.

### U3. Panhandle (S4 baseline) + context metros — NOT graded instruments (pull 08:06:56 ET)
| Metro | 10/8 (S4 baseline) | 10/15 | Listings 10/8 → 10/15 | % cutting 10/8 → 10/15 |
|---|---:|---:|---:|---:|
| Pensacola | 6.02 | 5.84 | 4,011 → 3,976 | 45.0% → 44.5% |
| Panama City | 6.14 | 6.21 | 3,748 → 3,715 | 48.6% → 49.6% |
| Tallahassee | 5.42 | 5.35 | 1,710 → 1,705 | 41.7% → 42.2% |
Context: Jacksonville 6.51 (stamp 10/14) · Orlando 6.25 (10/14, STALE serve) · Miami 4.88 (10/15).
- ⛔ **Descriptive only.** MSI is a trailing seller-behaviour composite; this pull does not separate a storm effect from seasonal drift or cache vintage, so **no storm effect is asserted in either direction.**

### U4. Redfin September — WALTER SIG-W-20261014-006 (ACTION) + SIG-W-20261012-035 (ACTION) (KB ML-CORAL-111)
**Instruments:** (a) Redfin `buyers_and_sellers.csv.gz` (PRIMARY, S3 `redfin_html_public_dashboards/`, Last-Modified 2026-10-14 11:47Z, SNAPSHOT_DATE 2026-10-07; sellers = MLS active listings, **buyers MODELLED**, SA; metro divisions) — FL extract `sources/redfin/redfin_buyers_sellers_FL_metros_snap2026-10-07.csv` (§ U5). (b) Redfin "September 2026 Full Metro-Level Data" table, `redfin.com/news/pending-home-sales-sink-rates/` (read 10/15 08:0x ET) — **actual** pending / closed sales, YoY; SA/NSA basis not stated on the page = UNKNOWN.

| Metro (Redfin) | Sep-26 gap | Rank /50 | Aug-26 (10/07 vintage) | Sep-25 | YoY | Modelled buyers YoY | Sellers (active) YoY | **Actual pending YoY** | **Actual closed YoY** | Condo / SF gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Miami | **158.9%** | **1** | 134.5% | 121.8% | **+37.1pp** | **−25.0%** | −12.5% | **−2.7%** | **−3.6%** | 273.6 / 83.2 |
| Orlando | 123.0% | 7 | 121.5% | 66.7% | +56.3pp | −20.7% | +6.1% | −5.5% | +3.0% | 220.1 / 102.9 |
| Fort Lauderdale | 117.8% | 9 | 99.6% | 139.0% | −21.2pp | −6.3% | −14.6% | −3.1% | −6.5% | 192.0 / 56.6 |
| Tampa | 103.7% | 13 | 82.2% | 87.7% | +16.0pp | −3.6% | +4.6% | −5.3% | −1.1% | 189.2 / 82.8 |
| Jacksonville | 80.2% | 17 | 67.6% | 98.8% | −18.6pp | −5.0% | −13.8% | −10.2% | −6.2% | 154.5 / 70.6 |
| West Palm Beach | 67.8% | 20 | 64.9% | 116.5% | −48.7pp | +11.9% | −13.3% | −2.2% | −3.4% | 108.8 / 40.6 |
| National | 62.6% | — | 56.9% | 43.8% | +18.9pp | −10.1% | +1.7% | (HOMER's) | | 123.0 / 53.7 |
*Gap = sellers ÷ buyers − 1, all residential, SA. 41 of 50 metros are buyer's markets (>10%). National 928,892 buyers / 1,510,784 sellers. WALTER's kernel figures (62.6%, Miami 158.9%, Nashville 152.3%, Houston 134.6%, 41 of 50) reproduce at (a).*
1. **Miami flips from narrowing to widening:** Aug −18.9pp YoY (10/07 vintage; −13.5pp in the 9/03 vintage, § J) → Sep **+37.1pp, #1 of 50** (was #2). Still condo-led (273.6% vs 83.2%).
2. **⭐ Discriminator = unit volume (inference audit, CLAUDE.md 13a).** The widening rides **modelled buyers −25.0%** while Redfin's own **actual pending sales −2.7%** and **closings −3.6%**, with active listings **−12.5%**. Rival readings: (i) a genuine Miami demand break — would show in actual pendings at scale; it does not; (ii) a swing in the model's search-time component — consistent. **⇒ direction holds (fewer deals; a buyer's market), magnitude NOT corroborated** — Orlando's August pattern. **Refuter:** MIAMI REALTORS September closed/pending sales (Miami-Dade, own compiler basis, never mixed) falling at anything like −25% would corroborate it. ⚠️ Perimeter: both Redfin tables label "Miami, FL" — INFERRED the same Miami-Dade division (same publisher). Isaias (10/9) is outside September's data.
3. **Orlando** +56.3pp YoY, modelled buyers −20.7% vs actual pendings −5.5% / closings **+3.0%** — still NOT corroborated (second month; § J).
4. **Statewide pattern changed:** Aug (9/03 vintage) "every FL metro except Orlando narrowed YoY" → Sep **Miami · Tampa · Orlando widened; Fort Lauderdale · West Palm Beach · Jacksonville narrowed.** All six remain buyer's markets; condo gap > SF gap in all six.
5. **Tampa:** the Aug divergence logged for the MSI gate (§ J item 4: MSI up, Redfin gap narrowing) turns in Sep — Redfin Tampa gap widened +16.0pp (active listings +4.6%, modelled buyers −3.6%, actual pendings −5.3%), same direction as MSI 7.21. Descriptive; the MSI gate does not read Redfin.
6. **Vintage (kept, never restacked):** Aug revised between vintages — Miami 138.3% (9/03) → 134.5% (10/07); Fort Lauderdale all-residential now published (99.6%) where the 9/03 file said "insufficient data". National Aug = 56.9% in the 10/07 vintage (WALTER: an earlier publication said 58%; CORAL never carried a national August figure). § J's 9/03-vintage figures stay as the record of that read.
7. **SIG-035 FL listings-column conflict — does NOT reproduce at the primary (10/15 08:0x ET).** Table header order: Median sale price · YoY · Pending YoY · Home sales YoY · **Active listings YoY** · New listings YoY · fell-through share. FL rows: Fort Lauderdale active **−14.6%** / new +3.3% · Jacksonville **−13.8%** / −1.9% · West Palm Beach **−13.3%** / −3.4% · Miami −12.5% / +1.1% · Tampa +4.6% / −1.9% · Orlando +6.1% / +4.6%. Prose ("Active listings … fell the most in three Florida metros: Fort Lauderdale (−14.6%), Jacksonville (−13.8%) and West Palm Beach (−13.3%)") agrees with the table. And instrument (a)'s SELLERS (active listings) YoY = −14.6 / −13.8 / −13.3 / −12.5 / +4.6 / +6.1 — all six FL metros to the tenth. **⇒ −14.6 / −13.8 / −13.3 are ACTIVE listings.** WALTER's "active = +3.3 / −1.9 / −5.4": the first two are the NEW-listings cells; −5.4 appears in no FL row. UNKNOWN whether the page changed after 10/12 or the 10/12 read shifted a column (the Orlando row has an empty last cell). ⚠️ (a) and (b) share a publisher and MLS feed — this settles the LABEL, not the level independently. Correction packet → WALTER.
8. **Parcl "days between price cuts" (SIG-035):** definition recorded — trailing-30-day AVERAGE days between price cuts, minimum 20 listings, national 32 days (WALTER's read of Parcl's 10/12 chart); **not** days to first cut. CORAL carries no figure from it; no watch commissioned. SHED / NY Fed items: CARL/HOMER domain, info-only here.

### U5. Crash residue + inbox drain (coral-1015)
- **Residue `sources/redfin/redfin_buyers_sellers_FL_metros_snap2026-10-07.csv`** (written 00:00:08 ET 10/15 by coral-a5, untracked; 924 rows, 23 fields): **VERIFIED COMPLETE, committed unchanged.** Re-downloaded the primary (HTTP 200 08:07 ET; S3 Last-Modified 2026-10-14 11:47:23Z; ETag `d4e790419886cf174362ff647c2687be`; 29,001 data rows, all SNAPSHOT_DATE 2026-10-07). The residue is exactly the source rows with PERIOD_BEGIN ≥ 2024-01-01 and (REGION_TYPE National or METRO_STATE FL): 924/924 keys, 0 missing either way, 0 value differences, 0 malformed rows.
- **Three write-backs coral-a5 recorded as done never reached disk.** Its committed board_log rows (`0e31ff152`, 23:57 ET 10/14) say "EM-3655 read CLOSED in STATUS OQ A", "STATUS RECONCILE line: both exceptions dropped" and "Cited in NEXUS_BRIEF waits" — STATUS and NEXUS_BRIEF had no diff at 08:03 ET 10/15. Completed this session: OQ §A storm paragraph (§ U2); RECONCILE line — MARCO's adoption VERIFIED at `AGENTS/MARCO/STATUS.md` Florida Triple Exposure line ("TAKEOUT-DRIVEN … reconciled 10/10 to CORAL"; "condo 7.7mo / SF 4.3mo (Aug)"); NEXUS_BRIEF wait row (MARCO's FL–Canada seats −17.67%, BTS T-100, cited as MARCO's).
- **Inbox 3/3:** WALTER SIG-W-20261012-035 (acted) · SIG-W-20261014-006 (acted) · PROME crash brief (acted) → `processed/`, `consume:CORAL`; board_log rows.
- Side note for MARCO's owner (not CORAL's file): `AGENTS/MARCO/STATUS.md` Florida Triple Exposure line still says "Cat 3 landfall forecast" — landfall was Cat 2 (AEOLUS KB-AEO-189). Flagged to PROME, not edited.

## U0. STATUS hot-surface blocks — ROTATED 2026-10-15 (coral-1015; replaced in STATUS by the 10/15 reading). Verbatim, unedited; receipts via `python3 PROME/tools/measure.py` on this file. State disagreement ⇒ STATUS wins.

### U0 · Header `Last Updated` line (as of 10/9 21:58 ET)

**Last Updated:** 2026-10-09 21:58 ET (Fri, coral-1009pm, PROME spawn on DOCKET L638 — **Isaias post-landfall wake**): landfall near Destin 8:30 PM CDT, 105 mph (NHC TCU; Cat 2 = AEOLUS KB-AEO-189). **No colour moves**; storm rule S2 applied — no graded-metro county warned; bank rail untouched; inbox 26/26 → `STATUS_DETAIL.md` § T (T0 = blocks rotated tonight, verbatim). Prior: 10/8 11:56 ET (coral-1008, PARTIAL → § S) · 10/1 → § R.

### U0 · Dashboard row "MSI supply-side leg" (as of 10/9)

| **🟠 MSI supply-side leg** | **4-of-5 > 6.00 (9/28)**; Cape Coral 5.96 alone under; Tampa 7.18 series high. **10/1 pull ×2 = NOT a reading (mixed 9/30 + 10/1 stamps)**; values unchanged in substance (Cape Coral 5.94, Tampa 7.17) → § R1. Stood down 9/13; **no re-fire rule exists** (OQ S) | 🟠 |

### U0 · Dashboard row "Redfin sellers-vs-buyers" (as of 10/9)

| **Redfin sellers-vs-buyers (Aug, modelled buyers)** | Miami **138%, #2 US but NARROWING**, **condo-led** (condo 232% vs SF 69%); Orlando +62pp **not corroborated** by actual sales. Full row → § T0 / § J | 🟠 |

### U0 · OQ §A "State:" paragraph (as of 10/9)

**State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). Reading #7 (9/28: 4-of-5, Cape Coral 5.96) and **reading #8 (stamp 10/8: Tampa 7.17 · Punta Gorda 6.42 · North Port 6.32 · Cape Coral 5.91 · Lakeland 6.12 ⇒ 4-of-5 > 6.00, Cape Coral in the band ⇒ re-fire reading fails; stand-down N/A)** — no rule applies. Full paragraphs rotated verbatim → `STATUS_DETAIL.md` § T0; pull evidence § S1.

### U0 · OQ §A storm-rule paragraph (applied at landfall, 10/9)

**🌀 Storm rule APPLIED at landfall (10/9):** S2 — **none of the nine graded-metro counties was under any NHC warning or watch at any advisory 1→13A**. ⚠️ NWS TBW's "limited" surge-impact line for coastal Citrus→Hillsborough is not a warning. FEMA: no Isaias declaration in OpenFEMA (refresh 10/9 13:10Z) = known-unknown. ⇒ readings stamped 10/10–10/23 grade normal, **unflagged unless a later FEMA DR names a graded county** — check OpenFEMA at each reading. No Parcl pull tonight (none due). → § T1–T2.

### U0 · OWED row Z (as of 10/9)

| Z | 🌀 **Isaias observables:** OIR claims data call · **FEMA DR county list (S2 leg, to 10/23)** · Citizens claims/PIF · modeler estimates (AEOLUS C4) · NFIP claims across **12/11** · SFBS 10/19 / HWC 10/20 storm commentary (descriptive, not rail) | 10/10 → ~late Nov | NOT-YET-PUBLISHED |

### U0 · RECONCILE WITH MARCO line (as of 10/9)

**All ✅ ONE number except:** Citizens Aug **mechanism** (same level, different reading — CORAL takeout-driven vs MARCO "depopulation resumed"; packet sent) · condo/SF months supply **7.7 / 4.3 (Aug)** vs MARCO 7.8 / 4.5 (Jul) — ⏳ vintage update sent, awaiting MARCO.

### U0 · BOTTOM LINE paragraphs (10/9 + What would change + Next)

**10/9: Isaias hit the Panhandle as a Category 2 (105 mph near Destin), outside the condo metros — nothing moves a colour, but four things are now measured.** (1) No Parcl-metro county was ever warned, so the next MSI readings grade normally unless FEMA later names one. (2) **Citizens holds $3.6B of insured value in the 11 warning counties (9,578 policies, 8/31), down 40% since January,** and keeps the first ~$0.84B of a storm from a $5.5B surplus before reinsurance (researcher-read board chart) — on that arithmetic, no assessment path (inference, not a loss estimate). (3) **Sally's Florida figure is verified at the regulator's archive — $577M / 72,000 claims, but at 40 days after nearly doubling in a month;** Ivan 2004 ran to 210,900 claims / $4.8B. (4) The corridor's condo towers are insured mostly outside Citizens and outside the regulator's data, and Panhandle deposits sit with Gulf Coast regionals, not the watchlist — **the condo-insurance channel is not yet visible and the bank rail is untouched.**

**What would change the read:** a FEMA declaration naming a Tampa Bay / SW-FL county (flags the next MSI reading) · OIR's Isaias data call · a Citizens loss nearing its ~$0.84B retention.

**Next (dates → `CALENDAR.md`):** Citizens 9/30 month-end ~mid-Oct · **10/15 MSI-01 review_by** · **10/16 FL Realtors Sept** · **10/21 BKU Q3** · late-Oct Q3 prints · **Nov 3** Amendment 3 · **Nov 15** falsify grade · **Dec 11** NFIP. *Earlier bottom lines (10/1, 9/28) rotated verbatim → § T0.*

## V. 2026-10-21 (Wed) — GATE-CORAL-MSI-01 reading #10 + instrument discontinuity + S2 close + FL Realtors September + DOCKET L227 + inbox 6/6 (coral-1021, PROME prome-56 Tier-1 catch-up wave 1) — evidence

### V1. Parcl MSI reading #10 (data date 2026-10-20) — evidence, and the instrument discontinuity
**Route change (VERIFIED 22:06 ET 10/21, curl + browser UA):** `https://www.parcllabs.com/research/markets/fl/{tampa,punta-gorda,north-port,cape-coral,lakeland}/metro` → **HTTP 307** to `/research/motivated-sellers/map?market=<parcl_id>&market_type=metro&…` (Tampa 2900417 · Punta Gorda 2900279 · North Port 2900192 · Cape Coral 2899822 · Lakeland 2900041). `/_next/data/<buildId>/research/markets/fl/tampa/metro.json` returns `__N_REDIRECT` 307 (server-side redirect, not a client quirk). On 10/15 the same URLs returned HTTP 200 with `Updated: M/D/YYYY` (§ U1) ⇒ the change happened between 10/15 08:05 ET and 10/21 22:06 ET.
**The map page has no data stamp.** Its SSR payload carries only national/top/bottom lists; market values load client-side. Its "Updated" label is rendered from `new Date().toLocaleDateString(...)` (JS chunk `912-794e67a4d540c0da.js`) — the VIEWER's clock date, not a data date. ⛔ A pull of five map pages would always show five identical "Updated <today>" labels; using it as the letter's stamp would certify any vintage.
**Data route used:** `GET https://api-app-service.parcllabs.com/v1/msi/metrics/session` (public, unauthenticated; HTTP 200) → signed CloudFront URLs. Metrics tile `…/tiles/msi-metrics/20261021T091132Z/free/all/msa.json` (`built_at` 2026-10-21T09:11:32Z; S3 Last-Modified 2026-10-21 09:14:28 GMT; 927 metros, one file) and per-metro bundles `…/tiles/msi-bundles/20261021T091433Z/free/<parcl_id>.json`. Summary MSI in the tile == the bundle's daily series (`motivated-sellers/series`, cadence daily) point dated **2026-10-20** for all five ⇒ data date 10/20. Tile rows also carry `as_of_week` 2026-10-12 and `context_as_of` 2026-10-20. ⚠️ A separate WEEKLY series exists with different values (Cape Coral 5.43 for week 10/12) — a different instrument; never mixed with the daily/summary value.

| Metro | **Reading #10 MSI (data 10/20)** | Listings | % cutting | Reading #9 (page stamp 10/15) | Current series at 10/14 · 10/15 |
|---|---:|---:|---:|---:|---|
| Tampa | **7.22** | 26,518 | 51.6% | 7.21 | 7.27 · 7.23 |
| Punta Gorda | **6.31** | 4,182 | 43.9% | 6.43 | 6.47 · 6.40 |
| North Port | **6.35** | 11,832 | 45.3% | 6.35 | 6.40 · 6.34 |
| Cape Coral | **5.88** | 13,382 | 43.1% | 5.91 | 6.02 · 5.96 |
| Lakeland | **6.16** | 8,210 | 46.9% | 6.11 | 6.19 · 6.16 |
- **Grade (amended letter, WQ-241), on the substituted identity (one build, data date 10/20): 4-of-5 > 6.00; Cape Coral 5.88 < 6.00 ⇒ re-fire reading FAILS ⇒ clock stays at zero; stand-down N/A (leg 🟠). No rule applies; leg 🟠.** Consequence-invariant: Cape Coral is below 6.00 on 10/15 → 10/20 in the current series, so any data date in that range fails the re-fire too.
- **Discontinuity — the current series reproduces none of CORAL's recorded readings** (recorded page value → current-series value on the same date): 9/28 Tampa 7.18 → 7.24 · PG 6.51 → 6.52 · NP 6.34 → 6.41 · CC **5.96 → 6.10** · Lak 6.13 → 6.22; 10/8 Tampa 7.17 → 7.25 · PG 6.42 → 6.48 · NP 6.32 → 6.40 · CC **5.91 → 6.03** · Lak 6.12 → 6.18. Listing counts differ too (Cape Coral 10/8 13,086 / 44.1% cutting recorded vs 13,147 / 44.7% now). On the current series **all five > 6.00 on all 75 days 8/1 → 10/14**; the first day any metro is ≤ 6.00 is 10/15 (Cape Coral 5.96); Cape Coral < 5.90 on 10/19 (5.87) and 10/20 (5.88). Readings that stood the leg down — stamp 9/3 (3-of-5) and 9/13 (4-of-5) — read 5-of-5 on the current series (9/3: 7.24/6.69/6.49/6.28/6.15; 9/13: 7.25/6.64/6.43/6.14/6.14).
- **Inference audit (CLAUDE.md 13a):** rival A = Parcl revised history (method re-run / backfill); rival B = the retired page displayed a different computation than the series now published. Both predict exactly this mismatch ⇒ **UNKNOWN which; the claim made is only that the old readings and the current series are not one instrument.** Refuter for "re-run": a Wayback copy of a metro page whose value equals the current series on its date (not checked tonight).
- **Not self-applied:** the letter grades readings as published (9/13 graded on the 8/23 letter, on the values then published). Whether a later vintage reopens it, which series governs, and what the reading identity is now are Will's (STATUS OQ §A2, OWED AA).
- Extract (all five, daily 8/1 → 10/20, + tile summary rows): `sources/parcl/parcl_msi_daily_5metros_build20261021T091433Z.csv`.

### V2. Storm rule S2 — applied to reading #10 (last reading in the window)
- **FEMA leg — NOT MET (VERIFIED):** OpenFEMA v2 `DisasterDeclarationsSummaries`, rundate **2026-10-22T02:09:14Z**, dataset refresh 2026-10-22T02:05:20Z. FL declarations dated ≥ 10/1: 27 rows, all `EM-3655-FL` (EM, HURRICANE ISAIAS, declared 10/9); graded-county hits **0**. Isaias-titled, all states: EM-3655-FL · EM-3656-AL · EM-3657-GA — **no DR**. (Other October DRs: OH, WV, HI ×2, OK, UT, NH, WI, GU, NM — none Isaias, none FL.)
- **NHC leg — NOT MET:** unchanged since § U2 (all warnings discontinued Adv 15, 10/10; last advisory #20, 10/11; no graded county at any advisory).
- ⇒ **reading #10 unflagged. S2's window (readings stamped ≤ 10/23) closes with this reading; no Isaias-flagged reading exists.**

### V3. FL Realtors September 2026 (PRIMARY: monthly summaries `September-2026-Fla-condo-summary.pdf` / `-single-family-summary.pdf`, released Fri 10/16; next release Mon 11/16)
**Condo/TH, Sep-26 vs Sep-25:** closed **7,179 vs 7,187 (−0.1%)** · cash **3,765 vs 3,583 (+5.1%)**, share **52.4% vs 49.9%** · median **$293,500 vs $299,000 (−1.8%)** · average **$470,475 vs $433,247 (+8.6%)** · $ vol $3.4B vs $3.1B (+8.5%) · **pct of orig. list 93.3% vs 92.1%** · **time to contract 65d vs 77d** · to sale 104d vs 115d · new pendings 7,073 (−3.5%) · new listings 12,170 (+3.6%) · pending inventory 10,146 (+2.3%) · active 60,367 (−9.0%) · **months supply 7.7 (9.1)**. Distressed: REO closed 41 vs 66 · short sales 19 vs 12.
**SF, Sep-26 vs Sep-25:** closed **20,537 vs 21,271 (−3.5%)** · cash 5,743 vs 5,903 (−2.7%), share 28.0% vs 27.8% · median **$415,000 (+1.2%)** · avg $644,682 (+10.8%) · orig-list 95.7% vs 94.7% · TTC 47d vs 53d · new pendings 19,809 (−7.6%) · active 95,799 (−9.8%) · **months supply 4.4 (5.1)**. REO 252 vs 167 · short sales 103 vs 36.
**3Q (press release, PR Newswire 10/16):** SF sales 65,904 (+0.2%), median $420,000 (+2.4%); condo sales 22,664 (+3.1%), median $295,000 (0.0%); supply 4.4 / 7.7 mo. (Release text prints the condo median as "$293,5000" — typo; the PDF reads $293,500.)
**Four legs (CLAUDE.md 13a.4), condo:** level −1.8% (median) but average +8.6% ⇒ composition (right tail), not a price cut · volume −0.1% · realization FIRMER (93.3 vs 92.1) · velocity FASTER (65 vs 77d) ⇒ **no "clearing by cutting" reading; the market is absorbing at held prices.** Mix-statistic caveat stands (OQ K: no constant-quality FL condo index).
**Financed split (DOCKET L227 leg (a), instrument named § V5):** condo financed = 7,179 − 3,765 = **3,414 vs 3,604 (−5.3%)**; SF financed = 20,537 − 5,743 = **14,794 vs 15,368 (−3.7%)**. Aug (same basis, § Q-era rows): condo cash share 51.0% vs 49.8%, SF 26.9% vs 27.1%.

### V4. Inbox drain 6/6 + 1 late arrival (1 top-level packet + `.gitkeep`; 4 WALTER at boot, SIG-W-20261021-028 arrived mid-session) + corrections receipt
- **HOMER 10/19 Miami-Dade Sept refresh (acted):** figures re-read at the MIAMI REALTORS primary 10/21 via WebFetch (curl 403): condo 12.3 mo; median $417,090 vs $420,000 (−0.69%); inventory 11,706 vs 12,620 (−7.24%); sales 909 vs 904 (+1%); contract 67d vs 75d (issuer's "up from 75" wording is wrong; 67 < 75 = faster); cash 49.4% condo / 26.2% SF. All match HOMER. Statewide Sept refreshed at the FL Realtors PDF (§ V3), not the press release alone. Aug 12.1 kept as published; no MoM inference.
- **SIG-W-20261015-006 (acted, no change):** the correction cites CORAL's own 10/15 record (§ U4 item 7, KB ML-CORAL-111); nothing to change. COR-20261015-06 receipted NO-OP (`registry/corrections_receipts.tsv`).
- **SIG-W-20261018-007 The Galleon (noted, PRESS-TIER):** one search 10/21 found only the secondary (The Cool Down, citing CBS News Miami: repair $1.6M → ~$36M, assessments $135K–$320K per owner, 5 years in); CBS original not located; condoblackbook lists 18 stories / 1967 / 214 units. Inside the dashboard's existing $25K–$400K range ⇒ no STATUS figure changes; KB row at press tier.
- **SIG-W-20261019-003 HY 331 (info-only):** LIQUID's rung; no FL figure.
- **SIG-W-20261019-009 HOMER nine-read (acted):** CORAL's action = integrate HOMER's Miami refresh at its own denominator/vintage — done (above); Trepp/Zillow/HUD/MND/loanDepot items are HOMER's, no CORAL figure.
- **SIG-W-20261021-028 FEMA reserves posture (acted, PRESS-TIER; arrived mid-session, drained same pass):** Politico 10/20 exclusive relayed via Will bookmark; article and policy letter NOT located on one search (only earlier-2026 coverage: Disaster Relief Fund $4.6B late Feb). Isaias's EM-only outcome (EM-3655, PA-only, no DR anywhere) is consistent with the posture but non-discriminating — the rival (damage below DR thresholds) predicts the same. If written policy appears: pillar 9 (state budget) + pillar 5 (Citizens/FHCF claims-paying) + muni credit. No shared AEOLUS figure; KB ML-CORAL-117.
- **Q3 FL-bank releases (descriptive; rail is REGINALD's):** BKU 8-K acc 0001504008-26-000088 (accepted 2026-10-21T10:46Z), SSB 8-K acc 0001193125-26-427824 (20:07Z). Text grep of both EX-99.1: condo 0 · association 0 · homeowner 0 · hurricane 0 · Isaias 0 ⇒ consistent with "the association wire is structurally unobservable in releases".

### V5. DOCKET L227 — CORAL's dated paragraph (2026-10-21 22:1x ET)
**(a) GSE financing channel — instrument:** statewide **condo financed closed sales (closed − cash) YoY vs single-family financed YoY**, FL Realtors monthly summaries — UNITS, never share (a high-end cash surge raises condo cash SHARE with no financed unit lost; Sept's avg +8.6% vs median −1.8% says that rival is live). Rationale: Full Review applies to applications dated ≥ 8/3; closings run 30–90+ days ⇒ **September (released 10/16) is the first PARTIAL month; October (release Mon 11/16) is the first FULL month; November (~mid-Dec) the first confirming month.** First partial read: condo financed −5.3% vs SF −3.7% (1.6pp gap) — suggestive, ungraded; rates hit both. Refuter: condo financed units falling no faster than SF financed in Oct and Nov. Corroborators beyond FL Realtors: MIAMI REALTORS condo cash share (Sept 49.4%) on its own basis; the REGINALD frame's FL-resi sub-read. **No threshold is set here** — a pre-registered rule for this leg would be a new gate letter (Will-gated; offered in the PROME memo).
**(b) Bank-rail Q3 re-test — prints to tag:** REGINALD's frozen frame already covers the four names and already produces the FL-resi sub-read handoff (SBCF resi nonaccrual, BKU/AMTB resi) ⇒ **no packet needed.** Prints: BKU ✅ 10/21 BMO · SSB ✅ 10/21 AMC (also REG-27's first observation) · AMTB ~10/22 AMC · SBCF ~10/27 AMC; the BKU/SBCF primaries arrive in the 10-Qs (~early Nov). CORAL itself greps the four 10-Qs for condominium/association disclosure when filed (CORAL's pillar 6). ⚠️ The spawn brief's "EGBN 10/21 · VLY ~10/22 · FLG 10/23" list is not this frame: EGBN (Eagle Bancorp, Bethesda MD) and FLG (Flagstar, NY) are not FL-exposed names on any CORAL or REGINALD FL surface; VLY is on CORAL's watchlist (FL franchise) but outside the frozen frame — read descriptively when it prints.
**Shared FL figure reconciled with MARCO:** months supply Sept condo 7.7 / SF 4.4 (MARCO carries the Aug pair 7.7 / 4.3, correctly dated) ⇒ no divergence; refresh packet sent.

## V0. STATUS hot-surface blocks — ROTATED 2026-10-21 (coral-1021; replaced in STATUS by reading #10, FL Realtors Sept, Q3 prints). Verbatim, unedited. State disagreement ⇒ STATUS wins.

### V0 · Header `Last Updated` line (as of 10/15 08:14 ET)
**Last Updated:** 2026-10-15 08:14 ET (Thu, coral-1015, PROME prome-73 WQ-184 spawn — **crash recovery + GATE-CORAL-MSI-01 review_by**): reading #9 (stamp 10/15) **4-of-5 > 6.00, Cape Coral 5.91 in the band ⇒ no rule applies, leg 🟠**; storm rule S2 **NOT met** (EM-3655 is an EM, not a DR, and names no graded county) ⇒ unflagged; Redfin Sep: Miami #1 of 50 on modelled buyers, not corroborated by actual pendings; bank rail untouched; inbox 3/3 → `STATUS_DETAIL.md` § U (U0 = blocks rotated today, verbatim). Prior: 10/9 21:58 ET (coral-1009pm → § T) · 10/8 → § S.

### V0 · Dashboard row "MSI supply-side leg" (as of 10/15)
| **🟠 MSI supply-side leg** | **Reading #9 (stamp 10/15): 4-of-5 > 6.00** — Tampa **7.21** (high on CORAL's readings) · Punta Gorda 6.43 · North Port 6.35 · Lakeland 6.11; **Cape Coral 5.91 in the 5.90–6.00 band** (3rd reading at 5.91) ⇒ re-fire reading fails, clock at zero. Storm-unflagged (S2 not met). Stood down 9/13; letter → OQ §A; evidence § U1 | 🟠 |

### V0 · Dashboard row "Condo/TH median" (as of Aug)
| Condo/TH median (**mix**) | **$298K, +2.8% YoY (Aug)**; avg +1.8%; sales **−1.8%** | 🟡 |

### V0 · Dashboard row "Condo realization / velocity" (as of Aug)
| Condo realization / velocity | orig-list **93.3% vs 91.8%**; contract **69d vs 72d** (Aug) — both FIRMER | 🟡 |

### V0 · Dashboard row "SF median" (as of Aug)
| SF median (**mix**) | **$415K, +1.2% YoY (Aug)**; 4.3 mo; new pendings **−2.8%** (12-mo run ended) | 🟡 |

### V0 · Dashboard row "Condo inventory (statewide)" (as of Aug)
| Condo inventory (statewide) | **7.7 mo (Aug)** — 7th straight decline; ⚠️ trailing-12 sales denominator | 🟡 |

### V0 · Dashboard row "Condo inventory (metro)" (as of Aug)
| Condo inventory (metro) | Miami-Dade **12.1 mo** · Broward **9.9** · Palm Beach **6.7** (Aug, MIAMI REALTORS) — ⚠️ PB's prior 8.2 (Apr) basis unverified, no trend asserted | 🟠 |

### V0 · Dashboard row "Redfin sellers-vs-buyers" (as of 10/15)
| **Redfin sellers-vs-buyers (Sep, modelled buyers; snapshot 10/07)** | Miami **158.9%, #1 of 50, WIDENING +37.1pp YoY** (Aug was narrowing), condo-led (condo 274% vs SF 83%). ⚠️ Rides **modelled buyers −25.0%** while Redfin's **actual pendings −2.7% / closings −3.6%** ⇒ magnitude NOT corroborated (Orlando +56pp, 2nd month uncorroborated). Miami · Tampa · Orlando widened; FTL · WPB · Jax narrowed; all six buyer's markets → § U4 | 🟠 |

### V0 · Pillar row "FL banks (6)" (as of 10/1 prices)
| **FL banks (6)** | Rail **NOT met, NOT armed**; Q2 7-of-7 benign. Live 10/1 13:34: SSB $100.06 · SBCF $31.95 · BKU $42.23 · VLY $12.56 · USCB $21.94 · KRE $69.44 (⛔ re-pull before citing). VLY 8-K 9/28: buying Bluevine $340M (M&A, not credit). **BKU Q3 10/21 BMO** | 🟡 |

### V0 · OQ §A "State:" paragraph (as of 10/15)
**State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). **Reading #9 (stamp 10/15, pull 08:05:33 ET): Tampa 7.21 · Punta Gorda 6.43 · North Port 6.35 · Cape Coral 5.91 · Lakeland 6.11 ⇒ 4-of-5 > 6.00, Cape Coral in the band ⇒ re-fire reading fails (clock at zero); stand-down N/A — no rule applies.** Same shape as #7 (9/28) and #8 (10/8). Pull 1 (08:05:00) mixed-stamp (Tampa 10/14) = not a reading. **Next reading by 2026-10-22 (review_by).** Earlier paragraphs rotated verbatim → `STATUS_DETAIL.md` § U0 / § T0; pull evidence § U1.

### V0 · OQ §A storm-rule S2 paragraph (applied to reading #9, 10/15)
**🌀 Storm rule S2 — applied to reading #9 (10/15): NOT MET ⇒ graded normal, unflagged.** NHC: no graded county under any warning or watch at any advisory; all NHC warnings discontinued at Adv 15 (10/10), last advisory #20 (10/11). **FEMA (OpenFEMA rundate 2026-10-15T12:05Z): Florida = `EM-3655` only — an EMERGENCY declaration (EM), NOT a major-disaster declaration (DR); public assistance only; 27 Panhandle/Big Bend counties, none of the nine graded.** S2 keys on a DR ⇒ EM-3655 cannot meet it even had it named one. No Isaias DR in any state (EM-3656 AL, EM-3657 GA). **Window open to readings stamped ≤ 10/23 ⇒ re-check OpenFEMA for a DR at the 10/22 reading.** → § U2 (landfall application 10/9 → § T2; prior paragraph → § U0).

### V0 · OWED row B (as of 10/15)
| B | Miami discriminator — needs a **submarket concession cut**; coordinate HOMER. ⭐ A **sales-count series belongs beside it** as the unit-volume leg — **MIAMI REALTORS basis only**, never mixed across compilers (Aug: 1,769 −1.1%) | open | QUESTION, not a finding |

### V0 · OWED row D (as of 10/15)
| D | Warrantability spread — earliest honest read; + count FL associations with >$50K/unit master deductible | **~Oct–Nov** | not yet measurable |

### V0 · OWED row N (as of 10/15)
| N | Bank rail re-test | **Q3, ~late Oct** | NOT met, NOT armed |

### V0 · OWED row Q (as of 10/15)
| Q | FL Realtors **September** — four legs; watch whether condo sales stay negative YoY | **2026-10-16** | dated |

### V0 · OWED row Z (as of 10/15)
| Z | 🌀 **Isaias observables:** OIR claims data call · **FEMA: EM-3655 only, no DR (OpenFEMA 10/15 12:05Z); DR check at the 10/22 reading (S2 to 10/23)** · Citizens claims/PIF · modeler estimates (AEOLUS C4) · NFIP claims across **12/11** · SFBS 10/19 / HWC 10/20 storm commentary (descriptive, not rail) | 10/10 → ~late Nov | NOT-YET-PUBLISHED |

### V0 · RECONCILE WITH MARCO line (as of 10/15)
**All ✅ ONE number** — both 9/28 exceptions closed 10/10 by MARCO adopting CORAL's readings (Citizens Aug takeout-driven; months supply 7.7 / 4.3, Aug), VERIFIED 10/15 at `AGENTS/MARCO/STATUS.md` (Florida Triple Exposure line). MARCO's FL–Canada air seats (winter 25-26 −17.67%, BTS T-100) are MARCO's; CORAL carries no seat figure.

### V0 · BOTTOM LINE paragraph (10/15)
**10/15: the weekly Florida seller-distress reading kept its shape — four of the five Gulf-coast metros above the line, Cape Coral stuck just under it at 5.91 for the third time — so nothing re-fires and the leg stays 🟠.** Isaias produced only an emergency declaration (EM-3655: Panhandle and Big Bend, public assistance only), not a major-disaster declaration and not in any graded county, so the reading carries no storm flag. Redfin's September buyer/seller gap put Miami #1 of 50 US metros, but the jump rides Redfin's modelled buyer count (−25% YoY) while its actual pending sales fell only 2.7% — read as a model swing, not yet a demand break. **Bank rail untouched; Isaias's insurance channel is still unmeasured (OIR data call, Citizens claims).** The 10/9 landfall paragraph is rotated verbatim → § U0.

### V0 · BOTTOM LINE "What would change the read" (10/15)
**What would change the read:** an Isaias major-disaster declaration naming a Tampa Bay / SW-FL county before 10/23 (flags the next MSI reading) · Cape Coral above 6.00 with the other four held (starts a re-fire clock) · MIAMI REALTORS September sales falling anywhere near the modelled −25% (would corroborate Miami) · OIR's Isaias data call · a Citizens loss nearing its ~$0.84B retention.

### V0 · BOTTOM LINE "Next" (10/15)
**Next (dates → `CALENDAR.md`):** Citizens 9/30 month-end ~mid-Oct · **10/22 MSI-01 review_by** · **10/16 FL Realtors Sept** · **10/21 BKU Q3** · late-Oct Q3 prints · **Nov 3** Amendment 3 · **Nov 15** falsify grade · **Dec 11** NFIP. *Earlier bottom lines (10/1, 9/28) rotated verbatim → § T0.*

### V0 · OQ §A Isaias storm-rule block S1–S4 (pre-registered 10/8; rotated 10/21 when the S2 window closed)
> ### 🌀 GATE-CORAL-MSI-01 — ISAIAS STORM RULE (CORAL, pre-registered 2026-10-08 11:56 ET, BEFORE any post-landfall reading exists; changes no level, operator, instrument or consequence of the amended letter)
> **S1.** A reading stamped **≤ 2026-10-09** is graded as normal — landfall is forecast late Fri 10/9–early Sat 10/10 (NHC Adv #8, 10/8 15Z), so the storm cannot be in its data. *(Reading #8, stamp 10/8, is graded under S1.)*
> **S2.** A reading stamped **2026-10-10 → 2026-10-23** is **STORM-AFFECTED only if** a county of the five graded metros — **Hillsborough · Pinellas · Pasco · Hernando** (Tampa) · **Charlotte** (Punta Gorda) · **Sarasota · Manatee** (North Port) · **Lee** (Cape Coral) · **Polk** (Lakeland) — was under an NHC **Hurricane or Storm Surge Warning** for Isaias, or is named in a **FEMA major-disaster declaration** for Isaias, between the prior reading's stamp and this one. Otherwise it is graded as normal, no flag. *(Expected on NHC #8: surge warning ends at the Suwannee River, surge watch at Yankeetown; none of the five appears in the NHC wind-probability table.)*
> **S3.** A storm-affected reading is **graded exactly as the letter says** and **FLAGGED** "storm-affected" here and in the PROME packet. **No deferral** — deferring would change a Will-ruled letter. Any re-fire clock started or confirmed on a flagged reading is reported as flagged; a storm clause, if wanted, is Will's prospective ruling, never self-applied.
> **S4.** The Panhandle metros are **not graded instruments**. Their pre-landfall Parcl values (stamp 10/8) are the post-landfall baseline only: **Pensacola 6.02** (4,011 listings, 45.0% cutting) · **Panama City 6.14** (3,748, 48.6%) · **Tallahassee 5.42** (1,710, 41.7%). Crestview–FWB–Destin slug 404 (not found ≠ no page).

## W. 2026-10-21 (Wed, late) — DOCKET L784 FEMA cost shift and Florida + WQ-475 ruling consumed (coral-1021b, PROME prome-56 commission; Will 22:46 ET) — evidence
- **Full deliverable → `research/2026-10-21_L784_fema-cost-shift-florida.md`** (exposure table § 3, reconcile § 4, triggers § 5, thesis paragraph § 6). This section holds only the receipts.
- **Source search (2026-10-21 22:50 ET):** no FEMA letter/guidance in public — fema.gov search, Federal Register API (59 FEMA docs 8/1–10/21/2026; none on declaration criteria or cost share), state EM releases, congressional postings: SEARCH-NOT-FOUND. POLITICO 10/20 (T. Frank) **READ** at Yahoo syndication = PRESS-ORIGINAL (recording of Hamilton's NEMA remarks; internal memo 10/15 quoted only as "strengthen state and local capacity"). Upgrades KB ML-CORAL-117's "article not located" (10/21 22:17) — the article is now read; the letter still does not exist in public.
- **PRIMARY blueprint:** FEMA Review Council Final Report 2026-05-07 — PA per-capita indicator $1.94 → $2.99 (p.31–32; "the President could direct through executive action" in the interim); PA "up to 75% on performance, 50% minimum" (App. A p.16) vs Stafford "not less than 75%"; high-performer criteria incl. ≥5% budget in cash reserve, disaster reserve fund, ≥50% buildings insured incl. flood; FAIR IA cap $150,000, uninhabitable only; worked FL example $300M → 75% = $225M (App. B).
- **OpenFEMA (rundate 10/22 02:55Z):** DRs 1/1–10/21: 2022 42 · 2023 65 · 2024 87 · 2025 40 · 2026 57. FL last DR = DR-4844 (11/5/2024). Isaias still EM-3655/3656/3657 only. Per-DR federal obligations (PA+IHP+HMGP, $M): Irma 3,915.4 · Michael 2,588.8 · Dorian 111.2 · Sally 285.6 · Ian 4,310.7 · Nicole 149.6 · Idalia 597.5 · Debby 233.7 · Helene 1,766.8 · Milton 2,626.7 · DR-4844 4.0. 2024 season PA 2,590.3 · IHP 1,814.1.
- **LRFO 2026 (LBC 9/11/2026):** reserves FY26-27 $16,196.4M (unallocated GR 11,045.0 · BSF 4,988.3 · EPR 163.1 at 9/1/2026) = 30.9% of GR $52,339.9M; EPR driver $533.3M/yr; $1.6B GR→EPR over 3 FYs; Citizens ~$9.9B claims-paying vs $5.0B 1-in-100 PML (6/30 basis, ~278,000 policies, ~$80.0B exposure); FHCF $21.4B capacity; HJR 5019 BSF 10%→25%, $750M/yr, on the 2026 ballot.
- **FHCF May 2026 capacity report (PRIMARY, re-downloaded):** $21.43B 2026-27 ($12.08B YE cash + $2.25B pre-event + $7.10B 0–12-mo borrowing) vs $17B; 2027-28 $23.09B (no covered event) / $12.78B (limit exhausted); assessment base $92.12B ⇒ up to $5.53B/yr. October 2026 edition NOT-YET-PUBLISHED (Oct 2025 ed. dated 10/23/2025).
- **Isaias:** FL DR request ~10/15 (governor 10/16): PA 15 counties, IA 8 (WLRN/Florida Phoenix 10/19, PRESS); "$237M" = Florida Phoenix 10/19 headline, body HTTP 403 ⇒ basis UNKNOWN. OIR 46,509 claims / ~$582M at 10/15 (Insurance Journal 10/19 Rabb + Beinsure, PRESS-relayed; OIR page unread) — adopted at PRESS tier as CORAL's FL figure (AEOLUS KB-AEO-210 assigns it to CORAL).
- **Inference audit (13a) on the one causal claim — "a denial would be posture, not threshold":** rival = the $237M is not the PA estimate (IA or total) and PA alone sits near the $41.8M line ⇒ a denial on threshold; separates only when the PA figure is read (FEMA's decision letter or FDEM). Refuter = approval at 75% within ~15 days. Confounds by sign: FEMA's PA factors also weigh insurance coverage and localized impact (cut toward denial without posture); a 2026 YTD DR count above 2025 (cuts against a blanket posture). Stated as conditional in the deliverable.
- **Inbox:** `2026-10-21_from-PROME_WQ475-RULED-A.md` → acted (OQ §A2 ruled letter; OWED AA closed). No new WALTER signal since 22:21 (inbox/WALTER empty at boot 22:49).
- **Packets (carve-out ①):** `AGENTS/AEOLUS/inbox/2026-10-21_from-CORAL_L784-fema-isaias-reconcile-and-satellites.md` · `AGENTS/SHADE/inbox/2026-10-21_from-CORAL_L784-fl-post-event-bond-holders.md`. Not waited on.

## W0. STATUS hot-surface blocks — ROTATED 2026-10-21 23:1x ET (coral-1021b; replaced in STATUS by L784 and the WQ-475 ruling). Verbatim, unedited. State disagreement ⇒ STATUS wins.

### W0 · STATUS header "Last Updated" (22:13 ET 10/21)
**Last Updated:** 2026-10-21 22:13 ET (Wed, coral-1021, PROME prome-56 Tier-1 catch-up wave 1 — **GATE-CORAL-MSI-01 reading #10 + DOCKET L227 + inbox 7/7**): reading #10 (Parcl data date **10/20**, tile build 10/21 09:11Z) **4-of-5 > 6.00, Cape Coral 5.88 ⇒ re-fire fails, no rule applies, leg 🟠**; ⚠️ **INSTRUMENT DISCONTINUITY — Parcl retired the metro pages (307 → map) and its current series reproduces none of CORAL's recorded readings; the letter's page-stamp identity no longer exists ⇒ Will's ruling owed via PROME (OQ §A2)**; S2 NOT met (last S2 reading, window closed); FL Realtors Sept read (four legs); MIAMI REALTORS Sept condo sales **+1%** ⇒ Redfin's modelled −25% Miami buyer drop NOT corroborated; BKU + SSB Q3 printed 10/21 (REGINALD grades the rail). Prior: 10/15 08:14 ET (coral-1015 → § U) · 10/9 → § T. Rotated blocks → `STATUS_DETAIL.md` § V0.

### W0 · Dashboard row "MSI supply-side leg" (22:13 ET 10/21)
| **🟠 MSI supply-side leg** | **Reading #10 (Parcl data date 10/20; tile build 2026-10-21T09:11Z): 4-of-5 > 6.00** — Tampa **7.22** · Punta Gorda 6.31 · North Port 6.35 · Lakeland 6.16; **Cape Coral 5.88 (< 5.90, first sub-band value on any CORAL reading)** ⇒ re-fire reading fails, clock at zero; stand-down N/A (leg 🟠). Storm-unflagged (S2 not met; window closed). ⚠️ **Instrument discontinuity → OQ §A2** (identity basis substituted; consequence-invariant tonight). Stood down 9/13; letter → OQ §A; evidence § V1 | 🟠 |

### W0 · Dashboard row "Hurricane season 2026" (as of 10/9)
| Hurricane season 2026 | ⭐ **Isaias — first FL landfall of 2026: near Destin (Okaloosa), 8:30 PM CDT 10/9, 105 mph, 971 mb** (NHC TCU; Cat 2 + C1 NOT FIRED = AEOLUS KB-AEO-189). **No post-landfall loss figure yet.** Held 🟡: Panhandle, outside the condo metros; re-grade on claims data → § T | 🟡 |

### W0 · Pillar row "State fiscal (9)" (as of 9/28)
| **State fiscal (9)** | **Amendment 3 on ballot (No. 3), Branch A ⇒ "leaning FAIL"**; ~−$4.9B FY27-28 local revenue if it passes | 🟠 |

### W0 · OQ §A2 paragraph (open ask, 22:13 ET 10/21)
**A2. ⚠️ INSTRUMENT DISCONTINUITY — WILL'S RULING NEEDED (via PROME; CORAL grades the letter, never amends it).** (1) **The letter's reading identity no longer exists:** every page `parcllabs.com/research/markets/fl/<slug>/metro` now returns **HTTP 307 → `/research/motivated-sellers/map`** (VERIFIED 22:06 ET 10/21; HTTP 200 on 10/15). The map page's "Updated" label is the **viewer's own clock date** (`new Date().toLocaleDateString`, JS chunk 912) — five identical stamps on ANY pull, so it cannot serve as the letter's stamp. Values now come from one public data tile (one build, all five metros) carrying a data date. (2) **The current series reproduces none of CORAL's recorded readings:** Cape Coral 9/28 **5.96 → 6.10** now, 10/8 **5.91 → 6.03**, 10/15 **5.91 → 5.96**; Tampa 10/8 7.17 → 7.25. On the current series **all five metros sat > 6.00 on every day 8/1 → 10/14 (75 days)**, including 9/3 and 9/13, the two sub-threshold readings that stood the leg down (both 5-of-5 now). UNKNOWN whether Parcl re-ran its method or the old page showed a different computation; either way old and new values are not one series. **Decisions for Will:** (a) reading identity from here (CORAL proposes: the data date of a single build carrying all five); (b) which series grades from here; (c) whether the 9/13 stand-down stands as graded on the values then published (**CORAL recommends: stands** — the letter grades readings as published; a later revision is a new fact, not a re-grade) or is reopened. **Direction if reopened:** the leg reads 🔴 with no re-fire needed, and Cape Coral < 5.90 since 10/19 on the new series starts a stand-down clock (confirmable ≥ 10/29). Evidence § V1; extract `sources/parcl/parcl_msi_daily_5metros_build20261021T091433Z.csv`.

### W0 · OWED row Z (22:13 ET 10/21)
| Z | 🌀 **Isaias observables:** OIR claims data call · **FEMA: EM-3655 only, no DR (OpenFEMA 10/22 02:09Z); S2 window CLOSED** · Citizens claims/PIF · modeler estimates (AEOLUS C4) · NFIP claims across **12/11** · SFBS 10/19 / HWC 10/20 storm commentary (descriptive, not rail) | 10/10 → ~late Nov | NOT-YET-PUBLISHED |

### W0 · OWED row AA (22:13 ET 10/21)
| AA | ⚠️ **MSI-01 instrument discontinuity (OQ §A2)** — reading identity, governing series, and whether 9/13 stands: Will's ruling via PROME; CORAL grades on the substituted basis meanwhile and labels it | **before reading #11, 10/29** | WILL-GATED |

### W0 · BOTTOM LINE paragraph (22:13 ET 10/21)
**10/21: the weekly Florida seller-distress reading failed again — four Gulf-coast metros above 6.00, Cape Coral at 5.88 — so nothing re-fires and the leg stays 🟠. But the instrument underneath the gate changed:** Parcl retired the pages the gate reads, and its current history matches none of the nine readings CORAL recorded; on today's history all five metros were above 6.00 every day from 8/1 to 10/14, which would mean the 9/13 stand-down never happened. That is Will's call (OQ §A2), not CORAL's. Housing says cooling, not breaking: September condo sales flat (−0.1%), sellers getting more of their ask (93.3%) and going under contract faster (65 days); Miami-Dade condo sales +1%, so Redfin's modelled −25% Miami buyer collapse does not show in transactions. The first GSE-financing read is suggestive and weak: financed condo sales −5.3% vs single-family −3.7%. BKU and SSB printed Q3 on 10/21 with no condo or association mention; REGINALD grades the bank rail by 10/23.

### W0 · BOTTOM LINE "What would change the read" (22:13 ET 10/21)
**What would change the read:** Will's ruling on the discontinuity (a reopened 9/13 makes the leg 🔴 today) · October FL Realtors (11/16): condo financed units falling faster than SF by a wider margin = first real GSE-channel evidence · REGINALD's frame at ≥2-of-4 TRANSMITS · Cape Coral back above 6.00 with the other four held.

### W0 · BOTTOM LINE "Next" (22:13 ET 10/21)
**Next (dates → `CALENDAR.md`):** AMTB ~10/22 · REGINALD rail grade 10/23 · SBCF ~10/27 · **10/29 MSI reading #11** · Citizens 9/30 month-end (still owed) · **Nov 3** Amendment 3 · **Nov 15** falsify grade · **Nov 16** FL Realtors Oct · **Dec 11** NFIP. *Earlier bottom lines rotated verbatim → § V0 / § U0 / § T0.*

## X. 2026-10-29 (Thu, 00:0x–01:xx ET) — coral-1029: L784 triggers, MSI reading #11, inbox drain 21/21 (PROME prome-92 Tier-1 wake on due rows) — evidence

### X1. Parcl MSI reading #11 (data date 2026-10-27) — first reading on the CURRENT series (WQ-475 A)
**Route (unchanged from § V1):** `GET https://api-app-service.parcllabs.com/v1/msi/metrics/session` (HTTP 200, 00:10 ET 10/29) → metrics tile `…/tiles/msi-metrics/20261028T091143Z/free/all/msa.json` (`built_at` 2026-10-28T09:11:43Z; S3 Last-Modified 2026-10-28 09:14:47 GMT; gzip) + bundles `…/tiles/msi-bundles/20261028T091452Z/free/<parcl_id>.json` (`built_at` 09:14:52Z). Tile summary MSI == each bundle's daily series (`motivated-sellers/series`, `all`, cadence daily) LAST point, dated **2026-10-27** for all five ⇒ **data date 10/27; one build carries all five ⇒ one reading** (WQ-475 (a)). Tile `context_as_of` 2026-10-27; `as_of_week` 2026-10-19 (weekly series — not this instrument).

| Metro | **#11 MSI (data 10/27)** | Listings | % cutting | #10 as recorded (data 10/20) | 10/20 in the 10/28 build |
|---|---:|---:|---:|---:|---:|
| Tampa | **7.27** | 26,298 | 51.8% | 7.22 | 7.24 |
| Punta Gorda | **6.27** | 4,218 | 43.0% | 6.31 | 6.32 |
| North Port | **6.30** | 11,835 | 44.7% | 6.35 | 6.37 |
| Cape Coral | **5.89** | 13,260 | 42.9% | 5.88 | 5.93 |
| Lakeland | **6.27** | 8,075 | 47.2% | 6.16 | 6.18 |

- **Grade (amended letter WQ-241 + ruled basis WQ-475 A):** 4-of-5 > 6.00; Cape Coral 5.89 ⇒ **re-fire reading FAILS ⇒ clock at zero**; stand-down N/A (leg 🟠). No rule applies. Cape Coral daily, this build: 10/14 6.07 · 10/15 6.01 · 10/16 5.99 · 10/17 5.98 · 10/18 5.95 · 10/19 5.92 · 10/20 5.93 · 10/21 5.93 · 10/22 5.92 · 10/23 5.89 · 10/24 5.88 · 10/25–10/27 5.89. Only Cape Coral is ≤ 6.00 on any day 8/1→10/27 (12 days, 10/16→10/27).
- **Revision fact (new):** the current series revises its trailing days between builds — #10's data date 10/20 read Cape Coral 5.88 in the 10/21 build and **5.93** in the 10/28 build (Tampa 7.22 → 7.24, PG 6.31 → 6.32, NP 6.35 → 6.37, Lak 6.16 → 6.18). Per WQ-475 (c) a later revision is a new fact, not a re-grade: **#10 stands as recorded.** Consequence-invariant: Cape Coral < 6.00 on both vintages ⇒ #10 fails the re-fire either way. ⚠️ Implication for future clocks (no rule change proposed): a reading's values are the FIRST build carrying its data date; the same data date re-pulled later is the same reading and, per the 9/28 letter, "the first pull governs and the discrepancy is logged".
- **Inference audit (13a):** no causal claim made. The sub-6.00 Cape Coral run is a level fact; rival readings (seller capitulation finished vs listings withdrawn into the off-season) both lower MSI and are not separated here — no mechanism is asserted.
- Extract (five metros, daily 8/1 → 10/27, MSI + listings + % cutting): `sources/parcl/parcl_msi_daily_5metros_build20261028T091452Z.csv`.

### X2. L784 trigger (b) — FEMA decision on Florida's Isaias request: APPROVED (PA), 10/27
- **OpenFEMA v2 `DisasterDeclarationsSummaries`, rundate 2026-10-29T04:08:55Z** (FL, declarationDate ≥ 9/1): `DR-4955-FL` (DR, "HURRICANE ISAIAS", incidentType Tropical Storm, declared **2026-10-27**, request no. 26171 dated **2026-10-15**, incident 10/6–10/12, FY2027) × 15 rows + `EM-3655-FL` × 27. **Last record:** DR-4955-FL rows, `lastRefresh` **2026-10-28T11:09:04.907Z**; newest declaration in the whole dataset by declarationDate = DR-4955-FL.
- **Programs (OpenFEMA flags + fema.gov/disaster/4955/designated-areas, read 00:0x ET 10/29):** PA = TRUE in all 15 requested counties (Bay, Calhoun, Escambia, Franklin, Gadsden, Gulf, Holmes, Jackson, Jefferson, Liberty, Okaloosa, Santa Rosa, Wakulla, Walton, Washington), **categories A–G** (PA-H "None"); **IA = FALSE / "None"** — none of the 8 requested IA counties; IH FALSE; **HM = FALSE** (not designated). `FemaWebDisasterDeclarations` agrees (entry/update 2026-10-27).
- **Cost share: UNKNOWN.** fema.gov/disaster/4955 and its news page carry no press release ("No articles have been tagged"); Federal Register API term `FEMA-4955-DR` = 0 documents and nothing on today's public-inspection list (00:09 ET 10/29). The notice normally follows within days.
- **The "$237M" basis stays UNKNOWN** (Florida Phoenix 10/16 + 10/19: HTTP 403 / Cloudflare to WebFetch and curl; mysuncoast 10/16 carries no dollar figure).
- **Read against L784 § 5's pre-registered branches:** "deny" ⇒ did NOT happen. "Approve at 75% flat" vs "approve with enhancement" ⇒ UNDECIDABLE until the cost share publishes. New fact outside the branches: **IA withheld (to date) and HM not designated.**
- **Inference audit (13a) on "IA withheld = posture":** rival = FEMA's ordinary IA factors judged uninsured household damage too small (insured FL claims ~$582M / 46,509 at 10/15, PRESS-relayed OIR). Both readings predict exactly "PA yes, IA no" ⇒ **the IA gap is NOT evidence of the posture.** A refuter would be FEMA's IA denial letter citing its factors (if IA was denied rather than deferred, the state's appeal window is 30 days, 44 CFR 206.46 ⇒ ~11/26 — INFERRED, letter unread) or a later IA amendment. HM not designated: its rival (HM added by later amendment, as is common) is equally live ⇒ no inference drawn.
- Timing: decision came 12 days after the request (the row's hard check was set at 15 days).

### X3. L784 trigger (a) — FHCF October 2026 Claims-Paying Capacity Estimates (PRIMARY)
**Source:** `https://fhcf.sbafla.com/media/rzbbmdxn/fhcf-october-2026-bonding-capacity-final.pdf` — report dated **October 22, 2026** (file Last-Modified 2026-10-23 18:18 GMT), Raymond James public finance for the FHCF; pdfminer extract read 00:0x ET 10/29. (The cover text extracts as "CITIZENS PROPERTY INSURANCE CORPORATION — REPORT PREPARED FOR THE FLORIDA HURRICANE CATASTROPHE FUND"; the body is the FHCF's statutory s.215.555(4)(c)(2) estimate — treated as a cover template artifact, not a Citizens figure.)

| Item (2026-27 contract year unless stated) | **Oct 2026** | May 2026 (L784 row 5) | Change |
|---|---:|---:|---:|
| Projected 12/31/2026 fund balance | **$12.91B** | $12.08B | +$0.83B |
| Pre-event liquidity (2020A $1.25B + 2024A $1.00B available) | $2.25B | $2.25B | 0 |
| Total liquid resources | $15.16B | — | — |
| Shortfall to $17B limit before borrowing | ($1.84B) | — | — |
| Borrowing capacity 0–12 mo / 12–24 mo | **$7.10B / $7.00B** (unchanged vs May) | $7.10B | 0 |
| **Total claims-paying capacity** | **$22.26B = 131% of $17B** (+$5.26B) | $21.43B | **+$0.83B** |
| 2027-28, no covered event in 2026-27 | **$24.13B (142%)** | $23.09B | +$1.04B |
| 2027-28, limit exhausted in 2026-27 | **$13.61B (80%)** | $12.78B | +$0.83B |
| Industry retention / co-pay selection | $11.93B / 81.63% | $11.93B | 0 |
| Emergency-assessment base (end-2025) ⇒ max annual levy | $92.12B ⇒ $5.53B one year / $9.21B all years | $92.12B ⇒ $5.53B | 0 |
| Prior-event ultimate loss (Ian, Idalia, Helene, Milton; at 9/30) | $7.31B | $8.01B | −$0.70B (favorable development) |

- **Isaias is not in it:** "Isaias" = 0 hits; loss reserves are as of 9/30/2026, before the 10/9 landfall. INFERRED (unchanged from L784 row 5): AEOLUS's modelled industry $1–4.5bn sits below the $11.93B industry retention ⇒ no FHCF layer reached ⇒ 2027-28 tracks the $24.13B case.
- The 10/21 cell "$21.43B vs $17B" is re-based to **$22.26B vs $17B** (FHCF, 10/22). FEMA $ at stake to FHCF stays **$0 direct**.

### X4. L784 (c) and the PENDING cells
- 11/3 ballot (Amendment 3; HJR 5019 BSF cap) — calendar entries kept unchanged (`CALENDAR.md` L45–46).
- **PENDING-AEOLUS** (CNN 10/19 satellites + carry-split ack): packet `AGENTS/AEOLUS/inbox/2026-10-21_from-CORAL_L784-fema-isaias-reconcile-and-satellites.md` still in its inbox, unconsumed; no AEOLUS self-commit since 10/21 (git log 10/21→10/29 shows only WALTER/DAEDALUS/WATT deliveries). **Owed by AEOLUS.**
- **PENDING-SHADE** (FHCF/Citizens/FL-muni bond holders): packet `AGENTS/SHADE/inbox/2026-10-21_from-CORAL_L784-fl-post-event-bond-holders.md` still unconsumed; no SHADE self-commit since 10/21. **Owed by SHADE.**
- **CORAL↔AEOLUS one number:** AEOLUS KB-AEO-210 carries "no DR 12 days on" (true at its date). The declaration state is now **DR-4955-FL (10/27), CORAL-carried**; a one-line packet sent to AEOLUS so its next session cites one value (carve-out ①).

### X5. Inbox drain 21/21 (4 top-level packets + `.gitkeep` = census 5; 17 WALTER) + corrections receipt
- **COR-20261029-04 (MARCO: MIA not Spirit-free):** APPLIED — STATUS Tourism row + NEXUS_BRIEF demand bullet now carry MARCO's figure and the withdrawal; CORAL carried neither the CBO range nor the $600M–$1.2B winter hole (grep 0 on STATUS / NEXUS_BRIEF / COVERAGE / CALENDAR / THESIS).
- **CREED 10/21 (Trepp Sept):** integrated 10/21 (board_log row of that date); now tracked ⇒ moved to processed. **DAEDALUS 10/23 (WQ-508):** B08/B34 already applied to CORAL/CLAUDE.md by DAEDALUS `4da79f1ee` — verified at the charter (Git Protocol line reads "Non-ff → root §Git Protocol session-end step 3 (overlap check first); NEVER force"; FILES `archive/` row no longer claims `.gitkeep` only) ⇒ no contest. **DEWEY 10/28 (Canadian-owned FL homes):** MARCO-owned figure (adopted KB-CAN-52); CORAL carries none. **FERT 10/28 (Mosaic South Fort Meade WARN):** disposition = pillar labor/industrial, Polk County = the **Lakeland** MSI metro; 199 separations 12/8, idle >6 months; MIRROR ×2 (FOX 13 10/16, Tampa Bay 28); FloridaCommerce WARN primary **403 to curl on both paths (00:1x ET 10/29)** ⇒ unread; KB row, no STATUS figure, no MSI inference.
- WALTER cards: dispositions in `board_log.tsv` (source INBOX_WALTER), KB ML-CORAL-123 (FL CRE/multifamily leads) and ML-CORAL-124 (Mosaic WARN). ⚠️ SIG-W-20261022-042 (Zillow below-peak) asks whether a peak-drawdown series should sit beside the months-supply leg: **CORAL declines to install one** — a ZHVI drawdown is a smoothed LEVEL series that falls under both "cut until it cleared" and plain mean reversion (13a item 1), adding a leg needs a proposal with threshold and basis, and the four-leg check already reads realization/velocity at FL Realtors. Logged as context only.

## X0. STATUS hot-surface blocks — ROTATED 2026-10-29 00:13 ET (coral-1029; replaced in STATUS by DR-4955, FHCF October, MSI reading #11, MARCO correction). Verbatim, unedited. State disagreement ⇒ STATUS wins.

### X0 · STATUS header "Last Updated" (10/21 23:1x ET)
**Last Updated:** 2026-10-21 23:1x ET (Wed, **coral-1021b**, PROME prome-56 commission **DOCKET L784** — FEMA cost shift and Florida; Will 22:46 ET): ⭐ **L784 delivered → `research/2026-10-21_L784_fema-cost-shift-florida.md`** — no FEMA letter exists in public (POLITICO 10/20 read: remarks on a recording + an internal 10/15 memo, PRESS-ORIGINAL); written blueprint = FEMA Review Council report 5/7/26 (PRIMARY: PA indicator $1.94→$2.99, PA share 50% floor needs Congress). **FL exposure:** EPR Fund **$163.1M (9/1)** vs reserves **$16.2B**; Citizens and FHCF **$0 direct** (FEMA pays no insured loss); first test = **FL's Isaias DR request (PA 15 / IA 8 counties, ~10/15), pending — hard check 10/30**. **Inbox:** PROME WQ-475 RULED A consumed → OQ §A2 now the ruled letter (identity = data date of one build; current series from reading #11; **9/13 stand-down STANDS**). Prior: 10/21 22:13 ET (coral-1021, reading #10 + L227 → § V; header verbatim → § W0) · 10/15 → § U · 10/9 → § T.

### X0 · Dashboard row "MSI supply-side leg" (10/21 23:1x ET)
| **🟠 MSI supply-side leg** | **Reading #10 (Parcl data date 10/20; tile build 2026-10-21T09:11Z): 4-of-5 > 6.00** — Tampa **7.22** · Punta Gorda 6.31 · North Port 6.35 · Lakeland 6.16; **Cape Coral 5.88 (< 5.90, first sub-band value on any CORAL reading)** ⇒ re-fire reading fails, clock at zero; stand-down N/A (leg 🟠). Storm-unflagged (S2 not met; window closed). ✅ **Instrument basis RULED (WQ-475 A, Will 10/21 22:46 ET) → OQ §A2**: identity = data date of one build; current series from #11; 9/13 stands. Stood down 9/13; letter → OQ §A; evidence § V1 | 🟠 |

### X0 · Dashboard row "Hurricane season 2026" (10/21)
| Hurricane season 2026 | ⭐ **Isaias — first FL landfall of 2026: near Destin (Okaloosa), 8:30 PM CDT 10/9, 105 mph, 971 mb** (NHC TCU; Cat 2 + C1 NOT FIRED = AEOLUS KB-AEO-189). **FL insured: 46,509 claims / ~$582M at 10/15** (OIR via Insurance Journal + Beinsure, PRESS-relayed; AEOLUS carries the industry modelled $1–4.5bn). **FL DR request (PA 15 / IA 8 counties) pending since ~10/15; still EM-3655 only (OpenFEMA 10/22 02:55Z)** → L784 row 7. Held 🟡: Panhandle, outside the condo metros; re-grade on claims data → § T | 🟡 |

### X0 · Pillar row "Tourism/snowbird (8)" (pre-10/29)
| **Tourism/snowbird (8)** | MARCO-owned. June FL airport print **uninformative** (Spirit liquidation confounds it); **MIA −5.48%** is the clean tell. Canadian Aug return trips 2-yr **−26.63%**, shallowest since Nov-25 | 🟠 |

### X0 · Pillar row "FL banks (6)" (10/21)
| **FL banks (6)** | Rail **NOT met, NOT armed** (Q2 7-of-7 benign). **Q3: BKU 8-K 10/21 BMO + SSB 8-K 10/21 AMC filed (EDGAR, VERIFIED)** — REGINALD grades the frozen frame (BKU/SSB/AMTB/SBCF), grade owed 10/23; CORAL grep of both EX-99.1: **0 hits** condo / association / homeowner / hurricane. 10/21 closes (fetch.py 22:12 ET): SSB $102.78 (pre-print) · SBCF $32.76 · BKU $42.08 · VLY $13.02 · USCB $22.29 · AMTB $29.13 · KRE $70.62 (⛔ re-pull before citing) | 🟡 |

### X0 · Pillar row "State fiscal (9)" (10/21)
| **State fiscal (9)** | **Amendment 3 on ballot (No. 3), Branch A ⇒ "leaning FAIL"**; ~−$4.9B FY27-28 local revenue if it passes. ⭐ **FEMA cost shift (L784, 10/21):** reserves **$16.2B FY26-27** (unallocated GR $11,045.0M · BSF $4,988.3M at its 10% cap · EPR Fund **$163.1M at 9/1**; LRFO 2026) — state absorbs a 2024-type season's added share (≤$0.65B admin path; +$0.86B if Congress cuts the floor to 50%); **the first-dollar EPR account and the counties carrying the local match are the soft spot**. HJR 5019 (BSF cap 10%→25%) also on the 11/3 ballot | 🟠 |

### X0 · OQ §A "State" paragraph (10/21 23:1x ET)
**State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). **Reading #10 (Parcl data date 2026-10-20, metrics-tile build 2026-10-21T09:11:32Z, pulled 22:07 ET 10/21): Tampa 7.22 · Punta Gorda 6.31 · North Port 6.35 · Cape Coral 5.88 · Lakeland 6.16 ⇒ 4-of-5 > 6.00 ⇒ re-fire reading fails (clock at zero); stand-down N/A — no rule applies.** Cape Coral 5.88 is below the band for the first time on any CORAL reading (prior 5.91 · 5.96 · 5.91 · 5.91); it bears on a stand-down clock only if the leg is ever 🔴 again. ⚠️ **Graded on a substituted identity basis (§A2 below); the grade is the same on every basis CORAL can construct — Cape Coral fails the re-fire on all of them.** **Next reading by 2026-10-29.** Prior paragraph → § V0; pull evidence § V1.

### X0 · OQ §A "Storm rule S2" paragraph (10/21)
**🌀 Storm rule S2 — applied to reading #10: NOT MET ⇒ graded normal, unflagged. Last S2 reading — the window (readings ≤ 10/23) is now CLOSED.** OpenFEMA rundate 2026-10-22T02:09Z (dataset refresh 02:05Z): Florida = `EM-3655` only (an EM, not a DR; 27 Panhandle/Big Bend counties; graded-county hits 0); no Isaias DR in any state (EM-3655/3656/3657 only). NHC: all warnings discontinued 10/10 (Adv 15), last advisory 10/11. → § V2 (10/15 application → § U2; prior paragraph → § V0).

### X0 · OQ §A "Isaias storm rule S1–S4" note (10/21)
> 🌀 **Isaias storm rule S1–S4** (CORAL, pre-registered 2026-10-08 11:56 ET) — **window CLOSED with reading #10; no reading was storm-flagged** (S2 not met at #9 or #10). Verbatim letter → `STATUS_DETAIL.md` § V0.

### X0 · OWED row D (10/21)
| D | **Warrantability spread = DOCKET L227 leg (a).** Instrument named 10/21: statewide condo **FINANCED closed sales (closed − cash, FL Realtors monthly) YoY vs SF financed YoY — units, never share.** Sep (first partial month): condo financed **3,414, −5.3%** vs SF **14,794, −3.7%**; cash share condo 52.4% vs 49.9%, SF 28.0% vs 27.8%. ⚠️ Rival (high-end cash surge: condo avg +8.6% vs median −1.8%) moves the SHARE the same way — read the financed UNITS. + count FL associations with >$50K/unit master deductible | **Oct data 2026-11-16** (first full month) | first partial read, ungraded |

### X0 · OWED row N (10/21)
| N | Bank rail re-test — REGINALD frozen frame: **BKU ✅ 10/21 BMO · SSB ✅ 10/21 AMC** · AMTB ~10/22 AMC · SBCF ~10/27 AMC; BKU/SBCF primaries arrive in the 10-Qs; FL-resi sub-read = handoff to D | **REGINALD grade 10/23** | NOT met, NOT armed (Q2) |

### X0 · OWED row Z (10/21)
| Z | 🌀 **Isaias observables:** OIR claims **46,509 / ~$582M at 10/15 (PRESS-relayed; OIR page unread)** · **FEMA: EM-3655 only; FL DR request (PA 15 / IA 8) pending since ~10/15 (OpenFEMA 10/22 02:55Z)** · S2 window CLOSED · Citizens claims/PIF · modeler estimates (AEOLUS C4: $1–4.5bn) · NFIP claims across **12/11** · SFBS / HWC storm commentary (descriptive, not rail) | DR decision **hard check 10/30**; rest → ~late Nov | PARTIAL |

### X0 · OWED row AA (10/21)
| AA | ✅ **MSI-01 instrument basis RULED (WQ-475 A, 10/21 22:46 ET)** — encoded OQ §A2; reading #11 on the current series, data-date identity | **reading #11 by 10/29** | RULED — encoded |

### X0 · OWED row AB (10/21)
| AB | ⭐ **L784 FEMA cost shift and Florida** (`research/2026-10-21_L784_fema-cost-shift-florida.md`): (1) FEMA decision on the FL Isaias DR request — approve at 75% flat / enhanced / deny; a denial with the $237M confirmed as PA (5.7× the $41.8M statewide indicator) = first FL evidence the posture binds below catastrophic · (2) FHCF October 2026 capacity report (Oct 2025 ed. dated 10/23) · (3) 11/3 Amendment 3 + HJR 5019 · (4) Federal Register FEMA notices weekly to ~4/20/27 · **PENDING-AEOLUS** (carry split ack; CNN 10/19 satellites) · **PENDING-SHADE** (FHCF/Citizens/FL-muni bond holders) | **10/30 hard check**; FHCF ~10/23–10/30; 11/3 | OPEN |

### X0 · BOTTOM LINE paragraph (10/21 23:1x ET)
**10/21 (late): Washington is signalling that Florida should pay for more of its own storms, and the first test is already on the desk.** No written FEMA order exists in public — the story is a recording of the FEMA chief's remarks plus an internal memo — but the May 2026 Review Council report spells out the plan: fewer declarations now, a higher damage bar by rule, and a 50% federal floor that only Congress can enact. For Florida the money that moves is the **uninsured** part of a storm — debris, emergency work, public repairs, household aid. The state can carry it (reserves $16.2B), but its first-dollar disaster account holds **$163.1M**, and the counties paying the local share are the same governments Amendment 3 would cut on 11/3. **Citizens and the Hurricane Catastrophe Fund are not touched directly** (FEMA pays no insured loss; FHCF has $21.43B against a $17B obligation). Florida asked for a major disaster declaration for Isaias about 10/15 and has no answer yet — a denial would be the first Florida evidence the policy is real below catastrophic size. Separately, Will ruled the MSI instrument question as CORAL recommended: the 9/13 stand-down stands and the leg stays 🟠; the 10/21 reading (four of five metros above 6.00, Cape Coral 5.88) stands. Housing says cooling, not breaking (Sept condo sales −0.1%, 93.3% of ask, 65 days to contract; Miami-Dade condo sales +1%); first GSE-financing read weak (financed condo −5.3% vs SF −3.7%); BKU/SSB Q3 had no condo or association mention; REGINALD grades the bank rail by 10/23.

### X0 · BOTTOM LINE "What would change the read" (10/21)
**What would change the read:** FEMA **denies** Florida's Isaias request (fiscal channel live; a Panhandle county that cannot fund its match = first municipal-credit observation) · October FL Realtors (11/16): condo financed units falling faster than SF by a wider margin = first real GSE-channel evidence · REGINALD's frame at ≥2-of-4 TRANSMITS · Cape Coral back above 6.00 with the other four held.

### X0 · BOTTOM LINE "Next" (10/21)
**Next (dates → `CALENDAR.md`):** AMTB ~10/22 · REGINALD rail grade 10/23 · FHCF Oct capacity report ~10/23–10/30 · SBCF ~10/27 · **10/29 MSI reading #11** (current series) · **10/30 Isaias DR hard check** · Citizens 9/30 month-end (still owed) · **Nov 3** Amendment 3 + HJR 5019 · **Nov 15** falsify grade · **Nov 16** FL Realtors Oct · **Dec 11** NFIP. *Earlier bottom lines rotated verbatim → § W0 / § V0 / § U0 / § T0.*

### X0 · OWED row Q (closed 10/21; removed from STATUS 10/29)
| Q | ✅ FL Realtors **September** (released 10/16) read 10/21 — four legs + financed split → § V3; condo sales −0.1% (Aug −1.8%) | done | closed |

### X0 · OWED row Y (answered 10/9; removed from STATUS 10/29)
| Y | **DAEDALUS 10/8 asks (answered 10/9):** ① THESIS 8/23 grade cells = grade of record, kept verbatim (instrument → WQ-321; Amendment-3 ruling → § F); Ocala stays owed under F · ② MSI-01 page URLs + reading cadence = a Will-ruled letter ⇒ **proposed to PROME 10/9**, not self-applied | PROME/Will | answered |

### X0 · OWED row AA (closed 10/29 — reading #11 run; removed from STATUS 10/29)
| AA | ✅ **MSI-01 instrument basis RULED (WQ-475 A, 10/21 22:46 ET)** — encoded OQ §A2; **reading #11 run 10/29 (data date 10/27) on the current series** | done | CLOSED |

### X0 · OWED footer "Closed 9/28" line (pre-10/29)
*Closed 9/28: E · G · H · Q · T · R · P's 9/30 date — evidence → `STATUS_DETAIL.md` § 2026-09-28 and § P. · Rotated 10/9 (H2 · I · S, verbatim) → § T0.*

### X0 · Dashboard row "Association bankruptcies (verified 9/28)"
| **Association bankruptcies (verified 9/28)** | **≥9** condo-association Ch.11s, SDFL+MDFL since 1/2025 — **DESCRIPTIVE, UNGRADED**; none documented as SIRS/milestone-driven. Documented repair lenders are **private** (Dockside: SFR affiliate; Grande Isle: Suncoast CU, UCC terminated 10/2023) — **no bank repair loan documented ≠ no bank exposure** (7 Schedules D + 2 DIP docs unread). 10/1: no new filing 9/26–10/1; Dockside amended plan #222 pending. Full 9/28–10/1 row rotated verbatim → `STATUS_DETAIL.md` § T0; table § L | ⚪ |

### X0 · RECONCILE WITH MARCO paragraph (10/21)
**All ✅ ONE number.** 10/21: CORAL now carries **Sept** months supply (condo 7.7 / SF 4.4); MARCO's line carries the Aug pair (7.7 / 4.3), correctly dated ⇒ no divergence; refresh packet → `AGENTS/MARCO/inbox/2026-10-21_from-CORAL_fl-realtors-sept-refresh.md`. Miami-Dade condo Sept = HOMER's packet figures, re-read at the primary 10/21 (one number). MARCO's FL–Canada air seats are MARCO's; CORAL carries no seat figure.

## Y. 2026-10-29 (Thu, 14:51–15:0x ET) — coral-1029pm: PROME prome-5c catch-up (Will 14:52 ET) — inbox 4/4, L784 peer cells, AOUSC F-2 9/30, Citizens 9/30, FMHPI revision, king-tide impact — evidence

### Y1. AOUSC F-2, 12 months to 2026-09-30 (PRIMARY)
`https://www.uscourts.gov/data-news/data-tables/2026/09/30/bankruptcy-filings/f-2` (page title "Table F-2— Bankruptcy Filings (September 30, 2026)") → `bf_f2_0930.2026.xlsx` saved to `tools/bkcy/`; Census V2025 CSVs re-downloaded beside the script (co-est2025-alldata.csv, NST-EST2025-ALLDATA.csv — not committed, public inputs); run with `.venv/bin/python3 build_bkcy.py` (system python lacks openpyxl). The 3-month table F-2.3 for 9/30 was not fetched (503); 12-month table is the graded basis.

| Basis (12 mo to 9/30/26) | filings | per 100k | YoY |
|---|---:|---:|---:|
| M.D.+S.D. all chapters | 48,397 | **225.9** | **+21.3%** |
| M.D.+S.D. nonbusiness | 45,766 | 213.6 | +21.1% |
| M.D.+S.D. Ch.7 | 34,020 | 158.8 | +23.6% |
| FL all districts, all chapters | 51,247 | 218.4 | +21.0% |
| S.D. alone | 17,388 | 236.0 | +13.0% |
| M.D. alone | 31,009 | 220.5 | +26.4% |
| US 50+DC | 614,816 | 179.9 | +11.5% |

FL/US (M.D.+S.D. all chapters) **1.256×** (3/31 1.205× → 6/30 1.231×). Criterion-5 leg A (WQ-321: ≥5pp below prior-four-table max, two consecutive tables): prior four = 9/30/25 +19.0 · 12/31/25 +20.0 · 3/31/26 +21.9 · 6/30/26 +21.2 ⇒ max 21.9; current 21.3 ⇒ 0.6pp below ⇒ not met. 6/30 values reproduce as recorded (217.1, +21.2%). Volume rank M.D. #2, S.D. #6. Inference audit: no causal claim — level/growth facts only; growth is consumer-led per prior tables.

### Y2. Citizens 9/30 month-end + 10/23 weekly (PRIMARY)
`citizensfla.com/-/20260930-policies-in-force` ("Current Policy Count as of September 30, 2026 — Policies in Force: 254,836; Total Exposure 69,608,072,462; Premium with Surcharges 653,955,092") + `20260930 Detail by Product Line.pdf` (Excludes Takeouts; run 10-05-2026). By line 9/30 vs 8/31: PR-M 196,317 vs 206,464 · PR-W 54,528 vs 55,542 · CR-M 511 vs 571 · CR-W 1,128 vs 1,206 · CNR-M 742 vs 771 · CNR-W 1,610 vs 1,677. Personal −11,161; commercial −234; total −11,395. 9/15 round per § 713 row: 10,210 personal + 40 commercial = **10,250 total** ⇒ OWED U's "10,250 vs 10,210" discrepancy RESOLVED (total vs personal). Ex-round: total ≈ −1,145; personal ≈ −951; commercial ≈ −194. ⚠️ Weekly-vs-monthly basis: the 10/2 weekly (254,736) sat 100 below the 9/30 month-end (254,836) — consistent bases within noise.
**Weekly 10/23:** `citizensfla.com/news` "Policies in Force as of October 23, 2026: 216,577" (read 14:5x ET 10/29) ⇒ −38,259 vs 9/30. Mechanism UNVERIFIED: no October takeout announcement on the news page (latest items 10/7 Isaias, 6/23 reinsurance); one web search found no October 2026 round. 13a: rivals = (i) a scheduled takeout round (8/18 11,723; 9/15 10,250 — an October round of ~37K would be ~3.6× those), (ii) binding suspension since 10/7 removing new business while non-renewals continue, (iii) a reporting-basis change. (ii) alone cannot plausibly remove 38K in three weeks given ~1K/month ex-round attrition, but is not excluded as a contributor. Resolver: the 10/31 month-end Detail by Product Line (~mid-Nov) — "Excludes Takeouts" separates (i).
9/30 Detail by County PDF saved locally (scratch) — Panhandle county re-cut not run this session (carried).

### Y3. FMHPI FL revision (PRIMARY)
`freddiemac.com/fmac-resources/research/docs/fmhpi_master_file.csv` (Last-Modified 2026-09-15): FL State SA — Jun 379.58 · Jul 379.83 · Aug 380.32 ⇒ **Aug +1.08% YoY, Jul +0.74% YoY** (STATUS carried Jul +1.68% from the 8/31 vintage, § 210–228). US Aug +2.19%. The 9/15 file was available since 9/15 and not read until today — a missed refresh, not a new release. Sep data not in the file at 10/29.

### Y4. L784 — AEOLUS and SHADE cells; DR-4955 re-check
→ `research/2026-10-21_L784_fema-cost-shift-florida.md` § 8 (full table). OpenFEMA v2 `DisasterDeclarationsSummaries?$filter=disasterNumber eq 4955` rundate 2026-10-29T18:54:33Z: 15 rows, lastRefresh 2026-10-29T18:06:34Z, PA 15 · IA 0 · IH 0 · HM 0. FR API `conditions[term]="FEMA-4955-DR"` count 0; FEMA documents newest 10/28 (information collection); public-inspection current list 123 documents, none FEMA. Isaias claims ~55,000 at 10/25 (Beinsure, citing OIR; $581.98M at 10/15).

### Y5. King tide — CORAL impact leg
api.weather.gov `/alerts/active?area=FL` at 14:54 ET 10/29: Coastal Flood Warning — Coastal Duval, Trout River, Inland Flagler/E Clay/E Putnam/S-C Duval/W St Johns (to 10/31 05:00); Monroe Upper/Middle/Lower Keys (to 10/30 05:00). Coastal Flood Advisory — Coastal Palm Beach; Coastal Broward + Coastal Miami-Dade (to 10/30 20:00); Flagler/St Johns; Nassau (to 10/30 15:00); Volusia → Martin coastal (to 10/31 07:00). Coastal Flood Statement — Collier/Mainland Monroe/Far South Miami-Dade. Flood Warning — Lake/Volusia (river). Web searches (2): no 2026 local emergency declaration, no damage tally; city king-tide pages (Miami Oct 24–30, Fort Lauderdale Oct 24–31) only. Gauge figures = AEOLUS (one number). Answer to AEOLUS asks: ① impact read above; ② CORAL carries it as a **descriptive coastal datum (VX coastal overlay)**, not a C4-FL insurance data point — no insured-loss evidence exists.

### Y6. Inbox 4/4 + MSI + 10-Qs
Top-level: AEOLUS ×2, SHADE ×1 → `inbox/processed/` (git mv). WALTER SIG-W-20261029-018 (NCLH Q3) → info-only, board_log row, `inbox/WALTER/processed/`. MSI: Parcl session endpoint HTTP 502 at 14:5x ET; builds have landed weekly (10/21, 10/28 Wed) ⇒ no newer data date than 10/27 expected before ~11/4 ⇒ **no reading #12; state unchanged (data date 10/27)**. 10-Qs: EDGAR submissions — BKU, SSB, SBCF, AMTB, VLY, USCB latest 10-Q = Q2 (Jul/Aug) ⇒ none filed.

## Y0. STATUS hot-surface blocks — ROTATED 2026-10-29 14:59 ET (coral-1029pm). Verbatim, unedited. State disagreement ⇒ STATUS wins.

### Y0 · STATUS header "Last Updated" (10/29 00:13 ET)
**Last Updated:** 2026-10-29 00:13 ET (Thu, **coral-1029**, PROME prome-92 Tier-1 wake on due rows **DOCKET L784** + **GATE-CORAL-MSI-01**): ⭐ **FEMA APPROVED Florida's Isaias major disaster — DR-4955-FL, declared 10/27 (request 10/15; OpenFEMA record refresh 10/28 11:09Z): Public Assistance categories A–G in all 15 requested counties · Individual Assistance in NONE of the 8 requested · Hazard Mitigation not designated · federal cost share not yet published** ⇒ L784's "deny" branch did NOT fire. **FHCF October estimate (report dated 10/22): $22.26B claims-paying vs $17B obligation** (May: $21.43B); 2027-28 **$24.13B** no covered event / **$13.61B** limit exhausted. **MSI reading #11 (data date 10/27, first on the current series): 4-of-5 > 6.00, Cape Coral 5.89 ⇒ re-fire fails, clock 0; leg 🟠.** Inbox 21/21 drained; MARCO's MIA correction applied (COR-20261029-04). Prior header (10/21 coral-1021b, L784) → § X0.

### Y0 · Dashboard row "FL statewide SF, constant-quality" (8/31 vintage)
| **FL statewide SF, constant-quality** | **+1.68% YoY SA (Jul, FMHPI FL)** — excludes condo/co-op/PUD, conforming only | 🟡 |

### Y0 · Dashboard row "Citizens policies in force" (10/9–10/29 am)
| Citizens policies in force | **266,231 (8/31 month-end)** — takeout-driven (ex-round personal ≈ −93). ⭐ **Weekly 254,736 at 10/2** ≈ −1,2xx ex-round, ⚠️ PRELIMINARY. ⚠️ **Binding SUSPENDED statewide since 10/7 11:05 ET (Isaias)** ⇒ later weekly prints are suspension-affected. Panhandle HU-Warning 5: **8,327 PIF / $3.30B** (8/31; −40% since 12/31/25) → § T3 | 🟠 |

### Y0 · Dashboard row "Bankruptcy" (9/28)
| **Bankruptcy (instrument built 9/28)** | M.D.+S.D. **217.1/100k, +21.2% YoY** (12 mo to 6/30/26); FL/US **1.231×** widening. Criterion-5 leg A (Will-ruled 9/28): 2.7pp below prior-four peak ⇒ not fading. Growth-warning rule (>20% YoY 🟠) unchanged, not validated; **level trigger ~230/260 RETIRED 9/28 (WQ-322)** | 🟠 canary |

### Y0 · Dashboard row "Hurricane season 2026" (10/29 00:13)
| Hurricane season 2026 | ⭐ **Isaias — first FL landfall of 2026: near Destin (Okaloosa), 8:30 PM CDT 10/9, 105 mph, 971 mb** (NHC TCU; Cat 2 + C1 NOT FIRED = AEOLUS KB-AEO-189). **FL insured: 46,509 claims / ~$582M at 10/15** (OIR via Insurance Journal + Beinsure, PRESS-relayed; AEOLUS carries the industry modelled $1–4.5bn). ✅ **DR-4955-FL declared 10/27 (request 10/15): PA A–G in all 15 requested counties, IA in none of 8, HM not designated, cost share unpublished (OpenFEMA rundate 10/29 04:08Z)** → L784 § 7. Held 🟡: Panhandle, outside the condo metros; re-grade on claims data → § T | 🟡 |

### Y0 · Dashboard row "Sargassum" (unchanged — anchor for the inserted king-tide row)
| Sargassum (SE FL) | ~**38M MT** Jul, record tier — ⚠️ NOAA SIR band unretrievable since 7/21 | 🟠 |

### Y0 · OWED row D (10/29 am)
| D | **Warrantability spread = DOCKET L227 leg (a).** Instrument named 10/21: statewide condo **FINANCED closed sales (closed − cash, FL Realtors monthly) YoY vs SF financed YoY — units, never share.** Sep (first partial month): condo financed **3,414, −5.3%** vs SF **14,794, −3.7%**; cash share condo 52.4% vs 49.9%, SF 28.0% vs 27.8%. ⚠️ Rival (high-end cash surge: condo avg +8.6% vs median −1.8%) moves the SHARE the same way — read the financed UNITS. + count FL associations with >$50K/unit master deductible · ⭐ **This is the instrument PROME ACTIVE_DECISIONS row 7 waits on ("does the GSE financing channel do what the credit channel did not?")** | **FL Realtors October release Mon 2026-11-16** (first FULL month; November ~mid-Dec confirms) | first partial read, ungraded |

### Y0 · OWED row N (10/29 am)
| N | Bank rail re-test — REGINALD frozen frame (BKU/SSB/AMTB/SBCF), all four Q3 8-Ks printed; **REGINALD 10/28: every read cell HOLDS, aggregate PROVISIONAL until the 10-Qs**; FL-resi sub-read = handoff to D; CORAL greps the four 10-Qs for condo/association disclosure when filed | **10-Qs ~11/14** | NOT met, NOT armed |

### Y0 · OWED row U (closed 10/29 pm — Citizens 9/30 month-end read)
| U | Citizens **9/30 month-end + county file** — NOT-YET-PUBLISHED at 10/9 (404; 8/31 posted 9/8). Carries the September takeout round — read ex-round (⚠️ round size carried as 10,250 in the PIF row history and 10,210 here — reconcile at the primary); weekly 254,736 at 10/2 is suspension-free (binding suspended from 10/7) | **~mid-Oct** | dated |

### Y0 · OWED row Z (10/29 am)
| Z | 🌀 **Isaias observables:** OIR claims **46,509 / ~$582M at 10/15 (PRESS-relayed; OIR page unread)** · ✅ **FEMA: DR-4955-FL 10/27 — PA A–G 15/15 requested counties, IA 0/8, HM not designated, cost share unpublished (OpenFEMA rundate 10/29 04:08Z; FEMA disaster page: no release; Federal Register: no notice at 00:09 ET 10/29)** · Citizens claims/PIF · modeler estimates (AEOLUS: $1–4.5bn) · NFIP claims across **12/11** · Trepp $3.27B = FL securitized CRE debt in the modelled path, NOT damage (SIG-W-20261027-069) | FR DR-4955 notice (cost share; any IA/HM amendment); rest ~late Nov | PARTIAL |

### Y0 · OWED row AB (10/29 am)
| AB | ⭐ **L784 FEMA cost shift and Florida** (`research/2026-10-21_L784_fema-cost-shift-florida.md` § 7 = 10/29 update): (1) ✅ FEMA decided 10/27 — **APPROVED** (PA 15/15), IA none, HM none, cost share UNKNOWN ⇒ the "deny" branch did not fire · (2) ✅ FHCF October (dated 10/22): **$22.26B vs $17B**; 2027-28 **$24.13B / $13.61B** · (3) 11/3 Amendment 3 + HJR 5019 (calendar) · (4) Federal Register FEMA notices weekly to ~4/20/27, first the DR-4955 notice · **PENDING-AEOLUS** (satellites + carry ack) and **PENDING-SHADE** (bond holders) — both 10/21 packets still unconsumed in their inboxes; neither desk has run since | FR DR-4955 notice; 11/3 | OPEN |

### Y0 · OWED footer "Closed" line (10/29 am)
*Closed 10/29: Q · Y · AA (rows → § X0). Closed 9/28: E · G · H · Q · T · R · P's 9/30 date — evidence → `STATUS_DETAIL.md` § 2026-09-28 and § P. · Rotated 10/9 (H2 · I · S, verbatim) → § T0.*

### Y0 · BOTTOM LINE paragraph (10/29 00:13)
**10/29: Washington paid for Isaias's public cleanup, and not — so far — for households.** FEMA approved Florida's request as a major disaster on 10/27 (DR-4955-FL), twelve days after the ask: debris removal, emergency work and public repairs are federally backed in all 15 Panhandle and Big Bend counties requested. Aid to individual homeowners in the eight counties requested was not granted (it can still be added by amendment), hazard-mitigation money was not designated, and the federal cost share is not yet published. So the first Florida test of the "states should carry more" posture came back as an approval on the public side — the costly outcome, a denial, did not happen — with the household leg the open piece. ⚠️ A rival reading for the missing household aid is that FEMA judged uninsured home damage too small under its normal factors (insured Florida claims were ~$582M at 10/15), so the gap is not yet evidence of the posture. The hurricane fund is stronger than in May: $22.26B to pay against a $17B maximum, and $24.13B for next season if nothing else hits this year (FHCF, 10/22). The MSI supply-side leg stays 🟠 (reading #11: four of five metros above 6.00, Cape Coral 5.89). Bank rail NOT met, NOT armed (REGINALD: every read Q3 cell holds; final at the 10-Qs). ⛔ A supply-side or federal-aid observation is not a Florida all-clear; overall 🟠 unchanged.

### Y0 · BOTTOM LINE "What would change the read" (10/29 am)
**What would change the read:** the Federal Register notice for DR-4955 shows a cost share below 75% (posture binding) · an IA amendment, or the window passing without one · October FL Realtors (11/16): financed condo units falling faster than SF by a wider margin = first real GSE-channel evidence · REGINALD's frame at ≥2-of-4 TRANSMITS at the 10-Qs · Cape Coral back above 6.00 with the other four held (re-fire clock starts) · Amendment 3 on 11/3.

### Y0 · BOTTOM LINE "Next" (10/29 am)
**Next (dates → `CALENDAR.md`):** FR notice for DR-4955 · **Nov 3** Amendment 3 + HJR 5019 · **Nov 5** MSI reading #12 · BKU/SBCF 10-Qs ~11/14 · **Nov 15** falsify grade · **Nov 16** FL Realtors Oct (GSE instrument) · Citizens 9/30 month-end (still owed) · **Dec 11** NFIP. *Earlier bottom lines rotated verbatim → § X0 / § W0 / § V0 / § U0 / § T0.*


## Z. 2026-10-29 (Thu, 15:21–15:28 ET) — coral-1029c9: PROME prome-5c C9 commission (Will 15:21 ET "1 and 2 yes") — five reads — evidence

### Z1. Citizens 10/23 weekly drop — MECHANISM ESTABLISHED (PRIMARY)
Citizens "2026 Stats" — Policies Assumed in 2026 by Company Name and Policy Type (`citizensfla.com/documents/20702/29465645/2026+Stats.pdf`, Last-Modified 2026-10-26 19:50 GMT, "Data as of: 10/20/2026"; linked from /depopulation-resources; read with pdftotext -layout). **10/20/26 assumption: PR-M 27,177 + PR-W 10,337 = 37,514** (by company: American Integrity 3,625+1,555 = 5,180 · Slide 22,279+7,552 = 29,831 · Patriot Select 485+498 = 983 · Southern Oak 716+732 = 1,448 · Apex Star 57 · Manatee 15). Cross-checks against CORAL's record: 8/18 = 10,378+1,345 = **11,723** ✓; 9/15 = 10,106+104 = **10,210** personal ✓ (+ commercial 9/22 = 40). YTD 2026 assumed **168,658** (personal 150,431, commercial-lines columns 17,899+…). Personal calendar 2026 (Personal Lines Calendar_Agent.pdf, updated 3/26/26): assumptions remaining **11/17/2026, 12/15/2026**.
Arithmetic: 9/30 month-end 254,836 → 10/23 weekly 216,577 = −38,259; less 37,514 ⇒ **residual ≈ −745 in 23 days** (≈ −970/30d, in line with the Aug–Sep ex-round run). ⚠️ Mixed basis (month-end vs weekly headline; the 10/2 weekly sat 100 below the 9/30 month-end). **Reading:** depopulation (private carriers assuming policies), not an improvement in underlying risk and not household flight. 13a: rival (binding suspension since 10/7) is bounded to the ~−745 residual.

### Z2. OIR Isaias catastrophe claims (PRIMARY) — `floir.gov/home/hurricane-isaias`, "Data as of October 27, 2026" (read 15:2x ET 10/29)
| Line | Claims | Incurred $ | % closed |
|---|---:|---:|---:|
| Residential property (total) | 52,133 | $599,914,909 | 42.6% |
| — Homeowners | 44,426 | $512,341,381 | 44.3% |
| — Dwelling | 5,710 | $66,056,352 | 33.3% |
| — Mobile homeowners | 1,618 | $17,758,142 | 37.1% |
| Commercial residential (condo/HOA associations) | 379 | $3,759,034 | 4.0% |
| Commercial property | 1,920 | $19,156,559 | 11.8% |
| Private flood | 108 | $211,496 | 13.9% |
| Business interruption | 29 | $700,037 | 27.6% |
| Private passenger auto | 6,765 | $21,720,199 | 30.2% |
| Commercial auto | 142 | $780,502 | 17.6% |
| All other lines | 1,198 | $9,721,287 | 10.4% |
| **Total** | **62,295** | **$652,204,988** | **39.5%** |
Status split: open with payment 4,292 · open without payment 33,368 · closed with payment 9,293 · closed without payment 15,342 (below deductible 4,040; no flood coverage 220; exclusions/no policy 1,242; administrative 9,837). Top counties: Santa Rosa 29,463 · Escambia 19,274 · Okaloosa 5,859 · Walton 2,349 · Bay 2,259 (county table total 62,294 vs line table 62,295 — 1-claim internal discrepancy, logged). Replaces the PRESS figure (46,509 / ~$582M at 10/15; ~55,000 at 10/25). Development day 18 after the 10/9 landfall. Compare Sally 2020 $577M at 40 d (§ T6) — Isaias is already above it at day 18. Still inside Citizens' ~$0.84B retention only if Citizens' share is below that (Citizens' own Isaias loss not published).

### Z3. Bankruptcy by county — AOUSC F-5A, 12 months to 9/30/26 vs 9/30/25 (PRIMARY)
Tables `bf_f5a_0930.2026.xlsx` / `bf_f5a_0930.2025.xlsx` (uscourts.gov, page title "Table F-5A— Bankruptcy Filings (September 30, 2026)"); copies saved to `tools/bkcy/f5a/` with `cut.py`. Perimeter: rows under district headers FL,M and FL,S with a Florida county code not asterisked (= FL residents filing in their home district); Census V2025 county population. Cross-check: F-5A FL-resident Ch.7 33,916 vs F-2 district Ch.7 34,020 (99.7%). Size filter for rankings: county population ≥100,000 (n=31), to keep small-count noise out.

```
M.D.+S.D. FL-resident Ch.7 (F-5A, 44 counties): 33,916 vs 27,440 = +23.6% ; 158.3/100k (pop V2025 21,427,976)
All chapters same perimeter: 48,223 vs 39,760 = +21.3%

Top 5 by Ch.7 rate (counties pop>=100k, n=31):
  OSCEOLA      FL,M   246.4/100k  Ch7 1,187 (+28.5% YoY)
  POLK         FL,M   233.8/100k  Ch7 2,045 (+30.6% YoY)
  HERNANDO     FL,M   229.1/100k  Ch7 508 (+23.0% YoY)
  FLAGLER      FL,M   221.6/100k  Ch7 311 (+50.2% YoY)
  VOLUSIA      FL,M   206.6/100k  Ch7 1,253 (+19.4% YoY)
Top 5 by Ch.7 YoY growth (pop>=100k):
  NASSAU       FL,M   +71.6%  Ch7 67->115  107.6/100k
  FLAGLER      FL,M   +50.2%  Ch7 207->311  221.6/100k
  MANATEE      FL,M   +44.2%  Ch7 387->558  119.2/100k
  CLAY         FL,M   +43.0%  Ch7 305->436  182.0/100k
  MARION       FL,M   +42.4%  Ch7 451->642  145.0/100k
Bottom 3 by growth (pop>=100k):
  HIGHLANDS    FL,S   -16.4%  Ch7 110->92
  MIAMI-DADE   FL,S   +12.7%  Ch7 4,320->4,867
  MARTIN       FL,S   +15.1%  Ch7 93->107

Breadth (pop>=100k, n=31): rising 30 · >+20% 24 · >+30% 11 · median +26.1%
Breadth (all 44): rising 38 · >+20% 28 · median +23.1%
FL,M Ch.7 FL-res 18,903->23,949 +26.7%
FL,S Ch.7 FL-res 8,537->9,967 +16.8%
Share of the Ch.7 increase, top 5 counties by absolute increase:
  MIAMI-DADE   +547 (8.4% of +6,476); pop share 13.1%
  HILLSBOROUGH +540 (8.3% of +6,476); pop share 7.3%
  POLK         +479 (7.4% of +6,476); pop share 4.1%
  ORANGE       +455 (7.0% of +6,476); pop share 7.1%
  BROWARD      +405 (6.3% of +6,476); pop share 9.4%

Condo/MSI metros:
  LEE          FL,M  179.4/100k  +34.4%  Ch7 1,169->1,571
  CHARLOTTE    FL,M  134.9/100k  +20.6%  Ch7 243->293
  SARASOTA     FL,M  119.0/100k  +30.1%  Ch7 439->571
  COLLIER      FL,M   97.1/100k  +27.4%  Ch7 318->405
  PINELLAS     FL,M  141.5/100k  +22.1%  Ch7 1,099->1,342
  HILLSBOROUGH FL,M  181.9/100k  +23.2%  Ch7 2,323->2,863
  POLK         FL,M  233.8/100k  +30.6%  Ch7 1,566->2,045
  PALM BEACH   FL,S   88.0/100k  +25.9%  Ch7 1,102->1,387
  BROWARD      FL,S  135.3/100k  +17.5%  Ch7 2,320->2,725
  MIAMI-DADE   FL,S  173.7/100k  +12.7%  Ch7 4,320->4,867
  ORANGE       FL,M  175.4/100k  +20.4%  Ch7 2,225->2,680
```
**Broad, not concentrated:** 30 of 31 large counties rising (only Highlands falls), 24 above +20%, median +26.1%; the five largest absolute increases (Miami-Dade, Hillsborough, Polk, Orange, Broward) carry 37.4% of the +6,476 increase vs 41.0% of population. **Geography:** Middle District (Central/NE/SW FL) +26.7% vs Southern (SE FL) +16.8%; highest rates in inland Central FL (Osceola, Polk, Hernando) — the Lakeland MSI metro (Polk) is #2 by rate. SE-FL condo coast is lower-rate and slower (Palm Beach 88/100k +25.9%, Broward 135 +17.5%, Miami-Dade 174 +12.7%). 13a: no cause asserted — household-strain rivals (cost of living, insurance, assessments, consumer credit) all predict broad growth; this cut cannot separate them.

### Z4. Passed hearings — outcomes NOT READ (free access blocked)
| Case | Hearing | Attempt (10/29 15:2x ET) | Result |
|---|---|---|---|
| Dockside at Ventura, MDFL 6:25-bk-04636-GER | 10/27 2:30 PM, fee app #214 | CourtListener docket 70916225 → 403 (curl + WebFetch); API needs auth; InfoRuptcy 403; PacerMonitor main case not indexed (adversary 6:24-cv-00777 page only, "last updated 10/28") | UNKNOWN. Next known date: **11/17 9:30 AM** PI hearing in adversary 6:26-ap-156 (CALENDAR) |
| Grande Isle Towers, MDFL 2:26-bk-00951-FMR | 10/21, Stoploss motion to dismiss | InfoRuptcy 403; no PacerMonitor page | UNKNOWN; InfoRuptcy header (search snippet) shows last filing 10/08/2026 — the hearing may have been continued or not docketed there |
| Brightline (FIHPNP LLC), D.N.J. 26-20876 | 10/29 10:00 AM, final hearing on first-day interim orders | Stretto case page: hearing listed as scheduled; October omnibus (same time) CANCELLED; docket is script-loaded; no press found | UNKNOWN; next: **11/19 11:00 AM** November omnibus |
PACER would answer all three at ~$0.10/page; not used (commission is $0). Proposal option for Will via PROME: a ≤$5 PACER read of three docket reports.

### Z5. Federal Register — DR-4955-FL (L784 daily leg)
15:26 ET 10/29: FR API term 4955 + FEMA = 3 documents, all unrelated (2012 flood-elevation doc no. 2012-4955; 1996/97 hotel lists) ⇒ **no DR-4955 notice**; public-inspection current list 123 documents, none FEMA. OpenFEMA rundate 19:26Z: lastRefresh 19:08Z, IA False, HM False (unchanged).

## Z0. STATUS hot-surface blocks — ROTATED 2026-10-29 15:27 ET (coral-1029c9). Verbatim. State disagreement ⇒ STATUS wins.

### Z0 · STATUS header (14:59 ET)
**Last Updated:** 2026-10-29 14:59 ET (Thu, **coral-1029pm**, PROME prome-5c catch-up on Will's word 14:52 ET): ⭐ **DOCKET L784 — AEOLUS and SHADE cells in hand:** carry split ACKED; satellite cuts = NOAA GeoXO, **no Florida dollar figure before 2032**; at two PE-owned life insurers **FHCF bonds $0 · Citizens bonds $0**, FL munis <0.1% of assets (market-wide holders UNKNOWN). **DR-4955-FL unchanged** (PA 15/15, IA 0/8, HM none; no Federal Register notice, cost share unpublished, 14:5x ET). **Bankruptcy, 12 mo to 9/30: 225.9/100k, +21.3% YoY, 1.256× US (widening).** **Citizens 9/30 month-end 254,836 (≈ −1,145 ex-round); weekly 216,577 at 10/23 (−38,259, mechanism unverified).** **FMHPI FL revised: Jul +1.68% → +0.74%; Aug +1.08%.** King tide: hurricane-class water on the SE-FL coast, NWS warnings live, no declaration found. **MSI: no new reading — latest is #11 (data date 10/27); next Parcl build expected ~11/4.** Inbox 4/4 drained. Prior header (00:13 ET) → § Y0.

### Z0 · Dashboard row "Citizens policies in force" (14:59 ET)
| Citizens policies in force | **254,836 (9/30 month-end, excl. takeouts; run 10/5)** — −11,395 m/m; less the 9/15 round (**10,250 total = 10,210 personal + 40 commercial** — the two carried figures reconcile) ⇒ **≈ −1,145 ex-round** (personal ≈ −951). Condo-assoc layer CR-M 571→511, CR-W 1,206→1,128 (round share unknown). ⭐ **Weekly 216,577 at 10/23 = −38,259 in ~3 weeks — mechanism UNVERIFIED** (an October takeout round would fit the 8/18 + 9/15 pattern; none found at the primary; binding suspended statewide since 10/7 also stops new writes). Panhandle HU-Warning 5: 8,327 PIF / $3.30B (8/31) → § T3 | 🟠 |

### Z0 · Dashboard row "Bankruptcy" (14:59 ET)
| **Bankruptcy (instrument built 9/28)** | **M.D.+S.D. 225.9/100k, +21.3% YoY (12 mo to 9/30/26; AOUSC F-2 read 10/29)**; US 179.9, +11.5%; FL/US **1.256×** (6/30: 1.231×) widening. Criterion-5 leg A: prior-four max +21.9% ⇒ 0.6pp below ⇒ **not fading**. Growth-warning rule (>20% YoY 🟠) unchanged, not validated; level trigger RETIRED 9/28 (WQ-322) | 🟠 canary |

### Z0 · Dashboard row "Hurricane season 2026" (14:59 ET)
| Hurricane season 2026 | ⭐ **Isaias — first FL landfall of 2026: near Destin (Okaloosa), 8:30 PM CDT 10/9, 105 mph, 971 mb** (NHC TCU; Cat 2 + C1 NOT FIRED = AEOLUS KB-AEO-189). **FL insured: ~55,000 claims at 10/25; $ still ~$582M at 10/15** (OIR via Beinsure, PRESS-relayed; AEOLUS carries the industry modelled $1–4.5bn). ✅ **DR-4955-FL declared 10/27 (request 10/15): PA A–G in all 15 requested counties, IA in none of 8, HM not designated, cost share unpublished (OpenFEMA re-read 18:54Z 10/29: flags unchanged; no FR notice)** → L784 § 7. Held 🟡: Panhandle, outside the condo metros; re-grade on claims data → § T | 🟡 |

### Z0 · OWED row Z (14:59 ET)
| Z | 🌀 **Isaias observables:** OIR claims **~55,000 at 10/25; $ ~$582M at 10/15 (PRESS-relayed; OIR page unread)** · ✅ **FEMA: DR-4955-FL 10/27 — PA A–G 15/15 requested counties, IA 0/8, HM not designated, cost share unpublished (OpenFEMA rundate 10/29 04:08Z; FEMA disaster page: no release; Federal Register: no notice at 00:09 or 14:5x ET 10/29; OpenFEMA re-read 18:54Z, flags unchanged)** · Citizens claims/PIF · modeler estimates (AEOLUS: $1–4.5bn) · NFIP claims across **12/11** · Trepp $3.27B = FL securitized CRE debt in the modelled path, NOT damage (SIG-W-20261027-069) | FR DR-4955 notice (cost share; any IA/HM amendment); rest ~late Nov | PARTIAL |

### Z0 · OWED row AB (14:59 ET)
| AB | ⭐ **L784 FEMA cost shift and Florida** (`research/2026-10-21_L784_fema-cost-shift-florida.md` § 8 = 10/29 pm update): (1) ✅ FEMA decided 10/27 — **APPROVED** (PA 15/15), IA none, HM none · (2) ✅ FHCF October $22.26B vs $17B · (3) ✅ **AEOLUS** carry split ACKED; satellites = GeoXO, no FL $ before 2032 · (4) ✅ **SHADE** FHCF $0 / Citizens $0 at two PE-owned insurers; market-wide holders UNKNOWN · **Remains for 11/03:** FR DR-4955 notice (cost share) · IA amendment or denial (appeal ~11/26, INFERRED) · 11/3 ballot (certified ~11/4) · OIR page at the primary | **due 11/03** | OPEN — peer cells closed |

### Z0 · BOTTOM LINE paragraph (14:59 ET)
**10/29 pm: the FEMA question is down to three dated items, and the household-stress gauges kept rising.** Both peer answers are in: weather-satellite cuts put no Florida dollar figure on the 2027 season, and at the two private-equity-owned life insurers SHADE can read there are no hurricane-fund or Citizens bonds, so nothing shows that buyer class absorbing post-storm borrowing (the wider market is unknown). FEMA's Isaias approval is unchanged — public cleanup funded, no household aid, cost share unpublished. Separately, Florida's bankruptcy filings ran **+21.3% in the year to September, 225.9 per 100,000, now 1.26× the US rate and still widening** — the household-strain canary is not fading. Citizens kept shrinking (254,836 at 9/30; an unexplained −38,000 to 10/23 that needs its cause before any reading). ⚠️ The single-family price index was revised down (July +1.68% → +0.74%; August +1.08%) — prices still rise, more slowly than carried. A king tide pushed record water onto the Southeast Florida condo coast with no storm; no damage tally or declaration found yet. MSI leg 🟠 (no new reading since #11). Bank rail NOT met, NOT armed; no Q3 10-Q filed. ⛔ None of this is a bank-loss signal; overall 🟠 unchanged.

### Z0 · BOTTOM LINE "What would change the read" (14:59 ET)
**What would change the read:** the mechanism of Citizens' −38,259 (10/2→10/23): a takeout round = depopulation, anything else = a new fact · the Federal Register notice for DR-4955 shows a cost share below 75% (posture binding) · an IA amendment, or the window passing without one · October FL Realtors (11/16): financed condo units falling faster than SF by a wider margin = first real GSE-channel evidence · REGINALD's frame at ≥2-of-4 TRANSMITS at the 10-Qs · Cape Coral back above 6.00 with the other four held (re-fire clock starts) · Amendment 3 on 11/3.


## AA0. STATUS hot-surface blocks — ROTATED 2026-10-29 19:50 ET (coral-1029h, read-cap housekeeping). Verbatim, unedited. State disagreement ⇒ STATUS wins.

### AA0 · STATUS header (15:27 ET)

**Last Updated:** 2026-10-29 15:27 ET (Thu, **coral-1029c9**, PROME prome-5c C9 commission, Will 15:21 ET "1 and 2 yes"): ⭐ **Citizens' 10/23 drop EXPLAINED — the 10/20 takeout round moved 37,514 personal policies (PR-M 27,177 + PR-W 10,337; Citizens 2026 Stats, data as of 10/20) ⇒ residual ≈ −745 in 23 days; depopulation, not improvement or flight.** **OIR Isaias at the primary (data as of 10/27): 62,295 claims, $652.2M insured** (replaces the press $582M at 10/15). **Bankruptcy by county (F-5A, 12 mo to 9/30): Ch.7 +23.6% across 44 counties; broad — 30 of 31 large counties rising, median +26.1%; Central FL leads (Middle +26.7% vs Southern +16.8%).** Hearings 10/21 · 10/27 · 10/29: outcomes NOT readable free (403 / script-loaded; PACER not used, $0 commission). FR DR-4955: none at 15:26 ET. Prior header (14:59 ET) → § Z0.

### AA0 · File map line

**File map (read-cap split 2026-09-02; rotated 2026-09-28):** **`STATUS.md`** = state, colours, live levels, every owed action (boot-read whole) · **`STATUS_DETAIL.md`** = evidence rows, sources, vintages, basis caveats — **§ "2026-09-28 session evidence"** for today; § "2026-09-13 STATUS hot-surface blocks — ROTATED" holds the 9/13 blocks verbatim (crc `5ff2d9aa`) · **`archive/STATUS_SESSIONS_20260721-20260823.md`** = session narrative 7/17→8/23. **State disagreement ⇒ this file wins; provenance disagreement ⇒ `STATUS_DETAIL.md` wins; either is a defect to fix.** · **`TRADE.md`** = DECLARED FLAT (9/28) · **`tools/bkcy/`** = bankruptcy instrument.

### AA0 · Dashboard row "MSI supply-side leg"

| **🟠 MSI supply-side leg** | **Reading #11 (Parcl data date 10/27; tile build 2026-10-28T09:11Z) — first on the CURRENT series (WQ-475 A): 4-of-5 > 6.00** — Tampa **7.27** · Punta Gorda 6.27 · North Port 6.30 · Lakeland 6.27; **Cape Coral 5.89** (below 6.00 on every day 10/16→10/27 of this build) ⇒ re-fire reading fails, clock at zero; stand-down N/A (leg 🟠). ⚠️ The series revises trailing days (#10's date 10/20 now reads Cape Coral 5.93, Tampa 7.24) — a revision is a new fact, not a re-grade (WQ-475 (c)); #10 stands. Letter → OQ §A / §A2; evidence § X1 | 🟠 |

### AA0 · Dashboard row "Condo inventory (metro)"

| Condo inventory (metro) | Miami-Dade **12.3 mo (Sep)** — median $417,090 −0.69% · inventory 11,706 −7.24% · sales 909 vs 904 · contract 67d vs 75d · cash 49.4% (MIAMI REALTORS 10/16, via HOMER, re-read at primary 10/21; Aug 12.1 as published, no MoM inference) · Broward **9.9** · Palm Beach **6.7** (Aug, not refreshed) — ⚠️ PB's prior 8.2 (Apr) basis unverified, no trend asserted | 🟠 |

### AA0 · Dashboard row "Redfin sellers-vs-buyers"

| **Redfin sellers-vs-buyers (Sep, modelled buyers; snapshot 10/07)** | Miami **158.9%, #1 of 50, +37.1pp YoY**, condo-led, on **modelled buyers −25.0%** vs actual pendings −2.7% / closings −3.6%. ⭐ **Refuter checked 10/21: MIAMI REALTORS Sept Miami-Dade CONDO sales +1% (909 vs 904) ⇒ the −25% is NOT corroborated** (perimeter: condo leg vs Redfin all-residential) ⇒ Miami #1 = model swing. Orlando uncorroborated 2nd month → § U4 | 🟠 |

### AA0 · Dashboard row "Citizens policies in force"

| Citizens policies in force | **254,836 (9/30 month-end, excl. takeouts; run 10/5)** — −11,395 m/m; less the 9/15 round (**10,250 total = 10,210 personal + 40 commercial** — the two carried figures reconcile) ⇒ **≈ −1,145 ex-round** (personal ≈ −951). Condo-assoc layer CR-M 571→511, CR-W 1,206→1,128 (round share unknown). ⭐ **Weekly 216,577 at 10/23 = −38,259 — EXPLAINED: 10/20 takeout round 37,514 personal (PR-M 27,177 · PR-W 10,337; Slide 29,831, American Integrity 5,180; Citizens "2026 Stats" data as of 10/20) ⇒ residual ≈ −745 in 23 days.** 2026 takeouts YTD 168,658 (personal 150,431). Panhandle HU-Warning 5: 8,327 PIF / $3.30B (8/31) → § T3 | 🟠 |

### AA0 · Dashboard row "Bankruptcy"

| **Bankruptcy (instrument built 9/28)** | **M.D.+S.D. 225.9/100k, +21.3% YoY (12 mo to 9/30/26; AOUSC F-2 read 10/29)**; US 179.9, +11.5%; FL/US **1.256×** (6/30: 1.231×) widening. Criterion-5 leg A: prior-four max +21.9% ⇒ 0.6pp below ⇒ **not fading**. **County cut (F-5A, Ch.7, FL residents, 44 counties): 33,916, +23.6%, 158.3/100k; BROAD — 30 of 31 counties ≥100k rising, 24 >+20%, median +26.1%; Middle +26.7% vs Southern +16.8%. Highest rates: Osceola 246 · Polk 234 · Hernando 229 · Flagler 222 · Volusia 207/100k** (§ Z3). Growth-warning rule (>20% YoY 🟠) unchanged, not validated; level trigger RETIRED 9/28 (WQ-322) | 🟠 canary |

### AA0 · Dashboard row "Hurricane season 2026"

| Hurricane season 2026 | ⭐ **Isaias — first FL landfall of 2026: near Destin (Okaloosa), 8:30 PM CDT 10/9, 105 mph, 971 mb** (NHC TCU; Cat 2 + C1 NOT FIRED = AEOLUS KB-AEO-189). **FL insured: 62,295 claims / $652.2M at 10/27 (OIR page, PRIMARY; residential $599.9M; condo-assoc commercial residential 379 claims / $3.8M; 39.5% closed)** ( AEOLUS carries the industry modelled $1–4.5bn). ✅ **DR-4955-FL declared 10/27 (request 10/15): PA A–G in all 15 requested counties, IA in none of 8, HM not designated, cost share unpublished (OpenFEMA re-read 18:54Z 10/29: flags unchanged; no FR notice)** → L784 § 7. Held 🟡: Panhandle, outside the condo metros; re-grade on claims data → § T | 🟡 |

### AA0 · Dashboard row "Coastal flooding — king tide"

| Coastal flooding — king tide (10/25–10/29) | Gauge levels are AEOLUS's: Lake Worth Pier record monthly max 10/27; Key West and Virginia Key #3 on record — hurricane-class water, no hurricane. **CORAL impact read 14:54 ET 10/29:** NWS Coastal Flood Warnings Keys (to 10/30) and NE FL (to 10/31); Advisories Palm Beach/Broward/Miami-Dade (to 10/30 20:00). **No local emergency declaration or damage tally found**; NFIP/Citizens event claims not observable. Descriptive, no threshold → VX coastal row, KB ML-CORAL-127 | 🟡 |

### AA0 · Pillar row "Tourism/snowbird (8)"

| **Tourism/snowbird (8)** | MARCO-owned. FL airport demand **CONFOUNDED** (Spirit's liquidation). ⛔ **"MIA is the clean tell" WITHDRAWN** — MIA also carried Spirit service in 2025 and May 2026 (MARCO 10/25 owner sweep; SIG-W-20261029-004, COR-20261029-04). One number = MARCO's: **MIA Sep −1.82% YoY (2-yr −5.85%) after Aug −5.69% ⇒ MARCO's MIA-2-consecutive trigger MET, mechanism CONFOUNDED** (MARCO STATUS 10/28). Canadian Aug return trips 2-yr **−26.63%**, shallowest since Nov-25 | 🟠 |

### AA0 · Pillar row "CRE (4)"

| **CRE (4)** | Broward MF (10/1): stabilized occupancy **94.2%** (C&W Q2) — **rents are the soft spot** (effective −1.5% YoY, Class A −2.2%) under record supply (§ R7). CREED (Trepp **Sept**, primary-read 10/21): **zero FL assets named — 4th straight cycle** (⚠️ the $436.9M Starwood 5-mall portfolio is unnamed, a FL mall inside it is not excluded); CREED ledger now carries Pembroke Lakes Mall ($260M SASB, SS since 3/1/25; 9/30 foreclosure UNVERIFIED — CORAL owed) and Wymore 360 citing CORAL as owner; Columbus Center = closed 2025 receiver sale (§ R2). Wymore 360 (Altamonte Springs MF, $33M CMBS) in special servicing, foreclosure strategy (KB ML-CORAL-108). Feed thin — ⛔ no 🟢 on "the feed landed" | 🟡 |

### AA0 · Pillar row "FL banks (6)"

| **FL banks (6)** | Rail **NOT met, NOT armed** (Q2 7-of-7 benign). **Q3 (REGINALD STATUS 10/28): FL frame — every read 8-K cell HOLDS at all four names (BKU · SSB · AMTB · SBCF); aggregate PROVISIONAL until the 10-Qs (~11/14).** CORAL grep of BKU/SSB EX-99.1 (10/21): 0 hits condo / association / homeowner / hurricane. 10/28 closes (fetch.py, pulled 00:11 ET 10/29): SSB $104.95 · SBCF $32.78 · BKU $42.81 · VLY $14.10 · USCB $19.92 · AMTB $29.65 · KRE $72.11 (⛔ re-pull before citing) | 🟡 |

### AA0 · Pillar row "State fiscal (9)"

| **State fiscal (9)** | **Amendment 3 on ballot (No. 3), Branch A ⇒ "leaning FAIL"**; ~−$4.9B FY27-28 local revenue if it passes. ⭐ **FEMA cost shift (L784, 10/21):** reserves **$16.2B FY26-27** (unallocated GR $11,045.0M · BSF $4,988.3M at its 10% cap · EPR Fund **$163.1M at 9/1**; LRFO 2026) — state absorbs a 2024-type season's added share (≤$0.65B admin path; +$0.86B if Congress cuts the floor to 50%); **the first-dollar EPR account and the counties carrying the local match are the soft spot**. ✅ **First test (10/27): DR-4955-FL approved — federal PA flows to all 15 requested counties; household IA not granted; cost share unpublished.** HJR 5019 (BSF cap 10%→25%) also on the 11/3 ballot | 🟠 |

### AA0 · FL BANK EXPOSURE paragraph

**Rail NOT met, NOT armed** — Q2 **7-of-7 benign**, sync **0-of-≥2**; SBCF's nonaccrual tell falsified; REGINALD 10-Q close **4-of-4 REVERT**; CRE criticized = rate-shock **reclassification, not realized loss**; **zero association disclosure in any release = the wire is structurally unobservable.** Next re-test **Q3, BKU 10/21 first**. Avidia/USCB baseline → § M. **10/9 Isaias:** watchlist OUTSIDE the landfall zone (CCBG 1.68% of deposits in the 5 Hurricane-Warning counties, SSB 0.32%, rest 0; FDIC SOD 6/30/26); the Panhandle franchise = Gulf Coast regionals TRMK 8.90% · HWC 7.75% · SFBS 5.45% (REGINALD perimeter) → § T4.

### AA0 · OQ §A "State" paragraph

**State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). **Reading #11 — first on the CURRENT series (WQ-475 A): Parcl data date 2026-10-27 (one build carrying all five: metrics tile `20261028T091143Z`, bundles `20261028T091452Z`; pulled 00:10 ET 10/29): Tampa 7.27 · Punta Gorda 6.27 · North Port 6.30 · Cape Coral 5.89 · Lakeland 6.27 ⇒ 4-of-5 > 6.00 ⇒ re-fire reading fails (clock at zero); stand-down N/A — no rule applies.** Cape Coral sits below 6.00 on every day 10/16→10/27 of this build (low 5.88 on 10/24). The build revises trailing days — #10's data date 10/20 now reads Tampa 7.24 · PG 6.32 · NP 6.37 · CC 5.93 · Lak 6.18 (recorded 7.22 / 6.31 / 6.35 / 5.88 / 6.16); per WQ-475 (c) a revision is a new fact and #10 stands as recorded; the #10 grade is the same on both vintages (Cape Coral < 6.00). **Next reading by 2026-11-05.** Prior paragraph → § X0; pull evidence § X1.

### AA0 · OQ §A2 "Consequence" line

Consequence: readings #1–#10 stay as recorded; the current series' history (all five > 6.00 on 8/1–10/14) is a recorded fact, not a grade. PROME's GATES state cell carries the ruling (22:4x ET). L227 leg (a) got no pre-registered rule from this word — CORAL may propose one with threshold and basis (not proposed tonight). Evidence for the discontinuity → § V1; prior open-ask paragraph verbatim → § W0.

### AA0 · OWED row D

| D | **Warrantability spread = DOCKET L227 leg (a).** Instrument named 10/21: statewide condo **FINANCED closed sales (closed − cash, FL Realtors monthly) YoY vs SF financed YoY — units, never share.** Sep (first partial month): condo financed **3,414, −5.3%** vs SF **14,794, −3.7%**; cash share condo 52.4% vs 49.9%, SF 28.0% vs 27.8%. ⚠️ Rival (high-end cash surge: condo avg +8.6% vs median −1.8%) moves the SHARE the same way — read the financed UNITS. + count FL associations with >$50K/unit master deductible · ⭐ **This is the instrument PROME ACTIVE_DECISIONS row 7 waits on ("does the GSE financing channel do what the credit channel did not?")** | **FL Realtors October release Mon 2026-11-16** (first FULL month; November ~mid-Dec confirms) | first partial read, ungraded · **L227 window (→11/30), 10/29: leg (a) = Sep partial above, next 11/16; leg (b) = row N** |

### AA0 · OWED row N

| N | Bank rail re-test — REGINALD frozen frame (BKU/SSB/AMTB/SBCF), all four Q3 8-Ks printed; **REGINALD 10/28: every read cell HOLDS, aggregate PROVISIONAL until the 10-Qs**; FL-resi sub-read = handoff to D; CORAL greps the four 10-Qs for condo/association disclosure when filed — **none filed at 14:5x ET 10/29** (EDGAR: BKU, SSB, SBCF, AMTB latest 10-Q = Q2) | **10-Qs ~11/14** | NOT met, NOT armed |

### AA0 · OWED row Z

| Z | 🌀 **Isaias observables:** OIR claims **62,295 / $652.2M at 10/27 (OIR page, PRIMARY)** · ✅ **FEMA: DR-4955-FL 10/27 — PA A–G 15/15 requested counties, IA 0/8, HM not designated, cost share unpublished (OpenFEMA rundate 10/29 04:08Z; FEMA disaster page: no release; Federal Register: no notice at 00:09 or 14:5x ET 10/29; OpenFEMA re-read 18:54Z, flags unchanged)** · Citizens claims/PIF · modeler estimates (AEOLUS: $1–4.5bn) · NFIP claims across **12/11** · Trepp $3.27B = FL securitized CRE debt in the modelled path, NOT damage (SIG-W-20261027-069) | FR DR-4955 notice (cost share; any IA/HM amendment); rest ~late Nov | PARTIAL |

### AA0 · OWED row AB

| AB | ⭐ **L784 FEMA cost shift and Florida** (`research/2026-10-21_L784_fema-cost-shift-florida.md` § 8 = 10/29 pm update): (1) ✅ FEMA decided 10/27 — **APPROVED** (PA 15/15), IA none, HM none · (2) ✅ FHCF October $22.26B vs $17B · (3) ✅ **AEOLUS** carry split ACKED; satellites = GeoXO, no FL $ before 2032 · (4) ✅ **SHADE** FHCF $0 / Citizens $0 at two PE-owned insurers; market-wide holders UNKNOWN · **Remains for 11/03:** FR DR-4955 notice (cost share; none at 15:26 ET 10/29) · IA amendment or denial (appeal ~11/26, INFERRED) · 11/3 ballot (certified ~11/4) · ✅ OIR page read (62,295 / $652.2M at 10/27) | **due 11/03** | OPEN — peer cells closed |

### AA0 · BOTTOM LINE paragraph (15:27 ET)

**10/29 pm: the FEMA question is down to three dated items, and the household-stress gauges kept rising.** Both peer answers are in: weather-satellite cuts put no Florida dollar figure on the 2027 season, and at the two private-equity-owned life insurers SHADE can read there are no hurricane-fund or Citizens bonds, so nothing shows that buyer class absorbing post-storm borrowing (the wider market is unknown). FEMA's Isaias approval is unchanged — public cleanup funded, no household aid, cost share unpublished. Separately, Florida's bankruptcy filings ran **+21.3% in the year to September, 225.9 per 100,000, now 1.26× the US rate and still widening** — the household-strain canary is not fading. Citizens kept shrinking (254,836 at 9/30), and the −38,259 to 10/23 is the 10/20 takeout round (37,514) — depopulation, not households leaving. Isaias insured loss is $652.2M at 10/27 (OIR). Bankruptcy growth is broad across counties, led by Central Florida (Osceola, Polk), not the condo coast. ⚠️ The single-family price index was revised down (July +1.68% → +0.74%; August +1.08%) — prices still rise, more slowly than carried. A king tide pushed record water onto the Southeast Florida condo coast with no storm; no damage tally or declaration found yet. MSI leg 🟠 (no new reading since #11). Bank rail NOT met, NOT armed; no Q3 10-Q filed. ⛔ None of this is a bank-loss signal; overall 🟠 unchanged.

### AA0 · BOTTOM LINE "Next"

**Next (dates → `CALENDAR.md`):** FR notice for DR-4955 · **Nov 3** Amendment 3 + HJR 5019 · **Nov 5** MSI reading #12 · BKU/SBCF 10-Qs ~11/14 · **Nov 15** falsify grade · **Nov 16** FL Realtors Oct (GSE instrument) · Citizens October month-end (~mid-Nov; explains the 10/23 drop) · **Dec 11** NFIP. *Earlier bottom lines rotated verbatim → § X0 / § W0 / § V0 / § U0 / § T0.*

### AA0 · Dashboard row "Termination / receivership"

| Termination / receivership | *Biscayne 21* **SETTLED 8/31/26 (press, ~$50M, one anonymous source; court sign-off pending)** ⇒ forced terminations **dearer/slower**; 100%-consent reading stands (cert. declined 10/14/25, not a merits affirmance). Full row → § T0 | 🟡 |

### AA0 · OWED footer "Closed" line (10/29 pm)

*Closed 10/29 pm: U (Citizens 9/30 read; row → § Y0). Closed 10/29: Q · Y · AA (rows → § X0). Closed 9/28: E · G · H · Q · T · R · P's 9/30 date — evidence → `STATUS_DETAIL.md` § 2026-09-28 and § P. · Rotated 10/9 (H2 · I · S, verbatim) → § T0.*

### AA0 · RECONCILE WITH MARCO paragraph (10/29)

**All ✅ ONE number.** Months supply Sept condo 7.7 / SF 4.4 (CORAL) vs MARCO's dated Aug pair 7.7 / 4.3 — no divergence. **10/29: MIA airport figure now MARCO's (Sep −1.82% YoY, trigger MET, mechanism CONFOUNDED); CORAL's withdrawn "clean tell" line → § X0.** Miami-Dade condo Sept = HOMER's packet figures, re-read at the primary 10/21. Canadian-owned FL homes (DEWEY MARCO-DR-1, adopted by MARCO KB-CAN-52) = MARCO's figure; CORAL carries none. Prior paragraph → § X0.

### AA0 · BOTTOM LINE "What would change the read" (15:27 ET)

**What would change the read:**  the Federal Register notice for DR-4955 shows a cost share below 75% (posture binding) · an IA amendment, or the window passing without one · October FL Realtors (11/16): financed condo units falling faster than SF by a wider margin = first real GSE-channel evidence · REGINALD's frame at ≥2-of-4 TRANSMITS at the 10-Qs · Cape Coral back above 6.00 with the other four held (re-fire clock starts) · Amendment 3 on 11/3.

### AA0 · Dashboard row "GSE warrantability"

| GSE warrantability | **PRIMARY-TIER.** Full Review since 8/3; binding FL constraint = pass/fail inspection + **>$50K/unit master deductible**; an HOA in (or voting on) bankruptcy/receivership ⇒ project **ineligible** (B4-2.1-03). First honest read ~Oct–Nov. Full row → § T0 | 🟠 |

### AA0 · OQ §A2 header line

**A2. ✅ INSTRUMENT BASIS — RULED (Will 2026-10-21 22:46 ET, verbatim "Approve 472 A, 473 A, 474 A, 475 A, 476 A" = WQ-475 option A; PROME packet `inbox/processed/2026-10-21_from-PROME_WQ475-RULED-A.md`). Adopted as CORAL recommended; this is the ruled letter for the identity and series, alongside the amended letter above:**


## AA. 2026-10-29 (Thu, 19:48–19:53 ET) — coral-1029h: housekeeping (Will 19:48 ET "do house keeping now") — evidence

### AA1. Read-cap rotation
STATUS 29,060 B (89% of budget) → 22,760 B (<70%, rule 5 stop 22,785 B). 29 blocks rotated verbatim to § AA0 (first pass crc `06ca2b9c`). **Obligation audit (by duty, not bytes):** every dated duty token (11/3 · 11/4 · 2026-11-05 · 11/14 · 2026-11-15 · 2026-11-16 · 11/26 · 11/30 · mid-Nov · 12/11 · 2027-01-04 · L597 · Wayback · FLDOE · 10/30) present after; the 12 date tokens that left STATUS are historical (10/14/25 cert, 3/1/25 SS start, 10/5 run date, data dates) and live in § AA0.

### AA2. Stale-state sweep (Citizens 10/23 drop explained at 15:27 ET)
Three live-tense instances still read "unexplained": CALENDAR ×2 (row 9/30 "mechanism unverified"; row 10/31 "Explain the … drop"), NEXUS_BRIEF row "Explains the 10/23 weekly". All rewritten to the explained state.

### AA3. COVERAGE.md + FL_BANK_WATCHLIST.md refresh
COVERAGE: all 10 Live-read cells rewritten to the 10/29 STATUS state; old cells → `archive/COVERAGE_ROTATED_20261029.md`; stale live-tense "🔴 supply-side leg FIRED" fixed (leg 🟠 since 9/13); Central-FL bankruptcy bullet added (descriptive). Maturity colours unchanged (no pillar re-vintaged). WATCHLIST: Q3 section from REGINALD STATUS 10/28 (owner-read: AMTB HOLDS final; SSB HOLDS provisional; BKU, SBCF HOLDS pending 10-Q); Q2 tracker → `archive/FL_BANK_WATCHLIST_Q2_ROTATED_20261029.md`.

### AA4. Passed hearings — free retry
CourtListener search API, queries "Dockside at Ventura" · "Grande Isle Towers" · FIHPNP: v4 **HTTP 401** "Authentication credentials were not provided"; v3 **HTTP 403** "Anonymous users don't have permission to access the API." Route needs an account token. Outcomes of 10/21 · 10/27 · 10/29 remain NOT READ; PACER not used.

---

## AB. 2026-11-06 (Fri, 11:05–) — coral-ac: MSI reading #12 · 10-Q read · L784 · Amendment 3 · inbox 18 of 18 (PROME prome-51 Tier-1 wake on Will's word 11:05 ET) — evidence

### AB1. Parcl MSI reading #12 (data date 2026-11-05)
**Route (unchanged, § X1):** `GET …/v1/msi/metrics/session` HTTP 200 11:06 ET → metrics tile `msi-metrics/20261106T100950Z/free/all/msa.json` (`built_at` 2026-11-06T10:09:50Z; Last-Modified 10:12:52 GMT; 927 metros) + bundles `msi-bundles/20261106T101257Z/free/<parcl_id>.json`. Tile summary MSI == each bundle's daily series LAST point, dated **2026-11-05** for all five; tile `context_as_of` 2026-11-05; `as_of_week` 2026-10-26 (weekly series, not this instrument). One build carries all five ⇒ one reading (WQ-475 (a)).

| Metro | **#12 MSI (data 11/05)** | Listings | % cutting | #11 as recorded (data 10/27) | 10/27 in the 11/06 build | 10/20 first print → 10/28 build → 11/06 build |
|---|---:|---:|---:|---:|---:|---:|
| Tampa | **7.22** | 25,765 | 51.5% | 7.27 | 7.32 | 7.22 → 7.24 → 7.29 |
| Punta Gorda | **6.21** | 4,277 | 42.7% | 6.27 | 6.30 | 6.31 → 6.32 → 6.35 |
| North Port | **6.22** | 11,685 | 44.7% | 6.30 | 6.34 | 6.35 → 6.37 → 6.40 |
| Cape Coral | **5.85** | 13,288 | 42.4% | 5.89 | 5.91 | 5.88 → 5.93 → 5.95 |
| Lakeland | **6.31** | 7,982 | 47.4% | 6.27 | 6.29 | 6.16 → 6.18 → 6.21 |

- **Grade (amended letter WQ-241, basis WQ-475 A):** 4-of-5 > 6.00; Cape Coral 5.85 ⇒ **re-fire reading FAILS, clock at zero**; stand-down N/A (leg already 🟠). No rule applies; leg 🟠. Next reading by 2026-11-12.
- **Level facts, this build (8/1→11/5):** Cape Coral ≤ 6.00 on 19 days, 10/18→11/05 unbroken; < 5.90 on four days (11/01, 11/02, 11/04, 11/05); 5.85 is its low of the whole series from 2026-02-01 (high 6.94). Punta Gorda 6.21 is its low since 8/1; North Port 6.22 ties its low. Lakeland is the only metro up on #11. No other metro is ≤ 6.00 on any day.
- **Revision fact, n=2 readings:** all ten recorded first prints of #10 and #11 have since revised UP, by 0.02–0.07. A first print here has so far been the low vintage. Letter unchanged (first build governs; a revision is a new fact). ⚠️ Consequence for any future clock: a first print is conservative against re-fire. No rule change proposed.
- **Inference audit (13a):** no causal claim made. Rivals for a falling Cape Coral MSI (seller pressure easing · listings withdrawn into season · vendor revision of recent days) all lower the statistic; not separated. ⛔ **A falling MSI is not a Florida all-clear and is not bank-transmission evidence** (Will's wake, 11:05 ET). It is one supply-side leg.
- Parcl's tile also carries MSI by segment (condo 5.33–6.93 across the five). Not the graded instrument; not read further.
- Extract: `sources/parcl/parcl_msi_daily_5metros_build20261106T101257Z.csv` (daily 8/1 → 11/5).

### AB2. Florida bank Q3 10-Qs, read at SEC 11/06 (L227 leg (b))
**All seven names of the Q2 surface set have now filed; the carried "~11/14" was an estimate and is retired for these names.**

| Name | Filed | Accession | condo / condominium | HOA / association lending | hurricane / Isaias |
|---|---|---|---:|---|---|
| SSB | 10/30 | 0001193125-26-439976 | 0 | 0 (all hits = legal names, GNMA, lender names) | boilerplate only / 0 |
| CCBG | 10/30 | 0000726601-26-000029 | 0 | 0 (FNMA, GNMA) | boilerplate only / 0 |
| AMTB | 11/03 | 0001734342-26-000088 | 0 | 0 | 0 / 0 |
| SBCF | 11/04 | 0001628280-26-070242 | 0 | 0 | boilerplate only / 0 |
| BKU | 11/05 16:39 ET | 0001504008-26-000091 | 0 | **deposit side only: "Deposits in the HOA vertical totaled $2.4 billion" [9/30; same at 6/30]** | 0 / 0 |
| VLY | 11/05 | 0000714310-26-000049 | 0 | 0 (Fannie, Ginnie, trustee) | 0 / 0 |
| USCB | **11/06** | 0001562762-26-000129 | "Condo residential" + "Condo commercial" table rows only | 0 (only hit = trustee name) | 0 / 0 |

- **USCB, the most condo-wired name:** Condo commercial **$66.252M, 0 past due, 0 non-accrual** [9/30] vs $61.525M [12/31/25]; Condo residential $77.089M, non-accrual $224K. Total non-accrual **$7.689M vs $3.138M** [12/31/25], of which commercial property $5.448M (substandard, 2022 vintage); NPL **0.33% vs 0.14%**; ACL 1.16% flat; multifamily 30-89 $3.813M vs $0. ⚠️ Per the 9/28 finding, "Condo commercial" is a table label, **not** the association book: USCB's 10-Q never sizes association lending, and the $126M / 470+ associations figure (Q1-26) is not refreshed here.
- **Rail read (mine, the frame is REGINALD's):** SBCF, SSB, AMTB final HOLDS (REGINALD 11/05, § 9). **BKU: the primary cell reads over its bar on its face** — CRE 30-59 $0, 60-89 **$21.321M**, 90+ $6.018M [9/30] vs $0 / $0 / $6.084M [6/30]; bar ≥ $15.6M and 60-89 > $0 (the bar ties to this same aging row: 12/31/25 $751K + $14,867K). CRE 90+ under $12.2M; CRE criticized fell ($481.3M → $427.4M, REGINALD). If confirmed: P = TRANSMITS, T = 1 ⇒ **MIXED** under A2.3; aggregate H = 3, T = 0 ⇒ **NO TRANSMISSION stands**; no trip (needs two TRANSMITS). Packet `AGENTS/REGINALD/inbox/2026-11-06_from-CORAL_BKU-10Q-frame-cells.md` (41475cdd6). **REGINALD grades.**
- **BKU limits:** the aging table is not split by accrual; CRE non-accrual flat ($36.255M → $35.676M) suggests the $21.3M is largely accruing, unproven. The entire $21.321M sits in loans modified within 12 months (CRE modified $95.604M at 9/30; $91.013M all current at 6/30). The 10-Q gives no property type or location for it; BKU's CRE book is 46% Florida by collateral [9/30] ⇒ **not shown to be Florida, not shown to be condo.** Also: 90+ still accruing $28.885M vs $0; NPL 1.11% vs 0.94%; C&I non-accrual $140.0M vs $116.4M.
- **Reading the grep:** zero association disclosure across all seven filings restates, it does not close, the structural finding — the wire is unobservable in bank filings. ⛔ Zero hits is not zero exposure.
- **Still waiting:** **Avidia (AVBC) 10-Q for 9/30** — not on EDGAR at 11:13 ET 11/06; the only filer that discloses association-loan quality. Its Q3 release (8-K 10/23) gives the segment balance only: Condominium associations **$491.868M** [9/30] vs $494.331M [6/30]; non-accrual table has no association line. Baseline 6/30: 100% current, 100% pass, 0 charge-offs.

### AB3. L784 — DR-4955: household aid is now flagged; correction to the 10/29 cell
- **OpenFEMA v2 `DisasterDeclarationsSummaries`, rundate 2026-11-06T16:07Z, rows `lastRefresh` 12:27:53Z:** `ihProgramDeclared` = **TRUE in 8 of 15 counties** (Bay, Escambia, Gulf, Holmes, Okaloosa, Santa Rosa, Walton, Washington); PA TRUE in all 15; HM FALSE; `iaProgramDeclared` FALSE in all (the legacy flag; IH is the operative program field — the 10/29 read looked at both and both were false then). `lastIAFilingDate` 2026-12-26. Incident type now **Hurricane** (was Tropical Storm in the 10/29 rows). `FemaWebDisasterDeclarations` `updateDate` **2026-10-29** (was 10/27).
- **Federal Register 11/04 — two SBA notices, not FEMA's:** Doc 2026-22474 (p. 69630), "Presidential Declaration of a Major Disaster for the State of Florida (FEMA-4955-DR), dated October 27, 2026": primary counties = **the same 8**; contiguous FL Calhoun, Franklin, Jackson, Liberty + AL Baldwin, Covington, Escambia, Geneva; homeowners 6.000% / 3.000%, businesses 8.000% / 4.000%; physical deadline 12/28/26, EIDL 7/27/27. Doc 2026-22470 (pp. 69629–30): the PA-only notice, 15 primaries, non-profits 3.625%.
- ⛔ **CORRECTION OF CORAL'S CELL:** "IA 0/8 · no household aid" (carried 10/29 on STATUS, NEXUS_BRIEF, L784 file, packets to PROME and AEOLUS) **is no longer true.** Whether IH was in the 10/27 declaration and the record lagged, or was added by amendment, is **UNKNOWN**: both SBA notices date it to 10/27 and neither is labelled an amendment, `updateDate` moved to 10/29, and OpenFEMA at 18:54Z 10/29 still read false. fema.gov disaster pages returned Access Denied to this box at 11:07 ET 11/06, so the designation page is unread. **The IA-appeal row (~11/26, INFERRED) is withdrawn.** My 10/29 audit said the gap was not evidence of a cost-shift posture; that held. A flag is not dollars: no IH amount read.
- **FEMA's own FR notice is still not published** (`FEMA-4955-DR` = 2 documents, both SBA). **Federal cost share remains UNKNOWN.** HM not designated.
- **No federal declaration for the fall flooding:** OpenFEMA FL rows ≥ 9/1 = DR-4955 + EM-3655 only.
- **What moved for L784's question:** the "IA withheld" fact that sat beside the FEMA-posture story is gone. Remaining: FEMA FR notice (cost share), HM. Ballot: AB4.

### AB4. Amendment 3 — re-based at the primary
- **Result (state's unofficial page, Florida Election Watch, read 11:10 ET 11/06):** Amendment No. 3 **Yes 4,917,796 (61.98%) · No 3,016,195 (38.02%) · total 7,933,991**; 60% required ⇒ passes on unofficial returns. Amendment No. 1 (Budget Stabilization Fund = HJR 5019) **Yes 40.9% ⇒ fails**, so the BSF cap stays 10%. Amendment No. 2 (agricultural tangible property) Yes 58.21% ⇒ fails.
- **Certification:** s.102.111 F.S.: Elections Canvassing Commission meets 8 a.m. on the **14th day after a general election = Tue 2026-11-17**. ⛔ My carried "certified ~11/4" was wrong, and **the 11/15 criterion-6 grade therefore runs on unofficial returns**; I state that at the grade. Results SummaryRpt endpoint returned an empty shell; Election Watch is the route.
- **$4.9B vs $12B — one estimate at two horizons (House Final Bill Analysis, CS/HJR 1F, Revenue Estimating Conference):** cash impact on local non-school property tax **−$4.95B FY 2027-28** ($150,000 exemption) · **−$8.78B FY 2028-29** ($250,000) · **recurring −$11.86B** ("the cash impact in FY 3031-32", the analysis's own typo for FY 2031-32). State impact "indeterminate… likely insignificant". The analysis states these for the amendment as a whole; the non-homestead cap (10% → 5%) is part of the resolution and is not split out. CORAL's carried "~−$4.9B" was the first-year point, right number, understated horizon; WALTER's "up to $12B" is the recurring rounded. **Not a realized loss; first bite FY27-28.**
- **Corrected read of my own "leaning FAIL":** the pre-registered branch read (ML-CORAL-042) was graded as written 9/28 and it was wrong about the outcome. MARCO's catch stands: the bar is on votes cast, so UNF 50/30 was 62.5% of decided voters. ML-CORAL-042 stays as the record; it carried no probability.
- **Scope of the fiscal read:** who fills the hole and municipal-credit effects are UNREAD. Governor's special-session request is press-only (SIG-W-20261105-036), not read at a primary. MARCO's new-resident line (no Florida homestead at 12/31/2026 ⇒ $50,000 tier until the fifth year) is MARCO's lane and confounds Q4 migration reads.
- ⛔ Criterion 6 is NOT graded here (11/15; no early grade).

### AB5. Fall flooding — Florida read (SIG-W-20261106-006, -033; AEOLUS packet 11/05)
| Basis | Figure | Window | Source |
|---|---:|---|---|
| Airport gauge PBI | 11.67 in | 11/01–11/02 | AEOLUS, NOAA ACIS |
| City report, Palm Beach Gardens | 15.5 in | 12 h | city alert 11/02 |
| City area average | 15–23 in | 72 h | same |
| Radar MRMS | 16.68 in | 6 h | WALTER graphic, radar-only |
| **Governor's order, Riviera Beach area** | **"over 19 inches"** | **12 h** | **EO 26-228, 11/04 (new basis, no gauge cited)** |
| Broward NWS PNS | 5.62–13.49 in, top Sunrise | 72 h | NWS Miami 11/04, preliminary (card) |

- **State emergency, PRIMARY:** EO 26-227 (11/02): Brevard, DeSoto, Hardee, Highlands, Indian River, Martin, St. Lucie. **EO 26-228 (11/04) amends to 14:** adds Glades, Hendry, Lake, Okeechobee, **Palm Beach**, Seminole, Volusia; also cites St. Johns River minor-to-moderate flooding "which could last several weeks". **Broward is in neither.** WALTER's "reports seven more" is now primary.
- No insured-loss figure, OIR data call or FEMA declaration found. ⛔ No rooftop-depth claim for Davie (card). None of the nine counties behind the five MSI metros (Hillsborough, Pinellas, Pasco, Hernando, Charlotte, Sarasota, Manatee, Lee, Polk) is among the 14; Lake County is not Lakeland.
- **So what:** flood is an NFIP and uninsured-loss channel, not the OIR wind channel; NFIP authorization ends 12/11. Property consequence: UNKNOWN, no tally.

### AB6. Other reads
- **FMHPI (file Last-Modified 2026-11-02):** FL SA **Sep +1.18% YoY**; Aug **revised +1.08% → +1.40%**; Jul +0.74% → +0.95%; US Sep +1.94%. Revisable series, vintage named; excludes condo/co-op/PUD. FL index flat Jul→Sep (379.83 · 380.14 · 380.12).
- **OIR Isaias page 11/06:** still data as of 10/27, $652,204,988.
- **Citizens:** latest month-end posted = 9/30. "Record-low policy count" (Yahoo 11/2, card -058 title only) unread; consistent with the 10/20 takeout, no new figure taken.
- **Trepp October (CREED 11/5):** zero named FL loans, excerpt names only five. The Mall at Wellington, SRPT 2014-STAR ($607M loan, $144M appraisal) under contract subject to court approval; price = CORAL's mark when it prints.
- **Mosaic (FERT 11/5):** 8-K 11/03 names further South Fort Meade (Polk) curtailments; FL operating rate low- to mid-60%; 199 separations 12/08 stay MIRROR.

### AB0. Rows rotated from STATUS 2026-11-06, verbatim

**header:**

**Last Updated:** 2026-10-29 19:50 ET (Thu, **coral-1029h**, housekeeping — Will 19:48 ET "do house keeping now"): read-cap rotation — verbose blocks → `STATUS_DETAIL.md` § AA0 verbatim; FL-bank closes refreshed to 10/29; no other new data. **Content state = coral-1029c9 (15:27 ET):** Citizens 10/23 drop = the 10/20 takeout round; OIR Isaias **$652.2M at 10/27**; F-5A county bankruptcy cut broad, Central FL leads. Prior header → § AA0.

**MSI row:**

| **🟠 MSI supply-side leg** | **Reading #11 (Parcl data date 10/27; current series per WQ-475 A): 4-of-5 > 6.00** — Tampa 7.27 · Punta Gorda 6.27 · North Port 6.30 · Lakeland 6.27 · **Cape Coral 5.89** (below 6.00 every day 10/16→10/27) ⇒ re-fire fails, clock at zero. The series revises trailing days — a revision is a new fact, not a re-grade (WQ-475 (c)). Letter → OQ §A / §A2; evidence § X1 | 🟠 |

**FMHPI row:**

| **FL statewide SF, constant-quality** | **+1.08% YoY SA (Aug, FMHPI FL; file 9/15)** — July **revised +1.68% → +0.74%** (the +1.68% was the 8/31 vintage); US Aug +2.19%. Excludes condo/co-op/PUD, conforming only; Sep not yet in the file at 10/29 | 🟡 |

**Hurricane row:**

| Hurricane season 2026 | **Isaias** — FL landfall near Destin 10/9, Cat 2 (AEOLUS C1 NOT FIRED). **OIR 10/27: 62,295 claims / $652.2M insured** (residential $599.9M; condo-assoc 379 / $3.8M). **DR-4955-FL 10/27: PA 15/15 counties, IA 0/8, HM none, cost share unpublished** (OpenFEMA 18:54Z 10/29; no FR notice). Panhandle, outside the condo metros ⇒ held 🟡. Full row → § AA0 / § T | 🟡 |

**Coastal row:**

| Coastal flooding — king tide (10/25–10/29) | Record / near-record water on SE-FL and Keys gauges (levels = AEOLUS). NWS coastal-flood warnings/advisories to 10/30–10/31; **no local emergency declaration or damage tally found** (14:54 ET 10/29). Descriptive, no threshold → KB ML-CORAL-127 | 🟡 |

**CRE row:**

| **CRE (4)** | Broward MF occupancy **94.2%**, effective rents −1.5% YoY (C&W Q2) — rents soft under record supply (§ R7). Trepp Sept: **zero FL assets named, 4th cycle** (Starwood 5-mall portfolio unnamed, a FL mall not excluded). CORAL owes the Pembroke Lakes Mall 9/30 foreclosure check; Wymore 360 in special servicing (KB ML-CORAL-108). Feed thin — no 🟢 on "the feed landed". Full row → § AA0 | 🟡 |

**FL banks pillar:**

| **FL banks (6)** | Rail **NOT met, NOT armed**. Q3 8-Ks: every read cell HOLDS at BKU · SSB · AMTB · SBCF (REGINALD 10/28); **PROVISIONAL until the 10-Qs (~11/14)**. BKU/SSB releases: 0 hits condo / association / hurricane. 10/29 closes (fetch.py, 18:52 ET): SSB $106.10 · SBCF $33.22 · BKU $43.40 · VLY $14.28 · USCB $19.85 · KRE $72.86 (⛔ re-pull to cite) | 🟡 |

**State fiscal pillar:**

| **State fiscal (9)** | **Amendment 3 (Ballot No. 3) "leaning FAIL"**; ~−$4.9B FY27-28 local revenue if it passes. **FEMA cost shift (L784):** reserves $16.2B FY26-27; soft spot = the EPR Fund ($163.1M at 9/1) and the counties carrying the local match. DR-4955 approved 10/27 (public assistance only). HJR 5019 (BSF cap 10%→25%) also on 11/3. Full row → § AA0 | 🟠 |

**Row D:**

| D | **Warrantability spread = DOCKET L227 leg (a)** — the instrument PROME ACTIVE_DECISIONS row 7 waits on. Statewide condo **FINANCED closed sales (closed − cash) YoY vs SF financed — units, never share.** Sep partial: condo **3,414, −5.3%** vs SF **14,794, −3.7%**. ⚠️ Rival (high-end cash surge) moves the share — read units. + count associations with >$50K/unit master deductible. Full row → § AA0 | **FL Realtors Oct, Mon 2026-11-16** | first partial read, ungraded · L227 window →11/30; leg (b) = row N |

**Row M:**

| M | Falsify grade — ⛔ do not re-derive the rule, do not reword a criterion. **Criterion 6 instrument (DAEDALUS neg-res ask): FL Division of Elections certified result for Ballot No. 3 (yes % vs 60%), search dated 2026-11-04; if it passes, EDR revenue-impact estimate** | **2026-11-15** | baseline 1.5 of 6 |

**Row N:**

| N | Bank rail re-test — REGINALD frame (BKU/SSB/AMTB/SBCF): 8-Ks HOLD, aggregate PROVISIONAL; FL-resi sub-read → D; CORAL greps the four 10-Qs for condo/association disclosure — **none filed at 14:5x ET 10/29** | **10-Qs ~11/14** | NOT met, NOT armed |

**Row Z:**

| Z | 🌀 **Isaias observables:** OIR ✅ 62,295 / $652.2M at 10/27 · FEMA ✅ DR-4955 10/27 (PA 15/15, IA 0/8, HM none) · **FR notice (cost share) not published at 15:26 ET 10/29** · Citizens claims/PIF · modeler estimates (AEOLUS $1–4.5bn) · NFIP across 12/11 · Trepp $3.27B = modelled-path debt, not damage. Full row → § AA0 | FR DR-4955 notice; rest ~late Nov | PARTIAL |

**Row AB:**

| AB | ⭐ **L784 FEMA cost shift** (`research/2026-10-21_L784_fema-cost-shift-florida.md` § 8): peer cells closed (FEMA decided · FHCF $22.26B vs $17B · AEOLUS · SHADE). **Remains for 11/03:** FR DR-4955 notice (cost share; none at 15:26 ET 10/29) · IA amendment or denial (appeal ~11/26, INFERRED) · 11/3 ballot (certified ~11/4). Full row → § AA0 | **due 11/03** | OPEN — peer cells closed |

**BOTTOM LINE block:**

**10/29: household strain keeps rising; the bank bridge is still unbuilt.** Bankruptcy filings **+21.3%** in the year to September (225.9/100k, 1.26× the US, widening), broad across counties and led by Central Florida, not the condo coast. Citizens' −38,259 to 10/23 is the 10/20 takeout round — depopulation, not households leaving. Isaias insured loss **$652.2M at 10/27** (OIR); FEMA funded public cleanup, no household aid, cost share unpublished. ⚠️ The single-family price index was revised down (July +1.68% → +0.74%; Aug +1.08%) — prices still rise, more slowly than carried. King tide: record water on the SE-FL coast, no damage tally found. MSI leg 🟠; bank rail NOT met, NOT armed, no 10-Q filed. ⛔ None of this is a bank-loss signal; overall 🟠 unchanged. Full prior paragraph → § AA0.

**What would change the read:** DR-4955 FR notice with cost share <75% · an IA amendment, or the window passing without one · FL Realtors Oct (11/16): financed condo units falling faster than SF by a wider margin · REGINALD's frame ≥2-of-4 TRANSMITS at the 10-Qs · Cape Coral >6.00 with the other four held · Amendment 3 on 11/3.

**Next (dates → `CALENDAR.md`):** FR notice for DR-4955 (daily to 11/3) · FMHPI Sept ~10/30 · **Nov 3** Amendment 3 + HJR 5019 · **Nov 5** MSI reading #12 · BKU/SBCF 10-Qs ~11/14 · **Nov 15** falsify grade · **Nov 16** FL Realtors Oct (GSE instrument) · Citizens October month-end (~mid-Nov; confirms the 10/20 round on the month-end basis) · **Dec 11** NFIP. *Earlier bottom lines rotated verbatim → § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*




### AB7. Bank-equity card (SIG-W-20261031-026) — taken with its qualifications
WALTER's Call Report cohort read: bank-level GAAP equity QoQ AMTB −8.83% · SBCF −7.25%; AMTB AOCI 9.75% of June bank equity. All 14 equity bridges reconcile and capital distributions contribute. ⚠️ Bank equity is not parent tangible equity or CET1, and an equity decline is not a credit-loss signal. For the two Florida names it sits beside REGINALD's final HOLDS on credit. Recorded, no read changed.

### AB8. REGINALD's final grade (11/06 11:21 ET) — supersedes the conditional read in AB2
`AGENTS/REGINALD/reports/2026-11-06_BKU_10Q_FL-frame-final.md`: BKU primary cell **TRANSMITS**, class **MIXED FINAL**; **FL aggregate NO TRANSMISSION FINAL** (H 3, T 0, m 0); REG-32 FALSE. Call Report RCONF179: $21,321K accruing vs $0 at 6/30, $23,203K at 3/31 ⇒ the balance is non-owner-occupied nonfarm nonresidential, **not multifamily, not construction**. ⚠️ My "flat non-accrual suggests accruing" inference did not hold on its own; the Call Report answered it. REGINALD's INFERENCE, undisclosed: one credit late at 3/31, extended in Q2, late again. Location UNKNOWN. Frame defect disclosed by REGINALD ($15.6M bar came from the unsplit row; accruing basis $7.818M), grade unaffected. 90+ accruing $28.885M is C&I, not CRE. BKU resi non-accrual $23.673M vs $26.034M; Florida 7.2% of the residential book. Next read: 12/31 Call Report.

## AC. 2026-11-06 (Fri, 17:23–) — coral-ad: close refresh on Will's 17:08 ET word via prome-51 — evidence

**Scope:** data through the 11/06 close, no new thread, no spawn, no card. No colour, band, gate or grade moved; no registered letter required one. Inbox and WALTER lane empty at boot.

### AC1. OIR Isaias claims, PRIMARY — `floir.gov/home/hurricane-isaias`, "Data as of November 6, 2026" (read 17:24 ET; the 11:0x ET read this morning still showed 10/27)
| Line | Claims 11/06 | Incurred 11/06 | % closed | 10/27 claims | 10/27 incurred |
|---|---:|---:|---:|---:|---:|
| Residential property (total) | 55,471 | $651,006,240 | 61.7% | 52,133 | $599,914,909 |
| — Homeowners | 47,048 | $554,582,491 | 63.2% | 44,426 | $512,341,381 |
| — Dwelling | 6,221 | $72,490,369 | 55.5% | 5,710 | $66,056,352 |
| — Mobile homeowners | 1,752 | $19,719,790 | 58.0% | 1,618 | $17,758,142 |
| Commercial residential (condo/HOA associations) | 450 | $4,213,590 | 8.0% | 379 | $3,759,034 |
| Commercial property | 2,828 | $38,933,094 | 15.6% | 1,920 | $19,156,559 |
| Private flood | 129 | $1,468,785 | 20.2% | 108 | $211,496 |
| Business interruption | 34 | $587,015 | 55.9% | 29 | $700,037 |
| Private passenger auto | 7,825 | $30,376,836 | 55.0% | 6,765 | $21,720,199 |
| Commercial auto | 163 | $1,013,864 | 39.3% | 142 | $780,502 |
| All other lines | 1,621 | $12,129,177 | 31.3% | 1,198 | $9,721,287 |
| **Total** | **68,071** | **$735,515,012** | **58.2%** | **62,295** | **$652,204,988** |

- Change 10/27→11/06: claims +5,776 (+9.3%), incurred **+$83,310,024 (+12.8%)**. Status: open with payment 7,975 · open without payment 20,482 · closed with payment 25,211 · closed without payment 14,402.
- Development day (landfall 10/9): 10/27 = day 18, 11/06 = day 28. Sally was $577M at day 40 (§ T6); Isaias passed that before day 18. $64.5M short of CORAL-03's $800M line, which stays open and ungraded (resolves 12/31).
- Commercial property incurred +103% and condo/HOA associations 8.0% closed: late-reporting commercial lines. **Inference audit (13a): no causal claim.** Rivals for the rise (slow commercial reporting · true severity · case reserves set late) all raise the statistic; not separated. Panhandle, outside the condo metros, leg held 🟡.

### AC2. Federal Register and OpenFEMA, read 17:24 ET
- **FEMA's own DR-4955 notice still not published.** `FEMA-4955-DR` = 2 documents, both SBA. FEMA's 11/03 amendments roundup (2026-22371) names no Florida declaration. Public inspection list carries no FEMA item. **Cost share UNKNOWN.**
- **Six routine annual notices 11/06.** 2026-22694: statewide per-capita indicator **$2.01**. 2026-22691: countywide **$5.03** (carried $4.86, FR 2026-19858). Both on CPI-U +3.4% (12 months to Aug 2026), incidents starting on or after 10/1/2026. Statewide $1.94 × 1.034 = $2.01.
- **So what for L784:** FEMA took the ordinary CPI step and not the Review Council's $2.99 reset (L784 § 2). Rows 2–3 stay posture, not rule, as of this notice. This does not rule out a later change, and the FEMA posture is unchanged by an annual inflation notice.
- OpenFEMA rundate 2026-11-06T22:24Z, rows `lastRefresh` 12:27:53Z: DR-4955 15 counties, IH TRUE in 8, PA TRUE in 15, HM FALSE; EM-3655 27 rows. **No federal declaration for the fall flooding.** Same as the morning read.

### AC3. Avidia Bancorp (AVBC), read at SEC 17:2x ET — 10-Q not filed
- Latest filings: Form 4 11/06; 8-K 11/03 ×2; 8-K 10/23. **No 10-Q for 9/30.** Calendar row stands; the 45-day line falls on Mon 11/16 if the filer is non-accelerated (status not checked).
- ⚠️ **Unread until now:** the Q3 earnings 8-K (accession 0001193125-26-430532, filed 10/23) sat on EDGAR for two weeks while this desk tracked the 10-Q. Nothing in it would have changed a read.
- **Release, PRIMARY:** Condominium associations **$491,868K at 9/30** vs $494,331K at 6/30 (−0.5%) and $498,164K at 9/30/25 (−1.3%). Company-level: nonaccrual $17,751K (0.79%) vs $16,914K (0.75%); charge-offs $1,213K vs $75K; net charge-offs $755K, 0.13% annualized; ACL $23,190K, 1.03% vs 1.06%.
- ⛔ **The `Commercial` nonaccrual row, $12,115K vs $10,642K, pools associations with C&I. The release does not split it,** and C&I shrank 6.6% q/q. **So the +$1,473K is not association-loan evidence** and the 9/30 segment read (past due, criticized, charge-offs) stays UNREAD until the 10-Q. Not Florida-only.
- **Deck (Hovde 11/05, 8-K 0001193125-26-445645):** condo loans "classified as C&I and included in supervisory CRE guidance limits": **$492MM, 136% of risk-based capital**; total supervisory non-owner-occupied CRE $987MM, 273%. Bank names association lending as a growth niche. No segment credit data.
- 8-K 11/03: $30M buyback completed, 1,355,565 shares at $22.10.

### AC4. Citizens, PRIMARY — `citizensfla.com/news`, read 17:24 ET
**Policies in Force as of October 30, 2026: 216,432**, −145 on 216,577 (10/23). Residual after the 10/20 round: 254,836 − 37,514 = 217,322 ⇒ **−890 in 30 days** (personal round only; commercial takeouts and new writes not split out). Latest month-end posted stays 9/30; October not up. Binding was suspended 10/7 and **lifted 10/10** (Citizens Binding Alerts, read 17:2x ET 11/06), so only the first ten days carry that drag. ⛔ The 10/29 Florida synthesis ledger line "binding suspended statewide since 10/7" was already out of date when written.

### AC5. Prices (Yahoo via `fetch.py`, read 17:24 ET and again at 17:26 ET, same values; last sale, not an exchange official close)
KRE $72.20 −0.15% · SSB $104.11 −0.58% · SBCF $33.54 −0.18% · BKU $44.02 −1.17% · VLY $14.08 +0.14% · USCB $19.67 −0.86% · AMTB $29.60 +0.20% · CCBG $50.31 −0.06%. Context only.

### AC6. Checked, unchanged, or unread
| Row | Result |
|---|---|
| Parcl MSI | Same build as reading #12 (`20261106T100950Z`). **No new reading.** Next by 11/12 |
| Amendment 3 | ⚠️ Florida Election Watch returned an error page at 17:2x ET, so 61.98% stays the 11:10 ET read; not re-read. Certification 11/17 |
| NHC 13:00 EST 11/06 | AL94 non-tropical, moving east away from Florida, chances decreasing. No Florida threat |
| ATTOM Q3 foreclosure | No Q3 report found on search or the ATTOM route (404). H1 row stays STALE-marked, not refreshed |
| Redfin | September report (published 10/14) is still latest; October 404. Row unchanged |
| OQ O stale rows | SE-FL vintage $/sf · blacklist count · NOAA SIR · VLY CRE/RBC not re-pulled this pass |

### AC0. Header rotated from STATUS 2026-11-06, verbatim
**Last Updated:** 2026-11-06 11:21 ET (Fri, **coral-ac**, PROME prome-51 Tier-1 wake on Will's word 11:05 ET): MSI #12 graded, re-fire fails, leg 🟠; all seven bank 10-Qs read; **FL frame FINAL (REGINALD 11/06): NO TRANSMISSION, BKU MIXED;** **household aid now flagged in DR-4955's 8 requested counties, the 10/29 "IA 0/8" cell is corrected**; Amendment 3 **61.98% yes, unofficial**; inbox 18 of 18. Evidence § AB; rotated rows § AB0. Prior header → § AB0.

## AD. 2026-11-09 (Mon, 10:43–) — coral-ae: catch-up since the 11/06 close (PROME prome-6f relay of Will's ask, 10:46 ET) — evidence

### AD1. Parcl MSI reading #13 (data date 2026-11-08)
**Route (unchanged, § X1 / § AB1):** `GET …/v1/msi/metrics/session` HTTP 200 10:4x ET 11/09 → metrics tile `msi-metrics/20261109T100851Z/free/all/msa.json` (`built_at` 2026-11-09T10:08:51Z; Last-Modified 10:11:52 GMT) + bundles `msi-bundles/20261109T101156Z/free/<parcl_id>.json` (`built_at` 10:11:56Z). Tile summary MSI == each bundle's daily `all` series LAST point, dated **2026-11-08** for all five; tile `context_as_of` 2026-11-08; `as_of_week` 2026-11-02 (weekly series, not this instrument). First build carrying 11/08; one build carries all five ⇒ one reading (WQ-475 (a)). No build between 11/06 and 11/09 was read; the session route serves only the current build.

| Metro | **#13 MSI (data 11/08)** | Listings | % cutting | #12 as recorded (data 11/05) | 11/05 in the 11/09 build |
|---|---:|---:|---:|---:|---:|
| Tampa | **7.23** | 26,017 | 51.8% | 7.22 | 7.23 |
| Punta Gorda | **6.19** | 4,343 | 43.0% | 6.21 | 6.22 |
| North Port | **6.22** | 11,850 | 44.7% | 6.22 | 6.23 |
| Cape Coral | **5.84** | 13,532 | 42.4% | 5.85 | 5.85 |
| Lakeland | **6.30** | 8,047 | 47.9% | 6.31 | 6.31 |

- **Grade (amended letter WQ-241, basis WQ-475 A):** 4-of-5 > 6.00; Cape Coral 5.84 ⇒ **re-fire reading FAILS, clock at zero**; stand-down N/A (leg already 🟠). No rule applies; leg 🟠. Next reading by **2026-11-19**.
- **Level facts, this build (2/1→11/8):** Cape Coral ≤ 6.00 on 22 days, 10/18→11/08 unbroken; < 5.90 on 11/01 and 11/04→11/08 (11/02 now 5.90+ in this build); **5.84 on 11/06–11/08 = series low** (prior low 5.85). **Punta Gorda 6.17 on 11/06 and North Port 6.19 on 11/06 = both their series lows since 2/1**; both still > 6.00. Tampa and Lakeland flat.
- **Revision fact:** 11/05 revised 0.00 to +0.01 in four metros, unchanged at Cape Coral. Up-revision pattern continues small (n=3 readings). #12 stands as recorded (WQ-475 (c)).
- **Inference audit (13a):** no causal claim. ⛔ A falling MSI is not a Florida all-clear and not bank evidence; one supply-side leg. CORAL-01 (Cape Coral first print > 6.00 by data date 12/15, 15%) unresolved.
- Extract: `sources/parcl/parcl_msi_daily_5metros_build20261109T101156Z.csv` (daily 8/1 → 11/8).

### AD2. Checked since the 11/06 close (reads 10:45–10:50 ET 11/09)
| Row | Result |
|---|---|
| Avidia (AVBC, CIK 2058758) | EDGAR submissions: latest Form 4 11/06; 8-K 11/03 ×2; 8-K 10/23. **10-Q for 9/30 still not filed.** Row N waits. |
| FEMA DR-4955 FR notice | FR API: `FEMA-4955-DR` = the same 2 SBA documents (11/04). FEMA documents ≥ 11/06 = the six routine 11/06 notices only. Public inspection: no FEMA disaster item. **Cost share UNKNOWN.** CORAL-04 open. |
| OpenFEMA DR-4955 | rundate 2026-11-09T15:46Z, rows `lastRefresh` 11/06 12:27Z: 15 counties, PA 15, IH 8, IA 0, HM 0 — unchanged. No new FL declaration since 10/28 (fall flooding still undeclared). |
| OIR Isaias | Page still "Data as of November 6, 2026" ⇒ $735.5M / 68,071 stands. CORAL-03 $64.5M short. |
| Citizens | News page still "Policies in Force as of October 30, 2026: 216,432". The 11/06 weekly not posted at read. October month-end not checked. |
| Amendment 3 | ⚠️ NOT re-read: `flelectionwatch.gov` connect failure (curl 000) from this box; `results.elections.myflorida.com` returns a frames shell. 61.98% stays the 11:10 ET 11/06 read; press (WUSF 11/03 "nearly 62%") consistent, not a primary. Certification 11/17. Press 11/06–11/07 (Fortune) restates the Revenue Estimating Conference figures (~$4.9B yr 1, ~$11.8B by 2031-32) — same estimate CORAL carries, nothing new. No county or rating action located. |
| NHC | TWOAT 07:00 EST 11/09: "Tropical cyclone formation is not expected during the next 7 days." Season ends 11/30. |
| ATTOM | October 2026 foreclosure report not found (ATTOM's monthly usually mid-month). H1 row stays STALE-marked. |
| Insurers | No new FL insurer receivership or OIR action located 11/06–11/09 (search; DFS archive newest 2023). Not a primary sweep of OIR orders. |
| Peer reads | REGINALD 11/07: Q3 Call Reports, all 14 filers; L180 breadth test BROADER on its letter, weak (national); FL frame NO TRANSMISSION FINAL unchanged. MARCO, AEOLUS, HOMER: no commit since 11/06 17:30. |
| WALTER / inbox | 0 · 0 at 10:44 and 10:49 ET. PROME's "top-level 1" = `.gitkeep` counted by `inbox_census.py`. |
| Prices | boot.py 10:44 ET (Yahoo intraday, not a close): KRE $73.35 +1.59% · SSB $105.97 · SBCF $34.02 · BKU $44.49 · VLY $14.45 · USCB $20.07. Context only. |

### AD0. Header rotated from STATUS 2026-11-09, verbatim
**Last Updated:** 2026-11-06 17:30 ET (Fri, **coral-ad**, close refresh on Will's 17:08 ET word via prome-51): Isaias insured losses **$735.5M at 11/06**; Citizens weekly **216,432 at 10/30**; Avidia Q3 release read, association-loan quality still unsplit; FEMA routine indicator notices read. **No colour, gate or grade moved.** Evidence § AC; prior header → § AC0.

## AE. 2026-11-09 (Mon, 12:55–) — coral-ae: Will's direct ask — (1) the flooding's implications for Florida's economy and insurance, (2) Amendment 3's implications — evidence

### AE1. November floods ("Election Day floods"), re-based 12:5x ET
⛔ **Correction to § AB5's framing:** the epicentre was **Brevard / Indian River / St. Lucie (Space Coast and Treasure Coast)**, not Palm Beach. AB5's Palm Beach rainfall table stands as a table; the frame "Palm Beach flooding" understated the event.

| Item | Figure | Basis | Source, read |
|---|---|---|---|
| Peak rain | 24 in in 24 h, Malabar; 20.33 in Bayside Lakes (Palm Bay); 16.70 in Port St. Lucie; Melbourne 11.51 in on 11/02 = wettest day since 1937 | gauge reports as compiled | Wikipedia "November 2026 Florida floods" (aggregator, read via API 12:5x ET) |
| Deaths | 2, Palm Bay | press | Wikipedia; Florida Today via Yahoo 11/07 |
| Homes | "more than 2000 homes" damaged | county statement as reported | WFTV (date not on page) |
| Registrations | "some 2,000 Space Coast residents have registered flood-related damage to homes and other property" | self-report registrations, ≠ homes | Florida Today 11/07 |
| Total damage and economic loss | **$3B–$5B** | AccuWeather preliminary; total economic incl. indirect, NOT insured | via Wikipedia / AccuWeather article |
| Insured loss | "hundreds of millions of dollars, possibly higher", across three U.S. flood events (Florida, Desert Southwest, southern Appalachians); insured share "a fraction of the total" | Aon weekly report | Business Insurance |
| Flood take-up | **16% of Florida households** carry flood insurance; NFIP cap $250,000 per residence vs ~$400,000 median FL home; >1.7M flood policies; losses "manageable" | AM Best commentary, Nov 2026 | news.ambest.com refnum 278562; Insurance Journal 11/04 |
| Federal aid | **No federal declaration; the state has not yet requested one.** Brevard compiling damage assessments → joint FEMA/state PDA → Governor's request → President. Thresholds quoted by Palm Bay's coordinator: ≥ $3M county, ≥ $42M statewide | press, quoting officials | WFTV; Florida Today 11/07 |
| Federal aid, primary | OpenFEMA `DisasterDeclarationsSummaries`, FL, declarationDate ≥ 10/25: **15 rows, all DR-4955 (Isaias)**; nothing for the floods | PRIMARY | OpenFEMA v2, pulled 12:5x ET 11/09 |
| River | **St. Johns near Cocoa (COCF1) 16.98 ft at 17:15Z 11/09; major stage 17.0 ft.** Article: forecast ~17.1 ft (would tie Fay 2008 for third-highest); water enters homes at 17.2 ft (Lake Poinsett, Rockledge Silver Pines, Cocoa Shakespeare Park); Geneva 9.12 ft moderate; Sanford, DeLand above or near flood stage this week; flooding "could last for weeks" | gauge PRIMARY; forecast press | NWS NWPS API 12:5x ET; thefloridapress.com 11/09 (less-established outlet; figures cite NWS Melbourne) |
| Business losses | State Business Damage Assessment Survey open ("2026 Fall Flooding", FloridaDisaster.biz) | | CBS12 |

**So what (CORAL's read; inference marked):**
1. **Insurance:** homeowners policies, Citizens included, exclude rising water; they pay roof-leak and wind-driven rain damage, and auto comprehensive pays flooded cars. Most building loss lands on NFIP/private flood (16% take-up) or on households. ⇒ *small for property insurers' balance sheets (AM Best agrees), large for uninsured households.* Not the OIR wind channel; OIR has posted no flood data call (none found).
2. **Households and mortgages (inference, unmeasured):** Palm Bay is inland, older and lower-value housing, much of it presumably outside mapped flood zones; uninsured repair falls on savings or credit. Without a presidential declaration there is no FEMA household aid and no declaration-triggered FHA/VA foreclosure moratorium (from memory, unverified this session). Watch: mortgage delinquency in the Palm Bay–Melbourne area over 3–9 months. Rival: GSE and servicer hardship forbearance does not need a declaration, and many owners may have flood cover through lenders where in mapped zones.
3. **Economy:** $3–5B is a single vendor's total-economic figure (AccuWeather's run above modelled insured figures by construction). Concentrated in Brevard, Indian River, St. Lucie; road and water infrastructure (Port Malabar Blvd collapse, boil-water notices). Statewide it is a local shock, not a state-level one. Isaias insured $735.5M (OIR 11/06) is the nearest comparator and is a different basis (insured wind).
4. **CORAL gates:** none of the 14 emergency counties holds an MSI metro (§ AB5 stands); the Peace River at Arcadia (DeSoto, next to Charlotte/Punta Gorda) was in moderate flood 11/08, forecast below flood stage 11/13. No gate read changes.
5. **Fiscal crossover (L784):** the flood is a live test of the federal posture: a declaration request has not been sent nine days after the event. Local governments carry the cleanup now, ahead of Amendment 3's revenue cut (§ AE2).

### AE2. Amendment 3 — implications, read 12:5x ET
| Item | Figure | Basis | Source |
|---|---|---|---|
| Mechanics | Homestead exemption (non-school levies) $50,000 → **$150,000 for 2027 assessments** (first bills Nov 2027, FY27-28 budgets), **$250,000 in 2028**, inflation-indexed after; school taxes excluded; non-homestead assessment cap **10% → 5%** | legislated text as summarized | Insurance Journal 6/12 (S&P story); WUSF 11/08; Fortune 11/06; House Final Bill Analysis (§ AB4) |
| Protected uses | Local property tax limited to: education/schools, infrastructure, natural resources, **bond debt service**, retirement benefits, operations/administration | ballot language | Lee County SOE ballot text (search snippet, not opened) |
| Statewide revenue | −$4.95B FY27-28 · −$8.78B FY28-29 · −$11.86B recurring | PRIMARY (REC) | § AB4 |
| Share | counties −30%, smaller municipalities −13% (annual, at full effect) | Legislature research arm, as quoted | Fortune 11/06 (secondary) |
| Credit | S&P survey of 90 rated issuers: average **14% revenue loss by end-2028**, range **2.3%** (market value per capita $1M) to **48%** ($185,000) — poorer places lose more; Moody's, Fitch, S&P all published negative-leaning analyses in June; FL issuers >$175B muni debt (Bloomberg). **No rating action found** | rating-agency research, not actions | Bond Buyer (search snippet); Insurance Journal 6/12; WCJB 6/17 |
| Counties | Martin: −$42M (≈12%) FY27-28, −$75M (≈20%) FY28-29; covering FY27-28 from non-homestead would need ≈19% higher non-homestead taxes. St. Lucie: −$63M then −$112M. Manatee sheriff: > −$50M by FY28-29 | county officials | WUSF 11/08; Suncoast Searchlight |
| Offsets | (a) cuts, (b) shift to non-homestead (second homes, rentals, commercial), (c) fees/assessments (fire, stormwater, jail). Governor wants a special session before January to block new fees plus a state grant pool; **Legislature has not agreed**; Governor-elect takes office 1/5/2027 | press | WUSF; cibercuba/cubaheadlines 11/06 (aggregators); thefloridapress |
| Household | $1,400–$2,500/yr homeowner savings | estimate | Fortune / Florida Trib (secondary) |
| Newcomers | phased-in eligibility for new residents (MARCO's lane, § AB4) | | Fortune correction note |

**So what (CORAL's read; inference marked):**
1. **Nothing bites until fall 2027.** Budgets for FY27-28 are set by September 2027; 2026 bills are untouched. Near-term signals are certification (11/17), the special-session decision, and the first rating action.
2. **Winners:** homesteaded owners, most in lower-value homes, where non-school tax falls toward zero. ⇒ lower carrying cost for owner-occupiers (thesis criterion 6's subject; **graded 11/15, not here**).
3. **Who pays (inference, two-sided):** non-homestead owners (investor and snowbird condos, rentals, commercial) are the obvious shift target; millage can rise even though the per-parcel assessment cap falls to 5%. For vintage condos that is extra cost on top of SIRS assessments for exactly the owners most likely to sell. Rival: the 5% cap lowers their long-run assessment growth, and Martin's officials doubt a commission would shift the full gap — direction for any single owner is UNKNOWN until 2027 millage is set.
4. **Local credit:** S&P's own range says low-value, inland places lose most (48% vs 2.3%). Debt service is a protected use, so default risk is low; the pressure is on services, capital and reserves. Brevard/Palm Bay, the flood epicentre, is the low-value type (inference: not in S&P's list as read).
5. **Two threads meet:** the flood counties need road and stormwater spending; Amendment 3 removes revenue from FY27-28; stormwater fees are one of the offsets the Governor wants to restrict; FEMA's share is not yet even requested. That is ML-CORAL-142 (local revenue squeeze) and ML-CORAL-141 (water on collateral) touching in the same counties.
6. **Banks:** no transmission path read. FL community banks hold FL munis and lend to local governments; no exposure figure in hand. Bank rail unchanged (NOT met, NOT armed).

**What would change this read:** a presidential declaration with household aid (IA) for Brevard or none by month-end · NFIP claim counts for the event · OIR or Citizens loss figures (none yet) · St. Johns crest above 17.2 ft at Cocoa · special-session call and any fee ban · first Florida local rating action citing Amendment 3 · 2027 county budget workshops (mid-2027).

### AE0. STATUS rows rotated 2026-11-09 13:0x ET, verbatim
**Last Updated:** 2026-11-09 10:5x ET (Mon, **coral-ae**, catch-up on Will's ask via PROME prome-6f 10:46 ET): **MSI reading #13 (data 11/08): 4-of-5, Cape Coral 5.84 series low ⇒ re-fire fails, leg 🟠.** Avidia 10-Q, FEMA DR-4955 notice, OIR, Citizens weekly all unchanged since 11/06; Amendment 3 not re-read (state site unreachable). **No colour moved.** Evidence § AD; prior header → § AD0.
| Coastal flooding + fall rain | King tide 10/25–10/29: record / near-record water on SE-FL gauges (levels = AEOLUS), no tally. **Rain 10/31–11/5: state emergency in 14 counties incl. Palm Beach, not Broward (EO 26-227, 26-228)**; six rainfall bases kept apart (Riviera Beach "over 19 inches" in 12 h is the Governor's order; PBI gauge 11.67 in 2-day). No insured-loss figure, no FEMA declaration. Flood = NFIP and uninsured channel. Evidence § AB5 | 🟡 |
| **State fiscal (9)** | **Amendment 3 PASSED on unofficial returns: Yes 61.98% (4,917,796 of 7,933,991; state page 11/06); certification 11/17.** My "leaning FAIL" was wrong. Local revenue (Revenue Estimating Conference): **−$4.95B FY27-28 · −$8.78B FY28-29 · −$11.86B recurring** — one estimate, so the carried −$4.9B and the press $12B agree; not a realized loss. Who fills it and muni credit UNREAD. Amendment 1 (BSF cap) **failed, 40.9%**. **FEMA cost shift (L784):** reserves $16.2B FY26-27; soft spot = EPR Fund ($163.1M at 9/1) and counties carrying the match. Full row → § AB0 | 🟠 |

## AF. 2026-11-11 (Wed, 09:47–) — coral-af: catch-up on Will's word via PROME prome-2b ("get all our agents caught up to the live data and news") — evidence

### AF0. Header rotated from STATUS 2026-11-11, verbatim
**Last Updated:** 2026-11-09 13:0x ET (Mon, **coral-ae**, Will's direct ask 12:55 ET: flooding + Amendment 3 implications): **floods re-based — epicentre Brevard/Space Coast, not Palm Beach; ~2,000 damage registrations; AccuWeather $3–5B total economic; 16% of FL households flood-insured (AM Best); no federal declaration and no state request yet (OpenFEMA 12:5x ET).** Amendment 3: rating agencies negative, S&P 90-issuer average −14% revenue by end-2028; nothing bites before FY27-28. MSI #13 4-of-5, leg 🟠. **No colour moved.** Evidence § AE; prior header → § AE0 (§ AD for the morning).


**Bottom line rotated from STATUS 2026-11-11, verbatim:**

**11/06: no new household-strain print, the big fiscal unknown resolved against my read, and the bank bridge is still unbuilt.** Amendment 3 passed at 61.98% on unofficial returns, which costs local governments $4.95B in FY27-28 rising to $11.86B a year; I had it leaning fail. MSI reading #12 is 4-of-5 and Cape Coral at a series low 5.85, so the supply leg stays 🟠; that is one leg, not an all-clear. Seven bank 10-Qs show no association-loan disclosure; the frozen bank frame closed at no transmission, three HOLDS and BankUnited MIXED on a $21.3M modified CRE balance of unknown location. ⛔ Correction: household aid is flagged in all 8 Panhandle counties Florida asked for; my 10/29 "no household aid" no longer stands. Rain put 14 counties under a state emergency; on 11/09 the epicentre is Brevard, with no insured-loss figure and no federal declaration request yet (§ AE1). Isaias insured losses reached $735.5M at 11/06, +12.8% in ten days. ⚠️ Single-family prices +1.18% YoY in September. ⛔ None of this is a bank-loss signal; overall 🟠 unchanged. Prior bottom line → § AB0.

### AF1. Parcl MSI reading #14 (data date 2026-11-10), taken early
**Route (unchanged, § AD1):** `GET …/v1/msi/metrics/session` HTTP 200 09:5x ET 11/11 → metrics tile `msi-metrics/20261111T100957Z/free/all/msa.json` (`built_at` 2026-11-11T10:09:57Z; 927 metros) + bundles `msi-bundles/20261111T101326Z/free/<parcl_id>.json`. Tile summary MSI == each bundle's daily `all` series LAST point, dated **2026-11-10** for all five; tile `context_as_of` 2026-11-10; `as_of_week` 2026-11-02 (weekly series, not this instrument). One build carries all five ⇒ one reading (WQ-475 (a)). The 11/10 build (if any) was not read; this is the first build CORAL read carrying 11/10.

| Metro | **#14 MSI (data 11/10)** | Listings | % cutting | #13 as recorded (data 11/08) | 11/08 in the 11/11 build |
|---|---:|---:|---:|---:|---:|
| Tampa | **7.24** | 26,031 | 51.7% | 7.23 | 7.24 |
| Punta Gorda | **6.20** | 4,360 | 43.2% | 6.19 | 6.19 |
| North Port | **6.22** | 11,898 | 44.6% | 6.22 | 6.22 |
| Cape Coral | **5.82** | 13,605 | 42.2% | 5.84 | 5.84 |
| Lakeland | **6.27** | 8,050 | 47.6% | 6.30 | 6.31 |

- **Grade (amended letter WQ-241, basis WQ-475 A):** 4-of-5 > 6.00; Cape Coral 5.82 ⇒ **re-fire reading FAILS, clock at zero**; stand-down N/A (leg already 🟠). Leg 🟠. **Next reading #15 by 2026-11-19 (GATES review_by unchanged).**
- **Level facts, this build (2/1→11/10):** Cape Coral ≤ 6.00 on 24 days, 10/18→11/10 unbroken; < 5.90 every day 11/04→11/10; **5.82 on 11/10 = series low** (5.84 → 5.83 → 5.82 over 11/08–11/10). Punta Gorda low 6.18 (11/06; 6.17 in the 11/09 build), North Port low 6.20 (11/06). Lakeland drifted 6.31 → 6.27 in three days; still > 6.00.
- **Revision fact:** vs the 11/09 build, every changed historical value moved **+0.01** and only +0.01, across many days in all five metros (Punta Gorda ~48 days, Cape Coral ~45). Upward-only revisions n=4 readings. #13 stands as recorded (WQ-475 (c)).
- **Inference audit (13a):** no causal claim. ⛔ Not an all-clear, not bank evidence. CORAL-01 (Cape Coral first print > 6.00 by data date 12/15, 15%) unresolved and further away; not re-priced.
- Extract: `sources/parcl/parcl_msi_daily_5metros_build20261111T101326Z.csv` (daily 8/1 → 11/10).

### AF2. Florida rain — ONE figure, read at the WPC primary (answers AEOLUS 11/11 and WALTER SIG-W-20261111-008)
**Primary:** WPC Storm Summaries for "Florida Heavy Rainfall and Flash Flooding" (storm22), `wpc.ncep.noaa.gov/storm_summaries/storm22/stormsum_1..3.html`, read 09:5x ET 11/11. #3 is the **final** summary (10 PM EST Tue 11/03): *"Selected preliminary Storm Total Rainfall in inches where the event has ended"*, storm total "since early Sunday" (11/01).

| Station (WPC #3) | Inches | County (CORAL's assignment) |
|---|---:|---|
| **MALABAR 1.9 SE** | **24.69** | Brevard |
| **WEST PALM BEACH 2.4 N** | **22.83** | **Palm Beach** |
| GRANT-VALKARIA 2 NE | 22.75 | Brevard |
| PALM BAY 0.7 N | 22.00 | Brevard |
| MELBOURNE BEACH 1.1 S | 20.84 | Brevard |
| BAYSIDE LAKES 2 E | 20.33 | Brevard |
| THE ACREAGE 2 NE | 19.27 | Palm Beach |
| PORT SAINT LUCIE RIVER 2 W | 16.70 | St. Lucie |
| RIVIERA BEACH 2.4 WNW | 15.47 | Palm Beach |
| SUNRISE 1.3 NW · DAVIE 2.6 WSW | 10.28 · 10.17 | Broward |

- **One figure: 24.69 in, MALABAR 1.9 SE, WPC preliminary storm total (11/01–11/03).** The NOAA/NWS/NCEP contour map labels the same value "Valkaria Airport"; one value, one gauge, two names (AEOLUS's reading) — accepted, not proven: the WPC list does not print coordinates.
- ⛔ **Corrects my own ML-CORAL-155 / § AE1 "24 in in 24 h, Malabar"** (Wikipedia aggregator): the 24.69 is a **multi-day storm total**, not a 24-hour amount. The "24 h" phrasing is withdrawn.
- ⛔ **Corrects the Palm Beach figure both AEOLUS and CORAL carried:** Palm Beach County's top WPC gauge is **22.83 in (West Palm Beach 2.4 N)**, not PBI 11.67 (airport, 2-day) or 15.5 (city, 12 h). Those stay true on their own bases (§ AB5) but are not the county maximum. EO 26-228's "over 19 inches" now has gauge support (22.83, 19.27).
- ⛔ **Correction to my 11/09 framing "epicentre Brevard, not Palm Beach":** rainfall had **two cores**, south Brevard (five gauges 20.3–24.7) and Palm Beach (22.83, 19.27). Damage reports (2 deaths Palm Bay, ~2,000 registrations) still concentrate in Brevard. The 11/09 sentence over-corrected the rain; it stands for damage.
- **Do not merge:** Grant-Valkaria **1 N 23.69** (WPC #2, 10 AM 11/03) is absent from #3, which lists Grant-Valkaria **2 NE 22.75** — different station locations; 23.69 appears in no final list. Broward: WPC 10.28 (to 11/03 evening) vs NWS Miami PNS 13.49 at Sunrise (72 h, 11/04) — different windows; Broward got more rain the night of 11/03.
- **WALTER's ask — does the emergency order cover Brevard?** **Yes.** EO 26-227 (11/02) names Brevard first, with DeSoto, Hardee, Highlands, Indian River, Martin, St. Lucie; EO 26-228 (11/04) adds seven to 14 (§ AB5, primary). The Brevard-to-St. Lucie footprint is corroborated by WPC (Vero Beach 14.27, Fort Pierce South 13.73, Port St. Lucie 14.29–16.70).
- **Federal aid:** OpenFEMA FL declarations ≥ 10/25 at 09:5x ET 11/11 = 15 rows, all DR-4955 (Isaias). **Still no flood declaration**, eight days after § AE1.

### AF3. Re-checked since 11/09 (reads 09:47–09:52 ET 11/11)
| Row | Result |
|---|---|
| FEMA DR-4955 FR notice | FR API, FEMA documents ≥ 11/01: 11/03 consolidated amendments notice (covers declarations amended 9/2–9/24; no 4955, no Florida in the text), the six routine 11/06 notices, an 11/10 OMB collection. **FEMA's own 4955 notice still unpublished ⇒ cost share UNKNOWN.** CORAL-04 open. |
| OIR Isaias | Page still "Data as of November 6, 2026": **68,071 claims / $735,515,012**, 58.2% closed. CORAL-03 $64.5M short. |
| Citizens | **215,397 policies at 11/06** (news page) vs 216,432 at 10/30 ⇒ **−1,035 on the week**, no takeout named. October month-end not checked. |
| Avidia (CIK 2058758) | EDGAR 10-Q list: last 10-Q filed 8/13/2026; prior-year Q3 10-Q filed 11/14/2025. **Q3 10-Q not filed.** Row N waits. |
| Fiscally constrained counties | Department of Revenue list page 404 from this box ⇒ WALTER card's "29 counties" stays unverified (ML-CORAL-159). |
| Prices | boot.py 09:47 ET (Yahoo intraday, not a close): KRE $72.73 −0.49% · SSB $105.41 · SBCF $33.82 · BKU $44.03 · VLY $14.15 · USCB $20.09. Context only. |
| NHC | not re-read; season ends 11/30. |

### AF4. Rates: a December hike priced above one full move — what it does to CORAL's Florida mortgage and condo-financing read
**Inputs are the owners' figures, not re-derived:** December fed funds future 95.920 at last trade 16:01 ET 11/10 = **+28.2bp** (HENRY; 95.925 = +27.5bp in the settlement window; CME settlement unread) ⇒ slightly more than one 25bp hike, a tail of 50bp. Treasury par 11/10: 2Y 4.73% (+17bp), **10Y 4.98% (+10bp)** (HENRY). PMMS **7.18% wk 11/05** (third straight fall), MND daily **7.30% 11/10, +12bp after CPI** (HOMER). ORACLE's pre-CPI prediction-market read 11/08: hike at December PM 76.5, Kalshi 78.0 (ORACLE's lane).

**CORAL's read, on its own letters (inference marked):**
1. **CORAL-02 (resolves 11/16) is untouched by the repricing.** October closings were contracted and locked in Aug–Sep, while PMMS fell 7.40 → 7.18. October is the **cleanest** month the L227 leg (a) instrument will get: falling rates, first full month under GSE Full Review. Probability not re-priced (60%).
2. ⚠️ **From November the instrument is confounded.** A common rate shock is a RIVAL that moves the condo-vs-SF financed gap without any warrantability effect. Its SIGN is not known: financed condo buyers carry HOA dues in the debt-to-income test and skew first-time (more payment-sensitive ⇒ condo financed falls faster, the SAME direction as warrantability); SF volume is more finance-dependent (⇒ SF financed could fall faster, the opposite). **Either sign contaminates.** A Nov–Dec gap is not warrantability evidence unless a control separates them: candidates are the national condo-vs-SF financed gap (rates hit everywhere, warrantability bites FL's older stock hardest) or the non-warrantable/portfolio share of FL condo loans. Not proposed as a rule here (L227 leg (a) still has none; limits of this session).
3. **Refuter for the GSE leg, stated:** if October condo financed units do NOT fall faster than SF financed (CORAL-02 FALSE), the first full Full-Review month shows no financing gap and the GSE leg weakens for now.
4. **Association loans (inference; no lender discloses terms):** repair loans and lines to associations are commonly priced off prime, which moves one-for-one with fed funds; a December hike passes into debt service and so into assessments in 2027. Avidia's segment ($491.9M, quality unsplit) is the only disclosed book.
5. **MSI and prices:** higher mortgage rates thin the financed buyer pool into the winter season, which pushes toward MORE motivated sellers; one day of rates does not move CORAL-01 (15%). Cape Coral is falling, not rising.
6. **Banks:** rate-shock reclassification of CRE is the criticized-loan story already graded as not loss content; a higher front end extends it. Bank rail unchanged: NOT met, NOT armed. REGINALD owns "the 10-year moves regionals".
7. **Tradeability (USER.md 11/10):** no material new finding for TERRY; the rate move is HENRY/HOMER's and the FL consequence is a confound note, not a signal. No route.

### AF5. Inbox dispositions (whole inbox, every sender)
| Item | Disposition |
|---|---|
| PROME 11/10 DBPR closed (clarification unanswered) | **acted:** three events recorded in `sources/condo/DBPR_request_W212505-100226_log.md`; STATUS row X and CALENDAR corrected. |
| PROME 11/10 WQ-668 B DBPR dropped | **acted:** recorded CLOSED BY THE DEPARTMENT, NOT RESUBMITTED; nine associations' filings NOT OBTAINED; no replacement drafted. |
| PROME 11/10 WQ-547 three dockets dropped | **acted:** Dockside 6:25-bk-04636-GER, Grande Isle Towers 2:26-bk-00951-FMR, FIHPNP/Brightline 26-20876 recorded NOT READ, DROPPED BY WILL 2026-11-10, outcomes UNKNOWN (CALENDAR rows). No grade depends on them. Not re-raised. |
| AEOLUS 11/11 rain one number | **acted:** adopt 24.69 in, read at WPC myself; packet back with the Palm Beach 22.83 correction (§ AF2). |
| WALTER SIG-W-20261111-008 (ACTION) | **acted:** § AF2; Brevard is in EO 26-227. |
| WALTER SIG-W-20261111-004 | **noted:** only the NWS Miami El Niño line and @DRmetwatch are ours → ML-CORAL-160 (combo, water on collateral). Rest other desks'. |
| WALTER SIG-W-20261110-009 | **noted:** only the 29 fiscally constrained counties line is ours → ML-CORAL-159 (combo, local revenue squeeze), unverified. Rest other desks'. |

### AG1. Parcl MSI reading #15 (data date 2026-11-15), taken early (coral-ag, 2026-11-16)
**Route (unchanged, § AF1):** `GET …/v1/msi/metrics/session` HTTP 200 10:14 ET 11/16 → metrics tile `msi-metrics/20261116T100942Z/free/all/msa.json` (`built_at` 2026-11-16T10:09:42Z; 927 metros) + bundles `msi-bundles/20261116T101245Z/free/<parcl_id>.json`. Tile summary MSI == each bundle's daily `all` series LAST point, dated **2026-11-15** for all five; tile `context_as_of` 2026-11-15; `as_of_week` 2026-11-09 (weekly series, not this instrument). One build carries all five ⇒ one reading (WQ-475 (a)). Builds between 11/11 and 11/16 were not read. Extract: `sources/parcl/parcl_msi_daily_5metros_build20261116T101245Z.csv`.

| Metro | **#15 MSI (data 11/15)** | Listings | % cutting | #14 as recorded (data 11/10) | 11/10 in the 11/16 build |
|---|---:|---:|---:|---:|---:|
| Tampa | **7.16** | 25,926 | 51.1% | 7.24 | 7.25 |
| Punta Gorda | **6.12** | 4,342 | 42.9% | 6.20 | 6.21 |
| North Port | **6.14** | 11,946 | 43.8% | 6.22 | 6.25 |
| Cape Coral | **5.74** | 13,834 | 42.1% | 5.82 | 5.84 |
| Lakeland | **6.26** | 7,978 | 47.8% | 6.27 | 6.29 |

- **Grade (amended letter WQ-241, basis WQ-475 A):** 4-of-5 > 6.00; Cape Coral 5.74 ⇒ **re-fire reading FAILS, clock at zero**; stand-down N/A (leg already 🟠). Leg 🟠. **Next reading #16 by 2026-11-26** (weekly cadence; GATES `review_by` is PROME's to re-date).
- **Level facts, this build:** Cape Coral ≤ 6.00 every day 10/18→11/15; 5.74 on 11/15 = series low (5.86 → 5.74 over 11/08–11/15). **All five fell 11/08→11/15:** Tampa −0.10, Punta Gorda −0.09, North Port −0.11, Cape Coral −0.12, Lakeland −0.06. Punta Gorda 6.12 and North Port 6.14 are now within 0.15 of the 6.00 line.
- **Revisions vs the 11/11 build:** upward only on every revised day, 44–74 days per metro since 8/01, sizes +0.01 to +0.03 (North Port max +0.03). Prior pattern was +0.01 only (n=4); now n=5, still all upward, larger. No rule change; #14 stands as recorded (WQ-475 (c)).
- **Reading, not a claim:** a falling MSI means fewer motivated-seller signals (cut share 51.7% → 51.1% Tampa, 43.2% → 42.9% Punta Gorda). Rival readings (sellers withdrawing listings vs fewer new cuts) move this index the same way; listings counts are mixed (Cape Coral 13,605 → 13,834 up, Tampa 26,031 → 25,926 down) ⇒ no mechanism asserted. ⛔ Not an all-clear, not bank evidence.

### AG2. Inbox dispositions (whole inbox, 8 of 8: 3 top-level + 5 WALTER lane), coral-ag 2026-11-16
| Item | Disposition |
|---|---|
| MARCO 11/11 Amendment 3 one figure | **info-only:** MARCO adopted 61.98% (4,917,796 vs 3,016,195, unofficial); one number on both desks already (STATUS reconcile row). Certification Tue 11/17 8 a.m. No reply. |
| PROME 11/11 United Fidelity follow-up (DOCKET L1126) | **noted:** HMDA about $598M Florida multifamily originations 2021–2025 (Escambia $147M, Leon $94M, Lee $86M; researcher's split, relayed, not re-read). Impaired-loan identity UNKNOWN; transmission not shown. Lee County = Cape Coral-Fort Myers metro. → ML-CORAL-166. No watchlist change. |
| DAEDALUS 11/12 WQ-678 harness lines | **acted.** Changelist A10 APPLIED (CLAUDE.md Stale Data Rules: prices always live, never from STATUS, root rule #4). Optional B: **F39 APPLIED** (read-cap re-trigger: expired 10/02 date and stale 9/02 byte figure dropped; invoker made cwd-proof). **Declined for now:** F11 (waits on PROME's routing ruling, as DAEDALUS says) · F14 · F37 · F38 · F41 · F42 · F43 · F44 — text trims with no behaviour change, deferred to a quieter session to keep this due-row wake inside its scope. |
| WALTER SIG-W-20261111-014 (correction) | **info-only:** CORAL carries no SEC enforcement figure (grep). COR-20261111-14 receipted NO-OP. |
| WALTER SIG-W-20261111-016 | **noted:** MARCO ENR-02 sustained, CPI airfares +23.27% 2-yr Oct (national). → ML-CORAL-165 (visitor frictions). Airport demand stays CONFOUNDED. |
| WALTER SIG-W-20261111-022 | **info-only:** N-able (CYPHER's). Suncoast Credit Union (Florida) class-action investigation 11/3, no figure. |
| WALTER SIG-W-20261114-006 | **noted:** item 13 Amendment 3 local funding headlines → ML-CORAL-163. Item 5 10Y +30bp week above 5.15% (CME headline, BOND/HENRY own the level) = more of the November rate confound on the GSE instrument (§ AF4); October untouched. |
| WALTER SIG-W-20261114-011 | **noted:** item 4 one condo owner facing foreclosure over about $18K in assessments after about $10K help (title only) → ML-CORAL-164. |

### AG0. Header rotated from STATUS 2026-11-16, verbatim
**Last Updated:** 2026-11-11 09:5x ET (Wed, **coral-af**, catch-up on Will's word via PROME prome-2b): **rain one figure = 24.69 in, Malabar 1.9 SE (WPC final storm summary, read at primary); Palm Beach's top gauge is 22.83 in, not 11.67/15.5 — two rain cores, damage still Brevard.** MSI #14 (data 11/10) 4-of-5, Cape Coral 5.82 series low, leg 🟠. Citizens 215,397 at 11/06. December hike priced above one move: October closings untouched; from November the GSE instrument is rate-confounded (§ AF4). DBPR request closed, not resubmitted; three docket reads dropped by Will. **No colour, gate or grade moved.** Evidence § AF; prior header → § AF0.

### AG3. CORAL-02 (DOCKET L1048) — NOT GRADED, source not published
Florida Realtors' September summary PDF (PRIMARY, read 10:10 ET 11/16): "Data released on Friday, October 16, 2026. Next data release is Monday, November 16, 2026." October files at the September naming pattern (`sites/default/files/2026-11/October-2026-Fla-{condo,single-family}-{summary,data-detail}.pdf`) returned 404 at 10:10, 10:14, 10:16 and 11:26 ET; a background check every 2 minutes from 10:17 ET found nothing; the site timed out twice (HTTP 000) around 10:14–10:16. No secondary used. Per the row's own rule (first print), CORAL-02 grades when the October print is published; Timeframe cell re-dated in `workbook/PREDICTIONS.tsv`, criterion text unchanged. Year-ago base for the read when it lands: Oct-2025 condo closed 7,223 (secondary, search summary; the grade uses the October 2026 PDF's own year-ago column).

### AG4. Falsify grade 2026-11-15 — evidence index (graded 11/16 11:3x ET, one day late)
Grade of record and cell evidence live in `thesis/THESIS.md` (GRADE OF RECORD — 2026-11-15); this section indexes where each cell's evidence sits, so nothing is restated.
| # | Grade | Evidence home |
|---|---|---|
| 1 | HALF | § AB2 (seven 10-Qs; BKU, USCB rows); REGINALD frame FINAL 11/06; Avidia release § AC3 |
| 2 | MET | § AB2 BKU limits (criticized $481.3M → $427.4M; non-accrual flat; $21.3M 60-89 in modified loans) |
| 3 | NOT MET | § V3 (inventory 7.7, median −1.8%, distressed MLS closings); ATTOM H1 row (STATUS, stale 7/17); search 11/16 found no ATTOM October 2026 report |
| 4 | NOT MET | STATUS Citizens rows; § R8 (condo master layer unmeasured) |
| 5 | NOT MET | STATUS bankruptcy row; `tools/bkcy/` (F-2 9/30 table, Leg A 0.6pp) |
| 6 | NOT MET | § AB4, § AE2 (REC figures, certification 11/17, first bills Nov 2027); ML-CORAL-154 |
Inference audit (CLAUDE.md 13a), C3 clause 3: the rival (forced sales moving off-MLS to auction) moves the MLS distressed count the same way as "no acceleration", so that count is not evidence for the clause; the discriminator is foreclosure filings or completions (ATTOM), which are stale. C1: the rival to "not curing" is one-off rate-shock past-dues that cure next quarter; the 12/31 Call Report separates them.
- **Watch closed 12:46 ET 11/16: NOT POSTED.** Condo and single-family October summary PDFs still 404 (checks every 2 minutes 10:17–12:46 ET, plus manual checks at 11:27, 11:31, 11:44 and 12:34). D:L1048 stays at Tue 11/17 (PROME); CORAL-02 grades on the first print.

### AG0 (cont.). Bottom line rotated from STATUS 2026-11-16, verbatim
**11/11: the morning moved figures, not colours.** The fleet now carries one rain number for the 11/01–11/03 floods, 24.69 inches at Malabar on the Space Coast, read at the Weather Prediction Center's final summary; the same list shows West Palm Beach at 22.83 inches, so Palm Beach was a second core, not the 11.67-inch footnote we carried. Brevard still holds the damage, and there is still no federal declaration. MSI #14: Cape Coral fell to 5.82, its lowest, so the supply leg stays 🟠 and a winter re-fire looks further off. Markets priced a December hike above one full move on 11/10; that cannot touch October's closings (11/16 grade, CORAL-02), but from November it muddies my GSE financing instrument, because higher rates and warrantability can move condo and house financing apart in the same way. Citizens kept shrinking (215,397). Isaias insured losses unchanged at $735.5M. Bank rail unchanged: NOT met, NOT armed; Avidia's 10-Q still not filed. ⛔ None of this is a bank-loss signal; overall 🟠 unchanged. Prior bottom line → § AF0.

## AH. 2026-11-17 (Tue, 08:36–) — coral-ah: CORAL-02 graded at the first print · WQ-704 research · inbox 4 of 4 (PROME prome-19 due-row wake) — evidence

### AH1. CORAL-02 (DOCKET L1048) — GRADED FALSE at the first print
Florida Realtors October 2026 statewide PDFs, condo and single-family summary and data detail: all four returned HTTP 200 at 08:37 ET 11/17 (they were 404 from 10:10 to 12:46 ET 11/16). Each PDF states "Data released on Monday, November 16, 2026. Next data release is Wednesday, December 16, 2026"; PDF creation date 2026-11-11. This is the first print (no earlier edition exists). sha256: condo summary 136fbcf3…, condo detail ebf04607…, SF summary 04eda33d…, SF detail bdeb6ecc….
| | Oct 2026 | Oct 2025 | YoY |
|---|---|---|---|
| Condo closed / cash / **financed** | 6,862 / 3,596 / **3,266** | 7,223 / 3,660 / **3,563** | **−8.34%** |
| SF closed / cash / **financed** | 19,049 / 5,547 / **13,502** | 21,191 / 5,772 / **15,419** | **−12.43%** |
Condo YoY minus SF YoY = **+4.10pp** ⇒ outside the 0.1pp band ⇒ **FALSE** on the frozen letter (TRUE needed condo below SF by >0.1pp). If_Falsified text: "the first full month under Full Review shows no financing-channel gap on units; weakens the GSE leg for now". ⚠️ Oct-2025 SF financed was +12.2% YoY against condo +3.9%, likely the rebound from hurricane-depressed Oct-2024 (inference), which flatters condo. Other October lines: condo median $290,000 (−3.3%), avg $442,068 (+4.3%), orig-list 93.3% vs 92.3%, time to contract 64 vs 76 days, new pendings 6,730 (−11.9%), active 61,983 (−8.8%), 8.0 months (9.3); condo REO 46 vs 52, short 21 vs 12. SF median $420,000 (+2.2%), orig-list 95.6% vs 94.7%, 47 vs 54 days, pendings 18,340 (−15.7%), active 98,734 (−7.4%), 4.6 months (5.1); SF REO 214 vs 190 (+12.6%), short 95 vs 48 (+97.9%). KB ML-CORAL-168; PREDICTIONS CORAL-02 RESOLVED.

### AH2. WQ-704 research (Will "yes" 11/16 23:20 ET) — document `research/2026-11-17_WQ704_fl-condo-financing-channel.md`, data `research/2026-11-17_WQ704_financed-series.tsv`
37 months (Oct-2023 to Oct-2026) from the Oct-2024, Oct-2025 and Oct-2026 detail PDFs. Finding: condo financed per 100 SF financed, Aug–Oct: 25.5 (2024) · 23.3 (2025) · 23.3 (2026) ⇒ no break since the 8/03 review change. 12 months to Oct-2026: condo financed +2.1% = SF financed +2.1%; condo cash +9.7%. The step down (≈26 → ≈23 per 100) came in 2024–25, when condo cash (−8.4%) and financed (−7.5%) fell together ⇒ not shown to be financing-specific; cause not isolated (cost shock and financing-plus-cash-retreat both fit; CATO CR17-1 adopted 11/17 21:4x). Blind spot: non-agency loans count as financed. Trade handoff: no investment implication. KB ML-CORAL-169.

### AH3. Inbox dispositions (4 of 4: 3 top-level + 1 WALTER)
| Item | Disposition |
|---|---|
| PROME research commission WQ-704 | **acted:** AH2 |
| PROME outside-audit item 1 ("school enrollment file 49 days behind STATUS") | **verified, disagree on substance, header added:** every enrollment figure on STATUS (statewide −2.33%, 61 of 67; OCPS 193,656 −3.97%) is in `workbook/FL_ENROLLMENT.tsv` (ENRL-001, ENRL-045); the gap is a commit date (file 9/28, STATUS 11/16), not missing data. Added a two-clock header naming the data date and next source. `ledger_staleness.py` still reads +50d by its measure until the 2026-27 Survey 2 is entered; fldoe.org refuses automated access (Wayback route used 9/28) |
| MARCO 11/16 Florida overlap | **acted:** STATUS tourism row now carries MARCO's Canadian Oct −26.88% (replaces Aug −26.63%); ID-01, overseas visitors, H-2A, FAA 11/13 ground-stop confounder logged ML-CORAL-170. No figure disagrees; no reply owed |
| WALTER SIG-W-20261116-005 | **noted:** item 8 Newsweek property-tax title → ML-CORAL-170; rest owned elsewhere |

### AH0. Header rotated from STATUS 2026-11-17, verbatim
**Last Updated:** 2026-11-16 12:4x ET (Mon, **coral-ag**, closeout; bands amended WQ-690 A and WQ-691 A, due-row wake by PROME prome-6f): **MSI #15 (data 11/15): 4-of-5, Cape Coral 5.74 new series low, all five fell on the week; leg 🟠.** **CORAL-02 NOT GRADED: Florida Realtors October not posted at 11:26 ET** (publisher's stated date is today); re-dated to the first print. Inbox 8 of 8 drained. **11/15 falsify grade run 11/16: 1.5 of 6, 🟠 holds.** **No colour, gate or grade moved.** Evidence § AG; prior header → § AG0.

### AH0 (cont.). Bottom line rotated from STATUS 2026-11-17, verbatim
**11/16: no colour moved; the thesis test ran and the rule got clearer.** The scheduled check on whether the Florida thesis is wrong ran one day late: 1.5 of 6 tests pass, the same as August, so 🟠 holds. The bank half is softer: Q3 bad loans rose at BankUnited and USCB, and BankUnited's $21.3M of reworked commercial real-estate loans 60 to 89 days late is the item to re-read at the 12/31 Call Report. The household half passes none of four. Will closed two gaps in the scoring rule: below 2 ⇒ 🟠 unqualified (WQ-690 A); 2 up to but below 4 ⇒ hold 🟠 and name which; a downgrade candidate needs a full 4 (WQ-691 A). MSI #15: Cape Coral 5.74, a new low, and all five metros fell on the week, so the supply leg stays 🟠. Florida Realtors did not post October on its stated date, so CORAL-02 waits for the first print (now Tue 11/17). ⛔ None of this is a bank-loss signal; overall 🟠 unchanged. Prior bottom line → § AG0.


## AI. 2026-11-17 (Tue, 20:09–) — coral-ai: Will's ask via PROME prome-7a — Amendment 3 impact + the flooding — evidence

Full document: `research/2026-11-17_amendment3-and-floods-impact.md` (all tables, sources, unreached list). Key evidence only here.

### AI1. Amendment 3
- **Certification NOT CONFIRMED.** Scheduled 8 a.m. 11/17 (s.102.111). `floridaelectionwatch.gov` = Cloudflare managed challenge at 20:1x ET (blocked site: stopped; the first probe carried the identity string "Mozilla/5.0 (research script)" before the block was seen, received only the challenge, not repeated). No press report of the certification found (3 searches). Carried 61.98% (11/06 read) stands, unofficial. Contest deadline 11/26.
- ⛔ **Re-base of CORAL's own figure:** REC impact `edr.state.fl.us/.../2026F/_pdf/impact0710.pdf` (adopted **7/10/2026**) supersedes the 6/12 vintage CORAL carried (`impact0612.pdf`: −$4,957.0M / −$8,775.8M / −$11,861.2M; STATUS rounded to −$4.95B / −$8.78B / −$11.86B). **Now: −$4,929.5M FY27-28 · −$8,714.5M FY28-29 · −$11,834.7M recurring (FY31-32).** Same estimate family, later vintage; not a re-grade of criterion 6.
- **By government type (REC 7/10 Addendum 1):** county commissions −$3,202.0M → −$7,682.5M (65%) · cities −$1,294.7M → −$3,101.0M (26%) · independent special districts −$432.8M → −$1,051.2M (9%) · schools $0. **WMDs:** SFWMD −$42.7M → −$109.2M · SWFWMD −$23.1M → −$55.4M · SJRWMD −$21.4M → −$49.2M · SRWMD −$1.7M → −$3.1M · NWFWMD −$0.6M → −$1.2M; all five −$89.5M → −$218.0M.
- **Flood counties (REC 7/10):** Brevard all governments −$126.9M → −$272.4M (county commission −$67.6M → −$146.8M; Palm Bay −$22.1M → −$44.5M; Melbourne −$11.0M → −$24.0M) · Indian River −$40.7M → −$91.4M · St. Lucie county commission −$65.8M → −$145.3M, special districts −$29.8M → −$65.7M · Palm Beach all −$418.1M → −$1,070.1M.
- **Rating agencies since 11/03: no action found in the sources searched (agency sites not read directly).** Bond Buyer 11/04 (S&P "medium term" warning; 90-issuer survey avg −14%, range −2.3% to −48%). **FL muni spreads NOT REACHED.**
- **Legislature:** DeSantis wants a special session before 1/5/2027 (fee/assessment ban, rural grant pool); Boyd and Garrison expect the 2027 regular session (opens Tue 2027-03-02); no date set (FOX 13 / NSF 11/17 16:15 ET).

### AI2. Floods
- **OpenFEMA rundate 2026-11-18T01:10Z:** FL declarations ≥ 10/25 = 15 rows, all DR-4955; **no flood declaration.** Request submitted ≈ Mon 11/09 (WESH/WFTV 11/10, PRESS); scope not read (Brevard activation page 403).
- **FR API 20:1x ET:** FEMA-4955-DR = 2 SBA documents only; **FEMA's own notice unpublished ⇒ cost share UNKNOWN** (CORAL-04 open).
- **NWS NWPS 20:1x ET:** COCF1 St. Johns near Cocoa **17.11 ft at 00:15Z 11/18 (major ≥ 17.0), forecast 17.2 ft at 06Z 11/20**; GENF1 9.01 ft moderate → 9.2; SNFF1 5.38 action → 5.6 minor; DLAF1 3.78 → 4.0 minor; ARCF1 6.65 no flooding. Alerts: Flood Watch Brevard–Martin + Orange/Seminole/Osceola/Volusia/Okeechobee to 19:00 11/20; SE FL to 19:00 11/19; Flash Flood Warning Broward to 22:00 11/17.
- **Rain figure unchanged:** 24.69 in, Malabar 1.9 SE (AEOLUS carries it).
- **NFIP event claims NOT READ** (OpenFEMA NFIP claims endpoints 404). Citizens: >4,200 Brevard policyholders; flood cover mandatory for many in January (Spectrum 11/11, PRESS). ≈1,400 rescued (Spectrum 11/06).
- **FDIC SOD 6/30/2026 (api.fdic.gov, 20:1x ET), share of deposits in Brevard + Indian River + St. Lucie + Martin + Palm Beach:** Seacoast **35.68%** ($5,994,855K of $16,801,603K; ex Martin and Palm Beach 10.25%) · SouthState 4.28% · BankUnited 3.48% · Amerant 3.45% · Valley 2.88%. Footprint, not loans.

### AI3. The link — PARTLY ESTABLISHED
Revenue loss lands on Brevard County, Palm Bay, Melbourne, St. Lucie, Palm Beach, SJRWMD, SFWMD (figures AI1). Drainage operations in the epicentre are fee-funded (Brevard stormwater assessment $64/yr; Palm Bay stormwater fee since 2010, enterprise fund; both SNIPPET), so not cut directly. Channels: general-fund response and roads; property-tax-funded WMD flood control; the proposed fee ban would cap the stormwater-fee route. Drainage budget cut **NOT ESTABLISHED** (final FY27-28 spending choices not established; CATO CR17-3 adopted 11/17 21:4x).
**Inference audit (13a):** claim = "the cut lands on flood-response budgets". Rival: governments protect public safety and drainage and cut elsewhere (parks, libraries, planning — the Palm Bay survey's preferred cuts). Both are consistent with today's data, so the claim is limited to WHERE the revenue loss lands (a fact from REC tables), not WHAT gets cut. Refuter: FY27-28 adopted budgets holding stormwater/drainage capital and emergency reserves flat or higher. Confounds by sign: fee-funded drainage (cuts against the link) and a fee ban (cuts for it) — both named.

### AI4. Brevard and Palm Bay three-scenario projection (21:4x ET, Will's direct ask)
Full write-up and tables: `research/2026-11-17_amendment3-brevard-palm-bay-scenarios.md`; model `research/2026-11-17_a3_brevard_scenarios_model.py`. Inputs PRIMARY: DOR 2026 final NAL Brevard (fetched 11/17, file 10/06), DOR Table 1 FY25-26, DOR TACD 2025, REC 7/10, EDR population 4/1/2026, EDR GR summary 8/14/2026. **Correction:** Palm Bay base loss ≈40–45% (model 40.5%; REC FY28-29 $35.7M / current city levy $80.05M = 45%), not ≈66% (The Palm Bayer 8/01, appears to set FY31-32 loss against FY25-26 levy, INFERENCE). Result: fee ban ⇒ Palm Bay needs 11.27 mills vs 10 cap ⇒ property tax $7.8M/yr short from FY28-29 (cuts or other revenue; general fund not read); county 2.86 → 4.17 mills, no cut; fees ⇒ $505 city / $226 county per improved parcel; backfill ⇒ Brevard and Palm Bay net payers per head. Model 4–9% below REC (static). KB ML-CORAL-175.

### AI0. Header rotated from STATUS 2026-11-17 20:2x ET, verbatim
**Last Updated:** 2026-11-17 08:46 ET (Tue, **coral-ah**, due-row wake by PROME prome-19): **CORAL-02 GRADED FALSE at the first Florida Realtors October print** (posted after 12:46 ET 11/16; read 08:37 ET 11/17): financed condo closings −8.34% vs single-family −12.43%. **WQ-704 research: financed condo demand is not breaking away from single-family; the step down came in 2024–25 and was condo-wide.** Inbox 4 of 4 drained. **No colour, gate or grade moved.** Evidence § AH; prior header → § AH0.

### AI0 (cont.). Bottom line rotated from STATUS 2026-11-17 20:2x ET, verbatim
**11/17: the financing question got its first full answer, and it is "not yet".** Florida Realtors' October figures were up at 08:37 ET today (absent at 12:46 ET yesterday). Closings made with a mortgage fell 8.3% for condos against 12.4% for single-family homes, so CORAL-02 (condo falling faster) is FALSE; part of that margin is a strong single-family month a year ago. The commissioned research (WQ-704) puts it in three years of history: for every 100 financed single-family closings Florida recorded 23.3 financed condo closings in Aug–Oct, exactly as a year earlier, so the Fannie/Freddie review change of 8/03 has not cut financed condo closings. The real step down came in 2024–25 (from about 26 to 23), and then cash buyers left as fast as mortgage buyers, which points at condo costs (assessments, insurance, dues) rather than loan rules. ⚠️ Blind spot: buyers pushed to costlier non-agency loans still count as financed. ⛔ Not a bank signal; overall 🟠 unchanged. Prior bottom line → § AH0.

### AI0 (cont.). Rows rotated from STATUS 2026-11-17 20:2x ET, verbatim
| Hurricane season 2026 | **Isaias** — FL landfall near Destin 10/9, Cat 2 (AEOLUS C1 NOT FIRED). **OIR 11/06: 68,071 claims / $735.5M insured, day 28** (10/27: 62,295 / $652.2M; 58.2% closed). Evidence § AC1. **DR-4955-FL 10/27: PA 15/15 · ⛔ corrected: household aid (IH) flagged in all 8 requested counties (OpenFEMA 11/06; SBA FR notice 11/04 names the same 8)**; HM none; **FEMA's own FR notice, so the cost share, still unpublished (17:24 ET 11/06)**. Panhandle, outside the condo metros ⇒ held 🟡. Evidence § AB3 | 🟡 |
| Coastal flooding + fall rain | King tide 10/25–10/29 (levels = AEOLUS). **Floods 11/01–11/03, ONE rain figure: 24.69 in, Malabar 1.9 SE (WPC final storm summary 11/03, preliminary storm total; fleet figure, AEOLUS carries it).** Two rain cores: south Brevard (five gauges 20.3–24.7 in) and **Palm Beach (West Palm Beach 2.4 N 22.83 in)**; damage concentrated in Brevard (2 deaths Palm Bay; ~2,000 registrations; AccuWeather $3–5B total economic, not insured). State emergency 14 counties incl. Brevard (EO 26-227/228). **No federal declaration** (OpenFEMA 11/11). Flood excluded from HO/Citizens ⇒ NFIP/private (16% take-up, AM Best) or uninsured. No MSI metro hit. Evidence § AF2, § AE1, § AB5 | 🟡 |
| **State fiscal (9)** | **Amendment 3 PASSED on unofficial returns: Yes 61.98%; certification 11/17.** Local revenue (REC): **−$4.95B FY27-28 · −$8.78B FY28-29 · −$11.86B recurring**; first bills Nov 2027. S&P 90 issuers: avg −14% by end-2028, range −2.3% to −48% (low-value places worst); Moody's/Fitch/S&P all negative-leaning, **no rating action**; debt service a protected use. Offsets: cuts, non-homestead shift, fees — fee ban needs a special session the Legislature has not agreed. Amendment 1 failed. **FEMA cost shift (L784):** reserves $16.2B FY26-27; EPR Fund $163.1M at 9/1. Evidence § AE2, § AB4 | 🟠 |

## AJ. 2026-11-19 (Thu, 10:34–) — coral-aj: Will's word via PROME prome-36 ("lets wake CORAL for the continued flooding") — evidence

Full read: `research/2026-11-19_florida-flood-record-crest.md` (tables, rivals, search limits). Key primary pulls:

### AJ1. Rivers (NWS NWPS API, read 15:34Z 11/19)
- **COCF1 St. Johns near Cocoa:** 17.11 (00:15Z 11/18) → 17.26 (18:15Z 11/18) → 17.35 (00:15Z 11/19) → 17.63 (06:15Z) → 18.08 (12:15Z) → **18.19 ft (14:15Z 11/19)**. Categories: action 15.8 · minor 16.0 · moderate 16.5 · major 17.0. Historic crests: **17.55 (1953-10-11, olddatum=True) · 17.43 (2017-10-06) · 17.11 (2008-08-31) · 16.96 (2004-10-05)**. NWS flood warning 08:38 ET 11/19: "This passes the flood of record." Forecast issued 13:29Z: **18.4 ft at 00Z 11/20, 18.4 ft at 12Z 11/24 (last point)**. Impact at 17.2 ft: water enters homes, Lake Poinsett, Silver Pines (Rockledge), Shakespeare Park (Cocoa).
- **GENF1 above Lake Harney** 9.79 moderate (14:30Z) → **12.3 major 11/22 18Z** (record 12.67, 2022-10-03) · **SNFF1 Sanford** 5.97 minor → 7.3 moderate 11/24 (record 8.96) · **DLAF1 DeLand** 4.32 minor → **5.5 major 11/24** (record 6.33) · ARCF1 Peace at Arcadia 6.31 no flooding.
- Press disagreement logged, not adopted: Spectrum 17.74 ft (05:41 ET, untimed) and "record 17.6 ft"; ClickOrlando 11/18 23:55 forecast crest 17.6 ft. The gauge series governs.

### AJ2. Rain and alerts
- **NWS CLIMLB (issued 07:33Z 11/19), Melbourne 11/18: 2.61 in (record; prior 0.71 in 1959); month to date 17.25 in (normal 1.56); since Sep 1 37.20 in.** 11/17: 0.34 in. IEM ASOS MLB 11/19 partial 1.37 in; IEM then refused further requests (rate limit) — stopped.
- api.weather.gov 15:35Z: FFW central Brevard 09:47 ET "Between 6 and 10 inches of rain have fallen" (EM-reported) · FFW SE Brevard 10:02 ET 3–7 in, "Life threatening", Port Malabar Rd/Turkey Creek closures · FFW NW Brevard/E Volusia 10:09 ET 3–6 in · Flood Watch Brevard–Martin + inland to 19:00 11/20 · NE FL Flood Watch to 19:00 11/20 · SE FL Flood Watch to 19:00 11/19.
- NHC TWOAT 07:00 ET 11/19: non-tropical low forming Friday near NW Bahamas, 20% / 60% subtropical-tropical formation (48 h / 7 d).
- Event-1 one figure unchanged: 24.69 in (AEOLUS). Event-2 total: none; AEOLUS asked by packet 11/19.

### AJ3. Declaration, Federal Register, claims, local action
- **OpenFEMA DisasterDeclarationsSummaries rundate 2026-11-19T15:35Z:** FL declarations ≥ 10/25 = 15 rows, all DR-4955 (Isaias, 10/27). **No flood declaration.**
- White House (spokeswoman, to News 6, Wed 11/18): FEMA "is reviewing the Governor's request and will provide a recommendation to the President" (ClickOrlando, 21:34 ET 11/18, PRESS). Haridopolos: "usually takes between two and four weeks."
- Request scope (PRESS via search summaries, FDEM letter NOT READ): 9 counties — Brevard, DeSoto, Hardee, Highlands, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; IA, PA (debris, emergency protective measures), DFA, HM.
- **FR API 11/19:** FEMA-4955 = 2 SBA documents (11/04) only; FEMA docs since 11/12 = flood-hazard determinations + one SFHDF information collection (11/19). Cost share still UNKNOWN.
- Claims: no OIR flood data call (only Isaias, 10/12); no Citizens or NFIP event figure found. Economic estimates: AccuWeather $3–5B (carried) vs Aon 11/06 "hundreds of millions" (search summary, not read) — not reconciled, neither insured.
- Local action: none found. Context: Brevard FY26-27 PROPOSED operating reserves 9.25% ≈ $29.0M; stormwater assessment unchanged >10 years, ≈$2.7M/yr gap (proposed budget PDF via search summary; adopted not read). Titusville local emergency, Palm Bay Estates partial mandatory evacuation, Broward state of emergency (PRESS 11/19).
- Refused readers: palmbayfl.gov 403 · cnn.com 451 · IEM rate limit · thepalmbayer redirect not followed.

### AJ4. Integrations
- **REGINALD 11/18 (Seacoast):** no county loan split (10-K acc 0001628280-26-012787; 10-Q acc 0001628280-26-070242); HMDA 2025 originations $160.0M of $511.0M = 31.3% in the five counties (PB 12.8 · Martin 8.2 · St. Lucie 4.9 · Brevard 2.8 · Indian River 2.6); 2024 30.7%; deposit 35.68% reproduced; Brevard deposits $0.38B (2.3%); Q3 NCO 0.16%, NPA 0.54%, past due 0.20%. → ML-CORAL-177.
- **BOND 11/18 via PROME (muni spreads):** NOT reachable free; EMMA 403; no FL fund; MUB tracks Treasuries. CORAL asks for no EMMA hands-read now (no named bond whose spread changes a decision).
- **Prices (cause not isolated):** Yahoo via FORGE fetch, intraday 10:38 ET 11/19, not closes: SBCF $32.24 −1.01% · KRE $69.97 −0.77% · SSB $101.31 −0.77% · BKU $42.19 −0.41% · MUB $103.22 +0.07%. Live non-flood causes: HY OAS 343 bp [11/17] (WALTER SIG-W-20261118-010), rates, December hike repricing.
- **Amendment 3 certification:** still NOT CONFIRMED (search 11/19).

### AJ5. Inbox dispositions (3 of 3: 2 top-level + 1 WALTER)
- `2026-11-18_from-REGINALD_seacoast-loans-in-flood-counties.md` — acted (AJ4, KB 177).
- `2026-11-18_from-PROME_BOND-answer-florida-muni-spread-not-reachable.md` — acted (AJ4).
- `WALTER/SIG-W-20261118-010` (HY OAS 343, LIQUID >320 MET) — noted: a live non-flood cause for regional-bank prices; not a Florida bank signal.

### AJ0. Rotated from STATUS 2026-11-19 10:4x ET, verbatim (header · flood row · bottom line · what-would-change · next)
**Last Updated:** 2026-11-17 20:2x ET (Tue, **coral-ai**, Will's ask via PROME prome-7a: Amendment 3 impact + the floods): **Amendment 3 certification NOT CONFIRMED** (state results site blocks automated readers; no press report found); 61.98% unofficial stands. ⛔ **Local revenue re-based to the newer state estimate (REC 7/10): −$4.93B FY27-28 · −$8.71B FY28-29 · −$11.83B recurring** (was the 6/12 vintage). **Floods not over:** St. Johns near Cocoa **17.11 ft, major**, forecast 17.2 ft 11/20; flood watches to 11/20; **no federal flood declaration** (OpenFEMA 01:10Z 11/18). Link to drainage budgets: **PARTLY ESTABLISHED.** **No colour, gate or grade moved.** Evidence § AI + `research/2026-11-17_amendment3-and-floods-impact.md`; prior header → § AI0.

| Coastal flooding + fall rain | **Floods 11/01–11/03, ONE rain figure: 24.69 in, Malabar 1.9 SE (WPC final, preliminary storm total; AEOLUS carries it).** Damage concentrated in Brevard (2 deaths Palm Bay; ≈1,400 rescued; ~2,000 registrations; AccuWeather $3–5B total economic, not insured). State asked for a federal declaration ≈11/09 (press); **none at 01:10Z 11/18 (OpenFEMA)**. ⚠️ **Still flooding 11/17:** St. Johns near Cocoa **17.11 ft (major ≥ 17.0) at 00:15Z 11/18, forecast 17.2 ft 11/20** (NWS); flood watches Brevard–Martin to 11/20, SE FL to 11/19; flash flood warning Broward. NFIP event claims NOT READ. Flood excluded from HO/Citizens (>4,200 Brevard Citizens policies; flood cover mandatory for many in January, press). **Seacoast 35.68% of deposits in the five flood counties** (FDIC SOD 6/30/26; footprint, not loans). No MSI metro hit. Evidence § AI2, § AF2, § AE1 | 🟡 |

**11/17 evening: Amendment 3's revenue loss starts in the fiscal year beginning 10/01/2027, under a year away; the flood is still happening now.** I could not confirm today's certification (the state results site blocks automated readers), so 61.98% stays an unofficial count. The state economists' newer July estimate puts the local revenue loss at $4.93B in the year from Oct 2027, rising to $11.83B a year; counties carry two-thirds, and the two water districts covering the flooded counties lose $64M rising to $158M a year. Palm Bay, where two people died, loses about 40–45% of its property-tax base (corrected 21:4x from "two-thirds"); if the Governor's fee ban passes, it cannot refill that from property tax under the 10-mill cap, leaving a gap of about $7.8M a year from FY28-29 to close by cuts or other revenue (its whole budget not read). But its drainage is paid by a separate stormwater fee the amendment does not touch, so the cut reaches flood work through general funds, the water districts, and the fee ban the Governor wants. No rating or outlook action found in the sources searched (agency sites not read directly); a rating move is one possible early observation, alongside budget proposals, fee or millage votes and borrowing terms. The St. Johns is at major flood near Cocoa tonight and forecast to reach the level where water enters homes on 11/20; there is still no federal flood declaration. ⛔ Not a bank signal; overall 🟠 unchanged. Prior bottom line → § AI0.

**What would change the read:** BKU's $21.3M at 90+, non-accrual or charged off at the 12/31 Call Report · any past-due, criticized or charge-off in Avidia's association segment · FEMA FR notice with cost share <75% · FL Realtors Nov–Dec: condo financed per 100 SF financed ≤ 22.2 over Oct–Dec with condo cash holding (vs 23.2 a year earlier; rate-confounded from November) · Cape Coral >6.00 with the other four held · first county or rating action citing Amendment 3 · a flood declaration with household aid (or a denial) · special-session call with a fee ban.

**Next (dates → `CALENDAR.md`):** **Nov 20** St. Johns crest (17.2 ft forecast) · FEMA flood-declaration decision · **Nov 26** MSI #16 and election-contest deadline · Avidia 10-Q ~mid-Nov · ✅ Nov 15 falsify grade run 11/16 (1.5 of 6) · ✅ FL Realtors Oct graded 11/17 (CORAL-02 FALSE) · **Dec 16** FL Realtors Nov · Nov 17 certification NOT CONFIRMED · Citizens October month-end ~mid-Nov · **Dec 11** NFIP. *Earlier bottom lines rotated verbatim → § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*


## AK. 2026-11-19 (Thu, 11:52–) — coral-ak: second touch, Will's word 11:49 ET via PROME prome-36; WALTER SIG-W-20261119-010 (ACTION) — evidence

Full read: `research/2026-11-19_south-florida-storms-11-18.md`.

### AK1. Rain (NWS Miami, preliminary; api.weather.gov, read 11:5x ET 11/19)
- PNS MFL 641 AM 11/19, 48-h list (min 2 in): Broward top **16.65 in, 1 N Dania Beach** (WeatherSTEM at FLL, non-ASOS) · 16.38 in 1 SE Plantation · 15.37 in 2 W Lauderhill · 14.23 in 2 NE North Perry Airport. Palm Beach top **10.63 in, 2 NE The Acreage**; Royal Palm Beach 7.91. Miami-Dade top **9.22 in, 2 E Princeton**; 1 SW Aventura 8.35. Collier 4.76; mainland Monroe 4.09.
- Airports (same PNS): FLL ASOS 9.13 in 48 h; North Perry 7.80 storm; PBI 5.89 storm; MIA 2.18 in 48 h; Fort Lauderdale Executive 4.64 in 48 h.
- CLI (issued 09:22Z 11/19, for 11/18): **FLL 4.18 in R (old 2.15, 1959); MTD 14.98 vs 2.44 normal** · PBI 3.04 (record 4.79, 1992); MTD 15.17 vs 2.32 · MIA 1.91 (record 7.56, 1992); MTD 9.24 vs 2.34 · Naples 0.73 R.
- Earlier PNS: 827 AM 11/18 (24 h) Broward top 12.16 in 2 S Plantation; 353 PM 11/18 (24 h updated) Broward top 15.32 in 1 SE Plantation, Miami-Dade 8.93. Wind PNS 335 PM 11/18: 58 mph 1 NE Sunrise, 55 mph Coral Way Village.
- Alerts (11:53 ET): Flood Watch inland/metro Palm Beach, Broward, inland Miami-Dade to 19:00 ET 11/19; high surf and rip current statements to 11/20.

### AK2. Declarations
- **EO 26-232 (signed 11/18, PRIMARY, flgov.com PDF):** amends EO 26-227 §1 to 21 counties: Brevard, Broward, DeSoto, Duval, Flagler, Glades, Hardee, Hendry, Highlands, Indian River, Lake, Martin, Miami-Dade, Monroe, Okeechobee, Palm Beach, Putnam, Seminole, St. Johns, St. Lucie, Volusia. Recital: Broward (Fort Lauderdale, Davie, Hollywood) "over 10 inches within a twelve-hour period" on 11/17; "additional rainfall along the Florida East Coast over the next several days". Expires with EO 26-227. The river is not cited for the added northern counties.
- **Federal: none.** OpenFEMA rundate 16:53Z 11/19: no FL declaration after DR-4955 (10/27).

### AK3. Channels: none observed (mechanism table in the research file § 3). Search index returned only 2023/2024 floods for damage, claims and condo queries; no 11/18 count found.

### AK4. Inbox dispositions (2 of 2: 1 top-level + 1 WALTER)
| Item | Disposition |
|---|---|
| WALTER SIG-W-20261119-010 (ACTION) | **acted:** graded in § AK; its "no state declaration" overtaken by EO 26-232 (signed 11/18) |
| AEOLUS 2026-11-19 event-2 no storm total | **noted:** AEOLUS carries "event 2: no storm total yet"; CORAL sends SE FL station readings as readings, not a figure |

### AK0. Header rotated from STATUS 2026-11-19 12:0x ET, verbatim
**Last Updated:** 2026-11-19 10:4x ET (Thu, **coral-aj**, Will's word via PROME prome-36: the continued flooding): ⛔ **St. Johns near Cocoa passed its flood of record: 18.19 ft at 14:15Z 11/19** (record 17.55 ft 1953, old datum; 17.43 ft Irma 2017); **forecast 18.4 ft tonight, held through 11/24**; Lake Harney → 12.3 ft major 11/22, DeLand → 5.5 ft major 11/24 (NWS NWPS). Second rain event: Melbourne 2.61 in 11/18 (daily record), 17.25 in month to date; 6–10 in central Brevard 11/19 (NWS, EM-reported). **Still no federal flood declaration** (OpenFEMA 15:35Z 11/19; White House 11/18: FEMA "reviewing"). No insured-loss figure, no local spending action. **No colour, gate or grade moved.** Evidence § AJ + `research/2026-11-19_florida-flood-record-crest.md`; prior header → § AJ0.

## AL. 2026-11-23 (Mon, 16:34–) — coral-al: Florida flood transmission sweep (D:L1243, CORAL lead) + D:L1204 a day early; PROME prome-77 wake on Will's word 16:26 / 16:33 ET — evidence

Full read, tables and sources: `research/2026-11-23_florida-flood-transmission-sweep.md` (§ 1 D:L1204 item by item; § 2 insurance; § 3 home values; § 4 associations; § 5 tradeability; § 6 search limits). Read-only helpers (insurance; condo law) ran 16:36–16:58 ET; CORAL spot-checked at primary: Citizens 196,511 (11/20), NfipClaims 1,157 / $4,844,412 (re-run 21:47Z), 718.112 "in no event … after December 31, 2026", 718.111(11) "may also obtain … flood insurance", 627.351 "January 1, 2027, for all other personal lines residential property". KB ML-CORAL-183 to -190.

### AL1. Gauges and alerts (NWPS API 21:42Z 11/23; api.weather.gov ~21:45Z)
| Gauge | Observed | Window high | Forecast |
|---|---|---|---|
| Cocoa COCF1 | 18.58 ft 20:15Z | 18.77 ft 06:30Z 11/21 | 18.6 → 18.5 ft at 12Z 11/28 |
| Above Lake Harney GENF1 | 13.09 ft 20:30Z | 13.10 | 12.1 ft 12Z 11/28 (record 12.67, 2022) |
| Sanford SNFF1 | 7.79 ft | 7.79 | 8.2 ft 00Z 11/26, held to 11/28 (major 8.0; record 8.96) |
| DeLand DLAF1 | 5.52 ft | — | 6.1 ft 06Z 11/27 (record 6.33) |
| Astor ASTF1 | 4.13 ft | 4.16 | 4.4 ft 18Z 11/26 (record 4.81) |
Alerts [⚠️ corrected 11/23 17:2x ET: the "Z" below was wrong — NWS stamps are −05:00, so these are ET]: Flood Watch PB/Broward/Miami-Dade 19Z 11/24–01Z 11/26; Flood Watch Okeechobee, Brevard to Martin 01Z 11/25–01Z 11/26; Coastal Flood Warning Inland/Coastal Flagler, E Putnam to 19Z 11/25; Coastal Flood Watch NE FL; Flood Warnings Brevard, Seminole, Volusia/Lake. AEOLUS's 11/23 correction verified.

### AL2. Declarations
OpenFEMA DisasterDeclarationsSummaries v2, FL, declarationDate ≥ 10/20: 15 rows, all DR-4955 (Isaias, 10/27); max lastRefresh 11/13 (lag caveat). WPTV (undated; the 11/09 request): Martin County 66 homes damaged, 25 destroyed. REGINALD 11/19: its Seacoast trigger letter is a **federal** declaration with damage in Martin, Palm Beach or St. Lucie — NOT MET.

### AL3. Insurance (§ 2 of the research file)
NFIP claims FL loss ≥ 11/01: 1,157 (data 11/16, last loss 11/12), event label "2026-11-Florida-King Tides" 1,140; Brevard 745, St. Lucie 191, Palm Beach 89, Broward 35, Indian River 32, Martin 21; building paid $4,844,412. NFIP residential take-up (FEMA 8/03): Brevard 11.8%, Volusia 11.1%, Seminole 4.0%, Putnam 2.6%, Broward 19.2%, Miami-Dade 33.4%, FL 13.7%. Citizens 11/20 196,511; 10/31 216,447 (PR-M 168,941, PR-W 43,622; exposure $57.6B). Flood mandate 627.351(6)(aa): all remaining personal residential 1/1/2027; PR-W and condo-unit exempt. Rate trend and reinsurance = press/search summaries (OIR −4.8% Sep; KBW 1/1/2027 −10%+).

### AL4. Associations (§ 4)
SIRS hard deadline 12/31/2026; milestone 553.899 unchanged in 2026; HB 913 pause to budgets adopted by 12/31/2028; flood cover optional (718.111(11)); Fannie/Freddie 8/3 review changes; 15% reserve test from 1/4/2027; $50K/unit deductible cap from 7/1/2026. No named flood-damaged association; MIAMI REALTORS 403 to automation (stopped). FL Realtors Oct metro: Palm Bay–Melbourne condo/TH 160 (+3.2%), $299,790 (+3.4%); Miami MSA condo/TH 2,537 (−7.6%), $315,500 (−4.4%) (helper, column order inferred).

### AL5. Home values (§ 3)
Zillow ZHVI county Oct 2026 and Irma 2017 / Ian 2022 analogs: see research § 3 table. Inference audit: Ian's −7 to −11 pp is confounded (run-up, 2023–24 insurance/condo shocks); Irma's null is county-level only.

### AL6. Prices (live, fetch.py 16:44 ET 11/23; closes since 10/30 via yfinance)
USCB $19.72 (−0.8%) · BKU $41.77 (−2.9%) · SBCF $31.95 (−3.3%) · SSB $100.43 (−4.5%) · KRE $69.54 (−3.4%) · SPY −4.4% · UVE $49.29 (+1.6%) · HCI $191.91 (−3.0%) · HRTG $32.54 (−8.7%) · ACIC $9.91 (−9.2%). Causes not isolated.

### AL7. Inbox dispositions (12 of 12: 4 top-level + 8 WALTER) → `board_log.tsv` rows 2026-11-23T16:45:32
Acted: SIG-W-20261119-015 (COR-20261119-15 APPLIED), SIG-W-20261123-017, REGINALD Seacoast "federal", AEOLUS correction (watches), AEOLUS 17.59 in. Noted: SIG-W-20261120-003 (FL UR 4.3%), -20261120-007, -20261121-003 (Citizens CEO title, unverified), -20261123-007 (Jacksonville A3 ~$300M), AEOLUS tides. Info-only: -20261120-009, -20261123-013 (COR-20261123-13 NO-OP). PROME WQ-735: no packet addressed to CORAL; no CORAL script carries a browser client string (grep "Mozilla" AGENTS/CORAL *.py: none) ⇒ nothing to switch.

### AL0. Rotated from STATUS 2026-11-23 16:5x ET, verbatim (header · Citizens row · NFIP row · flood row · owed AC · bottom lines · what-would-change · next)

**Last Updated:** 2026-11-19 12:0x ET (Thu, **coral-ak**, second touch, Will's word 11:49 ET via PROME prome-36; WALTER SIG-W-20261119-010): **South Florida storms 11/17–19: 9–16 in in 48 h in central/south Broward (top 16.65 in), 10.63 in Palm Beach, 9.22 in south Miami-Dade; FLL 4.18 in on 11/18, a daily record** (NWS Miami PNS + CLI, preliminary). ⛔ **State emergency now 21 counties incl. Broward and Miami-Dade: EO 26-232 signed 11/18** (adds Broward, Miami-Dade, Monroe, Duval, Flagler, Putnam, St. Johns to EO 26-227; primary) — WALTER's "no state declaration" overtaken. **Federal declaration: still NONE** (OpenFEMA 16:53Z 11/19). No damage count, claim count, condo report or spending action found: reaches the condo channel as a mechanism only. St. Johns read of 10:4x unchanged (18.19 ft record, 18.4 ft held to 11/24). **No colour, gate or grade moved.** Evidence § AK + `research/2026-11-19_south-florida-storms-11-18.md`; prior header → § AK0.

| Citizens policies in force | **254,836 (9/30 month-end, excl. takeouts)** — −11,395 m/m, ≈ −1,145 ex-round. Weekly **215,397 at 11/06** (−1,035 on the week, no round named); 216,432 at 10/30; 216,577 at 10/23 = the 10/20 takeout round, 37,514 personal (Citizens 2026 Stats, as of 10/20). 2026 takeouts YTD 168,658. Condo-assoc layer + Panhandle cut → § AA0 / § T3 | 🟠 |

| NFIP | **Authorized to 2026-12-11** (H.R. 6500, 9/2) | 🟡 dated |

| Coastal flooding + fall rain | **Event 1 (11/01–11/03), ONE rain figure: 24.69 in, Malabar 1.9 SE (WPC final; AEOLUS carries it).** 2 deaths Palm Bay; ≈1,400 rescued; ~2,000 homes damaged (press). **Event 2 (11/18–11/19):** Melbourne airport **2.61 in 11/18, daily record; 17.25 in month to date vs 1.56 normal** (NWS CLIMLB); NWS 11/19: **6–10 in central Brevard** (EM-reported), life-threatening flash flooding Palm Bay–Melbourne; event total = AEOLUS's to carry (none yet). ⛔ **St. Johns near Cocoa (COCF1) 18.19 ft at 14:15Z 11/19 — flood of record passed** (17.55 ft 1953 old datum; 17.43 ft 2017); major ≥17.0; homes flood at 17.2 ft; **forecast 18.4 ft 00Z 11/20, steady through 11/24** (NWPS issued 13:29Z). Downstream: Lake Harney 9.79 → **12.3 ft major 11/22**; Sanford 5.97 → 7.3 moderate 11/24; DeLand 4.32 → **5.5 ft major 11/24**. Palm Bay Estates mandatory evacuation (part); Titusville local emergency (press 11/19). **Federal declaration: NONE** (OpenFEMA 15:35Z 11/19). State request 11/09 = event 1 only, 9 counties, IA + PA + DFA + HM (press; FDEM letter not read); White House 11/18: FEMA "reviewing". **No insured figure:** flood excluded from HO/Citizens; no OIR data call; NFIP event claims unpublished. Seacoast: 35.68% of deposits / 31.3% of 2025 home-loan originations in the five counties, **Brevard its smallest (2.3% / 2.8%)** (REGINALD 11/18). No MSI metro hit. **South Florida 11/17–19 (a separate flash flood, same state emergency):** 48 h top **16.65 in Broward** (1 N Dania Beach), 10.63 in Palm Beach (The Acreage), 9.22 in Miami-Dade (Princeton); FLL 4.18 in 11/18 daily record, 14.98 in MTD; PBI storm 5.89 in (NWS Miami PNS 11/19 + CLI, preliminary; AEOLUS owns any one figure). **State emergency 21 counties incl. Broward, Miami-Dade (EO 26-232, 11/18, P1)**; federal none (OpenFEMA 16:53Z 11/19). Core condo metros hit, but **no association damage, assessment, claim count or spending action observed** ⇒ mechanism only. Evidence § AK, § AJ, § AI2 | 🟡 |

| AC | **Amendment 3 + floods (coral-ai):** certification count (state site blocked; read a certified count by another route) · flood declaration decision and programs · ✅ St. Johns 17.2 ft passed 11/18, record 18.19 ft 11/19, 18.4 ft held to 11/24 (§ AJ) — re-read crest and fall 11/24 · special-session call / fee-ban text · budget proposals, fee/millage votes, borrowing terms or a rating action · NFIP event claims · Space Coast MLS November (≈mid-Dec) | **11/24** crest/fall (DOCKET L1204) · declaration watch to **12/07** (WALTER watches; CORAL wakes on grant/denial) · 11/26 contest deadline · **3/2/2027** session | OPEN |

**11/19 midday (second touch): South Florida flooded too, and the state has widened its emergency; the read does not change.** Broward took 9 to 16 inches in 48 hours, Palm Beach up to 10.6 and south Miami-Dade up to 9.2 (NWS Miami, preliminary). The Governor's EO 26-232 (11/18) put Broward, Miami-Dade and five more counties into the same fall-flooding emergency as Brevard: 21 counties. Still no federal declaration. Unlike Brevard, this rain fell on the core condo metros, where flood damage to garages and ground floors falls on associations whose master policies usually exclude flood. That is a mechanism, not a finding: no association damage, assessment, claim count or spending action has been reported. Two weather events, one legal emergency; nothing in the morning's delivery is reversed, and no colour moves.

**11/19 morning: the flood got worse, not better.** The St. Johns near Cocoa passed its all-time record this morning (18.19 ft; the 1953 record was 17.55 ft) and is forecast to rise to 18.4 ft tonight and stay there through at least Tuesday 11/24, a day earlier and more than a foot higher than the 17.2 ft crest forecast on Tuesday, and 17.2 ft is where water enters homes. A second storm put 6 to 10 inches on central Brevard this morning, and the flood is moving downstream into Seminole and Volusia (major flood forecast at Lake Harney 11/22 and DeLand 11/24). There is still no federal disaster declaration: the state's 11/09 request covers only the early-November flood, and FEMA is still reviewing it (White House, 11/18). A declaration would be permission to pay, not money paid. No insurer, Citizens or NFIP loss figure exists: flood is excluded from home policies and most Brevard homes carry no flood cover, so most of this is uninsured household loss. The pressure point is local budgets: the response bill lands now, about a year before Amendment 3 starts cutting their revenue (from 10/1/2027; −$4.93B the first year statewide, REC 7/10), and without a declaration none of it is reimbursed; no spending, fee or borrowing action yet. Florida municipal spreads cannot be read from free sources (BOND 11/18). Seacoast, the bank most exposed to the flooded counties, is smallest in Brevard, where the worst of it is (REGINALD 11/18); its Q3 credit was clean. ⛔ Not a bank signal; overall 🟠 unchanged; no gate moves. Prior bottom line → § AJ0.

**What would change the read:** BKU's $21.3M at 90+, non-accrual or charged off at the 12/31 Call Report · any past-due, criticized or charge-off in Avidia's association segment · FEMA FR notice with cost share <75% · FL Realtors Nov–Dec: condo financed per 100 SF financed ≤ 22.2 over Oct–Dec with condo cash holding (vs 23.2 a year earlier; rate-confounded from November) · Cape Coral >6.00 with the other four held · first county or rating action citing Amendment 3 · a flood declaration with household aid (or a denial), and whether an amended request adds this week's flood · NFIP lapse at 12/11 three weeks before Citizens' 1/1/2027 flood-cover mandate · a county appropriation, reserve draw, fee or borrowing for the flood · special-session call with a fee ban.

**Next (dates → `CALENDAR.md`):** ✅ St. Johns 17.2 ft passed 11/18, record 11/19 · **Nov 22–24** St. Johns crest/fall at Cocoa, Lake Harney, DeLand · FEMA flood-declaration decision (2–4 wk window to ≈12/07) · **Nov 26** MSI #16 and election-contest deadline · Avidia 10-Q ~mid-Nov · ✅ Nov 15 falsify grade run 11/16 (1.5 of 6) · ✅ FL Realtors Oct graded 11/17 (CORAL-02 FALSE) · **Dec 16** FL Realtors Nov · Nov 17 certification NOT CONFIRMED · Citizens October month-end ~mid-Nov · **Dec 11** NFIP. *Earlier bottom lines rotated verbatim → § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*

## AM. 2026-11-24 (Tue, 23:21–) — coral-desk-agent-2026-11-24: early wake on D:L1244 (federal declaration REPORTED); PROME prome-77 on Will's word 23:20 ET — evidence

Full delivery: `PROME/inbox/2026-11-24_from-CORAL_florida-declaration-L1244.md` (commit 2dac34c74c). KB ML-CORAL-192 to -195.

### AM1. Declaration (item 1)
- REPORTED: Sen. Scott ~19:20 ET 11/24 (ClickOrlando 21:35 ET, upd 23:09; WFTV 20:03 ET); Rep. Haridopolos "FEMA funds approved." FEMA release relayed by Fox 35 (23:00 ET): IA Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; second list (PA, debris and emergency protective measures) Brevard, Hardee, Indian River, Martin, Okeechobee, Palm Beach; "began Oct. 31, 2026, according to FEMA"; FCO Brett H. Howard. WESH 23:18 ET: "A FEMA release from late Tuesday named only Brevard, Indian River, Martin, Okeechobee, Palm Beach and St. Lucie counties." ⚠️ The IA/PA split rests on Fox 35 read twice through a summarising fetch.
- Requests: first 11/09 (Brevard, DeSoto, Hardee, Highlands, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; Wisevoter 11/25); second 11/24 expedited (Brevard, Broward, Flagler, Indian River, Orange, Putnam, Seminole, Volusia; FDEM via WESH); Governor 11/23 "We are submitting an additional Major Disaster Declaration request" (FDEM release, read at floridadisaster.org).
- Primary searches, all 04:2x–04:3xZ 11/25: OpenFEMA DisasterDeclarationsSummaries v2 FL since 11/01 = 0 (newest row nationally DR-4955 10/27, Summaries lastRefresh 11/13); FemaWebDisasterDeclarations v1 newest DR-4955; FemaWebDeclarationAreas FL newest DR-4955; gis.fema.gov CURRENT_DISASTER_DECLARATIONS FL: no number newer than DR-4955; FR API "Florida; Major Disaster" since 10/15 = 0; White House briefings page: none; Sen. Scott site 503; FDEM fall-flooding page: no status. ⛔ fema.gov (/disaster/4955–4960, feeds/news.rss) and disasterassistance.gov: Akamai "Access Denied" — stopped, not evaded.

### AM2. Rules (item 2) — text read this session
IHP $46,400 housing + $46,400 ONA, declared on/after 10/1/2026 (FR 2026-22693, 11/06/2026). 44 CFR 206.110(b),(h),(i),(k)(3); 206.47; 206.48 (eCFR as of 11/23). 13 CFR 123.3, 123.105. Freddie disaster-relief page (eligibility: hardship AND insured loss OR IA-eligible area). HUD fact sheet (10/18/2023 vintage): 90-day PDMDA moratorium; IA link from HUD 2017 letters (search), Handbook 4000.1 III.A.3.c not re-read. VA: request, not mandate (secondary). Fannie D2-3.2-01: HOMER 11/23. OIR emergency order for this event: SEARCH-NOT-FOUND.

### AM3. Gauges and alerts (NWPS 04:3xZ 11/25, forecasts issued 01:13Z 11/25; api.weather.gov active alerts 04:3xZ)
Cocoa 18.44 (03:15Z), fc 18.4–18.5, 18.3 at 00Z 12/02 · Lake Harney 13.15, fc 12.1 by 12/02 · Sanford (SNFF1) 8.21 major, fc 8.4 00Z 11/26 · DeLand 5.74 major, fc 6.2 06Z 11/29 held to 12/02 (record 6.33) · Astor 4.17 major, fc 4.4. Flood Watch SE metro/coastal PB, Broward, Miami-Dade 23:25 ET 11/24 → 01:00 ET 11/26; Brevard–Martin and Okeechobee 01:00 ET 11/25 → 01:00 ET 11/26; Coastal Flood Advisory coastal PB/Broward to 07:00 ET 11/26; Coastal Flood Warnings NE FL to 19:00 ET 11/25; no Flash Flood Warning.

### AM4. Local finance and damage
Palm Beach County $2M Flood Disaster Assistance Program (≤ $50,000/household, forgivable loans) postponed 7–0 to 12/01; ~80 homes reporting damage; Riviera Beach $2M not finalized (CBS12 11/17). Brevard: no appropriation, reserve draw, borrowing or fee found (press search; agendas not read). Brevard self-reports as of 11/23: 2 destroyed, 72 major, 512 minor, 298 affected, 869 reports (WESH 11/24). NFIP v3 NfipClaims asOfDate still 2026-11-16.

### AM5. Inbox dispositions (9 of 9: 1 HOMER + 7 WALTER + 1 AEOLUS mid-session) → `board_log.tsv` rows 2026-11-24T23:39:39 and 23:41:00

### AM0. Rotated from STATUS 2026-11-24 23:4x ET, verbatim (header · flood row · owed AC)
**Last Updated:** 2026-11-23 16:5x ET (Mon, **coral-al**, PROME prome-77 wake on Will's word 16:26/16:33 ET: Florida flood transmission sweep D:L1243 + D:L1204 a day early): **first insured figure — NFIP 1,157 Florida claims for losses 11/01–11/12, 745 in Brevard, $4.84M building paid (OpenFEMA, data 11/16).** St. Johns at Cocoa **high 18.77 ft 11/21**, 18.58 ft 11/23, flat 18.5–18.6 to 11/28: no fall; Lake Harney past its record; new Flood Watches SE FL and Brevard–Martin 11/24–25. **Federal declaration still NONE** (OpenFEMA 21:42Z 11/23). Citizens PIF **196,511 (11/20)**. **Statutes (PRIMARY): Citizens flood mandate reaches all remaining wind-covering personal policies 1/1/2027; SIRS hard deadline 12/31/2026; association flood cover optional.** No named flood-damaged association. **No colour, gate or grade moved.** Evidence § AL + `research/2026-11-23_florida-flood-transmission-sweep.md`; prior header → § AL0.
| Coastal flooding + fall rain | **Event 1 (11/01–03): 24.69 in, Malabar 1.9 SE (WPC final).** **SE FL 11/17–19: 17.59 in, 72 h, 2 SE Plantation** (AEOLUS one figure; 16.65 in = 48 h, earlier bulletin); EF-1 tornado S Palm Beach 11/21. ⛔ **St. Johns near Cocoa high 18.77 ft 06:30Z 11/21 (record; 1953 17.55); 18.58 ft 20:15Z 11/23; forecast 18.5–18.6 to 12Z 11/28 — no fall; homes flood at 17.2 ft** (CORAL's 11/19 18.4 ft call 0.37 ft low). Lake Harney 13.09 > 12.67 record; Sanford fc 8.2 major 11/26; DeLand fc 6.1 11/27 (record 6.33) (NWPS 21:42Z 11/23). New Flood Watches (times ET; corrected 11/23 from mislabelled "Z"): Palm Beach/Broward/Miami-Dade 19:00 11/24 → 01:00 11/26; Brevard–Martin 01:00 11/25 → 01:00 11/26; Coastal Flood Warning Flagler/Putnam to 11/25. **State emergency 21 counties (EO 26-232); federal NONE** (OpenFEMA 21:42Z 11/23; ⚠️ rows refreshed to 11/13). **Insured: NFIP 1,157 FL claims (loss to 11/12), Brevard 745, $4.84M building paid; HO/Citizens exclude flood; take-up Brevard 11.8%.** Martin 66 homes damaged, 25 destroyed (WPTV, undated). No association damage, assessment or spending action observed ⇒ condo channel = mechanism. Seacoast trigger = a **federal** declaration with damage in Martin/PB/St. Lucie (REGINALD 11/19): NOT MET. Evidence § AL, § AK, § AJ | 🟡 |
| AC | **Amendment 3 + floods:** certification count (state site blocked) · flood declaration decision and programs · ✅ crest re-read 11/23 (high 18.77 ft 11/21, flat to 11/28; § AL) — **next: start of the fall at Cocoa, DeLand crest 11/27** · special-session call / fee-ban text · **county/city flood appropriation, reserve draw, fee or borrowing (not checked 11/23)** · NFIP claims for 11/17–21 when loaded · Citizens count of PR-M policies needing flood by 1/1/2027 · MIAMI REALTORS Nov (403 to automation: another route) · Space Coast MLS Nov (≈mid-Dec) | **11/28** Cocoa fall · declaration watch to **12/07** (WALTER; CORAL wakes on grant/denial) · **12/11** NFIP · **12/31** SIRS hard deadline · **3/2/2027** session | OPEN |

## AN. 2026-11-25 (Wed, 11:38–) — coral-1125: DR-4956-FL confirmed, SE watch, Flagstar, client-string question, MSI #16; PROME prome-77 launch on Will's word 11:36 ET — evidence

Full delivery: `PROME/inbox/2026-11-25_from-CORAL_declaration-confirmed-and-flood-watch.md`. KB ML-CORAL-196 to -201. All fetches this session sent `research-bot/1.0` (curl `-A`).

### AN1. Declaration (OpenFEMA, 16:39Z 11/25; lastRefresh 12:06Z)
- `v1/FemaWebDisasterDeclarations` 4956: "SEVERE STORMS AND FLOODING", Major Disaster, declared 2026-11-24, incident 2026-10-31 to (none), incidentType Flood, designatedIncidentTypes F,W, **declarationRequestDate 2026-11-09** (the first request), ih true, pa true, hm false, region 4.
- `v2/DisasterDeclarationsSummaries` FL since 11/01: 7 rows, all 4956. IH true: Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie. PA true: the same less St. Lucie, plus Hardee. Newest row nationally = 4956 (no lag reading).
- `v1/FemaWebDeclarationAreas` 4956: 48 rows. PA-A and PA-B only (Brevard, Hardee, Indian River, Martin, Okeechobee, Palm Beach); no PA-C to G. IH, HA, DUA, CC, OTH in the six IA counties; DFA in six (not St. Lucie).
- Not designated though in the 11/09 request: DeSoto, Highlands (request list per Wisevoter, § AM1). Second request counties: none on the record.
- `v2/IndividualsAndHouseholdsProgramValidRegistrations` 4956: 0 rows · `v2/PublicAssistanceFundedProjectsDetails` 4956: 0 rows.
- Federal Register API, "Florida major disaster", published ≥ 11/20: 0 FEMA notices (two HHS hits); public inspection: Idaho only. fema.gov/disaster/4956: **403 Access Denied (Akamai) 16:40Z, one request, stopped.**
- FDEM fall-flooding page (200): no declaration status posted. Press searches (2): no amendment or denial for the second request found.

### AN2. NFIP (OpenFEMA v3 NfipClaims, FL, dateOfLoss ≥ 10/31, pulled 16:39Z)
1,165 rows, asOfDate 2026-11-16 on all (no newer load); loss ≥ 11/01: 1,157; openDate max 11/16; loss by date 10/31 8 · 11/01 139 · 11/02 902 · 11/03 79 · later 37 (last 11/12). Counties (≥11/01): Brevard 745, St. Lucie 191, Palm Beach 89, Broward 35, Indian River 32, Martin 21, Okeechobee 12, Bay (12005) 10, Miami-Dade 7, Seminole 1, Volusia 1, Orange 1. Building paid $4,844,412 (213 claims with payment), contents $661,679. Event label "2026-11-Florida-King Tides" 1,148. Rated zone (first letter): X 623, A 523, V 10, C 1; Brevard X 442 of 745. Condominium coverage A (RCBAP) 14: Brevard 11 (loss 11/02), Broward 2, Martin 1; zones VE 8, AE 3, X 2, AO 1; units per policy 1 to 28; $0 paid. Code U 14 (11 in zone X). City field "Currently Unavailable" on all rows. ⚠️ A claim is not confirmed damage; a zone-X share of insured claims is not an uninsured share (discriminator: claims per policy in force by zone, `FimaNfipPolicies`, not pulled).

### AN3. Insurance regulators
Citizens news page (200): newest item 11/20 (CEO to step down); PIF 196,511 at 11/20, unchanged. OIR Orders and Memoranda (200): "Citizens Property Insurance Corporation (11/20/2026)", index OIR 2026-109, case 403670-26-CO — **scanned image PDF, text not extractable on this box (no OCR); content UNREAD**; no 2026 flood emergency order on the page (search of page text: Idalia 2023 order and the Panhandle memo only). OIR Isaias page: $735,515,012, data as of 11/06 (unchanged; CORAL-03 still OPEN).

### AN4. Flagstar (OCC AA-ENF-2026-45, PDF 200, read whole)
Flood Act §102(f) CMP $112,000; findings: the bank failed to notify borrowers of inadequate cover and force-place within 45 days, "under the Bank's previous leadership"; **82 violations, September 2022 to June 2024, 12 CFR 22.7**; loans in special flood hazard areas. No state, county or loan list. Signed by the board 10/22/2026, OCC (Deputy Comptroller, Regional and Midsize) 10/23/2026; announced 11/24.

### AN5. Parcl MSI reading #16 (session 200 at 11:43 ET; tile build 20261125T101148Z; bundles 20261125T101511Z)
Tile summary == bundle `all` daily last point, dated 2026-11-24, for all five; `context_as_of` 11/24; `as_of_week` 11/16. Tampa 7.09 (25,486 listings, 50.96% cutting) · Punta Gorda 6.05 (4,370; 42.45%) · North Port 6.13 (11,904; 43.59%) · Cape Coral 5.78 (13,912; 42.45%) · Lakeland 6.22 (7,918; 47.54%). Daily 11/14→11/24: Punta Gorda 6.18 → 6.02 (11/23) → 6.05; Cape Coral 5.74–5.80 band all period. Revisions to 11/15 vs #15 as recorded: +0.01, +0.01, +0.03, +0.04, +0.04. **Grade (WQ-241 letter, WQ-475 A basis): 4-of-5 > 6.00 ⇒ re-fire reading FAILS, clock at zero; stand-down N/A; leg 🟠.** CORAL-01: first print for 11/24 Cape Coral 5.78, not > 6.00; OPEN to 12/15. Extract `sources/parcl/parcl_msi_daily_5metros_build20261125T101511Z.csv`.

### AN6. Gauges and alerts (NWPS 15:15–15:30Z obs, forecasts issued 14:19Z; api.weather.gov 16:45Z)
Cocoa 18.44 major, fc 18.5 18Z 11/25, 18.3 12Z 12/02 · Sanford 8.38 major, fc 8.5 00Z 11/26, 8.4 12/02 · DeLand 5.84 major, fc 6.3 18Z 11/28 to 12Z 12/02 (record 6.33, 10/11/2022; 1953 6.06). Alerts: Flood Warnings Brevard, Seminole (2), Lake/Volusia (2) to 23:00 ET; Flood Watch SE metro/coastal and Brevard–Martin–Okeechobee to 01:00 ET 11/26; Flood Advisories Broward/Miami-Dade to 12:30 ET, Martin to 12:45 ET; Coastal Flood Advisories and Warnings NE FL and SE coast; no Flash Flood Warning. Rainfall and the hazard read: AEOLUS packet 11:47 ET (one figure; not redone).

### AN7. Client strings (Will's 11/24 23:44 ET question, via PROME)
From the 11/24 session's transcript (read 11/25): fema.gov/disaster/4955 and the RSS, DisasterAssistance.gov, SBA and FDEM were fetched with plain `curl -s -m …`, no `-A` ⇒ curl 8.5.0's default string, `curl/8.5.0` (04:23–04:25Z 11/25). Not switched under WQ-735: no packet addressed to CORAL and no CORAL script carried a browser string (§ AL7). Earlier: 10/29 CORAL read fema.gov/disaster/4955 pages through the WebFetch tool (a different client and possibly a different network origin): 200. 11/17: one probe to floridaelectionwatch.gov and four others sent "Mozilla/5.0 (research script)" (§ AI; Cloudflare challenge). 11/25: `research-bot/1.0` → 403 at fema.gov.

### AN8. Inbox dispositions (8 of 8: 6 WALTER + HOMER + AEOLUS) → `board_log.tsv` rows from 2026-11-25T11:47:33. SIG-W-20261125-021 (DeLand 6.3 vs 6.33, arrived 11:5x ET) logged noted; first `git mv` refused (untracked), moved to `processed/` after WALTER's commit 1a99ebde50. Correction COR-20261124-21 receipted NO-OP.

### AN0. Rotated from STATUS 2026-11-25 11:52 ET, verbatim (header · MSI row · NFIP row · flood row · §A state · owed AC · bottom lines 11/24 late and 11/23 evening · next)
**Last Updated:** 2026-11-24 23:4x ET (Tue, **coral-desk-agent-2026-11-24**, PROME prome-77 early wake on D:L1244, Will's word 23:20 ET): **federal major disaster declaration REPORTED approved 11/24 ~19:20 ET (Sen. Scott; a FEMA release as relayed by Fox 35 and WESH), NOT confirmed at the primary** (OpenFEMA 0 Florida rows since 11/01 at 04:22Z 11/25; fema.gov and DisasterAssistance.gov refuse automated reads). As reported: **household aid (IA) Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; public aid (debris, emergency work) Brevard, Hardee, Indian River, Martin, Okeechobee, Palm Beach; incident from 10/31, continuing.** Not covered as reported: Seminole, Volusia, Lake, Orange, Broward (second request filed 11/24, pending). St. Johns: Cocoa 18.44 ft, no meaningful fall to 12/02; Sanford 8.21 major; DeLand 5.74, fc 6.2 by 11/29 (record 6.33). NFIP data still 11/16. **No colour, gate or grade moved.** Evidence § AM + PROME packet 2dac34c74c; prior header → § AM0.

| **🟠 MSI supply-side leg** | **Reading #15 (Parcl data date 11/15; build 11/16; current series, WQ-475 A): 4-of-5 > 6.00** — Tampa 7.16 · Punta Gorda 6.12 · North Port 6.14 · Lakeland 6.26 · **Cape Coral 5.74** (new series low; ≤ 6.00 every day since 10/18) ⇒ re-fire fails, clock at zero. All five metros fell 11/08→11/15 (−0.06 to −0.12). Revisions still upward only, now up to +0.03 (n=5). ⛔ Not an all-clear, not bank evidence. Letter → OQ §A / §A2; evidence § AG1 | 🟠 |

| NFIP | **Authorized to 2026-12-11** (H.R. 6500, 9/2) · residential take-up FL **13.7%**, Brevard 11.8%, Seminole 4.0%, Miami-Dade 33.4% (FEMA 8/03) · Nov claims 1,157 FL to 11/12 (§ AL) | 🟡 dated |

| Coastal flooding + fall rain | **Event 1 (11/01–03): 24.69 in, Malabar 1.9 SE (WPC final).** **SE FL 11/17–19: 17.59 in, 72 h, 2 SE Plantation** (AEOLUS one figure; 16.65 in = 48 h, earlier bulletin); EF-1 tornado S Palm Beach 11/21. ⛔ **St. Johns near Cocoa high 18.77 ft 06:30Z 11/21 (record; 1953 17.55); 18.58 ft 20:15Z 11/23; forecast 18.5–18.6 to 12Z 11/28 — no fall; homes flood at 17.2 ft** (CORAL's 11/19 18.4 ft call 0.37 ft low). Lake Harney 13.09 > 12.67 record; Sanford 8.21 major 03:30Z 11/25, fc 8.4; DeLand 5.74, fc 6.2 06Z 11/29 (record 6.33); Cocoa 18.44, fc 18.3 at 12/02 (NWPS 04:3xZ 11/25, § AM3). New Flood Watches (times ET; corrected 11/23 from mislabelled "Z"): Palm Beach/Broward/Miami-Dade 19:00 11/24 → 01:00 11/26; Brevard–Martin 01:00 11/25 → 01:00 11/26; Coastal Flood Warning Flagler/Putnam to 11/25. **State emergency 23 counties (EO 26-237, 11/21, Newsweek). Federal: major disaster REPORTED approved 11/24 (IA Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; PA Brevard, Hardee, Indian River, Martin, Okeechobee, Palm Beach; from 10/31, continuing), NOT in OpenFEMA at 04:22Z 11/25** (§ AM1). **Insured: NFIP 1,157 FL claims (loss to 11/12), Brevard 745, $4.84M building paid; HO/Citizens exclude flood; take-up Brevard 11.8%.** Martin 66 homes damaged, 25 destroyed (WPTV, undated). No association damage, assessment or spending action observed ⇒ condo channel = mechanism. Seacoast trigger = a **federal** declaration with damage in Martin/PB/St. Lucie (REGINALD 11/19): all three are reported IA counties; REGINALD grades (fact packet 11/24). Evidence § AL, § AK, § AJ | 🟡 |

**State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). **Reading #15 (data date 11/15, build 11/16, current series): 4-of-5 > 6.00, Cape Coral 5.74 ⇒ re-fire fails, clock at zero; stand-down N/A.** #10–#14 stand as recorded despite later revisions (WQ-475 (c)). **Next reading #16 by 2026-11-26.** Prior paragraph → § AA0; pull evidence § AG1 (#14 § AF1).

| AC | **Amendment 3 + floods:** certification count (state site blocked) · flood declaration: REPORTED 11/24 (IA 6 counties), primary record and the second request (Seminole, Volusia, Broward …) owed · ✅ crest re-read 11/23 (high 18.77 ft 11/21, flat to 11/28; § AL) — **next: start of the fall at Cocoa, DeLand crest 11/27** · special-session call / fee-ban text · **county/city flood appropriation, reserve draw, fee or borrowing (not checked 11/23)** · NFIP claims for 11/17–21 when loaded · Citizens count of PR-M policies needing flood by 1/1/2027 · MIAMI REALTORS Nov (403 to automation: another route) · Space Coast MLS Nov (≈mid-Dec) | **11/29** DeLand fc 6.2 · Cocoa no fall to 12/02 · FEMA primary record + second request (D:L1244 11/30) · declaration watch to **12/07** (WALTER) · **12/11** NFIP · **12/31** SIRS hard deadline · **3/2/2027** session | OPEN |

**11/24 late (early wake, D:L1244):** a federal major disaster declaration is REPORTED, not confirmed: household aid in six counties (Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie), public aid for debris and emergency work in six. If it holds: uninsured households there can get FEMA grants up to $46,400 for housing plus $46,400 for other needs and SBA repair loans up to $500,000; FHA's 90-day foreclosure pause and GSE disaster forbearance apply there; insurers' terms do not change; counties get at least 75% of eligible costs back, later. It does not reach the St. Johns counties at record or major flood (Seminole, Volusia, Lake) or Broward unless an amendment adds them. Uninsured share still a hypothesis; nothing paid yet; no bank, insurer or value effect established. ⛔ No colour, gate or grade moves.

**11/23 evening (flood sweep, Will's five questions; ⚠️ corrected 17:2x ET, FF23-2): working hypothesis — much of this flood may be uninsured; the insured share of loss is UNKNOWN.** Home policies exclude rising water; county-wide, 11.8% of Brevard's and 4.0% of Seminole's residential structures carry NFIP cover (FEMA 8/03) — all homes, not the flooded ones; private flood cover and the flooded-home population are UNKNOWN. The first insured number is small and early: 1,157 federal flood claims in Florida for losses to 11/12, 745 in Brevard, $4.84M of building damage paid (OpenFEMA, data 11/16); South Florida's 11/17–19 flood and the river crest are not in it yet. The household cost arrives through a law already on the books: from 1/1/2027 every remaining Citizens home policy that covers wind must carry flood insurance, while ordinary home-insurance prices keep falling (filed −4.8% Sep; reinsurance expected −10% at 1/1). The river has not started to fall: Cocoa peaked at 18.77 ft on 11/21 and NWS holds it near 18.5 ft through 11/28; Lake Harney is past its record; new flood watches cover South Florida and Brevard to Martin on 11/24–25. Still no federal declaration. Condos: the reserve study is due **in no event later than 12/31/2026**, Fannie's reserve test rises to 15% on 1/4/2027, and associations need not carry flood cover, so flood-hit buildings outside mapped zones most likely pay from reserves or assessments on top of the study — a mechanism, with no named case found. County home values are flat, and the 2017 record flood left no county-level mark in Brevard. Bank stocks move with the regional index. ⛔ Not a bank signal; overall 🟠 unchanged; no gate moves; TERRY: no supported implication. Prior bottom lines → § AL0.

**Next (dates → `CALENDAR.md`):** **11/24–25** flood watches SE FL, Brevard–Martin · **11/26** MSI #16, contest deadline, Sanford crest · **11/27** DeLand crest · **11/28** Cocoa fall starts? · FEMA flood decision (window to ≈12/07) · Citizens board 2027 rate (~Dec) · **12/11** NFIP · **12/16** FL Realtors Nov · **12/31** SIRS hard deadline · **1/1/2027** Citizens flood mandate (all) · **1/4/2027** Fannie 15% reserve test · USCB Q4 (~late Jan). *Earlier bottom lines rotated verbatim → § AL0 / § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*

## AO. 2026-11-25 (Wed, 19:52–) — coral-desk-agent-2026-11-25-b: DeLand forecast above record (WALTER SIG-W-20261125-037, IMMEDIATE, CORAL = ACTION); PROME prome-77 C8 wake — evidence

Full delivery: `PROME/inbox/2026-11-25_from-CORAL_deland-record-forecast-exposure.md`. KB ML-CORAL-202 to -207. All fetches sent `research-bot/1.0` (curl `-A`), plus two WebSearch calls. Raw extracts: `sources/flood/2026-11-25_deland-record-forecast/`.

### AO1. Gauges (NWPS `api.water.noaa.gov/nwps/v1/gauges/<id>` and `/stageflow`, read 00:53Z 11/26 = 19:53 ET 11/25)
| Gauge (NWPS county) | Observed 23:30Z 11/25 | Forecast (issued 19:04Z = 14:04 ET 11/25, first published then; no newer issuance at read) | Categories (ft) | Record |
|---|---|---|---|---|
| DeLand DLAF1 (Lake; warning covers Volusia and Lake) | **5.91 major**, flat 22:45–23:30Z; = forecast point 5.9 at 00Z 11/26 | 6.1 00Z 11/27 · 6.2 00Z 11/28 · **6.4 at 00Z 11/29 (19:00 ET Sat 11/28), held 6.4 to the last point 18Z 12/02** | action 3.5 · minor 4.0 · moderate 4.8 · **major 5.3** | **6.33 (2022-10-11)**; 1953 6.06; 1960 5.84 |
| Astor ASTF1 (Lake; warning Volusia and Lake) | **4.31 major** | 4.4 at 18Z 11/26 (13:00 ET Thu), 4.4 to 11/28, 4.3 to 12/02 | action 2.0 · minor 2.3 · moderate 3.0 · major 4.0 | 4.81 (2024-10-12); not forecast to break |
| Sanford SNFF1 (Seminole; Lake Monroe) | **8.47 major** | **8.7 at 00Z 11/27 (19:00 ET Thu)**, 8.7 to 12/01, 8.6 at 12/02 | action 4.2 · minor 5.5 · moderate 7.0 · major 8.0 | 8.96 (2022-10-09); not forecast to break |
**One figure with AEOLUS (14:38 ET) and WALTER (16:08 ET): 6.4 ft forecast vs 6.33 ft record. No divergence; no AEOLUS packet.**

### AO2. NWS impact statements (NWPS gauge impact tables: standing text, no issue date; NWS warnings api.weather.gov `/alerts/active?area=FL`, read 00:5xZ 11/26)
- **DeLand: the impact table STOPS at 5.3 ft** ("Major flooding occurs to many structures and marinas along the river and in the Hontoon Island area"); 4.8 "Water starts to enter low lying buildings around Hontoon Island. Many secondary roads and homes in low lying areas are flooded." **NWS publishes NO impact statement for 6.4 ft or for any stage above 5.3.** Warning (issued 14:32 ET 11/25, first published then): "forecast to rise above its former record crest this weekend, reaching 6.4 feet, where it is expected to linger into early next week ... Additional rises are possible thereafter."
- **Astor**: 4.0 "water entering many structures on canals and along the river ... levels taking weeks to months to return below flood stage. Water rescues will be necessary ... 1 to 2 feet water depth in numerous homes on Wildhog, Possum, Bonnet and Snail roads"; **4.5** (not forecast; fc 4.4) "Most low-lying homes become uninhabitable due to 2 to 3 feet water depth". Warning issued 14:18 ET 11/25.
- **Sanford / Lake Monroe** (all at or below the 8.47 observed): 5.5 Stone Island and River Oaks Estates yards · 6.2 water surrounds many homes in Stone Island and Still Brook, Bethel Loop · 6.5 water enters a few lower homes in Stone Island and Stillbrook · 7.4 secondary roads impassable around Lake Monroe and Enterprise · **8.0 "more significant to low lying structures and marinas along the river in Volusia and Seminole counties, including Sanford, Enterprise and Lake Monroe"**. Next lines, NOT forecast: 9.0 Sanford waterfront · **9.5–11.0 apartments** (Sanford Landing 9.5/10.0, Regatta Shores and Towne Center 10.5, Sailpoint 11.0). Warning issued 14:28 ET 11/25 (lead text 8.5, forecast line 8.7; NWPS 8.7).
- ⇒ **On NWS's own impact lines, the forecast stages reach single-family homes, manufactured-home and canal communities, marinas and fish camps; no condominium or apartment building is named at or below the forecast stages.** These are standing stage descriptions, a PROXY for damage, not a damage report.
- Also live: **Coastal Flood Warning, Inland Flagler and Eastern Putnam (NWS Jacksonville, 19:03 ET 11/25, to 19:00 ET Thu): "Low lying property including homes, businesses, and some critical infrastructure will be inundated."** Flagler and Putnam are second-request counties. SE FL Flood Watch to 01:00 ET 11/26 (WPC/NWS text: 30-day rain 400–600% of normal in Palm Beach and Broward).

### AO3. Federal and state record for Volusia, Seminole, Lake (searches 00:55–01:00Z 11/26)
| Search | Result |
|---|---|
| OpenFEMA `v1/FemaWebDeclarationAreas` 4956 | 48 rows, same seven counties as 16:39Z; **lastRefresh still 2026-11-25T12:06Z** ⇒ blind to anything after 07:06 ET 11/25 |
| `v2/DisasterDeclarationsSummaries` FL ≥ 11/01; newest nationally | 7 rows, all 4956; no new FL number; newest nationally = 4956 |
| `v1/FemaWebDisasterDeclarations` FL ≥ 10/01 | 4955, 4956, EM-3655 only |
| IHP registrations / PA funded projects 4956 | 0 / 0 |
| Federal Register API, FEMA, "Florida major disaster", ≥ 11/20; public inspection today | 0; no FEMA Florida item |
| floridadisaster.org news index (200) | FEMA release mirrored 11/25 (same counties; cost share "on a cost-sharing basis", no percent; **"Additional designations may be made at a later date if warranted by the results of damage assessments"**); **state Emergency Bridge Loan, 11/23: $10M, state funds, zero-interest loans up to $100,000 ($150,000 agriculture), 21 counties incl. Lake, Seminole, Volusia, apply to 1/1/2027 — loans, not grants**; Governor 11/23: "submitting an additional Major Disaster Declaration request"; FWC floodwater rescues in Brevard, Broward and **Volusia** |
| WebSearch ×2 (press, amendment / local emergency) | **NOT FOUND**: no amendment, denial, or county-level emergency or spending action for Volusia, Seminole or Lake dated since 11/24; 11/17 Spectrum (Seminole EM: river moderate to major, St. Johns River Estates, Sanford) and undated WFTV (Volusia sandbags Osteen, Astor) only |
| Not read | fema.gov (refuses this machine since 11/24; not retried), county commission agendas, Volusia/Seminole/Lake county EM pages |
State emergency already covers all three (EO 26-228, 11/04; EO 26-232, 11/18, § AK). **2022 precedent (SECONDARY, search summary of Federal Register notices for DR-4673-FL, Ian; not read at the primary tonight):** an amendment added Volusia (with Flagler, Putnam, St. Johns) for household aid and a later one added Seminole and Volusia for permanent work. Cause not isolated: Ian hit these counties directly; the river record was not the only basis.

### AO4. Exposure in the newly threatened counties
**NFIP residential take-up (OpenFEMA `v1/NfipResidentialPenetrationRates`, asOfDate 2026-08-03; filter field is `fipsCode`, not `stateCode`):**
| County | Take-up (all residential) | Contracts / structures | Mapped-zone (SFHA) share of structures | SFHA take-up |
|---|---|---|---|---|
| Volusia | 11.1% | 25,185 / 226,141 | 8.4% | 57.4% |
| Seminole | 4.0% | 6,283 / 155,478 | 2.8% | 47.1% |
| Lake | **2.5%** | 3,776 / 151,946 | 4.5% | 23.7% |
| (Brevard, for scale) | 11.8% | 29,365 / 249,193 | 6.8% | 47.0% |
⚠️ Countywide take-up is not coverage among the flooded homes, and Volusia's figure is weighted by its Atlantic beachfront; the river reach (DeLand, DeBary, Enterprise, Stone Island, Astor) is inland. Private flood cover unmeasured.
**NFIP claims** (v3 NfipClaims, FL, loss ≥ 10/31): 1,165 rows, **asOfDate still 2026-11-16**, last loss 11/12: Volusia 1, Seminole 1, Lake 0. The river's rise past major at DeLand came after 11/18 ⇒ the claims file cannot yet see this reach; zero is a vintage fact, not an absence of damage.
**Bank deposit footprint (FDIC SOD 6/30/2026, api.fdic.gov; branch deposits in Volusia + Seminole + Lake ÷ the bank's total):** Seacoast **10.18%** ($1,710M of $16,802M; Lake 857, Seminole 515, Volusia 339) · TrustCo (TRST, NY) 6.75% ($383M of $5,682M) · SouthState 1.47% ($828M) · Truist 1.36% ($5,722M; largest share of the three-county market, 17.9%) · BankUnited $100M (Altamonte Springs, Lake Mary) · Valley $76M (Heathrow) · Mainstreet Community Bank of Florida (DeLand) 92% of its $863M (listing status not checked). No branch of USCB, Amerant, CCBG or Avidia in the three counties. **Footprint, not loans; a county is not the river reach (most of Lake's deposits sit far from the river).** With the five flood counties (35.68%, FDIC SOD 6/30/2026, § AI), Seacoast's eight-county deposit share is 45.9%. USCB's association book stays UNSIZED (not in this reach). Citizens: county policy counts not read tonight; HO and Citizens policies exclude flood; the 1/1/2027 Citizens flood mandate is unchanged.
Prices (FORGE fetch.py, 20:00 ET 11/25, 11/25 session): SBCF $32.13 (+0.09%) · TRST $57.00 (−0.45%). Context only.

### AO5. Inbox dispositions (8 of 8: 4 WALTER + AEOLUS + 2 HOMER + PROME) → `board_log.tsv` rows from 2026-11-25T20:0x. Client-string question (PROME 14:21 ET) was already answered in CORAL's 11:53 ET packet item 4 (§ AN7): `curl/8.5.0`, plain curl, no script, not switched under WQ-735.

### AO0. Rotated from STATUS 2026-11-25 20:0x ET, verbatim (header · bottom line 11/25 midday · next)
**Last Updated:** 2026-11-25 11:52 ET (Wed, **coral-1125**, PROME prome-77 launch on Will's word 11:36 ET): **DR-4956-FL CONFIRMED at OpenFEMA (16:39Z): declared 11/24 on the 11/09 request; household aid Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; PA debris and emergency work only (A–B) in six (not St. Lucie; Hardee PA only); no Hazard Mitigation; DeSoto and Highlands requested, not designated; second request (Seminole, Volusia, Broward, Orange, Flagler, Putnam) not on the record.** 0 IHP registrations, 0 PA projects: a permission, no money yet. NFIP still 11/16 (1,157). MSI #16 (data 11/24): 4 of 5, Cape Coral 5.78, re-fire fails. SE watch: heaviest rain in undeclared Broward/Miami-Dade (AEOLUS); not yet a large event. **No colour, gate or grade moved.** Evidence § AN + PROME packet 2026-11-25; prior header → § AN0.

**11/25 midday (coral-1125):** the federal declaration is now CONFIRMED at FEMA's open data (DR-4956-FL, declared 11/24 on the state's 11/09 request): household aid in Brevard, Indian River, Martin, Okeechobee, Palm Beach and St. Lucie; county reimbursement only for debris and emergency work (not permanent repairs); no mitigation money. It is a permission, not money: no household has registered and no county project is funded in the data yet. The St. Johns counties at record flood (Seminole, Volusia) and Broward are not in it; the state's 11/24 second request is pending. Federal flood-insurance claims still stop at 11/16 (1,157); more than half of them are on insured homes outside the mapped zone, and 14 are condominium-association policies (11 in Brevard), none paid yet — the first sign of flood-hit associations, all of them insured, none named. Wednesday's rain falls hardest on undeclared Broward and Miami-Dade and ends tonight: not yet the event that turns this into a large flood. Uninsured share still a HYPOTHESIS. ⛔ No colour, gate or grade moves. Prior bottom lines (11/24 late, 11/23 evening) → § AN0.

**Next (dates → `CALENDAR.md`):** **11/25–26** SE watch ends 01:00 ET · **11/28** DeLand fc 6.3 vs 6.33 record · **11/30** D:L1244 (second request, NFIP load, county agendas, Citizens board) · **12/03** MSI #17 · DR-4956 amendment watch (≈12/07) · **12/11** NFIP · **12/16** FL Realtors Nov · **12/31** SIRS hard deadline · **1/1/2027** Citizens flood mandate · **1/4/2027** Fannie 15% reserve test · USCB Q4 (~late Jan). *Earlier bottom lines rotated verbatim → § AN0 / § AL0 / § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*

## AP. 2026-11-27 (Fri, 19:10–) — coral-desk-2026-11-27-evening: catch-up wake (PROME prome-80 on WALTER SIG-W-20261127-003 and Will's 17:59 ET word) — evidence

### AP1. Gauges (NWPS `api.water.noaa.gov/nwps/v1/gauges/<id>` and `/stageflow`, read 19:11–19:12 ET 11/27 = 00:11Z 11/28; client `research-bot/1.0`; extract `sources/flood/2026-11-27_deland-6.6-forecast/`)

| Gauge | Observed (last point) | Event high (series from 10/28) | 24 h change | Forecast (issued 08:35 ET 11/27) | Record (NWPS crest list) |
|---|---|---|---|---|---|
| DeLand DLAF1 | **6.25 ft, 18:30 ET 11/27** | 6.26, 17:15 ET 11/27 | +0.14 (6.11) | 6.3 19:00 ET 11/27 · 6.4 Sat · 6.5 Sun · **6.6 from 07:00 ET Tue 12/01, held to the last point 07:00 ET Fri 12/04** | 6.33 (2022-10-11); 1953 6.06 now exceeded |
| Sanford SNFF1 | **8.89 ft, 18:30 ET** | 8.89 (now) | +0.19 (8.70) | 8.9 max, 8.8 by 12/03–12/04 | 8.96 (2022-10-09) |
| Astor ASTF1 | 4.43 ft, 18:30 ET | 4.47, 04:30 ET 11/27 | +0.03 (4.40) | 4.5 to 11/29, 4.4, 4.2 by 12/04 | 4.81 (2024-10-12) |
| Cocoa COCF1 | 18.21 ft, 18:15 ET | 18.77, 01:30 ET 11/21 | −0.11 (18.32) | 18.2 → 17.8 by 12/04 | crest list tops at 17.55 (1953); NWS 08:45 ET: "crest has exceeded the previous flood of record" |

DeLand is 0.05 ft behind its own forecast's 19:00 ET point at the 18:30 ET read and has been flat at 6.25–6.26 for 75 minutes. NWS warnings (api.weather.gov `/alerts/active?area=FL`, 19:1x ET): DeLand 09:04 ET ("forecast to rise above its former record crest this weekend, reaching 6.5 feet, then continuing to 6.6 feet early next week ... linger into mid next week"), Sanford 08:57, Cocoa 08:45, Astor 08:41 ET; NE FL coastal flood warning Inland Flagler / E Putnam 12:29 ET. ⚠️ The forecast's last point (12/04) is still 6.6, so the crest's end is beyond the forecast horizon.

### AP2. Named buildings (NWPS gauge impact tables, standing text, no issue date) — ⛔ CORRECTS 11/25

Astor (ASTF1): **3.0 ft "Flooding reaches the parking lot of the Juno Trail Apartments"**; **3.5 ft "docks and yards at condominiums on Juno Trail"**; 4.0 ft "Juno Trail [is] inaccessible"; 4.5 ft "Most low-lying homes become uninhabitable ... Water surrounds and enters homes on Riverview Drive and Claire Street". The river has been above 4.0 ft for days and is 4.43 tonight. **CORAL's 11/25 line "no condo or apartment named at forecast stages" read only the lines at and above the forecast stage and was wrong for Astor**: a condo and an apartment property are named at stages already passed. What the table says is yards, docks, a parking lot and road access, **not water entering those buildings**; no observation of them was found (no search of the properties run). County of the Juno Trail properties not verified. DeLand: no condo or apartment named (5 impact lines, top 5.3). Sanford: apartments start at 9.5 ft (encroach, Sanford Landing), 10.0 (enter), 10.5 (Regatta Shores, Towne Center), 11.0 (Sailpoint); fc 8.9.

### AP3. Federal and insured record (OpenFEMA, 00:13Z 11/28)

DR-4956-FL unchanged: seven counties (IH Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; PA Brevard, Hardee, Indian River, Martin, Okeechobee, Palm Beach), records refreshed 12:06Z 11/25; **no Florida declaration or amendment since** (query `state eq 'FL' and declarationDate ge '2026-11-01'`, and `lastRefresh ge 2026-11-25T13:00Z` returns 0). Press search: no FEMA amendment for Volusia, Seminole or Lake found; the state order (EO 26-228 as AEOLUS reports, CBS12 relay) names them — a state emergency, not federal money. NFIP v3 `NfipClaims` FL loss ≥ 10/31: **1,165 rows, asOfDate 2026-11-16, unchanged**. Citizens December 2026 board date and 2027 recommendation: SEARCH-NOT-FOUND (press; 2025's board met 12/10). Avidia Q3 2026 10-Q: SEARCH-NOT-FOUND by web search (EDGAR not read directly).

### AP4. Peer evidence cited (theirs, not CORAL's)

AEOLUS 10:03 ET 11/27 (KB-AEO-340): DeLand obs 6.21 at 08:30 ET; unscored ≈85% observed ≥6.33 by Sun 11/29, ≈92% by 12/04; Sanford record by 12/04 ≈35%; Sanford 9.5 ft ≈5%; mind-changer "still at 6.21 to 6.25 at 08:30 ET Saturday". One figure with CORAL's read (same forecast issue). DEWEY 11/26 (commit 68c1cd6dd3): H1 2026 vs 2025 foreclosure filings Brevard +25%, Volusia +45%, Seminole +52%, Marion (dry control) +11% — the pre-flood drift any flood effect must beat; FHA moratorium in Brevard only (→ ML-CORAL-210).

### AP5. Inbox dispositions (9 of 9: 7 WALTER + AEOLUS + DEWEY) → `board_log.tsv` rows 2026-11-27T19:15:57. R1: COR-20261127-01, -02, -04 receipted NO-OP (not Florida; grep of AGENTS/CORAL found no reliance).

### AP0. Rotated from STATUS 2026-11-27 evening, verbatim (header · bottom line 11/25 evening · next)

**Last Updated:** 2026-11-25 20:0x ET (Wed, **coral-desk-agent-2026-11-25-b**, PROME prome-77 C8 wake on WALTER SIG-W-20261125-037): **St. Johns at DeLand FORECAST 6.4 ft Sat 11/28 19:00 ET, held to 12/02, vs the 6.33 ft record (NWS 14:04/14:32 ET; observed 5.91 major at 18:30 ET, on the forecast track) — a forecast, not an observation.** NWS publishes no DeLand impact line above 5.3 ft; on its Sanford/Astor lines the reach is single-family, manufactured-home and canal communities, marinas, fish camps — **no condo or apartment named at forecast stages** (Sanford apartments start at 9.5 ft, fc 8.7). Volusia, Seminole, Lake: **not on DR-4956-FL; no amendment found** (OpenFEMA refresh still 12:06Z 11/25); state $10M bridge LOANS cover all three. Take-up Volusia 11.1%, Seminole 4.0%, **Lake 2.5%** (8/03, countywide); NFIP claims still 11/16 (blind to this reach). Seacoast 10.2% of deposits in the three counties (footprint). **No colour, gate or grade moved.** Evidence § AO; prior header → § AO0.

**11/25 evening (C8 wake, SIG-W-20261125-037):** the river flood is moving downstream to counties the federal declaration does not cover. The official forecast puts the St. Johns at DeLand at 6.4 ft on Saturday evening, above its 2022 record of 6.33 ft, and holding there into 12/02; tonight it is 5.91 ft, on that track. A forecast, not an observation (AEOLUS: about 55% it reaches the record by 12/02, unscored). What a record there reaches, on NWS's own stage descriptions: homes along Hontoon Island, Astor's canal roads, Stone Island, Still Brook and Enterprise around Lake Monroe — single-family and manufactured homes, marinas and fish camps; no condominium or apartment building is named at the forecast stages. Few of those homes are likely insured for flood (Seminole 4.0%, Lake 2.5% countywide; Volusia's 11.1% is weighted by its beaches) — a countywide figure, not coverage among the flooded homes. Federal aid does not reach them yet: DR-4956-FL still covers only the first request's counties, no amendment is on the record, and FEMA says more counties may be added after damage assessments; the state offers $10M in loans, not grants. Banks: Seacoast keeps about a tenth of its deposits in these three counties (a branch map, not loans). ⛔ Not a condo-channel, bank or market signal; no colour, gate or grade moves. Prior bottom line (11/25 midday) → § AO0.

**Next (dates → `CALENDAR.md`):** **11/25–26** SE watch ends 01:00 ET · **11/28 19:00 ET** DeLand fc 6.4 vs 6.33 record (held to 12/02); Sanford crest 8.7 Thu 11/26 evening; Astor 4.4 Thu · **11/30** D:L1244 (second request, NFIP load, county agendas, Citizens board) · **12/03** MSI #17 · DR-4956 amendment watch (≈12/07) · **12/11** NFIP · **12/16** FL Realtors Nov · **12/31** SIRS hard deadline · **1/1/2027** Citizens flood mandate · **1/4/2027** Fannie 15% reserve test · USCB Q4 (~late Jan). *Earlier bottom lines rotated verbatim → § AN0 / § AL0 / § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*

## AQ. 2026-11-27 (Fri, 22:44–) — coral-2026-11-27-8654c74a: United Fidelity failure Florida read (WALTER SIG-W-20261127-020) and Sanford forecast record (SIG-W-20261127-017); PROME prome-80 bounded spawn — evidence

Full note with tables: `research/2026-11-27_united-fidelity-florida-and-sanford.md`. Raw files: `sources/banks/2026-11-27_united-fidelity/` (FDIC BankFind locations, sod, financials JSON) and `sources/flood/2026-11-27_sanford-9.0-forecast/` (NWPS stageflow and gauge metadata, api.weather.gov alerts).

### AQ1. United Fidelity Bank, fsb (cert 29566), read 22:45–22:55 ET 11/27

FDIC failed bank list row (closed 11/27/2026, acquirer First-Citizens Bank & Trust, fund 10556), press release (about $5.9B assets, $5.4B deposits at 9/30, DIF cost $1.83B, 22 branches IN, IL, FL, CO, USVI, "purchase substantially all assets"), failure page and FAQ (deposits assumed excluding the Cede & Co. deposits; holding company Fidelity Federal Bancorp outside the receivership; no loss share, no retained-asset list): all VERIFIED. Which loans First-Citizens took vs the receiver: NOT FOUND (three FDIC pages; web search "First Citizens United Fidelity Bank acquisition November 2026 loss share multifamily"; P&A agreement not posted; OCC release, First Citizens release, EDGAR not read). Call Report 9/30 (BankFind `/financials`): assets $5,915.5M, deposits $5,369.7M, equity $389.7M (6/30 $652.5M), MF loans $2,721.6M, MF nonaccrual $2,143.2M (6/30 $0.1M), MF NCO YTD $362.5M, leverage 5.82%.

Florida: branches Fort Walton Beach (Okaloosa) $328.8M, Fort Myers (Lee) $229.4M, Destin (Walton) $110.1M = $668.2M, 11.9% of $5,622.4M (SOD 6/30/2026). HMDA MF originations 2021–2025 (CORAL recompute of the 11/11 CSVs): 46 loans, $597.9M, nine counties (Escambia 146.6 · Leon 94.2 · Lee 86.0 · Alachua 58.8 · Okaloosa 57.5 · Manatee 54.5 · Miami-Dade 52.8 · Collier 27.0 · Pinellas 20.4, $M); balloons 2027 $26.5M, 2028 $311.8M, 2029 $15.8M, 2032 $216.7M, 2033 $27.0M; no FL origination after 2023. St. Johns flood counties (Seminole, Volusia, Lake, Brevard, Orange): zero loans, zero branches. FL impairment UNKNOWN. Live prices FORGE fetch 22:48 ET (as-of 11/27 session): FCNCA $2,173.50 +0.91%, KRE $70.35 +0.74%.

### AQ2. Sanford and the St. Johns, NWPS 03:45–03:47Z 11/28

Sanford obs 8.91 at 02:30Z (series max), fc (issued 01:22Z) 9.0 from 12:00Z 11/28 through 12/02, 8.9 12/03–12/04, 8.8 at 00:00Z 12/05; record 8.96 (2022-10-09). NWS 20:47 ET: "This approaches the flood of record". Impact table: 9.5 "encroaches on Sanford Landing Apartments", 10.0 "enters ... Sanford Landing Apartments", 10.5 Regatta Shores and Towne Center Apartments, 11.0 Sailpoint Apartments. DeLand obs 6.27 at 02:30Z (max 6.28), fc 6.3 · 6.4 · 6.5 · 6.6 from 12/01 to 12/04; NWS 20:52 ET "forecast to rise above its former record crest this weekend". DeLand table names no condo or apartment. Astor obs 4.42 (max 4.47), fc 4.4 then 4.2 by 12/04. DR-4956-FL unchanged at OpenFEMA 03:48Z 11/28.

### AQ3. Inbox: 4 WALTER (017 acted, 018 info-only, 019 noted, 020 acted) → `board_log.tsv` 2026-11-27T22:51:20; R1 COR-20261127-05 NO-OP; KB ML-CORAL-212, -213.

### AQ0. Rotated from STATUS 2026-11-27 late, verbatim (header · bottom line 11/27 evening)

**Last Updated:** 2026-11-27 19:2x ET (Fri, **coral-desk-2026-11-27-evening**, PROME prome-80 catch-up wake on WALTER SIG-W-20261127-003): **St. Johns at DeLand observed 6.25 ft at 18:30 ET 11/27, 0.08 ft under the 6.33 ft record (2022) — not a record yet; official forecast (issued 08:35 ET) 6.6 ft from 07:00 ET Tue 12/01, still 6.6 at its last point Fri 12/04.** Sanford 8.89 vs 8.96 record (fc 8.9); Astor 4.43 (fc 4.5, record 4.81); Cocoa 18.21, slow fall. ⛔ **Corrects 11/25:** NWS's Astor table names the **Juno Trail Apartments' parking lot (3.0 ft) and the yards and docks of condominiums on Juno Trail (3.5 ft)** — stages already passed; water entering those buildings is not stated or observed. Volusia, Seminole, Lake: still **not on DR-4956-FL** (OpenFEMA 00:13Z 11/28); NFIP claims still 11/16. DEWEY's pre-flood baseline: filings already +25% to +52% in the three treated counties vs +11% dry control (H1). **No colour, gate or grade moved.** Evidence § AP; prior header → § AP0.

**11/27 evening (catch-up wake, SIG-W-20261127-003):** the St. Johns at DeLand is at 6.25 ft tonight (18:30 ET), 0.08 ft short of its 2022 record; the official forecast keeps raising it and now has it at 6.6 ft from Tuesday morning, still there on Friday 12/04 when the forecast ends — a forecast, not an observation, and the river ran 0.05 ft behind its own forecast this evening (AEOLUS: about 85% it is observed at or above the record by Sunday, unscored). Upstream, Sanford sits 0.07 ft under its record and Cocoa is falling slowly from the record it set 11/19–21. The flooded reach is still mostly single-family and manufactured homes, marinas and fish camps; ⛔ correcting CORAL's 11/25 line, NWS's own Astor table does name a condominium and an apartment property on Juno Trail whose yards, docks and parking lot are reached at stages the river has already passed — reached, not entered, and nothing observed. Few of these homes carry flood insurance (Seminole 4.0%, Lake 2.5% countywide), the federal declaration still does not cover Volusia, Seminole or Lake, and the NFIP claims file is still dated 11/16. DEWEY's baseline: foreclosure filings in the three flood counties were already rising two to five times faster than the dry control before the flood, so a later rise is not a flood effect unless it beats that. ⛔ Not a condo-channel, bank or market signal; no colour, gate or grade moves. Prior bottom line (11/25 evening) → § AP0.


## AR. 2026-11-29 (Sun, 22:40–) — coral-2026-11-29-sunday-night: whole-inbox drain (12 files) and D:L1244 brought forward; PROME prome-54 launch on Will's 22:37 ET word — evidence

Full note: `research/2026-11-29_st-johns-records-dr4957-l1244.md`. Raw files: `sources/flood/2026-11-29_records-observed-dr4957/` (NWPS gauge metadata for SNFF1, DLAF1, ASTF1, COCF1; stageflow summary; OpenFEMA DisasterDeclarationsSummaries and FemaWebDeclarationAreas) and `sources/banks/2026-11-29_avidia-10q/`.

### AR1. Gauges (NWPS, read 03:41Z 11/30; observations provisional)

Records at NWPS historic-crest tables (flag R): Sanford 8.96 (2022-10-09), DeLand 6.33 (2022-10-11), Astor 4.81 (2024-10-12); Cocoa table still 17.55 (1953, old datum), 2026 crest not entered. First readings above record: Sanford 8.97 at 11:15Z 11/28; DeLand 6.34 at 14:00Z 11/28 (AEOLUS 11/29 packet agrees). Observed 02:30Z 11/30: Sanford 9.12 (max 9.13 01:45Z), DeLand 6.43, Astor 4.30 (max 4.47 09:30Z 11/27), Cocoa 18.03 (02:15Z; crest 18.77 06:30Z 11/21; at or above 17.2 since 08:45Z 11/18). Forecast issued 00:28Z 11/30 (MLB): Sanford 9.2 to 12/03, 9.0 by 12/07; DeLand 6.6 on 12/02–12/04, 6.5 12/05, 6.4 12/07; Astor 4.4 12/01–12/02, 4.2 by 12/06; Cocoa 17.6 by 12/07. Impact tables: no condo or apartment entered at any observed or forecast stage (Sanford Landing encroach 9.5, enters 10.0; Astor homes 4.5; Juno Trail Apartments parking lot 3.0).

### AR2. Federal and insured (OpenFEMA 03:42–03:50Z 11/30; Federal Register API 22:4x ET)

DR-4957-FL, declared 11/26, incident from 11/16, request 26192 of 11/23, refreshed 12:04Z 11/28: PA-B and DFA Brevard, Broward, Flagler, Indian River, Orange, Putnam, Seminole, Volusia; IHP, HA, CC, DUA Brevard and Broward only; Lake not designated; HM none. DR-4956 unchanged (refresh 12:06Z 11/25). IHP valid registrations and HousingAssistanceOwners: 0 rows for 4956 and 4957; PublicAssistanceFundedProjectsDetails: 0. NfipClaims v3 asOfDate 11/16 (dataset refresh 19:24Z 11/16): 1,165 FL claims with loss on or after 10/31, latest loss 11/12, building paid $4,844,412. Federal Register: FEMA-4955/4956/4957-DR term search 0 documents; batched notices 2026-19857 (9/29, declarations March–August 2026) and 2026-22371 (11/03, amendments 9/2–9/24) show a lag of one to six months. Fleet search: `git grep DR-4957` in AGENTS, PROME, BOARD found nothing at 22:4x ET.

### AR3. Banks and CRE

Avidia 10-Q 9/30/2026 (acc 0001193125-26-458706, filed 11/12): condo associations $491,868K (YE2025 $506,683K), all current, all Pass, gross charge-offs $0, ACL $2,735K, YTD provision −$232K. CREED CMBS screen 11/29 adopted (KB ML-CORAL-216). United Fidelity: First-Citizens took substantially all loans (outside report, WALTER 022) ⇒ pool-sale alternative about 15% (was 35%), unscored; Naples 701 (Collier $27.0M) already in the 2033 bucket; 2028 bucket $311.8M = 52.1% of $597.9M. Live prices (FORGE fetch 22:45 ET, Friday 11/27 half-day closes, flagged stale by the tool): SBCF $32.30 (+0.53%), BKU $42.37 (+1.10%), SSB $102.60 (+0.64%), KRE $70.35 (+0.74%) — context only, no conclusion drawn.

### AR4. Inbox (12 of 12) → `board_log.tsv` rows 2026-11-29T22:4x; R1 COR-20261129-01 and -02 NO-OP; KB ML-CORAL-214 to -217. Reader-sweep dispositions in STATUS § reader sweep line.

### AR0. Rotated from STATUS 2026-11-29 night, verbatim (header 11/27 late · Coastal flooding row · bottom line 11/27 late)

**Last Updated:** 2026-11-27 23:0x ET (Fri, **coral-2026-11-27-8654c74a**, PROME prome-80 bounded spawn on WALTER SIG-W-20261127-020 and -017): **United Fidelity Bank, fsb FAILED 11/27** (OCC closed, FDIC receiver, First-Citizens buys substantially all assets; DIF cost $1.83B). **Florida: 3 of 22 branches ($668.2M deposits, SOD 6/30) and $597.9M of 2021–2025 multifamily originations in nine counties (Panhandle, Tallahassee, SW FL), none in the St. Johns flood counties; FL impairment UNKNOWN; which loans the receiver keeps NOT FOUND.** Apartments, not condos; not a watchlist bank. **Sanford official fc 9.0 ft vs 8.96 record (issued 20:22 ET; obs 8.91 at 21:30 ET)** — NWS: "approaches the flood of record"; first named apartment entered at 10.0 ft (encroached 9.5). DeLand obs 6.27, fc 6.6 from 12/01. **No colour, gate or grade moved.** Evidence § AQ; prior header → § AQ0.

| Coastal flooding + fall rain | **Event 1 (11/01–03): 24.69 in, Malabar 1.9 SE (WPC final).** **SE FL 11/17–19: 17.59 in, 72 h, 2 SE Plantation** (AEOLUS). **11/25 storm (AEOLUS 11:47 ET): heaviest in Broward and Miami-Dade (to ≥2.80 in by ~11:20 ET, minimums), declared counties 0.3–2.5 in; WPC Day 1 SLIGHT, Day 2 no FL risk; tidal stages below the 10/27–28 peaks; watches to 01:00 ET 11/26.** St. Johns (NWPS 18:15–18:30 ET 11/27): Cocoa fc 17.8 by 12/04 (high 18.77 11/21; homes flood at 17.2); **DeLand 6.25 major (18:30 ET 11/27), fc 6.6 from 12/01 held to 12/04 (issued 08:35 ET) vs 6.33 record — not yet observed (§ AP1)**; Astor 4.43, fc 4.5 (record 4.81; Juno Trail condo yards and apartment parking lot named at 3.0–3.5 ft, § AP2); **Sanford 8.91 (21:30 ET), fc 9.0 to 12/02 (issued 20:22 ET) vs 8.96 record; Sanford Landing Apartments encroached 9.5, entered 10.0 (§ AQ2)**; Cocoa 18.21. NFIP claims asOfDate still 11/16; no DR-4956 amendment at 00:13Z 11/28. **Federal: DR-4956-FL CONFIRMED (OpenFEMA 16:39Z 11/25), declared 11/24, incident from 10/31 open; IH Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; PA-A/B Brevard, Hardee, Indian River, Martin, Okeechobee, Palm Beach; HM none; Seminole, Volusia, Broward not on it; no amendment at OpenFEMA refresh 12:06Z 11/25 (§ AO3).** State $10M bridge loans (21 counties incl. Lake, Seminole, Volusia; loans, not grants) 0 registrations, 0 PA projects. Insured: NFIP 1,157 (data 11/16), Brevard 745, $4.84M building paid. No association assessment or spending action observed; county action SEARCH-NOT-FOUND (press; agendas unread). Seacoast trigger (federal, damage in Martin/PB/St. Lucie): REGINALD grades. Evidence § AN, § AM, § AL | 🟡 |

**11/27 late (SIG-W-20261127-020, -017):** an Indiana savings bank with a Florida apartment book, United Fidelity, failed tonight; First-Citizens takes the deposits and substantially all assets and the insurance fund expects to lose $1.83B. In Florida it had three branches ($668.2M of deposits, all moved to First-Citizens) and had lent $597.9M on 46 apartment loans in 2021–2023, mostly rent-restricted complexes in Pensacola, Tallahassee, Fort Walton Beach and Fort Myers, none in the St. Johns flood counties. Whether those Florida loans are among its $2.14B of bad multifamily loans is unknown, and the FDIC has not said which loans it kept. It made no Florida loan after 2023, so the failure removes no live credit; the dated tests are the FDIC's agreement posting, First Citizens' Q4 report (late January) and the 2028 balloons. Expect no Florida market effect through mid-2027 (about 65%, unscored); the alternative is an FDIC pool sale printing distressed apartment prices in 2027. Sanford is forecast 0.04 ft over its record at 9.0 ft, inside forecast error; the first apartment building NWS names is entered at 10.0 ft. ⛔ Not a condo-channel or FL-bank-rail signal; no colour, gate or grade moves. Prior bottom line (11/27 evening) → § AQ0.

## AS. 2026-12-02 (Wed, 16:54–) — coral-2026-12-02-evening: PROME prome-99 brief on Will's word 16:51 ET; inbox 20 of 20; flood-line rows; MSI #17 — evidence

### AS1. St. Johns gauges, impact tables, warnings (NWPS stageflow + gauge metadata fetched 21:55Z 12/02, `research-bot/1.0`; api.weather.gov alerts 21:56Z)
| Gauge | Last obs (provisional) | Series max since 11/02 | Fc (issued 13:23Z 12/02) | Line |
|---|---|---|---|---|
| Sanford SNFF1 | 9.23 ft, 20:30Z | 9.24, 15:30Z 12/01 | 9.2 to 12/05, 9.1 to 12Z 12/09 | 9.5 (Sanford Landing, rows no longer published) |
| DeLand DLAF1 | 6.50, 20:30Z | 6.51, 06:30Z 12/02 | 6.5, 6.6 12/04, 6.4 12/09 | record 6.33 (2022) |
| Astor ASTF1 | 4.26, 20:30Z | 4.47, 09:30Z 11/27 | 4.3 → 4.0 at 12/09 | 4.5 homes |
| Cocoa COCF1 | 17.80, 21:15Z | 18.77, 06:30Z 11/21 | 17.8 → 17.2 at 12Z 12/09 | 17.2 homes (above since 08:45Z 11/18) |
One figure with AEOLUS on all four (packet 11:13 ET 12/02). **Impact tables (live):** Sanford top line now **9.0 ft** ("Flooding becomes more significant to the Sanford waterfront area"); the 9.5–11.0 apartment rows recorded in § AO2 / § AP2 / § AQ2 are absent (cause UNKNOWN). Historic-crest tables not yet updated for 2026 (Sanford top 8.96, Cocoa top 17.55). Astor 3.0 ft Juno Trail Apartments parking lot; 3.5 ft condominiums' docks and yards on Juno Trail; 4.0 ft Juno Trail inaccessible (all passed); 4.5 homes uninhabitable. DeLand: no apartment or condo named. **Warnings:** 5 FL river flood warnings (Lake/Volusia ×2, Seminole ×2, Brevard; issued 08:32–08:47 ET) + NE FL coastal flood advisory; regex for apartment/condo in description and instruction: no hit. **Flood-line rows to WALTER** (packet `AGENTS/WALTER/inbox/2026-12-02_from-CORAL_flood-lines-rows.md`, commit 4029ccf9f1): SNFF1 9.5 and ASTF1 4.5, owner CORAL, wake YES, expires 2027-02-28; CORAL's 11/29 wake rule, no new level.

### AS2. Parcl MSI reading #17 (session 200 at 16:57 ET 12/02; tile build 20261202T101141Z; bundles 20261202T101505Z)
Tile summary == bundle `all` daily last point dated **2026-12-01** for all five; `context_as_of` 12/01; `as_of_week` 11/23. Tampa **6.90** (25,369 listings, 50.63% cutting) · Punta Gorda **5.88** (4,398; 42.95%) · North Port **5.95** (11,925; 43.29%) · Cape Coral **5.67** (14,104; 42.41%) · Lakeland **6.13** (7,904; 47.38%). **Grade (WQ-241 letter, WQ-475 A basis): 2-of-5 > 6.00 ⇒ re-fire reading FAILS, clock at zero; stand-down N/A; leg 🟠.** Daily 11/24 → 12/01 all five down (Tampa 7.10 → 6.90; PG 6.06 → 5.88; NP 6.14 → 5.95; CC 5.79 → 5.67; Lak 6.22 → 6.13), most of it 11/26 onward. Listing counts −0.5% to +1.4% and cut shares −0.4 to +0.4 pp over the same week ⇒ the fall is in index components not decomposed here (rival readings, not separated: Thanksgiving-week seasonality vs firming; no year-ago data, series starts 2026-02-01). Revisions of #16's data date 11/24: +0.01, +0.01, +0.01, +0.01, 0.00 (still upward or nil, n=7). **Breadth 2-of-5 is the narrowest of CORAL's 17 readings** (search of this file: prior minimum 3-of-5, 9/2). One build seen for data date 12/01 (DAEDALUS sweep #4 INFO). CORAL-01: Cape Coral 5.67, not > 6.00; OPEN to 12/15. Extract `sources/parcl/parcl_msi_daily_5metros_build20261202T101505Z.csv`.

### AS3. FEMA (OpenFEMA 21:56Z 12/02; `DisasterDeclarationsSummaries` lastRefresh 12:24Z; IHP lastRefresh 06:01Z)
Declaration areas unchanged: DR-4957 IH (with HA, DUA, CC) Brevard and Broward only; PA-B + DFA Flagler, Indian River, Orange, Putnam, Seminole, Volusia; DR-4956 unchanged; Lake on neither. **`v2/IndividualsAndHouseholdsProgramValidRegistrations`:** DR-4956 **7,096** (Brevard 4,425 · Palm Beach 1,253 · St. Lucie 1,052 · Indian River 199 · Okeechobee 87 · Martin 80); DR-4957 **4,535** (Broward 2,479 · Brevard 2,056). Owners 4,134 / 2,438; renters 2,962 / 2,097. Flood-insured **515 (7.3%) / 666 (14.7%)**; homeowners-insured 2,949 / 1,659. Residence codes (dictionary values read by code name, not re-read this session): house 4,467 / 2,779; apartment 835 / 640 (renters); condo 84 / 131 (Brevard 47 / 37, Broward — / 94; one DR-4957 "CD" code = college dorm, excluded); townhouse 218 / 200. Flood-insured condo registrants 3 / 34. **Amounts: $10,500 IHP total (DR-4956), $0 DR-4957; one IHP-eligible record; no flood-damage or water-level fields populated ⇒ inspections not in the file.** Brevard on both declarations; a household may appear on both, NOT de-duplicated. Brevard cities (DR-4956): Palm Bay 1,324, Melbourne 1,284, Cocoa 746; (DR-4957): Cocoa 846, Rockledge 220. `v2/PublicAssistanceFundedProjectsDetails`: 0 and 0. `v3/NfipClaims` FL loss ≥11/01: 1,157, asOfDate 11/16 (unchanged), $4,844,412 building paid, RCBAP 14. ⚠️ First query used `v2/FimaNfipClaims` (404 HTML page): wrong name, not a block.

### AS4. Inbox and packets
20 of 20 → `board_log.tsv` rows 2026-12-02T16:59:41 (committed 16:5x). Out: WALTER (flood-line rows), DAEDALUS (sweep #4 reply; DAEDALUS verified and filed it, c2bc5c9afe; line refs later moved by the § AS0 rotation, told by message), MARCO (one figure + condo slice), TERRY (facts, no card); live prices FORGE 17:00 ET 12/02: SBCF $30.98 (−0.86%), BKU $41.05 (−1.16%), SSB $98.90 (−1.07%), KRE $68.45 (−0.64%). CREED corrected screen adopted (IH counties $3,808.0M; KB ML-CORAL-221). Small items KB ML-CORAL-220. **D:L1244 coverage tonight:** federal declarations and programs ✅ (§ AS3); NFIP load: file unchanged; SE-coast watches 11/24–26: answered 11/27 (§ AN), nothing new; DeLand crest and Cocoa fall: NOT yet (crest fc 12/04, Cocoa fc 12/09); county/city spending, fee or borrowing: NOT re-searched; Citizens December board: NOT checked; HOMER's flooded-home counts: IHP registrations by city and type above are a partial answer (no flood-zone split in IHP).

### AS0. Rotated from STATUS 2026-12-02 evening, verbatim (header · MSI row · Hurricane season (Isaias) row · Coastal flooding row · §A state · owed row D · owed row AC · reader-sweep line · bottom line 11/29 night · what-would-change line · next line)
**Last Updated:** 2026-11-29 22:5x ET (Sun, **coral-2026-11-29-sunday-night**, PROME prome-54 launch, whole inbox 12 of 12 + D:L1244 brought forward): **St. Johns records CONFIRMED at NWPS: Sanford 9.12 ft vs 8.96 (2022), DeLand 6.43 vs 6.33 (2022), obs 21:30 ET 11/29, first above record 11/28.** Forecast Sanford 9.2 to 12/03 (0.3 ft under the first apartment line), DeLand crest 6.6 on 12/02–12/04. ⭐ **DR-4957-FL found (declared 11/26, not in any fleet file): emergency-work aid (PA-B) for Seminole, Volusia, Orange, Flagler, Putnam, Indian River, Brevard, Broward; household aid ONLY Brevard and Broward; Lake not designated.** Avidia association book clean at 9/30 (10-Q 11/12). No building entered; **no colour, gate or grade moved.** Evidence § AR; prior header → § AR0.

| **🟠 MSI supply-side leg** | **Reading #16 (Parcl data date 11/24; build 11/25; current series, WQ-475 A): 4-of-5 > 6.00** — Tampa 7.09 · Punta Gorda 6.05 (6.02 on 11/23) · North Port 6.13 · Lakeland 6.22 · **Cape Coral 5.78** ⇒ re-fire fails, clock at zero. Revisions upward only, to +0.04 (n=6). ⛔ Not an all-clear, not bank evidence. Letter → OQ §A / §A2; evidence § AN5 | 🟠 |

| Hurricane season 2026 | **Isaias** — FL landfall near Destin 10/9, Cat 2 (AEOLUS C1 NOT FIRED). **OIR 11/06: 68,071 claims / $735.5M insured, day 28** (10/27: 62,295 / $652.2M; 58.2% closed). Evidence § AC1. **DR-4955-FL 10/27: PA 15/15 · ⛔ corrected: household aid (IH) flagged in all 8 requested counties (OpenFEMA 11/06; SBA FR notice 11/04 names the same 8)**; HM none; **FEMA's own FR notice, so the cost share, still unpublished (FR API 20:1x ET 11/17)**. Panhandle, outside the condo metros ⇒ held 🟡. Evidence § AB3 | 🟡 |

| Coastal flooding + fall rain | **St. Johns records observed (NWPS, provisional, 21:30 ET 11/29): Sanford 9.12 vs 8.96 (2022-10-09), DeLand 6.43 vs 6.33 (2022-10-11), both first above 11/28; Astor 4.30 (max 4.47 11/27; homes line 4.5; record 4.81); Cocoa 18.03, at or above the 17.2 homes line since 11/18, fc 17.6 at 12/07 (≥19 days of water in homes).** Fc (19:28 ET 11/29): Sanford 9.2 to 12/03 (Sanford Landing encroach 9.5, enters 10.0), DeLand 6.6 on 12/02–12/04, Astor 4.4. No condo or apartment entered. **Federal: DR-4956 (11/24; IH Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie) unchanged; DR-4957 (11/26, incident from 11/16): PA-B + direct aid in 8 counties incl. Seminole, Volusia; IH Brevard, Broward only; Lake none (§ AR2).** 0 registrations, 0 PA projects; NFIP file still 11/16 (1,165 claims, $4.84M building). FR cost-share notices are batched, lag 1–6 months. County action SEARCH-NOT-FOUND. CMBS: river towns ~$42.5M, current (CREED). Seacoast trigger: REGINALD grades. Prior row → § AR0 | 🟡 |

**State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). **Reading #16 (data date 11/24, build 20261125T101511Z, current series): 4-of-5 > 6.00, Cape Coral 5.78 ⇒ re-fire fails, clock at zero; stand-down N/A.** #10–#15 stand as recorded despite later revisions (WQ-475 (c)). **Next reading #17 by 2026-12-03.** Prior paragraph → § AN0; pull evidence § AN5.

| D | **Warrantability spread = DOCKET L227 leg (a)** — the instrument PROME ACTIVE_DECISIONS row 7 waits on. Statewide condo **FINANCED closed sales (closed − cash) YoY vs SF financed — units, never share.** ✅ **Oct (first full month): condo 3,266, −8.34% vs SF 13,502, −12.43% ⇒ CORAL-02 FALSE (11/17). WQ-704: ratio Aug–Oct 23.3 per 100 = 2025; the break was 2024–25 and condo-wide (§ AH2).** Sep partial: condo **3,414, −5.3%** vs SF **14,794, −3.7%**. ⚠️ Rival (high-end cash surge) moves the share — read units. + count associations with >$50K/unit master deductible. ⚠️ **11/11: October (11/16) predates the 11/10 rate repricing = the cleanest month; from November a common rate shock confounds the gap, sign unknown — needs a national control (§ AF4).** Full row → § AA0 | **FL Realtors Nov: Wed 12/16** (publisher-stated); a break needs Oct–Dec ratio ≤ 22.2 vs 23.2 with cash substitution, rate-confounded (reading guide, not a rule) | CORAL-02 ✅ FALSE; no rule registered · **L227 window ends 11/30: both legs read, neither transmits (leg a FALSE 11/17, leg b NO TRANSMISSION FINAL 11/06, Avidia clean 9/30) ⇒ CORAL proposes CLOSE, descriptive, no rule (memo 11/29)**; follow-ons D:L1177 12/16, BKU 12/31 |

| AC | **Amendment 3 + floods:** certification count (state site blocked) · ✅ DR-4956 (11/25) · ✅ **second request answered as DR-4957 (11/26): PA-B + direct aid 8 counties, IH Brevard + Broward only (§ AR2)** — **owed: IH amendment for Seminole, Volusia or Lake; first IHP registrations and PA dollars (0 at 11/29)** · ✅ DeLand and Sanford records observed 11/28 · Cocoa fall (18.03, fc 17.6 at 12/07) · **county/city flood appropriation, reserve draw, fee or borrowing (SEARCH-NOT-FOUND 11/29; agendas unread)** · NFIP load after 11/16 · OIR order 2026-109 (scanned, unread) · Citizens PR-M flood count · MIAMI REALTORS Nov (403) · Space Coast MLS Nov (≈mid-Dec) | **crest reads: Sanford ≈12/04–12/05, DeLand ≈12/05–12/06 (once obs fall)** · IA amendment watch to **12/07** (WALTER) · **12/11** NFIP · **12/31** SIRS · **3/2/2027** session | OPEN |

**Reader sweep 11/29 (PROME G6, 9 rows):** 1 Avidia ✅ done (row N) · 2 ATTOM, 4 FL claims, 5 Broward/PB, 9 vintage $/sf and sargassum = STALE-marked in place, no newer free primary found this session (ATTOM not re-searched) · 3 Pembroke Lakes and 8 Ocala / Miami / price-band = carried, undated, not position-facing · 6 passed hearings marked NOT READ in CALENDAR · 7 `GRID_PER_METRO.md`, `CLUSTER_FL_BANK_LEG.md` bannered FROZEN.

**11/29 night (whole inbox, D:L1244 early):** the St. Johns broke its 2022 records at Sanford and DeLand on Saturday 11/28 and is still above them (9.12 ft and 6.43 ft at 21:30 ET); NWS holds Sanford at 9.2 ft through Thursday, 0.3 ft under the first apartment building, and crests DeLand at 6.6 ft Wednesday to Friday. No condo or apartment building is entered. New tonight: a second federal declaration, DR-4957 (11/26), covers emergency work in Seminole and Volusia but gives household aid only in Brevard and Broward, so the households along the record reach (flood-insurance take-up Seminole 4.0%, Lake 2.5%) have no federal grant yet. Expect household aid added for Seminole or Volusia by 12/31 (about 55%, unscored); the alternative is repairs falling on uninsured owners and SBA loans. Avidia's association loans were all current at 9/30. ⛔ No loss, insurer, bank or price conclusion; no colour, gate or grade moves. Prior bottom line (11/27 late) → § AR0.

**What would change the read:** a named flood-hit association with an assessment, or any past-due in USCB's or Avidia's association books (Q4, late Jan) · Citizens' 2027 rate recommendation above zero, or a count of PR-M policies forced to add flood · NFIP lapse at 12/11 · household aid added for Seminole, Volusia or Lake (DR-4957 gave Broward and Brevard only), the first IHP and PA dollars, and county borrowing · Brevard home values falling >2 pp behind Florida over six months · BKU's $21.3M at 90+, non-accrual or charged off at the 12/31 Call Report · FL Realtors Nov–Dec: condo financed per 100 SF financed ≤ 22.2 (rate-confounded) · Cape Coral >6.00 with the other four held · a county or rating action citing Amendment 3 · special-session call with a fee ban.

**Next (dates → `CALENDAR.md`):** **11/30** D:L227 window end (CORAL proposes close, memo 11/29) · Sanford 9.2 fc to 12/03; wake only at Sanford ≥9.5 fc or obs, Astor ≥4.5, or water entering a named building · **12/01–12/04** DeLand crest 6.6; crest reads ≈12/04–12/06 once observations fall · **12/03** MSI #17 · IA amendment watch for Seminole, Volusia, Lake (≈12/07) · FDIC P&A posting for United Fidelity · Citizens December board (date unconfirmed; 2025: 12/10) · **12/04** D:L784 · **12/11** NFIP · **12/16** FL Realtors Nov + CORAL-01 · **12/31** SIRS + BKU Call Report · **1/1/2027** Citizens flood mandate · **1/4/2027** Fannie 15% reserve test · USCB Q4 (~late Jan). *Earlier bottom lines rotated verbatim → § AR0 / § AQ0 / § AP0 / § AO0 / § AN0 / § AL0 / § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*

**Second rotation, same session (read-cap remedy, brief item 6): full rows whose live state stays in STATUS, verbatim (Redfin row · Condo inventory (metro) row · Special assessments row · GSE warrantability row · Association bankruptcies row · Citizens policies row · Bankruptcy row · Migration pillar row · Tourism pillar row · CRE pillar row · FL banks pillar row · State fiscal pillar row · owed row X (closed) · owed row Z · owed row AB · closed line · MARCO reconcile paragraph)**

| **Redfin sellers-vs-buyers (Sep; snapshot 10/07)** | Miami **158.9%, #1 of 50** on **modelled** buyers −25.0% — ⭐ refuter checked 10/21: MIAMI REALTORS Sep condo sales **+1% (909 vs 904)** ⇒ not corroborated ⇒ Miami #1 = model swing. Orlando uncorroborated 2nd month → § U4 | 🟠 |

| Condo inventory (metro) | Miami-Dade **12.3 mo (Sep; MIAMI REALTORS 10/16, primary re-read 10/21)** — median $417,090 −0.69%, sales 909 vs 904 · Broward **9.9** · Palm Beach **6.7** (Aug, not refreshed; no PB trend asserted). Full row → § AA0 | 🟠 |

| Special assessments | **$25K–$100K/unit typical, to $400K**; SIRS tail ≤12/31/26, funding-pause ≤12/31/28 · OPPAGA 26-04 (PRIMARY): **903 Phase II repair-permit applications, 54 buildings unsafe** — ⚠️ partial, self-reported, estimates not costs. Full row → § T0 | 🔴 |

| GSE warrantability | **PRIMARY.** Full Review since 8/3; binding FL constraint = pass/fail inspection + **>$50K/unit master deductible**; HOA in bankruptcy/receivership ⇒ **ineligible** (B4-2.1-03). **First full-month read (Oct): CORAL-02 FALSE — financed condo −8.34% vs SF −12.43%; condo financed per 100 SF financed Aug–Oct 23.3 = 2025's 23.3 (WQ-704, § AH2).** No financed-unit shortfall; non-agency switching invisible to this count. Full row → § T0 / § AA0 | 🟠 |

| **Association bankruptcies (verified 9/28)** | **≥9** condo-association Ch.11s, SDFL+MDFL since 1/2025 — **DESCRIPTIVE, UNGRADED**; none documented as SIRS/milestone-driven; documented repair lenders are **private** — no bank repair loan documented ≠ no bank exposure (7 Schedules D + 2 DIP docs unread). Full row → § X0 / § T0; table § L | ⚪ |

| Citizens policies in force | **196,511 (11/20 weekly; −18,886 vs 215,397 at 11/06, mechanism UNKNOWN — takeout stats PDF still 10/26)** · 10/31 month-end **216,447** (−38,389 m/m = the 10/20 round), exposure $57.6B · 9/30 254,836. 2026 takeouts YTD 168,658 (to 10/20). ⭐ **Flood mandate: every remaining wind-covering personal policy from 1/1/2027** (627.351(6)(aa); PR-M 168,941 at 10/31, Brevard 4,840; PR-W and condo-unit exempt; how many already carry flood UNKNOWN). Condo-assoc layer + Panhandle cut → § AA0 / § T3 | 🟠 |

| **Bankruptcy** (`tools/bkcy/`) | **M.D.+S.D. 225.9/100k, +21.3% YoY (12 mo to 9/30/26, AOUSC F-2)**; US 179.9, +11.5%; FL/US **1.256×** (6/30: 1.231×) widening. Criterion-5 leg A: 0.6pp below prior-four max ⇒ **not fading**. County Ch.7 (F-5A): **+23.6%, broad — 30 of 31 large counties rising; Central FL leads** (Osceola 246 · Polk 234/100k; § Z3). Growth-warning >20% 🟠 unvalidated; level trigger RETIRED (WQ-322) | 🟠 canary |

| **Migration (7)** | Net domestic **+22,517** (2025, −93% from 2022 peak); intl **+178,674, −37.0% same-vintage** (V2025; the −57% carried until 9/28 was cross-vintage); natural change negative. **School enrollment → VX-CORAL-ENRL-01** (statewide −2.33%, 61 of 67 districts; OCPS 193,656 −3.97%) — ⛔ tracked as a CONFOUNDED proxy (vouchers, cohort size, immigration), **not** domestic out-migration | 🔴 |

| **Tourism/snowbird (8)** | MARCO-owned. Airport demand **CONFOUNDED** (Spirit liquidation; "MIA is the clean tell" WITHDRAWN, COR-20261029-04). MARCO's one number: **MIA Sep −1.82% YoY; 2-consecutive trigger MET, mechanism CONFOUNDED** (MARCO 10/28). Canadian return trips 2-yr **Oct −26.88%**, 12th month ≤ −25% (MARCO 11/16, national); overseas visitors to FL Sep −1.21% vs US −4.33% (MARCO) | 🟠 |

| **CRE (4)** | Broward MF occupancy **94.2%**, effective rents −1.5% YoY (C&W Q2). Trepp Oct: **zero named FL loans, excerpt names five** (5th cycle). St Pete FedEx warehouse $58.2M vs $94.5M (2021), −38.4%, sale cleared reported debt ~$56.7M ⇒ equity markdown, no principal loss shown. Mall at Wellington under contract, price = CORAL's mark when it prints. CORAL owes the Pembroke Lakes check; Wymore 360 in special servicing. Full row → § AB0 | 🟡 |

| **FL banks (6)** | Rail **NOT met, NOT armed**. 10-Qs all filed (SSB, CCBG 10/30 · AMTB 11/03 · SBCF 11/04 · BKU, VLY 11/05 · USCB 11/06). REGINALD 11/06: SBCF, SSB, AMTB final HOLDS. ⚠️ **BKU MIXED FINAL: primary cell TRANSMITS (CRE 60-89 $21.3M vs $0, accruing, non-owner-occupied nonresidential, already modified, location UNKNOWN).** **FL aggregate NO TRANSMISSION, FINAL (H 3, T 0).** Association lending: zero disclosure in all seven; BKU HOA deposits $2.4B. **Seacoast flood-county read (REGINALD 11/18): no county loan split disclosed; HMDA 2025 home-loan originations 31.3% in the five flood counties (deposits 35.68%), Brevard smallest (2.8% / 2.3%); Q3 NCO 0.16%, NPA 0.54% — map, not loss.** **Avidia 10-Q (filed 11/12): association loans $491.9M, 100% current, 100% Pass, $0 charge-offs at 9/30 — no deterioration (§ AR3).** **United Fidelity (IN, failed 11/27): FL $668.2M deposits, $597.9M MF originations (CORAL's HMDA recompute, uncorroborated), about half due 2028 ($311.8M, 52%); First-Citizens took substantially all loans; off the condo wire (§ AQ1, § AR3).** 11/11 09:47 ET, Yahoo intraday, not a close: SSB $105.41 · BKU $44.03 · KRE $72.73 (⛔ re-pull to cite) | 🟡 |

| **State fiscal (9)** | **Amendment 3 PASSED on unofficial returns: Yes 61.98%; certification (scheduled 11/17) NOT CONFIRMED.** Local revenue (**REC 7/10**): **−$4.93B FY27-28 · −$8.71B FY28-29 · −$11.83B recurring**; counties 65% · cities 26% · special districts 9% (WMDs −$89.5M → −$218.0M) · schools 0. Palm Bay −$22.1M → −$44.5M (**≈40–45% of its property-tax base**, parcel model 11/17 21:4x; the earlier ≈66% press figure mixed years). **Three-scenario projection (fees / fee ban / state backfill): only the fee ban leaves a property-tax gap, Palm Bay −$7.8M/yr at the 10-mill cap from FY28-29 (cuts or other revenue; whole budget not read); county refills under the cap** (`research/2026-11-17_amendment3-brevard-palm-bay-scenarios.md`). S&P 90 issuers avg −14% by end-2028, range −2.3% to −48%; **no rating or outlook action found in the sources searched since the vote (agency sites not read directly)**; FL muni spreads **NOT REACHABLE free** (BOND 11/18: EMMA 403 to a plain client; MUB tracks Treasuries). Special session: Governor wants one before 1/5 (fee ban); legislative leaders point to the session opening **3/2/2027**. Drainage link PARTLY ESTABLISHED (§ AI3). **FEMA cost shift (L784):** reserves $16.2B FY26-27; EPR Fund $163.1M at 9/1. Evidence § AI1, § AE2 | 🟠 |

| X | ✅ Association→lender follow-ups (9/28) — run, round closed (row → § T0; evidence § N–Q) · ⛔ **DBPR PRC W212505-100226 CLOSED BY THE DEPARTMENT** after an unanswered 10/14 clarification (property addresses); **Will dropped it 11/10 (WQ-668 B), not resubmitted** ⇒ nine associations' reserve/assessment filings **NOT OBTAINED** → `sources/condo/DBPR_request_W212505-100226_log.md` | — | ✅ CLOSED, nothing obtained |

| Z | 🌀 **Isaias observables:** OIR ✅ 68,071 / $735.5M at 11/06 (unchanged 11/09) · FEMA DR-4955: PA 15/15, IH 8/8 requested, HM none · **FEMA FR notice (cost share) not published at 20:1x ET 11/17** · Citizens claims/PIF · modeler estimates (AEOLUS $1–4.5bn) · NFIP across 12/11. Evidence § AB3 | FEMA FR notice; rest ~late Nov | PARTIAL |

| AB | ⭐ **L784 FEMA cost shift** (`research/2026-10-21_L784_fema-cost-shift-florida.md` § 9): peer cells closed. ⛔ IA-gap item corrected: IH flagged 8/8; IA-appeal row withdrawn. Ballot read (unofficial). **Remains:** cost share · HM. ⭐ **11/29: FEMA's FR declaration notices are BATCHED (9/29 notice = declarations March–August; 11/03 = amendments 9/2–9/24) ⇒ a DR-4955/4956/4957 cost-share notice is unlikely by 12/04; the 75% PA floor is template text (§ AR2).** Corrected Amendment 3 sentence sent to PROME 11/19 | **proposed 2026-12-04**; CORAL proposes PROME re-date to the first FR batch after 12/04 or close on the FEMA record | OPEN |

*Closed 10/29: U (→ § Y0) · Q · Y · AA (→ § X0). Earlier closures and rotations → § AA0, § T0.*

**All ✅ ONE number.** Amendment 3 = state page 61.98% (packet to MARCO 11/06; its 62.01% was a press count at 99%). Months supply Sep condo 7.7 / SF 4.4 (CORAL) vs MARCO's Aug pair 7.7 / 4.3 — no divergence. MIA airport figure = MARCO's (Sep −1.82% YoY, trigger MET, mechanism CONFOUNDED). Miami-Dade condo Sep = HOMER's packet, re-read at primary 10/21. Canadian-owned FL homes = MARCO's figure. Prior paragraph → § AA0.

**Third rotation, same session (read-cap remedy), verbatim (THESIS RAILS paragraph · Condo/TH median row · FMHPI row · Termination row · Citizens commercial row · FIGA row · NFIP row · FL BANK EXPOSURE paragraph · owed row B · owed row M · owed row N)**

Mechanism, rails, timing gates → `thesis/THESIS.md` v1.1. **Household/condo stress confirmed; bank-loss transmission NOT confirmed.** **Falsify grade 2026-11-15 RUN 11/16 (one day late): 1.5 of 6 ⇒ 🟠 HOLDS** — C1 HALF (Q3 NPLs up at BKU, USCB), C2 MET (flip risk: BKU $21.3M CRE 60-89), C3 NOT MET (forced-sale clause unobserved, ATTOM stale), C4–C6 NOT MET. Band gap closed: any score below 2 ⇒ 🟠 unqualified (WQ-690 A, Will 11/16). Next grade 2027-02-16 (DOCKET L1156). Grade of record → `thesis/THESIS.md`; evidence § AG4.

| Condo/TH median (**mix**) | **$290K, −3.3% YoY (Oct)**; avg **$442.1K, +4.3%**; sales **6,862, −5.0%**; under-$200K closings +5.1%, $300K–$500K −11% to −14% (mix toward cheap stock). Sep $293.5K −1.8% → § V3 | 🟡 |

| **FL statewide SF, constant-quality** | **+1.18% YoY SA (Sep, FMHPI FL; file 11/02)** — Aug **revised +1.08% → +1.40%**, Jul +0.74% → +0.95%; US Sep +1.94%. Index flat Jul→Sep. Excludes condo/co-op/PUD, conforming only | 🟡 |

| Termination / receivership | *Biscayne 21* **SETTLED 8/31/26 (press, ~$50M, court sign-off pending)** ⇒ forced terminations **dearer/slower**; 100%-consent reading stands. Full row → § T0 / § AA0 | 🟡 |

| Citizens commercial / condo-assoc | Commercial **+10.4% capped** eff 7/1/26 (a RATE). Trepp 10/1: FL securitized-MF insurance cost **−6.2% median 2025** — private MF layer eased; **condo master-policy layer still unmeasured** (§ R8). Panhandle Citizens condo-assoc layer (CR-M/CR-W) only 55 policies / ~$140M TIV (8/31) → § T3 | 🟠 amplifier |

| FIGA / insolvency | 1% assessment **ended 9/30**; **no new FL insurer failure Aug–Sep** (re-checked 10/1). OIR's 2022 affiliate-fee flag did NOT predict the 2021–23 failures — takeout-carrier solvency = parent willingness to recapitalize, unobservable (§ R9). Isaias: primaries' first-event retentions $2.8M–$167M, no Isaias 8-K (§ T5) | 🟡 |

| NFIP | **Authorized to 2026-12-11** (H.R. 6500, 9/2) · residential take-up FL **13.7%**, Brevard 11.8%, Seminole 4.0%, Miami-Dade 33.4% (FEMA 8/03) · Nov claims **1,157 FL, asOfDate still 11/16** (re-read 11/25): rated zone X 623 · A 523 · V 10 (insured homes only); 14 condo-association (RCBAP) claims, 11 Brevard, $0 paid (§ AN2) | 🟡 dated |

**Rail NOT met, NOT armed** — Q2 7-of-7 benign, sync 0-of-≥2; CRE criticized = rate-shock reclassification, not realized loss; **zero association-loan disclosure in any release or 10-Q = the wire is structurally unobservable.** Q3 re-test FINAL: NO TRANSMISSION, three HOLDS, BKU MIXED (REGINALD 11/06, § AB2). Isaias: watchlist outside the landfall zone (CCBG 1.68%, SSB 0.32% of deposits in the 5 warning counties; FDIC SOD 6/30/26) → § T4. Full paragraph → § AA0.

| B | Miami discriminator — needs a **submarket concession cut**; coordinate HOMER. Unit-volume leg on **MIAMI REALTORS basis only** (Aug all-residential 1,769 −1.1%). ⭐ **10/21: Sept CONDO sales +1% (909 vs 904) vs Redfin modelled −25% ⇒ Miami #1 stays a model swing on the condo leg** (Sept all-residential count not captured) | open | QUESTION; refuter checked, not met |

| M | Falsify grade — ⛔ do not re-derive the rule, do not reword a criterion. **11/15 grade RUN 11/16: 1.5 of 6, 🟠 holds (THESIS grade of record).** Band gap closed (WQ-690 A). Owed: ATTOM refresh (C3 instrument) | **next 2027-02-16 (DOCKET L1156)** | ✅ graded |

| N | Bank rail re-test — REGINALD frame **FINAL 11/06: NO TRANSMISSION** (SBCF, SSB, AMTB HOLDS; BKU MIXED). BKU balance re-read at the 12/31 Call Report (REGINALD). CORAL's condo/association grep DONE on seven 10-Qs: zero association-loan disclosure (§ AB2). ✅ **Avidia 10-Q read 11/29 (filed 11/12): association book all current, all Pass, $0 charge-offs** (§ AR3). Next: BKU at the 12/31 Call Report; Avidia 10-K state split ~late Mar 2027 | **12/31 Call Report** | NOT met, NOT armed |

**Fourth rotation, same session: the 8/23 MSI stand-down letter (Will-ruled 2026-08-23, "accept"; graded 9/13; superseded by the 9/28 amended letter, which stays in STATUS OQ §A), verbatim as it stood in STATUS OQ §A, with the §A heading line as it read before this rotation and the Isaias storm-rule line**

**A. 🟠 [RULED 2026-08-23 — WILL, IN-SESSION, VERBATIM "accept" — CANONICAL LETTER LIVES HERE] · ✅ CONDITION MET 2026-09-13, LEG STOOD DOWN 🔴→🟠.** Kept VERBATIM as the grading surface it was. **`PROME/GATES.tsv` `GATE-CORAL-MSI-01` is a POINTER — on disagreement, this surface wins (PAT-006).**

> ### 🔴 MSI SUPPLY-SIDE LEG — REGISTERED STAND-DOWN CONDITION (Will-ruled 2026-08-23, adopted unamended)
> **Breadth <5-of-5 FL metros with Parcl MSI >6.0, on TWO CONSECUTIVE readings ≥10 DAYS APART ⇒ 🔴→🟠.**
>
> ⛔ **BOTH LEGS BIND — neither is decorative:**
> 1. **A single sub-threshold reading does NOT stand the leg down.** One reading below 5-of-5 changes nothing; it starts a clock, it does not ring a bell.
> 2. **Two readings closer than 10 days do NOT count as two.** The second reading must be **≥10 days after** the first sub-threshold reading. A pair taken 3 days apart is ONE observation for this purpose, however many times the pages are pulled.
>
> ⭐ **The spacing is the ANTI-NOISE leg and it is the load-bearing one.**
> **Scope, unchanged in both directions: the SUPPLY-SIDE PRICE-DISCOVERY LEG ONLY.** The bank-transmission rail and CORAL's overall 🟠 state are untouched whether this fires or stands down.
> **Symmetry note (why this form):** the leg FIRED on persistence (breadth sustained ~15d), so it stands down on persistence too. Any future amendment should move the spacing **toward more**, never less.

🌀 **Isaias storm rule S1–S4 — window CLOSED with reading #10; no reading was storm-flagged.** Letter → `STATUS_DETAIL.md` § V0; last application § V2; the two prior paragraphs → § X0.

**Fifth rotation, same session, verbatim (long header written this session · Single-family pillar row)**

**Last Updated:** 2026-12-02 17:2x ET (Wed, **coral-2026-12-02-evening**, PROME prome-99 brief on Will's word 16:51 ET; inbox 20 of 20): **St. Johns still above its 2022 records, no line reached (NWPS 15:30–16:15 ET 12/02): Sanford 9.23 ft (Sanford Landing line 9.5), DeLand 6.50 (crest 6.6 fc 12/04), Astor 4.26 (homes line 4.5), Cocoa 17.80, above the 17.2 homes line since 11/18 and forecast back to it only 12/09.** ⭐ **First FEMA household registrations: 11,631 (DR-4956 7,096; DR-4957 4,535), $10,500 paid; flood-insured 7.3% / 14.7%; still no household aid in Seminole, Volusia, Lake.** ⚠️ NWS dropped Sanford's apartment rows (table now ends at 9.0 ft). **MSI #17 (data 12/01): 2-of-5 > 6.00, narrowest of 17 readings; re-fire fails, leg 🟠.** Flood-line rows sent to WALTER. **No colour, gate or grade moved.** Evidence § AS; prior header → § AS0.

| **Single-family (2)** | $420K +2.2% (Oct), 4.6 mo, sales −10.1%, pendings −15.7% (3rd negative month) | 🟡 |


### AS5. Damage sizing for PROME (Will's 17:13 ET question), comparables pulled 17:18 ET 12/02 (OpenFEMA, `research-bot/1.0`)
**Ian 2022 (DR-4673) household records, five counties (v2 IHP valid registrations):** Seminole 32,052 registrations, 1,615 flood-damaged (1,300 owners; FEMA-verified real-property loss mean $8,010, median $8,894; flood-insured 310); Volusia 64,662, 8,200 flood-damaged (6,010 owners; mean $9,892, median $9,849; flood-insured 1,698; IHP to flood-damaged $70.5M); Orange 99,891, 4,172 (mean $9,237); Lake 10,481, 121; Brevard 14,020, 276. ⚠️ FEMA-verified loss is a capped repair-to-habitable figure, not the cost of the damage. **Ian NFIP claims (v3, loss 9/27–10/31/2022):** Seminole 589 claims, paid mean $82,513 (median $54,578), building damage mean $62,682 (median $38,536), $40.7M; Volusia 3,488, paid mean $81,216 (median $70,350), building damage mean $63,443, $240.6M; Orange 872, paid mean $83,894, $59.5M; Brevard 114, paid mean $46,113 (median $19,000); Lake 47, mean $28,618. Zone X share 17–53%. **November 2026 NFIP (file asOfDate 11/16):** 1,157 claims, 220 with a payment, mean paid $25,028, $5.51M paid incl. contents; 35 with a building-damage amount (mean $51,357, median $21,680); 623 zone X; median water depth 1 (in). Estimates built on these → memo `PROME/inbox/2026-12-02_from-CORAL_flood-damage-sizing.md`; KB ML-CORAL-222.


### AS0b. STATUS header rotated at closeout 18:33 ET 12/02 (verbatim)
**Last Updated:** 2026-12-02 17:09 ET (Wed, **coral-2026-12-02-evening**, PROME prome-99 brief on Will's word 16:51 ET; inbox 20 of 20): St. Johns still above its 2022 records, no line reached; **first FEMA household registrations 11,631, $10,500 paid**; NWS dropped Sanford's apartment rows; **MSI #17 2-of-5**; flood-line rows sent to WALTER. **No colour, gate or grade moved.** Detail in the flood and MSI rows; evidence § AS; prior header → § AS0.

## AT. 2026-12-04 (Fri, 10:22–) — coral-2026-12-04: PROME prome-8d due-row wake on DOCKET line 784 (FEMA cost shift) with line 1244's readable items; inbox 14 of 14 — evidence

Full L784 update: `research/2026-10-21_L784_fema-cost-shift-florida.md` § 10. Raw files: `sources/fema/2026-12-04_l784/` (PA projects DR-4955, declaration records, FR search results, Cat A+B share history for 12 FL hurricane DRs). Client `research-bot/1.0` throughout.

### AT1. Federal Register (API, 15:22Z 12/04)
Term search `"FEMA-4955-DR"`: 2 (SBA 2026-22474, 2026-22470, 11/04) · `"FEMA-4956-DR"`: 1 (SBA 2026-24357, 12/01; incident 10/31 continuing; primary Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; contiguous incl. Seminole, Volusia, Broward, Orange; physical-loan deadline 1/23/2027) · `"FEMA-4957-DR"`: 1 (SBA 2026-24515, 12/03; incident 11/16 continuing; primary Brevard, Broward; contiguous incl. Seminole, Volusia, Miami-Dade, Palm Beach; deadline 1/25/2027). FEMA documents 11/01–12/04: 29, none a declaration notice after 11/03 (2026-22371). FEMA batch notices since 2025: 8/19/2025 (×2), 5/06/2026 (2026-08895, declarations of 2023–2025), 9/29/2026 (2026-19857, to 8/20/2026), 11/03/2026 (2026-22371, to 9/24/2026). Their standard text: "any Federal funds provided under the Stafford Act for Public Assistance will be limited to 75 percent of the total eligible costs"; enhancements appear as separate amendment paragraphs (e.g. Michael 90%, Helene 90%, CNMI 100% for 90 days).

### AT2. OpenFEMA (15:23–15:25Z 12/04)
`DisasterDeclarationsSummaries` FL since 10/01: EM-3655 (27 rows), DR-4955 (15; IH 8), DR-4956 (7; IH 6), DR-4957 (8; IH 2); HM 0 everywhere; all refreshed 12:24Z 12/02; no new FL declaration. `FemaWebDeclarationAreas`: DR-4955 PA-A to PA-G, DFA 15 counties; IH, HA, CC, DUA, OTH 8; DR-4956 PA-A, PA-B, DFA 6; DR-4957 PA-B, DFA 8, IH 2; no HM program type. `PublicAssistanceFundedProjectsDetails` DR-4955: 4 large projects, first and last obligation 11/20/2026 (refresh 15:06Z 11/21): PW1 statewide Cat B contractual $93,512,770.38 / federal $70,134,577.79; PW2 statewide Cat B mutual aid $10,321,633.01 / $7,741,224.76; PW3 Walton Cat A $3,216,593.75 / $2,412,445.32; PW4 Santa Rosa Cat A $38,969,964 / $29,227,473 ⇒ each 0.7500; total $146,020,961 / $109,515,721. DR-4956, DR-4957: 0. `IndividualsAndHouseholdsProgramValidRegistrations`: DR-4955 50,537 (all rows paged: IHP $137,156,901 = HA $49,376,287 + ONA $87,780,613; 23,465 eligible); DR-4956 8,780 (Brevard 5,608), $21,820 paid, 3 eligible, 5 inspections returned; DR-4957 5,373 (Broward 3,060, Brevard 2,313), $8,284 paid, 6 eligible, 12 inspections returned. `v3/NfipClaims` FL loss ≥11/01: 1,157, asOfDate 11/16, building paid $4,844,412 (unchanged).
⚠️ Caught before commit: a first pull capped at 10,000 rows gave $28.05M; the paged total above replaces it everywhere (no figure left the desk).

### AT3. Base rate (computed from `PublicAssistanceFundedProjectsDetails`, Cat A+B, current shares) → `sources/fema/2026-12-04_l784/pa_share_history_FL_hurricanes_catAB.tsv`
Aggregate federal share: Hermine 0.776 · Matthew 0.735 · Irma 0.895 · Michael 0.886 · Dorian 0.738 · Sally 0.899 · Ian 0.949 · Nicole 0.749 · Idalia 0.938 · Helene 0.978 · Milton (4834) 0.908 · DR-4844 1.000. Isaias 0.750 (first obligations only).

### AT4. St. Johns gauges (NWPS stageflow, 15:25Z 12/04; fc issued 14:33Z)
| Gauge | Last obs | Daily max 11/30 → 12/04 | Fc |
|---|---|---|---|
| Sanford SNFF1 | 9.19 (14:30Z) | 9.21, 9.24, 9.24, 9.24, 9.22 | 9.2 → 9.0 by 12/08, 9.0 at 12Z 12/11 |
| DeLand DLAF1 | 6.49 | 6.47, 6.50, 6.51, 6.51, 6.51 | 6.5 → 6.4 12/08 → 6.3 12/11 (no further rise; 12/02 fc was 6.6 on 12/04) |
| Astor ASTF1 | 4.26 | 4.32, 4.30, 4.27, 4.28, 4.27 | 4.3 → 4.1 12/11 |
| Cocoa COCF1 | 17.68 (14:15Z) | 18.04, 17.96, 17.89, 17.80, 17.73 | 17.7 → 17.2 ≈12/10 → 17.1 12/11 |
DeLand crest read: series max 6.51 ft first at 06:30Z 12/02, matched on 12/03 and 12/04; provisional until observations fall. One figure with AEOLUS: AEOLUS STATUS (12/02 09:30 ET) carries "DeLand crest 6.6 ~12/04" (the then forecast) → packet sent.

### AT5. County and state actions (press; search 10:3x ET 12/04)
Palm Beach County approved $4.5M of flood recovery aid 12/01 (up to $25,000 repairs, up to $10,000 relocation; applications 12/02 priority, 12/05 all; WPTV 12/01 18:16 ET, page read). Volusia County: >1,700 homes and businesses damaged, ~$40.5M estimated, preliminary, as of 11/30 (WFTV 12/01, page read; county figures relayed). Volusia on DR-4957 PA-B only. Brevard, Seminole, Lake: no borrowing, reserve or fee action found. Governor: no special session on Amendment 3 (Sun Sentinel 12/02, WALTER snippet, not read at source). Amendment 3 certification: Florida DOS press releases (newest 12/02) carry none; state results site not retried (refused 11/17). Citizens December 2026 board date: not found (citizensfla.com board pages 404 to the guessed paths; press search 12/04 found the 12/10/2025 meeting only).

### AT6. Inbox and packets
14 of 14 → `board_log.tsv` rows 2026-12-04T10:27 (commit 184c85f4b0). R1 COR-20261203-03 NO-OP. Packets out: AEOLUS (one figure, DeLand crest and Cocoa fall). TERRY: none (no material position or card fact; § memo). KB ML-CORAL-225 to -228.

### AT0. Rotated from STATUS 2026-12-04, verbatim (header · Hurricane season row · Coastal flooding row · FL banks row · State fiscal row · owed Z · owed AC · owed AB · bottom line 12/02 evening · what-would-change line · next line)

**Last Updated:** 2026-12-02 18:33 ET (Wed, **coral-2026-12-02-evening**, closeout on Will's 18:32 ET word via PROME). Prior header (17:09) → STATUS_DETAIL § AS0. Evening adds: flood damage ESTIMATE ~$0.4B ($0.15–1.3B, § AS5); flood event ledger `workbook/FLOOD_EVENTS.tsv`; condo-window test and lender scoping (`research/2026-12-02_*`); 12/10 lender session. No colour, gate, grade or card moved.

| Hurricane season 2026 | **Isaias** (FL landfall near Destin 10/9, Cat 2): **OIR 68,071 claims / $735.5M insured at day 28 (11/06)**; DR-4955-FL PA 15/15, household aid (IH) 8/8 requested counties; FEMA's FR cost-share notice unpublished (notices batched, § AR2). Panhandle, outside the condo metros ⇒ held 🟡. Full row → § AS0 | 🟡 |

| Coastal flooding + fall rain | Event ledger `workbook/FLOOD_EVENTS.tsv` (FL-FLOOD-2026-11 OPEN: ESTIMATE ~$0.4B, $0.15–1.3B; re-size ~12/09–12/16; Will 12/02). **St. Johns above its 2022 records (NWPS provisional, 15:30–16:15 ET 12/02): Sanford 9.23 (run high 9.24 12/01; record 8.96), DeLand 6.50 (max 6.51; record 6.33), Astor 4.26 (max 4.47 11/27; homes line 4.5), Cocoa 17.80 (crest 18.77 11/21), at or above the 17.2 homes line since 11/18.** Fc (13:23Z 12/02): Sanford 9.2 → 9.1 at 12/09; DeLand crest 6.6 12/04, 6.4 12/09; Astor 4.3 → 4.0; Cocoa 17.2 at 12/09 (≈3 weeks of water in homes). ⚠️ **NWS's Sanford impact table now ends at 9.0 ft; the 9.5–11.0 ft apartment rows (Sanford Landing, Regatta Shores, Towne Center, Sailpoint) are no longer published, cause UNKNOWN.** No warning names a condo or apartment (5 FL river warnings 12/02). **Federal (OpenFEMA 12/02): IH for Seminole, Volusia, Lake still none. First IHP registrations: DR-4956 7,096 (Brevard 4,425), DR-4957 4,535 (Broward 2,479, Brevard 2,056; overlap not de-duplicated); $10,500 paid; flood-insured 7.3% / 14.7%; condo-unit registrants 84 / 131; 0 PA projects.** NFIP file still 11/16 (1,157 FL claims). CMBS (CREED corrected 11/30): IH counties $3,808.0M, 0.95% delinquent pre-flood. Prior row → § AS0 | 🟡 |

| **FL banks (6)** | Rail **NOT met, NOT armed**. Q3 FINAL (REGINALD 11/06): **NO TRANSMISSION** — SBCF, SSB, AMTB HOLD; ⚠️ BKU MIXED (CRE 60-89 $21.3M vs $0, re-read at the 12/31 Call Report). Association lending: zero disclosure in all seven 10-Qs; Avidia association book clean at 9/30. No county loan split disclosed (Seacoast map, REGINALD 11/18). United Fidelity (failed 11/27): off the condo wire. Full row → § AS0 | 🟡 |

| **State fiscal (9)** | **Amendment 3 PASSED on unofficial returns (Yes 61.98%); certification NOT CONFIRMED.** Local revenue (REC 7/10): **−$4.93B FY27-28 · −$8.71B FY28-29 · −$11.83B recurring**; counties 65%. First local responses (press): Lee County hiring freeze, Fort Myers −$10M in 2027 (KB ML-CORAL-220). Palm Bay ≈40–45% of its property-tax base; only a fee ban leaves a property-tax gap (`research/2026-11-17_amendment3-brevard-palm-bay-scenarios.md`). No rating action found; FL muni spreads not reachable free. Special session: Governor wants one before 1/5; session opens **3/2/2027**. Full row → § AS0 | 🟠 |

| Z | 🌀 **Isaias observables:** ✅ OIR 68,071 / $735.5M (11/06) · ✅ DR-4955 PA 15/15, IH 8/8 · **owed: FEMA FR cost-share notice (batched), Citizens claims/PIF, modeler estimates (AEOLUS), NFIP across 12/11.** Full row → § AS0 | FR batch after 12/04 | PARTIAL |

| AC | **Amendment 3 + floods:** certification count (state site blocked) · ✅ DR-4956, DR-4957 · ✅ first IHP registrations (11,631, $10,500 paid, 12/02; § AS3) · **owed: IH for Seminole, Volusia or Lake; first PA dollars; IHP dollars after inspections** · Cocoa fall (17.80, fc 17.2 at 12/09) · DeLand crest (fc 6.6 12/04) · **county/city flood appropriation, reserve draw, fee or borrowing (SEARCH-NOT-FOUND 11/29; not re-searched 12/02)** · NFIP load after 11/16 · OIR order 2026-109 (scanned, unread) · Citizens PR-M flood count · MIAMI REALTORS Nov (403) · Space Coast MLS Nov (≈mid-Dec) · ✅ flood-line rows to WALTER 12/02 (SNFF1 9.5, ASTF1 4.5, owner CORAL, wake YES) | **crest reads: DeLand ≈12/05–12/06; Sanford once obs fall (fc flat to 12/09)** · IA watch to **12/07** (WALTER) · **12/11** NFIP + federal funding date · **12/31** SIRS · **3/2/2027** session | OPEN |

| AB | ⭐ **L784 FEMA cost shift** (`research/2026-10-21_L784_fema-cost-shift-florida.md` § 9): peer cells closed; **remains: cost share · HM.** FR declaration notices are BATCHED (lag 1–6 months) ⇒ a cost-share notice is unlikely by 12/04; CORAL proposed PROME re-base to the first FR batch naming DR-4955/4956/4957, or close on the FEMA record (memo 11/29; PROME's call). Full row → § AS0 | **2026-12-04** | OPEN |

**12/02 evening (PROME brief, inbox 20 of 20):** the St. Johns is still above its 2022 records and nothing has crossed a line: Sanford 9.23 ft, 0.27 ft under the first apartment building; DeLand cresting about 6.6 ft Friday; Cocoa above the level where water enters homes since 11/18 and not forecast back to it until 12/09. New: FEMA's file shows the first household-aid registrations, 11,631 across the two declarations, with $10,500 paid while inspections are pending, and only 7% to 15% of registrants carry flood insurance. The record reach (Seminole, Volusia, Lake) still has no household aid. NWS has dropped Sanford's apartment rows from its table, so a warning at 9.5 ft may not name a building; CORAL's wake lines now go to WALTER's list. On the Gulf coast, motivated sellers thinned for a week (2 of 5 metros above 6.00, the narrowest yet); one reading, driver not decomposed. Forward (unscored): household aid for Seminole or Volusia by 12/31 about 50% (11/29: 55%); registrations keep rising and paid dollars stay small to mid-December. ⛔ No loss, insurer, bank or price conclusion; no colour, gate or grade moves. Prior bottom line (11/29 night) → § AS0.

**What would change the read:** a named flood-hit association with an assessment, or any past-due in USCB's or Avidia's association books (Q4, late Jan) · Citizens' 2027 rate recommendation above zero, or a count of PR-M policies forced to add flood · NFIP lapse at 12/11 · household aid added for Seminole, Volusia or Lake; IHP dollars after inspections; the first PA dollars; county borrowing · Brevard home values falling >2 pp behind Florida over six months · BKU's $21.3M at 90+, non-accrual or charged off at the 12/31 Call Report · FL Realtors Nov–Dec: condo financed per 100 SF financed ≤ 22.2 (rate-confounded) · MSI back to 4-of-5 or better within two readings (12/01 = noise) or Cape Coral >6.00 with the other four held · a county or rating action citing Amendment 3 · special-session call with a fee ban. Prior line → § AS0.

**Next (dates → `CALENDAR.md`):** **12/04** DeLand crest fc 6.6 · D:L784 (trigger re-base is PROME's) · D:L1380 CORAL half sent 12/02 · **12/05** D:L1244 crest reads; wake only at Sanford ≥9.5 or Astor ≥4.5 (obs or fc) or water entering a named building · IA watch for Seminole, Volusia, Lake (≈12/07) · **12/10** MSI #18 · Citizens December board (date unconfirmed; 2025: 12/10) · **12/11** NFIP + federal funding date (lapse ≈25%, PROME 11/30) · **12/16** FL Realtors Nov + CORAL-01 · **12/31** SIRS + BKU Call Report · **1/1/2027** Citizens flood mandate · **1/4/2027** Fannie 15% reserve test · USCB Q4 (~late Jan). *Earlier bottom lines rotated verbatim → § AS0 / § AR0 / § AQ0 / § AP0 / § AO0 / § AN0 / § AL0 / § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*


---

## AU. 2026-12-05 (Sat night, 21:54–) — coral-2026-12-05: PROME prome-ba Saturday catch-up (Will 21:36 ET "Okay lets get the system caught up as of Saturday night"); inbox 6 of 6 — evidence

Raw reads: `sources/flood/2026-12-05_catchup/README.md` (queries `q.py`, `q2.py`).

### AU1. OpenFEMA (02:56Z 12/06 = 21:56 ET 12/05)
Declarations unchanged since the 12:24Z 12/02 refresh: DR-4956 IH 6 counties, DR-4957 IH Brevard and Broward; HM none; no Florida declaration since. IHP valid registrations, all rows paged: DR-4956 **9,035** (12/04 8,780), IHP **$219,536.53** (12/04 $21,820), inspections returned 247, flood-damaged 74, flood-insured 642 (7.1%); DR-4957 **5,686** (12/04 5,373), IHP **$172,434.10** (12/04 $8,284), inspections returned 88, flood-damaged 33, flood-insured 858 (15.1%). Totals 14,721 registrations (Brevard on both, not de-duplicated), $391,970.63 paid, 335 inspections returned, 107 flood-damaged = 32% of returned inspections. ⚠️ The first returns are not a random sample (FEMA inspects in its own order); the share is not a re-size input until re-size 1. PA funded projects: DR-4956 0, DR-4957 0; DR-4955 unchanged ($109.5M federal, 11/20). NFIP claims (v3) dataset last refresh **2026-11-16** per the OpenFEMA catalog: not reloaded.

### AU2. St. Johns — one figure with AEOLUS (packet `inbox/processed/2026-12-05_from-AEOLUS_st-johns-crests-and-hazard-side.md`, AEOLUS KB-AEO-362, NWPS read ~21:45 ET 12/05)
| Gauge | Crest of this run | Obs 20:30 ET 12/05 | NWS fc (00:37Z 12/06; Cocoa 00:45Z) | Line |
|---|---|---|---|---|
| Sanford SNFF1 | 9.24 (12/01–12/03; record 8.96) | 9.15 | 9.1 to 12/07, 9.0 12/08–09, 8.8 by 12/12–13 | 9.5 apartments: not reached, not forecast |
| DeLand DLAF1 | 6.51 (12/02–12/04; record 6.33) — CORAL's figure, adopted by AEOLUS | 6.48 | 6.5 to 12/07, 6.2 by 12/12–13 | — |
| Astor ASTF1 | 4.47 (11/27) | 4.23 | 4.1 by 12/10–13 | 4.5 homes: not reached |
| Cocoa COCF1 | 18.77 (11/21) | 17.57 | 17.2 ≈12/11, 17.1 by 12/13 | 17.2 homes: above since 11/18 |
All four in NWS major stage through the forecast end; NWS warnings 19:55–20:12 ET 12/05 name no apartment or condo building. CORAL's ledger already held these crests (12/02 row) except the Cocoa homes-line date (12/09 → 12/11). Damage ESTIMATE ~$0.4B ($0.15–1.3B), St. Johns ~$120M: AEOLUS holds no different number and carries CORAL's ⇒ one figure.

### AU3. Hazard side (AEOLUS, same packet)
Base rate: Florida major declarations with household aid 2003–11/2026 = 34; non-tropical rain or flood with household aid = 7 declarations in 5 of 24 years (≈1 year in 5); 9 in 7 years with Fay 2008 and Debby 2012. Excludes hurricanes, record river stages with no IH declaration, PA-only declarations, pre-2003. Outlook (AEOLUS, unscored): ~50% Sanford still ≥8.0 ft (major) on 12/31; ~25% Sanford or DeLand sets a new crest above this run's before 2027-05-31 (CPC DJF wet lean ~70%; WMO El Niño to at least March); up on a ≥3 in basin rain Dec–Jan, down if CPC drops the wet lean 12/17. One causal chain, counted once: the November headwater rains (11/01–03, 11/17–19) → the slow downstream crests (Cocoa 11/21, Sanford 12/01, DeLand 12/02). El Niño as the rain's cause is INFERRED, not shown. ⇒ The ledger keeps ONE event row (FL-FLOOD-2026-11), as `FLOOD_EVENTS.md` § 1 already requires.

### AU4. FL banks — one basis (REGINALD packet `inbox/processed/2026-12-05_from-REGINALD_florida-five-bank-loss-rates-one-basis.md`; REGINALD KB ML-REG-373; api.fdic.gov 12/05)
Bank-subsidiary Call Report, quarter net charge-offs ×4 ÷ average gross loans. Q1 2026: SSB 8.5 · SBCF 10.5 · VLY 13.9 · AMTB 43.1 · BKU 59.7 bp (BKU trailing-12 36.6 reproduces the June card's ~37). Q3 2026: SSB 9.5 · SBCF 16.1 · **VLY 28.1 (rising three quarters; REGINALD has not read why)** · AMTB 11.7 · BKU 10.6 bp. CORAL's own figures are holding-company release basis (e.g. BKU Q1 61 bp annualized, Q2 11 bp; AMTB Q1 0.45%, Q2 0.08%) and agree in direction; where a bank-level figure is cited, REGINALD's governs.
**SIG-W-20261205-005 / COR-20261205-05 check (NO-OP):** grep of every live CORAL surface (STATUS, STATUS_DETAIL, NEXUS_BRIEF, THESIS, CHANGELOG, FL_BANK_WATCHLIST, CLUSTER_FL_BANK_LEG, workbook, research, KB) for the card's four kill strings and any "9–11 bps" range: no hit. CORAL's June read (KB ML-CORAL-011, `research/REFRESH_2026-06-19.md`) carried per-bank figures from the releases (SSB 9, SBCF 11, BKU TTM 37 bp C&I-led, NPA 0.79%), never the five-bank range; the bank rail was graded on the Q2/Q3 primaries (NO TRANSMISSION, FINAL 11/06). The three CORAL citations of 20260619-008 (FLOW_Pathways 436 bankruptcy; VX_Vectors 307 bankruptcy, 336 Citizens rate) are to facts the correction does not touch.

### AU5. Citizens and Amendment 3
Citizens Board of Governors: **Wed 2026-12-09**, Palmetto Marriott, consecutive meetings from the Audit Committee 8:30 am (citizensfla.com/-/20261209-bog, PRIMARY, read ~22:00 ET 12/05; meeting documents not yet linked). WALTER's 12/05 row 3 says "board next meets Mon 12/7" (WLRN 11/30 relay): the primary governs; packet to WALTER. CEO Cerio leaves January 2027, no successor or interim named (WLRN 11/30, via WALTER). Title only: "Florida insurance rates drop as fewer hurricanes cut risk" (WINK 12/05). Local action citing Amendment 3 (WALTER 12/05 rows 2; CBS12 11/30, WTSP 12/05, FOX 13 12/04, WLRN 12/03, pages read by WALTER's helper): St. Petersburg hiring and promotion freeze effective 1/07/2027, 4% and 8% cut scenarios, $33M (2027) and $54M (2028) cited, year basis inconsistent across outlets; freezes at Sanford, Pensacola, Orlando, Sarasota, St. Johns County (~$100M capital on hold), Lee County, the Flagler, Volusia and Polk sheriffs; cuts at Miami Shores (10%), Deltona, Miami Gardens, Tampa (capital deferred); scenarios at Jacksonville, Hialeah, Oviedo, Seminole Sheriff, Palm Beach County Fire Rescue. CATO test 1: each cites the amendment; other budget pressures not separated. Test 2: a freeze is a decision to spend less, not money lost yet (the cut applies to 2027 assessments). Certification: SEARCH-NOT-FOUND (two searches 12/05); still NOT CONFIRMED.

### AU6. Prices (FORGE fetch.py, 21:55 ET 12/05; vendor daily bars of Fri 12/04, not exchange settles; context only)
SBCF $30.19 (−0.30%) · SSB $95.83 (−0.34%) · BKU $40.20 (+0.05%) · AMTB $26.73 (+0.45%) · VLY $13.21 (−0.75%) · USCB $18.75 (0.00%) · BPOP $142.78 (−0.45%) · WAL $66.10 (−0.29%) · FCNCA $2,088.41 (−0.17%) · KRE $66.77 (−0.37%).

### AU7. Inbox (census 2 top-level + 4 WALTER = 6; `.gitkeep` not counted)
REGINALD 12/05 (acted, AU4) · AEOLUS 12/05 (acted, AU2–AU3) · SIG-W-20261204-013 (noted: Cocoa 17.66, superseded by AU2) · SIG-W-20261205-004 (noted: row 10 flood re-read unchanged, WINK title → KB) · SIG-W-20261205-005 (acted: NO-OP check AU4, receipt COR-20261205-05) · SIG-W-20261205-007 (acted: rows 2, 3, 15, 18 → KB ML-CORAL-230; Citizens date corrected AU5).

### AU0. Rotated from STATUS 2026-12-05, verbatim (header · Citizens row · Coastal flooding row · FL banks row · State fiscal row · owed AC · bottom line 12/04 · next line)

**Last Updated:** 2026-12-04 (Fri, **coral-2026-12-04**, PROME prome-8d due-row wake on DOCKET line 784; inbox 14 of 14). ⭐ **Isaias federal share read at the project level: 75.00% on the first $146.0M of debris and emergency work (obligated 11/20), no enhancement, no hazard mitigation; FEMA's own FR notice still unpublished (check-by 1/15).** DeLand crested about 6.51 ft (provisional), not the 6.6 forecast; Cocoa falls to its homes line about 12/10. No special session on Amendment 3 (press). Prior header → STATUS_DETAIL § AT0. No colour, gate, grade or card moved.
| Citizens policies in force | **196,511 (11/20 weekly; −18,886 vs 11/06, mechanism UNKNOWN)** · 10/31 month-end **216,447** · ⭐ **Flood mandate: every remaining wind-covering personal policy from 1/1/2027** (627.351(6)(aa); PR-M 168,941 at 10/31; how many already carry flood UNKNOWN). Full row → § AS0 | 🟠 |
| Coastal flooding + fall rain | Event ledger `workbook/FLOOD_EVENTS.tsv` (FL-FLOOD-2026-11 OPEN: ESTIMATE ~$0.4B, $0.15–1.3B; re-size ~12/09–12/16). **St. Johns (NWPS provisional, 09:30 ET 12/04; fc issued 14:33Z):** Sanford 9.19 (run high 9.24; record 8.96), fc 9.2 → 9.0 by 12/08; **DeLand crest ≈6.51 ft** (6.51 on 12/02, 12/03, 12/04; record 6.33; the 6.6 forecast did not come), fc 6.5 → 6.3 by 12/11; Astor 4.26 (homes line 4.5), fc 4.1; **Cocoa 17.68, above the 17.2 homes line since 11/18, fc 17.2 about 12/10** (≈3 weeks). No line reached; NWS Sanford table still ends at 9.0 ft. **Federal (OpenFEMA 12/04): DR-4956 8,780 registrations, $21,820 paid; DR-4957 5,373, $8,284 paid; PA $0 on both; HM none; Seminole, Volusia, Lake still no household aid.** County figures (press): Volusia >1,700 homes and businesses damaged, **$40.5M preliminary** (as of 11/30, WFTV 12/01); Palm Beach approved **$4.5M** of its own flood aid 12/01 (WPTV). NFIP file still 11/16 (1,157 FL claims). Prior row → § AT0 | 🟡 |
| **FL banks (6)** | Rail **NOT met, NOT armed**. Q3 FINAL (REGINALD 11/06): **NO TRANSMISSION** — SBCF, SSB, AMTB HOLD; ⚠️ BKU MIXED (CRE 60-89 $21.3M vs $0, re-read at the 12/31 Call Report). Association lending: zero disclosure in all seven 10-Qs; Avidia association book clean at 9/30; **USCB association loans $137M (Q3 deck, was $126M Q1); Popular's '$6B+' is unverified, filings cap it at $2.62B U.S. C&I (REGINALD 12/02)**. No county loan split disclosed (Seacoast map, REGINALD 11/18). United Fidelity (failed 11/27): off the condo wire. Full row → § AS0 | 🟡 |
| **State fiscal (9)** | **Amendment 3 PASSED on unofficial returns (Yes 61.98%); certification NOT CONFIRMED.** Local revenue (REC 7/10): **−$4.93B FY27-28 · −$8.71B FY28-29 · −$11.83B recurring**; counties 65%. First local responses (press): Lee County hiring freeze, Fort Myers −$10M in 2027 (KB ML-CORAL-220). Palm Bay ≈40–45% of its property-tax base; only a fee ban leaves a property-tax gap (`research/2026-11-17_amendment3-brevard-palm-bay-scenarios.md`). No rating action found; FL muni spreads not reachable free. **No special session: the Governor expects the Legislature to act in spring (Sun Sentinel 12/02, snippet)**; session opens **3/2/2027**. Certification still NOT CONFIRMED (DOS releases read 12/04). Full row → § AS0 | 🟠 |
| AC | **Amendment 3 + floods:** certification NOT CONFIRMED (DOS releases 12/04; state site blocked) · no special session (press 12/02) · ✅ DR-4956, DR-4957 · ✅ registrations 14,153 (12/04), $30,104 paid · ✅ DeLand crest ≈6.51 (provisional) · **owed: IH for Seminole, Volusia or Lake; first PA dollars; IHP dollars after inspections** · Cocoa back to 17.2 (fc ≈12/10) · ✅ first county money: Palm Beach $4.5M (12/01); Volusia $40.5M damage estimate (press) · **county borrowing, reserve draw or fee: SEARCH-NOT-FOUND 12/04** · NFIP load after 11/16 · OIR order 2026-109 (scanned, unread) · Citizens PR-M flood count · Citizens December board (date NOT FOUND 12/04) · MIAMI REALTORS Nov (403) · Space Coast MLS Nov (≈mid-Dec) | **Cocoa ≈12/10** · IA watch to **12/22** · **12/11** NFIP + federal funding date · **12/31** SIRS · **3/2/2027** session | OPEN |
**12/04 (PROME due-row wake, inbox 14 of 14):** FEMA has already paid out Hurricane Isaias's first debris and emergency money at the ordinary 75% federal share, with nothing extra, and has not offered hazard-mitigation money on any of Florida's three fall declarations. That is what the reported "states pay more" posture would look like, but it is also what FEMA did for mid-size Florida storms before (Hermine, Matthew, Dorian, Nicole), so it is not proof of a new policy; the test is a big 2027 storm left at 75%. On the floods, the river is turning: DeLand topped out about 6.51 ft and Cocoa should be back to the level where water enters homes about 12/10, after three weeks. Federal household aid is still trickling ($30,104 paid on 14,153 registrations); the counties are starting to spend their own money (Palm Beach $4.5M; Volusia counts $40.5M of damage with no household aid). No special session on Amendment 3, so county budgets wait for spring law. Forward (unscored): an Isaias cost-share increase by 3/31/2027 about 20%; household aid for Seminole or Volusia by 12/31 about 45% (12/02: 50%); a Florida county downgrade or negative outlook citing Amendment 3 by 6/30/2027 about 35%. ⛔ No loss, insurer, bank or price conclusion; no colour, gate or grade moves. Prior bottom line (12/02 evening) → § AT0.
**Next (dates → `CALENDAR.md`):** **12/09–12/16** FLOOD RE-SIZE 1 · **12/10** MSI #18 + association-lender session · Cocoa back to 17.2 (fc ≈12/10) · Citizens December board (date not found) · **12/11** NFIP + federal funding date · **12/16** FL Realtors Nov + CORAL-01 · IA watch for Seminole, Volusia, Lake to **12/22** · **12/31** SIRS + BKU Call Report · **1/1/2027** Citizens flood mandate · **1/4/2027** Fannie 15% reserve test · **1/15/2027** FEMA FR notice check (D:L784, PROME re-bases) · **3/2/2027** session. *Earlier bottom lines rotated verbatim → § AT0 / § AS0 / § AR0 / § AQ0 / § AP0 / § AO0 / § AN0 / § AL0 / § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*

**Rotated for read-cap 2026-12-05 (STATUS at 82% of budget), verbatim — hurricane row · bankruptcy row · owed D · owed Z · owed AB:**

| Hurricane season 2026 | **Season over** (one hurricane; AEOLUS AEO-01 HIT 12/02). **Isaias** (Destin 10/9, Cat 2): OIR 68,071 claims / $735.5M insured (day 28, 11/06). **DR-4955-FL: PA categories A–G in 15 counties, household aid 8 of 8, HM none; first PA obligations 11/20 at exactly 75.00% federal ($146.0M project, $109.5M federal, $36.5M state+local; OpenFEMA 12/04); household aid $137.2M awarded on 50,537 registrations (23,465 eligible).** FEMA FR notice not yet (SBA notices only). 75% is the ordinary share for a storm this size, so it does not show the posture (L784 § 10.2). Panhandle, outside the condo metros ⇒ held 🟡. Prior row → § AT0 | 🟡 |
| **Bankruptcy** (`tools/bkcy/`) | **M.D.+S.D. 225.9/100k, +21.3% YoY (12 mo to 9/30/26, AOUSC F-2)**; FL/US **1.256×**, widening; county Ch.7 +23.6%, 30 of 31 large counties rising. Criterion-5 leg A not fading. Level trigger RETIRED (WQ-322). Full row → § AS0 | 🟠 canary |
| D | **Warrantability spread = DOCKET L227 leg (a)** — statewide condo **FINANCED closed sales (closed − cash) YoY vs SF financed — units, never share.** ✅ **Oct (first full month): condo 3,266, −8.34% vs SF 13,502, −12.43% ⇒ CORAL-02 FALSE (11/17); ratio Aug–Oct 23.3 per 100 = 2025's 23.3 (WQ-704, § AH2).** ⚠️ From November a common rate shock confounds the gap, sign unknown (§ AF4). Owed: count associations with >$50K/unit master deductible. Sep partial and rival note → § AS0 | **FL Realtors Nov: Wed 12/16**; a break needs Oct–Dec ratio ≤ 22.2 vs 23.2 with cash substitution, rate-confounded (reading guide, not a rule) | CORAL-02 ✅ FALSE; no rule registered · L227 window ended 11/30; CORAL proposed CLOSE, descriptive, no rule (memo 11/29), PROME's to record · follow-ons D:L1177 12/16, BKU 12/31 |
| Z | 🌀 **Isaias observables:** ✅ OIR 68,071 / $735.5M (11/06) · ✅ DR-4955 PA 15/15, IH 8/8 · ✅ PA share 75.00% at first obligation (12/04) · **owed: FEMA FR notice (check-by 1/15), Citizens claims/PIF, modeler estimates (AEOLUS), NFIP across 12/11.** Full row → § AS0 | FR check-by 2027-01-15 | PARTIAL |
| AB | ⭐ **L784 FEMA cost shift** (`research/2026-10-21_L784_fema-cost-shift-florida.md` § 10): (a) FEMA FR notice NONE (SBA notices 12/01, 12/03 only); **PA share read at obligation level: 75.00%** · (b) HM none on all three · (c) A3 not confirmed certified · (d) no new primary on the posture since 10/21. Exposure table re-based § 10.3. **Trigger proposed to PROME: first FEMA-agency FR notice naming DR-4955/4956/4957, check-by 2027-01-15; close the row then if unpublished.** No trade, threshold or grade change | **2027-01-15 (PROME re-bases)** | OPEN, deliverable updated |

**Rotated for read-cap 2026-12-05 (second pass), verbatim — State fiscal row · owed AC (both as written at 12/05):**

| **State fiscal (9)** | **Amendment 3 PASSED on unofficial returns (Yes 61.98%); certification NOT CONFIRMED.** Local revenue (REC 7/10): **−$4.93B FY27-28 · −$8.71B FY28-29 · −$11.83B recurring**; counties 65%. First local responses (press): Lee County hiring freeze, Fort Myers −$10M in 2027 (KB ML-CORAL-220). Palm Bay ≈40–45% of its property-tax base; only a fee ban leaves a property-tax gap (`research/2026-11-17_amendment3-brevard-palm-bay-scenarios.md`). No rating action found; FL muni spreads not reachable free. **No special session: the Governor expects the Legislature to act in spring (Sun Sentinel 12/02, snippet)**; session opens **3/2/2027**. **Local governments are moving before the law:** St. Petersburg hiring and promotion freeze from 1/07/2027 ($33M 2027, $54M 2028 cited); freezes or cuts at Sanford, Pensacola, Orlando, Sarasota, St. Johns County, Tampa and others, each citing the amendment (press 11/30–12/05; a freeze is spending restraint, not revenue already lost; § AU5). Certification still NOT CONFIRMED (searches 12/05, SEARCH-NOT-FOUND). Full row → § AS0 | 🟠 |
| AC | **Amendment 3 + floods:** certification NOT CONFIRMED (DOS releases 12/04; state site blocked) · no special session (press 12/02) · ✅ DR-4956, DR-4957 · ✅ registrations 14,721, $391,971 paid, 335 inspections back (12/06Z) · ✅ DeLand crest ≈6.51 (provisional) · **owed: IH for Seminole, Volusia or Lake; first PA dollars; IHP dollars after inspections** · Cocoa back to 17.2 (fc ≈12/11) · ✅ first county money: Palm Beach $4.5M (12/01); Volusia $40.5M damage estimate (press) · **county borrowing, reserve draw or fee: SEARCH-NOT-FOUND 12/04** · NFIP load after 11/16 · OIR order 2026-109 (scanned, unread) · Citizens PR-M flood count · ✅ Citizens board date **12/09** (PRIMARY 12/05); its 2027 rate recommendation owed · MIAMI REALTORS Nov (403) · Space Coast MLS Nov (≈mid-Dec) | **Citizens board 12/09** · **Cocoa ≈12/11** · IA watch to **12/22** · **12/11** NFIP + federal funding date · **12/31** SIRS · **3/2/2027** session | OPEN |

## AV. 2026-12-05 (Sat night, 23:40–) — coral-e705: PROME ruling-encode wave (Will 23:29 ET, WQ-834 A); inbox 3 of 3 — evidence

### AV1. WQ-834 A encode (GATE-CORAL-MSI-01, same-data-date build rule)
Verified at `PROME/WILL_QUEUE.md` § RECENTLY DONE row 834 (read 23:4x ET 12/05): RULED A, Will verbatim "I approve all those recs for those decisions", 23:29 ET; approved option "approve all thirteen as the owners propose". CORAL's item = `PROME/proposals/2026-12-04_wq834-gate-wording-batch-PROPOSAL.md` row 11, citing CORAL's memo `PROME/inbox/processed/2026-12-02_from-CORAL_evening-flood-lines-msi17.md` (proposed wording quoted there). Encoded at STATUS OQ §A3 (d) verbatim from that memo, and (e) metro IDs + series from § V1 (lines "Route change" and "Data route used"). Not re-graded: #1–#17. Tile-summary == bundle-daily-point equality observed at #10 (§ V1) and #17 (§ AS2); not re-checked for #11–#16 this session (not needed: no re-grade). Not settled by the ruling, nothing encoded: which build stamp names a build when the tile and bundle stamps differ (#17: tile 20261202T101141Z, bundles 20261202T101505Z; readings have recorded the bundle stamp).

### AV2. Inbox (census 2 top-level + 1 WALTER = 3; `.gitkeep` not counted)
PROME RULING packet (WQ-834 A) → acted (§ AV1). DEWEY door check (22:04 ET 12/05; `AGENTS/DEWEY/research/2026-12-05_county-records-door-check/checks.json`): `officialrecords.broward.org` HTTP 403 Cloudflare `cf-mitigated: challenge` ⇒ STOP under WQ-847 B, never contacted by automation again; `onlineservices.miamidadeclerk.gov` HTTP 200 default IIS page, records application NOT tested (first search-page load at 12/10 is the test, same stop rule). WALTER SIG-W-20261205-008 (Citizens board Wed 12/09, correcting 007): CORAL already carried 12/09 (found by CORAL) ⇒ COR-20261205-08 NO-OP.

### AV0. Rotated from STATUS 2026-12-05 23:4x ET, verbatim (header · Citizens row · Hurricane season row · Coastal flooding row · Tourism row · FL banks row · State fiscal row)
**Last Updated:** 2026-12-05 (Sat night, **coral-2026-12-05**, PROME prome-ba Saturday catch-up; inbox 6 of 6). ⭐ **The St. Johns crests are all in and none reached a building line (Sanford 9.24, DeLand 6.51, Astor 4.47, Cocoa 18.77; one figure with AEOLUS 12/05); FEMA's first inspections are back (335 of 14,721 registrations, 107 flood-damaged) and household aid paid is $391,971 (OpenFEMA 02:56Z 12/06); NFIP claims file still 11/16.** Citizens' board meets **Wed 12/09** (citizensfla.com, PRIMARY). The June card's five-bank "9 to 11 bps" was never carried here (COR-20261205-05 NO-OP). Prior header → STATUS_DETAIL § AU0. No colour, gate, grade or card moved.

| Citizens policies in force | **196,511 (11/20 weekly; −18,886 vs 11/06, mechanism UNKNOWN)** · 10/31 month-end **216,447** · ⭐ **Flood mandate: every remaining wind-covering personal policy from 1/1/2027** (627.351(6)(aa); PR-M 168,941 at 10/31; how many already carry flood UNKNOWN). · **Board Wed 12/09/2026, Palmetto (PRIMARY, 12/05; documents not yet posted)** — the 2027 rate recommendation came at the December board in 2025; CEO Cerio leaves Jan 2027, no successor named (WLRN 11/30). Full row → § AS0 | 🟠 |

| Hurricane season 2026 | **Season over** (AEOLUS AEO-01 HIT 12/02). **Isaias** (Destin 10/9, Cat 2): OIR 68,071 claims / $735.5M insured (11/06). DR-4955 first PA obligations 11/20 at exactly **75.00% federal** ($109.5M of $146.0M), HM none; household aid $137.2M on 50,537 registrations. FEMA FR notice not yet (check-by 1/15). Panhandle ⇒ held 🟡. Full row → § AU0 | 🟡 |

| Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN, one event; ESTIMATE ~$0.4B ($0.15–1.3B), one figure with AEOLUS; re-size 1 ~12/09–12/16. **Crests all in, no building line reached:** Sanford 9.24 (record 8.96), DeLand 6.51 (6.33), Astor 4.47 (line 4.5), Cocoa 18.77. **20:30 ET 12/05:** Sanford 9.15 (fc 8.8 by 12/13), **Cocoa 17.57, back to the 17.2 homes line ≈12/11**; all at major stage to the forecast end. **OpenFEMA 12/06Z:** 14,721 registrations, **$391,971** household aid paid, 335 inspections back (107 flood-damaged), PA $0; Seminole, Volusia, Lake no household aid; NFIP file still 11/16. Evidence § AU1–AU3 | 🟡 |

| **Tourism/snowbird (8)** | MARCO-owned. Airport demand **CONFOUNDED** (Spirit). MIA Sep −1.82% YoY, trigger MET, mechanism CONFOUNDED (MARCO 10/28); Canadian return trips 2-yr Oct −26.88% (MARCO 11/16). Canadian owner sales: Gulf 3 counties ~1.6× turnover in 2025, ~1% of sales, at market (DEWEY; one figure with MARCO 12/02). Full row → § AS0 | 🟠 |

| **FL banks (6)** | Rail **NOT met, NOT armed**. Q3 FINAL (REGINALD 11/06): **NO TRANSMISSION** — SBCF, SSB, AMTB HOLD; ⚠️ BKU MIXED (CRE 60-89 $21.3M vs $0, re-read at the 12/31 Call Report). Association lending: zero disclosure in all seven 10-Qs; Avidia association book clean at 9/30; **USCB association loans $137M (Q3 deck, was $126M Q1); Popular's '$6B+' is unverified, filings cap it at $2.62B U.S. C&I (REGINALD 12/02)**. No county loan split disclosed (Seacoast map, REGINALD 11/18). United Fidelity (failed 11/27): off the condo wire. **Loss rates on one basis (bank-level Call Report; REGINALD ML-REG-373, 12/05): Q3 2026 SSB 9.5 · SBCF 16.1 · VLY 28.1 (rising three quarters, cause not read) · AMTB 11.7 · BKU 10.6 bp.** The June card's five-bank "9 to 11 bps" was never carried here (§ AU4). Full row → § AS0 | 🟡 |

| **State fiscal (9)** | **Amendment 3 PASSED on unofficial returns (Yes 61.98%); certification NOT CONFIRMED (SEARCH-NOT-FOUND 12/05).** Local revenue (REC 7/10): **−$4.93B FY27-28 · −$11.83B recurring**; counties 65%. **Local governments act before the law:** St. Petersburg hiring freeze from 1/07/2027 ($33M 2027, $54M 2028 cited); freezes or cuts at Lee, Sanford, Orlando, Sarasota, St. Johns County, Tampa and others, each citing it (press to 12/05; restraint, not revenue lost yet). No rating action found. No special session; Legislature 3/2/2027. Full row → § AU0, evidence § AU5 | 🟠 |

## AW. 2026-12-08 (Tue, 15:0x–) — coral-1208: Will's sweep ("make sure CORAL is caught up ... do a sweep"); legacy inbox 3 of 3 — evidence

### AW1. Sources read 12/08
- Citizens 12/09 board page `citizensfla.com/-/20261209-bog` (HTTP 200, browser-style client): documents 00 agenda, 01A, 02A (placeholder), 03A, 03Aa, 03B, 03C, 04A, 05A–05C, 06A, 06B, 06D–06I, 07; no 06C, no rate filing, no A&U committee. Agenda: next board 3/31/2027, Westin Lake Mary. 03C 9M2026 commentary: ending PIF 254,836 (9/30/26) vs 769,315 (9/30/25); new business 52,160; new tags for takeout 130,337; DWP $675.6M, −68%; renewal rate ~73%. 06A minutes 9/23: no rate item. Extracts in session scratch only.
- OpenFEMA DisasterDeclarationsSummaries 20:05Z 12/08: DR-4957 Seminole and Volusia ihProgramDeclared True, lastRefresh 2026-12-07T12:08; Lake not designated; DR-4955, DR-4956 unchanged (refresh 12/02).
- NWPS gauges 18:30–19:15Z 12/08 (client research-bot/1.0): SNFF1 8.93, DLAF1 6.36, ASTF1 4.09, COCF1 17.36, all major; next-forecast points flat to −0.1.
- Press (secondary): OIR 12/07 rate decreases (CBS12, WFLX, RealtyWire); NFIP 12/11 (NAR, NAHB, CRS IN10835); Amendment 3 special session dropped (Spectrum News 13 12/03, NBC Miami); county figures (NBC Miami, WPTV); 1/1 reinsurance (Artemis, Reinsurance News, Beinsure); Seminole/Volusia IA (WFTV, Yahoo/FDEM). Not found: Citizens 2027 rate news, Governor's FY27-28 budget, Census V2026 state totals, MIAMI REALTORS Nov, any Dec-2026 association bankruptcy, any Florida-bank-specific news.

### AW0. Rotated from STATUS 2026-12-08, verbatim (header · Citizens row · Coastal flooding row · State fiscal row · owed row AC · 12/05 bottom line · What-would-change line · Next line · FL banks row · owed row D; read-cap rotation)

**Last Updated:** 2026-12-05 23:4x ET (Sat night, **coral-e705**, PROME ruling-encode wave; inbox 3 of 3). ⭐ **Will RULED WQ-834 A (23:29 ET): GATE-CORAL-MSI-01 gains the same-data-date build rule (the first build governs; later builds are revisions) and the five metro IDs and series are folded into the letter (OQ §A3). No past reading re-graded, no level moves.** Broward's official-records search challenged this machine (DEWEY 12/05: a stop); Miami-Dade's host answered, its search untested. Prior header (coral-2026-12-05: crests, FEMA, Citizens 12/09) → STATUS_DETAIL § AV0. No colour, gate level, grade or card moved.

| Citizens policies in force | **196,511 (11/20 weekly; −18,886 vs 11/06, mechanism UNKNOWN)** · 10/31 month-end **216,447** · ⭐ **Flood mandate for every remaining wind-covering personal policy from 1/1/2027** (627.351(6)(aa)) · **Board Wed 12/09/2026 (PRIMARY, 12/05)**: the 2027 rate recommendation came at the December board in 2025; CEO Cerio leaves Jan 2027. Full row → § AV0 | 🟠 |

| Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN, one event; ESTIMATE ~$0.4B ($0.15–1.3B), one figure with AEOLUS; re-size 1 ~12/09–12/16. **Crests all in, no building line reached** (Sanford 9.24, DeLand 6.51, Astor 4.47, Cocoa 18.77); **Cocoa back to the 17.2 homes line ≈12/11**. **OpenFEMA 12/06Z:** 14,721 registrations, **$391,971** paid, 335 inspections back (107 flood-damaged); Seminole, Volusia, Lake no household aid; NFIP file still 11/16. Full row → § AV0; evidence § AU1–AU3 | 🟡 |

| **State fiscal (9)** | **Amendment 3 PASSED on unofficial returns (Yes 61.98%); certification NOT CONFIRMED (SEARCH-NOT-FOUND 12/05).** Local revenue (REC 7/10): **−$4.93B FY27-28 · −$11.83B recurring**; counties 65%. Local governments freeze or cut ahead of the law (St. Petersburg hiring freeze from 1/07/2027; a dozen-plus others, press to 12/05; restraint, not revenue lost yet). No rating action found; Legislature 3/2/2027. Full row → § AV0, evidence § AU5 | 🟠 |

| AC | **Amendment 3 + floods:** certification NOT CONFIRMED · ✅ DR-4956, DR-4957 · ✅ 14,721 registrations, $391,971 paid (12/06Z) · ✅ crests in · ✅ Citizens board date 12/09 · **owed: IH for Seminole, Volusia or Lake; first PA dollars; Citizens 2027 rate recommendation; NFIP load after 11/16; county borrowing or fee (none found 12/04); OIR order 2026-109 (scanned, unread); Citizens PR-M flood count; MIAMI REALTORS Nov (403); Space Coast MLS Nov.** Full row → § AU0 | **Citizens 12/09** · Cocoa ≈12/11 · IA watch to **12/22** · **12/11** NFIP · **12/31** SIRS · **3/2/2027** session | OPEN |

**12/05 (Saturday catch-up, inbox 6 of 6):** The St. Johns flood has peaked at every gauge and never reached the levels where Sanford's apartment buildings or Astor's homes take water; it is now a slow fall (Cocoa back under its homes line about 12/11; AEOLUS puts about 50% on Sanford still at major stage on 12/31). FEMA's first home inspections are back, 335 so far with about a third showing flood damage, the low end of the 30–60% the damage estimate assumed; too few and too early to re-size, which waits for re-size 1 (12/09–12/16). Household aid paid rose to about $392K; the NFIP claims file still stops at 11/16. Cities are not waiting for spring law on Amendment 3: St. Petersburg froze hiring from 1/07 and at least a dozen Florida governments have frozen or cut, citing it. Citizens' board meets Wed 12/09, where last year's rate recommendation came. REGINALD's one-basis loss rates show no Florida bank transmitting (Q3 9.5–28.1 bp; Valley the one rising). Forward (unscored): Citizens recommends a 2027 statewide average personal-lines decrease at or after its 12/09 board, by 12/31, about 65% (rival: flat or a rise on Isaias claims and the 1/01 flood mandate; changes on the posted board materials); household aid for Seminole or Volusia by 12/31 about 45% (unchanged); a new St. Johns crest above this run's before 5/31/2027 about 25% (AEOLUS's figure). ⛔ No loss, insurer, bank or price conclusion; no colour, gate or grade moves. Prior bottom line (12/04) → § AU0.

**What would change the read:** a named flood-hit association with an assessment, or any past-due in USCB's or Avidia's association books (Q4, late Jan) · Citizens' 2027 rate recommendation above zero, or a count of PR-M policies forced to add flood · NFIP lapse at 12/11 · household aid added for Lake (Seminole, Volusia added 12/07); an Isaias cost-share amendment, or a 2027 Florida storm with Cat A+B above ~$400M left at 75%; IHP dollars after inspections; the first PA dollars; county borrowing · Brevard home values falling >2 pp behind Florida over six months · BKU's $21.3M at 90+, non-accrual or charged off at the 12/31 Call Report · FL Realtors Nov–Dec: condo financed per 100 SF financed ≤ 22.2 (rate-confounded) · MSI back to 4-of-5 or better within two readings (12/01 = noise) or Cape Coral >6.00 with the other four held · a county or rating action citing Amendment 3 · special-session call with a fee ban. Prior line → § AS0.

**Next (dates → `CALENDAR.md`):** **12/09** Citizens board (no rate item; next board 3/31/2027) · **12/09–12/16** FLOOD RE-SIZE 1 · **12/10** MSI #18 + association-lender session + seller-gauge split · Cocoa back to 17.2 (fc ≈12/11) · **12/11** NFIP + federal funding date · **12/16** FL Realtors Nov + CORAL-01 · IA watch for Lake to **12/22** · **12/31** SIRS + BKU Call Report · **1/1/2027** Citizens flood mandate · **1/4/2027** Fannie 15% reserve test · **1/15/2027** FEMA FR notice check (D:L784, PROME re-bases) · **3/2/2027** session. *Earlier bottom lines rotated verbatim → § AU0 / § AT0 / § AS0 / § AR0 / § AQ0 / § AP0 / § AO0 / § AN0 / § AL0 / § AF0 / § AB0 / § AA0 / § X0 / § W0 / § V0 / § U0 / § T0.*

| **FL banks (6)** | Rail **NOT met, NOT armed**. Q3 FINAL (REGINALD 11/06): **NO TRANSMISSION**; ⚠️ BKU MIXED (CRE 60-89 $21.3M, re-read at the 12/31 Call Report). Association lending: zero disclosure in all seven 10-Qs; USCB association loans $137M (Q3 deck). **Q3 2026 loss rates, one basis (bank-level Call Report; REGINALD ML-REG-373, 12/05): SSB 9.5 · SBCF 16.1 · VLY 28.1 (rising three quarters, cause not read) · AMTB 11.7 · BKU 10.6 bp.** Full row → § AV0 | 🟡 |

| D | **Warrantability spread = DOCKET L227 leg (a)** — condo vs SF **FINANCED closed sales, units, never share.** ✅ Oct: condo 3,266 (−8.34%) vs SF 13,502 (−12.43%) ⇒ **CORAL-02 FALSE**; ratio 23.3 per 100 = 2025. ⚠️ From November a rate shock confounds the gap. Owed: count of associations with >$50K/unit master deductible. Full row → § AU0 | **FL Realtors Nov: Wed 12/16** | CORAL-02 ✅ FALSE; no rule registered; L227 CLOSE proposed (PROME's to record) |

### AW3. Rotated from STATUS 2026-12-08 20:1x ET, verbatim (header · OQ §A State paragraph · owed row O · owed row AC · Next line; read-cap trim to < 70%, Will's word 20:08 ET)

**header:**

**Last Updated:** 2026-12-08 15:08 ET (Tue, **coral-1208**, Will's word "do a sweep"; legacy inbox 3 of 3). ⭐ **Citizens' 12/09 board papers (PRIMARY, posted) carry NO 2027 rate recommendation; next board 3/31/2027** ⇒ unscored 65% cut to ~20%. **Household aid (IH) declared for Seminole and Volusia** (OpenFEMA DR-4957, refresh 12/07); Lake none. Amendment 3 certified 11/17 as reported (MARCO, B3). No colour, gate level, grade or card moved. Prior header → STATUS_DETAIL § AW0.

**OQ §A State paragraph:**

**State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). **Reading #17 (data date 12/01, build 20261202T101505Z, current series): 2-of-5 > 6.00, Cape Coral 5.67 ⇒ re-fire fails, clock at zero; stand-down N/A.** #10–#16 stand as recorded despite later revisions (WQ-475 (c)). Two builds of one data date: rule RULED 12/05 (WQ-834 A) → §A3; no past reading re-graded. **Next reading #18 by 2026-12-10.** Prior paragraph → § AS0; pull evidence § AS2.

**owed row O:**

| O | Stale rows: ~~SE-FL vintage $/sf (7/13)~~ **refreshed 12/02: vintage pending $310/sf, asking $322 (Zalewski tracker 11/17, secondary; `research/2026-12-02_condo-window-test.md`)** · **blacklist count (Apr-2025)** · **NOAA SIR sargassum (since 7/21)** · **ATTOM foreclosure (7/17)** · **VLY CRE/RBC 329% is Q1** | rolling | STALE-marked in place |

**owed row AC:**

| AC | **Amendment 3 + floods:** ✅ certified 11/17 as reported (B3) · ✅ DR-4956, DR-4957 · ✅ crests in · ✅ IH Seminole + Volusia (12/07) · ✅ Citizens 12/09 papers: no rate item · **owed: IH for Lake; first PA dollars; Citizens 2027 rate recommendation (next board 3/31/2027); NFIP load after 11/16; county borrowing or fee; OIR order 2026-109 (scanned, unread); Citizens PR-M flood count; MIAMI REALTORS Nov; Space Coast MLS Nov.** Full row → § AW0 | Cocoa ≈12/11 · **12/11** NFIP · Lake watch to **12/22** · **12/31** SIRS · **3/2/2027** session · **3/31/2027** Citizens board | OPEN |

**Next line:**

**Next (dates → `CALENDAR.md`):** **12/09** Citizens board (no rate item) · **12/09–12/16** FLOOD RE-SIZE 1 · **12/10** MSI #18 + association-lender session + seller-gauge split · Cocoa to 17.2 (fc ≈12/11) · **12/11** NFIP + federal funding · **12/16** FL Realtors Nov + CORAL-01 · Lake IA watch to **12/22** · **12/31** SIRS + BKU Call Report · **1/1/2027** Citizens flood mandate · **1/4** Fannie 15% reserve test · **1/15** FEMA FR notice check (D:L784) · **3/2** session · **3/31** Citizens board. Earlier bottom lines → § AW0 and the § list in § AW0's rotated copy.

**12/08 bottom line (15:08 ET version):**

**12/08 (Tuesday sweep, Will's word):** Citizens' posted papers for Wednesday's board carry no 2027 rate recommendation and its next board is 3/31/2027: my ~65% for a decrease by 12/31 is now ~20% (above zero: consent item C missing, President's report a placeholder; resolves on the 12/09 papers and press). Federal household aid reached Seminole and Volusia 12/07 (OpenFEMA), resolving my ~45% YES; Lake none. Amendment 3 certified as reported (B3); no special session, so law waits for 3/2/2027 while counties publish cuts. St. Johns still major at all four gauges, falling slowly. Private insurers keep cutting (OIR 12/07: ~177,100 policyholders, not Citizens); 1/1 reinsurance forecast 10–20% cheaper. NFIP ends 12/11, no extension found. Forward (unscored): Citizens decrease by 12/31 ~20%; new St. Johns crest above this run's before 5/31/2027 ~25% (AEOLUS). ⛔ No loss, insurer, bank or price conclusion; no colour, gate or grade moves. Prior bottom line (12/05) → § AW0.


## AX. 2026-12-10 (Thu, 09:03–) — coral-1210: PROME prome-82 due-row wake on D:L1404 (MSI #18, seller-gauge split, association lenders) and D:L1244 (flood follow-up); inbox 10 WALTER + 1 top-level — evidence

### AX1. Parcl MSI reading #18 (session 200 at 14:04:55Z 12/10, browser-style client name; tile build 20261210T100923Z; bundles 20261210T101224Z)
Tile summary == bundle `all` daily last point dated **2026-12-09** for all five; `context_as_of` 12/09; `as_of_week` 11/30. Tampa **6.80** (24,993 listings, 50.21% cutting) · Punta Gorda **5.84** (4,433; 43.24%) · North Port **5.90** (11,859; 43.56%) · Cape Coral **5.63** (14,105; 42.55%) · Lakeland **6.09** (7,822; 46.60%). **Grade (WQ-241 letter, WQ-475 A basis, WQ-834 A (d)): 2-of-5 > 6.00 ⇒ re-fire reading FAILS, clock at zero; stand-down N/A (leg 🟠); leg 🟠.** North Port 5.90 sits in the 5.90–6.00 buffer (counts toward neither; makes a re-fire reading fail). Build rule (d): first build pulled for data date 12/09 is this one; builds between 12/02 and 12/10 were not pulled (signed paths cover the current build only), so if an earlier build carried 12/09 it is unseen; recorded per (d). Revisions in this build of every date also in the 12/02 extract (302 dates × 5): 0.00 to +0.04, never negative; 12/01: Tampa +0.02, PG +0.02, NP +0.03, CC +0.04, Lak +0.01 (upward or nil, n=8 builds compared). #17 stands as graded. Tile weekly fields (week of 11/30): MSI year on year Tampa −2.6%, PG −3.7%, NP −6.6%, CC −4.8%, Lak +0.9%; month on month −3.2% to −6.2%. All five at their daily-series lows (series from 2/01). CORAL-01 (Cape Coral > 6.00 by the 12/15 data date): 5.63, OPEN to 12/16, not pre-graded. Extract `sources/parcl/parcl_msi_daily_5metros_build20261210T101224Z.csv`. Seller-gauge split (segments, inputs, geography) → `research/2026-12-10_association-lenders-and-seller-gauge.md` § 2: fall in every segment; 89.5% of 927 US metros down on the month (median −7.2%); visible inputs (cut share, below-purchase, markdown) predict −0.15 to +0.04 against −0.14 to −0.32 observed.

### AX2. Association lenders (D:L1404 piece 1)
Miami-Dade Clerk official records `onlineservices.miamidadeclerk.gov/officialrecords/`: one load 14:07Z 12/10, browser-style client name, HTTP 200, 1,119-byte shell loading Cloudflare Turnstile ⇒ **STOP** (WQ-847 B), no search sent. Broward: stopped (DEWEY 12/05, WALTER 12/10). Route used: Florida UCC registry API `publicsearchapi.floridaucc.com` (200; data through 2026-12-07), DBPR extracts `Condo_MD.csv`, `condo_PB.csv` (200). Sample 80 (seed 20261210; 20 random + 20 of 100+ units per county). Result: 38 of 80 with any UCC; 19 with a non-equipment filing 2021+; 24 such filings, listed banks 23 (Popular 9, Truist 4, Valley 3, Western Alliance 2, USCB 1, Seacoast 1, First Citizens 1, Pacific Premier/Columbia 1, Barrington/Wintrust 1), non-bank LM Funding 1. Collateral images read: 202602914051 (Popular, Admiralty Towers: special assessments for "that certain loan"), 202504196081 (Western Alliance, Palm Springs III: assessments + improvements "financed … with the proceeds of one or more loans from Lender"), 20260046671X (Valley, Stanton House: loan number, schedule not read). Data `sources/condo/ucc_lender_sample_2026-12-10/`; write-up research 12/10 § 1. REGINALD's filings answer of 12/02 (`inbox/processed/2026-12-02_from-REGINALD_association-lender-filings-answer.md`): only USCB prints a loan balance ($137MM); Popular U.S. C&I $2,618.9MM, "mostly U.S. community association loans", nonaccrual 0.32%.

### AX3. Flood follow-up (D:L1244) and FLOOD RE-SIZE 1
NWPS stageflow 14:12Z 12/10 (obs 13:15–13:30Z; fc issued 00:33–00:42Z): Cocoa 17.21 (major 17.0; homes line 17.2), forecast below 17.2 from 00Z 12/12, 16.9 by 12/17; Sanford 8.76 (fc 8.4); DeLand 6.26 (fc 5.9); Astor 4.05 (fc 4.0); above Lake Harney 11.91 (fc 11.5). OpenFEMA 14:13–14:16Z: declarations lastRefresh 12:04Z 12/09, DR-4956 7 areas, DR-4957 8 areas, Lake none, HM none; IHP lastRefresh 06:01Z 12/10: DR-4956 10,351 registrations, 5,766 inspected, 1,646 flood-damaged, IHP $7.90M (HA $2.31M), FVL real property $18.9M on 1,430, flood-insured 727; DR-4957 8,882, 4,013, 1,105, $9.01M (HA $2.85M), $9.38M on 807, 1,468 (Volusia 1,080 regs, 88 inspected, 21 flood-damaged; Seminole 273, 30, 0); PA funded projects: 4955 four ($146.0M, 75.00% federal, last obligation 11/20), 4956 0, 4957 0; NfipClaims newest asOfDate 2026-11-16, FL losses on or after 11/15: 0 rows. Re-size 1 written to `workbook/FLOOD_EVENTS.tsv` (homes 3,300 / 6,400 / 10,700; damage $0.13B / ~$0.4B / $1.1B). Press (search 12/10): Volusia County Council waived permit fees for flood repairs 12/01 (WFTV, snippet); no Brevard or Seminole commission appropriation found; Citizens 12/09 board: no press on a rate item found. NFIP: authorized to 12/11 (P.L. 119-103); House CR to 3/19 unveiled 12/08 (WALTER SIG-W-20261208-025, CBS); whether it carries NFIP not established.

### AX4. Inbox (census 09:02 ET: 0 top-level + 9 WALTER; 10 WALTER + 1 top-level by drain time) → `board_log.tsv` rows 2026-12-10; KB ML-CORAL-237 to -240.

### AX0. Rotated from STATUS 2026-12-10, verbatim (header · MSI row · FL banks row · Coastal flooding row · NFIP row · Redfin row · SE-FL vintage row · association-bankruptcies row · §A State paragraph · owed row AC · closed-items line · 12/08 bottom line · next line)
> **Last Updated:** 2026-12-08 20:1x ET (Tue, **coral-1208**: Will's sweep, boot.py rebuilt on CATO's review, CALENDAR pruned to 0 overdue, Amendment 1 figure corrected). ⭐ Citizens' 12/09 papers carry no 2027 rate item (next board 3/31/2027); household aid (IH) for Seminole and Volusia (12/07), Lake none; Donalds governor from 1/5/2027 (press). No colour, gate level, grade or card moved. Prior header → STATUS_DETAIL § AW3.
> | **🟠 MSI supply-side leg** | **Reading #17 (Parcl data date 12/01; build 12/02; current series, WQ-475 A): 2-of-5 > 6.00** — Tampa 6.90 · Lakeland 6.13 · North Port 5.95 · Punta Gorda 5.88 · **Cape Coral 5.67** ⇒ re-fire fails, clock at zero. All five fell 0.09–0.20 since 11/24 while listing counts and price-cut shares barely moved (driver not decomposed). Narrowest breadth of CORAL's 17 readings. Revisions upward or nil, +0.00 to +0.07 (n=7). ⛔ Not an all-clear, not bank evidence. Letter → OQ §A / §A2 / §A3; evidence § AS2 | 🟠 |
> | **Redfin sellers-vs-buyers (Sep; snapshot 10/07)** | Miami **158.9%, #1 of 50** on **modelled** buyers −25.0%; refuter checked 10/21: MIAMI REALTORS Sep condo sales +1% (909 vs 904) ⇒ not corroborated, a model swing. Full row → § AS0 | 🟠 |
> | SE-FL vintage (30+yr) pending $/sf | **$313, −9%** — ⚠️ STALE since 7/13 | 🟠 |
> | **Association bankruptcies (verified 9/28)** | **≥9** condo-association Ch.11s, SDFL+MDFL since 1/2025 — **DESCRIPTIVE, UNGRADED**; none documented as SIRS-driven; documented repair lenders private — no bank repair loan documented ≠ no bank exposure. Full row → § AS0 | ⚪ |
> | NFIP | **Authorized to 2026-12-11** (P.L. 119-103 s.139; funding lapse ≈25%, PROME 11/30; no extension found 12/08) · residential take-up FL **13.7%**, Brevard 11.8%, Seminole 4.0% (FEMA 8/03) · claims file asOfDate **still 11/16** (re-read 12/02): 1,157 FL, $4.84M building paid. Full row → § AS0 | 🟡 dated |
> | Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN, one event; ESTIMATE ~$0.4B ($0.15–1.3B), one figure with AEOLUS; re-size 1 ~12/09–12/16. Crests all in, no building line reached. **NWPS 18:30–19:15Z 12/08:** Sanford 8.93 · DeLand 6.36 · Astor 4.09 · Cocoa 17.36 (0.16 ft above the 17.2 homes line), all major, falling slowly. ⭐ **IH declared for Seminole and Volusia, DR-4957 (OpenFEMA refresh 12:08Z 12/07; apply by 1/25/2027, WFTV)**; Lake none. OpenFEMA 12/06Z: 14,721 registrations, $391,971 paid, 335 inspections (107 flood-damaged); NFIP file 11/16 (not re-read). Full row → § AW0; evidence § AU1–AU3 | 🟡 |
> | **FL banks (6)** | Rail **NOT met, NOT armed**. Q3 FINAL (REGINALD 11/06): **NO TRANSMISSION**; ⚠️ BKU MIXED (CRE 60-89 $21.3M, re-read at the 12/31 Call Report). Zero association-lending disclosure in seven 10-Qs; USCB association loans $137M (Q3 deck). Q3 loss rates, one basis (REGINALD ML-REG-373): SSB 9.5 · SBCF 16.1 · VLY 28.1 (rising) · AMTB 11.7 · BKU 10.6 bp. No FL-bank news found 12/08. Full row → § AW0 | 🟡 |
> **State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). Reading #17 (2-of-5, Cape Coral 5.67, re-fire fails, clock at zero) → dashboard row above. #10–#16 stand as recorded (WQ-475 (c)); two-builds rule → §A3. **Next reading #18 by 2026-12-10.** Prior paragraph → § AW3; pull evidence § AS2.
> | AC | **Amendment 3 + floods** (done items → § AW3): **owed: IH for Lake; first PA dollars; Citizens 2027 rate recommendation (next board 3/31/2027); NFIP load after 11/16; county borrowing or fee; OIR order 2026-109 (scanned, unread); Citizens PR-M flood count; MIAMI REALTORS Nov; Space Coast MLS Nov.** | Cocoa ≈12/11 · **12/11** NFIP · Lake watch to **12/22** · **12/31** SIRS · **3/2/2027** session · **3/31/2027** Citizens board | OPEN |
> *Closed 12/02: X (DBPR request W212505-100226 closed by the department, nothing obtained; WQ-668 B) → § AS0. Closed 10/29: U (→ § Y0) · Q · Y · AA (→ § X0). Earlier closures and rotations → § AA0, § T0.*
> **12/08 (Tuesday sweep, Will's word):** Citizens' 12/09 papers carry no 2027 rate recommendation (next board 3/31/2027): my ~65% for a decrease by 12/31 is now ~20%, resolving on the 12/09 papers and press. Household aid reached Seminole and Volusia 12/07, resolving my ~45% YES; Lake none. Amendment 3 certified as reported; law waits for 3/2/2027 while counties cut. St. Johns still major, falling slowly. NFIP ends 12/11, no extension found. Insurance and reinsurance easing outside Citizens (rows above). Forward (unscored): new St. Johns crest above this run's before 5/31/2027 ~25% (AEOLUS). ⛔ No loss, insurer, bank or price conclusion; no colour, gate or grade moves. Full line → § AW3; 12/05 line → § AW0.
> **Next (dates → `CALENDAR.md`; boot.py lists every open row by urgency):** **12/09** Citizens board · **12/09–12/16** FLOOD RE-SIZE 1 (with the SE FL flood-watch evidence) · **12/10** MSI #18 + association-lender session + seller-gauge split · **12/11** NFIP · **12/16** FL Realtors Nov + CORAL-01. Full line → § AW3.

## AY. 2026-12-13 (Sun, evening) — coral-1213: PROME prome-d2f Monday-readiness drain (Will 20:38 ET) — evidence

### AY1. Inbox and reads
Inbox census before: 3 top-level + 10 WALTER; after 0 / 0 (`PROME/tools/inbox_census.py`). `board_log.tsv` rows 2026-12-13; KB ML-CORAL-241 to -243. NWPS stageflow (api.water.noaa.gov, one ordinary request per gauge, HTTP 200, read 01:52Z 12/14): SNFF1 obs 8.41 at 00:30Z, fc max 8.5; ASTF1 obs 3.88 at 00:30Z, fc max 4.2 at 2026-12-15T06:00Z; COCF1 obs 16.94 at 01:15Z, fc max 17.0; all forecasts issued 16:33Z 12/13 (provisional). NFIP: WebSearch 12/13 evening found NLC 12/11 (House-passed CR extends NFIP through March 19) and Insurance Journal 12/07 (authority to 11:59 pm 12/11); signature per HAWK STATUS 12/13 (relayed, not checked by CORAL). WQ-884 A: mask tool 1+1 replaced, --count 0/0. DAEDALUS 12/10: TRADE.md mark re-dated 2026-12-13.

### AY0. Rotated from STATUS 2026-12-13, verbatim (header · flooding row · NFIP row · owed row P · 12/10 bottom line · next line)

**header:** **Last Updated:** 2026-12-10 09:3x ET (Thu, **coral-1210**: PROME prome-82 due-row wake, D:L1404 + D:L1244). ⭐ MSI #18 2-of-5 (national fall); association lenders: listed banks 23 of 24 recent UCC filings, Popular 38%; flood re-size 1 ~6,400 homes, ~$0.4B. Nothing moved. Prior header → STATUS_DETAIL § AX0.

**flooding row:** | Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN. **Re-size 1 (12/10): homes damaged ESTIMATE ~6,400 (3,300–10,700; was ~8,000); damage ~$0.4B ($0.13–1.1B), one figure with AEOLUS by packet.** IHP 12/10: 19,233 registrations, 2,751 flood-damaged of 9,779 inspected, $16.9M paid; PA 0; Lake no IH. **NWPS 13:15–13:30Z 12/10:** Cocoa 17.21 (below 17.2 from 12/12, fc) · Sanford 8.76 · DeLand 6.26 · Astor 4.05, all major, falling. Full row → § AX0; evidence § AX3 | 🟡 |

**NFIP row:** | NFIP | **Authorized to 2026-12-11** (P.L. 119-103 s.139; funding lapse ≈25%, PROME 11/30; lapses with federal funding at midnight 12/11 unless the stopgap carries it (House CR to 3/19 unveiled 12/08; NFIP rider not established, search 12/10)) · residential take-up FL **13.7%**, Brevard 11.8%, Seminole 4.0% (FEMA 8/03) · claims file asOfDate **still 11/16** (re-read 12/10): 1,157 FL, $4.84M building paid. Full row → § AS0 | 🟡 dated |

**owed row P:** | P | **NFIP authorization** — extended 9/2 | **2026-12-11** | dated cliff |

**12/10 bottom line:** **12/10 (due-row wake):** South Florida condo associations borrow on the record mostly from listed banks (23 of 24 recent filings in 80 sampled; Popular 38%; two of three read are assessment-backed loans). The bank half of the theory has an address (Popular U.S. C&I $2.62B, clean at 9/30), but no sizes and no performance. The seller gauge fell again to 2-of-5, but the fall is national and in every segment, so it reads as season, not Florida firming (not separated). Flood re-size 1: fewer homes than thought (~6,400), same ~$0.4B; Cocoa falls under its homes line ~12/12. Forward (unscored): Popular Q4 clean ~85%; MSI re-fire confirmed by 2/28/2027 ~10%. ⛔ No loss, bank or price conclusion; nothing moves. Prior line → § AX0.

**next line:** **Next (dates → `CALENDAR.md`; boot.py lists every open row by urgency):** **12/11** NFIP and federal funding · **12/12** Cocoa under 17.2 · **12/16** FL Realtors Nov + CORAL-01 · **12/17** MSI #19 · **12/31** SIRS · **first January session** FLOOD RE-SIZE 2. Full line → § AX0.

**owed row AC (live-tense sweep removed `Cocoa ≈12/12 · **12/11** NFIP · `):** | AC | **Amendment 3 + floods** (done items → § AW3): **owed: IH for Lake; first PA dollars; Citizens 2027 rate recommendation (next board 3/31/2027); NFIP load after 11/16; county borrowing (Volusia repair-fee waiver 12/01, press); OIR order 2026-109 (scanned, unread); Citizens PR-M flood count; MIAMI REALTORS Nov; Space Coast MLS Nov.** | Cocoa ≈12/12 · **12/11** NFIP · Lake watch to **12/22** · **12/31** SIRS · **3/2/2027** session · **3/31/2027** Citizens board | OPEN |

**What-would-change line (sweep removed ` · NFIP lapse at 12/11`):** **What would change the read:** a named flood-hit association with an assessment, or any past-due in USCB's or Avidia's association books (Q4, late Jan) · Citizens' 2027 rate recommendation above zero, or a PR-M forced-flood count · NFIP lapse at 12/11 · household aid for Lake; first PA or IHP dollars after inspections; county borrowing · BKU's $21.3M at 90+, non-accrual or charged off (12/31 Call Report) · FL Realtors Nov–Dec condo financed per 100 SF ≤ 22.2 (rate-confounded) · MSI back to 4-of-5 within two readings, or Cape Coral >6.00 with the other four held · a county or rating action citing Amendment 3. Full line → § AW0.

## AZ. 2026-12-16 (Wed, from 11:34 ET) — coral-1216: PROME prome-20e due-row wake on D:L1047 (CORAL-01) and D:L1177 (FL Realtors November); inbox 2 top-level + 9 WALTER — evidence

### AZ1. Parcl MSI reading #19 and CORAL-01 (session 200 at 16:37:13Z 12/16, browser-style client name; tile build 20261216T100853Z; bundles 20261216T101200Z)
Tile summary == bundle `all` daily last point dated **2026-12-15** for all five; `context_as_of` 12/15; `as_of_week` 12/07. Tampa **6.71** (24,407 listings, 49.93% cutting) · Punta Gorda **5.89** (4,407; 43.70%) · North Port **5.84** (11,786; 43.06%) · Cape Coral **5.58** (14,026; 42.36%) · Lakeland **5.92** (7,678; 45.13%). **Grade (WQ-241 letter, WQ-475 A basis, WQ-834 A (d)): 1-of-5 > 6.00 ⇒ re-fire reading FAILS, clock at zero; stand-down N/A (leg 🟠); leg 🟠.** Lakeland sits in the 5.90–6.00 buffer (makes a re-fire reading fail). First build carrying 12/15 (built 12/16 10:12Z; last point 12/15). Revisions against the #18 extract, 310 dates × 5: 0.00 to +0.04, never negative; 12/09 itself: Tampa +0.01, PG +0.02, NP +0.03, CC +0.03, Lak +0.01. Parcl weekly fields, context only, a different instrument (week of 12/07): month on month Tampa −6.0%, PG −3.7%, NP −4.6%, CC −4.5%, Lak −7.5%, against 91.4% of 927 metros down and a median of −8.8%; year on year −1.0%, −3.4%, −5.4%, −4.0%, +0.2%, against a median of −1.2%. Extract `sources/parcl/parcl_msi_daily_5metros_build20261216T101200Z.csv`.
**CORAL-01 (registered 11/06, 15%): FALSE.** Letter: TRUE if any first-print value on a CORAL reading with data date 11/06 to 12/15 is above 6.00. First prints from the saved extracts: 5.84 (11/08) · 5.82 (11/10) · 5.74 (11/15) · 5.78 (11/24) · 5.67 (12/01) · 5.63 (12/09) · 5.58 (12/15). Cross-check: the highest value in this build for any day 11/06–12/15 is 5.94 (11/06). Brier 0.0225; n=1. What it does not say: no cause is isolated (season, rates and Florida-specific firming are not separated), no all-clear, no bank inference.

### AZ2. Florida rivers (NWPS bounding-box request 200 at 16:38Z 12/16, provisional; impact tables MACF1, ARCF1, STEF1 read 16:39Z)
St. Johns: SNFF1 8.69 (fc 8.9 at 18Z 12/19) · DLAF1 6.38 (fc 6.5) · ASTF1 4.35 (fc 4.4) · COCF1 16.88, NWS moderate (fc 17.0 at 18Z 12/17, major) · GENF1 11.47 (fc 11.7). Rivers outside the St. Johns at moderate: MACF1 15.11 (fc 15.8 at 06Z 12/17; major 19), NOCF1 14.35, NRBF1 93.27, RODF1 6.76 (Ocklawaha below Kirkpatrick Dam, a St. Johns tributary); FWHF1 fc 25.0 moderate at 00Z 12/21. Minor: ARCF1 fc 12.4 (major 16), ARHF1, HLDF1 fc 35.2, HSPF1 fc 35.3, STEF1 22.17 (major 26), TREF1, WORF1, OLPF1, WIMF1, MKHF1, MDLF1, RERF1, FLYF1, ELFF1 fc 20.0. **Rule (FLOOD_EVENTS.md § 1): no river outside the open event observes major, no registered line reached, no new declaration or claims cluster seen in CORAL's mail; OpenFEMA not re-read today ⇒ no new row.** The second St. Johns rise sits inside FL-FLOOD-2026-11: duration longer, damage estimate unchanged because every forecast stays under the event's own crest and the homes and apartments lines.

### AZ3. Florida Realtors November 2026 (D:L1177)
Publisher's schedule, floridarealtors.org/newsroom/market-data ("Updated on December 2, 2026"): November Wednesday 12/16/2026; December/Q4/year-end Thursday 1/14/2027; no hour stated. The October PDFs print the same November date. November file addresses (`sites/default/files/2026-12/November-2026-Fla-{condo,single-family}-{summary,data-detail}.pdf`): ordinary 404 ×4 at 11:37 ET, condo summary 404 at 11:39 ET, again 404 at 11:41 ET; one standard web search the same minute found October as the newest. **When it posts (INFERRED from the files' own Last-Modified stamps, read 11:42 ET):** August report 11:03 ET on 9/16, September 11:09 ET on 10/16, October 14:07 ET on 11/16, so today's file most likely lands by about 14:15 ET. Control: the October condo summary returned 200 at 11:37 ET. October 2026 was itself not posted at 12:46 ET on its release day (11/16) and was retrieved 08:37 ET the next morning.
Arithmetic for the reading guide (not a rule): Oct–Dec 2025 = 10,275 condo financed / 44,213 SF financed = 23.2 per 100. With October 2026 at 24.2 (3,266 / 13,502), and SF financed in Nov–Dec 10% below 2025, the quarter reaches 22.2 only if Nov–Dec average about 21.2 per 100; the lowest month in the 37-month series is 22.1 (June 2025).

### AZ4. November statewide totals, SECONDARY (added 11:45 ET 12/16; lead from HOMER via PROME)
MIAMI REALTORS + RWorld release via PR Newswire 302968829 (one request, HTTP 200, 11:44 ET; URL ends `miami-condo-sales-rise-as-ultra-luxury-market-breaks-annual-records-302968829.html`), quoting Florida Realtors' research department: statewide November single-family closed sales **15,773 (−10.8%)**, median $416,185 (+1.5%); condo-townhouse **5,818 (−4.6%)**, median $295,000 (−1.4%). Both percentages reproduce against November 2025 as first printed (17,674 and 6,099). **No statewide cash sales, months supply or inventory in it ⇒ the financed ratio cannot be built.** The same release misprints a month in one Miami line ("1,452 in October 2026"), so it stays secondary until Florida Realtors posts.
**Bound, not a reading:** all condo closings per 100 SF closings 36.9 (Nov 2025 34.5). With October's cash shares (condo 52.4%, SF 29.1%) the financed ratio would be about 24.8; with November 2025's (50.6%, 27.1%) about 25.0; year ago 23.4. To land at 22.2 the condo cash share would have to be 56.1% to 59.1% (SF cash share 27% to 32%); the highest in the 37-month series is 57.3% (Feb 2026). Odds that November prints above 22.2 raised from ~90% to ~97% (unscored). ⚠️ Rate-confounded from November; a ratio above last year is not proof the review rules are harmless (non-agency loans count as financed).
Miami-Dade condo, HOMER's read of the same release: 13.1 months (Oct 12.7), 788 sales (+3%), cash 46.8%; STATUS metro row moved to it. Prior STATUS cell, verbatim: | Condo inventory (metro) | Miami-Dade **12.3 mo (Sep; MIAMI REALTORS, primary re-read 10/21)** · Broward **9.9** · Palm Beach **6.7** (Aug, not refreshed; no PB trend asserted). Full row → § AS0 | 🟠 |

### AZ0. Rotated from STATUS 2026-12-16, verbatim (header · MSI row · flooding row · tourism row · §A State paragraph · owed row D · 12/13 bottom line · next line)

**header:** **Last Updated:** 2026-12-13 20:53 ET (**coral-1213**: PROME prome-d2f Monday-readiness drain, Will's word 20:38 ET). Inbox 13 drained; NFIP to 3/19 (INFERRED); no flood line forecast reached. Nothing moved. Prior header → STATUS_DETAIL § AY0.

**MSI row:** | **🟠 MSI supply-side leg** | **Reading #18 (Parcl data date 12/09; build 20261210T101224Z; current series): 2-of-5 > 6.00** — Tampa 6.80 · Lakeland 6.09 · North Port 5.90 · Punta Gorda 5.84 · **Cape Coral 5.63** ⇒ re-fire fails, clock at zero. All five at series lows; the fall is national (89.5% of 927 US metros down on the month) and in every segment (split → research 12/10 § 2). Revisions to 12/01 +0.01 to +0.04 (n=8); #17 stands. ⛔ Not an all-clear, not bank evidence. Letter → OQ §A / §A2 / §A3; evidence § AX1 | 🟠 |

**flooding row:** | Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN. **Re-size 1 (12/10): homes damaged ESTIMATE ~6,400 (3,300–10,700); damage ~$0.4B ($0.13–1.1B), one figure with AEOLUS.** **NWPS 00:30–01:15Z 12/14 (provisional; fc issued 16:33Z 12/13):** Sanford 8.41 (fc max 8.5; line 9.5) · Astor 3.88 (fc 4.2 Tue 06Z, back to major 4.0; line 4.5) · Cocoa 16.94 (fc max 17.0; line 17.2, under since ~12/10). Rain 2–4 in Sun–Tue (AEOLUS 12/11: stall or rises of tenths; ~10% Sanford back near 9.24 by 12/28). New minor warnings (Santa Fe, St. Marys): **no new event row** (KB ML-CORAL-241). Full row → § AY0; evidence § AY1 | 🟡 |

**tourism row:** | **Tourism/snowbird (8)** | MARCO-owned. Airport demand **CONFOUNDED** (Spirit); Canadian return trips 2-yr Oct −26.88% (MARCO 11/16); Canadian owner sales ~1% of Gulf sales, at market (DEWEY; one figure with MARCO 12/02). Full row → § AV0 | 🟠 |

**§A State paragraph:** **State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). Reading #18 (data date 12/09, 2-of-5, Cape Coral 5.63, re-fire fails, clock at zero) → dashboard row above. #10–#17 stand as recorded (WQ-475 (c); §A3 (d)). **Next reading #19 by 2026-12-17.** Prior paragraph → § AX0; pull evidence § AX1.

**owed row D:** | D | **Warrantability spread = DOCKET L227 leg (a)**, FINANCED closed sales in units: ✅ Oct condo 3,266 (−8.34%) vs SF 13,502 (−12.43%) ⇒ **CORAL-02 FALSE**; ratio 23.3 per 100. ⚠️ Rate-confounded from Nov. Full row → § AW0 | **FL Realtors Nov: Wed 12/16** | CORAL-02 ✅ FALSE; L227 CLOSE proposed (PROME's) |

**12/13 bottom line:** **12/13 (Sunday readiness drain):** nothing in thirteen items moves a level, gate or score. The 12/11 NFIP cliff passed (carried to 3/19, INFERRED). The St. Johns is falling but the Sun–Tue rain is forecast to stall it, with Astor back in major flood by Tuesday; no homes or apartment line is forecast to be reached, so the open event lengthens, not grows. Small items: insurance easing (Citizens' 2027 risk-transfer placeholder $110M, −58%), county budgets tightening (Lee $130M). Forward (unscored): Popular Q4 clean ~85%; MSI re-fire confirmed by 2/28/2027 ~10%; a new flood event row by 12/31 ~15%. ⛔ No loss, bank or price conclusion. Prior line → § AY0.

**next line:** **Next (dates → `CALENDAR.md`; boot.py lists every open row by urgency):** **Mon 12/14** NWPS river forecasts after the rain (PROME D:L1609) · **12/16** FL Realtors Nov + CORAL-01 + row D · **12/17** MSI #19 · **12/31** SIRS · **1/1** Citizens flood mandate · **first January session** FLOOD RE-SIZE 2. Full line → § AY0.

## BA. 2026-12-17 (Thu, from 12:5x ET) — coral-1217: PROME prome-8fb due-row wake on D:L1177 (FL Realtors November) and D:L1404 (go-deeper piece 3); inbox 1 top-level + 5 WALTER — evidence

### BA1. Florida Realtors November 2026 (four PDFs, HTTP 200, stamped 12:26–12:28 ET 12/16, read 12:53 ET 12/17, PRIMARY)
| | Condo/TH | YoY | SF | YoY |
|---|---|---|---|---|
| Months supply | 8.2 (Oct 8.0; Nov-25 9.4) | −12.8% | 4.6 (4.6; 4.9) | −6.1% |
| Active listings | 63,400 | −7.7% | 98,714 | −5.5% |
| Closed / cash / financed | 5,818 / 3,134 (53.9%) / 2,684 | −4.6% / +1.5% / −10.9% | 15,773 / 4,901 (31.1%) / 10,872 | −10.8% / +2.5% / −15.7% |
| New pendings / new listings | 6,238 / 11,498 | −13.6% / −6.3% | 17,326 / 23,455 | −11.7% / −4.0% |
| Median / average | $295,000 / $459,243 | −1.4% / +3.3% | $416,185 / $651,843 | +1.5% / +11.4% |
| % of original list / days to contract | 93.3% (92.7%) / 64 (69) | | 95.5% (95.0%) / 46 (53) | |
| REO / short sales | 39 (50) / 18 (14) | | 177 (157) / 89 (45) | |

**Reading guide (WQ-704; not a rule):** November 24.7 vs the year-ago 23.4 (single-month line 21.9) = no break. Second clause fails too: condo cash beat condo financed by 12.4 points, SF by 18.2. Oct+Nov 24.4 vs 23.2; Oct–Dec ≤22.2 needs December about 18.1 to 18.5. Both types: financed falls faster than cash, SF more, consistent with a common mortgage-rate effect; cause not isolated. Checks: year-ago cells equal the series; months supply reproduces (8.19, 4.61); 12/16 secondary totals matched. Counter-signal: condo pendings −13.6% vs SF −11.7%, reversing October. Series: `research/2026-11-17_WQ704_financed-series.tsv`. Packet to MARCO 151826f94b.

### BA2. Property-tax cut, Brevard, Seminole, Volusia → `research/2026-12-17_property-tax-squeeze-and-condo-insurance.md` §§ 1–2; KB ML-CORAL-252, -253
### BA3. Condo building insurance → same file § 3; KB ML-CORAL-251. Criterion 4 (scored NOT MET 11/16) has new evidence for 2/16/2027: half would take 1.5 to 2.0, full to 2.5; both hold 🟠 and must name the criteria (WQ-691 A). Not graded here.
### BA4. Site refusals 12/17, none retried: citizenportal.ai 403 (12:55:04), brevardfl.gov budget PDF 403 (12:55:50), oviedocommunitynews.org 429 (12:56:44), floridatrib.org 429 (12:58:25; same article read at WUWF).

### BA0. Rotated from STATUS 2026-12-17, verbatim
**header:** **Last Updated:** 2026-12-16 11:4x ET (Wed, **coral-1216**: PROME prome-20e due-row wake, D:L1047 + D:L1177). MSI #19 1-of-5; CORAL-01 FALSE; FL Realtors November not posted yet. Nothing moved. Prior header → STATUS_DETAIL § AZ0.

**condo median:** | Condo/TH median (**mix**) | **$290K, −3.3% YoY (Oct)**; sales **6,862, −5.0%**; mix toward cheap stock. Full row → § AS0 | 🟡 |

**condo velocity:** | Condo realization / velocity | orig-list **93.3% vs 92.3%**; contract **64d vs 76d** (Oct) — both FIRMER, 3rd straight month | 🟡 |

**SF median:** | SF median (**mix**) | **$420K, +2.2% YoY (Oct)**; 4.6 mo (5.1); sales **−10.1%**; new pendings **−15.7%** (3rd negative month); short sales 95 vs 48 | 🟡 |

**condo inventory:** | Condo inventory (statewide) | **8.0 mo (Oct; 9.3 a year ago)**; active listings 61,983, −8.8% — ⚠️ trailing-12 sales denominator | 🟡 |

**GSE:** | GSE warrantability | **PRIMARY.** Full Review since 8/3; binding FL constraint = pass/fail inspection + **>$50K/unit master deductible**; HOA in bankruptcy/receivership ⇒ **ineligible** (B4-2.1-03). **Oct: CORAL-02 FALSE, no financed-unit shortfall (ratio 23.3 per 100 = 2025; § AH2).** Full row → § AS0 | 🟠 |

**condo-assoc insurance:** | Citizens commercial / condo-assoc | Commercial **+10.4% capped** eff 7/1/26 (a RATE); private MF insurance cost eased (Trepp: −6.2% median 2025); **condo master-policy layer still unmeasured** (§ R8). Full row → § AS0 | 🟠 amplifier |

**flooding:** | Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN. **Re-size 1 (12/10): homes damaged ESTIMATE ~6,400 (3,300–10,700); damage ~$0.4B ($0.13–1.1B), one figure with AEOLUS.** **Second rise, NWPS 15:15–15:30Z 12/16 (provisional):** Sanford 8.69 (fc 8.9 Sat; line 9.5; event crest 9.24) · Astor 4.35 (fc 4.4; line 4.5) · Cocoa 16.88 (fc 17.0; line 17.2) ⇒ longer event, same estimate. New rivers minor or moderate (St. Marys at Macclenny fc 15.8, access to homes cut at 15.0; Peace at Arcadia fc 12.4 vs 13.0 homes): **no new event row** (KB ML-CORAL-245). Evidence § AZ2 | 🟡 |

**SF pillar:** | **Single-family (2)** | See the SF rows in the dashboard above (Oct). Full row → § AS0 | 🟡 |

**migration:** | **Migration (7)** | Net domestic **+22,517** (2025, −93% from 2022 peak); intl **+178,674, −37.0% same-vintage** (V2025). School enrollment → VX-CORAL-ENRL-01, ⛔ a CONFOUNDED proxy, not domestic out-migration. Full row → § AS0 | 🔴 |

**state fiscal:** | **State fiscal (9)** | **Amendment 3 certified Tue 11/17, ~62.0% yes, as reported (MARCO 12/08, two named secondaries, B3; state hosts are a stop)**; unofficial 61.98%. Local revenue (REC 7/10): **−$4.93B FY27-28 · −$11.83B recurring**; counties 65%. County figures in press (to 12/03, estimates): Broward ~$195M cuts planned, Miami-Dade ~$386M loss, Orange to $275M, Hillsborough to $300M, Palm Beach $35M cut. **Governor dropped the special session (Spectrum 13, 12/03)**; Legislature 3/2/2027. No rating action found. **11/03, press (KB ML-CORAL-235):** Donalds (R) governor from 1/5/2027, ~50.1%; reserve-fund Amendment 1 FAILED (40.9% yes, state page 11/06; press split 59.3% vs ~40%, unresolved). Full row → § AW0, evidence § AU5 | 🟠 |

**owed row D:** | D | **Warrantability spread = DOCKET L227 leg (a)**, FINANCED closed sales in units: ✅ Oct condo 3,266 (−8.34%) vs SF 13,502 (−12.43%) ⇒ **CORAL-02 FALSE**; ratio 23.3 per 100. ⚠️ Rate-confounded from Nov. Full row → § AW0 | **FL Realtors Nov: scheduled Wed 12/16, NOT POSTED at 11:41 ET; next check after ~14:15 ET today if woken, else Thu 12/17**; totals out early, no cash split (§ AZ4) | CORAL-02 ✅ FALSE; L227 CLOSE proposed (PROME's) |

**owed row AC:** | AC | **Amendment 3 + floods** (done items → § AW3): **owed: IH for Lake; first PA dollars; Citizens 2027 rate recommendation (next board 3/31/2027); NFIP load after 11/16; county borrowing (Volusia repair-fee waiver 12/01, press); OIR order 2026-109 (scanned, unread); Citizens PR-M flood count; MIAMI REALTORS Nov; Space Coast MLS Nov.** | Lake watch to **12/22** · **12/31** SIRS · **3/2/2027** session · **3/31/2027** Citizens board | OPEN |

**bottom line:** **12/16 (due-row wake):** the seller gauge fell to one of five metros above 6.00, the narrowest yet; Cape Coral's highest first print in the window was 5.84, so CORAL-01 is FALSE. The fall is national and larger elsewhere: not Florida firming. Does the agency financing channel do what the credit channel did not? **Still open**: November's report is not posted; statewide totals quoted early (condo 5,818, −4.6%; SF 15,773, −10.8%; secondary) have no cash split but make a break unlikely. The St. Johns is rising again, forecast under its early-December crest and every homes line. Forward (unscored): November condo financed per 100 SF above 22.2 ~97%; the Oct–Dec ratio at or below 22.2 ~5%; MSI re-fire confirmed by 2/28/2027 ~7% (was ~10%); Popular Q4 clean ~85%; a new flood event row by 12/31 ~15%. ⛔ No loss, bank or price conclusion. Prior line → § AZ0.

**change line:** **What would change the read:** a named flood-hit association with an assessment, or any past-due in USCB's or Avidia's association books (Q4, late Jan) · Citizens' 2027 rate recommendation above zero, or a PR-M forced-flood count · household aid for Lake; first PA or IHP dollars after inspections; county borrowing · BKU's $21.3M at 90+, non-accrual or charged off (12/31 Call Report) · FL Realtors Nov–Dec condo financed per 100 SF ≤ 22.2 (rate-confounded) · MSI back to 4-of-5 within two readings, or Cape Coral >6.00 with the other four held · a county or rating action citing Amendment 3. Full line → § AW0.

**next line:** **Next (dates → `CALENDAR.md`; boot.py lists every open row by urgency):** **12/17** FL Realtors Nov re-check + D:L1404 piece 3 · **12/23** MSI #20 · **12/31** SIRS, CORAL-03 and -04 · **1/1** Citizens flood mandate · **first January session** FLOOD RE-SIZE 2 · **1/14** FL Realtors Dec. Full line → § AZ0.

## BG. 2026-12-25 (Fri), WALTER card SIG-W-20261225-002: rivers move east (written 2026-12-25 11:37 ET)

### BG1 — Gauges read at source by CORAL (NWPS API, 11:35 to 11:36 ET 12/25; supersedes BF1 forecasts)

| Gauge (county) | Observed | Forecast crest (issued) | NWS stages and homes |
|---|---|---|---|
| **PINF1 Withlacoochee near Pinetta (Madison, Hamilton)** | 61.29 at 10:30 | **83.6 Tue 12/29 13:00, still 83.6 at the forecast's end 12/30 07:00 (08:16)** | major 83 (significant impacts to structures); homes 81; multiple structures 80; record 87.84 (2009), 83.80 (2013) |
| MALF1 Chipola at Marianna (Jackson) | 17.68 at 11:00 | 23.9 Sun 12/27 13:00 (10:12) | major 26 (numerous homes); Angela Drive homes surrounded 23; record 27 (1975); 24 in 1994 |
| ALTF1 Chipola near Altha (Calhoun) | 20.44 at 10:00 | 28.6 Tue 12/29 13:00 (10:12); was 26.0 | major 30; houses and mobile homes from 23 |
| CONF1 Ochlockonee near Concord (Leon, Gadsden) | 38.85 at 10:45 | 42.2 Sun 01:00 (08:16); was 43.9 | major 44 |
| HVNF1 near Havana · BLXF1 near Bloxham | 24.43 · 20.32 | 31.2 Sun 19:00 · 22.3 Mon 13:00; were 32.3 · 23.7 | major 35 · 27 |
| BRUF1 Choctawhatchee near Bruce · CARF1 Caryville | 12.96 · 15.65 | 19 Sun 13:00 · 16.2 Sat 07:00; were 19.7 · 17.9 | major 20 (homes from 19) · 20 (structures 18) |
| CRVF1 Shoal near Crestview | 12.70 at 10:15; peak 12.89 at 06:00 | falling | homes begin 13; major 15 |
| MHDF1 Shoal near Mossy Head | none since 11:30 12/23 | 21.93 for Thu 12/24 (issued 14:06 12/24) | major 20: crest UNKNOWN |
| MACF1 St. Marys near Macclenny (Baker) | 14.19 | 15.1 Sun 01:00 | major 19 |

- **All 841 gauges in the Florida box:** observed major only on the St. Johns (Astor, DeLand, above Lake Harney, Sanford), already in FL-FLOOD-2026-11. Upstream of Pinetta, Georgia gauges at Quitman and above Valdosta are also forecast major, which supports the Pinetta forecast.
- **No event row:** Pinetta is a forecast, not an observation (FLOOD_EVENTS.md § 1b). OpenFEMA newest Florida declaration is still DR-4957 (11/26). Losses, home counts and evacuation orders NOT searched 12/25. Flood cover for Madison and Hamilton not pulled.
- **Registered lines, answer to WALTER: neither.** Major stage already opens an event row, and CORAL reads both on 12/28 and 12/30. A Pinetta line at 83 would match its present forecast at every run and say nothing new. Limit: `flood_alerts.py` matches registered lines only, so an observed major stage at an unregistered gauge between those reads is seen only if someone reads the NWS warnings.

### BG0 — Rotated from STATUS.md, verbatim

**Last Updated:** 2026-12-24 16:58 ET (Thu, desk session, Will's news catch-up). Ochlockonee near Concord raised to 43.9 ft, 0.1 under major; Moody's affirmed Jacksonville (corrects "no rating action found"). No colour, gate or score moved. Prior header → § BF0.

| Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN, last sized 12/10 (**~6,400 homes (3,300–10,700), ~$0.4B ($0.13–1.1B)**, one figure with AEOLUS); St. Johns easing, no line near (12/24). **Panhandle WATCH, no event row (NWPS 16:54 ET 12/24): no gauge observes major. Ochlockonee near Concord raised to fc 43.9 Sun (major and homes 44; was 41.4)**, Havana 32.3 Sun, Bloxham 23.7 Mon (homes from 23). Shoal near Mossy Head: NWS MAJOR ~21.8 this afternoon (major 20), gauge silent since 11:30 12/23, crest UNKNOWN; at Crestview 9.96, fc 13.0 Fri (homes begin). Choctawhatchee near Bruce fc 19.7 Sat (major 20.0), Caryville 17.9 Fri; Chipola near Altha 26.0 Tue, still rising. No declaration, no home count; one vehicle rescue (Okaloosa). Flood cover on homes: Okaloosa 10.1%, Walton 15.8%, Washington 0.9% (FEMA 11/18). Evidence § BF1 | 🟡 |

**12/24 (Will's news catch-up, evening):** the flood worry has spread east: the Ochlockonee near Concord (Leon and Gadsden) is now forecast at 43.9 ft Sunday, a tenth under the level where homes along County Road 12 flood. Mossy Head's crest is still unread. **It does not reach insurers, banks or bonds on anything found:** rural river homes, little flood cover, no declaration, no damage count; Wednesday's flash flood damage around Fort Walton Beach is still UNKNOWN. Forward (unscored): Mossy Head confirmed at or above 20 ft once a crest is published ~80%; Bruce observed at or above 20.0 by Mon 12/28 ~50%; Concord at 44 ~45% (was ~5%); a declaration naming a Panhandle county for this storm by 1/31/2027 ~20% (unchanged).

## BF. 2026-12-24 (Thu, 16:54 ET on) — CORAL desk session: Will's Florida news catch-up — evidence

### BF1. [LEVELS SUPERSEDED 12/25 11:36 ET → § BG1] Panhandle rivers (NWPS gauge metadata and `stageflow`, 16:54 ET; NWS Tallahassee warnings 16:18 ET; provisional). Supersedes § BE1's levels for the Ochlockonee; the rest unchanged

| Gauge | Observed | Forecast max | NWS major | Change from § BE1 |
|---|---|---|---|---|
| Ochlockonee nr Concord | 35.30 (15:45) | **43.9 Sun 12/27 01:00** (issued 16:13) | 44, homes flood along CR 12 | was 41.4 |
| Ochlockonee nr Havana | 22.73 | 32.3 Sun 13:00 | 35; structures approached at 33 | was 30.5 |
| Ochlockonee nr Bloxham | 18.56 | 23.7 Mon 13:00 | 27; unelevated homes from 23 | was 21.6, now crests inside the forecast |
| Shoal nr Mossy Head | none since 12.63, 11:30 12/23 (USGS 02368500 also returns no data) | 21.93 Thu 13:00 | 20 | same, crest UNKNOWN |
| Shoal nr Crestview | 9.96 | 13.0 Fri 19:00 | 15; homes begin 13 | same |
| Choctawhatchee nr Bruce | 10.79 | 19.7 Sat 19:00 | 20.0 | same |
| Choctawhatchee at Caryville | 14.47 | 17.9 Fri 19:00 | 20 | same |
| Chipola nr Altha | 19.85 | 26.0 Tue 07:00, end of forecast | 30; homes from 23 | same |
| Apalachicola nr Blountstown | 16.06 | 21.5 Mon | 26 | not in § BE1's text |

No gauge of 185 in the box observes major ⇒ no event row (FLOOD_EVENTS § 1b). NWS says Concord "approaches the flood of record"; NWPS lists 45.71 (2008) as the record and 44.71 (2009), 43.1 (2013) after it. OpenFEMA 16:54 ET: newest Florida declaration still DR-4957 (11/26). Rescue: two people from a vehicle, Lake Ella Road, Dorcas, Okaloosa, ~20:00 Wed (WJHG 12/24); no home damage reported. Three searches: no evacuation order, shelter or home count found (weak evidence).

### BF2. Local government money

- **CORRECTION to CORAL's "no rating action found" (12/17, 12/23):** Moody's affirmed Jacksonville's Aa2 (special revenue and Better Jacksonville bonds), reported 12/04 (The Florida Press, page read; Florida Politics original returned 402; Moody's release NOT read, action date and outlook NOT stated; one search found no second page). Downgrade trigger named: cash and fund balance falling out of line with Aa medians. Still no downgrade or outlook cut found.
- Fitch: comment only; will look harder at the governments under most pressure and wants more cash held. Sarasota and Manatee keep its top rating; Sarasota met Moody's in November, no outcome reported (Suncoast Searchlight 12/04). Fitch and S&P (June, September) warn of weaker credit quality (Florida TaxWatch 12/03).
- **Fees:** special assessments or fees came up in 139 of 897 meetings of 103 local governments since 11/03; 24 municipalities adopted intent resolutions, 7 refused or pulled them; the resolution must pass before 1/01 (News Service of Florida 12/21). Titusville voted no; Cocoa Beach 5-0 yes; Pinellas and Hillsborough pulled back. An assessment is not a property-value tax, so the homestead exemption does not shield an owner: condo owners included (CORAL inference).
- **Jobs (Newsweek 12/24, read):** Hernando preliminary budget cuts **over 50** posts; the −29 CORAL carried is its library (14) and parks (15) subset. Clearwater 134 weighed; Oviedo ~71 of ~320; Manatee 134 and Sarasota ~250 vacancies frozen; Osceola ~$92M of projects postponed.
- Limits on new fees: DeSantis says leaders agree; Senate and House leaders put it in the March session (Orlando Sentinel 12/08).

### BF3. Read and not moving anything

- South Florida mass-layoff notices 2026: 7,573 workers, Spirit 4,118 of them (South Florida Business Journal via CiberCuba 12/19); the article's own Spirit site figures sum lower (3,261). No prior-year regional figure.
- Bank deals: OptimumBank to buy Florida Bancshares (First National Bank of Pasco), $13.5M cash plus 1,423,445 shares, 12/17; Atlanticus to buy Axiom Bancshares, Orlando, at book, $87.2M at 9/30 (search summary). No credit content.
- Homeowner cover shrinking to actual cash value: attorneys' view, no count (FOX 13 12/23).
- Reserve rule 61B-22.005 amended effective 10/04/2026, funding to match the latest SIRS: a vendor's account (FPAT 10/08). The one legal copy read is an older text (history ends 2002) ⇒ NOT CONFIRMED.
- Condo buildings: one search for a December evacuation, receivership or bankruptcy returned only 2021–22 items: search-poor, not a clean negative.

### BF0. Rotated from STATUS 2026-12-24 evening, verbatim

**header:** **Last Updated:** 2026-12-24 14:28 ET (Thu, desk session, WALTER drain). Mossy Head raised to major with a silent gauge; Crestview homes in the forecast; no event row, no new line. No colour, gate or score moved. Prior header → § BE0.

**flooding row:** | Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN, last sized 12/10 (**~6,400 homes (3,300–10,700), ~$0.4B ($0.13–1.1B)**, one figure with AEOLUS); St. Johns easing, no line near (12/24). **Panhandle WATCH, no event row (NWPS 14:27 ET 12/24; NWS 14:15): Shoal near Mossy Head raised to MAJOR, crest ~21.8 ft this afternoon (major 20; nearly all Plantation Lane homes flood at 22), but its gauge has been silent since 11:30 12/23, so no major stage is OBSERVED.** Shoal at Crestview fc 13.0 Fri (homes begin); Choctawhatchee near Bruce fc 19.7 Sat (major 20.0; some homes from 16–17), Caryville 17.9 Fri; Ochlockonee near Concord fc 41.4 Sun (homes 44); Chipola near Altha 26.0 Tue, still rising at forecast end. No declaration, no home count. Flood cover on homes: Okaloosa 10.1%, Walton 15.8%, Washington 0.9% (FEMA 11/18). Evidence § BE1 | 🟡 |

**state fiscal row:** | **State fiscal (9)** | **Amendment 3 certified 11/17, ~62% yes, as reported (secondaries; state hosts a stop).** Local revenue (REC 7/10): **−$4.93B FY27-28 · −$11.83B recurring**. County commissions, first year: Brevard **−$67.6M** · Seminole **−$75.1M** · Volusia **−$91.4M**, about double when recurring. **Vote rule (s.200.065(5)(a), PRIMARY): a rate reset to last year's dollars needs a simple majority; growth above needs two-thirds or more (INFERRED for this exemption)** ⇒ tax shift to non-homestead condos (~$270–320 a year) as likely as cuts. Draft bills carry no fee ban; Legislature 3/2/2027. **Local cuts in many places, some done, some only proposed, some before the vote (Newsweek 12/18; reworded 12/24, § BD4):** done: Miami Shores 155 → 148, Wakulla −24 by attrition, Sumter closing 2 libraries; proposed: Osceola 100–150 posts, Hernando −29, Palm Beach County rate +5.9%; Palm Coast buyouts offered. **Storm plus tax cut: Santa Rosa, Volusia, Seminole most exposed, yet dry Marion is thinner (loss 254% of its cushion): the tax cut is the driver, § BD2.** No rating action found (12/17). Donalds (R) governor from 1/5/2027. Evidence § BA2; prior row → § BA0 | 🟠 |

**bottom line:** **12/24 (Panhandle floods, afternoon):** the worst spot is now the Shoal River near Mossy Head (Walton): NWS forecasts major flooding there this afternoon, and nobody can read the gauge. Homes near Crestview join the forecast for Friday evening; crests run to Tuesday 12/29 or later. **It does not reach insurers, banks or bonds on anything found:** rural river homes, little flood cover, no declaration, no damage count; what Wednesday's flash flood did around Fort Walton Beach is still UNKNOWN. Forward (unscored): Mossy Head confirmed at or above 20 ft once a gauge record or NWS/USGS crest is published ~80%; Bruce observed at or above 20.0 by Mon 12/28 ~50%; Concord at 44 ~5% (was ~3%); a declaration naming a Panhandle county for this storm by 1/31/2027 ~20% (unchanged).

## BE. 2026-12-24 (Thu, 14:26 ET on) — CORAL desk session with Will: boot, WALTER 007, 008, 011, 012 — evidence

### BE1. [OCHLOCKONEE LEVELS SUPERSEDED 16:54 ET → § BF1] Panhandle rivers, afternoon re-read (NWPS gauge metadata and `stageflow`, 14:27 ET; NWS warnings on api.weather.gov; provisional). Supersedes § BD1's levels; § BD1's impact lines stand
| Gauge | Observed (ET 12/24) | Forecast crest | Issued | NWS major | Change since 08:39 |
|---|---|---|---|---:|---|
| **Shoal near Mossy Head (MHDF1; Walton)** | **none since 12.63 at 11:30 12/23** | **21.93, 13:00 today** (NWPS); 21.8 "this afternoon" (NWS warning 14:15 ET, "changed from Moderate to Major") | 14:06 12/24 | **20** | 18.91 → 21.93. At 20 numerous Plantation Lane residences flood; at 22 nearly all. History: 25.65 (Sept 2020), 24.73 (1989) |
| **Shoal near Crestview (CRVF1; Okaloosa)** | 9.23, 13:15 | **13.0, 19:00 Fri 12/25** | 13:49 | 15 | 11.8 → 13.0. 12 south-bank homes isolated; 13 homes begin; 14 Trevor Court area; 15 water in Trevor Court |
| Choctawhatchee near Bruce (BRUF1) | 10.67, 13:45 | 19.7, 19:00 Sat 12/26 | 08:41 | 20.0 | 19.8 → 19.7 |
| Choctawhatchee at Caryville (CARF1) | 13.79, 13:00 | 17.9, 19:00 Fri | 08:41 | 20 | 17.0 → 17.9; 18 several structures |
| Ochlockonee near Concord (CONF1) | 34.92, 13:45 | 41.4, 13:00 Sun 12/27 | 10:50 | 44 | 40.7 → 41.4 |
| Ochlockonee near Havana (HVNF1) | 22.46, 13:15 | 30.5, 13:00 Mon 12/28 | 10:50 | 35 | new; 31 residences miles downstream near US-90; 33 water approaches structures |
| Ochlockonee near Bloxham (BLXF1) | 18.22, 13:15 | 21.6 at 07:00 Tue 12/29 = END of the forecast | 10:50 | 27 | new; 24 trailers begin |
| Chipola near Altha (ALTF1) | 19.7, 13:00 | 26.0 at 07:00 Tue 12/29 = END of the forecast | 10:12 | 30 | 25.8 → 26.0 |
| Blackwater near Baker (BAKF1) | 16.0, 13:00 | crested 16.06, 10:45 today | 07:53 | 24 | crest in |
| Apalachicola near Blountstown / Woodruff | 15.49 / 58.13 | 21.5 Mon / 64.0 Sun | 10:12 | 26 / 74 | minor |

**Rule check (FLOOD_EVENTS.md § 1):** (a) OpenFEMA newest Florida declaration still DR-4957 (11/26; query 14:27 ET). (b) No gauge in the Panhandle box (185 listed) OBSERVES major at 14:27 ET. Mossy Head is FORECAST major on a silent gauge: a forecast is not an observation, so **no event row**, and the silence is not evidence it stayed below 20. If NWS or USGS later publishes a crest at or above 20.0 for it, that is the observation and the row FL-FLOOD-2026-12 opens. (c) NFIP file not re-read this session.
**WALTER -011's ask, answered:** Crestview, Havana and Bloxham need NO registered line; § 1(b) already opens a row at each one's NWS major stage (15, 35, 27). They are recorded here, not in FL-FLOOD-2026-11, which is a different storm in different counties.
**Two crests are not capped yet:** Altha and Bloxham are still rising where the forecast ends (Tue 12/29), so the 12/28 read cannot close them.
**Not established:** any count of flooded homes; why the gauge is silent; the actual Mossy Head crest.

### BE0. Rotated from STATUS 2026-12-24 afternoon, verbatim
**header:** **Last Updated:** 2026-12-24 08:43 ET (Thu, PROME follow-up on the Panhandle floods). Bruce and Ochlockonee crests added, no event row, no new line; storm-plus-tax-cut list built. No colour, gate or score moved. Prior header → § BD0.

**coastal row:** | Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN, last sized 12/10 (**~6,400 homes (3,300–10,700), ~$0.4B ($0.13–1.1B)**, one figure with AEOLUS); St. Johns easing, no line near (12/24). **Panhandle WATCH, no event row (NWPS 08:39 ET 12/24): Choctawhatchee near Bruce fc 19.8 ft Sat 12/26 to Mon; 20.0 observed = NWS major = opens a row (existing rule); some homes flood from 16–17 ft.** Ochlockonee near Concord fc 40.7 Sun–Mon (road closes 38.5, homes 44). Blackwater at Baker 15.93, fc 16.0. No declaration, no home count. Flood cover on homes: Okaloosa 10.1%, Walton 15.8%, Washington 0.9% (FEMA 11/18). Evidence § BD1 | 🟡 |

**bottom line:** **12/24 (Panhandle floods):** the rivers now carry the storm; crests run Friday to Monday. A few homes near Bruce flood on the forecast as it stands; whether the river reaches 20.0 ft decides only whether CORAL opens an event row. **It does not reach insurers, banks or bonds on anything found:** rural river homes, little flood cover, no declaration, no damage count; what Wednesday's flash flood did around Fort Walton Beach is still UNKNOWN. Forward (unscored, to Mon 12/28): Bruce observed at or above 20.0 ft ~50%; Concord at 44 ~3%; a declaration naming a Panhandle county for this storm by 1/31/2027 ~20% (unchanged).

## BD. 2026-12-24 (Thu, from 08:38 ET) — coral-floods-a29: PROME prome-a29 follow-up on WALTER SIG-W-20261224-003; inbox 1 top-level + 12 WALTER — evidence

### BD1. [LEVELS SUPERSEDED 12/24 14:27 ET → § BE1] Panhandle rivers (NWPS per-gauge `stageflow` and flood metadata, read 08:39 ET 12/24; NWS Tallahassee and Mobile warnings and the Tallahassee forecast discussion of 05:50 ET; all provisional)
Times ET. "Issued" is the forecast's own issue time.
| Gauge | Observed | Forecast crest | Issued | NWS major | What the NWS impact table says |
|---|---|---|---|---:|---|
| **Choctawhatchee near Bruce (BRUF1; Walton, Washington)** | 10.38, 07:45 12/24 | **19.8, from 19:00 Sat 12/26, flat into Mon 12/28; 19.4 at 19:00 Mon** | 20:29 12/23 | **20.0** | 16 to 17: homes not elevated begin to flood · 18: more, plus "a few residences" · **19: several on BH Reddick Road, access severely restricted** · 20: multiple there, and Choctaw Road (Washington) begins · 21 to 22: spreads |
| **Ochlockonee near Concord (CONF1; Gadsden, Leon)** | 34.0, 07:45 12/24 | 36.9 early Fri 12/25, dip to 36.1, then **40.7 from 13:00 Sun 12/27 to early Mon** | 21:37 12/23 | 44.0 | 36: access to homes on the Leon side restricted · 38.5: County Highway 12 may close · **44: homes flood** |
| Choctawhatchee at Caryville | 12.41, 08:00 | 17.0, 01:00 Fri, holding to Sun | 20:29 12/23 | 20 | 17: water reaches CR-179; 18: several structures |
| Chipola near Altha | 19.34, 08:00 | 25.8, 07:00 Fri; second rise to 25.3 by Mon | 20:33 12/23 | 30 | 23: houses and mobile homes begin. Record 33.55 (1926); 26.61 in Sept 2020, so not near a record |
| Blackwater near Baker | **15.93, 08:00** | **16.0, 13:00 today (was 16.5)** | 07:53 12/24 | 24 | 16.0: some residential flooding. Came in lower and later than the 12/23 forecast |
| Shoal near Mossy Head | **no reading since 12.63 at 11:30 12/23 on NWPS** (NWS cites 14.2 at 14:15) | 18.91, 06:00 today | 19:23 12/23 | 20 | 18: Plantation Lane homes cut off, Dallas Drive residences flooded. **Outcome UNKNOWN: gauge not reporting** |
| Shoal near Crestview | 8.75, 07:15 | 11.8, 19:00 Fri (was 10.3) | 07:53 12/24 | 15 | 10.0 trailers and one home; 11.0 threatens Trevor Court (§ BB2) |
| Apalachicola near Blountstown | 14.13, 08:15 | 21.4, Mon | 20:33 12/23 | 26 | boat ramp at 20 |

St. Johns: Sanford 8.12 (07:30; fc 7.8 by 12/30), Astor 3.99 (fc max 4.2 Fri), Cocoa 16.49 (fc 16.2). None near a registered line.
**Card reading corrected:** WALTER -003 calls 20.0 ft at Bruce "the level that floods homes". The table starts home flooding at 16 to 17 ft, so the 19.8 forecast already floods some homes. 20.0 is the NWS major stage.
**Does Bruce need a registered line at 20.0? NO.** FLOOD_EVENTS.md § 1(b) already opens an event row when any Florida NWS gauge OBSERVES major stage; at Bruce that is 20.0. A second line at the same level adds nothing. NWPS keeps the observed series, so the 12/28 session can read the peak after the fact.
**Which side of 20.0 (CORAL's inference, n=5 paired crests from the two gauges' own NWS lists, Caryville to Bruce):** 2020 15.91 to 19.85 · 1975 18.4 to 21.48 · 1998 19.63 to 22.61 · 1990 21.16 to 22.88 · 1994 23.85 to 26.76. Interpolating at the 17.0 forecast gives about 20.6. Against: 2020 was Hurricane Sally, with heavy rain on the lower river; NWS forecasters know this history; no more than 0.1 to 0.75 inch is forecast today, then dry, then under 0.25 inch Sunday. ⇒ about even odds of an observed 20.0.
**Rule check:** no Panhandle gauge at major; OpenFEMA newest Florida declaration still DR-4957 (11/26); NFIP file still 11/16, 1,157 claims; Governor's executive-order page (read 08:4x ET) lists nothing newer than 12/21 and no order for this storm (EO 26-260 of 12/04 extends the Isaias emergency). ⇒ **no event row.** Not proof that no county has declared. Two searches found no count of damaged homes.
**Weather:** 6 to 12 inches fell across the Panhandle, SE Alabama and SW Georgia (NWS). Lower to middle 20s F forecast Christmas night into Saturday, a hard freeze on flooded homes.

### BD2. Storm damage and Amendment 3 together: CORAL's list for Will (request SIG-W-20261223-024; WALTER first pass -027 and its reports A and B)
**Answer: no, on this measure the overlap places are not thinner than dry counties. The tax cut explains nearly all of the lasting gap; storms add a one-time cash bill.**
| Test: first-year loss (REC 7/10) as share of unassigned general fund, 9/30/2025 audits | Share |
|---|---:|
| **Dry: Marion** ($78.3M against $30.8M, 8.2% of general fund spending) | **254%** |
| **Dry: Alachua** ($50.7M against $57.9M, 24.69% of revenue) | 88% |
| Seminole / Santa Rosa / Okaloosa / Brevard | 91% / 84% / 83% / 64% |
Marion and Alachua audits read by CORAL (flauditor.gov, PDF pp. 23 and 32; 16 and 25); Brevard's $105.76M confirmed at p. 22; the rest WALTER's. Two dry counties, picked by WALTER's helper for size, are not a sample. ⚠️ REC counts all county levies and dependent districts, the balance is the general fund only, so every share is overstated; "unassigned" is a classification choice (Marion's total general fund balance is $111.2M).

| Rank | Place | Storm bill to the government (date) | First-year / recurring loss, REC | Cushion | Steps taken | Unreimbursed |
|---:|---|---|---|---|---|---|
| 1 | **Santa Rosa** | Isaias debris over $100M (12/09, press) | $25.7M / $53.0M (own: $22M) | $30.4M audited; administrator says $25M | $9M cut, 23 vacant posts gone (Sept, before the vote) | $29.2M federal obligated 11/20 on a $39.0M project; not received at 12/09; since then UNKNOWN |
| 2 | **Volusia** | November floods: >1,700 homes and businesses, ~$40.5M estimate (11/30, private and preliminary); county's own bill UNKNOWN | $91.4M / $201.1M (own general fund: $59.3M) | **$63.9M total general fund reserves** (emergency reserve $27.2M) | sheriff hiring freeze | UNKNOWN; public-assistance obligations 0 |
| 3 | **Seminole** | 600 to 700 homes; early view tens of millions for roads and drainage plus $10M to $15M parks (12/11, press) | $75.1M / $172.3M (own general fund: ~$40M) | $82.3M (19.7%) | none decided | obligations 0 |
| 4 | **Palm Bay** | at least $16M (11/24, third-party summary) | $22.1M / $44.5M | $40.0M at 9/30/**2024** | vehicle and capital freeze | obligations 0 |
| 5 | **Okaloosa** | $5M to $7M debris paid (12/09); over $15M county property (10/14); this flood UNKNOWN | $19.1M / $33.7M (own: $15.4M) | $22.9M; 15.4% unrestricted against a 17% policy | hiring freeze ordered June, status unclear | none in the federal file |
| 6 | **Brevard** | $0.9M drawn so far; total UNKNOWN | $67.6M / $146.8M | $105.8M (27.8%) | none decided | obligations 0 |
| 7 | **Palm Coast** | emergency 11/20; no flooded home confirmed | $12.4M / $28.4M | $24.0M; proposed budget plans $13.8M | buyouts, 20% cut ordered | UNKNOWN |

**Changed from WALTER's order:** Volusia above Seminole (on the counties' own general fund figures its loss is 93% of ALL reserves; Seminole's is 49% of unassigned); Okaloosa added. **Lower concern:** Walton ($58.4M, 79%), Sanford ($39.6M; Ian marina gap ~$11.8M). **Thin, no cuts found, now in this flood:** Jackson ($2.8M against $3.8M), Holmes ($0 unassigned), Washington (mostly not cash). Order is CORAL's judgment, not a score. No default, rating cut or bank link found (WALTER's searches; none run by CORAL today).
**Settled today:** ✅ **Santa Rosa's half-cent sales tax was renewed** to 12/31/2031 (Florida Department of Revenue TIP 26A01-25, 11/20/2026, PRIMARY); about $14M to $16M a year that does not lapse on 12/31 (WEAR 9/09); infrastructure use only. ✅ **DR-4955 public assistance:** 5 projects, $146.1M, $109.6M federal; newest obligation 12/16 is a $41,207 fire-district roof, so no second Santa Rosa debris award (OpenFEMA refresh 12/17).

### BD3. State disaster fund and the Isaias aid deadline (SIG-W-20261223-023, -027)
- **Fund:** $163.1M at 9/1 was already on CORAL's path (KB ML-CORAL-142; NEXUS). The $6.5M was never carried here. Added: a further $240M transfer before the commission 9/11 (approved per CBS, via WALTER); the $1.5B deficit is the agency's worst case. State reserves ~$16.2B. Balance since 9/1 UNKNOWN. It stays on the path as slow help, not an insolvent state. WALTER read the 9/11 packet; CORAL did not re-read it.
- **✅ Deadline 1/09/2027 covers ALL EIGHT household-aid counties:** Bay, Escambia, Gulf, Holmes, Okaloosa, Santa Rosa, Walton, Washington (OpenFEMA `lastIAFilingDate`, refresh 12/22, PRIMARY). Santa Rosa's page still showed 12/26 on 12/23. It covers Isaias damage only.

### BD4. PROME/CATO wording point: accepted
"Cuts are statewide" is withdrawn as too strong. The Newsweek roundup shows cuts done in some places and only proposed or warned in others (§ BC1), and some predate the 11/03 vote, so it does not show statewide cuts caused by Amendment 3. "Palm Coast was not first" stands. The 85% forecast is withdrawn because its event (buyouts or layoffs, tied to Amendment 3) was never defined tightly enough to grade, not because it had plainly happened.

### BD0. Rotated from STATUS 2026-12-24, verbatim
**header:** **Last Updated:** 2026-12-23 13:04 ET (Wed, midday window, closed). Panhandle flood re-read; Amendment 3 cuts corrected: many places, not first in Palm Coast. MSI #20 1-of-5 (morning). No colour, gate or score moved. Prior header → § BC0.

**coastal row:** | Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN, last sized 12/10 (**~6,400 homes (3,300–10,700), ~$0.4B ($0.13–1.1B)**, one figure with AEOLUS). St. Johns easing (NWPS 14:15–14:30Z 12/23): Sanford 8.19 (line 9.5) · Astor 4.04 (4.5) · Cocoa 16.55 (17.2). **Panhandle flash flooding under way 12/23** (five 'considerable' warnings, to 6 in): **6–9 in near Fort Walton Beach; Blackwater at Baker fc 16.5 ft tonight (16.0 floods some homes)**, Shoal at Crestview 10.3 12/25 (10.0 trailers), Choctawhatchee fc moderate 12/27–28; no gauge at major there, no declaration ⇒ **no new event row yet**. Flood cover on homes: Okaloosa 10.1%, Walton 15.8%, Washington 0.9%, Jackson 0.5% (FEMA 11/18). Evidence § BB2 | 🟡 |

**bottom line:** **12/23 (due-row wake):** the weekly seller gauge failed to re-fire again (1 of 5), and nearly every US metro fell with it, so it says nothing specific about Florida. Two facts moved the wider picture, in opposite directions. Domestic migration into Florida more than doubled to +63,565; what collapsed is immigration (−88.9%), so "residents are leaving" is the wrong story for weak demand. And the property-tax cut is already cutting local jobs and services in many places (CORRECTED 12/23: Palm Coast was not the first), which is services and jobs, not a bank or bond loss. **The bank half is unchanged: a named address (Popular first), no loss seen.** Forward (unscored): MSI re-fire confirmed by 2/28/2027 ~4% (was ~7%); a declaration naming a Panhandle county for this storm by 1/31/2027 ~20%; the ~85% on another city cutting staff is WITHDRAWN, it had already happened; Popular Q4 clean ~85% (late Jan). ⛔ No loss, bank or price conclusion. Prior line → § BB0.

**next line:** **Next (dates → `CALENDAR.md`; boot.py lists every open row by urgency):** **12/30** MSI #21 · **12/31** SIRS, BKU Call Report, CORAL-03 and -04 · **1/1** Citizens flood mandate · **first January session** FLOOD RE-SIZE 2 (add the Panhandle check) · **1/14** FL Realtors Dec · **late Jan** Popular Q4 · **2/16** falsify grade. Full line → § BB0.

## BB. 2026-12-23 (Wed, from 10:35 ET) — coral-1223: PROME prome-ebe due-row wake on D:L1727 (GATE-CORAL-MSI-01 reading #20); inbox 7 top-level + 31 WALTER — evidence

### BB1. Parcl MSI reading #20 (session 200 at 15:36:37Z 12/23, browser-style client name; tile build 20261223T100906Z; bundles 20261223T101224Z)
Tile summary == bundle `all` daily last point dated **2026-12-22** for all five; `context_as_of` 12/22; `as_of_week` 12/14.
| Metro | #20 (12/22) | #19 as recorded (12/15) | 12/15 in this build | Listings | % cutting | Month (weekly series) | Year |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tampa | **6.64** | 6.71 | 6.73 | 24,104 | 49.7% | −7.9% | −1.2% |
| Lakeland | **5.91** | 5.92 | 5.94 | 7,614 | 45.6% | −8.1% | +2.0% |
| North Port | **5.76** | 5.84 | 5.85 | 11,763 | 42.8% | −7.4% | −6.7% |
| Punta Gorda | **5.73** | 5.89 | 5.90 | 4,425 | 43.2% | −4.9% | −2.8% |
| Cape Coral | **5.52** | 5.58 | 5.60 | 13,962 | 42.4% | −6.4% | −2.8% |

**Grade (WQ-241 letter, WQ-475 A basis, WQ-834 A (d)): 1-of-5 > 6.00 ⇒ re-fire reading FAILS, clock at zero; stand-down N/A (leg already 🟠); leg 🟠.** Lakeland 5.91 sits in the 5.90–6.00 buffer (makes a re-fire reading fail).
**Build rule (d):** the build graded is 20261223T101224Z, the first pulled that carries 12/22. Builds of 12/17–12/22 were not pulled; each build seen so far ends the day before it was made, so an earlier build carrying 12/22 is unlikely (INFERRED). Revisions against the #19 extract, 316 dates × 5: 0.00 to +0.03, never negative. #19 stands.
**National share (the row's ask):** month on month 890 of 927 metros down (**96.0%**), median **−11.2%** (12/16: 91.4%, −8.8%); week on week 87.8% down, median −4.5%; all 29 Florida metros down on the month, median −7.9%. Year on year 490 of 926 down (52.9%), median −1.2%. 256 of 927 metros are above 6.00. Percentages are Parcl's weekly fields, a different instrument from the graded daily value.
**Four tests.** Cause: not isolated. A national fall that nearly vanishes on the year fits a seasonal pull-back; rates (7.15% on 12/17, HOMER) and withdrawn listings also lower the index. Cape Coral, North Port and Punta Gorda have fallen since April–May, so December season is not their whole story. Funding: not applicable. Horizon: if season is the driver, the five should turn up by end-February 2027; still at or below 6.00 on 2/28 with the national year-on-year near zero would point to something local. Search limits: the free tile has no December 2025 daily values, so the daily series cannot test season itself.
Extract `sources/parcl/parcl_msi_daily_5metros_build20261223T101224Z.csv`.

### BB2. Panhandle flash flood and rivers (NWPS bounding box and api.weather.gov, one request each, ~15:36Z 12/23, provisional; WALTER SIG-W-20261223-002)
St. Johns: Sanford 8.19, DeLand 5.98, Astor 4.04, above Lake Harney 11.09 (all still major), Cocoa 16.55 (moderate); no forecast above a line. Panhandle forecasts: Shoal at Crestview 10.3 ft 12/25 (minor), Shoal at Mossy Head 15.48, Perdido 14.8, Blackwater 12.2, Big Coldwater 10.5, Apalachicola at Blountstown 17.8 (all minor); **Choctawhatchee at Caryville 16 (12/27) and near Bruce 17.7 (12/28), both moderate**. Flash flood warnings tagged CONSIDERABLE: Gadsden, Jackson, Washington, Walton, Okaloosa/Santa Rosa.
**Rule (FLOOD_EVENTS.md § 1):** no gauge outside the open event observes major, no registered line reached, OpenFEMA shows no new Florida declaration (newest DR-4957, 11/26), NFIP file still 11/16 ⇒ **no new row on 12/23**. It opens on a declaration, a major-stage observation, or 250 claims in a week.
**Exposure WALTER asked for (Okaloosa, Walton, Washington, Jackson):**
| County | Homes with flood cover (FEMA NFIP, 11/18) | In the high-risk zone | Citizens policies / insured value (8/31, wind and multi-peril, not flood) | Bank deposits 6/30, largest |
|---|---:|---:|---|---|
| Okaloosa | 7,966 of 79,303, **10.1%** | 93.1% | 1,285 / $496M | $5.25B, Pinnacle 14.1% |
| Walton | 8,454 of 53,389, **15.8%** | 56.2% | 1,360 / $621M | $3.09B, Regions 20.1% |
| Washington | 119 of 13,655, **0.9%** | 10.0% | not pulled | not pulled |
| Jackson | 99 of 18,696, **0.5%** | 13.5% | not pulled | not pulled |
| Also: Holmes 0.9% · Bay 14.0% · Santa Rosa 11.7% · Escambia 8.0% | | | | |
Read: inland losses would fall on households, not insurers. CORAL's seven watchlist banks have almost no branches in Okaloosa, Walton, Bay, Santa Rosa and Escambia (§ T4); deposits are not loans. Same coast as Isaias (landfall near Destin 10/9). **No named loan and no insured building found damaged; damage was not searched for beyond WALTER's one news search.** Private flood cover is not in the FEMA rate.

**Addendum 12:15 ET 12/23 (WALTER SIG-W-20261223-009; NWPS and api.weather.gov read 17:14Z, provisional):** Blackwater River near Baker (BAKF1, Okaloosa and Santa Rosa) raised from 12.2 ft minor to **16.5 ft moderate**, crest 06:00Z 12/24 (forecast issued 16:44Z; NWS Mobile warning 16:47Z agrees); observed 8.78 ft at 16:00Z. Impact lines: 16.0 "some residential flooding" downstream of the Highway 4 bridge; 14.5 Cotton Bridge Park; 24 = major. Not near a record: gauge high 25.68 ft (1998), 24.55 ft (2020-09-17). ⚠️ The NWPS list endpoint still showed 12.2 ft at 17:14Z; use the per-gauge `stageflow/forecast` and its issue time. Shoal at Crestview unchanged, 10.3 ft 12/25 (10.0 trailers and one home surrounded; 11.0 threatens Trevor Court and Rattlesnake Bluff). **Exposure answer:** both crests touch housing, no count published and none estimated; flood cover is on about 10.1% of Okaloosa and 11.7% of Santa Rosa homes (table above), so uninsured household loss is the likely form (INFERRED). No named building, association, loan or insurer exposure found in CORAL's records; none searched for beyond them. **Rule: no major stage in the Panhandle, newest Florida declaration still DR-4957 (11/26), so no event row.**

### BB3. Census Vintage 2026, Florida (www2.census.gov NST-EST2026-ALLDATA.csv, HTTP 200, 12/23; matches MARCO 12/21)
Net domestic 2021 to 2026: 254,632 · 310,579 · 183,014 · 56,916 · 29,444 · **63,565**. International: 48,167 · 296,166 · 366,257 · 356,808 · 179,586 · **19,914**. Total 2026 +78,530. 2026 against the 2022 domestic peak: −79.5%, same vintage. **MARCO's figure adopted; nothing to reconcile.** Limits: revised every vintage; no county read; the year ends July 2026, before Amendment 3.

### BB4. Palm Coast and Amendment 3 (flaglerlive.com/palm-coast-buyouts/, HTTP 200, read 12/23, PRESS)
Buyouts of $5,000 to $20,000 to 500+ staff; notice by 1/08, answers 1/15, last day 1/29; council workshop in February. The manager ordered a 20% cut and seeks $17M of an $88M general fund; REC puts the city's loss at $12.4M from 10/1/2027 and $21M the next year. **WALTER's card says the city "must cut $17M": that is the manager's target; the council had not discussed or approved the buyouts.** Theme ML-CORAL-142 named "the first county budget cut or rating action citing Amendment 3"; this is a city, not a county, so that marker is near, not met.

### BB5. Checks closed
OpenFEMA: DR-4957 areas refreshed 12/19, Lake County public and household aid none ⇒ the Lake watch (to 12/22) closes with no amendment. NFIP: newest file date 11/16; Florida losses on or after 11/13: 0 rows, so FLOOD RE-SIZE 2 is not brought forward. Corrections: five NAMED corrections receipted NO-OP (claims never carried here).

### BC1. CORRECTION 12:40 ET 12/23: Palm Coast was not the first Amendment 3 staff cut (Newsweek county roundup via Yahoo, published 12/18 17:35Z, HTTP 200, read whole, PRESS)
**Wrong line, withdrawn:** "first Florida city staff cuts: Palm Coast" (STATUS, NEXUS_BRIEF, KB ML-CORAL-259, packets to TERRY and PROME, 12/23 morning). No source said "first"; it was CORAL's inference from its own record. Forward odds withdrawn with it: "another city or county announcing layoffs or buyouts by 3/31/2027 ~85%" was already met when written.
**Done or approved:** Miami Shores 155 → 148 employees (also Florida Politics and Miami Times, likely one source) · Wakulla −24 full-time equivalents by attrition and restructuring, 6 posts permanent · Sumter: funding for 23 vacant posts removed, two libraries to close by 6/1/2027, veterans office by September · Lee: ~80 posts held, land programme paused six months, $30.6M and $6.7M projects dropped · Manatee: 134 posts frozen, library hours cut · Walton −$4M county, −$2.3M sheriff · St. Johns ~$100M capital on hold · Osceola ~$92M capital postponed, $7M tuition programme and $8M school-officer share ending · Lantana posts frozen or cut · Orange 10% cut in the FY26-27 budget (before the vote).
**Proposed or warned, not adopted:** Osceola 100–150 posts (vacancies and possible layoffs) · Hernando −29 posts, $7.2M · Oviedo ~71 posts over two years · Palm Beach County $113.1M short FY27-28, rate 4.5 → 4.7641 mills (+5.9%), still ~$20M short, retreat 1/19 · Dunedin ~20 posts · Seminole sheriff "hundreds" of posts · Sanford possible layoffs.
**First-year loss, governments' own figures:** Broward $195M (their FY2027 label) · Pinellas ~$153M · Pasco ~$145.8M · Osceola ~$94.5M a year · St. Lucie ~$63M · St. Johns $58.9M · Sarasota $49.5M · Seminole $40M general fund (REC county $75.1M, a different basis). ⚠️ Not summed: years and bases differ.
**Fees are the parallel route:** Winter Haven, Auburndale, Sanford and St. Petersburg kept fire assessments open; Titusville, Flagler County and Taylor County rejected them.
**Rivals and limits:** some cuts were in budgets adopted before the vote and some governments may cite the amendment for cuts wanted anyway; one press roundup. No rating action, bank loss or bond loss in it. **ML-CORAL-142 marker "first county budget cut citing Amendment 3": MET** (Walton, Sumter). It moves no score.
**Flood, 17:26Z warning (NWS Mobile):** 6 to 9 inches fallen, 2 to 3 more possible, CONSIDERABLE, to 18:30 ET: Fort Walton Beach, Shalimar, Niceville, Destin, Mary Esther. This is built-up coast, unlike the rivers. Two searches found no report of flooded homes or rescues; weak evidence. Blackwater observed 9.69 ft at 17:00Z, forecast unchanged. No event-row trigger met.

### BC0. Rotated from STATUS 2026-12-23 midday, verbatim (read-cap)

**§A2 consequence:** Consequence: readings #1–#10 stay as recorded; the current series' history is a recorded fact, not a grade. L227 leg (a) got no pre-registered rule — CORAL may propose one with threshold and basis. Full text → § AA0; discontinuity evidence § V1.

**what would change the read:** **What would change the read:** a named flood-hit association with an assessment, or any past-due in USCB's or Avidia's association books (Q4, late Jan) · Citizens' 2027 rate recommendation above zero, or a PR-M forced-flood count · household aid for Lake; first PA or IHP dollars after inspections; county borrowing · BKU's $21.3M at 90+, non-accrual or charged off (12/31 Call Report) · insurers refusing older buildings while average prices fall · MSI back to 4-of-5 within two readings, or Cape Coral >6.00 with the other four held · a county or rating action citing Amendment 3. Full line → § AW0.

**§A3 consequence:** Consequence: readings #1–#17 stand as recorded; nothing re-graded. ⚠️ Direction: revisions so far upward or nil, +0.00 to +0.07 (n=7), so (d) leans against a re-fire; seven data dates is a small sample.

**reconcile with MARCO:** **All ✅ ONE number.** Latest: St. Johns gauges one figure with AEOLUS (live NWPS 12/02); Canadian owner sales = MARCO's adopted DEWEY figures, condo slice 441 → 540 added (packets 12/01 → 12/02). Prior paragraph → § AS0.

**CRE row:** | **CRE (4)** | Broward MF occupancy **94.2%**, effective rents −1.5% YoY (C&W Q2). Trepp Oct: zero named FL loans. CORAL owes the Pembroke Lakes check; Wymore 360 in special servicing. Fort Myers 400-unit agency apartment loan reported 30 days delinquent (CRED iQ post, unnamed, unverifiable; KB ML-CORAL-220). Full row → § AS0 | 🟡 |

**Labor row:** | **Labor** | LABOR-owned (12/18): FL unemployment **4.1% Nov** (4.3% Oct), on the month from hiring, not exit; payrolls +4,600 (not significant), +104,100 on the year; initial claims 4-wk avg **4,662 vs 5,349, −12.8% YoY** (w/e 12/12). Survey week predates the floods; first flood-exposed print 1/26/2027 | 🟢 dated |

**NFIP row:** | NFIP | **Carried to 2027-03-19 by the stopgap — INFERRED** (House text per NLC 12/11, secondary; signature Sat 12/12 per HAWK, relayed); hours of lapse on 12/12 and retroactivity NOT ESTABLISHED · residential take-up FL **13.7%**, Brevard 11.8%, Seminole 4.0% (FEMA 8/03) · claims file asOfDate **still 11/16** (re-read 12/10): 1,157 FL, $4.84M building paid. KB ML-CORAL-243; full row → § AY0 | 🟡 dated |

**row:** | Condo building (association) insurance | **EASING, first measured 12/17:** American Coastal (FL commercial residential) **net pricing −25.6% YoY, policies +6.6%** (10-Q 9/30/2026, PRIMARY); Citizens commercial residential **1,501 policies vs 2,995** a year earlier (11/30, part takeouts). ⚠️ One insurer, not the market; older buildings unseen; Citizens' own condo rates still rose 7/1 (+7.7% / +14.1%, secondary). Criterion 4 evidence for 2/16, not a re-grade. Evidence § BA3 | 🟠 held to 2/16 |

**row:** | FIGA / insolvency | 1% assessment **ended 9/30**; no new FL insurer failure Aug–Sep (re-checked 10/1); takeout-carrier solvency = parent willingness to recapitalize, unobservable (§ R9). Full row → § AS0 | 🟡 |

**header:** **Last Updated:** 2026-12-23 10:40 ET (Wed, **coral-1223**: PROME prome-ebe due-row wake, D:L1727). MSI #20 1-of-5, re-fire fails, national fall. Census V2026 revises the migration line up. Amendment 3 cuts corrected 12:40 ET: many places, not first in Palm Coast. No colour, gate or score moved. Prior header → STATUS_DETAIL § BB0.

### BB0. Rotated from STATUS 2026-12-23, verbatim (header · MSI · flooding · migration · labor · state fiscal · §A State · owed AC · 12/17 bottom line · next line)

**header:** **Last Updated:** 2026-12-17 13:03 ET (Thu, **coral-1217**: PROME prome-8fb due-row wake, D:L1177 + D:L1404 piece 3). November report read: financing channel, no break. Condo building insurance now measured: easing, which counts against the cost-squeeze half. No colour, gate or score moved. Prior header → STATUS_DETAIL § BA0.

**MSI row:** | **🟠 MSI supply-side leg** | **Reading #19 (Parcl data date 12/15; build 20261216T101200Z; current series): 1-of-5 > 6.00** — Tampa 6.71 · Lakeland 5.92 · Punta Gorda 5.89 · North Port 5.84 · **Cape Coral 5.58** ⇒ re-fire fails, clock at zero; narrowest of 19. The monthly fall is national (91.4% of 927 US metros down, median −8.8%; the five −3.7% to −7.5%). **CORAL-01 FALSE (12/16).** ⛔ Not an all-clear, not bank evidence. Letter → OQ §A / §A2 / §A3; evidence § AZ1 | 🟠 |

**flooding row:** | Coastal flooding + fall rain | Ledger `workbook/FLOOD_EVENTS.tsv`: FL-FLOOD-2026-11 OPEN. **Re-size 1 (12/10): homes damaged ESTIMATE ~6,400 (3,300–10,700); damage ~$0.4B ($0.13–1.1B), one figure with AEOLUS.** **12/17 12:50 ET (WALTER relay):** Sanford 8.63 (line 9.5) · Astor 4.30 (4.5) · Cocoa 16.87 (17.2); Arcadia 11.6, crest 12.0 (homes 13.0); flash flood warning Fort Lauderdale and Hollywood to 13:15 ET, 3–4 in, damage not looked for. **No new event row** (KB ML-CORAL-254). Prior → § BA0 | 🟡 |

**migration row:** | **Migration (7)** | Net domestic **+22,517** (2025, −93% from 2022 peak); intl **+178,674, −37.0% same-vintage** (V2025). School enrollment → VX-CORAL-ENRL-01, ⛔ a CONFOUNDED proxy, not domestic out-migration. Brevard schools: ~4,400 fewer students since 2022-23, $40–60M gap (press 12/15), causes not separated. Full row → § AS0 | 🔴 |

**labor row:** | **Labor** | LABOR-owned: FL initial claims 4-wk **−8.3% YoY** (w/e 9/5) — ⚠️ STALE since 9/5, not refreshed by CORAL; LABOR's current read governs | 🟢 dated |

**state fiscal row:** | **State fiscal (9)** | **Amendment 3 certified 11/17, ~62% yes, as reported (secondaries; state hosts a stop).** Local revenue (REC 7/10): **−$4.93B FY27-28 · −$11.83B recurring**. County commissions, first year: Brevard **−$67.6M** · Seminole **−$75.1M** · Volusia **−$91.4M**, about double when recurring. **Vote rule (s.200.065(5)(a), PRIMARY): a rate reset to last year's dollars needs a simple majority; growth above needs two-thirds or more (INFERRED for this exemption)** ⇒ tax shift to non-homestead condos (~$270–320 a year) as likely as cuts. Draft bills carry no fee ban; Legislature 3/2/2027. No rating action found (12/17). Donalds (R) governor from 1/5/2027. Evidence § BA2; prior row → § BA0 | 🟠 |

**§A State paragraph:** **State:** leg **🟠 since 2026-09-13** (stood down on a COUNT, not because Florida improved). Reading #19 (data date 12/15, 1-of-5, Cape Coral 5.58, re-fire fails, clock at zero) → dashboard row above. #10–#18 stand as recorded (WQ-475 (c); §A3 (d)). **Next reading #20 by 2026-12-23** (weekly cadence). Prior paragraph → § AZ0; pull evidence § AZ1.

**owed row AC:** | AC | **Amendment 3 + floods** (done items → § AW3): **owed: IH for Lake; first PA dollars; Citizens 2027 rate recommendation (next board 3/31/2027); NFIP load after 11/16; county borrowing (Volusia repair-fee waiver 12/01, press); OIR order 2026-109 (scanned, unread); Citizens PR-M flood count; Space Coast MLS Nov; Brevard and Seminole reserves; insurance pricing by building age.** | Lake watch to **12/22** · **12/31** SIRS · **3/2/2027** session · **3/31/2027** Citizens board | OPEN |

**bottom line:** **12/17 (due-row wake):** two of the three ways I expected condo owners' trouble to reach banks look weaker. Agency loans are not drying up for condos (24.7 financed condos per 100 financed houses, 23.4 a year ago). Condo building insurance, which I had carried as unmeasured and rising, is getting cheaper (American Coastal −25.6%). The property-tax cut is large for Brevard, Seminole and Volusia but lands on services and non-homestead owners; no bank route found. **The bank half survives only as a named address (Popular first), with no loss seen**; its live feeder is repair and reserve assessments. Forward (unscored): Oct–Dec ratio ≤22.2 ~1% (was ~5%); ACIC net pricing down ≥10% again at Q4 ~85%; one of the three counties raises its general rate for FY27-28 ~60%; a rating or outlook cut naming Amendment 3 there by 6/30/2027 ~12%; Popular Q4 clean ~85%; MSI re-fire by 2/28 ~7%. ⛔ No loss, bank or price conclusion. Prior line → § BA0.

**next line:** **Next (dates → `CALENDAR.md`; boot.py lists every open row by urgency):** **12/23** MSI #20 · **12/31** SIRS, BKU Call Report, CORAL-03 and -04 · **1/1** Citizens flood mandate · **first January session** FLOOD RE-SIZE 2 · **1/14** FL Realtors Dec · **late Jan** Popular Q4 · **2/16** falsify grade (criterion 4 evidence now exists). Full line → § BA0.

**NEXUS_BRIEF 12/04 block, rotated 2026-12-23, verbatim:**

#### 2026-12-04 — ISAIAS AT 75% FLAT · NO HAZARD MITIGATION · RIVER TURNING · COUNTIES SPEND FIRST (no colour moves; evidence `STATUS_DETAIL.md` § AT; research L784 § 10)
| # | What | So what / who |
|---|---|---|
| 1 | ⭐ **DR-4955 (Isaias) PA first obligations 11/20 at exactly 75.00% federal: $146.0M project, $109.5M federal, $36.5M state+local (OpenFEMA P1, 12/04); HM none on DR-4955/4956/4957; FEMA FR notice not yet (SBA notices only)** | PROME (L784 trigger: first FEMA-agency FR notice, check-by 1/15/2027), CARL, REGINALD — 75% is also ordinary practice for a storm this size (4 of 12 FL hurricane DRs 2016–24 stayed 75%), so not proof of the posture |
| 2 | **St. Johns: DeLand crest ≈6.51 ft (6.6 fc not reached); Cocoa 17.68, fc back to the 17.2 homes line ≈12/10; Sanford 9.19 fc 9.0** (NWPS P1 provisional, 12/04). One figure sent to AEOLUS | AEOLUS, HOMER |
| 3 | **County money before federal money:** Palm Beach approved $4.5M own flood aid 12/01; Volusia >1,700 properties damaged, ~$40.5M preliminary, no federal household aid (press). Federal household aid paid: $21,820 / $8,284 on 8,780 / 5,373 registrations | CARL, HOMER, REGINALD (municipal) |
| 4 | **No Amendment 3 special session** (Governor, press 12/02): implementing law and any fee rule wait for 3/2/2027; certification still not confirmed | CARL, REGINALD |
| 5 | USCB association loans $137M (Q3 deck); Popular's "$6B+" unverified, filings cap at $2.62B U.S. C&I (REGINALD 12/02) | REGINALD — feeds 12/10 lender session |
