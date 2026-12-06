# HOMER STATUS — HOT SURFACE

> Evidence lives in `workbook/` (the record). `STATUS_COLD.md` FROZEN 9/2 (**this file wins**); pre-9/14 file → `archive/STATUS_2026-09-14_pre-catchup-VERBATIM.md`.
> ⛔ **VALUES + BANDS + OBLIGATIONS ONLY.** Target: `read_cap_check.py` <70% of budget (22,785 B).

---

## ⚠️ DATA VINTAGE — READ BEFORE QUOTING ANY ROW

✅ **12/01 (18:33 ET):** Trepp Nov (issuer PDF), FMHPI Oct, Apartment List Nov read; ICE Oct First Look and ATTOM Q3/Sept/Oct still **NOT OUT** (checked 18:18 ET); Treasury links fixed in `fetch_series.py`. ✅ **11/29 late:** DR-4957-FL read at OpenFEMA. Older → `archive/STATUS_rotated_2026-11-29.md`, `…-11-27.md`, `…-11-25.md`.
⚠️ **YEAR TRAP (LESSONS §46 records n=3; a 4th instance was counted on STATUS 10/15 without a cold-register entry):** verify the page's publication YEAR, not just the month.

---

## SIGNAL DASHBOARD — LIVE VALUES ONLY
*Evidence, provenance, superseded figures → `workbook/`. Bands → `CLAUDE.md`.*

> ⚠️⚠️ **BAND RULE: report the highest UNCROSSED rung and the distance to it.** **FOUR rows now have NO uncrossed rung (30-Yr PMMS, Freddie MF, Existing Home Sales, Builder price cuts)** — report the distance ABOVE the top and say the ladder carries no information upward. ⛔ Instruments grading NOTHING → §C. **Red = past a band's red line, or a fired alarm; nothing else.**

### Foreclosure Pipeline
| Metric | Value (as of) | Band |
|---|---|---|
| **★★ ICE national DQ** | **3.66% SEPT, +12bps MoM (ICE: seasonal norm)**; 90+ 579K (+5K); serious DQ +21% YoY but −5% from Feb peak · Aug 3.53% | 🟡 inflow seasonal |
| **⚠️⚠️ ICE CURE RATE (the band's NATIVE basis)** | **SEPT: all-loans YoY % NOT PRINTED (Nov edition, pub 11/09) — 2nd edition running ⇒ UNGRADED.** Level **7.5%** (Aug 7.8, Jul 8.0 9-mo high). **FHA 7.7%, −46% YoY** (Aug −37%). New defaults YoY: all −2%, FHA −14%, GSE +17%, VA +14%. NY Fed Q3 (other basis): 30–60-day-late → current 37.3% vs 39.2% a year ago | 🟡 **last graded YELLOW (Jul −28%)**. ⛔ FHA-only −46% and the First Look count never grade this band |
| **ATTOM AUGUST monthly (pub 9/17, found 9/29) — newest edition; Sept and Oct not published at 11/29** | **REO +42% YoY (+22% MoM)**; filings +13%, starts +7% YoY — an observation, not the band basis; ATTOM: volumes 'well below historical norms' | observation: conversion |
| **ATTOM H1-2026 (ledger `PIPELINE.tsv`)** | **Filings 227,548 (+21% YoY), starts 164,566 (+18%), REO 27,983 (+33%) — all first-half YoY; timeline 563 days is a Q2 figure, lowest since 2013** | observation |
| **★ National FC STARTS band** *(re-armed 9/29, Will)* | **Q2-2026 81,935 (DERIVED: H1 − Q1)**, ~+15% YoY · Q1 82,631. **Q3 NOT PUBLISHED by ATTOM at 11/29 (about six weeks late); still the Q2 basis, scan flags STALE** | ⚪ **no rung crossed — Yellow (>100K) 18K away**; Orange >130K, Red >175K. ⛔ **Severity ladder only: below Yellow ≠ contained** |
| **★ ICE active FC inventory** | **303K SEPT, +37% YoY** (highest since early 2019); **FC starts 40,400 (Monitor revised from 40.0K), −3% YoY — first negative YoY** (Aug +29%); FC sales 8,200, **+14% YoY**, highest since Feb-2020 | observation: conversion; ⚠️ the Sept starts fall is a one-month base effect |
| **★★ FHA total DQ (SA)** | **11.74% Q3** (−5bps QoQ, +96bps YoY; MBA NDS 11/20, CalculatedRisk mirror — mba.org 403). Same release: **FHA foreclosure rate 1.89%, highest since Q1-2017**; FHA serious DQ flat QoQ (+197bps YoY); all-loans FC inventory 0.71% (+4bps) | 🟠 **ORANGE, 26bps below RED (>12%)**. Second QoQ fall = migration into FC, not cure. **HOM-02 MISSED** |
| **★★ 90+/FC pipeline (ICE basis)** | **882K SEPT** (579K 90+ + 303K FC; HOMER sum) — Aug 872K · Jul 859K | 🟠 **32K past ORANGE (>850K); RED (>1M) 118K away** |
| **★★ HUD FHA foreclosures (issuer)** | **Q3 starts 31,396, +36% YoY (+3% QoQ)**; Sept 9,974 (first print); in foreclosure 54,973, +51%; claims 2,114, +57%. **NEW 90+ 158,492, −18.4% YoY** (+8.3% QoQ, below season). Serious DQ 6.56% SA, −24bp QoQ; its +198bp YoY is partly rule change (HUD) | observation: conversion up, inflow down YoY. Not MBA; never splice |
| **NY Fed Q3 (credit panel)** | **Mortgage 90+ 1.13% of balance** (Q1 1.09, Q3-25 0.83); flow into 90+ 1.60% (1.28 a year ago); **new FC notations 61,900, +13% YoY** (people, not starts). ⚠️ Q2 reporting gap — compare YoY, not QoQ | 🟠 observation, no band |
| **★★ Non-bank servicer watch** | **CLASS A FIRED AGAIN 2026-11-16: Fitch outlook NEGATIVE on Pennymac (BB), Planet (B), Freedom (BB-)**; **all nine affirmed, no rating cut (Fitch via Will 11/25)**; Provident Positive → Stable. Sector leverage 3.4x (2.5x YE25); 60+ DQ 2.5% (2.4%). UWM Fitch leverage 5.3x vs 2.7x end-2025; issuer 1.77x debt/equity: never splice. First firing 8/07 (UWM BB- → B+). LDI: 60+ DQ 2.0% vs 1.5%. **PennyMac (10-Q): advances used $240.5M cash in 9 months (released 2022–25); hedges used $1,349.8M; Fannie/Freddie liquidity cushion $94M vs $287M [6/30]** | 🔴 **FIRED (A) twice**; no covenant breach, draw or transfer found |

### Multifamily — GSE + CMBS Books
| Metric | Value (as of) | Band |
|---|---|---|
| **★★★ Freddie MF DQ** | **0.62% OCT (+4bps; MVS Table 6, issuer)** · Sep 0.58 · Aug 0.64 · Feb trough 0.42 · Oct-25 0.48. **Q3 10-Q: subordination 0.80% on $302.6B vs MSCR/MCIP 0.21%** ⇒ blend mix-suppressed; MF provision **$115M** vs $57M YoY. SF DQ 0.62% (+1bp) | 🔴 ⛔ **NO uncrossed rung — 12bps ABOVE RED (>0.50%).** September's dip mostly reversed |
| **★★ Fannie MF serious DQ** | **0.65% OCT (+3bps; Monthly Summary, PDF from Will 11/24)** · Sep 0.62 · Aug 0.57 · Oct-25 0.71. **Q3 MF provision $446M vs $259M (+72% QoQ)** — the required pairing CONFIRMS deterioration (KB-HOMER-042). SF 0.63% (+1bp, +9 YoY) | 🟡 **AT the Orange line (>0.65%), not over it**; RED >0.80% untested |
| **★★ GSE BOOKS** | Oct: **both rose** — Freddie 0.62 (+4), Fannie 0.65 (+3); definitions differ, so compare direction not gap | September's split read ended; Fannie provision is the cleaner signal |
| **Fannie MF credit provision** | **$446M Q3 vs $259M Q2 (+72%) vs $174M Q1**; 9-month credit losses $692M vs $373M, REO $1.7B vs $1.0B [12/31] (10-Q re-read 11/25) | **two straight quarters of sharp rises — this pairing carries the GSE signal** |
| **Realized MF marks + rent (ledger `MULTIFAMILY.tsv`)** | **FBRT Q3 (83% MF; TX 24%/FL 19%): realized $(24.2)M, 10 REO $339.5M** · TRTX MF foreclosure $30.1M · BANC $827.0M HFS · **Arbor Q3: non-performing 32 / $647.6M (19 / $428.8M), REO net $491.2M, dividend SUSPENDED 10/30** (⚠️ 6/30 REO $545.9M per Q2 10-Q vs $498.9M release comparative — basis UNRESOLVED) · S2: $0-to-LPs fund vs $1.2B workout · **Trepp TX floating agency MF DQ 5.89%, 2021–22 vintage 11.33%** · MAA SS NOI −1.8% · Census rental vacancy 7.6% | **REALIZED marks, not ratios** — Sun Belt 2021–22 vintage concentrated. Named cases → CREED ledger |
| **★★ Bank MF, ex United Fidelity** *(FDIC call reports)* | **1.424% Q3 past due + nonaccrual** (Q2 1.405, Q3-25 1.379; HOMER sum, 4,284 banks) · ≥$10B 1.496% (1.545) · **<$10B 1.230% (1.027)**, five banks 68% of its net 30–89 rise (38% of gross); not UF-shaped (DEWEY) · Q3 charge-offs $258M ($338M). **United Fidelity FAILED 11/27** (DIF cost $1.83B, 31% of assets); with it 1.735% | 🟡 observation, no band. **One bank plus a handful, not a field.** ⚠️ Q4 headline falls mechanically when UF leaves the data |
| **★★ Rent-decline breadth** *(HOMER-computed, Apartment List)* | **30 of 100 NOV** (file 12/01 18:16 ET) — Oct **REVISED 39→38** · Sep 46 · Aug 52 · Jul 56 | 🟡 **YELLOW — Orange (>40%) 11 cities away.** Narrowing a 4th month; lowest since Feb-2023 (28). HOM-06 HIT |
| **★★ CMBS MF DQ (Trepp)** | **8.25% NOVEMBER, +16bp — third straight 2026 high; ISSUER PDF Table 2** (read 12/01). Oct 8.09 (unrevised) · Sep 8.04 · 12-mo 6.98 (**+127bp YoY**). Overall 7.73% (−14bp, office cures) | **C2 kill 0/3. HOM-05 MISSED.** No MF loan in the top five new delinquencies; whether the $210M Cove loan reverted is UNKNOWN |
| **★★ CMBS MF special servicing** *(successor instrument for the retired mat-adj leg)* | **9.22% OCTOBER, +69bp** (TreppTalk 11/09, issuer excerpt) · Sep 8.54 · Apr peak 9.08. **$517.7M Blackjack transferred at its fully extended maturity 10/09.** DQ–SS gap **113bp** (Sep 50) | **PREREG §4: NEW 2026 HIGH** (>9.08), **but Blackjack ≈ 69bp is the whole rise: ex-Blackjack ~8.5%, flat (DERIVED)**. No criterion attaches |
| ⛔ **MF maturity wall** | **`$160B+` / `$270B+` DEAD (9/2).** Replacement is a **SHARE: 13% of MF balances mature in 2026** [MBA]. ⚠️ Circulating WSJ "$2T" is NOT that figure; its **"$297B in 2026" = 13% × $2.3T — DERIVED, not an MBA print** | ⛔ kill-on-sight |

### Mortgage Rates / Demand *(HOMER-owned surface, ★ ruling)*
| Metric | Value (as of) | Band |
|---|---|---|
| **★★★ 30-Yr PMMS** | **7.21% [wk 11/25] (−7bp)** · 7.28 [11/19] · 7.11 [11/12]; 15Y 6.54%. Issuer CSV | 🔴 **RED, 21bps through; no uncrossed rung.** A2 kill 0/4 (**71bp away**) |
| **CONTEXT — curve** *(BROCK/HENRY own direction)* | 9/16 hiked to 3.75–4.00%. **10Y 4.91% · 2Y 4.63% [11/24]**, the survey-matched pair; 11/25 close 4.85 / 4.61 (peak 5.31 [10/05]); Treasury CSV | context; the spread keeps 11/24 |
| **★★ 10Y-FRM spread** | **~230bps [11/25]** = 7.21% − 4.91% (Tue 11/24 10Y, survey-matched). Prior ~221 [11/19] · ~213 [11/12] | 🟠 +9bp: 10Y fell 16bp, mortgages 7bp. Not MBS OAS |
| **BASIS TRAP / daily context** | PMMS 7.21 [11/25] · MBA 7.38 [wk 11/20] · **MND 7.32% [11/24]** (7.51 [11/16]) | MND is not an A2 print and has misled on the next weekly survey (11/12) |
| **★★ MBA weekly apps** | **wk 11/20: purchase +10% SA WoW (+5% NSA), −16% YoY**; refi −51% YoY; ARM share 11.5%; MBA 30Y 7.38% (two secondary copies agree) · wk 11/13: purchase −3% WoW, −18% YoY | 🟠 one holiday-adjacent week; YoY still negative |
| **Existing home sales (SAAR)** | **3.75M OCTOBER (−5.5% MoM, −8.8% YoY)**, NAR issuer 11/12; Sept REVISED 3.99 → ~3.97M (DERIVED); 5.1 months (4.7); median $416,700 (+0.4%); West −9.7% MoM; first-time 29%. NAR: 'lowest since Aug 2010' (first-print superlative, NAR's) | 🔴 **RED (<4.0M) crossed by 250K — robust now**; no uncrossed rung. **HOM-03 HIT** |
| **Pending home sales (NAR)** | **63.0 OCT (−4.7% MoM, −16.7% YoY)**, all regions down; South −18.7%, West −20.3% YoY (rel 11/18; index level secondary) · Sept 66.0 | **second straight record low, NAR's own words** — points to weaker Nov/Dec closings |
| **★★ Starts / permits / completions** | **OCT: starts 1,309K** (+9.9% ±16.8, ns; SF 864K) · **permits 1,295K (−7.4%), SF permits −8.7%** · completions 1,272K. **Sept REVISED starts 1,221→1,191K** (Census via WALTER 11/18) | 🟠 starts up off a lower base, forward leg (permits) down |
| **★★ New-home sales** | **701K OCT** (+14.2% ±22.6, ns; +7.5% YoY, ns); **SEPT REVISED 676→614K**, so the gain is off a cut base; 3-mo avg 665K; all of it South. Supply 8.0 mo (Sept 9.3); median $391,300 (ns); **AVERAGE $459,900, −12.1% YoY (significant)** (CB26-188): **about half or more is regional/high-end mix on a tiny Northeast sample**; Q3 same-house index −2.4% | 🟠 demand soft; buydowns outside every price |

### Builder Distress
| Metric | Value (as of) | Band |
|---|---|---|
| **NAHB HMI** | **25 NOV (−4), lowest since Apr 2012**; sales 28, expectations 30, **traffic 16**. **Price cutters 46%** (Oct 43), avg explicit cut 6%; **incentives 68%** (65). NAHB release 11/17, ISSUER | 🔴 **cutters RED (>45%) crossed by 1pp; no uncrossed rung. HOM-04 HIT.** A3 HMI ≥40 ×3 **0/3** (15 pts away). Explicit cuts understate total concessions |
| **Builder earnings — `BUILDER.tsv`** | **Q3:** PHM GM 24.8% · NVR 18.3% · MTH 17.4% · GRBK 28.0%, incentives 11% of orders · CCS cut FY guide · **LGIH 20.2% (+40bp QoQ), closings guide narrowed** · **DFH 14.9% (17.5), incentives −56bp** · LEN FQ3 15.8%. **DHI FQ4 GM 19.5%, FQ1 GUIDE 18–18.5%**; orders −7%, cancels 23%; buydown ~1.5 ppts spoken, backlog rate gone | 🟠 compression broadening, not uniform; CRL-23 legs: **DHI ≤17.5% 50bp below guide low end** (resolver 1/19/27), PHM ≤22.0% 280bp |
| **★★ Residential construction employment** | **OCT −16,400 (largest fall since March 2021); trailing 12 months −40,200** (Sept −26,100, Aug −19,800); 20th month of YoY decline (NAHB 11/06; FRED agrees) | **the August easing reversed** |
| Q3 GDP residential fixed investment | **−3.4% SAAR, second estimate** (Q2 +2.8): single-family −4.8%, other structures −3.7%, multifamily ~0; GDP +4.3% (FRED carrying BEA, 11/25) | 🟠 confirmed negative |

### Pricing / Inventory
| Metric | Value (as of) | Band |
|---|---|---|
| **★ Freddie FMHPI national** | **+1.52% YoY SA OCTOBER** (+1.50% NSA; Freddie's file) · **full re-estimate: Sep +1.94 → +1.73**, Aug +1.91 → +1.81 · FL metros revised UP (Punta Gorda +2.61, Cape Coral −0.95; conflicts with Case-Shiller) · Las Vegas −1.36% | 🟠 **falling two months on the revised series — mostly revision. HENRY packet sent 12/01** |
| **★★ Case-Shiller national** | **+2.1% YoY SEPTEMBER, unchanged** (+2.09 vs +2.10); 20-City +2.6%, 10-City +3.5%; Miami +4.6%, Tampa −0.2%, Las Vegas −0.8%; 5 of 19 negative (no Detroit) *(S&P 11/24)* · **FHFA Q3 +2.5% YoY, Sept flat MoM** | 🟠 nominal flat / **16th real decline** (CPI 3.7%). No HENRY trigger |
| **★ ICE HPI + negative equity** | **+1.0% YoY OCT** (Aug +1.44); condos −1.2%. **1.1M underwater (2%); 362K ALSO 3+ payments behind vs 208K (+74%)** [Sept]: VA 19%, FHA 13%, conv. 1.2% of loans since 2022; Cape Coral 11.2%, Lakeland 8.9% | no sale exit for these; ICE HPI slower than FMHPI/Case-Shiller (methods differ) |
| **Redfin** | Oct median −0.4% YoY; 36% of sales with a price drop (record, pub 11/10) · **weekly to 11/15: median −0.4%, pending −15.3% YoY, record low since 2021** · **pendings fallen through 14.95% Oct** (dataset) · repeat-sales index +3.5% YoY, slowing | 🟠 a median, not an index |
| **Redfin sellers/buyers gap** | **70.5% — RECORD, OCTOBER** (pub 11/12; sixth in a row). Sellers 1.53M (+0.9%); **buyers 895,752 (−2%, record low; MODELLED)**. ⚠️ Sept RESTATED 62.6 → 65.6%. Miami metro 195.8%, Las Vegas 149.9% | both legs |

### State-Level Housing (FL/TX priority; NV/CA lanes built 10/28)
> ★★ **HOMER PUBLISHES NO STATEWIDE FLORIDA FIGURE. CORAL RULES.** HOMER-owned inside FL: **metro FC rates + the Miami-Dade condo cut** only.

| State | Metric | Value | Band |
|---|---|---|---|
| FL | **Condo/TH median — CORAL owns statewide** | **CORAL's figure.** Florida Realtors Oct release address handed to CORAL 11/23; $298K/+2.8% is historical only | ⚪ HOMER publishes none |
| FL | H1 FC rate *(CORAL-canonical)* | **#1: 0.27% (1-in-373), +32.7% YoY** — ⚠️ rank ≠ level | 🟠 level; speed is the anomaly |
| FL | **METRO — HOMER-owned** | Punta Gorda 0.50% (#1 US metro, H1) · **#2 US metro in AUGUST (1 in 1,249)** · Lakeland 0.48% · **Miami-Dade condo OCT: 12.7mo; median $397,500 −0.63% YoY; sales −9.6%; inventory 11,989 −5.3%; cash 48.4%** (SF 5.4mo, $706K +3.5%; issuer 11/16). Sept 12.3mo/$417K as originally published · Tampa $/sqft −5.6% YoY · Cape Coral HPI −2.3% YoY (ICE, Aug) | sub-statewide |
| **NV** *(lane built 10/28)* | Las Vegas fallthrough · LVR · NY Fed | **Fallthrough 20.26% OCT (#2 of 50; highest since Aug 2023; Sept restated 18.75)** · NY Fed NV mortgage 90+ 1.98% Q3 (doubled YoY) · LVR Oct: median $475K +0.1%, sales −11.9% (SECONDARY) · FHFA Q3 −3.5%, Case-Shiller −0.8% | 🟠 observation, no band — worsening |
| **CA** *(lane built 10/28)* | C.A.R. · ICE · fire-zone | **Oct sales 246,830, −12.7% YoY (lowest in nearly 3 years); median $886,760, flat YoY**; SoCal sales −18.9% · ICE non-current 2.4% (Sept) · LA fire-ZIP serious DQ 'more than double' pre-fire (no number) | 🟡 volume broke, price held. Insurance = AEOLUS |
| FL | **★ FLOOD SWEEP 11/23 — basin counties (sub-statewide)** | **Zillow ZHVI Oct YoY: Brevard −0.06% · Seminole −0.07% · Volusia +0.14% · Lake −1.71% · Orange −0.62% (USA +1.08%)** — pre-crest baseline. FMHPI Sept: Palm Bay-Melbourne −0.20% · Orlando +1.32% (3-mo ann. +0.05%) · Deltona +0.30%. **Punta Gorda −16.20% from 2022 peak (SA, FMHPI Oct): 3.8pp from HOMER's −20% packet edge to HENRY.** **DR-4956-FL CONFIRMED at OpenFEMA (declared 11/24):** household aid in Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie; Hardee public assistance only; not Seminole/Volusia. **FHA moratorium covers all seven, Hardee included (HUD ML 2025-12), to 2027-02-21/22; then 90 days servicing time, not a ban**; 13.4% of FL housing units; Fannie forbearance needs household aid. **DR-4957-FL (declared 11/26, OpenFEMA): public assistance in 8 counties incl. Seminole, Volusia, Orange, Broward; household aid Brevard and Broward only.** By the same HUD text, six more counties enter the FHA moratorium to ~2027-02-24 (INFERRED: PA category B only; DERIVED end): 19.5% of FL homes (ACS 2024 1-yr; all homes, not an FHA share). Flood take-up 4–11% (CORAL) | 🟠 watch county ZHVI Nov/Dec; HENRY trigger NOT crossed. FHA starts here can fall to Feb for policy reasons |
| FL | Annual band | evaluable once a year (ATTOM year-end) — "no reading" is NORMAL | ✅ |

### ⚠️ STANDING CAVEATS
1. **FHA PROCESS BREAK:** any FHA DQ **YoY** spanning **Oct-2025** mixes a cure-pipeline change with credit — opposite-signed to the HUD ML 2026-08 mechanic. ⚠️ **Corrected 10/15 (COR-20261012-25):** "~79%" is an accounting split of H1 net accumulation (lower exits), **not** a measured causal share of the YoY rise — never write "79% is not credit." **Say which you mean.**
2. **GSE MF band** (A1) · 3. **Builder price ≠ what the buyer pays** · 4. **FL rank ≠ FL level** ⇒ in full on `CLAUDE.md`.

## OPEN OBLIGATIONS

### A. Owed work — mine
| # | Item | State |
|---|---|---|
| **A7–A11** | 5 sample-limited rungs (research) · FL Orange >1.50% the one bracketed level · MBA NDS primary 403-gated site-wide | open since 9/14; research, unscheduled (no new study, Will 11/24); review at the 2027-02-20 THESIS grade |

Closed-item receipts → `archive/STATUS_rotated_2026-11-24.md`.

### B. Owed by others → `OBLIGATIONS_OTHERS.md`
**B1 DISCHARGED 9/26** (CREED's SS back-fill landed; MF mat-adj closed NOT-IN-SOURCE, kill executed 10/15) — **the Trepp PULL is mine** (Sept PDFs reached at trepp.com/hubfs 10/15). **B7** CalculatedRisk sweep: packet consumed, **no fleet withdrawal found — disposition UNKNOWN.**

### C. Instruments that GRADE NOTHING — do not read silence as calm
- ⛔ **5 standing dead/ungraded instruments** (FL YoY RETIRED · measurement breaks …; National FC STARTS and Rent breadth were RE-ARMED 9/29 and left this list) + 2 annual-only FL bands + 3 measurement breaks → `OBLIGATIONS_OTHERS.md` §C-STANDING
- ⛔ **Morgan Stanley 7.1%** — unresolved perimeter; closing it needs the MS report

---

## CATALYSTS — FORWARD ONLY
*Full calendar → `docket/CATALYSTS.tsv` (canonical).*

| Date | Event | Watch |
|---|---|---|
| 12/02–12/03 | MBA apps 12/02 · PMMS 12/03 · Redfin weekly · read-cap re-measure 12/02 | A2 ≤6.50 |
| **~12/02–05** | ICE First Look Oct (not on ICE's listing 12/01 18:18 ET; late) | **HOM-07, HOM-08**; 90+/FC vs 882K; C1 first Oct print |
| **2027-02-20** | **Next THESIS formal grade** | early only if A1 reaches its count. **A1 answered by PROME 11/25 (§7 V6):** cure half stays unreadable; UNGRADED with halves reported if the first half is not met |
| **~12/29–31** | Apartment List Dec | breadth row (Nov file read 12/01: 30/100) |
| **~12/08–14** | Trepp Nov MF special servicing · 12/04 construction jobs · 12/07 Toll FQ4 | vs 9.22% Oct |
| open | ATTOM Sept / Oct / **Q3** (not published at 12/01 18:18 ET; direct URLs 404) | Q3 STARTS vs Yellow >100K |
| Weekly | PMMS (Thu) · MBA apps (Wed) · Redfin (Thu) | state the publisher |

---

## PREDICTIONS
*Ledger: `thesis/PREDICTIONS.tsv`.*

| ID | Call | State |
|---|---|---|
| **HOM-01 to HOM-04** | CLOSED; 1 of 4 against my odds, Brier 0.358 | ledger; full row → `archive/STATUS_rotated_2026-11-27.md` |
| **HOM-05** | Trepp Nov MF DQ <8.09% (55%) | ❌ **MISSED 12/01: 8.25%** (Table 2). Brier 0.3025 |
| **HOM-06** | Rent breadth Nov ≤35 of 100 (60%) | ✅ HIT 12/01: 30/100 (Brier 0.16); running ~0.316 over six (DERIVED from rounded) |
| **HOM-07 · HOM-08** | ICE Oct: FC sales YoY <10.0% (55%) · FC starts YoY >0.0% (60%) | 🟡 OPEN, registered 11/24 23:34 ET before the print |
| **HOM-09** | NAR Nov EHS first print <3.65M (88% = model, unshaded) | 🟡 OPEN, 12/09 |
| **HOM-10 · HOM-11** | Case-Shiller Oct ≤+2.0% (60%) · Freddie MF Nov ≥0.62% (60%) | 🟡 OPEN, ~12/29 · ~12/22–30 |
| **CRL-06 · CRL-23** | *(CARL-held; HOMER data owner)* | CRL-06 ✅ CONFIRMED 7/16 (basis = STARTS). CRL-23 🟡 OPEN — DHI guided to 18–18.5%, PHM still far |

⚠️ `Date_Resolved`/`Outcome` stay EMPTY while one arm of a two-arm kill has fired — that is not a resolution.

---

## BOTTOM LINE

**2026-12-01, homer-f9 boot session (Will; boot ~13:50 ET, closeout 18:33 ET).** ① **Trepp Nov CMBS MF DQ 8.25% (+16bp, third straight 2026 high; issuer PDF Table 2): HOM-05 MISSED** (I priced one $210M loan's cure over a 12.5% base rate); no MF loan among the five largest new delinquencies, so the rise is broad; C2 CMBS kill 0/3. ② **FMHPI Oct +1.52% YoY SA**; full-history revision did most of the two-month slowdown (Sep 1.94→1.73). FL metros revised up sharply (Punta Gorda −16.20% from peak, 3.8pp from my −20% HENRY packet edge); not trusted until Case-Shiller agrees. HENRY packet sent (direction change). ③ **Rent breadth Nov 30/100 = YELLOW, lowest since Feb-2023: HOM-06 HIT** (the 75% run-rate comparator scored better than my 60%). ④ WALTER 041: ICE 2022+ loans 113K in FC, 37% of inventory vs 36% of loans, 49% of completed sales (ICE: mostly mix); Oct residential construction +3.1% MoM, −6.2% YoY; Yardi $139B not found at source. ⑤ Treasury links repaired in `fetch_series.py` (selftest 15/15). ICE Oct, ATTOM Q3/Sep/Oct still NOT OUT at 18:18 ET. Packets: HENRY (af158f8643), TERRY tradeability (6b11e34dbd). Inbox 8 → 0. No band level, kill test or rule changed. **Will decision required: none.**

---

## BOTTOM LINE (rotated verbatim 2026-12-05 by homer-e705, ruling-encode session)

**2026-12-05, catch-up session for PROME (Saturday evening; Will's word 21:36 ET).** ① **ICE's October First Look is still not published** (ICE's list newest = September at 21:44 ET): HOM-07/08 stay OPEN (NO-VERDICT if none by 12/15); thesis leg C1's instrument goes dead, so C1 grades UNGRADED, from 12/12. ② **New finding: Arbor's Fannie Mae book** ($24.55B, 4.09% 60+ days late, ~$1.0B; 10-Q read at EDGAR) is roughly a quarter to a third of Fannie's whole late multifamily balance (DERIVED, rough). The GSE leg partly reads one servicer. TERRY packet sent. CREED's vintage table adopted (2022-and-earlier book 23.5% substandard or doubtful). ABR closed under $1 three days (0.92 Fri); no NYSE notice, no default. ③ PMMS 7.21% [12/03] unchanged; spread ~214bp (10Y up 16bp, mortgages flat). ④ Construction jobs Nov −3.7K; October revised from −16.4K to about −9.0K, superlative erased. ⑤ Inbox 23 → 0; DAEDALUS gate reply sent (four proposed clarifications, none encoded; items 2 and 3 are Will's via PROME). Thesis 0 of 5 legs, 🔴 holds. No band, kill test or rule changed. **Will decision required: none tonight** (gate wording items go through PROME).
