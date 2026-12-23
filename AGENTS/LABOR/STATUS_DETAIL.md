# LABOR STATUS — COLD DETAIL (`STATUS_DETAIL.md`)

**Created:** 2026-09-02 (LABOR session, PROME-spawned WQ-156) · **Split from:** `AGENTS/LABOR/STATUS.md` at git `74bfb3cf5`, pre-split **53,375 B / 231 lines / crc32 `4117580199`** (`PROME/tools/measure.py`).
**Why:** READ_CAP rule 1 — a boot-read-whole surface stays under the binding **32,550 B** budget; STATUS.md was **53,375 B = 164% of budget**. Remedy = rule 4(b) **hot/cold split** (owners choose HOW, never WHETHER).

> 🔒 **STATUS.md is CANONICAL for every live figure, band, score and open grade.** This file is the **record**: graded history, per-release evidence, derivations, retired/no-fire thresholds. Every block below is **VERBATIM and contiguous** from the pre-split `STATUS.md`, moved never edited — no figure was changed in the move. Where a block is a table column, the `#`/`Vector` label cells are copied verbatim as row keys.
> ⛔ **Never cite a value from here as current** — if a figure appears both here and in `STATUS.md`, `STATUS.md` wins. Cite this file as *what was written on the day*, with its own date.
> ↩️ **Back-pointer:** `AGENTS/LABOR/STATUS.md` § SPLIT BANNER carries the forward pointer and the section map.
> 📅 **DATED RE-TRIGGER (READ_CAP rule 7 — this is not a leanness claim):** split **2026-09-02**; **re-measure `STATUS.md` at every closeout append and unconditionally on 2026-10-02, whichever first** — `python3 scripts/read_cap_check.py --agent LABOR` + `python3 PROME/tools/measure.py AGENTS/LABOR/STATUS.md`. This file is **on-demand / cold — it is NOT a boot read** and carries no budget of its own; if it ever becomes a boot read it acquires one.

**Section map (original `STATUS.md` line ranges, pre-split):**

| § | Block | Source lines |
|---|---|---|
| `core-tension` | CORE TENSION — full section (table + 8/07 resolution) | L8-28 |
| `matrix-regrade-notes` | CONVERGENCE MATRIX — 8/7 + Jul-2 re-grade basis notes | L31-34 |
| `matrix-evidence` | CONVERGENCE MATRIX — Key Signal + Indep columns (per vector) | L36-52 (Key Signal + Indep columns) |
| `matrix-bearish-shape` | CONVERGENCE MATRIX — shape of the remaining bearish core (8/7) | L55 |
| `cross-domain` | CROSS-DOMAIN CONTEXT (MARCO-owned supply side — not in LABOR score) | L57-61 |
| `signal-dashboard` | SIGNAL DASHBOARD — full section (per-release evidence + primary citations) | L63-89 |
| `thresholds-nofire` | KEY THRESHOLDS — rows that fire nothing (diagnostic / published-only / no-fire) | L100, L105-106, L112 |
| `fed-trap-history` | FED TRAP & THESIS — superseded lede + rotation pointer | L118, L120 |
| `danger-window` | DANGER WINDOW Q3 2026 — graded rows | L126-135 |
| `predictions-resolved` | PREDICTIONS — resolved tables + the 8/07 rotation pointer | L146, L148, L150-159 |
| `exit-rules-history` | EXIT RULES — base-rate rotation pointer + I-1 8/5 verdict | L174, L176 |
| `calendar-graded` | MONITORING CALENDAR — graded rows | L186-187 |
| `pending-history` | PENDING INPUTS — rotation banner + discharged windows | L195, L199-202 |
| `pickup-closed` | NEXT SESSION PICKUP — rotation banner + closed items 0, 0b, 7 | L207, L209-210, L217 |

---

## [COLD] CORE TENSION — full section (table + 8/07 resolution)

*Anchor `core-tension` · moved 2026-09-02 from `STATUS.md` L8-28 · VERBATIM.*

## ⚡ CORE TENSION — FREEZE DEEPENS; DEMAND vs SUPPLY ATTRIBUTION IS THE LIVE QUESTION

| Signal | Reading | Direction |
|--------|---------|-----------|
| 🔴 **NFP July (Aug 7)** | **−23,000** — first negative of the cycle; private **+30K**, government **−53K** | ⬇️🔴 **the count layer broke.** BLS: prior-12-mo avg **+34K**. Revised run 214/148/**63**/**20**/**−23** → 3-mo avg **+20K** |
| 🔴 **Revisions May+Jun (Aug 7)** | **net −103,000** (May 129→**63K**, Jun 57→**20K**) | ⬇️🔴 **revision regime DEEPENING** — −74K in June, −103K in July. Feeds vector 8 + LAB-08 |
| **U-3 / U-6 July** | **4.1%** (↓0.1) / **7.9%** (flat) | ⚠️ **NO-SIGNAL (L-06)**: LF **−264K**, LFPR **61.4%** (↓0.1). U-3 fell on the denominator *again* — 2nd straight month |
| **AHE YoY July** | **3.2%** ($37.62, +2c MoM) — **DECELERATED from 3.5%** | ⬇️🔴 **the wage-scarcity read is gone.** Also **closes the AHE↔ECI wedge from the AHE side** → 1c packets to CARL/HENRY 8/7 |
| 🆕 **Sector detail (Jul) — the deterioration is OFF my axis** | Local gov't education **−50K**; retail trade **−19K** (warehouse clubs/supercenters −21K, gas stations −5K); financial activities **−14K** (**−121K since May-2025 peak**) | ⬇️🔴 **My WARN/tech/AI channel contributed NOTHING.** Routed: retail→CARL, financial→REGINALD. **Local-gov education is un-vectored — candidate vector, see matrix footnote** |
| **🆕 ECI Q2 (7/31)** | Civilian comp **3.4% flat**; wages **3.4→3.2%**; **private wages 3.4→3.1%**; benefits 3.6→**3.8%**, health **6.0%**; **real private wages −0.4%** | ⬇️🔴 **composition-controlled wages DECELERATING while AHE accelerates — 0.4pp wedge, widening.** The AHE signal is a mix artifact; total comp held up by MEDICAL costs, not tightness |
| Claims w/e Aug 22 | **203K**; 4-wk MA **205,500**; CC **1,778K** (w/e Aug 15) | 🟢 realization still at multi-decade lows and **no threshold is near** (T-01 250K, T-02 300K). … |  *[carried: 207]*
| 🆕 **JOLTS July (9/1)** | **Hires 5,054K** (**−278K**), rate **3.4 → 3.2%**; **quits rate 2.0 → 1.9%**; openings **7,271K** (+89K), rate 4.3 → **4.4%**; **layoffs 1,666K, rate 1.1 → 1.0%**. **June revised: openings −177K (7,359 → 7,182K), hires 5,348 → 5,332K** | ⬇️🔴 **THE GAP STOPPED CLOSING FROM THE HIRING SIDE — it reversed.** Openings up *and* hires down = matching **deteriorating**, the mirror image of June's read. Hires-per-opening `5,054/7,271 = 0.695` vs `5,332/7,182 = 0.742` (**−0.047**). **Firing side went QUIETER, not louder (1.0%)** — a low-churn freeze, not a layoff wave |
| 🔴 **Long-term unemployed (Jul)** | **1.8M, 25.5% share** (from 1.9M / 27.3%) — and **BLS says it "changed little over the year"** | ⬇️ **THE YoY ACCUMULATION LEG IS GONE.** This row previously read *"+286K YoY, freeze cost accumulating — strongest new bearish datum."* BLS's own characterization now contradicts that → **vector 6 cut 4 → 3** |
| Household survey | June emp −507K (FT-led −514K); **July 2nd print: unemployed −178K, LF −264K** | ⚠️ **2nd print did NOT confirm a demand story** — the fall is on the participation side again, not a jobs-found side |
| Mfg employment surveys | **The MFG divergence stays closed — all three agreed UP through July, and August holds ≥50 while DECELERATING.** ISM employment **52.8** (Jul) → **51.2** (Aug, **−1.6**, 2nd straight month in expansion); S&P Global flash July employment **rose 1st time in 3 mo**; BLS realized mfg **+5K** (Jul, from +3K Jun) | ⬆️ **The one-layer-up divergence persists: manufacturing surveys expanding while SERVICES surveys contract and the aggregate payroll count goes negative.** Manufacturing is ~8% of payrolls; services is where the count lives. **ISM Svs Aug (Thu 9/3) is the leg that settles vector 3** |
| 🔴 **ISM Svs employment — Jun 51.2 → Jul 47.4 (BOTH graded 8/5–8/7)** | **June 51.2** (+3.3 from 47.9, expansion 1st in 4 mo — *this file wrongly carried 47.4 for June from 7/6 to 8/5*). **July 47.4** (−3.8): *"returned to contraction territory after only one month in expansion"*; below its 12-mo avg 48.7; **"below 50 percent for 12 of the last 18 months"** (ISM Chair) | ⬇️🔴 **THE SURVEY LAYER IS SPLIT, NOT THAWING** — mfg expanding, services back in contraction. … |

**Resolution (2026-08-07) — the honest state after a week that cut both ways.** Three layers, and they now disagree with each other in a specific, statable way. …  *[carried: 4.1% · −23 · +20K · 1.1% · Sep 4]*

---


---

## [COLD] CONVERGENCE MATRIX — 8/7 + Jul-2 re-grade basis notes

*Anchor `matrix-regrade-notes` · moved 2026-09-02 from `STATUS.md` L31-34 · VERBATIM.*

> 🔴 **8/7 re-grade basis (Will-directed, written before the scores):** *hiring intentions thawed, the realized count did not follow, and deterioration broadened into sectors I was not watching.* Four vectors move: **v2 → 1** …
> ⚠️ **UN-VECTORED CHANNEL, flagged not improvised:** **local government education −50,000** — the single largest sector loss in the July print — has **no vector**. …

> **Jul-2 re-grade:** freeze deepened but the *announcement* layer stood down and DOGE/Hormuz faded → honest score **37/75** (15 live vectors after the v6/v9 merge; ≈41/80 like-for-like on the Jun-16 16-vector basis, vs 48/80 then. …

---

## [COLD] CONVERGENCE MATRIX — Key Signal + Indep columns (per vector)

*Anchor `matrix-evidence` · moved 2026-09-02 from `STATUS.md` L36-52, columns `Key Signal` + `Indep` · VERBATIM.*

| # | Vector | Key Signal | Indep |
|---|--------|------------|-------|
| 1 | WARN pipeline | 250,711 wkrs / 2,658 notices [CONF LayoffAlert.org Jul 2]; +3.8%/16d = **PLATEAU** (peak ~2,257/d → ~575/d); T-07 unfired (~17K/mo). Incoming: JBS Souderton PA **1,485** (eff Aug 14). … | Jun-surge cohort **Spirit-led** (MSFT leg RETRACTED Jul 2 PM — zero 2026 MSFT WARN filings; the 8,750 was a VR-offer program, not layoffs); shared w/ v2/v5 history |
| 2 | Sector cuts (announcement flow) | 🔴 **Challenger July 33,429 = the LOWEST MONTHLY TOTAL IN TWO YEARS** (−27% m/m, −46% YoY) → **card §2e "<40K → vector 2 → 1", pre-committed 7/31, executed.** Hiring plans **16,095 in July alone (+47% m/m)**, … | Shares root w/ v5 (AI = top reason inside this flow) — don't double-count |
| 3 | ISM/survey employment | 🔴 **9/1 — MFG LEG MET, SERVICES LEG PENDING; THE VECTOR CANNOT MOVE FOR TWO MORE DAYS AND I AM SAYING SO RATHER THAN SPLITTING THE DIFFERENCE.** **ISM Mfg Aug employment 51.2** (−1.6) is a **2nd consecutive month ≥50**, so the docketed *"≥50 a 2nd month = survey thaw CONFIRMED"* leg **fires on manufacturing** — the 33-month streak break was not a one-print spike. **But v3's own drop-to-1 condition, pre-committed 8/5, requires BOTH ISM surveys >50 in the SAME month**, and **ISM Services August prints Thu 9/3**. Prior: Svs Jul employment **47.4** (−3.8), *"returned to contraction territory after only one month in expansion"* | Survey layer. ⚠️ **No longer independent of vector 4** — hires and survey hiring intentions are the same thaw seen twice; do not double-count. ✅ **Independent of BLS entirely (evidence Type D on the 9/4 map)** |
| 4 | JOLTS hire-rate freeze | 🔴 **9/1 — GRADED ON THE CORRECTED BASIS, NET FIRST AS PRE-COMMITTED, AND IT HOLDS AT 3.** July NET `5,054 − 5,072 = −18K` — **third consecutive negative month** (May −8K, Jun −5K on revised). Gross hires **−278K to 5,054K**, rate **3.4 → 3.2%**. **Base-rated at the primary, 308 months from 2000-12: NET ≤0 in 72 = 23.4%; runs of ≥3 consecutive = 6; the last one ended September 2010.** ⚠️ **TWO DISCOUNTS ON MY OWN FINDING, applied before it travels: (a)** the five prior runs are really **two episodes** (2001–03, 2008–10), not five draws; **(b)** my own frozen map §2 says **JOLTS is ratio-estimated to CES**, so NET is a LEVEL construct and **partly circular** with the negative payrolls it appears to confirm — the licensed independent content is the **rates as shapes**. 🔒 **WHY NO UPGRADE: zero pre-registered bands fired, and I will not move a score on a measure whose bands were never written (L-18).** ✅ **Calibration note, on the reasoning not the outcome:** on 8/7 I refused to cut this vector despite gross hires +96K **because the measure was defective** — the corrected NET was *already* ≤0 in both those months. The hold was right on its own logic | Independent (flow data, not announcements) — ⚠️ **but only PARTIALLY independent of CES; see the 9/4 map §1 leg 7** |
| 5 | AI displacement | ✅ **8/7 — THE AT-RISK FLAG IS RESOLVED AND THE VECTOR SURVIVES ON ITS PRE-COMMITTED TEST.** Card §2e Band A was *"AI share <25% or not #1 → cut to 3."* **Challenger July: AI 10,970 of 33,429 = 32.8%, #1 for … | Level cooled with v2; the *share/persistence* + now hard filings = independent signal |
| 6 | Long-term unemployed / duration | 🔴 **THE ISSUER CONTRADICTED THIS ROW'S OWN BASIS.** July: **1.8M, 25.5% share** (from 1.9M / 27.3%) — and BLS states the LT-unemployed count *"edged … | Same phenomenon as old v9 (duration) — MERGED, counted once |
| 7 | UI exhaustion / CC grind | **CC w/e Aug 15 = 1,778K** [CONF DOL via FRED CCSA, obs 2026-08-15] — **−18K**, and the w/e Aug 8 print revised **DOWN 1,799 → 1,796K**. … | Mechanically downstream of v4 (can't exit unemployment) |
| 8 | BLS data degradation | 🔴 **CUT BY PRE-COMMITMENT ON 8/28 — the vector that escalated on 8/7 is the vector this print refutes, and the reversal was written into BOTH this cell and the frozen card three weeks before the figure … | Independent (measurement layer) |
| 10 | Healthcare cracking | **LAB-13 ❌ FALSIFIED 8/7 → card §2f pre-committed `>+15K → vector 10 → 1`, executed.** July health care **+22,000**, BLS: *"continued its upward trend… but at a slower pace than the average monthly gain over … | Independent sector read |
| 11 | ICE worksite disruption → layoffs | 🔴 **FALSIFICATION TRIGGER MET — dropped on evidence that runs AGAINST my own book, supplied by MARCO 8/21.** This row's own trigger read *"Q3 construction starts/claims show no raid-linked layoffs → drop to … | Narrow demand slice only; supply side excluded by design |
| 12 | **Public-sector employment** *(renamed from "DOGE / federal" 2026-08-07, Will-approved — **rename, NOT a new vector**, so the /75 denominator is unchanged and no published convergence figure moves)* | **Scope widened to state + local, because July's largest single sector loss landed outside the old federal scope: government −53K, of which local … | Independent but spent as a *cyclical* vector |
| 13 | Claims / shadow gap | **203K w/e Aug 22, 4-wk MA 205,500** [DOL/FRED, obs 2026-08-22, pulled 8/27 10:31 ET]. … | Independent (realization layer) |
| 14 | Staffing canaries | **CANARY TRIPLE COMPLETE 3-for-3 RECOVERY — the pre-committed drop-to-1 condition FIRED (KFRC graded 7/31).** MAN Q2 (7/16) RECOVERY (rev +8% beat, … | Company tier ≠ industry (L-01) — **but this time tier and industry AGREE** (TEMPHELPS expanding), which is what makes 3-for-3 weightier than L-01's failure case |
| 15 | Hormuz hiring freeze | **STALE PRICE FIXED 7/9:** truce COLLAPSED 7/7→7/8 (US struck 80+ targets, Iran hit tankers/bases); Brent spiked $78.82 (+6.28%, 7/8), settled **$76.01** `[STALE 2026-07-09 — BRENT owns the live price; do NOT … | BRENT-owned premise |
| 16 | Temp employment (industry) | **TEMPHELPS 2,505.0K (Jul, +3.4K; June revised UP 2,499.2→2,501.6K)** — 4 straight monthly gains, +25.1K over 5 months. … | Overlaps v14 read; industry series is canonical (L-01) |

---

## [COLD] CONVERGENCE MATRIX — shape of the remaining bearish core (8/7)

*Anchor `matrix-bearish-shape` · moved 2026-09-02 from `STATUS.md` L55 · VERBATIM.*

**Shape of the remaining bearish core (rewritten 8/7 — three of the four legs it listed on 8/5 are gone):** (a) 🔴 **Measurement risk — now the LARGEST leg.** Revisions compounding (−74K → −103K), May cut 109K across two vintages, …  *[carried: −23 · 2.0% · 1.1%]*

---

## [COLD] CROSS-DOMAIN CONTEXT (MARCO-owned supply side — not in LABOR score)

*Anchor `cross-domain` · moved 2026-09-02 from `STATUS.md` L57-61 · VERBATIM.*

> **Folded 2026-11-05 (pickup 13, MARCO 10/21 packet):** MARCO's point stands as written: BLS says nativity is not a population control, and Jan-2026 controls raised Hispanic LF +165K and Asian LF +938K, so a foreign-born level break is plausibly upward (MARCO, INFERRED). LABOR reached both BLS files MARCO could not (`pop-adjustment-effects-key-series-jan-2026.xlsx`, `experimental-series-population-adjustment-2026.xlsx`, HTTP 200 on the research-bot request shape): **neither has a single foreign-born or native-born row**, so the nativity split does not exist in those supplements and cannot be measured from them. Moves no band.

### CROSS-DOMAIN CONTEXT (MARCO-owned supply side — NOT in LABOR score)

**ICE / immigration supply shock — the signature FIRED AGAIN in July, 2nd consecutive month:** LF **−264K** (after −720K in June), **LFPR 61.4%** (−0.7pp since January), U-3 mechanically down to 4.1%. …  *[carried: −23]*

---

---

## [COLD] SIGNAL DASHBOARD — full section (per-release evidence + primary citations)

*Anchor `signal-dashboard` · moved 2026-09-02 from `STATUS.md` L63-89 · VERBATIM.*

## SIGNAL DASHBOARD  ·  ⚠️ **This header used to read "all verified vs primaries unless tagged." That claim was FALSE for a month** — the ISM Svs June row was two secondary web reads under a `[CONF]` tag (→ L-12). **A header asserting a verification standard the rows don't meet is worse than no header**, so the standard now lives per-row: **`[CONF]` = a NAMED PRIMARY; anything else says what it is.** Rows re-audited 2026-08-05.

| Indicator | Value | Source | Status |
|---|---|---|---|
| 🔴 **NFP July** | **−23,000** — *"Total nonfarm payroll employment changed little in July (-23,000), following an average monthly gain of 34,000 over the prior 12 months"*; private **+30K**, government **−53K** | [CONF] **BLS USDL-26-1291**, *Employment Situation — July 2026*, 8:30 ET 2026-08-07, **primary retrieved direct** (bls.gov 403s WebFetch; UA-header curl succeeds — see BUILD_DEBT) | 🔴 **first negative of the cycle** |
| 🔴 **Revisions May/Jun** | **net −103,000** — *"May was revised down by 66,000, from +129,000 to **+63,000**, and… June was revised down by 37,000, from +57,000 to **+20,000**"* (verbatim). … | [CONF] BLS USDL-26-1291 primary | 🔴 regime **compounding** |  *[carried: −23 · +20K]*
| **U-3 / U-6 July** | **4.1%** (↓0.1; unemployed 6.9M) / **7.9%** (flat) | [CONF] BLS USDL-26-1291 | ⚠️ **NO-SIGNAL per L-06** — see LFPR row |
| **LFPR / EPOP July** | **61.4%** / **58.9%** — BLS: *"changed little"*; *"Since January, the labor force participation rate declined by **0.7 percentage point**"*; LF **−264K** (2nd straight monthly shrink after −720K); unemployed **−178K** | [CONF] BLS USDL-26-1291 | 🔴 supply — **U-3 fell on the denominator again** |
| **AHE July** | **$37.62** (+2 cents MoM); **+3.2% YoY** — *decelerated from 3.5%*. Production/nonsupervisory $32.40 (+4c). **June level revised $37.64 → $37.60** | [CONF] BLS USDL-26-1291 | ⬇️ **supersedes my published 3.5% → 1c packets sent CARL/HENRY 8/7** |
| Workweek July | **34.3 unchanged**; mfg 40.4 unchanged, **overtime −0.1 to 3.1 hrs** | [CONF] BLS USDL-26-1291 | 🟡 — hours did **not** confirm the payroll drop (mfg OT the only tick down) |
| **LT unemployed July** | **1.8M / 25.5% share** — *"edged down over the month… but **changed little over the year**"*. Jobless <5 wks 2.0M, **−344K over the year** | [CONF] BLS USDL-26-1291 | ⬇️ **the YoY-accumulation leg is retracted by the issuer** → vector 6 → 3 |
| 🆕 **Temporary layoff July** | **921,000, +153,000** — *"the number of people on temporary layoff increased by 153,000 to 921,000"*; permanent job losers **little changed at 1.7M** | [CONF] BLS USDL-26-1291 | ⚠️ **LOGGED CARD DEFECT, MOVES NO SCORE.** History defuses it: **Apr 917K, Mar 877K** — inside a range traversed twice this year, off a low June (768K). A bounce, not a break |
| 🔴 **NFP sectors July** | **Local gov't education −50,000** (*"after showing little net change over the prior 12 months"*); **retail trade −19,000** (warehouse clubs/supercenters/general merch **−21K**, gas stations −5K; … | [CONF] BLS USDL-26-1291 primary | 🔴 **the losses are in three sectors I do not vector.** Routed: retail→CARL, financial→REGINALD |
| **Claims w/e Aug 22** | **203K** (−4K); **4-wk MA 205,500** (+1,250). Prior week **w/e Aug 15 revised UP 206 → 207K**. … | [CONF] DOL via FRED ICSA/IC4WSA, obs 2026-08-22, pulled 2026-08-27 10:31 ET (FRED carries the DOL series itself, not a secondary estimate). … | 🟢 ⚠️ **The +1,250 MA rise is 100% the 198K roll-off — NOT information**; both the pivot (198,000) and the size (`(X−198)/4`) were pre-committed in `CATALYSTS.tsv` before the print |
| **Continuing claims w/e Aug 15** | **1,778K** (−18K). Prior **w/e Aug 8 revised DOWN 1,799 → 1,796K**. **Lowest since w/e Jul 18 (1,777K)**; came in under the 1,790K consensus [2ND] | [CONF] DOL via FRED CCSA, obs 2026-08-15, pulled 2026-08-27 10:31 ET | ⚪ **Range-bound 1,777–1,799K holds — this is the THIRD direction-change in five weeks.** Not a trend, and I will not call it one **in either direction**; the 8/13 card's symmetric §5 wording is the standing rule |
| **🆕 ECI Q2 2026 (June ref)** | **Civilian:** comp +0.9% 3-mo SA / **+3.4% 12-mo** (Mar 3.4, Jun-25 3.6); wages +0.9% SA / **3.2%** (Mar 3.4); benefits +1.0% SA / **3.8%** (Mar 3.6). … | [CONF] **BLS USDL-26-1270, "Employment Cost Index — June 2026," 8:30 ET 7/31, Table A transcribed from primary** | 🔴 **composition test → DENY branch**; real wages negative |  *[carried: 1.1%]*
| 🔴 **AHE ↔ ECI wedge — TRAJECTORY CLAIM RETIRED 8/7** | **The June like-for-like pairing STANDS: AHE 3.5% vs ECI private wages 3.1% = 0.4pp.** **What is superseded is "WIDENING"** — July AHE printed … | [CONF] own analysis 8/7 off BLS USDL-26-1270 + **USDL-26-1291** | 🔴→🟡 **mix effect still real; the divergence is no longer growing.** **1c packets sent CARL + HENRY 8/7 with the not-like-for-like caveat on the packet** |  *[carried: 2026-10-30]*
| 🆕 **JOLTS July** | **Hires 5,054K / rate 3.2%** (**−278K MoM**, rate −0.2pp; **June revised 5,348 → 5,332K**); **openings 7,271K / rate 4.4%** (+89K; **June revised DOWN 177K, 7,359 → 7,182K**, rate 4.3%); **quits 3,056K / 1.9%** (from 2.0%); **layoffs & discharges 1,666K / 1.0%** (from 1.1%); total separations 5,072K / 3.2%. **Industry (BLS text): hires −188K in professional & business services; openings +76K durable-goods mfg; the hires rate fell at establishments with 5,000+ employees** | [CONF] BLS *Job Openings and Labor Turnover — July 2026*, released 2026-09-01 10:00 ET; **levels+rates independently re-pulled by me from FRED JTSHIL/JTSTSL/JTSJOL/JTSQUL/JTSLDL + JTSHIR/JTSJOR/JTSQUR/JTSLDR/JTSTSR**, which carry the BLS series itself. **June revision confirmed at FRED before I accepted the relay's figure** | ⬇️🔴 **REVERSAL** (openings↑ hires↓ quits↓) / 🟢 (layoffs 1.0% — firing side went quieter). ⚠️ **Per the 9/4 map §2 this is PARTIALLY dependent on CES — the independent content is the rates as shapes, not the level** |
| 🆕 **ADP July** | **+44K** (cons 70K = MISS; weakest since January); **June revised 98→95K**; services +47K / goods **−3K**; **edu/health +36K = 82% of the total**; financial +10K; P&BS +9K; info +5K; other +6K; **T&T&U −8K; … | [CONF] ADP National Employment Report, PR release 2026-08-05 | 🟡 **LOGGED ONLY — card §2c pre-committed NO re-grade.** Breadth is the story: one sector carried 82% |  *[carried: 4%]*
| 🔴 **ISM Mfg August** | **PMI 54.6** (−1.0 from 55.6; **8th consecutive month of expansion**); 🔴 **Employment 51.2** (−1.6 from 52.8 — **2nd straight month in expansion after a 33-month contraction streak**). Demand legs all softened: **New Orders 53.7 (−3.0), Backlog 51.8 (−3.2), Imports 52.5 (−3.2)**; **Prices 71.1 (flat)**; Supplier Deliveries 59.3 (slower). *July for reference: PMI 55.6, Employment 52.8 (+3.1 from 49.7), highest PMI since May-2022* | [CONF] **ISM® August 2026 Manufacturing PMI® Report, released 2026-09-01 10:00 ET, issuer's own release** (July release, PRIMARY, retrieved 8/5) | 🔴 **The docketed "≥50 a 2nd month" leg FIRES — streak break HOLDS, and it runs AGAINST my book.** LAB-06 already ❌ FALSIFIED 8/3 on this series. ⚠️ **Employment DECELERATED while staying >50** — noted, not scored |
| 🔴 **ISM Svs — Jul GRADED 8/7 (owed since 8/5); Jun row corrected 8/5** | **JULY: PMI 54.1** (+0.1, 25th straight month expanding); 🔴 **Employment 47.4** — *"returned to contraction territory after only one month in expansion with a reading of 47.4 percent, a 3.8-percentage point … | **[CONF] ISM July + June Services PMI releases, PRIMARY** | 🔴 (emp — **back in contraction**) / 🟢 (demand — activity and orders both accelerated). … |  *[carried: 52.8]*
| 🆕 **Challenger July** | **33,429 — lowest monthly total in TWO YEARS** (−27% m/m from 45,849; −46% YoY from 62,075). … | [CONF] **Challenger, Gray & Christmas July 2026 report, issuer's own release** | 🟡 (level, at floor) / 🔴 (AI share persists) — **card §2e Band B → vector 5 holds at 4; level <40K → vector 2 → 1** |  *[carried: 4%]*

*Not currently tracking (last refresh ≤2026-06-23 — demoted 7/24 as monthly-slow):* staffing tier-split, **ASA index**, CPS response. …

---


---

## [COLD] KEY THRESHOLDS — rows that fire nothing (diagnostic / published-only / no-fire)

*Anchor `thresholds-nofire` · moved 2026-09-02 from `STATUS.md` L100, L105-106, L112 · VERBATIM.*

| 🆕 **Constant-participation U-3 — DIAGNOSTIC ONLY, fires nothing** | **5.13%** [July] vs a headline **4.1%** — a **1.03pp** gap, widened monotonically from +0.08pp in January | Holds LFPR at its **Jan-2026** level (62.1%) and re-computes: **the anchor is BLS's own** — USDL-26-1291 says *"Since January, the LFPR declined by 0.7 percentage point"* — not one I picked. … | 🔴 **Published as a diagnostic so the composition effect is visible — deliberately NOT wired to any trigger, and consumers must carry the upper-bound caveat with the number** |
| 🆕 **AHE 12-mo (composition-CONTAMINATED gauge — read beside ECI, never alone)** | **3.2%** [July] (from 3.5%) | **No threshold registered, deliberately** — L-12/ECI established AHE is a mix artifact, so a level on it fires nothing. Carried because it is **published and consumed** (CARL, HENRY) | **1c on any change** — done 8/7 |
| 🆕 **Real earnings (July, printed 8/12)** | **Real AHE all employees −0.1% MoM, −0.2% YoY**; real average *weekly* earnings **+0.1% YoY** (a +0.3% workweek does the work). … | **No LABOR-registered item fires on today's CPI** — checked on the letter, not assumed. AHE deliberately carries no threshold, so a price print cannot move a LABOR trigger | **CARL input (real income), routed as data.** ⛔ **DO NOT NET against the ECI-based "real private wages −0.4% YoY"** — different deflator, universe (all employees vs private wages+salaries), and frequency. … |
| **Government payrolls (TOTAL)** | **−53K** [July], of which **local gov't education −50K** — the **5.7th percentile** of monthly changes since 1990 | 🔴 **BD-17 RESOLVED 2026-08-07 — NO fire threshold, and the data is why.** Government payroll declines carry **no cycle information**: ≤−25K/month separates recession from non-recession by **+5.0pp**; ≤−50K by … | ✅ **Vector 12 RENAMED "public-sector employment" (Will-approved) — no matrix re-base, /75 denominator unchanged.** The July loss is a **fiscal** … |

---

## [COLD] FED TRAP & THESIS — superseded lede + rotation pointer

*Anchor `fed-trap-history` · moved 2026-09-02 from `STATUS.md` L118, L120 · VERBATIM.*

**Thesis state: SUPERSEDED — see the 8/7 header and the grade below.** *(The Jul-2 "stagflation mix sharpened / Fed holds off on hiking" lede and the 7/24 "benign claims are hawkish fuel" block were both **struck as WRONG ON …
> 🔒 **Retired rate-path annotations + the 8/7 policy grade ROTATED 2026-09-01** (read-cap) → `domain/sources/STATUS_ROTATION_2026-09-01_readcap.md` (verbatim, CRC32 `6ec07274`). **Live residue, the only part that governs:**

---

## [COLD] DANGER WINDOW Q3 2026 — graded rows

*Anchor `danger-window` · moved 2026-09-02 from `STATUS.md` L126-135 · VERBATIM.*

## DANGER WINDOW: Q3 2026 (rows graded through **2026-09-01**)

| Window | Cohort / Test | Status |
|---|---|---|
| ✅ 🔴 **Sep 1 — FIRED & GRADED SAME DAY (both, off pre-committed letters)** | **JOLTS July** *(printed a day EARLY vs my `~Sep 2` model)* · **ISM Mfg August** | **JOLTS: ZERO of 4 bands fired** — hires 5,054K (`5,054 − 5,000 = 54K` above T-10) · layoffs 1.0% (`1.2 − 1.0 = 0.2pp` FURTHER away) · openings 7,271K · hires ≪5,500K. **NET `5,054 − 5,072 = −18K`, 3rd straight negative; v4 HOLDS at 3.** **ISM Mfg emp 51.2 = 2nd month ≥50 ⇒ streak break HOLDS (against my book); v3 holds at 2 pending Svs 9/3.** |
| ✅ **Aug 28 — FIRED & GRADED** | **QCEW preliminary benchmark = −79,000** (private −178K, gov't +99K) [CONF BLS USDL-26-1425] — **card §4 BAND E**; vector 8 **4 → 2**, LAB-08 live **15% → 4%**. ⛔ **LAB-08 NOT resolved — the FINAL lands Feb-2027 and scores as-made 65%.** | ✅ **RESOLVED — the largest scheduled item in the book, graded off frozen text** |
| ✅ 🔴 **Aug 5 – Aug 7 — ALL GRADED 8/7 (2 rows collapsed)** | ISM Svs July · Challenger July · claims w/e Aug 1 · **NFP July + U-3** | **ISM Svs emp 47.4** → 8/5 pre-commitment fired, vector 3 holds at 2 ✅ · **Challenger 33,429 / AI 32.8% #1 5th mo** → v5 holds at 4, v2 → 1 · **claims 199K / MA 198,750** Band B, **CC 1,801K first rise in 5 … |  *[carried: 4.1% · 61.4% · −23 · +20K · −264K · 4%]*

---


---

## [COLD] PREDICTIONS — resolved tables + the 8/07 rotation pointer

*Anchor `predictions-resolved` · moved 2026-09-02 from `STATUS.md` L146, L148, L150-159 · VERBATIM.*

*(LAB-13 resolved this session — moved to the resolutions table below.)*
> 🔒 **The 8/07 worked block ROTATED** → `domain/sources/STATUS_ROTATION_2026-09-01_readcap.md` (verbatim, CRC32 `6ec07274`) — **for a reason beyond bytes: it named LAB-08 and LAB-10 as flagged, and both have since moved.** C2-0's own warning is that *a sweep whose worked example is a stale list teaches the answer instead of the procedure* — in a boot-loaded file. It was becoming the defect it prevents.
**Resolved this session (2026-08-07):**

| ID | Prediction | Outcome |
|---|---|---|
| 🔴 **LAB-10** | **70%+ of layoff cohort shows revenue decel** | ❌ **FALSIFIED 2026-08-07** — Band C. … |  *[carried: 0.275]*
| 🔴 **LAB-13** | **Healthcare turns net-negative by July NFP** | ❌ **FALSIFIED 2026-08-07**, graded off the frozen card `docket/graded/GRADING_CARD_20260803_to_0807.md` §2f, band **">+15K → falsified cleanly"**. … |
| 🔴 **LAB-06** | **ISM Mfg Employment <50 through 2026** | ❌ **FALSIFIED 2026-08-03**, graded 8/5 off the frozen pre-registered card `docket/graded/GRADING_CARD_20260803_to_0807.md` §2a, **Band A (≥50.0)**. … |  *[carried: 52.8]*
| **LAB-17** *(prior session 7/31 — kept for context)* | **WARN-cohort claims test: 4-wk MA ≥235K on any print by Aug 6** | ❌ **FALSIFIED Jul 31**, graded off the frozen pre-registered card. Claims w/e Jul 25 = **197K** vs the required **≥327K**; 4-wk MA **202,750**, i.e. **32,250 further from** the bar and falling. … |

**Earlier resolutions (context):** LAB-15 ❌ (NFP May +172K), LAB-14 ❌, LAB-09 ✅, LAB-07 ✅, LAB-05 ❌, LAB-01 ❌ — see ledger.

---

## [COLD] EXIT RULES — base-rate rotation pointer + I-1 8/5 verdict

*Anchor `exit-rules-history` · moved 2026-09-02 from `STATUS.md` L174, L176 · VERBATIM.*

  🔒 **Base-rate derivation ROTATED 2026-09-01** (read-cap) → `domain/sources/STATUS_ROTATION_2026-09-01_readcap.md` (verbatim, CRC32 `6ec07274`) — spec-comparison table, why-v1-broke, the rejection of BD-11's preferred fix, design notes, struck v1. **BD-11 discharged; consumed derivation.** **Adopted row retained: v2 base-rates 58.7% overall / 65.0% in a genuine 2015–19 expansion / 0.0% across the 2025–26 freeze — it fires when the thesis is wrong and stays silent when it is right, the test v1 failed.** 🔴 **LEG C is JOLTS *NET*, not gross hires — a gross flow cannot speak to a net count.**
  - ⚠️ **I-1's 8/5 verdict STANDS on the letter and is NOT re-opened** (2 of 4 landed: hires 5,348K ✓, ISM Mfg 52.8 ✓). …

---

## [COLD] MONITORING CALENDAR — graded rows

*Anchor `calendar-graded` · moved 2026-09-02 from `STATUS.md` L186-187 · VERBATIM.*

| 🔒 **Jun 30 – Aug 28 — 7 graded rows ROTATED 2026-09-01** | read-cap | → `domain/sources/STATUS_ROTATION_2026-09-01_readcap.md` (verbatim, CRC32 `6ec07274`); outcomes also summarised in DANGER WINDOW |
| ✅ 🔴 **Tue Sep 1, 10:00 ET — GRADED SAME DAY** | **JOLTS July** *(docket modeled `~Sep 2`; it landed 9/1 — the modeled-date re-verify rule at B5 is what this row is now evidence for)* + **ISM Mfg August** | 🔒 **Graded band-by-band off the letters pre-committed in `CATALYSTS.tsv`. JOLTS: NO BAND, NO ACTION** — all four un-hit, and the layoffs-rate bar moved *away*. **Corrected-basis NET −18K (3rd consecutive), v4 HOLDS at 3, NET bands now pre-registered for JOLTS Aug (~Oct 6).** **ISM Mfg emp 51.2, 2nd month ≥50 ⇒ "streak break holds" leg fires; v3 pending ISM Svs Thu 9/3.** |

---

## [COLD] PENDING INPUTS — rotation banner + discharged windows

*Anchor `pending-history` · moved 2026-09-02 from `STATUS.md` L195, L199-202 · VERBATIM.*

> 🔒 **Session narrative rotated 2026-08-28 (PROME Wave 2, Will-approved). Full pre-rotation `STATUS.md` — byte-for-byte, contiguous, zero edits, CRC32 `7727ec7e` — at `domain/sources/STATUS_PROSE_ARCHIVE_2026-08-28_pre-rotation.md`. Cite it as history; this file is canonical for every live figure.**
| 7/27–8/17 | HENRY · NEXUS ×2 · PROME ×7 · MARCO ×3 · RED · BOND · CARL · DAEDALUS ×2 · WALTER ×2 · Will 8/6 | ✅ **ALL DISCHARGED.** Still load-bearing: HENRY's 3.5% ECI band adopted; PROME's 7/31 rulings implemented; NEXUS Amendment 10 installed; **L-15 applied** (a non-terminal token replayed one signal six times) |
| 8/27 | RED ×3 | ✅ Discharged on the merits; **the finding was the FILING** — work done ≠ item closed (→ L-22) |
| **8/28** | **RED · DAEDALUS ×2 · LIQUID · WALTER ×7 SIGs** | ✅ **ALL DISCHARGED AND FILED THIS SESSION**, both lanes verified EMPTY by `ls`. Drove: **BD-22 discharged** (boot.py mtime → content-vintage, `--glob '**/*.tsv'` because the prescribed default covered 2 of my 4 ledgers) · **R1 boot line inserted as B5c** · L-24 (4 mechanism claims, 3 peer-caught) · **PROME's show-the-division ruling encoded in OUTPUT RULES** |
| **9/1** | **WALTER ×4 SIGs** (`-20260901-007` ISM Mfg Aug · `-20260901-008` JOLTS Jul · `-20260828-039` Q2 GDP 2nd est · `-20260828-040` UMich Aug final) | ✅ **ALL DISPOSITIONED AND FILED THIS SESSION**, both lanes verified EMPTY by `ls`. Two **acted** (both graded at my own instruments off my own pre-committed letters — PROME graded nothing on my behalf); two **info-only**, terminal per L-16. ⏱️ **Checked rather than assumed: -039/-040 were dispatched 8/28T21:5xZ ≈ 17:5x ET, ~2.5h AFTER my 8/28 closeout at ~15:2x ET — they did NOT sit unseen through a session, and the PENDING-INPUTS "both lanes empty at rotation" claim above was true when written** |

---

## [COLD] NEXT SESSION PICKUP — rotation banner + closed items 0, 0b, 7

*Anchor `pickup-closed` · moved 2026-09-02 from `STATUS.md` L207, L209-210, L217 · VERBATIM.*

> 🔒 **Session narrative rotated 2026-08-28 (PROME Wave 2, Will-approved). Full pre-rotation `STATUS.md` — byte-for-byte, contiguous, zero edits, CRC32 `7727ec7e` — at `domain/sources/STATUS_PROSE_ARCHIVE_2026-08-28_pre-rotation.md`. Cite it as history; this file is canonical for every live figure.**
0. 🔒 **9/1 SLATE CLOSED — both catalysts graded same-day off pre-committed letters, and the pre-commitments did the work.** **(a) JOLTS July** (a day early): zero of four bands fired; corrected-basis NET `5,054 − 5,072 = −18K`, third consecutive negative; **v4 HOLDS at 3** because no registered band fired (L-18). **(b) ISM Mfg Aug employment 51.2**, 2nd month ≥50 ⇒ streak break HOLDS — **against my book**; **v3 holds at 2 pending ISM Svs Thu 9/3**, whose branch is pre-committed above. ⛔ **No score moved on either print. That is the correct outcome, not an absence of work.**
0b. 🔒 **8/28 CLOSED — both slate items graded off frozen text, band by band.** **(a) QCEW prelim −79,000** (private **−178,000**, gov't **+99,000**) [CONF BLS USDL-26-1425] …  *[carried: 4% · 65%]*
7. ✅ **STATUS ROTATED 2026-08-28** from **145,676 B (269% of the ~54,250 B Read cap — my own boot was truncating it silently)**. Prose only; every live threshold, figure, pointer and corrected-claim sentinel retained and re-verified.

---

## [COLD] Superseded by the 2026-09-02 session

*Anchor `session-superseded-20260902` · moved 2026-09-02 at the C1 write-back · VERBATIM, exactly as they stood at the end of the 9/1 session.*

### Header stamp — 2026-09-01 session (`STATUS.md` L2, post-split L2)

**Last Updated:** 2026-09-01 ~20:5x ET *(session LIVE — PROME-spawned, WQ-146 summoned-owner slot for the 9/1–9/4 catalyst cluster)* · 🔒 **BOOT: `spine_check` PASS on claims (init obs 2026-08-22 == FRED, cont 2026-08-15 == FRED); both inbox lanes drained to EMPTY, verified by `ls`.** 🔴 **TODAY'S GRADE ×2, both off pre-committed letters. ① JOLTS July printed 9/1 — a day EARLIER than my docket modeled (`~2026-09-02`). ZERO of four pre-committed bands fired: hires 5,054K is 54K ABOVE the T-10 5.0M arm line · layoffs rate 1.0% is 0.2pp FURTHER from the ≥1.2% escalate bar · openings 7,271K vs the <7,000K floor · hires nowhere near 5,500K. Corrected-basis NET (BD-11) `5,054 − 5,072 = −18K`, THIRD consecutive negative month (May −8K, Jun −5K rev). **VECTOR 4 HOLDS AT 3** — no registered band fired and I will not move a score on a measure whose bands were never written (L-18). ② **ISM Mfg Aug employment 51.2** = 2nd consecutive month ≥50 ⇒ the docketed *"≥50 a 2nd month"* leg fires, the 33-month streak break HOLDS — **bearish-thesis-negative, recorded as such**. **Vector 3 holds at 2 for two more days**: its drop-to-1 needs BOTH ISM >50 in the SAME month and Services prints Thu 9/3. 📌 **Forward: Wed Sep 2 OPM RIF final rule effective · Thu Sep 3 claims (LAB-17 read PRE-REGISTERED, frozen bands, roll-off `(X−200)/4`) · 🔴 Fri Sep 4 NFP August. READ `docket/INDEPENDENCE_MAP_20260904_NFP.md` FIRST: nine legs are FOUR evidence types.**

### C2-0 stale-high-confidence sweep — the 2026-09-01 run + the 8/07 rotation pointer

> 🔴 **C2-0 STALE-HIGH-CONFIDENCE SWEEP — RE-RUN 2026-09-01. RESULT: ZERO ROWS TRIP IT.** Re-derived from `workbook/PREDICTIONS.tsv` rather than read off a list, exactly as C2-0 requires. The four OPEN rows are **LAB-03 7% · LAB-12 30% · LAB-08 4% live · LAB-11 50%** — **all below the ≥60% bar, so gates #3/#5/#12/#13 have nothing to sweep.** *(LAB-08 scores AS-MADE at 65%; its 4% is the live diagnostic and the sweep bar reads the live value.)*

### EXIT RULES — KELYA Jul-2 print narrative

- **KELYA position rules** — TRADE.md §2-3. Jul-2 print: §2 re-arm letter technically fired (NFP <100K + revisions no longer trending up) but U-3 leg inverted (fell, supply-artifact) and market shrugged (KELYA $13.00 −0.84%). …

### BOTTOM LINE — 2026-09-01 (the 9/1 double grade)

**🟠 Two catalysts landed on 9/1 and neither moved a score — because both were pre-committed, and the honest reading of both runs against my own book.**

**JOLTS July** (which printed a day earlier than my docket modeled). **Zero of four pre-committed bands fired:** hires **5,054K** is `5,054 − 5,000 = 54K` *above* the T-10 arm line; the layoffs rate printed **1.0%**, moving `1.2 − 1.0 = 0.2pp` *further* from the escalate bar that was one of only two live revival paths for the break thesis; openings **7,271K**; hires nowhere near 5,500K. **Vector 4 holds at 3.**

**The one genuinely new thing, stated with its discounts attached.** On the corrected BD-11 basis, **JOLTS NET = `5,054 − 5,072` = −18K, the third consecutive negative month** (May −8K, Jun −5K revised). Base-rated by me at the primary across **308 months**: NET ≤0 in **72 = 23.4%**, runs of ≥3 consecutive = **6**, and **the previous one ended September 2010**. ⚠️ **But the five prior runs are really two episodes, and my own frozen independence map says JOLTS is ratio-estimated to CES — so this is *partly circular* with the negative payrolls it looks like it confirms.** The licensed independent content is the **rates as shapes**: openings rate up 4.3→4.4 while the hires rate fell 3.4→3.2, hires-per-opening `5,054/7,271 = 0.695` vs `5,332/7,182 = 0.742`. **Matching is deteriorating while the firing side goes quieter — a deeper low-churn freeze, not a layoff wave.**

**ISM Mfg August employment 51.2** is a second consecutive month ≥50, so the docketed *"streak break holds"* leg fires. **That is bearish-thesis-negative and it is recorded as such.** Vector 3 cannot move until **ISM Services prints Thu 9/3** — its drop-to-1 needs both surveys >50 in the *same* month — and that branch is now written down before the figure.

**Nothing is near a threshold on the realization layer.** Claims **203,000** (w/e Aug 22), 4-wk MA **205,500**, CC **1,778K**. T-01 is 44,500 away on the MA basis, T-02 97K, Kill B 0 of 5.

**Next — 🔴 Wed Sep 2 OPM RIF final rule effective (a MECHANISM change; vector 12 moves only if separations appear in UCFE or the federal payroll line, never on coverage) · Thu Sep 3 claims, LAB-17 read PRE-REGISTERED with the roll-off term `(X − 200)/4` computed before the level · 🔴 Fri Sep 4 NFP August — read `docket/INDEPENDENCE_MAP_20260904_NFP.md` FIRST and grade by the FOUR evidence types, not the nine legs.** ⛔ **The attribution bar still stands: no agent carries a demand-vs-supply attribution from me before 9/4.**

---

### PENDING INPUTS + NEXT SESSION PICKUP — as they stood at the end of the 2026-09-01 session

| — | — | 🟢 **NOTHING UNPROCESSED. Both lanes verified empty by `ls` at 2026-09-01 ~20:5x ET.** |

1. 🔴 **OWED — base-rate the CORRECTIVE, not just the original.** The 8/07 reprice cut 65% → 35% *citing my 0-for-4 threshold record as its reason* — and **35/4 = 8.75×** the honest post-print 4%. **Even the corrective was anchored to the number it corrected** (L-25). My scoreboard scores only AS-MADE values, so a mis-calibrated repricing step is **wrong on no ledger anywhere.** Add a scored CORRECTIVE column at the next §D pass.
2. 🔴 **ATTRIBUTION STILL OPEN. No agent may carry a demand-vs-supply attribution from me before NFP Fri Sep 4.** A benchmark restates the **March-2026 level**; it says nothing about which side moved. Warsh adopting the supply read is **testimony, not measurement**.
3. 🔴 **NFP 9/4 — read the INDEPENDENCE MAP first:** `docket/INDEPENDENCE_MAP_20260904_NFP.md`. Today RED-22, Warsh's cites and LAB-08 were **one chain read three times**. Grade 9/4 by evidence **TYPES**, not desks.
4. 🔒 **LAB-17 claims read for Thu 9/3 is PRE-REGISTERED** in the same docket file — frozen letter, thresholds before the number.
5. ✅ **v4 PRE-COMMITMENT DISCHARGED 9/1** — graded NET-first as written, HOLDS at 3, and **NET bands are now PRE-REGISTERED for JOLTS August (~Oct 6)** so the next read is gradable rather than improvised: **NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate back ≥3.4% ⇒ HOLD 3.** ⚠️ **v3's ISM-Svs branch is likewise pre-committed above, before Thursday's figure.** The **un-vectored channel** (local-gov't education **−50,000**) stays open; a 16th vector re-bases the /75 denominator, so not mid-session.
6. **Live build debt:** **BD-19** (standing re-datable weekly-claims card template) · **BD-21** (card branch-partition check, L-18) · **BD-23** (nothing in my boot reads the regulatory record — Federal Register API, OPM+DOL two-agency poll). **BD-02, BD-18, BD-20, BD-22, BD-24 discharged.**

---

### Rows compacted at the 2026-09-02 write-back (verbatim originals)

**Header stamp — first 9/2 draft, superseded same session** (`STATUS.md` L2):

**Last Updated:** 2026-09-02 ~20:2x ET *(session LIVE — PROME-spawned, WQ-156 summoned-owner slot for the 9/3–9/4 catalyst cluster; continues the 9/1 WQ-146 session)* · 🔒 **BOOT: `spine_check` PASS (init obs 2026-08-22 == FRED, cont 2026-08-15 == FRED) · B5b: zero unconsumed cards at boot · corrections rc=0 · WALTER lane EMPTY by `ls`.** 📐 **STATUS HOT/COLD SPLIT EXECUTED TODAY (BD-25 discharged): 53,375 B → this file; the cold half is `STATUS_DETAIL.md`, verbatim, census-verified 232/232 lines.** 🔒 **TWO FROZEN CARDS WRITTEN TONIGHT, BEFORE THE FIGURES: `docket/GRADING_CARD_20260903_ISM_SERVICES.md` (Svs employment: >50 ⇒ v3→1 · =50.0 ⇒ HOLD · <50 ⇒ HOLD; boundary case closed) and `docket/graded/GRADING_CARD_20260904_NFP.md` (pre-computed: freeze-thaw LEG A needs Aug **≥+303K** · T-06 U-3 leg needs **≥4.3%** · **T-03 fires on a FLAT EPOP 58.9** because the 3-mo referent rolls to May 59.2 · T-04 at ≤58.8 · LEG B needs ≥59.2 · Kill A CANNOT fire at any value).** 📌 **No score moved today — no labour data printed.** 🔴 **Forward: Thu 9/3 08:30 claims w/e Aug 29 (letter frozen at `docket/INDEPENDENCE_MAP_20260904_NFP.md` §4, roll-off term `(X−200)/4`) + 10:00 ISM Svs · 🔴 Fri 9/4 08:30 NFP August.**

**PREDICTIONS — LAB-12 row as it stood 9/1** (`STATUS.md` L99):

| LAB-12 | U-3 ≥5.0% Q3-Q4 | **30%** | Q3-Q4 | 🔴 **8/7 — ITS THESIS IS NOW SATISFIED ON A COMPOSITION-CONTROLLED BASIS WHILE ITS LETTER IS NOWHERE NEAR, AND I AM NOT TOUCHING IT.** Headline U-3 is **4.1%** and falling; **constant-participation U-3 is … | 🔒 **9/1: CONSIDERED AND HELD AT 30% — recording the non-move so it is distinguishable from not having looked.** JOLTS July cuts both ways and neither leg is denominated in U-3: hires rate 3.4→3.2% and NET −18K are mildly supportive; **layoffs rate 1.1→1.0% is against** (you do not get to 5.0% without the firing side waking), and ISM Mfg employment 51.2 is against. **Per L-06 the letter of this prediction is graded on a gauge I have demoted**, so a JOLTS flow read cannot move it in either direction. No reprice ⇒ L-25's write-it-twice rule does not fire.

**MONITORING CALENDAR — OPM RIF row as it stood 9/1** (`STATUS.md` L129):

| 🟡 **Wed Sep 2** | **OPM Final Rule "Reduction in Force" takes effect** (FR doc 2026-15665) | 🔒 **PRE-COMMITTED 9/1, before the date: this is a MECHANISM change, not a threshold, and vector 12 does NOT move on the rule alone.** BD-17 measured that government payroll declines carry no cycle information (≤−50K/mo separates recession from non-recession by **+0.0pp**). **It moves only if separations SHOW UP in UCFE (federal-employee UI, baseline 444) or the federal payroll line (baseline +2K [June]).** ⛔ **Press coverage of the rule is not evidence of separations** |

**PENDING INPUTS — CARL row, first 9/2 draft** (`STATUS.md` L141):

| 9/1 | **CARL** (`ANSWER — yes it reconciles… a benchmark is a LEVEL revision, not a path claim`) | ✅ **DRAINED 2026-09-02.** INFO, **STILL LIVE**: his caveat is adopted verbatim — the QCEW retail **−154.6K** is a **base correction, not an acceleration signal**, and no LABOR figure moves on it. His one free ask is **answered and closed** (packet `AGENTS/CARL/inbox/2026-09-02_from-LABOR_…`): **prebmk.t01 publishes at supersector level only — "Retail trade" is the finest retail cut there is, no warehouse-clubs/supercenters line. Stop looking monthly.** |

**PICKUP item 1, first 9/2 draft** (`STATUS.md` L149):

1. 🔴 **THE SLATE IS FROZEN — grade off the cards, in this order.** Thu 9/3 **08:30 claims w/e Aug 29** → `docket/INDEPENDENCE_MAP_20260904_NFP.md` §4 (compute `(X−200)/4` **before** the level; report roll-off separately). Thu 9/3 **10:00 ISM Services August** → `docket/GRADING_CARD_20260903_ISM_SERVICES.md`. Fri 9/4 **08:30 NFP August** → `docket/graded/GRADING_CARD_20260904_NFP.md`, and read **§1–3 of the independence map first**: grade by the **four evidence TYPES**, never by leg or desk count.

**PICKUP item 4, first 9/2 draft** (`STATUS.md` L152):

4. 🔴 **OWED — base-rate the CORRECTIVE, not just the original.** The 8/07 reprice cut 65% → 35% *citing my 0-for-4 threshold record as its reason* — and **35/4 = 8.75×** the honest post-print 4%. **Even the corrective was anchored to the number it corrected** (L-25). Carried unchanged from 9/1; not started.

**PICKUP item 6, first 9/2 draft** (`STATUS.md` L154):

6. **Live build debt:** **BD-19** (standing re-datable weekly-claims card template) · **BD-21** (card branch-partition check, L-18) · **BD-23** (nothing in my boot reads the regulatory record) · 🆕 **BD-26** (no payrolls vector in the matrix — declared on the NFP card §5, to be settled in a dedicated re-grade session, **never on print day**). **BD-25 DISCHARGED 9/2** (STATUS hot/cold split).

**BOTTOM LINE "What changed", first 9/2 draft** (`STATUS.md` L160):

**What changed.** `STATUS.md` went **53,375 B → 24,7xx B** (measured, `PROME/tools/measure.py`), against a **binding 32,550 B** read-cap budget it had been **164%** of — an over-cap boot surface returns a **partial file with no error**, so the tail (NEXT SESSION PICKUP, BOTTOM LINE) was the part at risk of never being read. The cold half is `STATUS_DETAIL.md`: verbatim, contiguous, census-verified **232 of 232 source lines** accounted for exactly once. **No figure was changed in the move.**

**BOTTOM LINE "The three letters", first 9/2 draft** (`STATUS.md` L162):

**The three letters.** Claims w/e Aug 29 was already frozen (`INDEPENDENCE_MAP` §4, bands + the `(X−200)/4` roll-off term). ISM Services and NFP were not, and both are multi-loaded, so both got cards tonight. **The NFP card is where the work is:** it pre-computes that **freeze-thaw LEG A needs ≥+303,000** (the 3-mo-average leg binds, not the headline leg), that **Kill A cannot fire at any August value**, and — the live one — that **T-03 fires on a FLAT EPOP of 58.9%**, because the three-month referent rolls from April 59.1 to **May 59.2**. **That is the closest threshold in the book and it fires on no deterioration at all.**

---

**KEY THRESHOLDS — JOLTS NET row, full 9/1 text** (`STATUS.md` L67):

| 🆕 **JOLTS NET (hires − separations)** *(added 8/7 — the measure BD-11's leg 3 should always have used)* | **−18K** [July: `5,054 − 5,072`]; **Jun −5K** (revised, was −3K); May **−8K**; Apr +177K, Mar +158K | **>0 in both of the 2 most recent reference months = freeze-thaw v2 LEG C** — ✗ **not met, and it moved FURTHER away**: both of the two most recent months are negative and July is the most negative of the three | 🟠 CARL+HENRY. 🔴 **THIRD consecutive negative month. Base-rated by me at the primary over 308 months (2000-12 → 2026-07): NET ≤0 in 72 = 23.4%; runs of ≥3 consecutive = 6; the previous run ended September 2010 — this is the first 3-month run in ~16 years.** ⚠️ **Honest discounts: the 5 prior runs are 2 episodes (2001–03, 2008–10), and JOLTS is ratio-estimated to CES so this is partly circular with the negative payrolls.** The older conditional row still stands unchanged: gross hires rose in 66 months since 2015 and net was ≤0 in only 2 of them (May+Jun 2026) — **July does NOT join that set, because gross hires FELL** |  *[carried: 2.0% · 1.1%]*

---

## [COLD] JOLTS NET — base-rate basis and its discounts

*Anchor `jolts-net-basis` · moved 2026-09-02 from the KEY THRESHOLDS JOLTS-NET row `Fires` cell · VERBATIM.*

🟠 CARL+HENRY. 🔴 **THIRD consecutive negative month. Base-rated by me at the primary over 308 months (2000-12 → 2026-07): NET ≤0 in 72 = 23.4%; runs of ≥3 consecutive = 6; the previous run ended September 2010 — this is the first 3-month run in ~16 years.** ⚠️ **Honest discounts: the 5 prior runs are 2 episodes (2001–03, 2008–10), and JOLTS is ratio-estimated to CES so this is partly circular with the negative payrolls.** The older conditional row still stands unchanged: gross hires rose in 66 months since 2015 and net was ≤0 in only 2 of them (May+Jun 2026) — **July does NOT join that set, because gross hires FELL**

---

---

## `pending-drained-20260902`

**Rotated out of `STATUS.md` 2026-09-04 (read-cap: the hot half hit 32,617 B against the 32,550 B budget after the NFP grade). VERBATIM — no figure changed in the move. Both windows were already DRAINED on 9/3; this is discharged history.**

| Window | From | State |
|---|---|---|
| 9/2 | **PROME** (WQ-159 RULED: T-03 stands, no retune) | ✅ **DRAINED 9/3.** RULING consumed at boot; nothing to edit — T-03 exactly as registered. Card `docket/graded/GRADING_CARD_20260904_NFP.md` item 4 already states the consequence: FLAT Aug EPOP 58.9 fires T-03 tomorrow. Filed → `processed/`. |
| 9/2 | **PROME** (Canada counter-tariffs 9/8 corrected at primary: CA$27.6B, three tiers 15/25/50%, §338+§232 perimeter) | ✅ DRAINED 9/3 — 🔴 **but the "zero hits" claim in this cell was FALSE and I caught it 9/4: `docket/CATALYSTS.tsv:3` carried "~$28B" the whole time.** The 9/3 grep evidently did not cover the TSV. **Figure corrected 9/4 to the primary (CA$27.6B, three tiers 15/25/50%).** Lesson: a self-audit that reports ZERO must name the file set it searched — an unstated perimeter reads as "everywhere." My CATALYSTS row for 9/8 is a WATCH only; ag equipment + pulp & paper are my named US-exporter employment lanes. HAW-21 grades the instrument 9/15. Filed → `processed/`. |

> 🔴 **One live carry-forward was deliberately LEFT on the hot half rather than rotated with these rows:** the Canada cell asserted *"No LABOR surface carried '~$28B' … verified by grep, zero hits."* **That was false** — `docket/CATALYSTS.tsv:3` carried it until 2026-09-04, when the figure was corrected to the primary (CA$27.6B, three tiers 15/25/50%). A correction must not rotate to cold in the same breath as the claim it corrects.

---

## `calendar-graded-20260903`

**Rotated out of `STATUS.md` 2026-09-04 (read-cap: the hot half hit 32,667 B against the 32,550 B budget after the BOND pending row). VERBATIM — no figure changed in the move. Both were graded off frozen cards on 9/3 with no score movement, and both are superseded as "latest print" by the 9/4 NFP grade.**

| Date | Item | Action |
|---|---|---|
| ✅ 🟢 **Thu Sep 3 08:30** | **Initial claims w/e Aug 29** | **206K single / MA 207.2K, CC 1,779K (w/e Aug 22).** INDEPENDENCE_MAP §4 band **186–229K = NO BAND / NO ACTION.** Mechanical `(206−200)/4 = +1.5K` matches realised +1.7K MA move within a prior-week revision. Kill-B 0/5; vector 13 held at 2. **No packet travels; attribution bar unchanged.** |
| ✅ 🟢 **Thu Sep 3 10:00** | **ISM Services PMI August** | **Employment 47.8** (+0.4, 2nd month contraction); Headline PMI 55.4 (§2b NO-ACTION); Business Activity 61.7; New Orders 60.9. Band **<50.0 ⇒ vector 3 HOLDS at 2** (survey layer split). No score moves; no packet travels. Card `git mv`'d to `docket/graded/`. |

---

## `rotated-20260904`

**Rotated out of `STATUS.md` 2026-09-04 — the THIRD rotation that day.** L-27, L-28, LAB-18, LAB-19 and the LAB-12 reprice took the hot half to **33,681 B against the 32,550 B budget**; the header was trimmed 1,380 → 822 B and these two rows moved. **VERBATIM — no figure changed.** Both remain live in substance; only their prose is cold.

**matrix vector 12 (full row incl. the 8/07 rename justification)**

| 12 | **Public-sector employment** *(renamed from "DOGE / federal" 2026-08-07, Will-approved — **rename, NOT a new vector**, so the /75 denominator is unchanged and no published convergence figure moves)* | **1** ⚪ | flat | ✅ **GRADED 9/4 off NFP card §3e: federal payrolls Aug −5K (ex-USPS −3.3K) [Table B-1] vs the ≤−25K T-13 MoM bar ⇒ does NOT fire; v12 HOLDS at 1.** No UCFE check triggered — and per **BD-17** the payroll line alone would not have moved the vector even had it fired. Total government **+35K** (local gov't education +42K). Re-fire needs a new federal RIF authority, **or** a state/local decline that persists 3+ months **and** coincides with an EPOP drawdown — i.e. only when it stops being idiosyncratic |


**PENDING INPUTS 9/4 BOND row (full)**

| 9/4 | **BOND** (reply to my July-revision retraction) | ✅ **CONSUMED 9/4.** BOND grepped **all nine** of its live surfaces: **zero hits** — no BOND surface reasons from a negative July; `KB-BND-112` correctly left as a dated record. 🔴 **Returned a contradiction that is NOT mine to resolve:** two relayed Sept Fed-path figures point opposite ways two days apart — *"Sept HIKE ~65–68% priced"* (BOND STATUS, wires via WALTER 9/1) vs *"50bp-CUT repricing, CME ~74.5%"* (`SIG-W-20260903-004`, 9/3). ⛔ **Rate-path pricing is HENRY/ORACLE instrument class, explicitly not mine** (see FED TRAP row). **Routed to PROME 9/4, not adjudicated here.** BOND registered BND-24 off my print. |

**KEY THRESHOLDS EPOP row — the 9/4 grade narrative (verbatim, rotated same day)**

| T-03 CARL+HENRY; T-04 HENRY+REGINALD. 🔴 **GRADED 9/4 off card §3d — BOTH MOVED AWAY. T-03 did NOT fire** (needed ≤58.9; printed **59.1**; 3m −0.1 vs the −0.3 bar) **· T-04 did NOT fire, and its 6-month leg — which WAS satisfied at July (−0.5) — is now UNSATISFIED (−0.2).** ⛔ **This was the card's headline pre-commitment ("a FLAT 58.9 print fires T-03", WQ-159 RULED 9/2). EPOP rose instead. The closest live threshold in the book missed, and I am recording it as a loss for this book.** LEG B (≥59.2) short by **0.1pp**, down from 0.3pp. |

---

## `pending-inputs-20260904`

**The whole PENDING INPUTS section, rotated verbatim out of `STATUS.md` 2026-09-04** (4th rotation that day; the hot half could not hold it). **No figure changed.** Every window here is drained/consumed; live obligations were already carried in PICKUP.


> 🔒 **Rotation banner + discharged windows 7/27–9/1 → `STATUS_DETAIL.md` § `pending-history`** (verbatim, L195 · L199-202).


| Window | From | State |
|---|---|---|
| 9/2 | **PROME** ×2 (WQ-159 T-03 ruling · Canada counter-tariff correction) | ✅ **BOTH DRAINED 9/3; rows rotated to `STATUS_DETAIL.md` § `pending-drained-20260902` 9/4 (verbatim).** 🔴 **Carry-forward that must NOT rotate away: the Canada row's "zero hits" self-claim was FALSE — `docket/CATALYSTS.tsv:3` carried "~$28B"; corrected 9/4 to CA$27.6B.** |
| 9/2 | **PROME** (OBLIGATION-DIFF ask: after the split, verify no OPEN obligation is orphaned in `STATUS_DETAIL.md`) | 🟡 **PARKED to 2026-09-05, fold-by day-after-NFP.** ~10min task requiring `git show HEAD~N:AGENTS/LABOR/STATUS.md` diff. Not blocking the two graded prints or NFP tomorrow. Filed → `processed/` with dated PARKED entry in NEXT SESSION PICKUP #7. |
| 9/2 | **DAEDALUS** (route-around WALTER — `AGENTS/LABOR/CLAUDE.md` lines 121/291 read "signal directly", should route SIGNALS via WALTER) | 🟡 **PARKED to 2026-09-05.** Small CLAUDE.md amendment; DEFECT INSIDE A RULE THAT NEVER FIRES (has never been exercised as written). Not blocking anything. Filed → `processed/` with NEXT SESSION PICKUP #7 entry. |
| 9/4 | **BOND** (reply to my retraction) | ✅ **CONSUMED.** BOND grepped **all nine** live surfaces: **zero hits**. 🔴 Returned a Sept Fed-path contradiction (hike ~65–68% vs 50bp-cut ~74.5%, two days apart) — **not my instrument class; routed to PROME 9/4, now with ORACLE.** Full row → `STATUS_DETAIL.md` § `rotated-20260904`. |
| — | — | 🟢 **Live inbox lanes empty by `ls` at 2026-09-03 ~12:1x ET.** |




<a id="lab08-reprice-path"></a>
## § `lab08-reprice-path` — rotated from STATUS.md 2026-09-07 (verbatim, no figure changed)

Moved to buy read-cap headroom; the live 4% / as-made 65% stay on STATUS. Row as it stood:

| LAB-08 | BLS benchmark revision >500K downward | 🔧 **4%** *(live diagnostic; **scores AS-MADE at 65%**)* · **Status: `OPEN` — due Q1-2027** | 🔴 **GRADED-BUT-NOT-RESOLVED 2026-08-28 off card §4 BAND E.** Path: **65% as-made (2026-02-18) → 35% (8/07, 21d pre-print, gate #14 unforced arithmetic) → 15% (8/27 11:12, BLS-primary verification) → 4% (8/28, … |  *[carried: −79,000 · 0.61 · 0.95 · 6.33 · 0.275 · 0.65]* |


<a id="pickup-rotated-20260907"></a>
## § `pickup-rotated-20260907` — PICKUP items rotated from STATUS.md 2026-09-07 (verbatim, no figure changed)

Rotated for read-cap headroom; items 2 and 7 were CLOSED, item 5(b) completed 9/7. Text as it stood:

2. 🔴 **CARD-DESIGN DEFECT, L-18 class, logged not fixed:** NFP card §3b's U-3×LFPR table does not PARTITION — the realized cell (U-3 ≤4.1 with LFPR **UP**) had no pre-committed assignment, and the card's ≤4.1 row assumed LFPR *down*. Zero score was taken. **Every future card's band set must be checked for exhaustion on the axis it grades, not just for the branches the thesis expects** (L-17: the branch that "cannot happen" is the one you forgot to enumerate). Fold into `LESSONS.md` as L-27 next session.

5. 🟡 **PARKED, fold-by 2026-09-05 (tomorrow):** (a) **OBLIGATION-DIFF pass** on the BD-25 split per PROME 9/2 packet; (b) **DAEDALUS route-around fix** — amend `CLAUDE.md` L121/L291 to route SIGNALS via WALTER, then re-run `walter_route_check.py` for rc=0. Both deliberately deferred past the NFP window; **the window is now closed, so these are due.**

7. 🟢 **Attribution bar LIFTED 9/4** (card §6) — released by TYPE: two independent witnesses (Type-A CES, Type-B CPS) agreed on strength, household side on a **growing** labor force.


<a id="calendar-graded-20260907"></a>
## § `calendar-graded-20260907` — MONITORING CALENDAR graded rows rotated from STATUS.md 2026-09-07 (verbatim)

Rotated for read-cap headroom. All three were GRADED and closed; no figure changed in the move.

| ✅ 🟡 **Wed Sep 2** | **OPM RIF final rule effective** (FR 2026-15665) | 🔒 **PRE-COMMITTED 9/1, held 9/2: MECHANISM change, not a threshold. Vector 12 does NOT move on the rule, nor on a federal payroll line alone (BD-17) — only if separations also appear in UCFE.** Test frozen on the NFP card §3e. *Full row → `STATUS_DETAIL.md` § `session-superseded-20260902`.* |

| ✅ 🟢 **Thu Sep 3** ×2 | **Initial claims w/e Aug 29 · ISM Services PMI August** | **206K / MA 207.2K, CC 1,779K** → NO-ACTION band; **ISM Svs Emp 47.8** → v3 HOLDS at 2. Both graded off frozen cards, both NO score movement. **Full rows → `STATUS_DETAIL.md` § `calendar-graded-20260903`** (rotated 9/4, verbatim). |

| ✅ 🔴 **Fri Sep 4 08:30** | **NFP August** — **GRADED off `docket/graded/GRADING_CARD_20260904_NFP.md`** (frozen 9/2, ~36h ahead) | **+162,000 · U-3 4.1% unchanged · LFPR 61.6% (+0.2) · EPOP 59.1% (+0.2) · LF +683K · Jun/Jul revised +55,000 net (Jul −23K → +21K).** Card §3a band **+150K–302K ⇒ NO VECTOR MOVES.** **NOTHING FIRED**: Kill A 0/3 · T-06 both legs ✗ · **T-03 ✗ (needed ≤58.9, printed 59.1)** · T-04 ✗ · T-08 ✗ · T-13 ✗ · LAB-12 unresolved. **Moved: v8 restore counter 0→1 of 2** (net revisions ≥0). **Score 29/75 UNCHANGED.** Both questions the row asked are answered — **−23K did NOT survive revision, and the labor force STOPPED shrinking (+683K).** |

<a id="payroll-revision-bias"></a>
## § `payroll-revision-bias` — rotated from STATUS.md 2026-09-07 (verbatim, no figure changed)

📐 **PAYROLL REVISION BIAS — MEASURED 2026-09-07, MOVES NO THRESHOLD** (ALFRED build, WQ-175 ② / DOCKET L274; ledger `workbook/PAYROLL_VINTAGES.tsv`, 44 ref months 2023-01→2026-08; reconstruction validated **5/5** at PINNED vintages). Will's *"consistently revised lower"* is **CONFIRMED with a sign and a size:** first→current mean **−66.0K**, `−66.0/10.3 = −6.4` t, **35/44 = 79.5% DOWN** (sign P=5.3e-05); **first→third −33.5K** (`−33.5/8.8 = −3.8`, 28/39, **stage-OK only** — 2025-09/10/11 excluded, the lapse-disrupted releases where the 3rd AVAILABLE vintage ≠ BLS's 3rd ESTIMATE). ⚠️ **BY REGIME: NOT DETECTED — which is NOT the same as absent.** first→third `diff −3.4K / SE 18.7 ⇒ t = −0.18`, 95% CI **[−40K, +33K]**; first→current CI **[−61K, +34K]**. **n=13 vs 24 leaves economically large effects unresolved — say "this sample did not detect one," never "there is none."**

<a id="pickup-1b-20260907"></a>
## § `pickup-1b-20260907` — PICKUP 1b as it stood before the 2026-09-07 discharge session (verbatim)

1b. 🆕 **DAEDALUS parity packet 2026-09-07 consumed (F1–F12).** DONE: **F1** brief reordered to schema amendment 12 (CROSS-DOMAIN byte 55,629 → **2,953**, verbatim, byte-multiset conserved) · **F5** both 9/25 obligations docketed · **F10** route-around leg A closed. ⏳ **DATED CARRY-FORWARD, next closeout:** ACTION 3 (6 undated SENDING rows + footer pin at `NEXUS_BRIEF.md:149`) · **4** (EXIT RULES kill-rail date stamp + Kill A run → 63/31/21/162, add EXIT RULES to C1's sweep) · **6** (BD-21 re-book n≥3, build the pre-freeze band-exhaustion check **before the 9/25 Oct-2 card freeze**) · **7** (strip ✅ from BD-14/BD-26, re-date 5 passed triggers) · **10** (`BUILD_DEBT.md` has TWO opposite discharge rules at `:10` and `:55`; 9 of 25 rows malformed vs the 6-col header) · **11** (**4 SCORED** `PREDICTIONS.tsv` rows carry the WALKED-DOWN confidence with no as-made mark — LAB-02/06/13/17 — **plus the OPEN row LAB-08**; five cells, four scored. *DAEDALUS COR-20260907-01 corrected its own "5 of 12 scored"; verified here — LAB-08 prints `OPEN`.*) · **12** (scoreboard §B/§D vintage drift). **F2 charter batch is WILL-GATED — propose as ONE batch; edit nothing in `CLAUDE.md` first.** ⚠️ **F2 is SEVEN contradictions, not eight** — the *"8 frameworks vs 10"* item is **withdrawn** (`:256` reads "8 primary + 2 supplementary" = 10 = `:292`; verified here, not relayed). **Drop it before proposing.**

<a id="open-prediction-basis"></a>
## § `open-prediction-basis` — LAB-12 / LAB-18 / LAB-19 derivations rotated from STATUS.md 2026-09-07 (verbatim, no figure changed)

**LAB-12 — as it stood in STATUS.md before the 2026-09-07 rotation:**

| LAB-12 | U-3 ≥5.0% Q3-Q4 | 🔧 **8%** *(live; **scores AS-MADE 60%**)* | Q3-Q4 | 🔴 **REPRICED 30% → 8% on 9/4, gate #13-driven, ~2h after I held it at 30%.** Needs 4.1% → ≥5.0% = **0.9pp in ~4 prints**; base rate `11/302 = 3.64%` ex-covid 2000+ (4.78% incl covid) ⇒ **30/3.64 = 8.2×**. I wrote *"mechanism cuts both ways"* on the row and left the number — **gate #13's unpriced-update pattern, committed while quoting gate #13.** Conditioning worsens it: U-3 flat on LF **+683K** = absorption. 8% = base rate + the one genuine bull leg (a re-expanding LF is the denominator condition letting U-3 rise if hiring stalls). **L-25 echo — trigger was Will asking, not a check of mine.** |

**LAB-18 — as it stood in STATUS.md before the 2026-09-07 rotation:**

| **LAB-18** 🆕 | **T-03 fires (EPOP 3-mo decline ≥0.3pp) on ≥1 of the 2026 prints** | **15%** | Sep–Nov obs | 🔒 **Registered 9/4 because the miss exposed that this call was NEVER a prediction** (L-28). **THRESHOLD call ⇒ capped far below 60 per gate #3** (0-for-4 zone). N=3, bars ROLL: **Sep ≤58.7 · Oct ≤58.6 · Nov ≤58.8** (referents Jun 59.0 / Jul 58.9 / Aug 59.1) = moves of −0.4/−0.5/−0.3 from 59.1. EPOP recent \|MoM\| mean **0.113**, max 0.3 ⇒ the firing move is **3–4× typical**; ≤−0.4 is **0/23** recent, `8/318 = 2.52%` since 2000. `0.85^(1/3) = 0.947` ⇒ ~5.3%/draw, and overlapping windows make 15% if anything generous. **Defeat: EPOP ≥58.9 through Nov.** |

**LAB-19 — as it stood in STATUS.md before the 2026-09-07 rotation:**

| **LAB-19** 🆕 | **The Jun/Jul LF contraction REVERSED, not paused: LF MoM >0 in ≥2 of the 3 remaining 2026 prints** | **60%** | Sep–Nov obs | 🔒 **MECHANISM call (3-for-3 zone) — the deliberate counterpart to LAB-18, and it tests MY OWN CORE TENSION in the direction that would refute it.** Base rate `P(LF MoM>0)`: `203/317 = 64.0%` (2000+), **`11/22 = 50.0%` last 23mo**; ≥2-of-3 at p=.50 ⇒ 50%, at p=.64 ⇒ `0.64³+3(0.64²)(0.36) = 70.4%`. **60% sits between** — +683K is the largest LF gain in the sample and real regime evidence, but it is **one** observation. ⚠️ **≥2-of-3 is not survive-all — gate #12's per-draw cap does not bind here.** 🔴 **If TRUE, my CORE TENSION needs rewriting, said at registration.** |

<a id="matrix-graded-20260907"></a>
## § `matrix-graded-20260907` — CONVERGENCE MATRIX graded narrative rotated from STATUS.md 2026-09-07 (verbatim, no figure changed, no score changed)

**Vector 6 — as it stood in STATUS.md before the 2026-09-07 rotation:**

| 6 | Long-term unemployed / duration | **3** 🟠 | flat | ✅ **GRADED 9/4 off NFP card §3e.** Aug LT share **27.0%** (1.9M) [BLS USDL-26-1435], up from Jul 25.5% — a **+1.5pp jump that lands EXACTLY ON the >27% restore bar without crossing it.** ⛔ **v6 HOLDS at 3**: `27.0` is not `>27`, and the conjunction's second leg (YoY comparison turning positive, re-established from BLS's own text) is **absent from the release** — so the knife-edge never had to be adjudicated. **Not rounding up.** Drop-to-2 (<24% ×2) nowhere near. |

**Vector 8 — as it stood in STATUS.md before the 2026-09-07 rotation:**

| 8 | BLS data degradation | **2** 🟡 | flat | ✅ **GRADED 9/4 off NFP card §3c: net revisions Jun+Jul = +55,000 ≥ 0 ⇒ restore-to-3 counter 0 → 1 OF 2.** Score HOLDS at 2 (restore needs TWO consecutive; leg 2 is the Oct 2 print). 🔒 **Restore-to-3 (unchanged, pre-committed): two consecutive prints with net revisions ≥0.** Restore-to-4 would need the Feb-2027 FINAL to come in … |  *[carried: −79,000 · −178,000 · +99,000 · −154.6 · +135.1 · +87K · 4% · 2.0%]*

**Vector 12 — as it stood in STATUS.md before the 2026-09-07 rotation:**

| 12 | **Public-sector employment** *(renamed 8/07; rename NOT a new vector — /75 unchanged. Basis → `STATUS_DETAIL.md` § `rotated-20260904`)* | **1** ⚪ | flat | ✅ **GRADED 9/4 off NFP card §3e: federal payrolls Aug −5K (ex-USPS −3.3K) [Table B-1] vs the ≤−25K T-13 MoM bar ⇒ does NOT fire; v12 HOLDS at 1.** No UCFE check triggered — and per **BD-17** the payroll line alone would not have moved the vector even had it fired. Total government **+35K** (local gov't education +42K). Re-fire needs a new federal RIF authority, **or** a state/local decline that persists 3+ months **and** coincides with an EPOP drawdown — i.e. only when it stops being idiosyncratic |

<a id="claim-retraction-20260805"></a>
## § `claim-retraction-20260805` — the 7/6 half-retracted ISM/WARN claim, rotated from the STATUS.md header 2026-09-07 (verbatim)

🔴 **[7/6 CLAIM — HALF RETRACTED 2026-08-05]** This line read: *"ISM Services employment **47.4** (sub-50, ~4th straight mo...) + an 8-firm big-tech WARN wave now corroborate the freeze on the **survey AND hard-filing layers**."* …

<a id="thresholds-retired-basis"></a>
## § `thresholds-retired-basis` — KEY THRESHOLDS rows rotated from STATUS.md 2026-09-07 (verbatim, no figure changed, no band changed)

**U-3 — as it stood in STATUS.md before the 2026-09-07 rotation:**

| 🔴 **U-3 — DEMOTED TO A REPORTED GAUGE 2026-08-07 (BD-15). It no longer carries a trigger.** | **4.1%** [Aug · obs 2026-08-01, BLS USDL-26-1435] — **UNCHANGED**, on **LFPR 61.6% (+0.2pp) and a labor force that GREW +683K to 169,777K** | ~~≥4.7% = T-03~~ · ~~≥5.0% = T-04~~ **BOTH RETIRED.** Measured 1990-2026: a U-3 **level** bar at 4.7% fired in **65.4% of ALL months** and separated recession from non-recession by only **+12.9pp**; at 5.0%, … | **Still reported** because the Fed and the market watch it — but LABOR fires nothing off it. Triggers moved to **EPOP**, below |

**EPOP — as it stood in STATUS.md before the 2026-09-07 rotation:**

| 🆕 **EPOP (employment-population ratio) — the trigger gauge as of 8/7** | **59.1%** [Aug · obs 2026-08-01, Summary Table A] — **ROSE +0.2pp**; **3m −0.1pp** (vs May 59.2) **· 6m −0.2pp** (vs Feb 59.3) | **T-03 🟠 = EPOP fell ≥0.3pp over 3 months** (base 11.7%, in-rec 64.5%, out 7.6% = **+56.9pp**) · **T-04 🔴 = EPOP fell ≥0.5pp over 6m AND ≥0.3pp over … | T-03 CARL+HENRY; T-04 HENRY+REGINALD. 🔴 **GRADED 9/4 — BOTH MOVED AWAY, and this was the card's headline call. T-03 ✗** (needed ≤58.9, printed **59.1**) **· T-04 ✗, its 6-month leg went SATISFIED (−0.5) → UNSATISFIED (−0.2).** Next bars roll: **Sep ≤58.7 · Oct ≤58.6 · Nov ≤58.8** → now registered as **LAB-18, 15%**. Loss recorded, not re-read. Narrative → `STATUS_DETAIL.md` § `rotated-20260904`. |

**JOLTS-layoffs-rate — as it stood in STATUS.md before the 2026-09-07 rotation:**

| 🆕 **JOLTS layoffs & discharges rate** *(added 8/5 — the card called this "the most important bear signal of the week and the one my dashboard under-weights," and it was right that it was missing)* | **1.0%** (1,666K) [July, BLS 9/1] — **DOWN from 1.1%**, and now at the **bottom** of the 1.0–1.2% range it has held all year | **≥1.2% = the firing side waking → escalate CARL + REGINALD same-day.** One of only **two** live revival paths for the break thesis. 🔴 **9/1: it moved AWAY — `1.2 − 1.0 = 0.2pp` of distance, up from 0.1pp. I am recording this as a loss for my own book, because that is what it is** | 🔴 CARL+REGINALD |  *[carried: 250K]*

<a id="thresholds-rotated-20260907b"></a>
## § `thresholds-rotated-20260907b` — further KEY THRESHOLDS rows rotated from STATUS.md 2026-09-07 (verbatim, no figure or band changed)

**JOLTS-NET — as it stood in STATUS.md before the 2026-09-07 (second) rotation:**

| 🆕 **JOLTS NET (hires − separations)** | **−18K** [July: `5,054 − 5,072`]; **Jun −5K** (revised, was −3K); May **−8K**; Apr +177K, Mar +158K | **>0 in both of the 2 most recent reference months = freeze-thaw v2 LEG C** — ✗ **not met, and it moved FURTHER away**: both of the two most recent months are negative and July is the most negative of the three | 🟠 CARL+HENRY. 🔴 **THIRD consecutive negative month.** Base-rate, discounts and the 66-month conditional → `STATUS_DETAIL.md` § `jolts-net-basis` — **licensed use: a rare run, partly circular with CES; the rates-as-shapes are the independent content.** |  *[carried: 2.0% · 1.1%]*

**JOLTS-GROSS — as it stood in STATUS.md before the 2026-09-07 (second) rotation:**

| JOLTS hires **(GROSS — demoted 8/7, read beside NET below, never alone)** | **5,054K / rate 3.2%** [July, BLS 9/1] | <5.0M sustained 2+ mo = T-10 — **NOT met, and the distance is small: `5,054 − 5,000 = 54K` above the arm line, on a print that fell 278K.** A single further month of this size crosses it · ~~>5,500K = freeze-thaw leg 3~~ **RETIRED 8/7 — leg 3 is now JOLTS NET, see below** · ~~>5,300K = card I-1 condition~~ retired with the card | 🟠 CARL+HENRY. ⚠️ **A gross flow cannot speak to net employment — do not cite this row without the NET row** |

**ECI — as it stood in STATUS.md before the 2026-09-07 (second) rotation:**

| **🆕 ECI (composition-controlled wage gauge)** | **Civilian comp 3.4% / private wages 3.1%** [Q2, BLS 7/31] | **≥3.6% = wage-pressure premise REAL** (supply-artifact framing weakens) · **≤3.4% flat-or-down while AHE accelerates = COMPOSITION** (supply-shrink corroborated) · **3.5% = INDETERMINATE** ⚠️ *(this middle … | **DENY branch FIRED 7/31.** Feeds FED TRAP, LAB-12, → CARL (real-income) + HENRY (policy-path). … |  *[carried: 2026-10-30]*

**NFP — as it stood in STATUS.md before the 2026-09-07 (second) rotation:**

| NFP (revised series, L-02) | **+162K** [Aug, USDL-26-1435]; revised run 214/148/63/**31**/**21**/**162**; **3-mo avg +71.3K** `(31+21+162)/3 = 214/3`. 🔴 **Jul revised −23K → +21K (+44K) and Jun +20K → +31K (+11K): the July NEGATIVE PRINT DID NOT SURVIVE REVISION.** | ≥200K ×3 consecutive = **Kill A** (dead — zero of last 3) · **<100K + U-3 jump ≥0.2pp = T-06** | Kill A → PROME/FORGE; T-06 🟠 CARL+REGINALD+HENRY. ✅ **GRADED 9/4: Kill A 0 of 3 (31/21/162) — cannot fire · T-06 BOTH LEGS FAIL** (NFP +162K ≥100K ✗; U-3 4.1% vs the ≥4.3% bar ✗). Card §3a band **+150K–302K ⇒ NO VECTOR MOVES; single-month leg alone met.** … |

**CC — as it stood in STATUS.md before the 2026-09-07 (second) rotation:**

| **Continuing claims** | **1,779K** [w/e Aug 22 · obs 2026-08-22] — **fourth direction-change in six weeks**; range-bound 1,777-1,799K holds | Vector-7 drop-to-2 needs **<1,750K ×4wk** (**29K away**; still no sustained direction, and it needs FOUR consecutive weeks of which there are **ZERO**). … | vector 7 — **kept as a COST/duration gauge, which is what it actually measures; it is not an early-warning instrument and will not be used as one** |

<a id="exit-rules-graded-20260907"></a>
## § `exit-rules-graded-20260907` — rotated from STATUS.md 2026-09-07 (verbatim, no figure changed)

**freeze-thaw-v2-state:**

  🔴 **v2 live state 2026-09-04 (GRADED on NFP August): NOT FIRED — but EVERY LEG MOVED TOWARD FIRING and the honest read is that this book got weaker today.**
  > **LEG A ✗ — and the card ORDERED this recompute before reading August (L-02).** The frozen bar was **≥+303K** on the old Jun/Jul vintage; the upward revisions moved it to **`(31 + 21 + X)/3 ≥ 100` ⇒ X ≥ +248K**. August **+162K ⇒ short by 86K**. Single-month leg **met** (162 ≥ 150); **3-mo-avg leg fails** (71.3 < 100). A conjunction, and I am not relaxing it.
  > **LEG B ✗ — EPOP 59.1 vs the ≥59.2 bar, short 0.1pp** (was 0.3pp away at July).
  > **LEG C ✗ — JOLTS NET −18K [Jul] / −5K [Jun rev]**, unrefreshed; next test JOLTS August ~Oct 6 on the v4 bands already pre-registered.

**pattern-of-the-day:**

1c. 🔴 **THE PATTERN OF THE DAY, AND IT IS THE SAME ONE — n=6 now, and the sixth was inside my own calibration record.** L-29 (written this morning, n=5): *every defect was in the sentence NAMING what a figure was a figure OF, never in the figure.* **Instance 6, found this session:** `PREDICTIONS_SCOREBOARD.md` verified its as-made confidences against **`PREDICTIONS.tsv`** — a ledger that did not exist until **2026-03-04**, whose `Date_Made` is a bulk-seed placeholder. Every figure in it was correct; the claim *"this is the as-made value"* was not. **4 of 12 rows were scored at a walked-down number. Mean Brier 0.299 → 0.342.** ⇒ `[[finding_instrument_reports_clean_against_the_wrong_reference]]` **n=25**.

<a id="pickup-rotated-20260907b"></a>
## § `pickup-rotated-20260907b` — PICKUP detail rotated from STATUS.md 2026-09-07 PM (verbatim)

**PICKUP 1e:**

1e. ✅ **WITHDRAWN 2026-09-07 — there was no canon conflict; I mis-read WQ-112 as either/or.** WQ-112 specifies **BOTH** books: the latest dated pre-resolution mark governs *scoring*, and the original `Date_Made` confidence is **retained and reported separately as first-call calibration**. ⇒ **`0.342` is correct and stays — it is the FIRST-CALL CALIBRATION figure**, which is exactly what it measures. 🔴 **The operative half, which I would have got wrong:** WQ-112 (ii) requires a re-mark to have landed in the machine field **with its date**; **today's backfilled dates are git reconstructions, not contemporaneous receipts, so they do NOT retroactively confer latest-mark eligibility on the pre-2026-09-07 book.** That book is unavailable to me — and it would be much better than 0.342, which is why I should be slow to claim it. **Forward-only:** every re-mark from today goes into the field in WQ-112 form at the moment it is made. *(Caught by CODEX; withdrawal packeted to PROME.)*

**PICKUP 6:**

6. **Live build debt: BD-19 · BD-23 · BD-26.** 🔧 **BD-21 and BD-30 REMOVED — discharged 2026-09-07** by `scripts/card_partition_check.py`. ⚠️ **Recorded honestly: BD-21 was first marked discharged on a checker that CODEX then broke 5-for-5** (a single band certified as a partition; strict/inclusive boundary values unowned or double-owned; an unreadable row ignored; a decimal axis blind to a missing 4.2). **It is discharged now on a v2 that carries boundary inclusivity, integer-unit arithmetic, an UNPARSEABLE finding, and a PASS unreachable unless coverage actually ran — with CODEX's five cases as permanent members of the suite (20 tests).** 🔴 **New live card defect the v2 found: `docket/graded/GRADING_CARD_20260828_QCEW.md` bands `450–700K` and `≥700K` BOTH claim 700,000** — the card that carried LAB-08. Frozen card, so it is recorded as a card defect, never edited.

**PICKUP 1b — as it stood before the 2026-09-07 PM rotation:**

1b. 🔧 **DAEDALUS parity packet (F1–F12) — TWO ACTIONS REMAIN OPEN, both Will-gated: ACTION 8 (charter batch) and ACTION 4's THIRD LEG (see 1b-bis). Ten are discharged.** Earlier 9/7: **F1** brief reordered · **F5** 9/25 obligations docketed · **F10** route-around closed. This session: **4** *(STATUS half only — see the caveat below)* · **6** (`card_partition_check.py`, **BD-21 + BD-30 discharged**) · **7** · **10** · **11** · **12**. **ACTION 3 required TWO attempts** — the first (`f8aa3589c`) dated the six SENDING rows correctly but left the footer pin reading `Aug 27` / `6f00305ab` **while adding a sentence saying it had been repointed**; caught by CODEX, fixed with a post-condition that re-reads the file and asserts header-pin == footer-pin. 🔒 Pre-discharge text → `STATUS_DETAIL.md` § `pickup-1b-20260907`.

**PICKUP 1c — as it stood before the 2026-09-07 PM rotation:**

1c. 🔴 **THE PATTERN OF THE DAY — n=7, and instance 7 is the one to keep.** L-29 (AM): *the defect is in the sentence NAMING what a figure is a figure OF.* **Instance 7:** told to date six SENDING rows at *lines 81–88*, I dated **lines 75–81 of the reordered file — which are under `## VIEW`** — then defended it with blob hashes and a diff, all correct and all about the wrong section. ⇒ **A line number is a COORDINATE INTO A VERSION, not an address; and the more evidence you can produce for an edit, the less it tells you WHAT you edited.** Real SENDING rows now carry **send receipts** (11 rows, 0 undated). 🔒 → `LESSONS.md` **L-30**; memory **n=26**.

**PICKUP 1e — pre-2026-09-07-PM rotation:**

1e. ✅ **WITHDRAWN — no canon conflict; I mis-read WQ-112 as either/or. It specifies BOTH books.** ⇒ **`0.342` stays, labelled FIRST-CALL CALIBRATION**, which is what it measures. 🔴 **The operative constraint: WQ-112 (ii) needs the re-mark in the machine field WITH its date, so today's backfilled git reconstructions do NOT confer latest-mark eligibility on the pre-9/7 book.** That book is unavailable — and it would be much better than 0.342, which is why I should be slow to claim it. **Forward-only from today.** *(CODEX; withdrawal packeted.)* 🔒 → `STATUS_DETAIL.md` § `pickup-rotated-20260907b`.

**PICKUP 1b — pre-2026-09-07-PM rotation:**

1b. 🔧 **DAEDALUS parity (F1–F12): TEN discharged. TWO open, both Will-gated — ACTION 8 (charter batch) and ACTION 4's third leg.** 🔒 Per-action trail → `STATUS_DETAIL.md` § `pickup-1b-20260907`.

**PICKUP 6b — pre-2026-09-07-PM rotation:**

6b. 🔴 **NEW, AND IT IS A REAL GAP NOT A STAMP: six `NEXUS_BRIEF` SENDING rows have NO delivery artifact.** Correcting my own overstated `sent` receipts (CODEX) — a brief-publication commit proves the row was *written*, not *delivered* — I searched every recipient inbox and my outbox across **2026-06-25→07-26** and found **nothing** for the CARL · CARL/REGINALD · MARCO · REGINALD · HENRY · PROME/FORGE rows. **Either they went via a live session that leaves no file, or the SENDING table has been asserting sends that never happened.** Rows relabelled `first recorded in brief … ⚠️ delivery NOT established`. **Owed: resolve which, and if undelivered, actually send them.**

**PICKUP 6 — pre-2026-09-07-17:0x rotation:**

6. **Live build debt: BD-19 · BD-23 · BD-26.** **BD-21 + BD-30 discharged on `card_partition_check.py` v3.1** — declared discharged prematurely THREE times (CODEX broke v1/v2/v3). 🔴 **DAEDALUS then found it RED on every real card with TWO findings FALSE** — root cause broader than their examples: **coverage run over a PARTIAL band set manufactures gaps by construction.** Fixed (`COVERAGE-NOT-RUN`; `= 50.0 exactly` and `+150K to +302K` now parse; a 1-numeric-cell column is no longer an axis). ✅ **First real card now PASSES — ISM 9/3, a genuine partition checked by eye.** Of 9 cards: **1 clean · 4 DEFECT · 4 UNVERIFIED.** 23 self-tests + 4000-case membership (**scope stated: integer boundaries, precision 1 only**).

**PICKUP 1c — pre-2026-09-07-17:0x rotation:**

1c. 🔴 **PATTERN OF THE DAY — n=7 wrong-reference, none self-caught, three review rounds.** Sharpest: told to date six SENDING rows at *lines 81–88*, I dated **75–81 of the reordered file — under `## VIEW`** — then defended it with blob hashes and a diff, all correct and all about the wrong section. ⇒ **A line number is a COORDINATE INTO A VERSION, not an address; and the more evidence you can produce for an edit, the less it tells you WHAT you edited.** 🔒 → `LESSONS.md` **L-30**; memory **n=26**.

<a id="review-rounds-20260907"></a>
## § `review-rounds-20260907` — PICKUP narrative from the 2026-09-07 review rounds (verbatim)

**PICKUP 6:**

6. **Live build debt: BD-19 · BD-23 · BD-26.** **BD-21 + BD-30 discharged on `card_partition_check.py`** — declared discharged prematurely 3× (CODEX broke v1/v2/v3; DAEDALUS then found it RED on every real card with 2 findings FALSE). 🔑 **Root cause: coverage over a PARTIAL band set manufactures gaps by construction.** ✅ **Gate is now a PRODUCTION ACCEPTANCE SET, not "one card passed"** (DAEDALUS): valid partition passes · known gap fails · known overlap fails · a declared `kind=trigger-ladder` is not judged as a partition at all — **that declaration names a table TYPE and asserts nothing about the trigger logic.** Evidence: **23 self-tests + 4000-case membership (scope: integers, precision 1) + 4-case acceptance**; ISM 9/3 LINT-CLEAN. 🔒 Detail → `STATUS_DETAIL.md` § `pickup-rotated-20260907b`.

**PICKUP 6c:**

6c. 🔧 **CHARTER CLAIM — I told Will `CLAUDE.md` was untouched; `082342069` edited it at 12:14 TODAY** (earlier LABOR session, WALTER route fix, +475 B — what pushed the file from AT-cap to **OVER** the 54,250 B cap). True of my session, **false of the day, in a Will-gated packet** — n=8 of the wrong-reference class. Correction sent (`2026-09-07d`). ✅ **DAEDALUS WITHDREW C4 at ~17:2x and rules the route edit RETAINED** — so the gate question is closed and no revert is owed; **the SCOPE ERROR in my packet stands on its own and is not withdrawn.** ⏳ C6 (`scripts/tests/*.py` `sys.exit` at import breaks `pytest`) is a FILES-table clause ⇒ in the batch.

**PICKUP 6d:**

6d. 🔒 **ALFRED "pre-registered" HAD NO RECEIPT — corrected, forward-only.** `alfred_vintages.py:39` read *"PRE-REGISTERED BEFORE ANY BIAS WAS COMPUTED"*, but the classifier and `PAYROLL_VINTAGES.tsv` ship in **one commit (`e96453b45`)**, so nothing external proves the order. **Pre-registration is a claim about ORDER and only a commit can establish it** — the same defect as *"falsified before adoption"* and *"verified in git"*, third form today. Header + ledger annotated. **Rule: commit the spec in its OWN commit before computing the result.** *(DAEDALUS; the measured figures are unaffected.)*

<a id="pickup-superseded-wq193"></a>
## § `pickup-superseded-wq193` — PICKUP items superseded by the WQ-193 closeout rewrite (verbatim)

**PICKUP 6:**

6. **Live build debt: BD-19 · BD-23 · BD-26.** ✅ **BD-21 + BD-30 discharged.** `card_partition_check.py` gate is a **production acceptance set** (valid partition passes · known gap fails · known overlap fails · a declared `kind=trigger-ladder` is not judged as a partition — that names a table TYPE, never "trigger logic verified"). Evidence: **23 self-tests · 4000-case membership (scope: integers, precision 1) · 4-case acceptance.** Declared discharged prematurely 3× before this. ⏳ **C6 → the charter batch.**

**PICKUP 6b:**

6b. 🔴 **SIX `NEXUS_BRIEF` SENDING ROWS HAVE NO DELIVERY ARTIFACT.** Correcting my own overstated `sent` receipts (CODEX): a brief commit proves the row was *written*, not *delivered*. Searched every recipient inbox + my outbox **2026-06-25→07-26** — **nothing** for the CARL · CARL/REGINALD · MARCO · REGINALD · HENRY · PROME/FORGE rows. Relabelled `first recorded in brief … ⚠️ delivery NOT established`. **Owed: establish which, and send them if they never went.**

**PICKUP 6c:**

6c. 🔧 **Two of my own claims corrected today, both order/scope claims with no receipt.** (a) I told Will `CLAUDE.md` was untouched — **`082342069` edited it 12:14 today** (+475 B, what took the file OVER the cap); true of my session, false of the day, in a Will-gated packet. **DAEDALUS withdrew C4 and retains the route edit, so no revert is owed — the scope error stands.** (b) **ALFRED's "PRE-REGISTERED" has no receipt** — classifier and results share commit `e96453b45`; header + ledger annotated. **Rule: commit the spec in its OWN commit before computing the result.** 🔒 Both → `STATUS_DETAIL.md` § `review-rounds-20260907`.

**PICKUP 1c:**

1c. 🔴 **PATTERN OF THE DAY — n=8, none self-caught, across FOUR review rounds (CODEX ×3, DAEDALUS ×2).** Every instance: a statement true of the object I checked, presented as a statement about the object the reader cares about. Today's forms: *verified in git* (wrong artifact) · *falsified before adoption* (self-authored suite) · *pre-registered* (no commit receipt) · *nothing has been edited* (my session, not the day) · **and the sharpest, dating rows at `lines 75–81` because a packet said 81–88, without checking which section that is.** ⇒ **A coordinate is not an address, and evidence that an edit happened is not evidence the right thing was edited.** 🔒 → `LESSONS.md` **L-30**; memory **n=26**.

**PICKUP 1b:**

1b. 🔧 **DAEDALUS parity (F1–F12): TEN discharged; TWO open, both Will-gated — ACTION 8 (charter batch, now incl. C6) + ACTION 4's third leg.** 🔒 → `STATUS_DETAIL.md` § `pickup-1b-20260907`.

**PICKUP 1d:**

1d. 🔴 **CHARTER BATCH STILL WILL-GATED — nothing in `CLAUDE.md` has been edited and nothing will be before Will's word.** **F2 = SEVEN contradictions** (the *"8 frameworks vs 10"* item is withdrawn — `:256` reads "8 primary + 2 supplementary" = 10 = `:292`, verified here, not relayed). **ACTION 4's third leg belongs in this batch, not in a unilateral edit**: adding EXIT RULES to C1's sweep list is a `CLAUDE.md` change, and `CLAUDE.md` is **AT the 54,250 B single-read cap** — so the batch must be a hot/cold split, not an append. Proposal owed to Will.

**PICKUP 1:**

1. 🔴 **READ-CAP AT THE WALL — `STATUS.md` 32,481 B = 99.8% of the 32,550 B budget, 69 B of headroom.** Rotating the LAB-08 reprice narrative to `STATUS_DETAIL.md` today bought **82 B** — which is BD-25's own point: the per-session shave is a **tax, not a fix**. **Escalated 9/4; structural answer is WQ-179, ruling 2026-09-11.** ⛔ **Next session: rotate BEFORE writing, and do not shave further pending the ruling.** Never raise the budget — not ours to move.

**PICKUP 1e:**

1e. ✅ **WITHDRAWN — no canon conflict.** WQ-112 specifies BOTH books ⇒ **`0.342` stays, labelled FIRST-CALL CALIBRATION.** 🔴 **Latest-mark scoring is unavailable for the pre-9/7 book: backfilled git dates are reconstructions, not contemporaneous receipts** — and that book would be better than 0.342, which is why I am slow to claim it. Forward-only. 🔒 → `STATUS_DETAIL.md` § `pickup-rotated-20260907b`.

**PICKUP 3:**

3. 🔒 **PRE-REGISTERED, UNTOUCHED:** v4 JOLTS-August NET bands (~Oct 6) — NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate ≥3.4% ⇒ HOLD 3. **v8 restore-to-3 = leg 1 of 2 BANKED 9/4 (+55K); leg 2 is the Oct 2 print.**

**PICKUP 4:**

4. 🔴 **OWED, carried unchanged — base-rate the CORRECTIVE, not just the original.** The 8/07 reprice cut 65% → 35% citing my 0-for-4 threshold record, and **35/4 = 8.75×** the honest post-print 4% (L-25). Not started.

**PICKUP 5:**

5. 🟡 **PARKED (a) STILL OWED — OBLIGATION-DIFF pass on the BD-25 split** (PROME 9/2 packet), fold-by was 9/5, now 2d late. **(b) route-around fix ✅ DONE 9/7**, `walter_route_check.py` clean on both LABOR rows.

**PICKUP 2:**

2. ✅ **CLOSED — card-partition defect folded to `LESSONS.md` L-27.** Full text → `STATUS_DETAIL.md` § `pickup-rotated-20260907`.

**PICKUP 7:**

7. ✅ **CLOSED — attribution bar lifted 9/4** by TYPE (Type-A CES + Type-B CPS agreed). Full text → `STATUS_DETAIL.md` § `pickup-rotated-20260907`.

---

## § `pickup-rotated-20260907c` — PICKUP items closed at the 2026-09-07 card session (verbatim, no figure changed)

1. ✅ **WQ-193 DELIVERED 2026-09-07 — charter split executed, sha `27a5fb87a`.** `CLAUDE.md` **55,019 → 50,485 B** (from 769 B OVER the 54,250 B cap to **3,765 B under**); new on-demand `CHARTER_DETAIL.md`, confirmed outside the boot perimeter. Both censuses clean (text + obligation; 76 clauses all located); the one fix pass caught a stray `**` my own edit introduced. **Due 9/9, met with 2 days spare.** 🔒 Memo → `PROME/inbox/2026-09-07e_from-LABOR_WQ-193-DELIVERED…`.

1b-bis. ✅ **ACTION 4 IS COMPLETE — all three legs.** The STATUS-side legs were done 9/7 (kill-rail date stamp; Kill A run refreshed to **63/31/21/162**), and the third leg — *EXIT RULES named in C1's spine-token sweep list* — **landed in the WQ-193 charter split and is live at `CLAUDE.md:77`** (verified by reading the line, 2026-09-07). 🔧 **This item previously read "half done… WILL-GATED in the charter batch… Do not read ACTION 4 as closed" — that was written before the split and was never updated when the split shipped the edit.** The EXIT RULES banner in § EXIT RULES is therefore no longer the only mechanism carrying the obligation; the charter rule is. *(`[[finding_record_of_an_action_is_not_the_action]]` inverted — here the action happened and the record still said it had not.)*

9. 🔒 **C2-0 SWEEP RE-RUN AT THIS CLOSEOUT, re-derived from `workbook/PREDICTIONS.tsv` — ZERO rows trip it.** Six OPEN: LAB-03 7% · LAB-08 4% · LAB-11 50% · LAB-12 8% · LAB-18 15% · **LAB-19 60%**. ⚠️ **LAB-19 clears the ≥60% bar but FAILS the staleness leg — registered 2026-09-04, three days ago** — so gates #3/#5/#12/#13 have nothing stale to sweep. *(Saying zero, and saying why, per C2-0's own instruction not to read a hardcoded list.)*

---

## § `bottom-line-rotated-20260907c` — BOTTOM LINE narrative from the 2026-09-04 NFP grade, rotated 2026-09-07 (verbatim, no figure changed)

**🟠 AUGUST NFP WAS GRADED OFF TEXT FROZEN ~36 HOURS AHEAD, AND THE CARD'S HEADLINE CALL MISSED. Nothing fired. Score unchanged at 29/75. The value of the session is that the miss is legible: T-03 was pre-committed to fire on a flat 58.9 EPOP, EPOP rose to 59.1, and I am recording that as a loss rather than re-reading the band.**

**The count layer is healing and I have to say so.** August **+162,000**; June **+20K → +31K** and July **−23K → +21K**, net **+55,000** upward. **The negative July print did not survive revision** — which retires "second consecutive negative print" as a live branch. Revised run **214/148/63/31/21/162**, 3-mo avg **71.3K**. LEG A's bar was recomputed on the revised vintage *before* August was read (L-02, as the card ordered): **+303K → +248K**, and **+162K missed by 86K**. Single-month leg met, 3-mo-avg leg failed — a conjunction, unrelaxed.

**The household survey is the real story, and it cuts against this book.** U-3 held **flat at 4.1% while the labor force GREW +683K** (LFPR 61.4 → 61.6, EPOP 58.9 → 59.1, employed +569K, part-time-for-economic-reasons −414K). That is the **mirror image** of the June/July immigration-signature pattern the CORE TENSION is built on — the supply-shrink confound that made those two months uninterpretable is **absent from this print**. Every freeze-thaw leg moved toward firing: LEG B is now 0.1pp away, down from 0.3pp.

**Two witnesses, not nine legs** (INDEPENDENCE_MAP §2). Payrolls + private (+127K derived) + revisions + sector lines + AHE are **ONE Type-A (CES) witness**; U-3 + LFPR + EPOP + LT-share + PTER are **ONE Type-B (CPS) witness**. Type C (UI) and Type D (ISM) did not print today. **Both moved the same direction — toward strength — and it is the first time in this book they have agreed on the strong side.** ⛔ **The attribution bar is now LIFTED**; the attribution that travels is named by TYPE, not desk count.

**Two things held the line honestly.** Long-term unemployed share jumped 25.5% → **27.0%**, landing *exactly on* the >27% restore bar without crossing it — v6 holds at 3, and the conjunction's absent second leg (YoY turning positive) meant the knife-edge never had to be adjudicated. And **card §3b does not partition**: the realized U-3×LFPR cell (≤4.1 with LFPR **up**) was never enumerated, so I took **zero score movement** and logged the defect rather than writing a band on print day (L-17/L-18).

2. ✅ **CLOSED 2026-09-07 — the six undelivered `NEXUS_BRIEF` SENDING rows are DISPOSITIONED, and the answer is SEND NOTHING, on the merits.** Each was assessed against today's state (Will-directed) and **not one should be sent as written**: CARL's L&H −61K is a superseded June figure · **CARL/REGINALD's U-3 point was already delivered by a better packet** (the 8/07 EPOP re-spec is in both recipients' `inbox/processed/`, verified) · MARCO's supply signature is **contested by my own current book** (LF +683K; LAB-19) · HENRY's row **cites a threshold retired 8/07** · REGINALD's and PROME/FORGE's conclusions survive but their figures are three vintages stale. 🔑 **A delivery backlog decays — five of six are wrong to send TODAY for reasons unrelated to whether they went out THEN.** Full table + reasoning → `NEXUS_BRIEF.md` § CROSS-DOMAIN.

6. 📅 **9/11 WQ-179** (read-cap) — this batch is its **third** structural instance (LABOR STATUS · STUE STATUS · LABOR charter). **9/14** broader conventions; **do not let them hold up authorized maintenance.**
7. 🔒 **Today's repair history — n=8 wrong-reference defects over four review rounds, none self-caught — is recorded ONCE:** `LESSONS.md` **L-30** + `STATUS_DETAIL.md` § `review-rounds-20260907`. **Not restated here.**

**BOTTOM LINE tail rotated 2026-09-07 PM (verbatim):**

Earlier the same day, **WQ-193 executed** (charter split; `CLAUDE.md` from 769 B over the cap to 3,765 B under; both censuses clean), and **the calibration record corrected against my own favour — 4 of 12 predictions were scored at a walked-down confidence, so mean Brier is 0.342, not 0.299, and the ≥60% threshold record is 0-for-5.** **Eight wrong-reference defects were found in my work across four review rounds and I self-caught none of them**; all eight are one shape — a statement true of the object I checked, presented as a statement about the object the reader cares about. That is recorded once, in `LESSONS.md` L-30.

**PICKUP 5 — Amendment 1 narrative, rotated 2026-09-07 PM (verbatim):**

🔧 **AMENDMENT 1, PRE-PRINT (CODEX), frozen original untouched — the bands omitted TWO existing rules, now independent axes:** **(a)** vector 13's `<200,000 ×4` counter keys on **200,000**, not a band edge — a **197K** print is band B "NO ACTION" *and* starts that counter 1 of 4; **(b)** T-01 is **MA-basis** and can fire here — **`X > 383,000`** ⇒ **X ≥ 384,000 fires T-01 AND T-02**, and band E's routing had **omitted CARL**. **No threshold moved.** Three boundaries sit inside band B — never read one band as the whole verdict. 🔧 **AMENDMENT 1 then took a second CODEX pass:** the T-01 bound is a function of the *retained three weeks* and therefore **revises** — `X > 1,000,000 − (W2+W3+W4)` is the pre-commitment and `383,000/384,000` is only its value on the frozen vintage (**a 617→618K revision moves the bound to 382,000 and a 383K print then fires T-01**). I had written the regenerate-on-revision rule for §3 in the same session I hard-coded a revisable bound in A1.2. Also corrected: my hand-proofs claimed exhaustion *"at any precision"* — false for two of the three (**199,500** and **383,500** are uncovered); they hold **on the whole-thousand grid DOL publishes**, which is narrower than I claimed.

**BOTTOM LINE 9/7 governance lead, rotated 2026-09-07 19:2x (verbatim):**

**🔧 2026-09-07 — NO MARKET DATA MOVED, NO VECTOR SCORED, SCORE UNCHANGED 29/75.** The day's output was preparation and repair. **The 9/10 claims card is frozen three days ahead of its print**, built from a new reusable template (`docket/TEMPLATE_claims_card.md`, BD-19 discharged), bands A–E partition-verified with 0 defects. 🔴 **The card's first act was to refute the docket that spawned it:** the pre-computed mechanical term read `(X−200)/4` and is `(X−212)/4` — w/e Aug 8 is 212K, and the 200K was w/e Aug 1, which had already rolled off — **so on a 206K repeat the docket said the 4-week MA would RISE 1,500 when it will FALL 1,500.** Sign inverted at the modal outcome, and it was BD-19's own predicted failure mode, sitting in the docket. A second find: STATUS's claims run carried **203K** for w/e Aug 22 where FRED now has **204K** — an **unfollowed revision**, not a typo (203K was the 8/27 as-published value), and the third consecutive claims card to catch a revision STATUS had not followed. **B2a cannot see this class — it compares observation DATES, not VALUES.** Earlier: **WQ-193 executed** and **calibration corrected against my own favour — mean Brier 0.342; ≥60% threshold record 0-for-5.** **Eight wrong-reference defects, none self-caught** → L-30.

3b. ⚠️ **READ-CAP: both boot surfaces are back under budget but with little headroom — `STATUS.md` 31,689 B and `LESSONS.md` 28,717 B against 32,550 B.** Adding L-31 pushed LESSONS over and forced rotation 4 in-session. **Assume the next substantive append to either one needs a rotation in the same session.**

---

## § `pickup-closed-20260907-closeout` — PICKUP as it stood at the 2026-09-07 closeout, before the forward-slate rewrite (verbatim)

## NEXT SESSION PICKUP

> 🔒 **Rotation banner + closed items (9/1, 8/28 slates) → `STATUS_DETAIL.md` § `pickup-closed`.** Items 1–3 of the 9/3 slate CLOSED 9/4 (NFP graded; attribution bar lifted).

1. ✅ **WQ-193 DELIVERED 2026-09-07** — charter split, sha `27a5fb87a`, both censuses clean. Full entry → `STATUS_DETAIL.md` § `pickup-rotated-20260907c`.
2. ✅ **CLOSED 2026-09-07 — the six undelivered `NEXUS_BRIEF` SENDING rows are DISPOSITIONED: SEND NOTHING, on the merits.** Each was assessed against today's state (Will-directed); **not one should be sent as written** — one was already delivered by a better packet (the 8/07 EPOP re-spec, verified in both recipients' `inbox/processed/`), one cites a threshold retired 8/07, one is contested by my own current book, the rest carry stale figures under surviving conclusions. 🔑 **A delivery backlog decays.** Full table → `NEXUS_BRIEF.md` § CROSS-DOMAIN; reasoning → `STATUS_DETAIL.md` § `pickup-rotated-20260907c`.
3. 🔴 **OWED, still not started — base-rate the CORRECTIVE, not just the original** (L-25; `35/4 = 8.75×`). *(L-25 demoted to the LESSONS cold index this session, rotation 4; rule retained, worked case in `archive/`.)*
3b. ⚠️ **READ-CAP: both boot surfaces run with almost no headroom** (STATUS ~32.4K, LESSONS ~31.2K vs the 32,550 B budget). **Assume every substantive append needs a rotation in the SAME session** — it did four times today. Detail → `STATUS_DETAIL.md`.
4. **Near-term build priorities: BD-19 ✅ discharged this session · BD-23 · BD-26 · BD-31 🆕 (🟠 — I escalated it to 🔴 and CODEX correctly showed the escalation conflated *automation coverage* with *grading risk*; returned to 🟠).** ⚠️ **These are the near-term ones, NOT the whole register — `BUILD_DEBT.md` carries 15 LIVE rows** and is the source of truth. *(Relabelled 2026-09-07, Will-directed: the line read "Live build debt: BD-19 · BD-23 · BD-26", which presented three near-term items as the entire live set — the same subset-as-whole shape as the eight L-30 defects.)* BD-21 + BD-30 discharged; the checker gate is a 4-case production acceptance set (23 self-tests · 4000-case membership, scope: integers/precision 1 · acceptance). ⛔ **Checker work CLOSED — bounded role, evidence matches it.**
5. ✅ **NEXT: Thu 9/10 08:30, claims w/e Sep 5 — CARD IS FROZEN, 3 days ahead** (`docket/GRADING_CARD_20260910_claims.md`, built from the new `docket/TEMPLATE_claims_card.md`; **BD-19 discharged**). Bands A–E partition-verified, 0 defects. 🔴 **The card's first act was to refute its own docketed setup: the mechanical term was `(X−200)/4` and is `(X−212)/4`** — w/e Aug 8 is 212K, and the 200K is w/e Aug 1 which had already rolled off — **which inverts the sign of the MA move at the modal print** (a 206K repeat: docket said MA +1,500, truth −1,500). `CATALYSTS.tsv` corrected. 🔧 **AMENDMENT 1 + AMENDMENT 1b, both PRE-PRINT (CODEX), frozen original untouched — the bands omitted two EXISTING rules (vector 13's `<200,000 ×4` counter; T-01's MA basis, which also fires CARL), and the T-01 bound was then found to be REVISABLE like §3's.** Live form: **`X > 1,000,000 − (W2+W3+W4)`** — regenerate at the print; `383,000/384,000` is only the frozen-vintage value. Hand-proof scope corrected to the whole-thousand grid. **No threshold moved.** Full narrative → `STATUS_DETAIL.md`; bands → the card. **At grade time: recompute §3 on the as-published vintage FIRST, grade all three axes independently, then `git mv` the card to `docket/graded/` AND build the 9/17 card in the same session** (C2a's recurring-print trigger). Pre-committed and unchanged: `763 / 20,000 = 3.8%` of the L-08 detection floor, **26× below it; no national claims move is attributed to that cohort in any week.**
6. 📅 **9/11 WQ-179** (read-cap) · **9/14** broader conventions — **do not let them hold up authorized maintenance.** 7. 🔒 **Today's repair history (n=8 wrong-reference defects, none self-caught) is recorded ONCE** in `LESSONS.md` L-30. Both items in full → `STATUS_DETAIL.md` § `pickup-rotated-20260907c`.
9. 🔒 **C2-0 SWEEP RE-RUN THIS CLOSEOUT, re-derived from `workbook/PREDICTIONS.tsv` — ZERO rows trip it.** Six OPEN; the only one clearing the ≥60% bar (LAB-19, 60%) **fails the staleness leg** — registered 2026-09-04. Full derivation → `STATUS_DETAIL.md` § `pickup-rotated-20260907c`.
8. 🔒 **PRE-REGISTERED, UNTOUCHED:** v4 JOLTS-August NET bands (~Oct 6) — NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate ≥3.4% ⇒ HOLD 3. **v8 restore-to-3: leg 1 of 2 banked 9/4 (+55K); leg 2 is the Oct 2 print.**

1b-bis. ✅ **ACTION 4 COMPLETE — all three legs.** The third leg (EXIT RULES in C1's sweep list) shipped in the WQ-193 split and is live at `CLAUDE.md:77`, verified by reading the line 2026-09-07; this item had still read *"half done… WILL-GATED"*. Full entry → `STATUS_DETAIL.md` § `pickup-rotated-20260907c`.


---

# § ROTATIONS — 2026-09-10 claims-grade closeout

> ⛔ **Moved, never edited. No figure changed, no score changed, no band changed.** Each block below is the text `STATUS.md` carried immediately before the 2026-09-10 rotation. **`STATUS.md` wins on any live figure** — cite these as what was written on the day, with their own dates.
> **Why rotated:** the 9/10 grade appended to a file with ~660 B of headroom against the binding **32,550 B** READ_CAP budget, so rotation was required in the SAME session — exactly as PICKUP item 6 warned on 9/7. Post-rotation `STATUS.md` = **32,540 B**, i.e. **10 B of headroom**. ⚠️ **That is not lean, it is at the line** — the next append needs a rotation before it, not after.

## § `thresholds-rotated-20260910` — KEY THRESHOLDS rows as they stood at the 2026-09-07 closeout (verbatim, rotated from STATUS.md 2026-09-10)
### row: `Initial claims (4-wk MA basis)` as it stood at the 2026-09-07 closeout

| Initial claims (4-wk MA basis) | **206K / MA 207,250** [w/e Aug 29 · obs 2026-08-29] | <230K drift · 230-250K accelerating (vec 13→3) · **>250K sustained 4+wk = T-01** · **251-300K single = ARM T-01 provisional** · **>300K single = T-02 FIRE** | T-01 🔴 CARL+REGINALD; T-02 🔴 REGINALD (ORANGE→RED)+HENRY. **9/3: 206K single, 42,750 below T-01 on MA basis, 94K below T-02. No fire, no arm.** Run: 200/212/207/**204**/**206**. 🔧 **CORRECTED 2026-09-07 — this read `203`.** STATUS's own MA forces it: `829,000 − 212,000 − 207,000 − 206,000 = 204,000`, and FRED `ICSA` confirms 204,000 [w/e Aug 22]. **RESOLVED as an UNFOLLOWED REVISION, not a typo:** w/e Aug 22 was published at **203,000** on 8/27 (`NEXUS_BRIEF` VIEW row + `workbook/PUBLISHED.tsv` row 59) and has since been revised to **204,000**. The MA (207,250) tracked the revision because `boot.py` refreshes it from FRED `IC4WSA`; the run digit did not, because it was hand-carried from the 8/27 print. **So the auto-refreshed and hand-carried halves of the same row disagreed by 250 and nothing compared them.** 🔴 **Third consecutive claims card to catch a revision STATUS had not followed** (8/13, 8/20, 9/10) — that is a pattern, not three incidents. ⚠️ **B2a cannot catch this class — it compares observation DATES, not VALUES.** Found by the 9/10 card's §1 reconciliation, which is now a template fill-step. |  *[carried: 42,750 · 94K]*

### row: `Initial claims (bull side)` as it stood at the 2026-09-07 closeout

| Initial claims (bull side) | **206K — 21K above the line** | ≤185K ×5 clean sessions = Kill B. **9/3: count stays 0 of 5** — 206K does not start it. Distance WIDENED 3K on this print (18K → 21K). Direction noted honestly; the count is what governs and it is zero | exit-all check |

### row: `Continuing claims` as it stood at the 2026-09-07 closeout

| **Continuing claims** | **1,779K** [w/e Aug 22 · obs 2026-08-22] — **fourth direction-change in six weeks**; range-bound 1,777-1,799K | Vector-7 drop-to-2 needs **<1,750K ×4wk** (**29K away**, and **ZERO** of the four consecutive weeks banked) | vector 7 — **a COST/duration gauge, which is what it actually measures; it is NOT an early-warning instrument and will not be used as one** |


 — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed, no score changed)

📐 **PAYROLL REVISION BIAS — MEASURED 2026-09-07, MOVES NO THRESHOLD** (ALFRED, WQ-175 ② / DOCKET L274; ledger `workbook/PAYROLL_VINTAGES.tsv`). Headline: first→current mean **−66.0K** (`−66.0/10.3 = −6.4` t), **35/44 = 79.5% DOWN**; first→third **−33.5K** stage-OK. ⚠️ **BY REGIME: NOT DETECTED ≠ absent** — CI **[−40K, +33K]**. 🔒 Full derivation + exclusions → `STATUS_DETAIL.md` § `payroll-revision-bias`.

---

## § `calendar-graded-20260910` — MONITORING CALENDAR rows for Sep 4 / Sep 10, before and at the grade (verbatim, rotated from STATUS.md 2026-09-10)
### As they stood BEFORE the 2026-09-10 grade


| 🟡 **Fri Sep 4** | **MSFT/Xbox WARN cohort separations effective** (TX 158 + WA 605 = **763**) | ⛔ **PRE-COMMITTED, INDEPENDENCE_MAP §4: `763 / 20,000 = 3.8%` of the L-08 national detection floor — **26× below it**. I will NOT attribute any national claims move to this cohort in ANY week.** Falls in the w/e Sep 5 week (prints Thu 9/10). Logged, unattributable by construction. |
| 🔴 **Thu Sep 10 08:30** | **Initial claims w/e Sep 5** + CC w/e Aug 29 | 🔒 **CARD FROZEN 2026-09-07, 3 days ahead** → `docket/GRADING_CARD_20260910_claims.md` (first built from the new `docket/TEMPLATE_claims_card.md`). Bands A–E **partition-verified** (`card_partition_check.py`, 0 defects). 🔴 **Roll-off corrected: w/e Aug 8 = 212K rolls off ⇒ mechanical term `(X − 212)/4`, so the MA FALLS below a 212K print.** The docket carried `(X−200)/4`, which inverted the sign at the modal outcome. **Recompute on the as-published vintage BEFORE reading the level (L-02).** |

### STATUS header line as it stood at the 2026-09-07 closeout

**Last Updated:** 2026-09-07 ~18:1x ET *(Labor Day, market closed)* · 🔧 **NO MARKET DATA MOVED; NO VECTOR SCORED; SCORE UNCHANGED 29/75.** ✅ **9/10 CLAIMS CARD FROZEN 3 DAYS AHEAD** (+ Amendment 1, pre-print) off a new template — **BD-19 discharged.** 🔴 **The card refuted its own docket: mechanical term was `(X−200)/4`, is `(X−212)/4` — sign-inverting at the modal print.** See BOTTOM LINE. 🔴 **CALIBRATION CORRECTED AGAINST MY OWN FAVOUR: 4 of 12 predictions were scored at a walked-down confidence — mean Brier 0.299 → 0.342, ≥60% threshold record 0-for-5, not 0-for-4.** **Eight wrong-reference defects found across four review rounds, none self-caught** (recorded once → `LESSONS.md` L-30).

### The graded rows as first written on 2026-09-10, before compression

### MONITORING CALENDAR graded rows Sep 4 / Sep 10 — verbatim, rotated from STATUS.md 2026-09-10

| ✅ **Fri Sep 4** | MSFT/Xbox WARN cohort separations effective (763) | **CLOSED 9/10 — LAPSED-LOW, as pre-committed and without re-reading the outcome.** `763 / 20,000 = 3.8%` of the L-08 floor, `20,000 / 763 = 26.2×` below it ⇒ **no part of the w/e Sep 5 move is attributed to it in EITHER direction.** Claims were flat; that is not evidence the cohort was absorbed. `docket/WARN_COHORT.tsv` rows closed. |
| ✅ **Thu Sep 10 08:30 — GRADED** | Initial claims w/e Sep 5 **206K** + CC w/e Aug 29 **1,774K** | **BAND B / NO ACTION on all five axes; nothing fired, nothing armed, no packet routed** (§7 pre-committed: bands A/B ⇒ STATUS only). Card → `docket/graded/GRADING_CARD_20260910_claims.md` §9. 🔴 **The card's A1.2 regeneration clause fired on its FIRST live use and its named hypothetical occurred to the unit:** retained sum revised `617,000 → 618,000`, T-01 bound moved `383,000 → 382,000`. A 383,000 print would now fire T-01 **and require CARL**; the frozen number would have missed it. |



---

## § `matrix-rotated-20260910` — CONVERGENCE MATRIX vectors 3 / 6 / 10 / 12 graded narrative (verbatim, rotated from STATUS.md 2026-09-10)

### CONVERGENCE MATRIX vector 3 — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed, no score changed)

| 3 | ISM/survey employment | **2** 🟡 | flat | ✅ **GRADED 9/3 off frozen card (`docket/graded/GRADING_CARD_20260903_ISM_SERVICES.md`).** Svs Aug Emp **47.8** [+0.4 from Jul 47.4, 2nd month contraction] < 50 ⇒ **v3 HOLDS at 2**, survey layer stays SPLIT (Mfg Aug 51.2 vs Svs Aug 47.8). Drop-to-1 condition (both surveys >50 same month) NOT met and now further from the line on the Svs side. |  *[carried: 51.2 · 47.8]*

### CONVERGENCE MATRIX vector 6 — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed, no score changed)

| 6 | Long-term unemployed / duration | **3** 🟠 | flat | ✅ **GRADED 9/4.** Aug LT share **27.0%** (1.9M) [USDL-26-1435], up from 25.5% — lands **EXACTLY ON the >27% restore bar without crossing it**. ⛔ **v6 HOLDS at 3**: `27.0` is not `>27`, and the conjunction's second leg is **absent from the release**. **Not rounding up.** Drop-to-2 (<24% ×2) nowhere near. 🔒 → `STATUS_DETAIL.md` § `matrix-graded-20260907`. |

### CONVERGENCE MATRIX vector 10 — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed, no score changed)

| 10 | Healthcare cracking | **1** ⚪ | flat | ✅ **GRADED 9/4: health care Aug +13K [USDL-26-1435] — POSITIVE ⇒ T-08 does NOT fire, v10 HOLDS at 1.** Decelerating hard (+13K vs 12-mo avg **+32K**, and the average itself fell +36K→+32K) — recorded, but **there is no band for deceleration and I will not improvise one.** Net-neg aggregate print → T-08 fires CARL/REGINALD, restore 4 |

### CONVERGENCE MATRIX vector 12 — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed, no score changed)

| 12 | **Public-sector employment** *(renamed 8/07; /75 unchanged)* | **1** ⚪ | flat | ✅ **GRADED 9/4: federal payrolls Aug −5K (ex-USPS −3.3K) [Table B-1] vs the ≤−25K T-13 bar ⇒ does NOT fire; v12 HOLDS at 1.** Per **BD-17** the payroll line alone would not have moved the vector even had it fired. Re-fire needs a new federal RIF authority, **or** a state/local decline persisting 3+ months **and** coinciding with an EPOP drawdown. 🔒 → `STATUS_DETAIL.md` § `matrix-graded-20260907`. |



---

## § `exit-rules-rotated-20260910` — EXIT RULES Kill A bullet + sweep banner, and the LAB-03 / LAB-18 / LAB-19 / C2-0 rows (verbatim, rotated from STATUS.md 2026-09-10)

### EXIT RULES Kill A bullet — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed)

- **Kill A (bull falsification): NFP ≥+200K ×3 consecutive, revised series (L-02).** 🔧 **RUN REFRESHED 2026-09-04 vintage: 63 / 31 / 21 / 162** — zero of the last 3 qualify (`162 ≥ 200` ✗). Dormant. *(This bullet carried the Jul-2 vintage `214 / 148 / 129 / 57` until 2026-09-07 while `§ KEY THRESHOLDS` in the same file carried the 9/4 revised run — same verdict, split stamps, DAEDALUS F4. The verdict never diverged, which is why nothing caught it.)* Standing rule unchanged.

### EXIT RULES sweep banner — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed)

> ⚠️ **SWEEP THIS SECTION AT EVERY C1** — Kill A carried the Jul-2 vintage for 9 weeks while the same file's KEY THRESHOLDS carried the 9/4 one (DAEDALUS F4). ⛔ **The matching `CLAUDE.md` C1 edit is NOT made — it is Will-gated in the charter batch.** Until Will rules, this banner is the only thing carrying the obligation, which is exactly the weaker of the two mechanisms; treat it as a reminder, not a control.

### C2-0 sweep line — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed)

> 🔒 **C2-0 STALE-HIGH-CONFIDENCE SWEEP — RE-RUN 2026-09-02, re-derived from `workbook/PREDICTIONS.tsv`, not read off a list. RESULT: ZERO ROWS TRIP IT** (LAB-03 7% · LAB-08 4% live · LAB-12 30% · LAB-11 50% — all below the ≥60% bar, so gates #3/#5/#12/#13 have nothing to sweep). The 9/1 run and the rotated 8/07 worked block → `STATUS_DETAIL.md` § `predictions-resolved` and § `session-superseded-20260902`.

### LAB-18 row — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed)

| **LAB-19** 🆕 | **The Jun/Jul LF contraction REVERSED, not paused: LF MoM >0 in ≥2 of the 3 remaining 2026 prints** | **60%** | Sep–Nov obs | 🔒 **MECHANISM call (3-for-3 zone) — the deliberate counterpart to LAB-18, and it tests MY OWN CORE TENSION in the direction that would refute it.** 60% sits between the 2000+ and last-23mo base rates. ⚠️ **≥2-of-3 is not survive-all — gate #12 does not bind here.** 🔴 **If TRUE, my CORE TENSION needs rewriting, said at registration.** 🔒 Base rates → `STATUS_DETAIL.md` § `open-prediction-basis`. |

### LAB-19 row — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed)

> 🔒 **Resolved-prediction tables (LAB-10 · LAB-13 · LAB-06 · LAB-17 + earlier resolutions) and the 8/07 sweep-block rotation pointer → `STATUS_DETAIL.md` § `predictions-resolved`** (verbatim, L146 · L148 · L150-159). Ledger of record stays `workbook/PREDICTIONS.tsv`.

### LAB-03 row — verbatim, rotated from STATUS.md 2026-09-10 (no figure changed)

| LAB-08 | BLS benchmark revision >500K downward | 🔧 **4%** *(live diagnostic; **scores AS-MADE at 65%**)* · **Status: `OPEN` — due Q1-2027** | 🔴 **GRADED-BUT-NOT-RESOLVED 2026-08-28** off card §4 BAND E. 🔒 Full reprice path (65→35→15→4%) + carried figures → `STATUS_DETAIL.md` § `lab08-reprice-path` (verbatim, rotated 2026-09-07). |

---

## § `pickup-rotated-20260910` — NEXT SESSION PICKUP + BOTTOM LINE as they stood at the 2026-09-07 closeout (verbatim, rotated from STATUS.md 2026-09-10)
## NEXT SESSION PICKUP

> 🔒 **Closed items (WQ-193 delivered · the six SENDING rows · ACTION 4 · the 9/7 repair history) → `STATUS_DETAIL.md` § `pickup-closed-20260907-closeout`.** This slate is FORWARD work only.

1. 🔴 **THE CLOCK ITEM — Thu 9/10 08:30, claims w/e Sep 5. Card is FROZEN 3 days ahead** (`docket/GRADING_CARD_20260910_claims.md` + Amendments 1/1a/1b, all pre-print; built from `docket/TEMPLATE_claims_card.md`). **Grade order, pre-committed:** ① recompute **BOTH** window-derived quantities on the AS-PUBLISHED vintage *before* reading the level — §3's `ΔMA(X) = (X − 212,000)/4` **and** A1.2's T-01 bound `X > 1,000,000 − (W2+W3+W4)` (frozen value 383,000; **void if the window revises**) · ② grade **three independent axes** — §2 single-print bands A–E, A1.1 vector-13 `<200,000` counter, A1.2 T-01 MA basis · ③ write the outcome into KEY THRESHOLDS + the calendar row · ④ **`git mv` the card to `docket/graded/` AND build the 9/17 card in the same session** (C2a's recurring-print trigger). ⚠️ **MSFT/Xbox cohort (763) is in this week and is NOT attributed in either direction:** `763 / 20,000 = 3.8%` of the L-08 floor, `20,000 / 763 = 26.2×` below it.
2. 📅 **PROME commission L302 — four instruments, due 2026-09-16** (packet in `inbox/processed/`; ACK `PROME/inbox/2026-09-07f`). Order: Indeed operational audit (`VX-LAB-1.04` carries a **182-day-old** figure) → LAB-19 age decomposition → private weekly hours (B-4) → state claims breadth, FL first. **Each item states the decision it could change, including against my thesis, BEFORE any build.** ⛔ Do not assume postings lead hires — test it on my own history; if it does not lead, say so and the row stays diagnostic.
3. 📅 **9/25 — Oct-2 NFP card freeze owed** (`card_required_check.py` flags it MISSING when run at that date — verified). Also 9/25: ALFRED payroll vintage table (WQ-175 ②). **9/11 WQ-179 · 9/14 conventions — do not let them hold up authorized maintenance.**
4. 🔴 **OWED, still not started — base-rate the CORRECTIVE, not just the original** (L-25; `35/4 = 8.75×`). **L-32 is the second instance of this class and it is now n=2 in 10 days** — the trigger to build is a comparative TIMING/performance claim.
5. **Live build debt — `BUILD_DEBT.md` is the register (15 LIVE rows); near-term: BD-23 · BD-26 · BD-31.** BD-19 discharged 9/7. ⛔ BD-26 (no payrolls vector) settles at a full matrix re-grade, **never on a catalyst morning.**
6. ⚠️ **READ-CAP: both boot surfaces run with almost no headroom** — STATUS ~32.4K, LESSONS ~31.2K against the 32,550 B budget. **Assume every substantive append needs a rotation in the SAME session**; it did five times on 9/7.
7. 🔒 **PRE-REGISTERED, UNTOUCHED:** v4 JOLTS-August NET bands (~Oct 6) — NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate ≥3.4% ⇒ HOLD 3. **v8 restore-to-3: leg 1 banked 9/4 (+55K); leg 2 is the Oct 2 print.**
8. 🔒 **C2-0 SWEEP RE-DERIVED AT THIS CLOSEOUT from `workbook/PREDICTIONS.tsv` (not read off a list) — ZERO rows trip it.** Six OPEN: LAB-03 7% · LAB-08 4% · LAB-11 50% · LAB-12 8% · LAB-18 15% · LAB-19 60%. Only LAB-19 clears the ≥60% bar and it **fails the staleness leg** (registered 2026-09-04, 3 days).
9. 🔒 **C5 RETIREMENT CHECK RUN — nothing eligible, and the reasons are recorded so it is not re-litigated:** `STATUS_archive_20260702.md` (67d, 0 refs inside LABOR) **is referenced from `AGENTS/CORAL/inbox/processed/` — moving it breaks a path another desk has logged**, so it stays; `ARCH_REPORT_20260626.md` has 0 refs repo-wide but its last commit is **45 days**, under the 60-day bar on the git clock (the preferred clock — mtime is restamped by sync).

## BOTTOM LINE

**🔧 2026-09-07 — NO MARKET DATA MOVED, NO VECTOR SCORED, SCORE UNCHANGED 29/75.** The domain read is unchanged from the 9/4 grade: claims **206K / MA 207,250** [w/e Aug 29], CC **1,779K**, U-3 **4.1%** on a labor force that grew **+683K**, NFP **+162K**. Nothing fired; nothing is close except freeze-thaw **LEG B, 0.1pp away**.

**The day's output was preparation and repair, and it is worth what it caught.** The **9/10 claims card is frozen three days ahead** off a new reusable template (**BD-19 discharged**), bands partition-verified, 0 defects. 🔴 **The card refuted the docket that spawned it:** the pre-computed mechanical term read `(X−200)/4` and is **`(X−212)/4`** — on a 206K repeat the docket said the 4-week MA would *rise* 1,500 when it will *fall* 1,500. **Sign inverted at the modal outcome, and it was BD-19's own predicted failure mode sitting in the docket.** Two further finds: STATUS carried an **unfollowed revision** (203K→204K, w/e Aug 22 — `B2a` compares obs DATES, not VALUES, so it cannot see this class), and the bands **omitted two existing decision rules** (vector 13's `<200,000` counter; T-01's MA basis, which also routes **CARL** — previously omitted from band E).

🔴 **THE HONEST TALLY, COUNTED RATHER THAN ASSERTED** *(I first wrote "ten" here without dividing — the exact L-32 trigger, caught in the same closeout that recorded it).* **CODEX pass 1: 6 · CODEX pass 2: 5 · PROME: 1 ⇒ `6+5+1 = 12` found by others. Self-caught: 2. Total `12+2 = 14`; self-caught share `2/14 = 14%`.** The two I found were the frozen-half edit and a latent `CARD:`-matching-inside-`NOCARD:` bug — **both surfaced by checks I had just written, neither by re-reading my own prose.** *(Separately, the 9/7 morning session's 8 wrong-reference defects, none self-caught, are recorded once in L-30 and are NOT re-counted here.)* ⇒ **L-31** (a DERIVED parameter ages on a different clock than the level it came from, and only the level has a freshness check) and **L-32** (the rule I broke sat in my own charter, written after the identical break 10 days earlier — it failed because the number was an *aside*, had no external source so recall replaced measurement, and ran in my favour).

🔒 **The 9/4 NFP-grade narrative** (headline call missed; count layer healing; household survey cutting against this book) → `STATUS_DETAIL.md` § `bottom-line-rotated-20260907c`.

**Next — Thu Sep 10 08:30, claims w/e Sep 5.** Grade off the frozen card: recompute **both** window-derived quantities on the as-published vintage first, grade **three independent axes**, then archive the card and build the 9/17 one in the same session. **Pre-committed and unchanged: the MSFT/Xbox cohort is `763 / 20,000 = 3.8%` of the L-08 floor, `20,000 / 763 = 26.2×` below it — not attributed in either direction.** Then PROME's L302 commission (9/16), the Oct-2 NFP card freeze (9/25), JOLTS August (~Oct 6) and **NFP September Fri Oct 2**, which supplies leg 2 of vector 8's restore counter.


---

## § `pickup-rotated-20260910b` — NEXT SESSION PICKUP items 6-8 as first written on 2026-09-10 (verbatim, rotated from STATUS.md 2026-09-10)

### NEXT SESSION PICKUP items 6-8 — verbatim, rotated from STATUS.md 2026-09-10

6. 🔴 **STILL NOT STARTED — base-rate the CORRECTIVE, not just the original** (L-25; `35/4 = 8.75×`). L-32 is the second instance; trigger to build is a comparative TIMING/performance claim.
7. **Live build debt — `BUILD_DEBT.md`; near-term BD-23 · BD-26 · BD-31 · BD-13.** ⚠️ **BD-13 (WA ESD primary for the MSFT 605 never pulled) is now CLOSED-BY-LAPSE, not discharged** — the cohort lapsed LOW so the primary no longer matters for attribution, but the row was carried as "verified" on two secondaries for 13 days and that defect is unfixed in kind.
8. 🔒 **PRE-REGISTERED, UNTOUCHED:** v4 JOLTS-August NET bands (~Oct 6) — NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate ≥3.4% ⇒ HOLD 3. **v8 restore-to-3: leg 1 banked 9/4 (+55K); leg 2 is the Oct 2 print.**

---

## § `hotcold-split-inventory` — STATUS.md header navigation block — the full HOT/COLD inventory and dated re-trigger (verbatim, rotated from STATUS.md 2026-09-10)

### STATUS.md header navigation block (HOT/COLD split + dated re-trigger) — verbatim, rotated 2026-09-10

> 🔒 **HOT/COLD SPLIT 2026-09-02 — cold half is `AGENTS/LABOR/STATUS_DETAIL.md`.** This file (`STATUS.md`) is the **HOT half and is canonical for every live figure, band, score and open grade**. Moved to the cold half, **verbatim and contiguous, no figure changed**: CORE TENSION (full) · the matrix `Key Signal`+`Indep` evidence columns and its re-grade notes · SIGNAL DASHBOARD (full) · no-fire/diagnostic threshold rows · DANGER WINDOW graded rows · resolved predictions · graded calendar rows · discharged inbox windows · closed pickup items. **Read it on demand — it is NOT a boot read.**
> 📅 **DATED RE-TRIGGER (READ_CAP rule 7):** split 2026-09-02 at **53,375 B → this file**; **re-measure at every closeout append and unconditionally on 2026-10-02, whichever first** (`python3 scripts/read_cap_check.py --agent LABOR`). Budget **32,550 B** (binding, root CLAUDE.md Data Hygiene); rotate again at ≥24,412 B. *This is a dated re-trigger, not a claim that the file is lean.*
 — verbatim, rotated from STATUS.md 2026-09-10



---

## § `bottom-line-rotated-20260910` — BOTTOM LINE paragraphs (card regenerations / Canada row) as first written on 2026-09-10 (verbatim, rotated from STATUS.md 2026-09-10)

### BOTTOM LINE paragraphs (card-regenerations · Canada row) — verbatim, rotated from STATUS.md 2026-09-10

**THE CARD EARNED ITS KEEP ON THE REGENERATIONS, NOT THE GRADE.** ✅ **A1.2's clause fired on its FIRST live use and the hypothetical it wrote three days earlier occurred to the unit:** it said *"if the retained sum revises 617,000 → 618,000, the bound moves to `X > 382,000`"*; w/e Aug 29 revised 206→207, the sum went 617,000 → 618,000, and the T-01 bound moved **383,000 → 382,000**. A 383,000 print would now fire T-01 **and require CARL**, where the frozen number would have missed it. 🔧 **And the same step found a NEW defect in my own card:** §3 has two computed columns on **two clocks** — `ΔMA` depends only on `R` (unmoved, exact) while `MA_next` depends on the retained sum (moved, so **every row rotted by +250**). The card said "regenerate §3's table" without saying which half could rot. **That is L-31 — a derived parameter ages on a different clock than the level it came from — realized ONE PRINT after L-31 was written.** Fixed forward in the 9/17 card; the template fix is still owed (PICKUP 4).

🔴 **THE CANADA ROW: GRADED, AND THE HONEST ANSWER IS "NO EVIDENCE", NOT "NO EFFECT".** Counter-tariffs on CA$27.6B took effect 9/8; **no WARN filing and no announced furlough at any US agricultural-equipment or pulp-and-paper exporter cites them.** ⚠️ **Tagged SEARCH-NOT-FOUND, explicitly NOT verified-absent** — the search was bounded web only and **four state WARN primaries are named and unchecked** (IL/MN/IA/WI). **Two days has no power anyway:** WARN's 60-day rule puts a 9/8-caused separation at ~Nov 7, and the framework's WARN→claims lag is a further 6 weeks. **Re-docketed 2026-10-08.** 🔴 **The one finding that cuts against the easy read: every named layoff the search returned runs the OTHER way** — RYAM Témiscaming, ~400–425 workers, caused by **US** tariffs on **Canadian** goods. That is Canadian employment, it is not mine, and importing it as counter-tariff evidence would be a sign error on the transmission leg.

---


## `wq214-vintage-sweep-installed-20260910`
**2026-09-10 18:0x ET — rotated verbatim from `STATUS.md` NEXT SESSION PICKUP item 9 at the closeout that wrote it (C1 rotate rule; the hot half was 746 B over the 32,550 B budget with it in place).**

✅ **WQ-214 LANDED (Will-approved, Decision Deck tap 2026-09-10 20:42Z; PROME packet `inbox/processed/2026-09-10_from-PROME_WQ-214-RULED-…`).** `CLAUDE.md` C1 now carries the **EXIT-RULES VINTAGE SWEEP as an unconditional step** — a sibling bullet to the conditional SPINE-TOKEN SWEEP, which could not cover it: **an input vintage rolls even when no LABOR series "changed"**, so the conditional sweep never fired on the defect it was standing next to. Bought by DAEDALUS F4 — Kill A carried a 9-week-stale NFP vintage while KEY THRESHOLDS in the same file carried the current one.

The `STATUS.md:101` reminder banner is **retired** (line number verified at the file before the edit). It had said, of itself, *"this banner is the only thing carrying the obligation: a reminder, not a control."* That is now false in the good direction — the obligation is a charter control and the banner's own stated condition for retirement was met.

**First live run of the control, same session:** 4/4 rails current, no repair owed — stamped on the § EXIT RULES header.

**Also this session:** a duplicated `LAB-18` row (two copies, the second lacking the *"3–4× typical EPOP MoM"* sizing clause) was removed from the PREDICTIONS table. Measure the file with `scripts/read_cap_check.py --agent LABOR`, never from a figure written here — a self-describing byte count is stale at the next edit (root canon, § Session Process Controls).

**Per-rail enumeration, rotated VERBATIM from the `STATUS.md` § EXIT RULES header stamp at the same closeout (hot half was 499 B over budget with it inline):**

🔧 **VINTAGE SWEEP (C1, now UNCONDITIONAL — WQ-214): run 2026-09-10 18:0x ET, 4/4 rails CURRENT, no repair owed.** Kill A on the 9/4 NFP vintage (63/31/21/162; next NFP 10/02) · Kill B on claims w/e Sep 5 (206K, `206−185 = 21,000` above the line, 0 of 5) · FREEZE-THAW v2 legs A/B/C on 9/4 NFP + Aug EPOP 59.1 + Jul/Jun-rev JOLTS (next JOLTS ~10/06) · break-confirm on the 206,000 4-wk MA. **First run of the control; it found nothing, which is the outcome a control is allowed to have.**


---

## § `pickup-rotated-20260917` — NEXT SESSION PICKUP as it stood at the 2026-09-10 closeout (verbatim, rotated from STATUS.md 2026-09-17; no figure changed)

## NEXT SESSION PICKUP

> 🔒 **The 2026-09-07 slate (items 1/4/6/8/9 as written) → `STATUS_DETAIL.md` § `pickup-rotated-20260910`.** This slate is FORWARD work only.

1. 🔴 **THE CLOCK ITEM — Wed 9/16, PROME commission L302, four instruments.** ✅ **NOW ON `docket/CATALYSTS.tsv`** (registered 9/10 off PROME's packet — before this it lived only in a STATUS line and `catalyst_countdown.py`, which iterates by DATE, could not see it; **third instance of the DAEDALUS F5 class**). Order: Indeed operational audit (`VX-LAB-1.04`, 182-day-old figure) → LAB-19 age decomposition → private weekly hours (B-4) → state claims breadth, **FL first**. **Each item states the decision it could change, INCLUDING against my thesis, BEFORE any build.** ⛔ Do not assume postings lead hires — test it on my own history; if it does not lead, say so and the row stays diagnostic.
2. 📅 **Thu 9/17 08:30 — claims w/e Sep 12. Card is FROZEN** (`docket/graded/GRADING_CARD_20260917_claims.md`). **Grade order, pre-committed:** ① regenerate the **THREE** window-derived quantities on the as-published vintage *before* reading the level — §3's `ΔMA` term, §3's **`MA_next` column** (it rots independently — that is this week's find), §5a's T-01 bound `X > 1,000,000 − (W2+W3+W4)`, frozen at **383,000** · ② grade **four axes** (§2 · §5a · §5b · §5c) separately · ③ write the outcome into KEY THRESHOLDS + the calendar row · ④ **`git mv` the card to `docket/graded/` AND build the 9/24 card in the same session.** ⛔ **No WARN cohort is registered for the w/e Sep 12 week** — if one appears, size it against the L-08 floor (~20,000) BEFORE the print, not after.
3. 📅 **9/25 ×2 — Oct-2 NFP card freeze + ALFRED payroll vintage table (WQ-175 ②).** The card must satisfy gate #14 and **enumerate BOTH LFPR directions at every U-3 level** (L-27 partition defect). Recompute freeze-thaw LEG A on the revised vintage BEFORE reading September (L-02).
4. 🆕 **9/10 FIND — TEMPLATE FIX OWED, and it is small: split `ΔMA` from `MA_next` everywhere a card computes them.** They depend on different inputs (`R` vs the retained sum) and therefore age on different clocks; the 9/10 card presented them as one object and `MA_next` went stale by +250 on a 1,000-unit revision while `ΔMA` was exact. **Already applied to the 9/17 card §3; not yet applied to `docket/TEMPLATE_claims_card.md`.** → **L-31 realized ONE PRINT after L-31 was written**, which is the argument for mechanizing rather than remembering.
5. 📅 **2026-10-08 — Canada counter-tariff US-exporter employment re-check #1** (re-dated from 9/8 today after a NO-EVIDENCE grade). **Named and unchecked: IL DCEO, MN DEED, IA Workforce Development, WI DWD WARN primaries.** ⚠️ **The grade is SEARCH-NOT-FOUND, not verified-absent** — upgrading it requires those four primaries, per the fleet rule that a broader grep is not an upgrade.
6. 🔴 **STILL NOT STARTED — base-rate the CORRECTIVE, not just the original** (L-25; `35/4 = 8.75×`; L-32 is instance n=2). Trigger to build = a comparative TIMING/performance claim. **Build debt → `BUILD_DEBT.md`; near-term BD-23 · BD-26 · BD-31 · BD-13.** ⚠️ **BD-13 is CLOSED-BY-LAPSE, not discharged** — the MSFT 605 lapsed LOW so its WA-ESD primary no longer matters for attribution, but the row was carried as *"verified"* on two secondaries for 13 days and that defect is unfixed in kind. 🔒 Full text → `STATUS_DETAIL.md` § `pickup-rotated-20260910b`.
7. 🔒 **PRE-REGISTERED, UNTOUCHED:** v4 JOLTS-August NET bands (~Oct 6) — NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate ≥3.4% ⇒ HOLD 3. **v8 restore-to-3: leg 1 banked 9/4 (+55K); leg 2 is the Oct 2 print.**
8. 🔒 **C2-0 SWEEP RE-RUN 9/10 from `workbook/PREDICTIONS.tsv` — ZERO rows trip it.** Six OPEN: LAB-03 7% · LAB-08 4% · LAB-11 50% · LAB-12 8% · LAB-18 15% · LAB-19 60%. Only LAB-19 clears ≥60% and it fails the 60-day staleness leg (registered 9/4). 🔧 **BUT the as-made values moved today:** LAB-03 scores **as-made 65%** and LAB-11 **as-made 55%** at resolution (DAEDALUS H2, re-derived at the artifact). **LAB-03 is therefore a ≥60% threshold row in a book that is 0-for-5 there** — the live 7% protects nothing.
9. ✅ **9/10 EVE — WQ-214 LANDED: the EXIT-RULES VINTAGE SWEEP is now an UNCONDITIONAL C1 step; the `:101` banner is retired.** First run: **4/4 rails current**. Nothing further owed before 9/17 claims. 🔒 → `STATUS_DETAIL.md` § `wq214-vintage-sweep-installed-20260910`.

## § `bottom-line-rotated-20260917` — BOTTOM LINE as it stood at the 2026-09-10 closeout (verbatim, rotated from STATUS.md 2026-09-17; no figure changed)

## BOTTOM LINE

**✅ 2026-09-10 — CLAIMS GRADED, NOTHING FIRED, SCORE UNCHANGED 29/75.** Initial claims **206,000** [w/e Sep 5, DOL 9/10 08:30, primary] — **flat WoW** on a prior revised up 1,000; 4-wk MA **206,000** (−1,500); continuing claims **1,774,000** [w/e Aug 29] (−1,000, prior revised down 4,000); IUR **1.2%**. **BAND B / NO ACTION on all five pre-committed axes** — single-print, vector-13 counter, T-01 MA basis, continuing-claims, Kill B. **Zero fired, zero armed, no packet routed**, exactly as §7 pre-committed for bands A/B. **The realization channel still has not turned, and one flat week is not evidence that it won't.**

🔴 **THE MA FELL 1,500 WHILE THE LEVEL DID NOT MOVE, AND THAT IS ARITHMETIC.** `R` = w/e Aug 8 = 212,000 left the window: `ΔMA = (206,000 − 212,000)/4 = −1,500`, which is what DOL published, to the unit. **The docketed term `(X−200)/4` would have said `+1,500` — the sign inversion the 9/7 card predicted, realized at the modal print.** ⚠️ **Next week is not comparable and a reader will think it is:** the roll-off becomes 207,000, so an identical 206K print gives ΔMA **−250** — `1,500/250 = 6.0×` smaller — which would read as "improvement slowing" and is nothing of the kind.

**THE CARD EARNED ITS KEEP ON THE REGENERATIONS, NOT THE GRADE.** ✅ **A1.2's clause fired on its FIRST live use and the hypothetical it wrote three days earlier occurred to the unit:** retained sum `617,000 → 618,000`, T-01 bound **`383,000 → 382,000`**. A 383,000 print would now fire T-01 **and require CARL**, where the frozen number would have missed it. 🔧 **The same step found a NEW defect in my own card:** §3 has two computed columns on **two clocks** — `ΔMA` depends only on `R` (unmoved, exact) while `MA_next` depends on the retained sum (moved ⇒ **every row rotted by +250**). The card said *"regenerate §3's table"* without saying which half could rot. **That is L-31 realized ONE PRINT after L-31 was written.** Fixed forward in the 9/17 card; the template fix is still owed (PICKUP 4).

⛔ **TWO THINGS I AM DELIBERATELY NOT CLAIMING.** ① **The "card catches a revision STATUS had not followed" count stays at THREE** (8/13, 8/20, 9/10) — today's two revisions arrived **with** the release, so STATUS could not have followed them and did not fail to. Counting them would inflate a self-critical statistic in the *flattering* direction. ② **The MSFT/Xbox cohort (763) is not attributed in either direction:** `763 / 20,000 = 3.8%` of the L-08 floor, `20,000 / 763 = 26.2×` below it. **Claims were flat — that is not evidence the cohort was absorbed, and a rise would not have been evidence it wasn't.**

🔴 **THE CANADA ROW: GRADED, AND THE HONEST ANSWER IS "NO EVIDENCE", NOT "NO EFFECT".** Counter-tariffs on CA$27.6B took effect 9/8; **no WARN filing and no announced furlough at any US ag-equipment or pulp-and-paper exporter cites them.** ⚠️ **Tagged SEARCH-NOT-FOUND, explicitly NOT verified-absent** — bounded web search only, with **four state WARN primaries named and unchecked** (IL/MN/IA/WI). **Two days has no power anyway:** WARN's 60-day rule puts a 9/8-caused separation at ~Nov 7, and the WARN→claims lag is a further 6 weeks. **Re-docketed 2026-10-08.** 🔴 **The finding that cuts against the easy read: every named layoff the search returned runs the OTHER way** — RYAM Témiscaming, ~400–425 workers, caused by **US** tariffs on **Canadian** goods. That is Canadian employment, not mine; importing it as counter-tariff evidence would be a sign error on the transmission leg.

**Next — Wed 9/16 the L302 commission (now on the ledger, where a boot can see it), then Thu 9/17 claims off the frozen card.** Then the Oct-2 NFP card freeze and ALFRED vintage table (9/25), JOLTS August (~Oct 6), and **NFP September Fri Oct 2**, which supplies leg 2 of vector 8's restore counter.

## § `thresholds-rotated-20260917` — KEY THRESHOLDS claims rows + header + calendar row + PENDING INPUTS line + matrix v7/v13 rows as they stood 2026-09-10 (verbatim, rotated from STATUS.md 2026-09-17; no figure changed)

### STATUS header line as it stood at the 2026-09-10 closeout
**Last Updated:** 2026-09-10 18:0x ET *(eve: WQ-214 installed; WALTER lane drained)* · prior 11:1x ET *(claims print day; PROME-spawned WQ-184 L0 due-row session)* · ✅ **CLAIMS w/e Sep 5 GRADED off the frozen card: 206K → BAND B / NO ACTION on all five axes; ZERO of five pre-committed conditions fired. SCORE UNCHANGED 29/75; NO VECTOR MOVED.** 🔴 **The 4-wk MA fell 1,500 on a FLAT level — mechanical, not signal.** ✅ **The card's A1.2 regeneration clause fired on its first live use and its 9/7 hypothetical occurred to the unit.** 🔧 **New defect found AT GRADE: §3's two computed columns age on two clocks — `ΔMA` survived, every `MA_next` value rotted by +250 (L-31, one print after L-31 was written).** ✅ **9/17 card FROZEN 7d ahead · inbox DRAINED 5/5 · Canada counter-tariff row GRADED (no US-exporter employment evidence, SEARCH-NOT-FOUND) and re-docketed 2026-10-08.** See BOTTOM LINE.

### KEY THRESHOLDS — initial claims (MA basis) row, 2026-09-10 vintage
| Initial claims (4-wk MA basis) | **206K / MA 206,000** [w/e Sep 5 · obs 2026-09-05 · **DOL 2026-09-10**] | <230K drift · 230-250K accelerating (vec 13→3) · **>250K sustained 4+wk = T-01** · **251-300K single = ARM T-01 provisional** · **>300K single = T-02 FIRE** | T-01 🔴 CARL+REGINALD; T-02 🔴 REGINALD (ORANGE→RED)+HENRY. ✅ **GRADED 9/10 → BAND B / NO ACTION, ZERO fired** (card `docket/graded/GRADING_CARD_20260910_claims.md`). `250,000 − 206,000 = 44,000` below T-01 on MA basis (**gap WIDENED 1,250**); `300,000 − 206,000 = 94,000` below T-02. Run **200/212/207/204/207/206** *(w/e Aug 29 revised 206→207 WITH this release)*. 🔴 **MA −1,500 on a FLAT level is mechanical:** `ΔMA = (206,000 − 212,000)/4 = −1,500`, matching DOL exactly; the docketed `(X−200)/4` said **+1,500**. ⚠️ Next week the term is **`(X − 207,000)/4`** ⇒ same 206K gives **−250**. 🔒 9/7 unfollowed-revision narrative → `STATUS_DETAIL.md` § `thresholds-rotated-20260910`. |

### KEY THRESHOLDS — initial claims (bull side) row, 2026-09-10 vintage
| Initial claims (bull side) | **206K — `206,000 − 185,000 = 21,000` above the line** | ≤185K ×5 clean sessions = Kill B. **9/10: count stays 0 of 5.** Distance UNCHANGED from 9/3 (level flat) | exit-all check |

### KEY THRESHOLDS — continuing claims row, 2026-09-10 vintage
| **Continuing claims** | **1,774K** [w/e Aug 29 · obs 2026-08-29 · DOL 2026-09-10] — −1,000 WoW on a prior **revised DOWN 4,000** (1,779K → 1,775K); 4-wk MA 1,779K (−1,750); IUR **1.2%** | Vector-7 drop-to-2 needs **<1,750K ×4wk** (`1,774,000 − 1,750,000 = **24,000** away`, **ZERO** of four banked) | vector 7 — **a COST/duration gauge; NOT an early-warning instrument and will not be used as one.** ⚠️ **True WoW move is −1,000, not −5,000** — the 29K distance published 9/7 was against a 1,779K since revised to 1,775K |

### MONITORING CALENDAR — the Sep 17 forward row as written 2026-09-10
| 🔴 **Thu Sep 17 08:30** | **Initial claims w/e Sep 12** + CC w/e Sep 5 | 🔒 **CARD FROZEN 2026-09-10, 7 days ahead** → `docket/graded/GRADING_CARD_20260917_claims.md` (built at the closeout that graded the 9/10 card — C2a's recurring trigger). Partition check: **4 tables, 1 verified, 3 hand-proved, 0 DEFECTS.** 🔴 **Roll-off week CHANGES: `R` = w/e Aug 15 = 207K ⇒ term `(X − 207,000)/4`.** T-01 MA bound **`X > 383,000`** — **re-solve at the print.** |

### PENDING INPUTS — drained line as written 2026-09-10
> 🟢 **DRAINED 2026-09-10 — both lanes empty by `ls`.** All 5 items consumed this session (3 top-level: DAEDALUS as-made H2, PROME L302 ledger gap, HAWK Canada perimeter; 2 WALTER: SIG-W-20260908-006/-009, `board_log.tsv` rows written, files `git mv`d to `processed/`). 🔒 Prior windows → `STATUS_DETAIL.md` § `pending-inputs-20260904`.

### CONVERGENCE MATRIX rows v7 / v13 as they stood 2026-09-10
| 7 | UI exhaustion / CC grind | **3** 🟠 | flat | CC <1,750K × 4 wk → exhaustion pipeline draining, drop to 2 |
| 13 | Claims / shadow gap | **2** 🟡 | flat | >250K sustained → T-01 🔴 CARL/REGINALD; **<200K ×4 → drop to 1 (count now 0 of 4 — RESET, the streak died at w/e Aug 1's revision to 200K)** |  *[carried: 207 · −23 · 300K · 1.1%]*

## § `calendar-graded-20260917` — claims w/e Sep 12 GRADED off `docket/graded/GRADING_CARD_20260917_claims.md` (written 2026-09-17 08:4x ET)

**Primary:** DOL/ETA news release, embargo line *"8:30 A.M. (Eastern) Thursday, September 17, 2026"* — text extracted from the release PDF (`https://www.dol.gov/ui/data.pdf`, fetched 08:30–08:34 ET), never from a summary of it (see L-33).

| Series | As published 9/17 | Prior (as published) | Change |
|---|---|---|---|
| Initial claims SA, w/e Sep 12 (advance) | **196,000** | 206,000 (**unrevised**) | **−10,000** |
| 4-wk MA SA | **203,250** | 206,000 (unrevised) | **−2,750** |
| Initial claims NSA | 152,286 | 176,916 | −24,630 (−13.9%); seasonal factors expected −16,515 (−9.3%) |
| Yr-ago SA / NSA (w/e Sep 13 2025) | 233,000 / 195,433 | — | — |
| Continuing claims SA, w/e Sep 5 (advance) | **1,730,000** | 1,769,000 (**revised DOWN 5,000** from 1,774,000) | **−39,000** |
| CC 4-wk MA SA | 1,761,250 | 1,777,750 (rev. down 1,250 from 1,779,000) | −16,500 |
| Insured unemployment rate SA / NSA | **1.1%** / 1.0% | 1.2% / 1.1% | −0.1 / −0.1 |
| CC NSA | 1,577,344 | 1,671,605 | −94,261 (−5.6%); expected −58,374 (−3.5%) |
| Yr-ago CC SA / NSA | 1,925,000 / 1,759,884 | — | — |
| UCFE / UCX initial (w/e Sep 5) | 398 / 495 | 388 / 409 | +10 / +86 |

**State colour (w/e Sep 5, from the release):** largest increases MI +2,075 · CA +1,967 · WA +952 · NJ +686 · NE +606; largest decreases NY −3,790 · KY −778 · AR −367 · RI −200 · HI −197. **Florida in neither list.**

### ① Regeneration on the as-published vintage (card §4 order, BEFORE reading the level)
- Window `W1/W2/W3/W4` = w/e Aug 22 **204,000** · Aug 29 **207,000** · Sep 5 **206,000** (unrevised) · Sep 12 **196,000**. `(204,000 + 207,000 + 206,000 + 196,000)/4 = 813,000/4 = 203,250` ✅ equals DOL's MA to the unit.
- `R` = w/e Aug 15 = 207,000, unmoved ⇒ **`ΔMA = (196,000 − 207,000)/4 = −2,750`** ✅ matches DOL's published −2,750 exactly.
- Retained sum `W2+W3+W4 = 617,000`, **unchanged** (no retained week revised) ⇒ §3's `MA_next` column and §5a's T-01 bound **`X > 383,000` both stood** — the first week since the card series began that nothing was void at the print.

### ② Four axes graded separately
| Axis | Reading | Band | Pre-committed assignment | Result |
|---|---|---|---|---|
| §2 single print | 196,000 | **B** (186,000–229,000) | NO ACTION | ✅ no action, no packet |
| §5a T-01 MA basis | 196,000 vs bound 383,000 | **T01-a** | T-01 does NOT fire | ✅ MA 203,250; `250,000 − 203,250 = 46,750` away, **widened 2,750** |
| §5b vector-13 `<200,000` | 196,000 ≤ 199,000 | **V13-a** | counter **0 → 1 of 4** | 🔧 **STATE CHANGE** — score unmoved (drop-to-1 needs 4 consecutive; a ≥200,000 print RESETS) |
| §5c continuing claims | 1,730,000 < 1,750,000 | **CC-1** | vector-7 count **0 → 1 of 4** | 🔧 **STATE CHANGE** — `1,750,000 − 1,730,000 = 20,000` inside the bar; score unmoved |
| Kill B (band A) | 196,000 > 185,000 | — | count stays **0 of 5** | `196,000 − 185,000 = 11,000` above the line (was 21,000) |
| T-02 (band E) | — | — | — | `300,000 − 196,000 = 104,000` away |
| LAB-03 (7%) | — | — | — | `250,000 − 196,000 = 54,000` away; **confidence not moved** |

**Routing per §7:** bands A/B and CC-1 are STATUS-only. **Nothing routed, nothing armed.** Two counters at 1-of-4 are two weeks from nothing; **one week is not a streak, in either direction.**

**What the level is and is not.** 196,000 is the **third print ≤196,000 in 120 weeks** (189,000 w/e Jul 18 · 190,000 w/e Apr 25 · 196,000 w/e Sep 12; FRED ICSA, 120 obs). The NSA drop (−13.9%) overshot the seasonal expectation (−9.3%) by 4.6pp — that is the entire SA decline, and **NSA/YoY grade nothing on this card.** A benign print is not hawkish fuel (7/29 FOMC grade); it is nothing.

### ③ 9/24 card built in the same session (C2a recurring trigger)
`R` = w/e Aug 22 = **204,000** ⇒ **`ΔMA = (X − 204,000)/4`**; retained `207,000 + 206,000 + 196,000 = 609,000` ⇒ **T-01 MA bound `X > 391,000`** (was 383,000 — moved 8,000 because a 196,000 replaced a 204,000 in the retained trio). Modal repeat 196,000 ⇒ `MA_next = (609,000 + 196,000)/4 = 201,250`, `ΔMA = −2,000`. **Counters carried onto the card: v13 1 of 4 · v7 1 of 4 · Kill B 0 of 5.**

### Shadow-adjusted basis — what PROME's dashboard shows and why LABOR does not quote it
`FORGE/tools/market-data/config.py` L116-119 carries `"shadow_adj": {"label": "est w/ shadow adj", "add": 55000}` on the Init Claims row — a **flat +55,000 constant added to the FRED level** (206,000 + 55,000 = 261,000 on 9/16; 196,000 + 55,000 = **251,000** today). **SEARCH-NOT-FOUND** for any derivation of the 55,000 in `STATUS.md`, `STATUS_DETAIL.md`, `workbook/KB.tsv` (grep `shadow` · `55,000` · `55K`; the only "shadow" row is KB-LAB-076, federal separations, unrelated). **LABOR's bands are denominated in the RAW SA advance figure and every LABOR figure is RAW SA.** ⚠️ **251,000 sits in MY band D (251,000–300,000 = ARM T-01 provisional)** — a reader who grades the adjusted display against LABOR's bands will arm a trigger that the instrument did not fire. Asked PROME (memo 9/17) to source the constant or retire the parallel display.

## § `l302-instruments-20260917` — the four-instrument COMMISSION (DOCKET L302), cold detail (written 2026-09-17 08:4x ET)

**Rule carried on every item (PROME packet 9/7, Codex):** the decision this evidence could change — INCLUDING against LABOR's thesis — written before any build; history and arithmetic here, current reading + decision consequence on the boot path only. **Disposition vocabulary:** built / diagnostic / declined-with-reason. **All four land DIAGNOSTIC; none earns a band (L-15: base-rate a threshold before building it — none is base-rated yet).**

### ① Indeed postings — OPERATIONAL AUDIT (disposition: DIAGNOSTIC, tracker VERIFIED LIVE; VX row SUPERSEDED)
| Audit item | Finding | Source |
|---|---|---|
| Feed | `github.com/hiring-lab/job_postings_tracker` raw CSV, no auth; national + state files pulled 2026-09-17 08:3x ET | tracker run + direct curl |
| Latest observation | **2026-09-11** (pulled 9/17 = **6-day lag**); series starts 2020-02-01, n=2,415 daily obs | `aggregate_job_postings_US.csv` |
| Units | SA index, **% change vs Feb-1-2020 = 100**, **7-day trailing average**; national splits `new postings` (flow, ≤7d on Indeed) from `total postings` (stock); states carry ONE blended index | repo README §Methodology |
| Revision behaviour | **Whole history re-seasonally-adjusted**: Bundesbank daily-SA method adopted Nov 2024; projected seasonal factors for the current year come from the preceding 3 years ⇒ **every series revises when factors are re-estimated**; README: *"Historical numbers have been revised and may differ from previously reported values"* | README |
| FRED mirror | `IHLIDXUS` 2026-09-11 = **103.15** — identical to the repo's total-postings value ⇒ same feed, FRED adds nothing | `fetch.py fred IHLIDXUS` |
| Refresh cadence | weekly per README (commit-date probe via GitHub API returned no dates this session — NOT verified; cadence is README-stated) | — |
| Consumers (fleet grep) | `AGENTS/LABOR/workbook/VX.tsv` (FROZEN) · `AGENTS/LABOR/workbook/KB.tsv` · `AGENTS/CARL/workbook/KB.tsv` (mentions) · LABOR `CLAUDE.md`. **No live STATUS/brief on any desk cites it** | grep STATUS/NEXUS_BRIEF/CLAUDE/workbook fleet-wide |

**Current reading (2026-09-11):** national **total postings 103.15** (Δ1wk +0.74pt · Δ4wk +1.37pt · **YoY −0.19%** vs 103.35 on 2025-09-12) · **new postings 96.81** (Δ1wk −0.71 · Δ4wk −0.37 · **YoY −13.62%** vs 112.07) · **Florida 105.58** (Δ4wk +1.38pt; YoY in the memo table). **VX-LAB-1.04 carried −5.9% YoY at 2026-03-09** — 192 days stale; on today's vintage the total-postings YoY at 2026-03-06 reads −0.5%, so the frozen row's figure is not even reproducible on the revised series. **VX is FROZEN — the row is retired by supersession here, not edited.**

**The test PROME ordered, run on my own history — do postings LEAD hires?** Monthly-average Indeed total postings vs JOLTS hires (`JTSHIL`), **3-month log changes, 2022-01..2026-07**, Pearson r by lead (positive k = postings earlier):
| k (postings lead hires by) | −3 | −2 | −1 | 0 | **+1** | +2 | +3 |
|---|---|---|---|---|---|---|---|
| total postings, r (n) | +0.14 (52) | +0.05 (53) | +0.05 (54) | +0.18 (55) | **+0.31 (54)** | +0.20 (53) | +0.12 (52) |
| new postings, r (n) | +0.16 (52) | +0.13 (53) | +0.08 (54) | +0.14 (55) | +0.10 (54) | −0.07 (53) | −0.06 (52) |
**Verdict: a weak 1-month lead in the STOCK series (r = +0.31 ⇒ `r² = 0.096`, under 10% of variance) and NO lead in the FLOW series.** ⛔ **Postings do not usefully lead hires on this history; the row stays DIAGNOSTIC and cannot carry a T-10 / vector-4 band.** Decision it could change: none, mechanically — but the reading is informative in BOTH directions and both are recorded: **against the thesis**, the postings STOCK is flat YoY (−0.2%) and rising 4 weeks running (national +1.37pt, FL +1.38pt) — employers are NOT withdrawing postings, which is not what a deepening freeze looks like; **for it**, the FLOW is −13.6% YoY while the stock holds ⇒ postings are staying open longer (slower filling), which is the low-hire signature. **Neither half is scored.**

### ② Labor-supply AGE DECOMPOSITION of the +683K LF move (disposition: DIAGNOSTIC — tests and narrows, does not establish cause)
CPS, SA, thousands, FRED pulled 2026-09-17 (BLS Employment Situation, USDL-26-1435 vintage). ⚠️ **Each age series is seasonally adjusted independently, so cohorts do not sum to the total; the residual is stated.**

| Cohort | LF May | Jun (Δ) | Jul (Δ) | **Aug (Δ)** | LFPR May → Aug | Emp Jul → Aug |
|---|---|---|---|---|---|---|
| Total 16+ (`CLF16OV`) | 170,078 | 169,358 (**−720**) | 169,094 (−264) | **169,777 (+683)** | 61.8 → 61.6 | +569 (`CE16OV`) |
| 16–19 (`LNS11000012`) | 6,269 | 6,221 (−48) | 6,121 (−100) | 6,254 (**+133**) | 35.7 → 35.7 | −7 |
| 20–24 (`LNS11000036`) | 15,592 | 15,615 (+23) | 15,534 (−81) | 15,688 (**+154**) | 70.5 → 70.9 | +140 |
| **25–54 prime (`LNS11000060`)** | **109,201** | **108,393 (−808)** | 108,549 (+156) | **108,577 (+28)** | **83.9 → 83.4** | **−6** |
| 55+ (`LNS11024230`) | 39,005 | 39,095 (+90) | 38,927 (−168) | 39,253 (**+326**) | 37.1 → 37.2 | +354 |
| Cohort sum vs total | — | −743 vs −720 (resid −23) | −193 vs −264 (resid −71) | **+641 vs +683 (resid +42)** | — | — |

**What it narrows.** The June **−720K** was a **PRIME-AGE** event (−808K, LFPR 83.9 → 83.3). The August **+683K** was **NOT** prime-age (+28K; LFPR 83.4, still **0.5pp below May**) — it was **55+ (+326K, LFPR 36.9 → 37.2)** and **under-25 (+287K)**. **Prime-age LF is `109,201 − 108,577 = 624K` below its May level; the cohort that contracted has not recovered.** So the aggregate REVERSED while the composition says the contraction STANDS — these are different cohorts moving, not one move retracing. ⚠️ **Sampling error binds:** BLS's Technical Note puts the 90% CI on the monthly change in household employment at roughly ±600K; a single cohort-month is inside noise, and only the 3-month prime-age level change (−624K) approaches the edge. **Decision it could change:** LAB-19 (60%, MECHANISM) resolves on the AGGREGATE letter (LF MoM >0 in ≥2 of Sep/Oct/Nov) and **the letter stands** — but this decomposition says LAB-19 can resolve TRUE while my CORE TENSION's supply-shrink premise is still intact at prime age, so **the prime-age LF level is now reported beside LAB-19 at every NFP as a diagnostic line, and a TRUE LAB-19 will NOT by itself rewrite the tension.** **Against the thesis:** prime-age LF back ≥109,000K with U-3 flat would mean the supply confound is gone AND demand absorbed it — the bull read; the bar is `109,000 − 108,577 = 423K` of prime-age re-entry.

**Breakeven payroll, assumptions explicit (an ESTIMATE, not a gauge):** `CNP16OV` grew `(275,415 − 274,955)/4 = 115K/mo` Apr→Aug. LF at constant LFPR 61.6%: `115 × 0.616 = 70.8K/mo`; employment at constant U-3 4.1%: `70.8 × 0.959 = 67.9K/mo` ⇒ **household-basis breakeven ≈ 68K/mo.** Assumptions: (a) published CNP growth embeds the Jan-2026 population control and does NOT observe intra-year immigration changes; (b) LFPR and U-3 constant; (c) no CES/CPS adjustment (multiple jobholders, self-employed, agriculture) — payroll breakeven is the same order, ~65–75K. **Under a low-net-migration assumption (CNP ≈ 60–70K/mo), breakeven ≈ 35–45K.** ⇒ **August +162K exceeds breakeven by `162 − 68 = 94K` (published-pop basis) to `162 − 40 = 122K` (low-migration basis).** PROME's correction of the brainstorm figure is confirmed: +162K clears a 30K breakeven by MORE than it clears a 100K one, not less.

### ③ Aggregate private weekly HOURS (Table B-4; disposition: DIAGNOSTIC row added to the release assessment, shared revision exposure)
| Series | Aug 2026 | Jul | May (3m) | Aug 2025 | MoM | 3m (ann.) | YoY |
|---|---|---|---|---|---|---|---|
| `AWHAE` index of aggregate weekly hours, ALL employees, total private (2007=100) | **117.2** | 116.8 | 116.7 | 115.8 | **+0.34%** | +0.43% (≈+1.7% ann.) | **+1.21%** |
| `AWHI` same, production & nonsupervisory (2002=100) | 124.7 | 124.6 | 124.8 | 123.5 | +0.08% | −0.08% | +0.97% |
| Cross-check `USPRIV × AWHAETP` (M hrs) | `135,752 × 34.4 = 4,669.9` | `135,625 × 34.3 = 4,651.9` | — | `134,937 × 34.2 = 4,614.8` | **+0.39%** | — | **+1.19%** ✅ |
**Decomposition of the August gain:** employment `135,752/135,625 − 1 = +0.09%` × workweek `34.4/34.3 − 1 = +0.29%` — **three-quarters of the hours gain is the workweek tick, and 0.1 hr is the publication unit, so it flips on revision.** ⚠️ **SHARED REVISION EXPOSURE: same CES sample as NFP — every L-02 revised-series rule applies; recompute on the revised vintage before reading any month.** **Decision it could change:** Kill A / the "employers using more or less labor" read. Hours +1.2% YoY with the hires RATE at 3.2% = **more hours from the same workers** — consistent with BOTH a freeze (no churn) and healthy demand without churn; **it cannot discriminate between them and earns no band.** Recorded against the thesis: total private labour input is RISING, not contracting.

### ④ State initial-claims BREADTH, Florida first (disposition: DIAGNOSTIC; primary = ETA 539)
**Source:** `https://oui.doleta.gov/unemploy/csv/ar539.csv` (ETA 539 weekly state claims, 13.4 MB, 112,287 rows, pulled 2026-09-17 08:3x ET; field `c3` = state UI initial claims, NSA; `rptdate` = filing week). **Latest state week = w/e 2026-09-05** — state data lag the national advance by one week; **FRED's `FLICLAIMS` (5,510 w/e Sep 5) is the same series two units off (5,508 in the 539 file — one late-count revision).** Breadth = states whose 4-wk-avg NSA initial claims are UP vs the same 4 weeks a year earlier (NSA needs a YoY basis; a WoW count is seasonal noise). 51 jurisdictions (50 + DC; PR/VI excluded).

| Week ending | States UP YoY (4wk avg) | | Week ending | States UP |
|---|---|---|---|---|
| 2026-06-13 | 11/51 | | 2026-08-01 | 13/51 |
| 06-20 | 11/51 | | 08-08 | 13/51 |
| 06-27 | 13/51 | | 08-15 | **8/51** |
| 07-04 | 15/51 | | 08-22 | 9/51 |
| 07-11 | 13/51 | | 08-29 | 8/51 |
| 07-18 | **19/51 (peak)** | | **09-05** | **9/51** |
| 07-25 | 14/51 | | single-week basis 09-05 | 19/51 |

**Sum of states w/e Sep 5: 175,155 vs 203,025 yr-ago = −13.7% YoY.** Worst 4wk YoY: DE +73.1% (465 vs 268 — a tiny base) · VT +23.7% · HI +21.5% · **NY +4.3%** · CO +4.3%; falling most: KY −56.0% · ND −43.9% · CT −40.2% · IL −32.6% · TX −25.3%.
**Florida:** 4wk `5,462 vs 5,956 = −8.3% YoY`; single week `5,508 vs 5,802 = −5.1%`; last 8 weeks 6,281 → 6,003 → 5,545 → 5,796 → 5,678 → 5,205 → 5,458 → 5,508 vs yr-ago 6,329 → 6,347 → 6,248 → 6,448 → 6,139 → 6,165 → 5,719 → 5,802 — **below year-ago in all 8 weeks.** Peers: TX −25.3% · CA −4.9% · GA −12.3% · WA −4.7%.
**Decision it could change:** vector 13's count and T-01 on the MA basis — **breadth is NARROWING (19 → 9 of 51 since mid-July), not widening; a claims wave shows in breadth before the national MA, and it is absent.** **Against the thesis, and it is the clearer half.** Florida is not a rising state — the FL row for CORAL/MARCO is "falling YoY, in line with the national −13.7%". ⚠️ **Not base-rated:** what breadth count preceded prior national-MA rises is NOT measured — **no band until it is (BD-33).**


## § `status-line-rotated-20260917` — the `**Status:**` lede + 7/6 retraction pointer as they stood 2026-09-10 (verbatim, rotated from STATUS.md 2026-09-17; no figure changed)
**Status:** 🟠 **HIRING INTENTIONS THAWED; THE REALIZED COUNT DID NOT FOLLOW — AND ON 9/1 THE INTENTIONS LEG STOPPED LEADING TOO.** July JOLTS: openings flat-to-up (7,271K, rate 4.3→4.4%) while **hires fell 278K and the hires RATE went 3.4 → 3.2%**. …  *[carried: 4.1% · 61.4% · −23 · +20K · −720K · 97K · 4% · 5,054 · 7,271 · 1.9% · 1.0% · −18K · 51.2 · 47.4]*
🔒 **[7/6 CLAIM — HALF RETRACTED 2026-08-05]** — the ISM-survey half (L-12); the WARN-filing half stands. → `STATUS_DETAIL.md` § `claim-retraction-20260805`.


<a id="calendar-graded-20260924"></a>
## § `calendar-graded-20260924` — claims w/e Sep 19 graded off the frozen card (written 2026-09-24)
**Primary:** DOL/ETA release, embargo line *"8:30 A.M. (Eastern) Thursday, September 24, 2026"*, `https://www.dol.gov/ui/data.pdf`, text extracted from the saved binary (sha256 prefix `4705665b`). Retained-week cross-read: `oui.doleta.gov/unemploy/wkclaims/report.asp` r539cy national table (w/e Aug 15 207,000 · Aug 22 204,000 · Aug 29 207,000). Graded 14:4x ET by a PROME-spawned WQ-184 session; LABOR was dark at 08:30.

| Quantity | Value | Arithmetic |
|---|---|---|
| Initial claims w/e Sep 19 (advance) | **197,000** | DOL: *"a decrease of 1,000 from the previous week's revised level"* |
| w/e Sep 12 revised | 198,000 (was 196,000) | DOL: *"revised up by 2,000"* |
| w/e Sep 5 revised | 207,000 (was 206,000) | release table column + identity `816,000 − (204,000 + 207,000 + 198,000) = 207,000` |
| 4-wk MA | **202,250** | `(207,000 + 207,000 + 198,000 + 197,000)/4 = 809,000/4` ✅ |
| Revised prior MA | 204,000 (was 203,250) | `(204,000 + 207,000 + 207,000 + 198,000)/4 = 816,000/4` ✅ |
| `ΔMA` | **−1,750** | `(197,000 − 204,000)/4` — card §3, exact |
| T-01 MA bound (re-solved) | `X > 388,000` (frozen 391,000) | `1,000,000 − (207,000 + 207,000 + 198,000)` |
| Continuing claims w/e Sep 12 | **1,719,000** (+2,000) | prior revised 1,730,000 → 1,717,000; 4-wk MA 1,744,000 |
| NSA initial | 163,811 (+6.7% WoW vs seasonal +6.8%) | YoY `163,811/180,992 − 1 = −9.5%` — colour only |

**Axes:** §2 band **B** NO ACTION · §5a **T01-a** (does not fire) · §5b **V13-a ⇒ 1 → 2 of 4** (week 1 still `<200,000` at 198,000) · §5c **CC-1 ⇒ 1 → 2 of 4** · Kill B 0 of 5. **Routing: none.** **Score 29/75 unchanged.** Card: `docket/graded/GRADING_CARD_20260924_claims.md` §9.

<a id="status-rotated-20260924"></a>
## § `status-rotated-20260924` — STATUS.md surfaces superseded by the 9/24 grade (verbatim as they stood 2026-09-17, rotated 2026-09-24; no figure changed)

**Header lines 2–3:**
**Last Updated:** 2026-09-17 08:4x ET *(claims print day; PROME-spawned WQ-184 L0 due-row session; DOCKET L302 commission DELIVERED)* · ✅ **CLAIMS w/e Sep 12 GRADED off the frozen card: 196K → BAND B / NO ACTION on the single-print axis — but TWO COUNTERS STARTED: vector-13 `<200K` 0 → 1 of 4 · vector-7 `CC <1,750K` 0 → 1 of 4 (CC 1,730K, −39K). SCORE UNCHANGED 29/75; NO VECTOR MOVED; NOTHING ROUTED.** 🔴 **MA −2,750 = `(196,000 − 207,000)/4`, DOL to the unit; no retained week revised.** ✅ **L302 FOUR INSTRUMENTS DELIVERED — all DIAGNOSTIC, none earns a band; 3 of 4 cut AGAINST this book · 9/24 card FROZEN · inbox DRAINED 6/6.** See BOTTOM LINE.
**Status:** 🟠 **LOW-FIRE / LOW-HIRE, REALIZATION CHANNEL STILL QUIET.** Claims 196K (band B) · JOLTS hires rate 3.2%, NET −18K (3rd negative month) · NFP Aug +162K · U-3 4.1% on LFPR 61.6%. **9/17: prime-age LF still 624K below May while the aggregate rebounded — the supply confound narrowed, not resolved.** 🔒 Prior lede (9/1 JOLTS) + the 7/6 half-retraction pointer → `STATUS_DETAIL.md` § `status-line-rotated-20260917`.

**Matrix v7 / v13 rows:**
| 7 | UI exhaustion / CC grind | **3** 🟠 | flat | CC <1,750K × 4 wk → exhaustion pipeline draining, drop to 2. ✅ **9/17: CC 1,730,000 [w/e Sep 5] ⇒ count 0 → 1 OF 4** — one week is not a streak, and CC revises (w/e Aug 29 went 1,774K → 1,769K) |
| 13 | Claims / shadow gap | **2** 🟡 | flat | >250K sustained → T-01 🔴 CARL/REGINALD; **<200K ×4 → drop to 1 — ✅ 9/17: 196,000 ⇒ count 0 → 1 OF 4** (any ≥200K print RESETS; the prior streak died at w/e Aug 1's revision). 🔧 **L302 ④: state breadth 9/51 UP YoY, narrowing since 19/51 mid-Jul — diagnostic, cuts against** |  *[carried: 207 · −23 · 300K · 1.1%]*

**KEY THRESHOLDS — claims rows:**
| Initial claims (4-wk MA basis) | **196K / MA 203,250** [w/e Sep 12 · obs 2026-09-12 · **DOL 2026-09-17**] | <230K drift · 230-250K accelerating (vec 13→3) · **>250K sustained 4+wk = T-01** · **251-300K single = ARM T-01 provisional** · **>300K single = T-02 FIRE** | T-01 🔴 CARL+REGINALD; T-02 🔴 REGINALD (ORANGE→RED)+HENRY. ✅ **GRADED 9/17 → BAND B / NO ACTION on §2; §5b V13-a ⇒ vector-13 counter 0 → 1 OF 4** (card `docket/graded/GRADING_CARD_20260917_claims.md` §9). `250,000 − 203,250 = 46,750` below T-01 on MA basis (**gap WIDENED 2,750**); `300,000 − 196,000 = 104,000` below T-02. Run **204/207/206/196**, prior UNREVISED; `813,000/4 = 203,250` ✅ DOL. 🔴 **`ΔMA = (196,000 − 207,000)/4 = −2,750`, DOL to the unit.** 3rd print ≤196K in 120 wks. NSA/YoY = colour, graded by nothing. ⚠️ **Next week `R` = w/e Aug 22 = 204,000 ⇒ `(X − 204,000)/4`; T-01 MA bound `X > 391,000`.** ⛔ **LABOR quotes RAW SA only — the dashboard's +55,000 'shadow adj' (`config.py`) is not a LABOR basis; 251K would sit in MY band D.** 🔒 Full grade → `STATUS_DETAIL.md` § `calendar-graded-20260917`. |
| Initial claims (bull side) | **196K — `196,000 − 185,000 = 11,000` above the line** | ≤185K ×5 clean sessions = Kill B. **9/17: count stays 0 of 5.** Distance NARROWED 10,000 from 9/10 | exit-all check |
| **Continuing claims** | **1,730K** [w/e Sep 5 · obs 2026-09-05 · DOL 2026-09-17] — **−39,000 WoW** on a prior **revised DOWN 5,000** (1,774K → 1,769K); 4-wk MA 1,761,250 (−16,500); IUR **1.1%** (−0.1) | Vector-7 drop-to-2 needs **<1,750K ×4wk** — ✅ **9/17: CC-1 ⇒ count 0 → 1 OF 4** (`1,750,000 − 1,730,000 = 20,000` inside the bar) | vector 7 — **a COST/duration gauge; NOT an early-warning instrument and will not be used as one.** ⚠️ CC revises every week (w/e Aug 29: 1,774K → 1,769K) — read the as-published prior; one week is not a streak |

**PREDICTIONS — both LAB-03 rows (the first was a stale duplicate carried since 7/31; removed from the hot half 9/24):**
| LAB-03 | Claims breach 250K | **7%** (from 10) | Q2-Q3 | 7/31: MA 202,750, **down 5 straight weeks**. LAB-17 — the one *dated* mechanism carrying this — resolved ❌ **on sizing, not on a mistimed lag**, so there is no rescheduled version of it. Held above zero only for the Aug-28 QCEW benchmark + the undated severance-exhaustion channel. |
| LAB-03 | Claims breach 250K | **7%** *(🔧 **scores AS-MADE 65%** — re-derived 9/10)* | Q2-Q3 | 🔴 **9/10: MA 206,000, `250,000 − 206,000 = 44,000` away. Unmoved by a band-B print.** ⚠️ **The live 7% protects nothing: at resolution this is a ≥60% THRESHOLD row, the bucket where I am 0-for-5.** Held above zero only for the undated severance-exhaustion channel. |

**C2-0 note:**
> 🔒 **C2-0 STALE-HIGH-CONFIDENCE SWEEP — RE-RUN 2026-09-10 from `workbook/PREDICTIONS.tsv`, re-derived not read off a list. RESULT: ZERO ROWS TRIP IT.** Only LAB-19 (60%) clears the ≥60% bar and it fails the 60-day staleness leg (registered 9/4). 🔧 **As-made values moved today: LAB-03 → 65%, LAB-11 → 55%** (DAEDALUS H2, re-derived at the artifact). 🔒 Prior runs → `STATUS_DETAIL.md` § `predictions-resolved`.

**EXIT RULES banner:**
## EXIT RULES (recalibrated Jul 2) · **Kill rail re-derived: 2026-09-04** [BLS USDL-26-1435] · 🔧 **VINTAGE SWEEP (C1, unconditional per WQ-214): run 2026-09-10 18:0x ET — 4/4 rails CURRENT on the 9/10 vintage, no repair owed.** 🔒 Per-rail enumeration → `STATUS_DETAIL.md` § `wq214-vintage-sweep-installed-20260910`.

**Calendar row (9/24, pre-grade):**
| 🔴 **Thu Sep 24 08:30** | **Initial claims w/e Sep 19** + CC w/e Sep 12 | 🔒 **CARD FROZEN 2026-09-17, 7 days ahead** → `docket/GRADING_CARD_20260924_claims.md`. 🔴 **Roll-off `R` = w/e Aug 22 = 204,000 ⇒ term `(X − 204,000)/4`.** T-01 MA bound **`X > 391,000`** — re-solve at the print. **Counters LIVE on the card: v13 `<200K` 1 of 4 (any ≥200K RESETS) · v7 `CC <1,750K` 1 of 4.** |

**NEXT SESSION PICKUP — the 2026-09-17 slate:**
> 🔒 **The 2026-09-10 slate (items 1–9 as written) → `STATUS_DETAIL.md` § `pickup-rotated-20260917`.** This slate is FORWARD work only.

1. 📅 **Thu 9/24 08:30 — claims w/e Sep 19. Card is FROZEN** (`docket/GRADING_CARD_20260924_claims.md`). **Grade order, pre-committed:** ① regenerate the THREE window-derived quantities on the as-published vintage before reading the level — `ΔMA = (X − 204,000)/4`, the `MA_next` column (retained 609,000), the T-01 bound `X > 391,000` · ② grade four axes separately (§2 · §5a · §5b · §5c) — **two counters are LIVE: v13 `<200K` 1 of 4 (≥200,000 RESETS to 0) · v7 `CC <1,750K` 1 of 4 (≥1,750,000 RESETS)** · ③ write outcome into KEY THRESHOLDS + matrix v7/v13 + calendar · ④ `git mv` the card to `docket/graded/` AND build the 10/1 card in the same session. ⛔ No WARN cohort registered for w/e Sep 19; size any that appears against the L-08 floor (~20,000) BEFORE the print.
2. 📅 **9/25 ×2 — Oct-2 NFP card freeze + ALFRED payroll vintage table (WQ-175 ②).** Card must satisfy gate #14, enumerate BOTH LFPR directions at every U-3 level (L-27), recompute freeze-thaw LEG A on the revised vintage BEFORE reading September (L-02) — **and now carry two L302 DIAGNOSTIC rows, no bands: `AWHAE` aggregate private hours (Aug 117.2, +0.34% MoM, +1.21% YoY; same CES sample ⇒ same revision exposure) and prime-age LF level (Aug 108,577K, `109,201 − 108,577 = 624K` below May) reported beside LAB-19.**
3. 🆕 **L302 FOLLOW-THROUGH — all four instruments landed DIAGNOSTIC (cold detail `STATUS_DETAIL.md` § `l302-instruments-20260917`).** (a) **BD-33** — state-breadth script (`ar539.csv`, ETA 539 primary) lives in scratch; promote to `tools/state_claims_breadth.py` and **base-rate breadth vs prior national-MA rises BEFORE any band** (L-15). (b) **BD-34** — `job_postings_tracker.py` prints no YoY; add national total/new + FL YoY. **VX-LAB-1.04 (−5.9% YoY, 2026-03-09) is SUPERSEDED — total postings YoY −0.19% at 2026-09-11; VX is FROZEN, so the supersession lives here and in PUBLISHED.tsv, never as an edit to VX.** (c) Lead test on my own history: **r = +0.31 at +1 month (`r² = 0.096`) — no usable T-10 lead; diagnostic only.**
4. 🔴 **SHADOW-ADJUSTED DASHBOARD FIGURE — NOT A LABOR BASIS.** `FORGE/tools/market-data/config.py` adds a flat **+55,000** to ICSA ("est w/ shadow adj"); **SEARCH-NOT-FOUND** for its derivation in any LABOR ledger. On today's print it displays **251,000 — inside my band D (ARM T-01).** Asked PROME (memo 9/17) to source or retire it. **Until ruled: every LABOR figure and packet says RAW SA, explicitly.**
5. 📅 **2026-10-08 — Canada counter-tariff US-exporter employment re-check #1.** Named and unchecked: IL DCEO · MN DEED · IA Workforce Development · WI DWD WARN primaries. Grade is SEARCH-NOT-FOUND, not verified-absent; upgrading requires those four primaries.
6. 🔴 **STILL NOT STARTED — base-rate the CORRECTIVE, not just the original** (L-25; L-32 n=2). **BD-32 template fix still owed** (split `ΔMA` from `MA_next` in `docket/TEMPLATE_claims_card.md` — applied by hand on the 9/17 and 9/24 cards, not yet in the template). Near-term debt: BD-23 · BD-26 · BD-31 · BD-32 · BD-33 · BD-34 · BD-35.
7. 🔒 **PRE-REGISTERED, UNTOUCHED:** v4 JOLTS-August NET bands (~Oct 6) — NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate ≥3.4% ⇒ HOLD 3. **v8 restore-to-3: leg 1 banked 9/4 (+55K); leg 2 is the Oct 2 print.** LAB-19 resolves on the AGGREGATE letter (LF MoM >0 in ≥2 of Sep/Oct/Nov) — **a TRUE will not by itself rewrite CORE TENSION while prime-age LF sits 624K below May (item 2).**
8. 🔒 **C2-0 SWEEP RE-RUN 9/17 from `workbook/PREDICTIONS.tsv` — ZERO rows trip it; no confidence moved this session.** Six OPEN: LAB-03 7% (as-made 65%) · LAB-08 4% · LAB-11 50% (as-made 55%) · LAB-12 8% (as-made 60%) · LAB-18 15% · LAB-19 60% (registered 9/4, fails the 60-day leg). LAB-03 due 2026-09-30: `250,000 − 196,000 = 54,000` away with two prints left — **resolve ❌ at the 10/1 print unless a ≥250K print lands; do not re-arm it.**
9. 🆕 **L-33 (9/17) — a fetch tool's SUMMARY of a primary returned figures the document does not contain** (213,000 / 216,000 / 1,641,000 for a PDF that says 206,000 / 207,000 / 1,774,000 — the 9/10 release, fetched pre-embargo). Caught only by extracting the saved binary. **Standing guard: every fetched primary is text-extracted from the saved file; a summary is a READER and is never quoted. BD-35 mechanizes it.**

**BOTTOM LINE as of 2026-09-17:**
## BOTTOM LINE

**✅ 2026-09-17 — CLAIMS GRADED, NOTHING FIRED, SCORE UNCHANGED 29/75 — BUT TWO COUNTERS ARE NOW RUNNING.** Initial claims **196,000** [w/e Sep 12, DOL 9/17 08:30, primary PDF text] — **−10,000 WoW on an UNREVISED prior**; 4-wk MA **203,250** (−2,750); continuing claims **1,730,000** [w/e Sep 5] (**−39,000**, prior revised down 5,000 to 1,769,000); IUR **1.1%**. **Band B / NO ACTION on the single-print axis; T-01 (MA basis, `46,750` away), T-02 (`104,000` away) and Kill B (`11,000` above) untouched.** The two counters — **vector-13 `<200K` at 1 of 4** and **vector-7 `CC <1,750K` at 1 of 4** — are the pre-committed readings of §5b and §5c, both need four consecutive weeks, and **both RESET on one print the other way.** Nothing routed; §7 says bands A/B and CC-1 are STATUS-only.

🔴 **THE MA MOVE IS ARITHMETIC AGAIN, AND THIS WEEK THE CARD WAS EXACT.** `R` = w/e Aug 15 = 207,000: `ΔMA = (196,000 − 207,000)/4 = −2,750`, which is what DOL published, to the unit. **No retained week revised, so for the first time nothing on the card was void at the print** — §3's `MA_next` and §5a's bound (383,000) both stood. Next week `R` = 204,000 and the T-01 bound moves to **391,000** because a 196,000 replaced a 204,000 in the retained trio. ⚠️ **A reader will call −10,000 a "sharp improvement." The NSA drop (−13.9%) overshot the seasonal factor (−9.3%) by 4.6pp; that gap IS the whole SA decline, and one week of it grades nothing.**

🔴 **L302 — FOUR INSTRUMENTS DELIVERED, ALL DIAGNOSTIC, AND THREE OF FOUR CUT AGAINST THIS BOOK.** ① **Indeed:** feed live (obs 9/11), total postings **103.15 (YoY −0.19%)**, new postings **96.81 (YoY −13.62%)**, FL **105.58** rising 4 weeks; the postings→hires lead on my own 2022–26 history is **r = +0.31 at +1 month (`r² = 0.096`)** — **no usable lead, row stays diagnostic; VX-LAB-1.04's −5.9% is superseded.** ② **Age decomposition:** the June **−720K** was prime-age (**−808K**); the August **+683K** was **55+ (+326K) and under-25 (+287K), prime-age only +28K** — **prime-age LF is 624K below May; the cohort that contracted has not recovered.** LAB-19 resolves on the aggregate letter regardless; a TRUE will not rewrite CORE TENSION on its own. Breakeven ≈ **68K/mo** on published population growth (`115 × 0.616 × 0.959`), 35–45K under low migration — **+162K clears either.** ③ **Aggregate private hours (`AWHAE`) 117.2, +0.34% MoM, +1.21% YoY** — three-quarters of it the 0.1-hr workweek tick; same CES sample as NFP, same revision exposure; more hours from the same workers fits BOTH a freeze and healthy demand, so no band. ④ **State breadth (ETA 539, w/e Sep 5): 9 of 51 states up YoY on a 4-wk basis, down from 19 at the mid-July peak; sum of states −13.7% YoY; Florida −8.3% YoY (5,462 vs 5,956), below year-ago in all of the last 8 weeks.** A claims wave shows in breadth first, and it is absent.

⛔ **TWO THINGS I AM DELIBERATELY NOT CLAIMING.** ① **The shadow-adjusted 251,000 on PROME's dashboard is not mine and I am not grading it** — it is ICSA + a flat 55,000 from `config.py` with no derivation in any LABOR ledger; against MY bands it would read ARM T-01, which the instrument did not do. ② **"Postings are rising, so hiring will follow"** — the lead test says the stock series explains under 10% of hires variance one month ahead; I will not cite Indeed as a T-10 lead in either direction.

**Next — Thu 9/24 claims off the frozen card (counters 1 of 4 ×2), Fri 9/25 the Oct-2 NFP card freeze + ALFRED vintage table (now carrying the hours and prime-age LF diagnostic rows), JOLTS August (~Oct 6) on v4's pre-registered NET bands, and NFP September Fri Oct 2 (v8 leg 2; LAB-03 resolves at the 10/1 claims print).**


<a id="status-rotated-20260929"></a>
## § `status-rotated-20260929` — STATUS.md surfaces superseded by the 2026-09-29 JOLTS-August grade + stale-row catch-up (verbatim as they stood before the edit)

**Last Updated:** 2026-09-24 15:xx ET *(claims print day; PROME-spawned WQ-184 session — the desk was dark at 08:30 and graded at 14:4x ET off the frozen card)* · ✅ **CLAIMS w/e Sep 19 GRADED: 197,000 → BAND B / NO ACTION; BOTH COUNTERS 1 → 2 OF 4 (v13 `<200K` · v7 `CC <1,750K`). SCORE UNCHANGED 29/75; NOTHING ROUTED.** Two retained weeks revised UP (w/e Sep 5 +1,000 · w/e Sep 12 +2,000): `ΔMA` exact to the unit, `MA_next` column + T-01 bound VOID and re-solved exactly as the card ordered. ✅ **Oct-2 NFP card FROZEN (a day early) · 10/1 claims card FROZEN · ALFRED vintage table re-run, no new vintage · inbox DRAINED 2/2 · NEXUS_BRIEF split under the read cap.** See BOTTOM LINE.
**Status:** 🟠 **LOW-FIRE / LOW-HIRE, REALIZATION CHANNEL STILL QUIET.** Claims 197K (band B) / MA 202,250 · CC 1,719K · JOLTS hires rate 3.2%, NET −18K (3rd negative month) · NFP Aug +162K · U-3 4.1% on LFPR 61.6%. **Prime-age LF still 624K below May while the aggregate rebounded — the supply confound narrowed, not resolved.** 🔒 Prior lede → `STATUS_DETAIL.md` § `status-rotated-20260924`.
| 4 | JOLTS hire-rate freeze | **3** 🟠 | flat | Hires >5.5M ×2 mo → freeze thawing: kill T-10 watch, downgrade LAB-12 further, KELYA-class ideas dead. 🔒 **NET bands PRE-REGISTERED NOW for JOLTS Aug (~Oct 6), so the next read is gradable: NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate back ≥3.4% ⇒ HOLD 3** |  *[carried: 4% · 5,054 · 7,271 · 1.9% · 1.0%]*
| 5 | AI displacement | **4** 🔴 | flat | AI share <20% ×2 mo + tech YTD growth <+20% → demote to 2; LAB-11 re-frame |  *[carried: 4%]*
| 2 | Sector cuts (announcement flow) | **1** ⚪ | **↓1** | Re-spike >80K/mo ×2 → restore 4; feeds CARL severance-conversion timeline |  *[carried: 4%]*
**LABOR-owned total: 29/75** (15 live vectors; v9 merged into v6) | 🔴: **1** (v5 AI-displacement) | 🟠: 4 (v1, v4, v6, v7) | 🟡: **3** (v3, v8, v13) | ⚪: 7 (v2, v10, v11, v12, v14, v15, v16) | **Honest read: bearish intensity ~39% …  *[carried: −79,000 · Sep 4]*
| WARN accel | ~17K/mo | >50K/mo cumulative MoM = T-07 | 🟠 CARL+REGINALD |
| Challenger AI share | **32.8%** [July, 5th straight mo #1] | >40% sustained 2+ mo = T-09 (Jun 31% + Jul 32.8% = **NOT met**) | 🟠 CARL+HENRY |
| JOLTS hires **(GROSS — read beside NET, never alone)** | **5,054K / rate 3.2%** [July, BLS 9/1] | <5.0M sustained 2+ mo = T-10 — **NOT met, and the distance is small: `5,054 − 5,000 = 54K`**, on a print that fell 278K. A single further month of this size crosses it | 🟠 CARL+HENRY. ⚠️ **A gross flow cannot speak to net employment — never cite this row without the NET row** |
| 🆕 **JOLTS NET (hires − separations)** | **−18K** [July: `5,054 − 5,072`]; **Jun −5K** (rev), May **−8K**, Apr +177K, Mar +158K | **>0 in both of the 2 most recent reference months = freeze-thaw v2 LEG C** — ✗ not met, and it moved FURTHER away | 🟠 CARL+HENRY. 🔴 **THIRD consecutive negative month.** 🔒 Base-rate basis + the 66-month conditional → `STATUS_DETAIL.md` § `jolts-net-basis`. |
| 🆕 **JOLTS layoffs & discharges rate** | **1.0%** (1,666K) [July, BLS 9/1] — **DOWN from 1.1%**, at the **bottom** of the 1.0–1.2% range held all year | **≥1.2% = the firing side waking → escalate CARL + REGINALD same-day.** One of only **two** live revival paths for the break thesis. 🔴 **9/1: it moved AWAY — `1.2 − 1.0 = 0.2pp`, up from 0.1pp. Recorded as a loss for my own book, because that is what it is.** | 🔴 CARL+REGINALD |
| FL UR | **4.7% [June, BLS LAUS 7/21]** (−0.1pp MoM from 4.8 May unrevised; +0.9pp YoY) | >5.0% or 5th consecutive ↑ = T-11 | **T-11 NOT FIRED 7/21** — June *declined*; both legs move away (level 0.3pp headroom; streak dead — May flat, June down). 🟠→ marginal soften |
## EXIT RULES (recalibrated Jul 2) · **Kill rail re-derived: 2026-09-04** [BLS USDL-26-1435] · 🔧 **VINTAGE SWEEP (C1, unconditional per WQ-214): run 2026-09-24 — 4/4 rails CURRENT.** Kill A/LEG A/LEG B sit on the 9/4 NFP vintage (no newer exists); Kill B + break-confirm re-read on the 9/24 claims vintage (two retained weeks revised — no count affected). LEG A/LEG B re-based for Oct 2 below. 🔒 9/10 run → `STATUS_DETAIL.md` § `wq214-vintage-sweep-installed-20260910`.
  🔒 **NEXT TEST Fri 10/2 (card `docket/GRADING_CARD_20261002_NFP.md` §2, frozen 9/24):** LEG A `X ≥ max(150, 300 − (J + A))` on the REVISED Jul/Aug — **+150K on the 9/4 vintage (single-month leg binds; the average leg binds only if J + A revises below 150)** · LEG B **Sep EPOP ≥ 59.0** (Jun referent) · **LEG C unreachable on 10/2** (JOLTS Aug ~Oct 6) ⇒ v2 fires only as A ∧ B.
| 🔴 **Fri Oct 2 08:30** | **NFP September + household survey** (+ READ_CAP dated re-trigger) | 🔒 **CARD FROZEN 9/24** → `docket/GRADING_CARD_20261002_NFP.md`: LEG A formula (+150K on the 9/4 vintage) · LEG B EPOP ≥59.0 · **T-03 AND T-04 both fire at ≤58.7** · v8 restore leg 2 (net Jul+Aug revision ≥0) · 12-cell U-3 × LFPR · WQ-175 ② revision watch. ⚠️ **FY starts 10/1 — a funding lapse delays BLS; the card rolls unchanged** |
| 📅 **Oct 8 · Oct 30** | Canada counter-tariff US-exporter re-check #1 · **ECI Q3** (card owed ~Oct 23) | `docket/CATALYSTS.tsv` rows carry the letters |
3. 🔒 **PRE-REGISTERED, UNTOUCHED:** v4 JOLTS-August NET bands (~Oct 6) — NET >0 ⇒ v4 → 2 · NET ≤0 a 4th month ⇒ v4 → 4 · NET ≤0 but hires rate ≥3.4% ⇒ HOLD 3. **v8 restore leg 2 is the 10/2 print.**
## BOTTOM LINE (as of 2026-09-24)

**✅ 2026-09-24 — CLAIMS GRADED, NOTHING FIRED, SCORE UNCHANGED 29/75; BOTH COUNTERS NOW AT 2 OF 4.** Initial claims **197,000** [w/e Sep 19, DOL 9/24 08:30, primary PDF text] — **−1,000 WoW on a prior revised UP 2,000** (196,000 → 198,000); 4-wk MA **202,250**; continuing claims **1,719,000** [w/e Sep 12] (prior revised down 13,000 to 1,717,000); IUR **1.1%**. **Band B / NO ACTION on the single-print axis; T-01 (MA basis, `47,750` away), T-02 (`103,000` away) and Kill B (`12,000` above) untouched.** Vector-13 `<200K` and vector-7 `CC <1,750K` each moved **1 → 2 of 4**; both need four consecutive weeks and both reset on one print the other way. Nothing routed.

🔴 **THE REVISIONS DID EXACTLY WHAT THE CARD SAID THEY WOULD, AND THE STREAK IS THINNER THAN "2 OF 4" SOUNDS.** Two retained weeks moved up (w/e Sep 5 +1,000 — a two-weeks-back revision — and w/e Sep 12 +2,000), so the card's `MA_next` column and T-01 bound went void and were re-solved before the level was read; `ΔMA` (−1,750) matched DOL to the unit. ⚠️ **Against the as-published 9/17 MA the drop is only 1,000; the rest is revision.** The v13 streak sits `2,000` and `3,000` under the line with one week already revised toward it. **Next week a 207,000 week rolls off, so a flat 197,000 would put the MA under 200,000 purely mechanically — I will say so rather than call it improvement.**

✅ **Oct-2 jobs-report card frozen a day early, and freezing it caught a stale referent:** the catalyst row had June EPOP at 59.1; FRED has **59.0**, so September's bars are **T-03 and T-04 both at ≤58.7** and freeze-thaw LEG B at **≥59.0** — what STATUS already said, now on the docket too. LEG A is frozen as a formula, `X ≥ max(150, 300 − (J + A))` = **+150K** on today's vintage.

**Next — Thu 10/1 claims (LAB-03 resolves), Fri 10/2 NFP September (v8 leg 2, freeze-thaw LEG A/B, LAB-18's first draw), JOLTS August ~Oct 6 on v4's pre-registered NET bands.**


<a id="calendar-rows-collapsed-20260929"></a>
## § `calendar-rows-collapsed-20260929` — MONITORING CALENDAR graded-row pointers, collapsed 2026-09-29 for read-cap headroom (verbatim)

| 🔒 **Jun 30 – Sep 1 — graded rows** | moved | → `STATUS_DETAIL.md` § `calendar-graded` (verbatim, L186-187) |
| 🔒 **Sep 2 · Sep 3 · Sep 4 — graded rows** | OPM RIF rule · claims+ISM · **NFP August** | **All graded off frozen cards; NOTHING fired; score unchanged 29/75.** Full rows verbatim → `STATUS_DETAIL.md` § `calendar-graded-20260907` |
| 🔒 **Sep 4 · Sep 10 — graded rows** | MSFT/Xbox cohort LAPSED-LOW · **claims w/e Sep 5 = 206K → BAND B / NO ACTION, zero of five axes fired** | **Nothing fired; score unchanged 29/75.** Card → `docket/graded/GRADING_CARD_20260910_claims.md` §9. Full rows verbatim → `STATUS_DETAIL.md` § `calendar-graded-20260910` |
| 🔒 **Sep 17 — graded row** | **claims w/e Sep 12 = 196K → BAND B on §2; V13-a + CC-1 counters → 1 of 4 each; T-01 / T-02 / Kill B untouched** | **Nothing fired, nothing routed; score unchanged 29/75.** Card → `docket/graded/GRADING_CARD_20260917_claims.md` §9. Full grade → `STATUS_DETAIL.md` § `calendar-graded-20260917` |
| 🔒 **Sep 24 — graded row** | **claims w/e Sep 19 = 197K → BAND B; V13-a + CC-1 → 2 of 4 each; two retained weeks revised UP** | **Nothing fired, nothing routed; score unchanged 29/75.** Card → `docket/graded/GRADING_CARD_20260924_claims.md` §9. Full grade → `STATUS_DETAIL.md` § `calendar-graded-20260924` |

<a id="status-pretrim-20260929"></a>
## § `status-pretrim-20260929` — STATUS.md IN FULL, byte-for-byte, immediately before the 2026-09-29 read-cap trim (31,125 B → under the 22,785 B rule-5 stop)

> Verbatim inside the fence; `git hash-object` of the pre-trim file = `d7a0f2692d34b232e631fbe58c96531ed864417f` (= blob of the STATUS.md committed at `412bedc7b`). Every row the trimmed file shortens is here word-for-word. **The trimmed STATUS.md wins on any live figure; this is the record of what was written on the day.**

````markdown
# LABOR STATUS
**Last Updated:** 2026-09-29 ~10:4x ET *(self-directed catch-up session, Will present)* · ✅ **JOLTS AUGUST GRADED — it printed 9/29, a week before the docketed `~Oct 6`: NET `5,192 − 5,070 = +122K` ⇒ v4 3 → 2 on its PRE-REGISTERED band; July NET REVISED −18K → +18K ⇒ freeze-thaw LEG C (NET >0 both months) now MET. SCORE 29 → 28/75.** 10/2 card amended PRE-PRINT (v2 now fires on LEG A alone). Stale rows refreshed: Challenger Aug · FL UR Jul/Aug. See BOTTOM LINE.
**Status:** 🟠 **LOW-FIRE / LOW-HIRE — BUT THE FLOW SIDE TURNED: JOLTS NET POSITIVE TWO MONTHS RUNNING (Jul rev +18K, Aug +122K).** Claims 197K (band B) / MA 202,250 · CC 1,719K · JOLTS hires 5,192K / rate 3.3% · layoffs rate 1.0% · NFP Aug +162K · U-3 4.1% on LFPR 61.6%. **The bull-side kill (freeze-thaw v2) is now ONE leg from firing: Sep NFP ≥+150K on 10/2.** 🔒 Prior lede → `STATUS_DETAIL.md` § `status-rotated-20260929`.

> 🔒 **HOT/COLD SPLIT 2026-09-02 — cold half is `AGENTS/LABOR/STATUS_DETAIL.md`.** This file is the **HOT half and is canonical for every live figure, band, score and open grade**; the cold half holds graded history, per-release evidence, derivations and retired thresholds, **verbatim, no figure changed**. **Read it on demand — it is NOT a boot read.** 🔒 Full inventory of what moved → `STATUS_DETAIL.md` § `hotcold-split-inventory`.
> 📅 **DATED RE-TRIGGER (READ_CAP rule 7):** re-measure **at every closeout append and unconditionally on 2026-10-02, whichever first** (`python3 scripts/read_cap_check.py --agent LABOR`). Budget **32,550 B** (binding). *A dated re-trigger, not a claim that this file is lean.*

---

> 🔒 **§ CORE TENSION (full section, incl. the 8/07 resolution) → `STATUS_DETAIL.md` § `core-tension`** — verbatim, from L8-28. Live values live in § KEY THRESHOLDS below.

## CONVERGENCE MATRIX (**15 live** LABOR-owned vectors · last re-grade **2026-08-07**)

> 🔒 **8/7 + Jul-2 re-grade basis notes → `STATUS_DETAIL.md` § `matrix-regrade-notes`** (verbatim, L31-34).


| # | Vector | Score | Δ | If-falsified → ACTION |
|---|--------|-------|------|------------------------|
| 1 | WARN pipeline | **3** 🟠 | ↓5 | Late-Jul claims DON'T rise (4-wk MA <225K through Aug 6) → framework's r=0.78 lag failed on this cohort; drop to 2, re-test WARN→claims coefficient |
| 2 | Sector cuts (announcement flow) | **1** ⚪ | **↓1** | Re-spike >80K/mo ×2 → restore 4; feeds CARL severance-conversion timeline |  *[carried: 4%]* · **Aug 52,881** [Challenger 9/3] — under 80K, holds 1
| 3 | ISM/survey employment | **2** 🟡 | flat | ✅ **GRADED 9/3 off frozen card.** Svs Aug Emp **47.8** (2nd month <50) ⇒ **v3 HOLDS at 2**; survey layer stays SPLIT (Mfg **51.2** vs Svs 47.8). Drop-to-1 needs BOTH surveys >50 in the SAME month — not met, and further from the line on the Svs side. 🔒 → `STATUS_DETAIL.md` § `matrix-rotated-20260910` |  *[carried: 51.2 · 47.8]*
| 4 | JOLTS hire-rate freeze | **2** 🟡 | **↓1** | ✅ **GRADED 9/29 off the band PRE-REGISTERED 9/1: Aug NET `5,192 − 5,070 = +122K` > 0 ⇒ v4 3 → 2.** Executed, not argued. Hires rate 3.3% (Jul 3.2) · layoffs rate 1.0% · quits 1.9%. Re-escalate to 3 on NET ≤0 in a month; to 4 on NET ≤0 ×2 AND hires rate ≤3.2%. Hires >5.5M ×2 mo → freeze thawed: kill T-10 watch, downgrade LAB-12 further (`5,500 − 5,192 = 308K` away). 🔒 Prior row → `STATUS_DETAIL.md` § `status-rotated-20260929` |
| 5 | AI displacement | **4** 🔴 | flat | AI share <20% ×2 mo + tech YTD growth <+20% → demote to 2; LAB-11 re-frame |  *[carried: 4%]* ✅ **9/29 (Challenger Aug, primary PDF 9/3): AI fell to #4 reason — `3,462 / 52,881 = 6.5%`, ending a 5-month run at #1. Demote conjunction: share leg **1 of 2** (<20%) · tech-YTD leg **FAILS** (`155,126 / 102,239 = +51.7%` vs <+20%) ⇒ **HOLDS 4.** AI still #1 YTD (116,175 ≈ 22%).**
| 6 | Long-term unemployed / duration | **3** 🟠 | flat | ✅ **GRADED 9/4.** Aug LT share **27.0%** (1.9M) [USDL-26-1435] lands **EXACTLY ON the >27% restore bar without crossing it** ⇒ **v6 HOLDS at 3** — `27.0` is not `>27`, and the conjunction's second leg is absent from the release. **Not rounding up.** Drop-to-2 (<24% ×2) nowhere near. 🔒 → `STATUS_DETAIL.md` § `matrix-rotated-20260910` |
| 7 | UI exhaustion / CC grind | **3** 🟠 | flat | CC <1,750K × 4 wk → exhaustion pipeline draining, drop to 2. ✅ **9/24: CC 1,719,000 [w/e Sep 12] ⇒ count 1 → 2 OF 4** (week 1 revised 1,730,000 → 1,717,000, still inside). Counted on the REVISED-vintage trailing run (10/1 card §5c); a 4th week is the 10/8 print at the earliest |
| 8 | BLS data degradation | **2** 🟡 | flat | ✅ **GRADED 9/4: net revisions Jun+Jul = +55,000 ≥ 0 ⇒ restore-to-3 counter 0 → 1 OF 2.** Score HOLDS at 2 (needs TWO consecutive; leg 2 is the **Oct 2** print). 🔒 Restore-to-4 basis + carried figures → `STATUS_DETAIL.md` § `matrix-graded-20260907`. |
| 10 | Healthcare cracking | **1** ⚪ | flat | ✅ **GRADED 9/4: health care Aug +13K ⇒ T-08 does NOT fire, v10 HOLDS at 1.** Decelerating hard (+13K vs 12-mo avg **+32K**, itself down from +36K) — recorded, but **there is no band for deceleration and I will not improvise one.** Net-neg aggregate print → T-08 fires CARL/REGINALD, restore 4. 🔒 → `STATUS_DETAIL.md` § `matrix-rotated-20260910` |
| 11 | ICE worksite disruption → layoffs | **1** ⚪ | **↓1** | **Now at floor.** Re-escalate to 2 only on a raid-linked WARN/layoff filing, or Aug+Sep construction employment turning negative in TX or FL |  *[carried: 4%]*
| 12 | **Public-sector employment** *(renamed 8/07; /75 unchanged)* | **1** ⚪ | flat | ✅ **GRADED 9/4: federal payrolls Aug −5K (ex-USPS −3.3K) vs the ≤−25K T-13 bar ⇒ does NOT fire; v12 HOLDS at 1.** Per **BD-17** the payroll line alone would not have moved the vector even had it fired. 🔒 Re-fire conditions → `STATUS_DETAIL.md` § `matrix-rotated-20260910` |
| 13 | Claims / shadow gap | **2** 🟡 | flat | >250K sustained → T-01 🔴 CARL/REGINALD; **<200K ×4 → drop to 1 — ✅ 9/24: 197,000 ⇒ count 1 → 2 OF 4** (week 1 revised 196,000 → 198,000, still inside; margins `2,000` / `3,000` — a +3,000 revision to w/e Sep 19 RESETS it; counted on the REVISED-vintage trailing run, 10/1 card §5b). 🔧 **L302 ④: state breadth 9/51 UP YoY, narrowing since 19/51 mid-Jul — diagnostic, cuts against** |  *[carried: 207 · −23 · 300K · 1.1%]*
| 14 | Staffing canaries | **1** ⚪ | **↓1** | Now at floor. Re-arm only on a **guide-down from any of the three** + TEMPHELPS −20K ×2 → restore 3, T-12 to PROME |
| 15 | Hormuz hiring freeze | **1** ⚪ | flat | Only re-arms on BRENT demand-destruction Path B (price re-arm alone ≠ labor transmission — watch for it, don't pre-score it) |
| 16 | Temp employment (industry) | **1** ⚪ | flat | −6% YoY would revive LAB-01-class call (nowhere near) |

**LABOR-owned total: 28/75** *(v4 3→2, 2026-09-29)* (15 live vectors; v9 merged into v6) | 🔴: **1** (v5 AI-displacement) | 🟠: 3 (v1, v6, v7) | 🟡: **4** (v3, v4, v8, v13) | ⚪: 7 (v2, v10, v11, v12, v14, v15, v16) | **Honest read: bearish intensity `28/75 = 37.3%` …  *[carried: −79,000 · Sep 4]*
> 🔒 **"Shape of the remaining bearish core" (8/7) → `STATUS_DETAIL.md` § `matrix-bearish-shape`** (verbatim, L55).


> 🔒 **§ CROSS-DOMAIN CONTEXT (MARCO-owned supply side) → `STATUS_DETAIL.md` § `cross-domain`** (verbatim, L57-61).

---

## SIGNAL DASHBOARD → COLD  ·  > 🔒 **Full section (19 rows + per-row primary citations) → `STATUS_DETAIL.md` § `signal-dashboard`.** Every live level it carried is carried, with its as-of, in § KEY THRESHOLDS below.
## KEY THRESHOLDS (durable home — re-established Jul 2 per DAEDALUS LABOR-10; TRADE §1 T-numbers are the canonical cross-refs)

| Metric | Current | Bands / Trigger | Fires |
|---|---|---|---|
| Initial claims (4-wk MA basis) | **197K / MA 202,250** [w/e Sep 19 · obs 2026-09-19 · **DOL 2026-09-24**] | <230K drift · 230-250K accelerating (vec 13→3) · **>250K sustained 4+wk = T-01** · **251-300K single = ARM T-01 provisional** · **>300K single = T-02 FIRE** | T-01 🔴 CARL+REGINALD; T-02 🔴 REGINALD (ORANGE→RED)+HENRY. ✅ **GRADED 9/24 → BAND B / NO ACTION on §2; §5b V13-a ⇒ vector-13 counter 1 → 2 OF 4** (card `docket/graded/GRADING_CARD_20260924_claims.md` §9). `250,000 − 202,250 = 47,750` below T-01 on the MA basis; `300,000 − 197,000 = 103,000` below T-02. Window **207/207/198/197** (w/e Sep 5 rev +1,000, w/e Sep 12 rev +2,000); `809,000/4 = 202,250` ✅ DOL. 🔴 **`ΔMA = (197,000 − 204,000)/4 = −1,750`, DOL to the unit** — vs the as-published 9/17 MA the move is only −1,000; the other 750 is revision. ⚠️ **Next `R` = w/e Aug 29 = 207,000 ⇒ `(X − 207,000)/4`; T-01 MA bound `X > 398,000`; a 197K repeat takes the MA to 199,750 on the roll-off ALONE.** RAW SA basis (PROME retired the dashboard's shadow-adj line 9/17). 🔒 Full grade → `STATUS_DETAIL.md` § `calendar-graded-20260924`. |
| Initial claims (bull side) | **197K — `197,000 − 185,000 = 12,000` above the line** | ≤185K ×5 clean sessions = Kill B. **9/24: count stays 0 of 5.** | exit-all check |
| **Continuing claims** | **1,719K** [w/e Sep 12 · obs 2026-09-12 · DOL 2026-09-24] — **+2,000 WoW** on a prior **revised DOWN 13,000** (1,730K → 1,717K); 4-wk MA 1,744,000 (−13,000); IUR **1.1%** | Vector-7 drop-to-2 needs **<1,750K ×4wk** — ✅ **9/24: CC-1 ⇒ count 1 → 2 OF 4** (`1,750,000 − 1,719,000 = 31,000` inside the bar) | vector 7 — **a COST/duration gauge; NOT an early-warning instrument and will not be used as one.** ⚠️ CC revises every week (w/e Sep 5: 1,730K → 1,717K) — counted on the revised-vintage trailing run |
| **🆕 ECI (composition-controlled wage gauge)** | **Civilian comp 3.4% / private wages 3.1%** [Q2, BLS 7/31] | **≥3.6% = wage-pressure premise REAL** · **≤3.4% flat-or-down while AHE accelerates = COMPOSITION** · **3.5% = INDETERMINATE** | **DENY branch FIRED 7/31.** Feeds FED TRAP, LAB-12, → CARL + HENRY. Next print **2026-10-30**. 🔒 Full band prose → `STATUS_DETAIL.md` § `thresholds-retired-basis`. |
| 🔴 **U-3 — DEMOTED TO A REPORTED GAUGE 2026-08-07 (BD-15); carries NO trigger** | **4.1%** [Aug · obs 2026-08-01, USDL-26-1435] — **UNCHANGED**, on **LFPR 61.6% (+0.2pp)** and a labor force that **GREW +683K to 169,777K** | ~~≥4.7% = T-03~~ · ~~≥5.0% = T-04~~ **BOTH RETIRED.** 🔒 1990-2026 base-rating that retired them → `STATUS_DETAIL.md` § `thresholds-retired-basis`. | **Still reported** (the Fed and the market watch it) — but LABOR **fires nothing** off it. Triggers live on **EPOP**, below. |
| 🆕 **EPOP — the trigger gauge as of 8/7** | **59.1%** [Aug · obs 2026-08-01, Summary Table A] — **ROSE +0.2pp**; **3m −0.1pp · 6m −0.2pp** | **T-03 🟠 = EPOP fell ≥0.3pp over 3 months** · **T-04 🔴 = fell ≥0.5pp over 6m AND ≥0.3pp over 3m**. 🔒 Separation stats that justify the bars → `STATUS_DETAIL.md` § `thresholds-retired-basis`. | T-03 CARL+HENRY; T-04 HENRY+REGINALD. 🔴 **GRADED 9/4 — BOTH MOVED AWAY, and this was the card's headline call. T-03 ✗** (needed ≤58.9, printed **59.1**) **· T-04 ✗**, its 6-month leg went SATISFIED → UNSATISFIED. Bars roll: **Sep ≤58.7 · Oct ≤58.6 · Nov ≤58.8** → **LAB-18, 15%**. Loss recorded, not re-read. |
| 🔒 *Constant-participation U-3 · AHE 12-mo · real earnings · government payrolls (TOTAL)* | *no-fire / diagnostic rows* | → `STATUS_DETAIL.md` § `thresholds-nofire` | **fire nothing by design** — moved so this table is triggers only |
| NFP (revised series, L-02) | **+162K** [Aug, USDL-26-1435]; revised run 214/148/63/**31**/**21**/**162**; **3-mo avg +71.3K** `(31+21+162)/3` | ≥200K ×3 = **Kill A** (0 of 3) · **<100K + U-3 jump ≥0.2pp = T-06** | ✅ **GRADED 9/4: Kill A cannot fire · T-06 BOTH LEGS FAIL** (+162K ≥100K ✗; U-3 4.1% vs ≥4.3% ✗). 🔴 **Jul −23K → +21K and Jun +20K → +31K: the July NEGATIVE PRINT DID NOT SURVIVE REVISION.** 🔒 Card §3a bands → `STATUS_DETAIL.md` § `thresholds-rotated-20260907b`. |
| WARN accel | ~17K/mo **[STALE 2026-07-02]** — **UNREFRESHABLE on 9/29:** LayoffAlert now publishes all-time totals only (43,800 notices / 6,079,832 employees, no period, no month) — `6,079,832 / 250,711 = 24.3×` is a scope change, not a wave (KB-LAB-196) | >50K/mo cumulative MoM = T-07 | 🟠 CARL+REGINALD — **T-07 is UNMEASURABLE until BD-36 lands a monthly source.** Do not cite this row as live |
| Healthcare NFP | **+13K** [Aug, USDL-26-1435] (12-mo avg **+32K**, itself down from +36K) | Aggregate net-negative print = T-08 | 🟠 CARL+REGINALD — **NOT fired 9/4** (positive print). Decelerating but no band exists for deceleration. LAB-13 ❌ resolved here 8/7, vector 10 → 1 |
| Challenger AI share | **6.5%** `3,462 / 52,881` [Aug, Challenger primary PDF 2026-09-03] — **#4 reason, ends the 5-month #1 run**; Jul 32.8% | >40% sustained 2+ mo = T-09 — **NOT met, and moved away** | 🟠 CARL+HENRY. Sep report ~Oct 1–2 |
| JOLTS hires **(GROSS — read beside NET, never alone)** | **5,192K / rate 3.3%** [Aug P · obs 2026-08-01 · **BLS 2026-09-29**, BLS API]; Jul **revised 5,054 → 5,146K (+92K)** | <5.0M sustained 2+ mo = T-10 — **NOT met; distance `5,192 − 5,000 = 192K`** (was 54K) | 🟠 CARL+HENRY. ⚠️ **A gross flow cannot speak to net employment — never cite this row without the NET row** |
| **JOLTS NET (hires − separations)** | **+122K** [Aug P: `5,192 − 5,070`] · **Jul REVISED −18K → +18K** (`5,146 − 5,128`; separations +56K rev) · Jun −5K · May −8K | **>0 in both of the 2 most recent reference months = freeze-thaw v2 LEG C — ✅ MET 9/29** (Jul +18K ∧ Aug +122K) | 🟠 CARL+HENRY. 🔴 **The "third consecutive negative month" DID NOT SURVIVE REVISION.** ⚠️ July's leg is 18,000 from zero and August is preliminary (revises ~early Nov). 🔒 Base-rate basis → `STATUS_DETAIL.md` § `jolts-net-basis`. |
| **JOLTS layoffs & discharges rate** | **1.0%** (1,641K) [Aug P, BLS 9/29]; **Jul revised 1,666K/1.0% → 1,702K/1.1%** | **≥1.2% = the firing side waking → escalate CARL + REGINALD same-day.** `1.2 − 1.0 = 0.2pp` away — unchanged distance | 🔴 CARL+REGINALD |
| FL UR | **4.5%** [Aug P · BLS LAUS via BLS API, pulled 2026-09-29] · Jul **4.6%** · Jun 4.7% · May 4.8% — **three straight declines** | >5.0% or 5th consecutive ↑ = T-11 | **T-11 NOT FIRED** — both legs further away (`5.0 − 4.5 = 0.5pp`; streak is DOWN). ✅ **Now an INSTRUMENT: FLUR added to `labor_data.py` 9/29, wired to both legs** (the row sat 2 prints stale because nothing pulled it) |
| DOGE/federal | **−5K MoM** [Aug, Table B-1; ex-USPS −3.3K] | <−25K single or cumulative >400K = T-13 (cumulative side long-since hit; MoM side dormant) | 🟠 REGINALD+CARL — **NOT fired 9/4** (−5K vs the ≤−25K bar). Per **BD-17** the vector would not move on this line alone regardless; UCFE corroboration never triggered |
| **AHE (published-only — NO threshold by design, L-12/ECI: AHE is a mix artifact)** | **$37.75, +3.1% YoY** [Aug, USDL-26-1435]; +0.3% MoM; workweek **34.4** (+0.1) | ⛔ **No band, and none will be written.** Card §3e: **any change to the published figure ⇒ 1c packet to CARL + HENRY** | **3.2% → 3.1% IS a change ⇒ 1c packet OWED and sent 9/4.** The honest bound stays *"composition-controlled wage growth is not accelerating"* — ECI Q3 lands 2026-10-30 |

📐 **PAYROLL REVISION BIAS — MEASURED 2026-09-07, MOVES NO THRESHOLD** (ALFRED, WQ-175 ② / DOCKET L274; ledger `workbook/PAYROLL_VINTAGES.tsv`). Headline: first→current mean **−66.0K** (`−66.0/10.3 = −6.4` t), **35/44 = 79.5% DOWN**. ⚠️ **BY REGIME: NOT DETECTED ≠ absent.** 🔒 Full derivation, the first→third stage figure, the CI and the exclusions → `STATUS_DETAIL.md` § `payroll-revision-bias`.

---

## FED TRAP & THESIS

> 🔒 **Superseded thesis lede + the 9/1 rotation pointer → `STATUS_DETAIL.md` § `fed-trap-history`** (verbatim, L118 · L120). Live residue below.


> 🔴 **There is no labor-tightness premise under the hike case** (7/31 grade). **Labor is a SATISFIED SIDE-CONSTRAINT, not a policy input** — its job is to be *quiet*, not *tight*. ⇒ **a benign claims print is not hawkish fuel, it is nothing.** ⚠️ **The bar for labor data to move policy went UP, not down** — and that cuts against this book.
> 🚫 **Rate expectations / hike path / market repricing are NOT my call** — route to **BOND, HENRY, ORACLE**. Both rate-path figures this line once carried are **RETIRED (8/12), not replaced.**

---
## DANGER WINDOW: Q3 2026 → COLD  ·  > 🔒 **Graded rows → `STATUS_DETAIL.md` § `danger-window`.** Forward windows live in § MONITORING CALENDAR.

## PREDICTIONS  ·  *Ledger `workbook/PREDICTIONS.tsv` = source of truth; Status vocab stays `OPEN`/terminal (`predictions_due.py` exact-matches).*

**OPEN (live book):**

| ID | Prediction | Conf | Due | Status |
|---|---|---|---|---|
| LAB-03 | Claims breach 250K | **7%** *(🔧 **scores AS-MADE 65%** — re-derived 9/10)* | Q2-Q3 (due 2026-09-30) | 🔴 **9/24: MA 202,250, `250,000 − 202,250 = 47,750` away; last print 197,000.** **Resolves at the 10/1 print (w/e Sep 26): ❌ unless X ≥ 251,000** (10/1 card §6). ⚠️ **At resolution this is a ≥60% THRESHOLD row as-made — the bucket where I am 0-for-5.** Do not re-arm. |
| LAB-11 | AI narrative shield breaks | **50%** (was 55) | Q3-Q4 | AI #1 Challenger reason 4th mo (persistence ✓); 7/6 hard-data corroboration (8-firm big-tech WARN cluster ~7,725) stands. … |
| LAB-12 | U-3 ≥5.0% Q3-Q4 | 🔧 **8%** *(live; **scores AS-MADE 60%**)* | Q3-Q4 | 🔴 **REPRICED 30% → 8% on 9/4, gate #13-driven**, ~2h after I held it at 30%. Needs 4.1% → ≥5.0% = **0.9pp in ~4 prints**; base rate `11/302 = 3.64%` ⇒ **30/3.64 = 8.2×**. **L-25 echo — the trigger was Will asking, not a check of mine.** 🔒 Conditioning + full derivation → `STATUS_DETAIL.md` § `open-prediction-basis`. |
| **LAB-18** 🆕 | **T-03 fires (EPOP 3-mo decline ≥0.3pp) on ≥1 of the 2026 prints** | **15%** | Sep–Nov obs | 🔒 Registered 9/4 because the miss exposed this call was **never a prediction** (L-28). **THRESHOLD ⇒ capped per gate #3** (0-for-5 zone). Bars ROLL: **Sep ≤58.7 · Oct ≤58.6 · Nov ≤58.8**. The firing move is **3–4× typical** EPOP MoM. **Defeat: EPOP ≥58.9 through Nov.** 🔒 Per-draw arithmetic → `STATUS_DETAIL.md` § `open-prediction-basis`. |
| **LAB-19** 🆕 | **The Jun/Jul LF contraction REVERSED, not paused: LF MoM >0 in ≥2 of the 3 remaining 2026 prints** | **60%** | Sep–Nov obs | 🔒 **MECHANISM call (3-for-3 zone) — the deliberate counterpart to LAB-18, and it tests MY OWN CORE TENSION in the direction that would refute it.** ⚠️ ≥2-of-3 is not survive-all; gate #12 does not bind. 🔴 **If TRUE, my CORE TENSION needs rewriting** (said at registration). 🔒 Base rates → `STATUS_DETAIL.md` § `open-prediction-basis`. |
> 🔒 **C2-0 STALE-HIGH-CONFIDENCE SWEEP — RE-RUN 2026-09-24 from `workbook/PREDICTIONS.tsv`: ZERO ROWS TRIP IT.** Only LAB-19 (60%) clears the ≥60% bar and it fails the 60-day staleness leg (registered 9/4). No confidence moved this session; the 10/2 card's §3f pre-commits the post-print values for LAB-18 and LAB-19 (gate #14). 🔒 Prior runs → `STATUS_DETAIL.md` § `predictions-resolved`.


---

## EXIT RULES (recalibrated Jul 2) · **Kill rail re-derived: 2026-09-04** [BLS USDL-26-1435] · 🔧 **VINTAGE SWEEP (C1, unconditional per WQ-214): run 2026-09-29 — 4/4 rails CURRENT; ONE LEG MOVED.** Kill A / LEG A / LEG B on the 9/4 NFP vintage (no newer; 10/2 next) · Kill B + break-confirm on the 9/24 claims vintage (no newer) · 🔴 **LEG C re-read on the 9/29 JOLTS vintage ⇒ MET.** 🔒 9/24 run → `STATUS_DETAIL.md` § `status-rotated-20260929`.
> ✅ **Vintage sweep is now a CHARTER CONTROL, not a banner** — `CLAUDE.md` C1 carries it unconditionally at every closeout (WQ-214, Will-approved 2026-09-10). Reminder retired; the obligation no longer lives here. 🔒 → `STATUS_DETAIL.md` § `exit-rules-rotated-20260910`.

- **Kill A (bull falsification): NFP ≥+200K ×3 consecutive, revised series (L-02).** 🔧 **Run on the 2026-09-04 vintage: 63 / 31 / 21 / 162** — zero of the last 3 qualify (`162 ≥ 200` ✗). **Dormant.** 🔒 The Jul-2-vintage carry defect (DAEDALUS F4) → `STATUS_DETAIL.md` § `exit-rules-rotated-20260910`.
- **Kill B: claims ≤185K ×5 clean sessions.** Declared dead in April (claims broke ≥200K). …  *[carried: 0 of 5]*
- 🔴 **FREEZE-THAW CHECK v2 (bull-side kill) — REVISED 2026-08-07, BD-11 discharged. This is the live spec.**

  > **FIRES when: `LEG A` AND (`LEG B` OR `LEG C`).**
  > **LEG A (mandatory — the realized NET count):** revised NFP **≥+150K in a single month** AND the **revised 3-month average ≥+100K**.
  > **LEG B (labour absorption):** **EPOP not lower than 3 months prior.**
  > **LEG C (flow):** **JOLTS NET (hires − separations) > 0 in BOTH of the two most recent reference months.**
  > **→ freeze thesis wrong: stand down vectors 4/6/7 and re-grade the book.**
  🔒 *Base-rate derivation pointer + the I-1 8/5 verdict → `STATUS_DETAIL.md` § `exit-rules-history` (verbatim, L174 · L176). The v2 spec above and its live state below are unchanged.*
  🔴 **v2 live state 2026-09-04 (GRADED on NFP August): NOT FIRED — but EVERY LEG MOVED TOWARD FIRING.**
  > **LEG A ✗** — bar recomputed on the revised vintage BEFORE reading August (L-02, as the card ordered): `(31+21+X)/3 ≥ 100` ⇒ **X ≥ +248K** (was +303K on the old vintage). August **+162K ⇒ short by 86K.** Single-month leg met (162 ≥ 150); 3-mo-avg leg fails (71.3 < 100). A conjunction, unrelaxed.
  > **LEG B ✗** — EPOP 59.1 vs the ≥59.2 bar, **short 0.1pp** (was 0.3pp away at July). **LEG C ✗** — JOLTS NET −18K [Jul] / −5K [Jun rev]; next test JOLTS August ~Oct 6 on the v4 bands already pre-registered.
  🔒 Full 9/4 narrative → `STATUS_DETAIL.md` § `exit-rules-graded-20260907`.
  🔴 **NEXT TEST Fri 10/2 (card `docket/GRADING_CARD_20261002_NFP.md` §2 + **AMENDMENT 1, pre-print 9/29**):** **LEG C is MET (JOLTS 9/29: Jul +18K ∧ Aug +122K) ⇒ v2 FIRES ON LEG A ALONE** — `X ≥ max(150, 300 − (J + A))` on the REVISED Jul/Aug (**+150K** on the 9/4 vintage). LEG B (Sep EPOP ≥59.0) is graded and recorded but **no longer gates.** A C-only fire carries two caveats on its packet: July's leg is 18K from zero; August is preliminary.
- **Break-confirm (bear-side):** claims >250K sustained 4+wk (T-01) or LT-unemployed share >30% → realization break underway, escalate per KEY THRESHOLDS.
- **KELYA position rules** — TRADE.md §2-3 (canonical). *Jul-2 print narrative → `STATUS_DETAIL.md` § `session-superseded-20260902`.*

---

## MONITORING CALENDAR (forward)  ·  *Source of truth: `docket/CATALYSTS.tsv` (`scripts/catalyst_countdown.py`); this table is its human twin — same event set.*

| Date | Item | Action |
|---|---|---|
| 🔒 **Jun 30 – Sep 24 — ALL GRADED** | every row graded off its frozen card; **nothing fired in Sep; score 29/75 until 9/29** | Rows verbatim → `STATUS_DETAIL.md` § `calendar-rows-collapsed-20260929` (which carries each row's own pointer to its full grade) |
| ✅ 🔴 **Tue Sep 29 10:00 — JOLTS August, GRADED SAME DAY** | *(docketed nowhere; STATUS carried a modeled `~Oct 6` — 2nd JOLTS modeled-date miss in a month)* | **v4 3 → 2** on its pre-registered NET band (Aug +122K) · **LEG C MET** (Jul rev +18K) · T-10 away (192K) · layoffs rate 1.0% (0.2pp from bar). **Score 29 → 28/75.** 10/2 card amended pre-print. KB-LAB-193 |
| 🔴 **Thu Oct 1 08:30** | **Initial claims w/e Sep 26** + CC w/e Sep 19 — **LAB-03 resolves** | 🔒 **CARD FROZEN 9/24** → `docket/GRADING_CARD_20261001_claims.md`. `R` = 207,000 ⇒ `(X − 207,000)/4`; T-01 MA bound **`X > 398,000`**. **Counters 2 of 4 each, on the REVISED-vintage trailing run.** LAB-03 ❌ unless X ≥ 251,000 |
| 🔴 **Fri Oct 2 08:30** | **NFP September + household survey** (+ READ_CAP dated re-trigger) | 🔒 **CARD FROZEN 9/24 + AMENDMENT 1 (pre-print 9/29)** → `docket/GRADING_CARD_20261002_NFP.md`: **v2 fires on LEG A alone** (+150K on the 9/4 vintage; LEG C met) · LEG B EPOP ≥59.0 recorded · **T-03 AND T-04 both fire at ≤58.7** · v8 restore leg 2 (net Jul+Aug revision ≥0) · 12-cell U-3 × LFPR · WQ-175 ② revision watch. ✅ **No lapse: CR through 12/11 passed 9/1** (news sweep 9/29) — card §4.1 falsifier does not trigger. Consensus ~+90K `[2ND]`; LEG A needs +150K |
| 📅 **Oct 8 · Oct 30 · ~Nov 3 · Dec 11** | Canada counter-tariff US-exporter re-check #1 · **ECI Q3** (card owed ~Oct 23) · **JOLTS September (`~` modeled — RE-VERIFY by Oct 20)** · **Federal CR expiry — a lapse halts BLS AND the weekly claims report** | `docket/CATALYSTS.tsv` rows carry the letters |

---

## PENDING INPUTS

> 🔒 **WHOLE SECTION ROTATED to `STATUS_DETAIL.md` § `pending-inputs-20260904` (verbatim, 2026-09-04, 4th rotation).** **Every window in it is DRAINED or CONSUMED** — the only items still owed are carried in NEXT SESSION PICKUP below. *(Sentence end repaired 2026-09-24: an earlier edit had glued the PICKUP heading onto this line, so the heading did not render.)*

## NEXT SESSION PICKUP

> 🔒 **The 2026-09-17 slate (items 1–9 as written) → `STATUS_DETAIL.md` § `status-rotated-20260924`.** This slate is FORWARD work only.

1. 📅 **Thu 10/1 08:30 — claims w/e Sep 26. Card FROZEN** (`docket/GRADING_CARD_20261001_claims.md`). Order per its §9: ① regenerate `ΔMA` `(X − 207,000)/4`, the `MA_next` column (retained 602,000) and the T-01 bound (398,000) on the as-published vintage · ② apply the **revised-vintage counting rule** to both counters, then grade four axes · ③ **resolve LAB-03** (❌ unless ≥251,000) · ⚠️ attribution note: Kauai hurricane claims (1,786 w/e 9/19, `1,786 / 197,000 = 0.9%`) are a known HI component — state it, don't grade on it → `PREDICTIONS.tsv` + SCOREBOARD §A on the **as-made 65%** · ④ `git mv` the card, build the 10/8 card same session.
2. 📅 **Fri 10/2 08:30 — NFP September. Card FROZEN** (`docket/GRADING_CARD_20261002_NFP.md`). Revised Jul/Aug FIRST, then re-solve LEG A and §3c, then read September. §3f carries the pre-committed post-print values for LAB-18/LAB-19; §3g the WQ-175 ② revision watch (resolving ALFRED vintage `20261002`). ⚠️ Shutdown falsifier (§4.1).
3. ✅ **v4 JOLTS-August bands DISCHARGED 9/29 (v4 → 2).** Next JOLTS (September, `~Nov 3` modeled) re-tests LEG C on August's REVISED value — **re-verify the date by Oct 20; it is now a CATALYSTS row so `card_required_check.py` can see it.** A LESSONS entry for the modeled-date miss (n=2: 9/1, 9/29) is owed but **LESSONS is at 99% of budget — rotate first** (item 7).
4. 📅 **2026-10-08 — Canada counter-tariff US-exporter re-check #1.** Named and unchecked: IL DCEO · MN DEED · IA Workforce Development · WI DWD WARN primaries. SEARCH-NOT-FOUND until those four are read.
5. 🔧 **Build debt carried:** base-rate the CORRECTIVE, not just the original (L-25; L-32) · **BD-32** template split of `ΔMA` vs `MA_next` (hand-applied on every card since 9/17; now also the revised-vintage counter rule) · **BD-33** state-breadth promotion + base rate · **BD-34** postings YoY · **BD-35** fetch-summary guard · BD-23 · BD-26 · BD-31 (one declaration: the 10/2 card's §3b cross-product leg never ran). Detail → `STATUS_DETAIL.md` § `status-rotated-20260924`.
6. 🔒 **Reader guard (L-33) held 9/24:** `dol.gov/ui/data.pdf` returned an Akamai `Access Denied` stub (382 B HTML) to a bare `curl`; a browser-header request returned the PDF. **Check `file` before parsing** — the stub fails loud, a summary does not.
7. 📐 **READ CAP:** STATUS rotated 9/24 — **under the 32,550 B budget but still ABOVE the rule-5 STOP (<22,785 B)** (`python3 scripts/read_cap_check.py --agent LABOR` for the figure); finishing that rotation is owed at the unconditional 2026-10-02 re-trigger** (a structural pass over KEY THRESHOLDS + PREDICTIONS prose, not a line trim). `NEXUS_BRIEF.md` split 9/24 — hot brief under budget, pre-split file verbatim in `archive/`. `LESSONS.md` sits at 99% of budget: **rotate before the next lesson is added.**
8. ✅ **FOLDED 2026-09-29 (same session, Will-directed):** ① cadence **WEEKLY** declared (measured: max gap 7d since 8/20; 10d twice before) · ② `WATCH_FOR["LABOR"]` re-proposed — 9 phrases, harness-tested, 6 current dropped/re-worded, 9 rejected by name, 7 counted gaps → `PROME/inbox/2026-09-29_from-LABOR_cadence-and-watch-terms.md` (cc WALTER) · ③ `TRADE.md` §2 re-stated: **KELYA $7.5P expired worthless 8/21** (close $17.09), no FORGE line. **Still owed from ③: the KELYA post-mortem question** (open since 8/21).
9. ✅ **WARN refresh ATTEMPTED 2026-09-29 — NOT POSSIBLE like-for-like:** both public aggregators now publish all-time totals only. T-07 carried `[STALE 2026-07-02]` and declared unmeasurable; **BD-36** opened for a monthly source. The 10/8 Canada re-check reads four state primaries directly and does not depend on it.

## BOTTOM LINE

**✅ 2026-09-29 — JOLTS AUGUST GRADED THE DAY IT PRINTED; THE FLOW SIDE OF THE FREEZE THAWED. SCORE 29 → 28/75.** August hires **5,192K** vs separations **5,070K** ⇒ NET **`+122K`** [BLS, 9/29 10:00 ET, issuer API]. That was v4's pre-registered band (NET >0 ⇒ 3 → 2), so v4 moved without a judgment call. **July was revised from NET −18K to +18K** (hires +92K, separations +56K) — the "third straight negative month" I carried for four weeks did not survive revision, the same thing that happened to July's negative payroll print.

🔴 **THE CONSEQUENCE THAT MATTERS: the bull-side kill of my own thesis is now ONE print away.** Freeze-thaw v2 fires on `LEG A ∧ (LEG B ∨ LEG C)`; LEG C (JOLTS NET >0 both months) is now met, so **a September payroll print ≥ +150K on Friday fires it** regardless of EPOP — stand down vectors 4/6/7 and re-grade the book. The frozen 10/2 card assumed LEG C was unreachable because it believed JOLTS printed Oct 6; I amended it **pre-print**, no band touched. ⚠️ **Two honest weaknesses in LEG C:** July's leg is only `18,000` above zero, and August is preliminary — both could revise away after a fire.

**Also caught up:** Challenger August (52,881 cuts; **AI fell to #4 at 6.5%**, v5 holds 4 because tech cuts are still +51.7% YTD) · Florida unemployment **4.5% Aug / 4.6% Jul**, falling three months (T-11 further away). **WARN aggregate is stale since Jul 2** — parked, fold-by 10/8.

**Next — Thu 10/1 claims (LAB-03 resolves ❌ unless ≥251K), Fri 10/2 NFP September (v2 on LEG A alone; v8 leg 2; LAB-18's first draw).**
````

<a id="status-rotated-20261008"></a>
## § `status-rotated-20261008` — STATUS.md surfaces superseded by the 10/8 claims grade (verbatim as they stood after the 10/2 closeout, rotated 2026-10-08 08:35 ET; no figure changed)

**Last Updated:** 2026-10-02 11:15 ET *(PROME-spawned, `prome-70`, WQ-184 due-row DOCKET L287; FULL CLOSEOUT on Will's word via PROME 11:13 ET — 1c consumer check run: RED packeted (Aug +162K stale at its STATUS:46); events-10/2–10/16 memo for PROME)* · ✅ **NFP SEP GRADED at the BLS primary (USDL-26-1549) off the frozen card: +29K; Jul −10K / Aug +133K (net −60K); U-3 4.2%, LFPR 61.8%, EPOP 59.2%. Bull-side kill (v2 LEG A, bar re-solved +177K) NOT fired; Kill A 0/3; T-03/T-04/T-06/T-08/T-13 not fired; v8 counter reset 0 of 2; LAB-18 15→10%, LAB-19 60→81%. Score unchanged 28/75.** Inbox drained (1: SB 951 signed 9/30). *Prior:* 2026-10-01 12:56 ET *(PROME-spawned, `prome-0c` slate, WQ-184 — FULL CLOSEOUT on Will's word 12:52 ET; post-delivery receipts = PICKUP 10)* · ✅ **Claims w/e Sep 26 + Challenger Sep GRADED at primary; LAB-03 ❌ resolved; 10/8 claims card frozen; 10/2 NFP card ARMED (Amendment 2, no band moved); inbox drained (2).** Score unchanged **28/75**. *Prior:* 2026-09-29 13:50 ET · ✅ **JOLTS Aug GRADED same day** (printed 9/29 vs a docketed `~Oct 6`): NET `5,192 − 5,070 = +122K` ⇒ **v4 3 → 2** on its pre-registered band; Jul NET revised −18K → +18K ⇒ **freeze-thaw LEG C MET. Score 29 → 28/75.** 10/2 card amended pre-print. Challenger Aug + FL UR caught up; parked items folded; news sweep (no 10/1 lapse). **READ-CAP TRIM executed 9/29** (see banner).
**Status:** 🟠 **LOW-FIRE / LOW-HIRE — the flow side turned (JOLTS NET >0 two months).** Claims 197K / MA 200,000 · CC 1,701K · JOLTS hires 5,192K / 3.3% · layoffs rate 1.0% · NFP Sep **+29K** (Jul rev −10K, Aug rev +133K) · U-3 4.2% on LFPR 61.8% · EPOP 59.2%. **Bull-side kill (freeze-thaw v2) did NOT fire 10/2** (needed ≥+177K on the revised bar); LEG A is the open leg again — next draw Nov 6.
| 7 | UI exhaustion / CC grind | **3** 🟠 | flat | CC <1,750K ×4 → drop to 2: **count 3 of 4** (10/1: Sep 5 1,717K · Sep 12 1,712K rev · Sep 19 1,701K). **4th week = the 10/8 print ⇒ v7 3 → 2 if CC w/e Sep 26 <1,750K** (card frozen) |
| 13 | Claims / shadow gap | **2** 🟡 | flat | <200K ×4 → drop to 1: **count 3 of 4** (10/1: 198K/198K rev/197K; margins `2,000`/`2,000`/`3,000`). **10/8 print ≤199K ⇒ v13 2 → 1** (card frozen). >250K sustained → T-01 |
**Total 28/75** (`28/75 = 37.3%`) · 🔴 1 (v5) · 🟠 3 (v1, v6, v7) · 🟡 4 (v3, v4, v8, v13) · ⚪ 7 (v2, v10, v11, v12, v14, v15, v16). v9 merged into v6.
| Initial claims (MA basis) | **197K / MA 200,000** [w/e Sep 26 · obs 2026-09-26 · DOL 2026-10-01] · window 207/198/198/197 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** | Band B 10/1 (MA −2,500, all roll-off — mechanical). T-01 `250,000 − 200,000 = 50,000` away · T-02 `103,000` away. **Next `R` = 207,000 (w/e Sep 5) ⇒ `(X − 207,000)/4`; T-01 MA bound `X > 407,000`; a 197K repeat ⇒ MA 197,500 on the roll-off alone.** RAW SA only |
| Continuing claims | **1,701K** [w/e Sep 19 · obs 2026-09-19 · DOL 2026-10-01]; 4-wk MA 1,723,750; IUR 1.1% | v7 drop needs <1,750K ×4 | **3 of 4** (`49,000` inside). A cost/duration gauge, not early warning |
## EXIT RULES · vintage sweep (C1) run 2026-10-02: 4/4 rails re-stamped on the 10/2 CES/CPS vintage (Kill A · Kill B · v2 legs A/B/C · break-confirm)
- **Kill B:** claims ≤185K ×5 clean sessions. 0 of 5.
- **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%.
| ✅ **Tue 9/29** | **JOLTS Aug** (undocketed; 2nd modeled-date miss) | v4 3 → 2 · LEG C met · score 28/75 · KB-LAB-193 |
| ✅ **Thu 10/1 08:30** | Claims w/e Sep 26 **197,000** (MA 200,000) + CC w/e Sep 19 **1,701,000** | Band B · T01-a · **v13 3 of 4 · v7 3 of 4** · Kill B 0 · **LAB-03 ❌** · KB-LAB-200 · card → `docket/graded/` |
| 🔴 **Thu 10/8 08:30** | Claims w/e Oct 3 + CC w/e Sep 26 | Card `docket/GRADING_CARD_20261008_claims.md` (frozen 10/1). **Both counters at 3 of 4: ≤199K ⇒ v13 → 1; CC <1,750K ⇒ v7 → 2.** `(X − 207,000)/4`; T-01 bound `X > 407,000` |
| 📅 Oct 8 · Oct 13 · Oct 30 · ~Nov 3 · **Nov 6** · Dec 11 | Canada tariff exporter re-check · **KS WARN check (v11, SW-KS packers)** · **ECI Q3** (card ~Oct 23) · JOLTS Sep (`~`, re-verify by Oct 20) · **NFP Oct (LEG A draw 2 · LAB-18/19 draw 2 · §3g Aug 3rd estimate)** · **CR expiry — a lapse halts BLS and weekly claims** | CATALYSTS rows carry the letters |
1. ✅ **10/2 NFP GRADED** (card §8 written; **`git mv` to `docket/graded/` DEFERRED, fold-by 2026-10-05** — TERRY's live QQQ expiry card + RED CATALYSTS cite the top-level path; move then, repoint, packet TERRY/RED; memo `PROME/inbox/2026-10-02_from-LABOR_september-payrolls-grade.md`). **Next NFP 11/6:** re-check JOLTS-Sep LEG C first (prints ~Nov 3), then re-solve LEG A on revised Aug/Sep; §3g third estimate of Aug (watch lines +73.5K / +183.5K); LAB-18 bar Oct ≤58.6; LAB-19 needs one more LF >0. **Card owed ~10/30** (multi-loaded).
0. ⏰ **ARMED FOR NEXT WAKE (2026-10-02 closeout):** ① **≥Mon 10/5 — `git mv docket/GRADING_CARD_20261002_NFP.md docket/graded/`**, repoint own refs (STATUS, NEXUS_BRIEF, CATALYSTS, PUBLISHED); external citers already notified (RED packet `f39262c69`), TERRY's QQQ setup card cites it too — packet TERRY at the move. ② **Thu 10/8 claims grade** (card frozen) + **build the 10/15 claims card the same session** (roll-off w/e Sep 12, 198K — regenerate §1/§3, never copy forward). ③ **ECI Q3 card by ~10/23** (C2a, 10/30 print). ④ **NFP Oct card by ~10/30** (multi-loaded: v2 LEG A draw 2, LAB-18/19 draw 2, §3g third estimate) — re-check JOLTS-Sep LEG C (~11/3) before 11/6. ⑤ C2-0 note: LAB-19 now **81% (≥60%)**, registered 9/4 — enters the stale-high-confidence sweep only if unmoved 60+ days (≥2026-11-03). ⑥ **BD-37:** `alfred_vintages.py --write` drops `#` provenance lines. Diff the header after the 11/6 `--write`. PAYROLL_VINTAGES refreshed 10/2 (ALFRED 20261002).
2. 📅 **Thu 10/8 — claims card FROZEN** (`docket/GRADING_CARD_20261008_claims.md`): v13 and v7 both at 3 of 4 — the print can move the score 28 → 26/75. Grade, archive, build the 10/15 card same session.
3. 📅 **10/8 — Canada exporter re-check:** IL DCEO · MN DEED · IA Workforce Development · WI DWD WARN primaries, all unread. SEARCH-NOT-FOUND until read.
4. ✅ **`LESSONS.md` rotated 9/29 (rotation 5): 32,285 → 22,125 B**; L-27/L-28/L-29 demoted with every rule retained, verbatim archive. The modeled-date miss was folded into **L-26 as n=2** (not a new lesson) and mechanized: `spine_check.py` now gates JOLTS + FL UR; JOLTS Sep and Challenger Sep are CATALYSTS rows.
10. 📌 **Post-delivery receipts, 2026-10-01 (full closeout on Will's word via PROME, 12:52 ET):**
   - **12:26 ET — PROME landed all 12 adopted WATCH_FOR phrases** in `~/Research-Intake/scripts/newsweep_config.py` (commit `28e61eb`; verified at the diff: the 12 named, `jobless claims rise` absent, six old phrases replaced).
   - **12:31 ET — DAEDALUS `9343a4947` repaired `scripts/consumer_check.py`'s dead-banner branch; its v1 would have wrongly cleared my live 10/02 NFP card** (v2 does not). **Fleet rule: a card's line 1 must never read `FROZEN <ISO date>`.** Checked this session: both live cards and the template do NOT match the regex; the rule is now on `docket/TEMPLATE_claims_card.md`.
   - **12:24 ET — CARL pre-registered its 10/02 V16 branches** (`AGENTS/CARL/docket/CATALYSTS.tsv`, `2288ba032`): a net revision of exactly 0 does **NOT** satisfy CARL's "net up-revisions" letter, while my v8 leg 2 (`≥0`) passes. **Two tests, never one grade**; CARL reads the release-stated R, I compute it from PAYEMS levels (NFP card Amendment 2 §2a).
   - **Independent read of the 10/8 card + NFP Amendment 2 (Opus, read-only):** 0 ❌, 6 ⚠️ — all applied pre-print (map completed: v6, T-13, absorption cell, LAB-19; Kill A "unless" restored; §3c's stale 30/75 → **29/75** if v8 restores; 10/8 header now notes a 10/2 v2 fire would stand v7 down first; T-02 first firing print 104,000 away).
## BOTTOM LINE (as of 2026-10-02)

**2026-10-02 — September hiring nearly stalled, and the bull-side kill did not fire.** Payrolls +29,000; July revised to −10,000 and August to +133,000, so the two months are 60,000 lower than first reported (BLS USDL-26-1549, 10/2). The revision lifted the kill bar to +177,000, and the print missed it by 148,000. U-3 rose to 4.2%, but on a labor force that grew 485,000 — more people looking, not mainly more people laid off. EPOP rose to 59.2%, so no EPOP trigger fired. Score unchanged **28/75**.

⚠️ Weak payrolls are not a firing signal under my own letters: T-06 needs U-3 ≥4.3% and missed by 0.1pp, and claims are 197,000. LAB-19 (the labor force is re-expanding) is now 81% on its first draw, which argues **against** my supply-shrink core tension. **Next — Thu 10/8 claims (both counters at 3 of 4) · Fri 11/6 NFP (LEG A draw 2; re-check JOLTS LEG C on ~Nov 3 first).**

<a id="status-rotated-20261015"></a>
## § `status-rotated-20261015` — STATUS.md surfaces superseded by the 10/15 claims grade (verbatim as they stood before the 10/15 grade — the 10/8 closeout plus labor-89's 10/14 edits and the 10/15 08:1x crash-recovery repairs; rotated 2026-10-15 08:34 ET; no figure changed)

**Last Updated:** 2026-10-08 08:35 ET *(PROME-spawned, `prome-fc`, WQ-389 Tier-1 due-row wake)* · ✅ **CLAIMS w/e Oct 3 GRADED at the DOL primary off the frozen card: 197,000 (band B) · MA 198,000 (−2,500, all roll-off) · CC 1,716,000. Both counters completed 4 of 4 ⇒ v13 2 → 1, v7 3 → 2; score 28 → 26/75. Nothing fired.** Canada counter-tariff re-check #1: NO EVIDENCE (IL/IA/WI verified, MN unread). Inbox drained (2: Workday). 10/15 card frozen. *Prior:* 2026-10-02 11:15 ET — NFP Sep graded (+29K; v2 LEG A not fired). Superseded surfaces → DETAIL § `status-rotated-20261008`.
**Status:** 🟠 **LOW-FIRE / LOW-HIRE — the flow side turned (JOLTS NET >0 two months).** Claims 197K / MA 198,000 · CC 1,716K (v13 → 1, v7 → 2 on 10/8) · JOLTS hires 5,192K / 3.3% · layoffs rate 1.0% · NFP Sep **+29K** (Jul rev −10K, Aug rev +133K) · U-3 4.2% on LFPR 61.8% · EPOP 59.2%. **Bull-side kill (freeze-thaw v2) did NOT fire 10/2** (needed ≥+177K on the revised bar); LEG A is the open leg again — next draw Nov 6.
| 7 | UI exhaustion / CC grind | **2** 🟡 | ↓1 | ✅ **Graded 10/8: CC <1,750K ×4 MET** (Sep 5 1,717K · Sep 12 1,712K · Sep 19 1,699K rev · Sep 26 1,716K) **⇒ 3 → 2.** ⚠️ No letter returns it to 3 — a CC rise moves nothing until one is written at a self-directed C2 (pickup 2) |
| 13 | Claims / shadow gap | **1** ⚪ | ↓1 | ✅ **Graded 10/8: <200K ×4 MET** (198/198/199 rev/197K; w/e Sep 26 margin 1,000) **⇒ 2 → 1.** 230–250K single ⇒ → 3 (band C); >250K sustained → T-01. ⚠️ No letter returns 1 → 2 (pickup 2) |
| Initial claims (MA basis) | **197K / MA 198,000** [w/e Oct 3 · obs 2026-10-03 · DOL 2026-10-08] · window 198/198/199/197 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** | Band B 10/8 (MA −2,500, all the 207,000 roll-off — mechanical; w/e Sep 26 rev 197 → 199K). T-01 `250,000 − 198,000 = 52,000` away · T-02 `300,000 − 197,000 = 103,000` away. **Next `R` = 198,000 (w/e Sep 12) ⇒ `(X − 198,000)/4`; T-01 MA bound `X > 406,000`; a 197K repeat ⇒ MA 197,750 — the roll-off tailwind is spent.** RAW SA only |
| Initial claims (bull) | `197,000 − 185,000 = 12,000` above | ≤185K ×5 = Kill B | 0 of 5 |
| Continuing claims | **1,716K** [w/e Sep 26 · obs 2026-09-26 · DOL 2026-10-08]; 4-wk MA 1,711,000; IUR 1.1%; w/e Sep 19 rev 1,701 → 1,699K | v7 drop needed <1,750K ×4 | ✅ **4 of 4 MET 10/8 ⇒ v7 3 → 2** (`1,750,000 − 1,716,000 = 34,000` inside). A cost/duration gauge, not early warning |
## EXIT RULES · vintage sweep (C1) run 2026-10-08: 4/4 rails re-read — Kill A + v2 legs A/B/C on the 10/2 CES/CPS + 9/29 JOLTS vintages (no new print since); Kill B + break-confirm re-stamped on the 10/8 claims vintage
- **Kill B:** claims ≤185K ×5 clean sessions. 0 of 5 (10/8: 197,000, `12,000` above).
- **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%. 10/8: MA 198,000, `52,000` below.
| 🔒 Sep 29 – Oct 1 | JOLTS Aug · claims w/e Sep 26 · Challenger Sep — all graded | rows verbatim → DETAIL § `status-rotated-20261008` |
| ✅ **Thu 10/1 05:30** | Challenger Sep **43,281**; AI `9.15%` | 2a-1 · 2b-1′ (v5 share leg 2 of 2) · 2c-2′ (tech +53.8%) ⇒ **v5 holds 4** · KB-LAB-201 · card → `docket/graded/` |
| ✅ **Thu 10/8 08:30** | Claims w/e Oct 3 **197,000** (MA 198,000) + CC w/e Sep 26 **1,716,000** | Band B · T01-a · **v13 4 of 4 ⇒ 2 → 1 · v7 4 of 4 ⇒ 3 → 2 · score 26/75** · Kill B 0 · KB-LAB-205 · card → `docket/graded/` |
| ✅ **Thu 10/8** | Canada counter-tariff exporter re-check #1 | **NO EVIDENCE** — IL/IA/WI VERIFIED absent, MN SEARCH-NOT-FOUND · KB-LAB-203 · re-check #2 Nov 9 |
| 🔴 **Thu 10/15 08:30** | Claims w/e Oct 10 + CC w/e Oct 3 | Card `docket/GRADING_CARD_20261015_claims.md` (frozen 10/8). `(X − 198,000)/4`; T-01 bound `X > 406,000`; band C ⇒ v13 1 → 3; v13/v7 streaks record-only |
| ✅ **Fri 10/2 08:30** | **NFP Sep +29K** (Jul −10K, Aug +133K, net −60K) · U-3 4.2% · LFPR 61.8% · EPOP 59.2% · AHE +3.0% YoY [BLS USDL-26-1549] | 3a-3 · §3b cell 4.2×up (no band) · **v2 LEG A ❌ (bar +177K)** · Kill A 0/3 · T-03/T-04/T-06/T-08/T-13 not fired · v8 counter → 0 of 2 · LAB-18 → 10% · LAB-19 → 81% · AHE packets CARL+HENRY · card move deferred (pickup 1) |
| 📅 Oct 13 · Oct 30 · ~Nov 3 · **Nov 6** · Nov 9 · Dec 11 | **KS WARN check (v11, SW-KS packers)** · **ECI Q3** (card ~Oct 23) · JOLTS Sep (`~`, re-verify by Oct 20) · **NFP Oct (LEG A draw 2 · LAB-18/19 draw 2 · §3g Aug 3rd estimate)** · Canada re-check #2 · **CR expiry — a lapse halts BLS and weekly claims** | CATALYSTS rows carry the letters |
0. ⏰ **ARMED FOR NEXT WAKE (2026-10-08 closeout):** ① **Thu 10/15 claims grade** (card frozen 10/8; streaks record-only — the score moves only on band C ⇒ v13 1 → 3, bands D/E, or T-01 at `X > 406,000`) + build the 10/22 card the same session. ② **ECI Q3 card by ~10/23** (C2a, 10/30). ③ **NFP Oct card by ~10/30** (multi-loaded: v2 LEG A draw 2, LAB-18 bar Oct ≤58.6, LAB-19 needs one more LF >0, §3g Aug third estimate, watch lines +73.5K / +183.5K) — re-check JOLTS-Sep LEG C (~11/3) first, then re-solve LEG A on revised Aug/Sep. ④ C2-0: LAB-19 81% (registered 9/4) enters the stale-high-confidence sweep only if unmoved 60+ days (≥2026-11-03). ⑤ **BD-37:** diff the PAYROLL_VINTAGES header after the 11/6 `alfred_vintages.py --write`.
**2026-10-08 — Layoffs stayed low for a fourth straight week, so two of my alarm dials stepped down exactly as pre-committed.** New jobless claims were 197,000 (week to Oct 3); the 4-week average fell to 198,000, but all of that drop is an old 207,000 week leaving the average — mechanical, not improvement (DOL 10/8). People still collecting benefits: 1,716,000. Both four-week streaks completed, so the claims vector drops 2 → 1 and the benefits-grind vector 3 → 2: score **28 → 26/75**. Nothing fired.
⚠️ The claims streak survived its last week by 1,000 (w/e Sep 26 revised 197,000 → 199,000) — real on the published numbers, and thin. These are threshold de-escalations of level letters, not a mechanism call, and neither vector has a letter to step back up short of 230,000+ claims or T-01 (parked as a letter question). The Canadian counter-tariff check found no US-exporter layoff filings in IL, IA or WI 30 days in — no evidence, not no effect. **Next — Thu 10/15 claims (card frozen) · Fri 10/30 ECI Q3 · Fri 11/6 NFP (LEG A draw 2).**

<a id="status-rotated-20261021"></a>
## § `status-rotated-20261021` — STATUS.md surfaces superseded at the 10/21 C2 session (verbatim as they stood after the 10/15 closeout; rotated 2026-10-21 09:06 ET; no figure changed). Original STATUS line numbers in brackets.

[L2] **Last Updated:** 2026-10-15 08:34 ET *(PROME-spawned, prome-73, WQ-184 Tier-1 due-row wake DOCKET L625/L626 + crash recovery of labor-89, Will-launched 10/14, which died with the box ~03:08 ET 10/15)* · ✅ **CLAIMS w/e Oct 10 GRADED at the DOL primary off the frozen card: 199,000 (band B) · MA 198,500 (+250, mechanical) · CC 1,710,000. Nothing fired; score 26/75 unchanged; v13/v7 streaks 5, record-only.** labor-89 residue committed (`67106d181`, `4eee20f26`): the JOLTS-openings base rate is WITHDRAWN (not reproduced) and its REGINALD packet discarded. KS WARN check SEARCH-NOT-FOUND. JOLTS Sep confirmed Tue 11/3. 10/22 card frozen. *Prior:* 2026-10-08 08:35 ET — claims w/e Oct 3 graded (197,000; v13 → 1, v7 → 2). Superseded surfaces → DETAIL § `status-rotated-20261015`.
[L22] | 7 | UI exhaustion / CC grind | **2** 🟡 | ↓1 | ✅ Graded 10/8: CC <1,750K ×4 ⇒ 3 → 2. **10/15: CC 1,710K** (w/e Oct 3; Sep 26 rev 1,716 → 1,714K) — streak 5, record-only (`1,750,000 − 1,710,000 = 40,000` inside). ⚠️ No letter returns it to 3 — a CC rise moves nothing until one is written at a self-directed C2 (pickup 2) |
[L25] | 11 | ICE worksite → layoffs | **1** ⚪ | ↓1 | Floor. → 2 only on a raid-linked WARN/layoff filing or negative TX/FL construction. **9/29: SW-Kansas packer raid (slaughter −16% one day, `[2ND]`) is absence, not a filing — holds 1. KS WARN check graded 10/15: SEARCH-NOT-FOUND** (public list; 7 non-public records — KB-LAB-216) |
[L27] | 13 | Claims / shadow gap | **1** ⚪ | ↓1 | ✅ Graded 10/8: <200K ×4 ⇒ 2 → 1. **10/15: 199,000, band B** (w/e Oct 3 rev 197 → 198K) — streak 5, record-only; new week's margin 1,000. 230–250K single ⇒ → 3 (band C); >250K sustained → T-01. ⚠️ No letter returns 1 → 2 (pickup 2) |
[L50] | JOLTS openings (LEVEL — no band) | **7,079K / 4.3%** [Aug P], **−256K** (Jul rev 7,335K); consensus ~7,228K `[2ND]` ⇒ ~−149K miss | none registered — **band question (REGINALD 9/29 (b)) RE-PARKED 10/15, fold-by 2026-10-27** (pickup 9) | **Benign on flow (NET), weak on demand (openings)**. 3-mo change `7,079 / 7,537 − 1 = −6.08%` — **1st month ≤ −5%** (Jul `7,335 / 7,585 − 1 = −3.30%`). ⚠️ **The 10/14 base rate (6 of 17 episodes; short `3/14`; base `65/265`) is WITHDRAWN — not reproduced 10/15:** four definitions tried (FRED JTSJOL/EMRATIO, 2001–Aug 2026 ex-2020–21) give 27–29 episodes and a short-episode hit rate of `10/24`–`12/24` against a `58/269`–`89/270` base — the opposite direction. Cite neither until a definition is written down first and reproduced |
[L55] | FL UR | **4.5%** [Aug P · obs 2026-08-01] · 4.6 · 4.7 · 4.8 — 3 declines | >5.0% or 5th rise = T-11 | `0.5pp` headroom. **Instrumented in `labor_data.py` 9/29** |
[L80] ## EXIT RULES · vintage sweep (C1) run 2026-10-15: 4/4 rails re-read — Kill A + v2 legs A/B/C on the 10/2 CES/CPS + 9/29 JOLTS vintages (no new print since; JOLTS Sep confirmed Tue 11/3 10:00); Kill B + break-confirm re-stamped on the 10/15 claims vintage
[L100] | ✅ **Thu 10/15 08:30** | Claims w/e Oct 10 **199,000** (MA 198,500) + CC w/e Oct 3 **1,710,000** | Band B · T01-a (bound re-solved 405,000) · v13/v7 streaks 5, record-only · score 26/75 unchanged · Kill B 0 · KB-LAB-217 · card → `docket/graded/` |
[L101] | ✅ **Thu 10/15** | KS WARN check (v11, SW-KS packers; docketed 10/13) | **SEARCH-NOT-FOUND** — public KANSASWORKS list has no notice after 5/1; ids 2305–2311 non-public · v11 holds 1 · KB-LAB-216 |
[L109] 0. ⏰ **ARMED FOR NEXT WAKE (2026-10-15 closeout):** ① **Thu 10/22 claims grade** (card frozen 10/15; streaks record-only — the score moves only on band C ⇒ v13 1 → 3, bands D/E, or T-01 at `X > 404,000`) + build the 10/29 card the same session. ② **ECI Q3 card by ~10/23** (C2a, 10/30). ③ **JOLTS Sep card by 10/27** (multi-loaded: LEG C · v4 NET letter · layoffs-rate ≥1.2% bar; release Tue 11/3 10:00, confirmed) — and settle pickup 9 (openings band) before it. ④ **NFP Oct card by ~10/30** (multi-loaded: v2 LEG A draw 2, LAB-18 bar Oct ≤58.6, LAB-19 needs one more LF >0, §3g Aug third estimate, watch lines +73.5K / +183.5K) — re-check JOLTS-Sep LEG C (11/3) first, then re-solve LEG A on revised Aug/Sep. ⑤ C2-0: LAB-19 81% (registered 9/4) enters the stale-high-confidence sweep only if unmoved 60+ days (≥2026-11-03). ⑥ **BD-37:** diff the PAYROLL_VINTAGES header after the 11/6 `alfred_vintages.py --write`. ⑦ **Self-directed C2 batch, 10/16–10/21 (non-print day):** pickup 2 (return letters, base rate first) + pickup 8 (v11 scope) + pickup 2a's Will-gated charter edits if Will has ruled.
[L110] 1. ✅ **DONE 2026-10-14 — 10/2 NFP card → `docket/graded/GRADING_CARD_20261002_NFP.md`** (git mv; own refs repointed in KB, PUBLISHED, the 10/2 synthesis; `STATUS_DETAIL.md` left verbatim as the dated record). Path notices: `AGENTS/RED/inbox/` + `AGENTS/TERRY/inbox/2026-10-14_from-LABOR_nfp-card-moved-to-graded.md`; PROME via the completion memo.
[L111] 2. 🅿️ **RE-PARKED 2026-10-14, fold-by 2026-10-21 — v7/v13 return letters (the "what moves them back up" gap).** Nothing returns v13 1 → 2 or v7 2 → 3 short of band C / T-01. **Not written tonight on purpose:** it is the eve of the 10/15 print, and a letter written 9 hours before a draw it would grade is the post-hoc risk L-18/L-27 exist for. **Decide in a non-print-day session 10/16–10/21, effective from w/e Oct 17 (10/22 print) onward, with a base rate first** (L-15): the mirror of a `<200K ×4` drop letter needs its own measured bar, not 200K reflected.
[L112] 2a. 🅿️ **DEFERRED 2026-10-14 (dated), needs Will's word — two one-line `CLAUDE.md` edits asked by DAEDALUS:** (i) name `scripts/asmade_audit.py LABOR` at C2's as-made procedure (10/08 packet, ACTION 1); (ii) strike the A10 timestamp sentence in C1's ordering bullet and name `scripts/brief_pin_check.py` (10/14 packet, ACTION 2), plus (iii) the WQ-399 receipt-form line at B5c. **Held because a charter edit on a peer's request waits for Will in-session.** The brief pin itself (10/14 ACTION 1) did NOT land before the 03:08 crash; done at the 10/15 closeout fold.
[L113] 3. ✅ **Canada counter-tariff re-check #1 GRADED 10/8: NO EVIDENCE** — IL (IEBS, to 9/28; IL Trade flag false on all 25) · IA (IWD log, to 9/30) · WI (DWD sheet, to 10/04) VERIFIED absent; MN DEED captcha-blocked ⇒ SEARCH-NOT-FOUND. Record `domain/sources/2026-10-08_CANADA_COUNTERTARIFF_RECHECK1.md`; re-check #2 Nov 9 (working routes in its CATALYSTS row; HS 8716 trailer perimeter question parked there). **Workday 9/29 reorg** (WALTER SIG-W-20261007-013/-017): 8-K ~2.5% of >21,000; CA EDD Pleasanton **142**, eff 11/30 ⇒ w/e Dec 5; `142 / 20,000 = 0.71%` — state-level only (WARN_COHORT, KB-LAB-204).
[L117] 8. 🅿️ **RE-PARKED 2026-10-15 (print day; same self-directed C2 batch as item 2), fold-by 2026-10-21 — v11 letter scope:** the re-escalation letter names TX/FL *construction*; the first live raid case is KS *meatpacking* (WALTER SIG-W-20260929-002). Decide on the letter's merits, never re-scoped on this event (L-18/L-27). **Evidence state 10/15:** KS WARN check (CATALYSTS 10/13) graded **SEARCH-NOT-FOUND** — public KANSASWORKS list has no notice dated after 2026-05-01 and none from a SW-KS packer; record ids 2305–2311 are non-public (401) ⇒ not VERIFIED-absent (KB-LAB-216). v11 holds 1.
[L119] 9. 🅿️ **RE-PARKED 2026-10-15, fold-by 2026-10-27 (before JOLTS Sep, Tue 11/3) — REGINALD 9/29 (b): should JOLTS openings carry a registered band?** labor-89 decided NO BAND on 10/14 on a base rate this session could NOT reproduce (openings row) — the decision is withdrawn with its basis; its REGINALD answer packet was never committed and was discarded at crash recovery (REGINALD's ask stays open). Redo at a self-directed C2: **write the episode and hit definitions down first, then compute** (L-15); v4 grades flows, which openings do not measure (L-14).
[L127] **2026-10-15 — Claims are flat: a fifth straight week at 198,000–199,000 on the revised numbers, and nothing on my dials moved.** New jobless claims were 199,000 (week to Oct 10; DOL 10/15); the 4-week average rose 250 to 198,500, which is pure arithmetic — a 199,000 week replaced a 198,000 one. People still collecting benefits: 1,710,000 (week to Oct 3). Score stays **26/75**; nothing fired. Both four-week streaks that stepped the dials down last week are now five weeks long — and count for nothing more, because no rule moves a dial back on them.
[L128] 
[L129] ⚠️ From the overnight crash: the 10/14 session's statistical basis for "no band on job openings" could not be reproduced this morning and is withdrawn — the question is back on the list for 10/27, before September openings print 11/3 — and the answer to REGINALD built on it was never sent. Kansas showed no public layoff filing from the raided meatpacking plants, which is weak evidence either way. **Next — Thu 10/22 claims (card frozen) · Fri 10/30 ECI Q3 (card due 10/23) · Tue 11/3 JOLTS Sep · Fri 11/6 NFP (LEG A draw 2).**


<a id="status-rotated-20261022"></a>
## § `status-rotated-20261022` — STATUS.md surfaces superseded at the 10/22 claims grade (verbatim as they stood after the 10/21 closeout; rotated 2026-10-22 08:39 ET; no figure changed). Original STATUS line numbers in brackets. Where a line was edited only in a fragment, the whole original line is preserved.
[L2] **Last Updated:** 2026-10-21 *(PROME-spawned, session af287aee, WQ-184 Tier-1 due-row wake DOCKET L720 — the self-directed C2 batch)* · ✅ **C2 DECISIONS, each on a base rate written down BEFORE computing (`domain/sources/2026-10-21_C2_BASE_RATES_PREREG.md`, definitions commit `f95654e55`):** v13 return letter **ADOPTED** (R13-c) · v7 return letter **NONE** · JOLTS openings band **NONE** (REGINALD answered) · v11 letter scope **NOT widened** (filing leg already any-state; TX/FL construction proxy graded NOT MET). Spine: **FL UR Sep 4.4%** (landed unnoticed; refreshed). WQ-438 charter edits made (`dcf58da1e`). Score **26/75 unchanged**. *Prior:* 2026-10-15 — claims w/e Oct 10 graded (199,000, band B). Superseded surfaces → DETAIL § `status-rotated-20261021`.
[L3] **Status:** 🟠 **LOW-FIRE / LOW-HIRE — the flow side turned (JOLTS NET >0 two months).** Claims 199K / MA 198,500 · CC 1,710K (v13 1, v7 2; both streaks 5, record-only) · JOLTS hires 5,192K / 3.3% · layoffs rate 1.0% · NFP Sep **+29K** (Jul rev −10K, Aug rev +133K) · U-3 4.2% on LFPR 61.8% · EPOP 59.2%. **Bull-side kill (freeze-thaw v2) did NOT fire 10/2** (needed ≥+177K on the revised bar); LEG A is the open leg again — next draw Nov 6.
[L22] | 7 | UI exhaustion / CC grind | **2** 🟡 | ↓1 | ✅ Graded 10/8: CC <1,750K ×4 ⇒ 3 → 2. **10/15: CC 1,710K** (w/e Oct 3) — streak 5, record-only. **Return letter: NONE — decided 10/21** (every CC candidate leads, lift 1.82–3.57, but fires 21–25% of weeks since 2022; pre-set calm-regime test failed — KB-LAB-218). → 3 only via a new pre-registered letter |
[L27] | 13 | Claims / shadow gap | **1** ⚪ | ↓1 | ✅ Graded 10/8: <200K ×4 ⇒ 2 → 1. **10/15: 199,000, band B** — streak 5, record-only. **Return letter R13-c (adopted 10/21, card §8a):** published 4-wk MA ≥ `1.15 ×` its prior-52-week min ⇒ 1 → 2 (min 198,250 ⇒ ~227,988; lift `0.350/0.196 = 1.78`, but 0 of 2 since 2022). 230–250K single ⇒ → 3 (band C; higher assignment governs). >250K sustained → T-01 |
[L40] | Initial claims (MA basis) | **199K / MA 198,500** [w/e Oct 10 · obs 2026-10-10 · DOL 2026-10-15] · window 198/199/198/199 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** | Band B 10/15 (MA +250, all arithmetic: 199,000 in, 198,000 out; w/e Oct 3 rev 197 → 198K). T-01 `250,000 − 198,500 = 51,500` away · T-02 `300,000 − 199,000 = 101,000` away. **Next `R` = 198,000 (w/e Sep 19) ⇒ `(X − 198,000)/4`; T-01 MA bound `X > 404,000`; a 199K repeat ⇒ MA +250.** RAW SA only |
[L41] | Initial claims (bull) | `199,000 − 185,000 = 14,000` above | ≤185K ×5 = Kill B | 0 of 5 |
[L42] | Continuing claims | **1,710K** [w/e Oct 3 · obs 2026-10-03 · DOL 2026-10-15]; 4-wk MA 1,708,750; IUR 1.1%; w/e Sep 26 rev 1,716 → 1,714K | v7 drop needed <1,750K ×4 | ✅ MET 10/8 ⇒ v7 3 → 2; **streak 5 on 10/15, record-only** (`1,750,000 − 1,710,000 = 40,000` inside). A cost/duration gauge, not early warning |
[L81] ## EXIT RULES · vintage sweep (C1) run 2026-10-21: 4/4 rails re-read — no national print since 10/15 (FL UR is state-level, reads no rail); Kill A + v2 legs A/B/C stand on the 10/2 CES/CPS + 9/29 JOLTS vintages; Kill B + break-confirm on the 10/15 claims vintage
[L84] - **Kill B:** claims ≤185K ×5 clean sessions. 0 of 5 (10/15: 199,000, `14,000` above).
[L90] - **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%. 10/15: MA 198,500, `51,500` below.
[L103] | 🔴 **Thu 10/22 08:30** | Claims w/e Oct 17 + CC w/e Oct 10 | Card `docket/GRADING_CARD_20261022_claims.md` (frozen 10/15; **§8a amendment 10/21: R13-c ⇒ v13 1 → 2 on MA ≥ 1.15 × prior-52-wk min; v7 no letter**). `(X − 198,000)/4`; T-01 bound `X > 404,000`; band C ⇒ v13 1 → 3; v13/v7 streaks record-only |
[L111] 0. ⏰ **ARMED FOR NEXT WAKE (2026-10-21 closeout):** ① **Thu 10/22 claims grade** off the card **incl. §8a amendment** (R13-c: MA ≥ 1.15 × prior-52-wk min ⇒ v13 1 → 2; v7 none) + build the 10/29 card the same session (carry R13-c as a regenerated band). ② **Cards FROZEN 10/21 (0 defects):** `docket/GRADING_CARD_20261030_ECI.md` · `_20261103_JOLTS.md` · `_20261105_Challenger.md` · `_20261106_NFP.md` — grade each off its card; on 11/3 write the LEG C result into the NFP card §2.4. ③ **Repair the T-06 row in KEY THRESHOLDS:** it prints `U-3 ≥4.3%` and omits the EPOP OR-leg; the live letter (TRADE.md §1) on the Sep base = U-3 ≥4.4 OR EPOP ≤58.6 (the NFP card uses it). ④ Self-sweep items → `reports/2026-10-21_self-sweep.md`. ⑤ C2-0: LAB-19 enters the stale sweep only if unmoved to ≥2026-11-03. ⑥ BD-37 after the 11/6 `alfred_vintages.py --write`.
[L123] ## BOTTOM LINE
[L124] 
[L125] **2026-10-21 — No new national print; I used the quiet day to settle three open rule questions, each on a base rate written down before I computed it.** ① A rise in the 4-week average of new jobless claims to 15% above its own one-year low now moves my claims dial up one notch — historically that preceded a further jump about 35% of the time against about 20% for an average week, though both such rises since 2022 fizzled. ② No equivalent rule for continuing claims: it leads well historically but went off constantly in 2022–23 without anything following. ③ A falling job-openings count gets no alarm: since 2001 it has not led worse layoffs or claims (REGINALD told).
[L126] 
[L127] Florida unemployment fell again to 4.4% (September), the fourth straight decline. Score **26/75**, nothing fired. **Next — Thu 10/22 claims (card frozen, amended) · ECI card due 10/23 · Fri 10/30 ECI Q3 · Tue 11/3 JOLTS Sep · Fri 11/6 NFP (LEG A draw 2).**

<a id="status-rotated-20261028"></a>
## § `status-rotated-20261028` — STATUS.md surfaces rotated at the 10/28 housekeeping sweep (READ_CAP rotate tier crossed at 24,506 B; verbatim; rotated 2026-10-28 20:53 EDT; no figure changed). Original STATUS line numbers in brackets.

[L102] | ✅ **Wed 10/21** | C2 batch (DOCKET L720): v13 return letter R13-c · v7 none · openings no band · v11 not widened · FL UR Sep 4.4% | KB-LAB-218/219/220 · 10/22 card amended §8a |
[L131] **2026-10-22 — New jobless claims fell to 194,000 (week to Oct 17; DOL 10/22), and nothing on my dials moved.** The 4-week average dipped 1,000 to 197,750 — pure arithmetic (a 194,000 week replaced a 198,000 one), but it is the lowest average since early October 2022 on the St. Louis Fed's FRED database (current vintage). People still collecting benefits rose 25,000 to 1,728,000 (week to Oct 10) — more than the seasonal pattern expected, still 22,000 under the line I watch, and no rule reads it. Last week was revised up to exactly 200,000, which ended the "under 200,000" run; that run moves no score. Score then **26/75**.
[L132] 
[L133] Florida's new claims are below a year earlier in every week since at least mid-July (13 of 13 checked; week to Oct 10: 6,014 vs 6,340, ETA 539). **Next — Thu 10/29 claims (card frozen) · Fri 10/30 ECI Q3 (card frozen) · Tue 11/3 JOLTS Sep · Fri 11/6 NFP (LEG A draw 2).**
[L2] **Last Updated:** 2026-10-28 *(Will-launched catch-up boot after a dark week)* · ✅ **Late grade: September ISM employment — Mfg 52.7 + Services 50.1, both >50 the same month ⇒ v3 2 → 1 (letter on the 9/3 card; KB-LAB-223); score 26 → 25/75.** Neither Sep print was ever docketed (BD-23 class) — Oct prints now are, as NOCARD rows (v3 at floor, no return letter). 17 inbox items dispositioned (`board_log.tsv`); no threshold fired; spine FRESH. *Prior:* 2026-10-22 *(PROME-spawned, session 84affa50, WQ-479 A / WQ-184 Tier-1 due-row wake DOCKET L719)* · ✅ **Claims w/e Oct 17 graded off the frozen card + §8a: 194,000, band B, nothing fired** — MA 197,750 (−1,000, arithmetic; lowest since w/e 2022-10-01 on FRED IC4WSA) · w/e Oct 10 revised 199,000 → 200,000, which **cut the v13 `<200,000` run to 1** (record-only) · CC 1,728,000 (run 6, record-only) · R13-c `197,750 / 198,250 = 0.9975 < 1.15` no action. **10/29 card frozen** (0 defects). Score **26/75 unchanged**. *Prior:* 2026-10-21 — C2 decisions batch (R13-c adopted; v7 none; openings no band; v11 not widened). Superseded surfaces → DETAIL § `status-rotated-20261022`.
[L114] 1. ✅ **DONE 10/21 — pickups 2, 8, 9 and 2a** (decisions in the matrix v7/v11/v13 rows and the openings row; basis `domain/sources/2026-10-21_C2_BASE_RATES_PREREG.md`). Old pickup text → DETAIL § `status-rotated-20261021`.
[L100] | 🔒 Sep 29 – Oct 8 | JOLTS Aug · claims w/e Sep 26 + Oct 3 · Challenger Sep · NFP Sep · Canada re-check #1 — all graded, nothing fired | rows verbatim → DETAIL § `status-rotated-20261008`, § `status-rotated-20261015` |
[L101] | 🔒 Thu 10/15 | Claims w/e Oct 10 199,000 (band B) · KS WARN check SEARCH-NOT-FOUND | rows verbatim → DETAIL § `status-rotated-20261021` |
[L102] | 🔒 Wed 10/21 | C2 batch (R13-c, v7 none, openings no band, v11 not widened) | row verbatim → DETAIL § `status-rotated-20261028` |
[LAB-11 row, removed 2026-10-28 on VOID] | LAB-11 | AI narrative shield breaks | **50%** | Q3–Q4 | Its "AI = #1 Challenger reason" persistence evidence lapsed Aug (#4, 6.5%) **and Sep (#5, 9.15%)**; confidence NOT re-marked — re-assess at a self-directed C2 |

<a id="status-rotated-20261029"></a>
## § `status-rotated-20261029` — STATUS.md surfaces rotated at the 10/29 claims grade (READ_CAP rotate tier: 24,521 B at boot; rotated to below the 70% stop; verbatim; rotated 2026-10-29 09:07–09:12 EDT; no figure changed). Original STATUS line numbers (HEAD `06e43b0b7`) in brackets.

[L2] **Last Updated:** 2026-10-28 *(Will-launched catch-up boot after a dark week)* · ✅ **Late grade: September ISM employment — Mfg 52.7 + Services 50.1, both >50 the same month ⇒ v3 2 → 1 (letter on the 9/3 card; KB-LAB-223); score 26 → 25/75 → 27/80 with v17 (payroll, created 10/28).** T-07 revived on LayoffAlert monthly; LAB-11 voided. Neither Sep print was ever docketed (BD-23 class) — Oct prints now are, as NOCARD rows (v3 at floor, no return letter). 17 inbox items dispositioned (`board_log.tsv`); no threshold fired; spine FRESH. *Prior:* 2026-10-22 claims grade (194,000, band B, nothing fired; 10/29 card frozen) → DETAIL § `status-rotated-20261028`.
[L5] > 🔒 **HOT/COLD SPLIT** (2026-09-02): this file is **canonical for every live figure, band, score and open grade**; `STATUS_DETAIL.md` is the cold half — **on demand, NOT a boot read**. 🔒 **TRIMMED 2026-09-29 from 31,125 B:** the pre-trim file is preserved **byte-for-byte** at `STATUS_DETAIL.md` § `status-pretrim-20260929` (blob `d7a0f26`) — every shortened row is there word-for-word; no live figure was dropped. Older rotations: § `hotcold-split-inventory`.
[L59] 📐 **Payroll revision bias** (ALFRED, 9/7; moves no threshold): first→current mean **−66.0K**, `35/44 = 79.5%` revised down; by regime NOT DETECTED ≠ absent → DETAIL § `payroll-revision-bias`.
[L101] | ✅ **Thu 10/22** | Claims w/e Oct 17 **194,000** band B · MA 197,750 · CC 1,728,000 · R13-c 0.9975 no action — nothing fired | Card → `docket/graded/GRADING_CARD_20261022_claims.md` §9 · KB-LAB-221/222 |
[L102] | ✅ **Wed 10/28** | Catch-up boot: Sep ISM employment graded late (52.7 / 50.1 ⇒ v3 2 → 1) · 17 inbox items logged (white-collar exit offers AmEx/Microsoft/Skydance — offers and eligibility, not exits; KB-LAB-224) | `board_log.tsv` · KB-LAB-223/224 |
[L110] 0a. 🆕 **2026-10-28:** ✅ v3 return letter R3-B adopted (Will) — record Oct ISM Emp as leg 1 of 2 on 11/2 + 11/4; card `GRADING_CARD_20261203_ISM.md` owed by ~11/26. ✅ 3M Fairmont MN WARN added to `docket/WARN_COHORT.tsv` 10/28 off the DEED notice PDF (62, Dec 18–31). **Housekeeping sweep 10/28:** BD-38 temp-help false red FIXED (tests 10/10); BUILD_DEBT counts re-derived (20 live; 3 malformed rows padded; duplicate BD-33 → BD-40); TRADE.md past sections bannered historical; PUBLISHED.tsv 30 replaced rows marked; dead pointers repointed.
[L113] 5. 🔧 **Owed, not urgent (re-listed 10/28):** KELYA post-mortem question (`TRADE.md` §2, open since 8/21) · build debt, 17 live — nearest: BD-32 claims-template split, BD-37 before the 11/6 `--write`, BD-23 (PROME half) (register: `BUILD_DEBT.md`) · base-rate the CORRECTIVE (L-25/L-32) · Pepsi Knoxville WARN 112 (TN site 403; not in `WARN_COHORT.tsv`) · charter `CLAUDE.md` 53 KB, 1.6× the read budget · **L-34 audit:** every live letter's feeding release has a CATALYSTS row (done 10/28; re-check at each self-sweep).
[L114] 6. 🔒 **Reader guard (L-33 / L-24) — now a tool: `scripts/fetch_primary.py URL --expect <fig>` (BD-35, 10/28) does the steps below and refuses walls/stubs.** the DOL/BLS wall flips with request shape (re-probed 9/29 11:19: bare curl → DOL PDF; `research-bot` UA → BLS HTML; browser UA → 384 B Akamai stub). Save the binary, confirm it with `file`, **text-extract it, check the release-date line, grep each figure in the extracted text** — never quote or grade from a fetch-tool summary. BLS API for JOLTS/LAUS.
[L115] 7. 🔧 **Spine gate hardened 9/29 (reviewer-found false passes):** reads only rows INSIDE the single `## KEY THRESHOLDS` section; AHEAD-of-FRED fails; regression suite `scripts/tests/test_spine_check.py` 19/19 (three reviewer passes; JOLTS matched on its exact gross-hires label). **Keep exactly one `obs` token on each live row** (claims, CC, JOLTS hires, FL UR) or the gate reports CANNOT-VERIFY.
[L120] 12. 🅿️ **PARKED 2026-10-02, fold-by 2027-01-15 — CA SB 951** (WALTER SIG-W-20261001-032, `inbox/WALTER/processed/`): **signature VERIFIED at leginfo** — Approved by the Governor 2026-09-30, Chapter 860, Statutes of 2026; non-urgency ⇒ effective **2027-01-01** (INFERRED from CA Const. art. IV §8(c); no operative-date clause found in the text). EDD must post a notice summary + a **quarterly statewide summary of technological displacements**; report to Legislature by 2028-01-01; §1402.7 sunsets 2029-01-01. **Registered-input decision: NOT now** — no series exists before 2027, and attribution is employer self-reported. Decide at a self-directed C2 once EDD's page exists.
[L122] 11. 🔧 **C5 retirement checklist — run 2026-10-01, MOVES NOT EXECUTED.** 14 `domain/sources/` files last committed 2026-06-08…2026-07-31 (>60 days); 13 are cited only from other archive/history docs (so eligible under root Data Hygiene clause ②), and `OPEN_THREADS_20260709.md` is cited nowhere. Not moved in a spawned session because the batch needs a per-file read of who cites each path, repointing, and packets to external citers (CLAUDE.md B5b warning). **Do it at the next self-directed closeout.**
[L126] **2026-10-28 catch-up — no new jobs data landed while the desk was dark (Oct 22–28), but I found one reading I had missed in early October.** In September both of the big purchasing-manager surveys (ISM) showed factories and service firms adding staff on balance — manufacturing 52.7, services 50.1, where 50 is the line between hiring and cutting. My pre-written rule says that when both clear 50 in the same month, the survey warning drops a notch, so it did: score **26 → 25/75** (later that evening the new payroll score v17 was added at 2, making it **27/80**). The services reading cleared the line by only 0.1, so this is a weak all-clear, not a strong one. The week's news was white-collar exit programs (AmEx, Microsoft, Skydance) — offers and eligibility, not people actually gone yet, and too small to show in national claims; October's Challenger report (11/5) is where they would register.
[L128] *Prior bottom line (10/22 claims: 194,000, nothing fired; Florida claims below a year earlier 13 of 13 weeks) → DETAIL § `status-rotated-20261028`.* **Next — Thu 10/29 claims · Fri 10/30 ECI Q3 · ~Mon 11/2 ISM Mfg · Tue 11/3 JOLTS Sep · ~Wed 11/4 ISM Svs · Thu 11/5 Challenger · Fri 11/6 NFP (LEG A draw 2).**

<a id="status-rotated-20261030"></a>
## § `status-rotated-20261030` — STATUS.md surfaces replaced at the 10/30 ECI Q3 grade (verbatim; rotated 2026-10-30 by the PROME-spawned DOCKET L764 session; no figure changed). Original STATUS line numbers (HEAD `ee6fcf81d`) in brackets.

[L2] **Last Updated:** 2026-10-29 *(PROME-spawned, DOCKET L788)* · ✅ **Claims graded: 194,000 w/e Oct 24, band B — nothing fired** (MA 196,750, −1,250 mechanical; CC 1,701,000; R13-c `196,750 / 198,000 = 0.9937` no action; score **27/80** unchanged; card → `docket/graded/GRADING_CARD_20261029_claims.md` §9, KB-LAB-228). 11/5 claims card frozen (0 defects). 2 WALTER cards dispositioned (`board_log.tsv`); COR-20261029-04 receipted NO-OP. *Prior:* 2026-10-28 catch-up (Sep ISM employment graded late, v3 2 → 1; v17 created; T-07 revived; LAB-11 voided) → DETAIL § `status-rotated-20261029`.
[L47] | ECI | Civ comp **3.4%** / private wages 3.1% [Q2] | ≥3.6% pressure real · ≤3.4% with AHE up = composition · 3.5% indeterminate | Composition branch fired 7/31. **Next 10/30** |
[L104] | 📅 Oct 30 · ~Nov 2 · **Tue Nov 3** · ~Nov 4 · Nov 5 · **Nov 6** · Nov 9 · Nov 20 · ~Dec 1 · ~Dec 3 · Dec 11 | **ECI Q3** (card frozen) · ISM Mfg Oct (R3-B leg 1) + T-07 Oct WARN month (`tools/warn_monthly.py`) · JOLTS Sep (10:00, **confirmed** at the BLS November calendar 10/15; card by 10/27) · ISM Svs Oct (R3-B leg 1) · Challenger Oct · **NFP Oct (LEG A draw 2 · LAB-18/19 draw 2 · §3g Aug 3rd estimate)** · Canada re-check #2 · FL UR Oct (T-11, state release, confirmed) · ISM Mfg + Svs Nov (**R3-B can fire; card due ~11/26**) · **CR expiry — a lapse halts BLS and weekly claims** | CATALYSTS rows carry the letters |
[L111] 0. ⏰ **ARMED FOR NEXT WAKE (re-armed 2026-10-29):** ① **Thu 11/5 claims grade** off `docket/GRADING_CARD_20261105_claims.md` (R13-c is its §5d) + build the 11/12 card the same session. *(10/29 graded: band B, nothing fired.)* ② **Cards FROZEN 10/21 (0 defects):** `docket/GRADING_CARD_20261030_ECI.md` · `_20261103_JOLTS.md` · `_20261105_Challenger.md` · `_20261106_NFP.md` — grade each off its card; on 11/3 write the LEG C result into the NFP card §2.4. ③ ✅ T-06 row repaired 10/28. ④ Self-sweep items → `reports/2026-10-21_self-sweep.md`. ⑤ C2-0: LAB-19 enters the stale sweep only if unmoved to ≥2026-11-03. ⑥ BD-37 after the 11/6 `alfred_vintages.py --write`.
[L126] **2026-10-29 — New jobless claims held at 194,000 (week to Oct 24; Labor Department release 10/29), and nothing on my dials moved.** The 4-week average slipped 1,250 to 196,750. That is pure arithmetic: a 194,000 week replaced a 199,000 one. It is also the lowest 4-week average in the St. Louis Fed's current data since October 1969. ⚠️ That is a count, not a rate: the workforce is far larger than in 1969, so it does not mean the tightest job market since 1969, and a quiet claims week is not a reason to expect the Fed to tighten. People still drawing benefits fell to 1,701,000 (week to Oct 17). The prior week was revised up 1,000 (194,000 → 195,000). One oddity: the state table shows Illinois with a 13.1% insured-unemployment rate, against 1.3% a week earlier. That is almost certainly a reporting error, since the national rate did not move. Score **27/80**, unchanged.
[L128] *Prior bottom line (10/28 catch-up: Sep ISM employment graded late, v3 2 → 1) → DETAIL § `status-rotated-20261029`.* **Next — Fri 10/30 ECI Q3 (card frozen) · ~Mon 11/2 ISM Mfg · Tue 11/3 JOLTS Sep · ~Wed 11/4 ISM Svs · Thu 11/5 claims + Challenger · Fri 11/6 NFP (LEG A draw 2).**

<a id="eci-q3-grade-20261030"></a>
## § `eci-q3-grade-20261030` — CORE TENSION addendum: ECI Q3 graded (2026-10-30, BLS USDL-26-1620)

*New row for the CORE TENSION table above (§ `core-tension`, which stays verbatim as moved 2026-09-02). Graded off the frozen card `docket/graded/GRADING_CARD_20261030_ECI.md` §8; KB-LAB-229.*

| Signal | Reading | Direction |
|--------|---------|-----------|
| **ECI Q3 (10/30)** | Civilian comp **3.4%** (Q2 3.4, Sep-2025 3.5); civilian wages 3.2 → **3.1%**; **private wages 3.1 → 3.1%**; benefits 3.8 → **3.9%**, private health **6.4%** (Q2 6.0); real private wages **−0.6%** (`3.1 − 3.7` CPI-U = −0.6 = BLS constant-dollar figure) | **E1-c, both gauges soft.** AHE fell 3.5 → 3.0 (Jun → Sep), so the composition branch's "while AHE accelerates" leg is false and it does NOT fire. Wedge `3.0 − 3.1 = −0.1` ⇒ **CLOSED from the AHE side** (ECI flat, `3.1 − 3.1 = 0.0`) ⇒ the "re-open the supply-shrink framing" consequence does NOT apply; the Q2 composition read is not refuted. Honest bound unchanged: *composition-controlled wage growth is not accelerating.* Total comp held at 3.4 by benefits (health), not wages |



---

<a id="status-rotated-20261105"></a>
## § `status-rotated-20261105` — STATUS.md surfaces replaced at the 11/5 JOLTS, claims and Challenger grades (verbatim; rotated 2026-11-05 by the WQ-618 A session)

**Last Updated:** 2026-10-30 *(PROME-spawned, DOCKET L764)* · ✅ **ECI Q3 graded at the primary (BLS USDL-26-1620, 10/30, Sep 2026 obs): civilian comp 3.4% ⇒ E1-c; private wages 3.1% (flat) ⇒ wedge `3.0 − 3.1 = −0.1` CLOSED from the AHE side; composition branch did NOT fire (AHE fell); re-open consequence does NOT apply.** No packet, no prediction, score **27/80** unchanged (card → `docket/graded/GRADING_CARD_20261030_ECI.md` §8, KB-LAB-229). 2 WALTER cards dispositioned (`board_log.tsv`). *Prior:* 2026-10-29 claims grade (194,000, band B) → DETAIL § `status-rotated-20261030`.
**Status:** 🟠 **LOW-FIRE / LOW-HIRE — the flow side turned (JOLTS NET >0 two months).** Claims 194K / MA 196,750 · CC 1,701K (v13 1, v7 2; runs 2 and 7, record-only) · JOLTS hires 5,192K / 3.3% · layoffs rate 1.0% · NFP Sep **+29K** (Jul rev −10K, Aug rev +133K) · U-3 4.2% on LFPR 61.8% · EPOP 59.2%. **Bull-side kill (freeze-thaw v2) did NOT fire 10/2** (needed ≥+177K on the revised bar); LEG A is the open leg again — next draw Nov 6.
## EXIT RULES · vintage sweep (C1) run 2026-10-30: 4/4 rails re-read — no input vintage rolled since the 10/29 DOL claims release (ECI Q3 feeds no rail); nothing re-stamped · prior sweep 2026-10-29: 4/4 rails re-read — claims vintage rolled to DOL 10/29 (Kill B + break-confirm re-stamped); Kill A + v2 legs A/B/C stand on the 10/2 CES/CPS + 9/29 JOLTS vintages (no print since) · prior sweep 2026-10-28: 4/4 rails re-read, no input vintage rolled since 10/22, nothing re-stamped
| ✅ **Thu 10/29** | Claims w/e Oct 24 **194,000** band B · MA 196,750 · CC 1,701,000 · R13-c 0.9937 no action — nothing fired | Card → `docket/graded/GRADING_CARD_20261029_claims.md` §9 · KB-LAB-228 |
| ✅ **Fri 10/30** | ECI Q3 [BLS USDL-26-1620]: civ comp **3.4%** (E1-c) · private wages **3.1%** · wedge `3.0 − 3.1 = −0.1` closed from the AHE side — nothing fired, no packet | Card → `docket/graded/GRADING_CARD_20261030_ECI.md` §8 · KB-LAB-229 |
| 🔴 **Thu 11/5 08:30** | Claims w/e Oct 31 + CC w/e Oct 24 | Card `docket/GRADING_CARD_20261105_claims.md` (frozen 10/29, 0 defects). `(X − 198,000)/4`; T-01 bound `X > 411,000`; band C ⇒ v13 1 → 3; R13-c (§5d) ⇒ v13 1 → 2 at `X ≥ 317,000` on this vintage; v13/v7 runs record-only; Trinity Health cohort `557 / 20,000 = 2.8%` — no attribution |
| 📅 ~Nov 2 · **Tue Nov 3** · ~Nov 4 · Nov 5 · **Nov 6** · Nov 9 · Nov 20 · ~Dec 1 · ~Dec 3 · Dec 11 | ISM Mfg Oct (R3-B leg 1) + T-07 Oct WARN month (`tools/warn_monthly.py`) · JOLTS Sep (10:00, **confirmed** at the BLS November calendar 10/15; card by 10/27) · ISM Svs Oct (R3-B leg 1) · Challenger Oct · **NFP Oct (LEG A draw 2 · LAB-18/19 draw 2 · §3g Aug 3rd estimate)** · Canada re-check #2 · FL UR Oct (T-11, state release, confirmed) · ISM Mfg + Svs Nov (**R3-B can fire; card due ~11/26**) · **CR expiry — a lapse halts BLS and weekly claims** | CATALYSTS rows carry the letters |
0a. 🆕 **2026-10-29:** ✅ 10/29 claims graded (band B, nothing fired); 11/5 card frozen. Still owed from 10/28: record Oct ISM Emp as R3-B leg 1 of 2 on 11/2 + 11/4; card `GRADING_CARD_20261203_ISM.md` by ~11/26. Full 10/28 line → DETAIL § `status-rotated-20261029`.
0. ⏰ **ARMED FOR NEXT WAKE (re-armed 2026-10-30):** ① **Thu 11/5 claims grade** off `docket/GRADING_CARD_20261105_claims.md` (R13-c is its §5d) + build the 11/12 card the same session. *(10/29 graded: band B, nothing fired.)* ② **Cards FROZEN 10/21 (0 defects):** `docket/GRADING_CARD_20261103_JOLTS.md` · `_20261105_Challenger.md` · `_20261106_NFP.md` — grade each off its card (ECI graded 10/30 → `docket/graded/`); on 11/3 write the LEG C result into the NFP card §2.4. ③ ✅ T-06 row repaired 10/28. ④ Self-sweep items → `reports/2026-10-21_self-sweep.md`. ⑤ C2-0: LAB-19 enters the stale sweep only if unmoved to ≥2026-11-03. ⑥ BD-37 after the 11/6 `alfred_vintages.py --write`.
13. 🅿️ **PARKED 2026-10-22, fold-by 2026-11-06 — MARCO 10/21 packet** (`inbox/processed/2026-10-21_from-MARCO_jan-2026-pop-controls-nativity-not-controlled-hispanic-asian-up.md`): BLS says nativity is not a CPS population control; Jan-2026 controls raised Hispanic LF +165K and Asian LF +938K ⇒ foreign-born level break plausibly upward (MARCO, INFERRED). Moves no band. Open: try the BLS supplemental XLSX nativity split before the Oct household print (11/6); fold into DETAIL § `cross-domain`.

**2026-10-30 — The quarterly wage gauge that holds the mix of jobs fixed (Employment Cost Index, BLS 10/30) came in soft and flat.** Total pay-and-benefit costs rose 3.4% in the year to September, the same as June; private-sector wages rose 3.1%, also unchanged. On my frozen card that is band E1-c: no wage pressure. The gap I had tracked between this gauge and the headline hourly-earnings figure (3.0% in September) has closed, but because hourly earnings fell to meet it, not because this gauge rose. So the earlier read stands (wage growth is not accelerating) and nothing is re-opened. Benefits, mostly health insurance (+6.4%), hold total costs at 3.4%; after 3.7% inflation, private wages fell 0.6%. **For rates:** this adds no labour-cost reason for a December hike, so its direction is against the hike pricing (79.5% in HEARTBEAT ch.2, 10/29 00:44Z; ORACLE's log 69.5% at 10/30 02:15Z), not for it. ⚠️ The hike case rests on inflation, which this print does not measure, so a soft ECI does not by itself lower those odds; the rate call stays BOND/HENRY/ORACLE's. Score **27/80**, unchanged.

*Prior bottom line (10/29 claims: 194,000, band B, nothing fired) → DETAIL § `status-rotated-20261030`.* **Next — ~Mon 11/2 ISM Mfg · Tue 11/3 JOLTS Sep · ~Wed 11/4 ISM Svs · Thu 11/5 claims + Challenger · Fri 11/6 NFP (LEG A draw 2).**


<a id="core-tension-20261106"></a>
## § `core-tension-20261106` — CORE TENSION rewritten 2026-11-06 (owed on LAB-19; card §3b absorption cell)

**The old tension is settled on its letters.** "Supply shrink vs demand weakness" assumed a labor force shrinking under immigration: LF fell −720K in June and −264K in July. It then rose +683K, +485K, +421K (Aug–Oct), and stands `170,683 − 170,078 = +605K` above May. LAB-19 ✅. Prime-age LF is `109,201 − 109,059 = 142K` below May (624K below at the August read), nearly closed, not closed. U-3 was 4.1% in July and 4.1% in October across `+1,589K` of LF, which is the absorption cell. Payrolls: v2 fired.

**The tension that replaces it: a hiring recovery in the headline vs thin quality underneath, on a first print.** Bull read: 3-mo avg 137K, EPOP 59.3, JOLTS NET positive 3 months. Thin read: involuntary part-time +339K, production workweek −0.1, `137 / 165 = 83.0%` from three sectors with seasonal couriers inside, CPS employed `+1,438K` vs CES `+411K` (`3.50×`). **Do not force coherence.** Discriminating tests: Oct revision on Dec 4 (LAB-24), Sep NET revision on Dec 1, involuntary part-time in Nov, hires after the seasonal window (KB-LAB-245). U-3 and AHE stay on the do-not-trust list.


<a id="status-rotated-20261106"></a>
## § `status-rotated-20261106` — STATUS.md surfaces replaced at the 11/6 NFP grade (verbatim; rotated 2026-11-06 by the WQ-626 A session)

**Last Updated:** 2026-11-05 15:5x ET *(WQ-618 A, launched by PROME; closed on Will's word 15:49 ET, so the 11/6 NFP grade needs a fresh session)* · ✅ **JOLTS Sep (BLS USDL-26-1630, graded 2 days late): Aug rev NET +96K · Sep P NET +83K ⇒ LEG C STAYS MET, v4 holds 2, §2.4 of the NFP card written. Claims w/e Oct 31 189,000, band B. Challenger Oct 43,994, AI share 2.88%, tech YTD +21.5% ⇒ v5 holds 4. Q3 productivity +3.6%, unit labor costs −0.7%: no registered line.** Nothing fired, score **27/80** unchanged. Inbox drained (2 + 11). *Prior:* 10/30 ECI grade → DETAIL § `status-rotated-20261105`.
**Status:** 🟠 **LOW-FIRE / LOW-HIRE — the flow side turned (JOLTS NET >0 three months).** Claims 189K / MA 194,750 · CC 1,718K (v13 run 3, v7 run 8, record-only) · JOLTS hires 5,402K / 3.4% · layoffs rate 1.0% · NFP Sep **+29K** (Jul rev −10K, Aug rev +133K) · U-3 4.2% on LFPR 61.8% · EPOP 59.2%. **Bull-side kill (freeze-thaw v2): LEG C MET ⇒ LEG A alone fires it on the Nov 6 draw (bar +150K on the 10/2 vintage; recompute).**
| 4 | JOLTS hire-rate freeze | **2** 🟡 | ↓1 | ✅ **Graded 11/5 (late): Aug rev NET +96K ∧ Sep P +83K ⇒ holds 2.** Hires rate 3.4% · layoffs 1.0% · quits 2.1%. → 3 on NET ≤0 in a month; → 4 on NET ≤0 ×2 AND hires rate ≤3.2%. Hires >5.5M ×2 → thawed (`5,500 − 5,402 = 98K` on Sep; Aug rev 5,271K misses too) |
| 6 | Long-term unemployed | **3** 🟠 | flat | Graded 10/2: LT share **27.1%** (1.94M) — over the >27% bar, but the restore's 2nd leg (YoY turning positive **in BLS's own text**) is absent: text says only "essentially unchanged" ⇒ holds 3. Drop to 2 needs <24% ×2 |
| 7 | UI exhaustion / CC grind | **2** 🟡 | ↓1 | ✅ Graded 10/8: CC <1,750K ×4 ⇒ 3 → 2. **11/5: CC 1,718K** (w/e Oct 24, +23K; Oct 17 rev 1,701 → 1,695K) — run 8, record-only, `32,000` inside. **Return letter: NONE — decided 10/21** (every CC candidate leads, lift 1.82–3.57, but fires 21–25% of weeks since 2022; pre-set calm-regime test failed — KB-LAB-218). → 3 only via a new pre-registered letter |
| 8 | BLS data degradation | **2** 🟡 | flat | ✅ Graded 10/2: net Jul+Aug rev `(−10 − 21) + (133 − 162) = −60K` (<0) ⇒ restore counter **RESET 1 → 0 of 2** (two consecutive ≥0 prints required). No downward band exists; none improvised |
| 10 | Healthcare | **1** ⚪ | flat | Sep **+16.7K** (12-mo avg +33K) — decelerating, no band for that. Net-negative aggregate → T-08, restore 4 |
| 12 | Public-sector employment | **1** ⚪ | flat | Federal Sep **−1K** (ex-USPS +0.7K) vs ≤−25K T-13 bar — no fire; BD-17: payroll line alone never moves it |
| 17 | Payroll momentum 🆕 | **2** 🟡 | new | **Created 10/28 (Will, BD-26).** Revised 3-mo avg `(−10 + 133 + 29)/3 = 50.7K` [10/2 vintage] ⇒ band 50–100K. ≥100K ⇒ 1 · <50K ⇒ 3. Graded 11/6 off NFP card §5a (Oct bars `X ≥ +138K` ⇒ 1, `X < −12K` ⇒ 3, re-solve on revisions). ⚠️ POST-HOC; <50K-equiv led a recession within 12 mo `12/36 = 33%` vs base 18% since 1950, false in 2025-03/06, 2026-02 |
**Total 27/80** (`27/80 = 33.75%`; denominator 75 → 80 with v17 on 10/28; 25/75 before) · 🔴 1 (v5) · 🟠 2 (v1, v6) · 🟡 4 (v4, v7, v8, v17) · ⚪ 9 (v2, v3, v10, v11, v12, v13, v14, v15, v16). v9 merged into v6.
| EPOP (trigger gauge) | **59.2%** [Sep, BLS 10/2]; 3m `59.2 − 59.0 = +0.2` · 6m `59.2 − 59.2 = 0.0` | **T-03 🟠** fell ≥0.3pp/3m · **T-04 🔴** ≥0.5pp/6m AND ≥0.3pp/3m | **Sep NOT fired (bar ≤58.7)** · next T-03 bars Oct ≤58.6 (Jul 58.9) · Nov ≤58.8 (Aug 59.1) → LAB-18 |
| U-3 (reported gauge, NO trigger since 8/7) | **4.2%** [Sep, BLS 10/2] on LFPR 61.8%, LF **+485K** to 170,262K (2nd straight LF gain) | T-03/T-04 U-3 bars RETIRED | Reported only |
| NFP (revised, L-02) | **+29K** [Sep first print, BLS 10/2]; Jul rev **−10K** (was +21K) · Aug rev **+133K** (was +162K) · net −60K; run May–Sep 63/31/−10/133/29; 3-mo avg `(−10 + 133 + 29)/3 = 50.7K` | ≥200K ×3 = Kill A · **T-06 = <100K AND (U-3 +0.2pp OR EPOP −0.3pp over 3 mo)** (TRADE.md §1) ⇒ Oct bars: U-3 ≥4.4% OR EPOP ≤58.6% (card `GRADING_CARD_20261106_NFP.md` §2.5) | Kill A 0 of 3; **T-06 NOT fired 10/2** (payroll leg met, slack legs not) |
| AHE (NO band by design) | **$37.81, +3.0% YoY** [Sep, BLS 10/2]; +0.1% MoM; workweek 34.4 (Aug AHE rev $37.76) · **REAL AHE −0.5% m/m, −0.7% y/y; real weekly −0.1% y/y** [Sep, BLS USDL-26-1575, 10/14, text-extracted; KB-LAB-207] | any published change ⇒ 1c packet CARL + HENRY | **3.1 → 3.0 packets sent 10/2.** Real AHE has no band either — CPI +3.7% y/y outran nominal +3.0%; the real-income read is CARL's |
| Healthcare NFP | **+16.7K** [Sep, Table B-1] | net-negative aggregate = T-08 | Not fired 10/2 |
| Federal payrolls | **−1K** [Sep; ex-USPS +0.7K; Table B-1] | <−25K single OR cumulative >400K = T-13 | MoM leg not fired; cumulative leg long since hit (BD-17: the payroll line alone never moves v12) |
| LAB-12 | U-3 ≥5.0% Q3–Q4 | **8%** *(scores as-made 60%)* | Q3–Q4 | Needs 0.9pp in ~4 prints; base `11/302 = 3.64%` |
| LAB-18 | T-03 fires on ≥1 print Sep–Nov | **10%** *(scores as-made 15%)* | Sep–Nov | Draw 1 (Sep 59.2) NO-FIRE ⇒ card §3f value 10%. Left: Oct ≤58.6 · Nov ≤58.8. Defeat: EPOP ≥58.9 through Nov |
| LAB-19 | LF MoM >0 in ≥2 of 3 remaining 2026 prints | **81%** *(scores as-made 60%)* | Sep–Nov | Draw 1 TRUE (Sep LF +485K) ⇒ card §3f value 81%. One more >0 of Oct/Nov resolves it ✅ — and then CORE TENSION gets rewritten |
## EXIT RULES · vintage sweep (C1) run 2026-11-05: 4/4 rails re-read — claims vintage rolled to DOL 11/5 (Kill B + break-confirm re-stamped) and JOLTS to BLS 11/3 (LEG C re-stamped); Kill A + LEG A/B stand on the 10/2 CES/CPS vintage (no print since) · prior sweep 2026-10-30: nothing re-stamped
- **Kill A:** NFP ≥+200K ×3, revised. 10/2 vintage Jul −10 / Aug +133 / Sep +29 ⇒ 0 of 3. Dormant.
- 🔴 **FREEZE-THAW v2 (bull-side kill) — FIRES on `LEG A ∧ (LEG B ∨ LEG C)`** → stand down vectors 4/6/7 and re-grade the book.
  - **LEG A:** revised NFP ≥+150K single month AND revised 3-mo avg ≥+100K ⇒ `X ≥ max(150, 300 − (prior two months, revised))`. ✅ **Graded 10/2: bar re-solved `max(150, 300 − (−10 + 133)) = +177K`; Sep +29K ⇒ NOT met, v2 did NOT fire.** Next draw = Oct print 11/6: on the 10/2 vintage `300 − (133 + 29) = 138` ⇒ bar **+150K** (recompute from the revised Aug/Sep first).
  - **LEG B:** EPOP not lower than 3 months prior — Sep 59.2 ≥ 59.0 MET 10/2 (moot without LEG A); Oct needs ≥58.9 (Jul referent).
  - **LEG C:** JOLTS NET >0 in both latest months — ✅ **MET, graded 11/5** (Aug rev +96K ∧ Sep P +83K; written into NFP card §2.4).
  - LEG C currently makes LEG A sufficient on its own for 11/6. ⚠️ Sep is preliminary and revises Tue Dec 1, after the draw, so a fire could lose its leg afterwards (card §3d row 3 caveat). Graded 10/2 → card `docket/graded/GRADING_CARD_20261002_NFP.md` §8; 9/4 grade → DETAIL § `exit-rules-graded-20260907`.
| ✅ **Mon 11/2 · Wed 11/4** | ISM Emp Oct: Mfg **52.4**, Svs **51.4** ⇒ R3-B leg 1 NOT met · T-07 Oct **22,453**, not fired | KB-LAB-234 · KB-LAB-235 |
| ✅ **Tue 11/3** (graded 11/5) | JOLTS Sep: Aug rev NET +96K · Sep P +83K · hires 3.4% · layoffs 1.0% ⇒ cell 1, LEG C MET, v4 holds 2 — nothing fired | Card → `docket/graded/GRADING_CARD_20261103_JOLTS.md` §8 · KB-LAB-230 |
| ✅ **Thu 11/5** | Claims w/e Oct 31 **189,000** band B · MA 194,750 · CC 1,718,000 · R13-c 0.9886 no action · Challenger Oct **43,994**: v2 0 of 2, T-09 0 of 2, v5 holds 4 · productivity +3.6%, ULC −0.7% (no line) — nothing fired | Cards → `docket/graded/GRADING_CARD_20261105_claims.md` §9, `_Challenger.md` §8 · KB-LAB-231, 232, 233 |
| 🔴 **Fri 11/6 08:30** | **NFP Oct + household** | Card `docket/GRADING_CARD_20261106_NFP.md` (frozen 10/21, §2.4 written 11/5). Revised Aug/Sep FIRST, re-solve `X ≥ max(150, 300 − (A' + S'))`; LEG A alone fires v2; T-03 + T-04 at EPOP ≤58.6; T-06 `X < 100K` AND (U-3 ≥4.4 OR EPOP ≤58.6); LAB-18/19 draw 2; v17 §5a; §3h |
| 📅 Nov 9 · Nov 12 · Nov 20 · Dec 1 · ~Dec 1 · Dec 3 · ~Dec 3 · Dec 4 · Dec 8 · Dec 11 | Canada re-check #2 · claims (card frozen 11/5) · FL UR Oct (T-11) · JOLTS Oct (card by ~11/24) + T-07 Nov · ISM Mfg Nov · Challenger Nov (**v5 demote live**, card by ~11/26) · ISM Svs Nov · NFP Nov (card by ~11/27) · productivity revised (no line) · **CR expiry — a lapse halts BLS and weekly claims** | CATALYSTS rows carry the letters; R3-B cannot fire on Nov ISM, 12/3 ISM card no longer owed |
0. ⏰ **ARMED FOR NEXT WAKE (re-armed 2026-11-05):** ① **Fri 11/6 NFP grade** off `docket/GRADING_CARD_20261106_NFP.md`, primary via `fetch_primary.py` on `bls.gov/news.release/empsit.nr0.htm` and `pdf/empsit.pdf` (research-bot shape tested 11/5); run `alfred_vintages.py --write` for §3h. Then build the 12/4 card by ~11/27. ② **Thu 11/12 claims** off `docket/GRADING_CARD_20261112_claims.md` (frozen 11/5), then build the 11/19 card. ③ Cards owed: JOLTS 12/1 by ~11/24 · Challenger 12/3 by ~11/26. ④ Combination watch (`grep combo: workbook/KB.tsv`, 9 themes): update at every card, sweep and grade, read whole at each NFP grade; scores nothing.
**2026-11-05 — Layoffs are still asleep, and hiring got a little better; tomorrow's payrolls can decide the bull case on one print.** New jobless claims fell to 189,000 for the week of Oct 31 (Labor Department 11/5), and the four-week average of 194,750 is the lowest since 1969 by count, though not as a share of a much larger workforce. Employers announced 43,994 job cuts in October (Challenger 11/5), the lowest October since 2023. In September, hires beat separations by 83,000, and August was revised to +96,000 from +122,000 (BLS 11/3). That keeps one leg of my bull-side kill rule in place, so **an October payroll print of about +150,000 or more on Friday would, on its own, fire the rule that stands down my freeze vectors**; the bar gets recomputed from the revised August and September first. ⚠️ September's flow figure is preliminary and revises Dec 1, after the draw, and August's layoffs figure was just revised up 127,000, so the layoffs reading of 1.0% is not settled. **Productivity rose 3.6% and unit labor costs fell 0.7% in Q3 (BLS 11/5), with hours nearly flat at +0.1%; I have no registered line on that release, so it moves nothing.** Labor's share of output, 53.0%, is the lowest since the series began in 1947. **Today's market selloff: cause not established, and I attribute nothing to labor.** Rate path stays with BOND, HENRY and ORACLE. Score **27/80**, unchanged.
*Prior bottom line (10/30 ECI) → DETAIL § `status-rotated-20261105`.* **Next — Fri 11/6 08:30 NFP Oct (no session open; PROME told) · Mon 11/9 Canada re-check · Thu 11/12 claims · Fri 11/20 FL UR · Tue 12/1 JOLTS Oct · Thu 12/3 Challenger Nov.**
✅ **LAB-03 RESOLVED ❌ 2026-10-01** (197,000 vs 251,000): as-made 65% ⇒ Brier 0.4225; book n=13, mean **0.348**; **0-for-6 at ≥60% on threshold calls** (SCOREBOARD §A). C2-0 sweep re-run 2026-10-01: zero rows trip (LAB-19 60%, registered 9/4 — under the 60-day leg). C2-0 sweep re-run 2026-09-29: zero rows trip (only LAB-19 is ≥60%, registered 9/4 — under the 60-day leg). No confidence moved. 10/2 card §3f pre-commits post-print values for LAB-18/19.

<a id="status-rotated-20261108"></a>
## § `status-rotated-20261108` — STATUS.md surfaces rotated at the 11/8 data catch-up (verbatim; READ_CAP rotate tier, 24,769 B)

✅ **LAB-19 RESOLVED TRUE 2026-11-06** (LF Sep +485K, Oct +421K, 2 of 3): as-made 60% ⇒ Brier 0.16, book n=14, mean **0.335**; latest mark 81% ⇒ 0.0361. Mechanism calls now 4-for-4 at the same confidence. CORE TENSION rewritten → DETAIL § `core-tension-20261106`.

⛔ **LAB-11 VOIDED 2026-10-28 (Will):** no resolution rule was ever written ("breaks" undefined; a falling Challenger AI share reads either way), so it is unscored, not graded; old row → DETAIL § `status-rotated-20261028`. LAB-03 ❌ 10/1 and the C2-0 sweep notes → DETAIL § `status-rotated-20261106`.

| 🔒 Mon 11/2 – Thu 11/5 | ISM Oct · T-07 Oct · JOLTS Sep (LEG C met) · claims 189,000 · Challenger 43,994 — nothing fired | rows verbatim → DETAIL § `status-rotated-20261106` |

| ✅ **Fri 11/6 08:30** | **NFP Oct +165K · U-3 4.1 · EPOP 59.3 ⇒ v2 FIRED**; v8 1 of 2, v17 → 1, LAB-19 ✅ | Card → `docket/graded/GRADING_CARD_20261106_NFP.md` §8 · KB-LAB-246 to 248 |

| ✅ **Sun 11/8** | **Canada counter-tariff re-check #2 (docketed 11/9): NO EVIDENCE** — IL to 10/30, IA to 11/3, WI to 11/5 VERIFIED-absent; MN Oct report unread; cohort `0 / 20,000`. Row pruned, no #3 docketed | `domain/sources/2026-11-08_CANADA_COUNTERTARIFF_RECHECK2.md` · KB-LAB-265 |

12. 🅿️ **PARKED 2026-10-02, fold-by 2027-01-15 — CA SB 951** (EDD technological-displacement summaries, effective 2027-01-01; registered-input decision NOT now) — full text verbatim → DETAIL § `status-rotated-20261029`.

11. 🔧 **C5 retirement checklist — run 2026-10-01, MOVES NOT EXECUTED** (14 `domain/sources/` files; needs per-file citer read + repointing) — **do it at the next self-directed closeout**; full text verbatim → DETAIL § `status-rotated-20261029`.

| 🔒 Jun 30 – Sep 24 | all graded; nothing fired in Sep | → DETAIL § `calendar-rows-collapsed-20260929` |
| 🔒 Sep 29 – Oct 21 | all graded or decided, nothing fired | pointer rows verbatim → DETAIL § `status-rotated-20261028` (which points on to `-20261008`, `-20261015`, `-20261021`) |
| 🔒 Thu 10/22 · Wed 10/28 | Claims w/e Oct 17 194,000 band B · Sep ISM employment late grade (v3 2 → 1) · 17 inbox items — nothing fired | rows verbatim → DETAIL § `status-rotated-20261029` |
| 🔒 Thu 10/29 · Fri 10/30 | Claims 194,000 band B · ECI Q3 E1-c, wedge closed from the AHE side — nothing fired | rows verbatim → DETAIL § `status-rotated-20261105` |

5. 🔧 **Owed, not urgent (re-listed 10/28):** KELYA post-mortem · build debt (`BUILD_DEBT.md`; nearest BD-32, BD-41, BD-23) · CORRECTIVE base rate (L-25/L-32) · Pepsi Knoxville WARN 112 · charter size · L-34 re-check at each self-sweep. Full text → DETAIL § `status-rotated-20261029`.

7. 🔧 **Spine gate:** keep exactly one `obs` token on each live row (claims, CC, JOLTS hires, FL UR) or the gate reports CANNOT-VERIFY. Full text → DETAIL § `status-rotated-20261029`.

---

<a id="status-rotated-20261119"></a>
## § `status-rotated-20261119` — STATUS.md surfaces replaced at the 11/19 claims grade (verbatim; rotated 2026-11-19, PROME wake prome-36)

```text
**Last Updated:** 2026-11-12 08:57 ET *(claims w/e Nov 7 graded at the DOL primary off the 11/5 card: **200,000, band B, nothing moved**; MA 195,250 unchanged; CC 1,697K; WALTER cards -012 and -005 drained, KB-LAB-267 to 269; 11/19 card frozen)* · *Prior:* 11/8 data catch-up, KB-LAB-259 to 266, nothing moved · 🔴 **FREEZE-THAW v2 FIRED on the October jobs report (BLS USDL-26-1632): payrolls +165K against a +150K bar, Aug revised +186K, Sep revised +60K, 3-mo avg 137K; EPOP 59.3 ≥ 58.9; LEG C met 11/5 ⇒ card §3d row 1. v4/v6/v7 stood down, v17 2 → 1, score 27 → 22/80.** LAB-19 ✅ (LF +421K). T-03, T-04, T-06, T-08, T-13 and Kill A did NOT fire. *Prior:* 11/5 grades → DETAIL § `status-rotated-20261106`.
```

```text
| Initial claims (MA basis) | **200K / MA 195,250** [w/e Nov 7 · obs 2026-11-07 · DOL 2026-11-12] · window 195/195/191/200 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** · R13-c MA ≥ 1.15 × 52-wk min ⇒ v13 → 2 | Band B 11/12 (MA unchanged, all arithmetic: 200,000 in, 200,000 out; w/e Oct 31 rev 189 → 191K, its MA 194,750 → 195,250). T-01 `250,000 − 195,250 = 54,750` away · T-02 `300,000 − 200,000 = 100,000` away. **Next `R` = 195,000 (w/e Oct 17) ⇒ `(X − 195,000)/4`; T-01 MA bound `X > 414,000`; a 200K repeat ⇒ MA +1,250 (mechanical).** MA 195,250 equals w/e 1969-10-11 on FRED's current IC4WSA vintage (last lower 1969-09-27, 194,750) — a level, not a rate; no band. RAW SA only |
```

```text
| Continuing claims | **1,697K** [w/e Oct 31 · obs 2026-10-31 · DOL 2026-11-12]; 4-wk MA 1,707,750; IUR 1.1%; w/e Oct 24 rev 1,718 → 1,717K | v7 drop needed <1,750K ×4 | ✅ MET 10/8; v7 at floor 1 since 11/6; **run 9 on 11/12, record-only** (`1,750,000 − 1,697,000 = 53,000` inside). A cost/duration gauge, not early warning |
```

```text
| LAB-12 | U-3 ≥5.0% Q3–Q4 | **8%** *(scores as-made 60%)* | Q3–Q4 | U-3 4.1 needs `5.0 − 4.1 = 0.9pp` in the Nov print, or Dec if the row runs to Q4 obs. Not re-marked on print day: an 8% carry is now rich, re-mark with a base rate owed next C2; base `11/302 = 3.64%` |
```

```text
| LAB-22 | ≥1 of the next 8 advance claims prints ≤185,000 | **40%** | Dec 31 | Registered 11/5, the contrarian call; `6.2%` per draw; 8 prints frozen in the row; not Kill B |
```

```text
## EXIT RULES · vintage sweep (C1) run 2026-11-12: 4/4 rails re-read; DOL vintage rolled (11/12) ⇒ Kill B + break-confirm re-stamped; no CES/CPS or JOLTS release since 11/6 ⇒ Kill A + v2 stand on the 11/6 vintage · prior sweep 2026-11-08
```

```text
| ✅ Thu 11/12 | claims w/e Nov 7 **200,000, band B**, MA 195,250 unchanged, CC 1,697K; T-01/T-02/R13-c/Kill B not met; v13 run ended at 3, v7 run 9 (record-only) | card → `docket/graded/GRADING_CARD_20261112_claims.md` §9 |
```

```text
0. ⏰ **ARMED FOR NEXT WAKE (re-armed 2026-11-12):** ① **Thu 11/19 claims** off `docket/GRADING_CARD_20261119_claims.md` (frozen 11/12); then build the next card — Thanksgiving week, verify the release day at DOL. *(11/12 claims graded, band B.)* ② Cards owed: JOLTS 12/1 by ~11/24 · Challenger 12/3 by ~11/26 · NFP 12/4 by ~11/27, which must state T-06's U-3 referent, carry LAB-18 + LAB-24 and drop the fired v2 rows. ③ Re-mark LAB-12 with a base rate. ④ A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word; nothing is written (WQ-634 A ruled 11/6). C2-0 sweep 11/6: zero rows trip. ⑤ Combination watch (`grep combo: workbook/KB.tsv`, 9 themes): update at every card, sweep and grade; scores nothing.
```

```text
3. ✅ **Catch-up 11/8 done** (Canada #2 NO EVIDENCE; WARN cohort: 9 leads confirmed, 1 probable, 4 were OLD notices re-surfaced by aggregators, Wells Fargo corrected to 87 / impact 11/28; KB-LAB-259 to 266). Residuals: Northpointe MI + Trinity Health unread (michigan.gov 403 not bypassed); MN Oct WARN report unread; Iowa WARN log now at `workforce.iowa.gov/media/3276/download?inline`. Records `domain/sources/2026-11-08_*`
```

```text
**11/8 catch-up adds nothing against that:** only 6 of 51 states have claims above a year ago (ETA 539, w/e Oct 31), all three staffing names in my re-arm rule grew in Q3, recent layoff notices are small (TX 628 since 9/30), and the Canada check found no US job losses. ⚠️ Two Michigan leads stay unread (state site blocks this box).
```

```text
*Prior bottom line (11/5) → DETAIL § `status-rotated-20261106`.* **11/12 claims add nothing against it either:** 200,000, band B, the four-week average unchanged at 195,250, continuing claims down 20,000 to 1,697,000 (DOL 11/12). Nothing moved.
```

<a id="status-rotated-20261120"></a>
## § `status-rotated-20261120` — STATUS.md surfaces replaced or rotated at the 11/20 FL UR grade (verbatim; READ_CAP rotate tier, 25,026 B; PROME wake prome-77, D:L946)

Replaced surfaces, as they stood at HEAD before this session:

```text
**Last Updated:** 2026-11-19 09:29 ET *(claims w/e Nov 14 graded at the DOL primary off the 11/12 card: **203,000, band B, nothing moved**; MA 197,750 (+2,000, mechanical); CC **1,763K** ends the <1,750K run at 9, record-only; charter trimmed to 47,450 B; inbox drained; LAB-22 → 32%, LAB-12 → 2%; 11/25 card frozen)* · *Prior:* 11/12 claims band B; 11/8 data catch-up → DETAIL § `status-rotated-20261119` · 🔴 **FREEZE-THAW v2 FIRED on the October jobs report (BLS USDL-26-1632): payrolls +165K against a +150K bar, Aug revised +186K, Sep revised +60K, 3-mo avg 137K; EPOP 59.3 ≥ 58.9; LEG C met 11/5 ⇒ card §3d row 1. v4/v6/v7 stood down, v17 2 → 1, score 27 → 22/80.** LAB-19 ✅ (LF +421K). T-03, T-04, T-06, T-08, T-13 and Kill A did NOT fire. *Prior:* 11/5 grades → DETAIL § `status-rotated-20261106`.
```

```text
| FL UR | **4.4%** [Sep · obs 2026-09-01 · FRED FLUR/BLS LAUS] · 4.5 · 4.6 · 4.7 · 4.8 — 4 declines | >5.0% or 5th rise = T-11 | `5.0 − 4.4 = 0.6pp` headroom. Landed unnoticed before 10/21 boot (spine gate caught it) |
```

```text
| LAB-23 | FL UR Oct first print below Sep in the same release | **58%** | Nov 20 | Registered 11/5. ALFRED first-print `7/11 = 63.6%` after two declines. Flat grades FALSE |
```

```text
## EXIT RULES · vintage sweep (C1) run 2026-11-19: 4/4 rails re-read; DOL vintage rolled (11/19) ⇒ Kill B + break-confirm re-stamped; no CES/CPS or JOLTS release since 11/6 ⇒ Kill A + v2 stand on the 11/6 vintage · prior sweep 2026-11-12
```

```text
| 📅 Nov 20 · **Wed Nov 25** · Dec 1 · ~Dec 1 · Dec 3 · ~Dec 3 · Dec 4 · Dec 8 · Dec 11 | FL UR Oct (T-11; LAB-23) · claims w/e Nov 21, Thanksgiving week (card frozen 11/19; day inferred) · JOLTS Oct (card by ~11/24) + T-07 Nov · ISM Mfg Nov · Challenger Nov (**v5 demote live**, card by ~11/26) · ISM Svs Nov · NFP Nov (card by ~11/27; LAB-18, LAB-24, v8 counter) · productivity revised (no line) · **CR expiry — a lapse halts BLS and weekly claims** | CATALYSTS rows carry the letters; R3-B cannot fire on Nov ISM, 12/3 ISM card no longer owed |
```

```text
0. ⏰ **ARMED FOR NEXT WAKE (re-armed 2026-11-19):** ① **Fri 11/20 FL UR** (T-11 unreachable on this print; grade LAB-23, refresh the FL UR `obs` token) · **Wed 11/25 claims** off `docket/GRADING_CARD_20261125_claims.md` (frozen 11/19; day INFERRED from ALFRED 3 of 3, DOL schedule page 403 — check Thu/Fri if nothing posts), then build the w/e Nov 28 card (Thu 12/3). ② Cards owed: JOLTS 12/1 by ~11/24 · Challenger 12/3 by ~11/26 · NFP 12/4 by ~11/27, which must state T-06's U-3 referent, carry LAB-18 + LAB-24 and drop the fired v2 rows. ③ ✅ LAB-12 re-marked 11/19. ④ A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word; nothing is written (WQ-634 A ruled 11/6). ⑤ Combination watch (`grep combo: workbook/KB.tsv`): update at every card, sweep and grade; scores nothing. ⑥ KB stale-row pass (PROME 11/16): see the 11/19 PROME packet for the count done.
```

Rotated BOTTOM LINE paragraphs (moved, not edited):

```text
**2026-11-06 — My main bearish idea, that the job market is frozen, was just stood down by the rule I wrote to test it.** Employers added 165,000 jobs in October, August was revised up to +186,000 and September to +60,000 (BLS 11/6), so the three-month average is 137,000 against a 12-month 48,000. The share of adults working rose to 59.3%, and hires have beaten separations for three months. All three legs of my kill rule are met, so I stood down the hiring-freeze, long-term-unemployment and continuing-claims vectors, and my score drops from 27 to 22 of 80; Will ruled that floor on 11/6 (WQ-634 A). **The layoffs side never changed: claims were 189,000 that week (200,000 on 11/12) and the layoffs rate 1.0%. What failed is the "nobody is hiring" half.** ⚠️ Three things could still matter: the print cleared the bar by only 15,000 and about half of first prints drop that much at the next release; people working part time involuntarily jumped 339,000 and production workers' hours fell; and September's hiring flow is preliminary until Dec 1. Long-term unemployment got worse, at 27.6%: the rule overrides that line, it does not refute it. The rule has no way to un-fire, and bringing a line back needs Will's word. The call on positions is TERRY's and Will's; the rate path stays with BOND, HENRY and ORACLE.

*11/8 catch-up paragraph → DETAIL § `status-rotated-20261119`.*

*Prior bottom line (11/5) → DETAIL § `status-rotated-20261106`.* **11/12 and 11/19 claims add nothing against it either:** new claims were 203,000 for the week to Nov 14 and the four-week average 197,750 (DOL 11/19), well inside the no-action range. People still on benefits jumped 70,000 to 1,763,000, the most since late August, but most of that is the seasonal adjustment (the raw count rose 43,000 when a fall was expected, and it is 9.7% below a year ago). That count moves no score here; it is the line to watch if it holds.
```

Rotated FED TRAP & THESIS section (moved, not edited):

```text
## FED TRAP & THESIS
> **No labor-tightness premise under the hike case** (7/31), re-read 11/6. Labor is a satisfied side-constraint on wages: ECI private wages 3.1% flat, AHE +3.1% YoY. ⚠️ **My 7/31 "a benign print is not hawkish fuel, it is nothing" did not hold in pricing:** Oct +165K vs consensus 65K moved December hike odds, Polymarket 69.5 at 08:25 ET to 77.5 at 08:35 ET, within 1bp of futures (ORACLE 11/6, KB-ORC-124 to 126; consensus secondary, WALTER -017). ORACLE could not verify the Reuters "78 from 70" sentence, and about 6 of the 14-point rebound came before the print, cause not established. A repricing is not a tightness finding. Rate path → **BOND, HENRY, ORACLE**, never LABOR. History → DETAIL § `fed-trap-history`.
```

<a id="status-rotated-20261125"></a>
## § `status-rotated-20261125` — STATUS.md surfaces replaced or rotated at the 11/25 claims grade (verbatim, original STATUS line numbers; PROME wake prome-77)

*Each line below is the text STATUS.md carried before the 11/25 edit, copied byte for byte. STATUS.md wins on every live figure.*

```text
L2: **Last Updated:** 2026-11-20 11:29 ET *(PROME wake, D:L946: **LAB-23 ✅ TRUE** — FL UR Oct **4.3** vs Sep 4.4, a significant −0.1 [BLS USDL-26-1713 Table B], LF +6,913; fifth straight decline; T-11 not fired; inbox empty)* · *Prior:* 11/19 claims w/e Nov 14 **203,000, band B**, 11/25 card frozen → DETAIL § `status-rotated-20261120` · 🔴 **FREEZE-THAW v2 FIRED on the October jobs report (BLS USDL-26-1632): payrolls +165K against a +150K bar, Aug revised +186K, Sep revised +60K, 3-mo avg 137K; EPOP 59.3 ≥ 58.9; LEG C met 11/5 ⇒ card §3d row 1. v4/v6/v7 stood down, v17 2 → 1, score 27 → 22/80.** LAB-19 ✅ (LF +421K). T-03, T-04, T-06, T-08, T-13 and Kill A did NOT fire. *Prior:* 11/5 grades → DETAIL § `status-rotated-20261106`.
L3: **Status:** 🟡 **FREEZE THESIS STOOD DOWN ON ITS LETTER (v2 fired 11/6): low-fire holds, low-hire is the half that failed.** Claims 203K / MA 197,750 · CC 1,763K (record-only; run ended 11/19) · JOLTS hires 5,402K / 3.4% · layoffs rate 1.0% · NFP Oct **+165K** first print (Aug rev +186K, Sep rev +60K, 3-mo avg 137K) · U-3 4.1% on LFPR 61.9% · EPOP 59.3%. ⚠️ First print cleared by 15K; involuntary part-time +339K; Sep JOLTS preliminary (card §8.3).
L16: | 1 | WARN pipeline | **3** 🟠 | ↓5 | ✅ **T-07 REVIVED 10/28 (Will) on LayoffAlert monthly [2ND]:** Oct '26 **22,453** affected, Sep rev 25,390 (bar >50K; peak Apr '26 49,538). Newest cohort: **Oracle Sep round — CA 441 `[CONF EDD]` + WA 359 `[CONF WA ESD 11/8]`, effective 11/13** (claims w/e Nov 14; `800 / 197,000 = 0.4%` of a week — state-level only, L-08). Drop to 2 if claims MA stays <225K (framework lag failed on the cohort) |
L22: | 7 | UI exhaustion / CC grind | **1** ⚪ | ↓1 | 🛑 **STOOD DOWN 11/6 (was 2).** CC **1,763K** (w/e Nov 7, +70K SA; NSA +43K where factors expected −18.6K, NSA `−9.7%` YoY) ends the <1,750K run at 9, `13,000` above the line, record-only (11/19). Return letter: NONE, decided 10/21 (KB-LAB-218) |
L27: | 13 | Claims / shadow gap | **1** ⚪ | ↓1 | ✅ Graded 10/8: <200K ×4 ⇒ 2 → 1. **11/19: 203,000, band B** — `<200,000` run 0, record-only. **Return letter R13-c (adopted 10/21):** published 4-wk MA ≥ `1.15 ×` its prior-52-week min ⇒ 1 → 2 — **graded 11/19: `197,750 / 195,250 = 1.0128`, no action**; next min 195,250 ⇒ ~224,538, `X ≥ 303,000` (11/25 card §5d; lift `0.350/0.196 = 1.78`, but 0 of 2 since 2022). 230–250K single ⇒ → 3 (band C; higher assignment governs). >250K sustained → T-01 |
L41: | Initial claims (MA basis) | **203K / MA 197,750** [w/e Nov 14 · obs 2026-11-14 · DOL 2026-11-19] · window 195/191/202/203 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** · R13-c MA ≥ 1.15 × 52-wk min ⇒ v13 → 2 | Band B 11/19 (w/e Nov 7 rev 200 → 202K, its MA 195,250 → 195,750; ΔMA `(203,000 − 195,000)/4 = +2,000` = DOL, mechanical). T-01 `250,000 − 197,750 = 52,250` away · T-02 `300,000 − 203,000 = 97,000` away. **Next (Wed 11/25, Thanksgiving week, inferred) `R` = 195,000 (w/e Oct 24) ⇒ `(X − 195,000)/4`; T-01 MA bound `X > 404,000`; a 203K repeat ⇒ MA +2,000 (mechanical).** RAW SA only |
L42: | Initial claims (bull) | `203,000 − 185,000 = 18,000` above | ≤185K ×5 = Kill B | 0 of 5 · LAB-22 draws 1–2 of 8 (w/e Nov 7 202,000 rev · Nov 14 203,000): no |
L43: | Continuing claims | **1,763K** [w/e Nov 7 · obs 2026-11-07 · DOL 2026-11-19]; 4-wk MA 1,717,000; IUR 1.1%; w/e Oct 31 rev 1,697 → 1,693K | v7 drop needed <1,750K ×4 | ✅ MET 10/8; v7 at floor 1 since 11/6; **run ENDED at 9 on 11/19, record-only** (`1,763,000 − 1,750,000 = 13,000` above; highest since w/e Aug 29 1,765K [FRED CCSA]). Mostly seasonal-factor gap: NSA +42,996 vs expected −18,620; NSA 1,542,726 vs 1,708,938 a year earlier. A cost/duration gauge, not early warning |
L53: | WARN monthly (T-07) | **22,453** affected [Oct '26, effective-date basis, 46 states; LayoffAlert chart data, page updated 2026-11-02] `[2ND]`; Sep rev 25,390 | completed month >50K affected = **T-07** → CARL, REGINALD (graded the following month) | Not fired · `50,000 − 22,453 = 27,547` below · peak Apr '26 49,538 · revived 10/28 (Will; KB-LAB-226) |
L77: | LAB-22 | ≥1 of the next 8 advance claims prints ≤185,000 | **32%** [11/19] *(as-made 40%)* | Dec 31 | Draws 1–2 missed (200,000; 203,000). Mechanical re-mark on the row's `6.2%` per draw: `1 − 0.938^6 = 31.9%`; ORACLE priced ~6–7 per draw (11/18). Not Kill B |
L84: ## EXIT RULES · vintage sweep (C1) run 2026-11-20: 4/4 rails re-read; the 11/20 state release feeds no rail (no national CES/CPS, JOLTS or DOL vintage since 11/19) ⇒ all four stand as stamped 11/19 · prior sweeps 11/19, 11/12
L87: - **Kill B:** claims ≤185K ×5 clean sessions. 0 of 5 (11/19: 203,000, `18,000` above).
L91: - **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%. 11/19: MA 197,750, `52,250` below; LT share 27.6% [Oct], `2.4pp` under 30%.
L102: | ✅ Thu 11/12 · Thu 11/19 | 11/12: claims 200,000 band B (row verbatim → DETAIL § `status-rotated-20261119`) · **11/19: claims w/e Nov 14 203,000, band B, MA 197,750 (+2,000 mechanical), CC 1,763K ends the <1,750K run at 9 (record-only); T-01/T-02/R13-c/Kill B not met; LAB-22 draw 2 no** | cards → `docket/graded/GRADING_CARD_20261112_claims.md` §9 · `docket/graded/GRADING_CARD_20261119_claims.md` §9 |
L104: | 📅 **Wed Nov 25** · Dec 1 · ~Dec 1 · Dec 3 · ~Dec 3 · Dec 4 · Dec 8 · Dec 11 · Dec 18 | claims w/e Nov 21, Thanksgiving week (card frozen 11/19; day inferred) · JOLTS Oct (card by ~11/24) + T-07 Nov · ISM Mfg Nov · Challenger Nov (**v5 demote live**, card by ~11/26) · ISM Svs Nov · NFP Nov (card by ~11/27; LAB-18, LAB-24, v8 counter) · productivity revised (no line) · **CR expiry — a lapse halts BLS and weekly claims** · FL UR Nov (T-11) | CATALYSTS rows carry the letters; R3-B cannot fire on Nov ISM, 12/3 ISM card no longer owed |
L110: 0. ⏰ **ARMED FOR NEXT WAKE (re-armed 2026-11-19):** ① ✅ 11/20 FL UR graded (LAB-23 TRUE). WALTER FLASH SIG-W-20261120-001 (VIX ~30) info-only, moved to `processed/`. **Wed 11/25 claims** off `docket/GRADING_CARD_20261125_claims.md` (frozen 11/19; day INFERRED from ALFRED 3 of 3, DOL schedule page 403 — check Thu/Fri if nothing posts), then build the w/e Nov 28 card (Thu 12/3). ② Cards owed: JOLTS 12/1 by ~11/24 · Challenger 12/3 by ~11/26 · NFP 12/4 by ~11/27, which must state T-06's U-3 referent, carry LAB-18 + LAB-24 and drop the fired v2 rows. ③ ✅ LAB-12 re-marked 11/19. ④ A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word; nothing is written (WQ-634 A ruled 11/6). ⑤ Combination watch (`grep combo: workbook/KB.tsv`): update at every card, sweep and grade; scores nothing. ⑥ KB stale-row pass (PROME 11/16): see the 11/19 PROME packet for the count done.
L118: **National picture unchanged since 11/6:** my hiring-freeze idea stands down on its own kill rule (October payrolls +165K, three-month average 137K, BLS 11/6) and layoffs stay low (claims 203,000, four-week average 197,750, DOL 11/19). *Full 11/6 and 11/12–11/19 bottom lines → DETAIL § `status-rotated-20261120`.*
L120: **2026-11-20 — Florida's unemployment rate fell again, to 4.3% in October from 4.4% (BLS, today), its fifth straight monthly drop and one BLS calls statistically significant;** my LAB-23 call (58%) resolves TRUE. It fell for the right reason: 11,420 fewer unemployed while the labor force grew 6,913, so people were not leaving the count. Florida payrolls were flat for the month (+8,000, not significant) and up 100,200 on the year (+1.0%), with financial activities the one large sector down (−10,600 on the year). ⚠️ October is preliminary and state rates are modeled; Florida (4.3%) is still not significantly different from the nation (4.1%). Florida's labor market adds no strain to the household-stress story CORAL tracks.
```

<a id="status-rotated-20261126"></a>
## § `status-rotated-20261126` — STATUS.md surfaces rotated at the 11/26 file sweep (verbatim, original STATUS line numbers; READ_CAP rotate tier: STATUS was 24,997 B)

```text
L2 (tail after the 11/26 stamp): *Prior 2026-11-25 09:14 ET (PROME wake prome-77, D:L1221: **claims w/e Nov 21 189,000, band B** — MA 196,000 (−1,500, mechanical), CC 1,697,000 (w/e Nov 7 revised to 1,792,000); T-01, T-02, R13-c, Kill B not met; LAB-22 draw 3 no, 32% → 27% mechanical; `fetch_primary.py` edited under WQ-723 A and `warn_texas.py` switched under WQ-735; inbox drained, 9 items + 2 late WALTER cards; JOLTS 12/1 card frozen)* · *Prior:* 11/20 FL UR 4.3, LAB-23 ✅ TRUE → DETAIL § `status-rotated-20261125` · 🔴 **FREEZE-THAW v2 FIRED on the October jobs report (BLS USDL-26-1632): payrolls +165K against a +150K bar, Aug revised +186K, Sep revised +60K, 3-mo avg 137K; EPOP 59.3 ≥ 58.9; LEG C met 11/5 ⇒ card §3d row 1. v4/v6/v7 stood down, v17 2 → 1, score 27 → 22/80.** LAB-19 ✅ (LF +421K). T-03, T-04, T-06, T-08, T-13 and Kill A did NOT fire. *Prior:* 11/5 grades → DETAIL § `status-rotated-20261106`.
L100: | 🔒 Jun 30 – Oct 30 | all graded or decided; nothing fired except as recorded there | four pointer rows verbatim → DETAIL § `status-rotated-20261108` (each points on) |
L101: | 🔒 Mon 11/2 – Sun 11/8 | ISM Oct · T-07 Oct · JOLTS Sep (LEG C met) · claims 189,000 · Challenger 43,994 · **NFP Oct +165K ⇒ v2 FIRED** · Canada re-check #2 NO EVIDENCE (11/8) | rows verbatim → DETAIL § `status-rotated-20261108` (which carries the 11/2–11/5 pointer to `-20261106`) |
L102: | ✅ Thu 11/19 · Wed 11/25 | 11/19: claims 203,000 band B (row verbatim → DETAIL § `status-rotated-20261125`) · **11/25 (Wednesday, as inferred): claims w/e Nov 21 189,000, band B, MA 196,000 (−1,500 mechanical), CC 1,697K (run restarts at 1, record-only); T-01/T-02/R13-c/Kill B not met; LAB-22 draw 3 no** | cards → `docket/graded/GRADING_CARD_20261119_claims.md` §9 · `docket/graded/GRADING_CARD_20261125_claims.md` §9 |
L103: | ✅ Fri 11/20 | **FL UR Oct 4.3** (Sep 4.4, significant −0.1; USDL-26-1713): **LAB-23 TRUE**, T-11 not fired | KB-LAB-273 |
L112: 1. ✅ **HOMER answered 11/26: YES, record-only** — residential construction jobs read at each NFP grade under `combo:housing-construction` (KB-LAB-279; Oct −16.4K, 12-mo −40.2K, verified at FRED); no band, no vector. 4 KB rows past Stale_By since 11/19: 219, 267, 270 → STALE (superseded); 199 re-dated to the 12/1 T-07 read (v1 still names it). 11/26 boot also: COR-20261125-15 receipted NO-OP; WALTER 014/015/020/034/044 logged; Kroger and FreightWaves titles started `combo:corporate-cuts` (KB-LAB-278).
L113: 2. ✅ Catch-up 11/8 done; residuals (Northpointe MI, Trinity Health, MN Oct WARN unread) verbatim → DETAIL § `status-rotated-20261119`.
```

<a id="status-rotated-20261129"></a>
## § `status-rotated-20261129` — STATUS.md BOTTOM LINE paragraph rotated at the 11/29 catch-up closeout (verbatim, original STATUS line number; READ_CAP rotate tier: the 11/29 append would have crossed 24,412 B)

L118: **2026-11-25 — Weekly jobless claims fell to 189,000 in the week to November 21 (DOL, released a day early for Thanksgiving), the four-week average to 196,000;** no rule of mine moves and the score stays 22/80. The fall rode the holiday seasonal factors (raw claims rose 15,894 where the factors expected 30,549) and I attribute it to nothing; raw claims ran 13% below the same week of 2025. Continuing claims dropped to 1,697,000 after the prior week was revised up to 1,792,000. My contrarian call that one of eight prints reaches 185,000 or less (LAB-22) missed again, now 4,000 away, and drops mechanically to 27%. *11/20 Florida bottom line verbatim → DETAIL § `status-rotated-20261125`.*
L2 (header, replaced 11/29): **Last Updated:** 2026-11-26 16:19 ET *(Will's window, closeout: Challenger 12/3 and NFP 12/4 cards frozen, HOMER answered, file sweep fixes applied, Will's three rulings executed (KELYA post-mortem, BD-23 dropped, BUILD_DEBT split); no new data, no score move)* · *Prior headers (11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261126`.*

<a id="status-rotated-20261129b"></a>
## § `status-rotated-20261129b` — STATUS.md header rotated at the 11/29 fix-now session (verbatim, original STATUS line number)

L2 (header, replaced 11/29 fix-now): **Last Updated:** 2026-11-29 01:31 ET *(PROME-spawned catch-up on Will's word 11/29 01:07 ET: inbox 8 → 0, four corrections receipted NO-OP; no labor release since DOL 11/25, WARN page unchanged; two combination rows (KB-LAB-281, -282) and BD-43 logged; no grade, no score move)* · *Prior headers (11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261129`, § `status-rotated-20261126`.*

Rotated in the same session (READ_CAP rotate tier), verbatim, original STATUS line numbers:

L111: 3. ✅ C5 retirement scan run 11/26: 20 `domain/` files over 60 days; `OPEN_ITEMS_2026-09-03.md` → `archive/`; the `domain/sources` dated snapshots stay (their home per the FILES table; cited by verbatim cold records). 🅿️ CA SB 951 PARKED, fold-by 2027-01-15 → DETAIL § `status-rotated-20261108`.
L112: 4. ✅ **File sweep 11/26 (Will "go"):** report `reports/2026-11-26_file-sweep.md`; mechanical fixes applied across NEXUS_BRIEF, TRADE (history → `domain/sources/TRADE_archive_20261126.md`), CLAUDE (T-04 row, Brier pointer, Q3 wage sentence, boot time), SCOREBOARD, LESSONS, BUILD_DEBT (BD-41 fixed, BD-42 added), CATALYSTS (Jan rows), tests (all 5 pass). Ruled 11/26 (item 1): KELYA post-mortem · BD-23 · BUILD_DEBT split. Still open, with no WILL_QUEUE row found 11/29: LAB-04 status token (B18) · optional K55/K58/K59 (L6) — returned to PROME 11/29 as NEEDS WILL.
L120: **2026-11-26 — No new data on Thanksgiving; the day went to preparation and housekeeping.** Next week's Challenger and jobs-report grading cards are frozen. A sweep of my working files fixed stale text without changing any number or rule. The KELYA post-mortem finds the losing put's industry premise was visible as wrong on the day it was registered: official temp-help jobs were down 2.3% a year against my 6% bet. Score 22/80, unchanged.

Rotated in the same session, second pass (READ_CAP rotate tier), verbatim, original STATUS line numbers:

L80: ✅ **LAB-23 resolved TRUE 11/20** (FL Oct 4.3 < Sep 4.4, USDL-26-1713; as-made 58%, Brier `0.42² = 0.1764`; book n=15, mean Brier `4.8614 / 15 = 0.324`) · ✅ LAB-19 resolved TRUE 11/6 (book n=14, 0.335) · ⛔ LAB-11 voided 10/28 (Will) — both notes verbatim → DETAIL § `status-rotated-20261108`.
L108: 0. ⏰ **ARMED FOR NEXT WAKE (re-armed 2026-11-25; re-checked 2026-11-29 catch-up: all four cards present, nothing owed, nothing graded):** ① ✅ 11/25 claims graded (band B). **Thu 12/3 claims** off `docket/GRADING_CARD_20261203_claims.md` (frozen 11/25), then build the w/e Dec 5 card (Thu 12/10). ② **Tue 12/1 JOLTS** off `docket/GRADING_CARD_20261201_JOLTS.md` (frozen 11/25, one day late; date verified at BLS; LAB-21 resolves; LEG C and v4 record-only). ✅ **Cards frozen 11/26 (D:L1273):** `docket/GRADING_CARD_20261203_Challenger.md` (v2, T-09, v5 demote, LAB-20) · `docket/GRADING_CARD_20261204_NFP.md` (T-06 referent = Aug: U-3 ≥4.3 or EPOP ≤58.8; LAB-18, LAB-24, LAB-12, v8 leg 2, v17; v2 rows dropped). Both `card_partition_check.py` 0 defects + hand proof. ③ A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word; nothing is written (WQ-634 A ruled 11/6). ④ Combination watch (`grep combo: workbook/KB.tsv`): update at every card, sweep and grade; scores nothing. ⑤ Client string: every LABOR fetch sends `research-bot/1.0` only (WQ-723 A, WQ-735); a refusal is final — mark the reading unavailable, name it to PROME, never switch back. ⑥ **T-07 November** grades at the first boot on or after 12/1 (November completes 11/30) via `tools/warn_monthly.py`; LayoffAlert page still dated 11/23 on 11/29. ⑦ **Funding lapse risk 12/11:** date read at the statute 11/29 (P.L. 119-103 Div. A §106(3): funds end Dec 11, 2026 unless full-year funding comes first) and the consequence at DOL's lapse plan (1/30/2026: BLS releases nothing scheduled during a lapse and stops survey collection; UI benefits still paid) plus the 2025 precedent (ETA TEN 02-25 Q42: no weekly claims report) — KB-LAB-283. No-deal reporting is still secondary (KB-LAB-282); whether any FY27 act passed since 9/2 is NOT verified. Re-read at the 12/10 claims grade; a lapse re-dates every BLS row per the 12/11 CATALYSTS row. ⑧ **BD-43:** `predictions_due.py` misreads LAB-22's due date as 2027-11-07; read it from this file (Dec 31).
L109: 1. ✅ **Will 11/26 15:40 ET, verbatim *"Lets go with your recommendations for the three open items you flagged"*:** KELYA post-mortem written (`domain/sources/2026-11-26_KELYA_POSTMORTEM.md`, KB-LAB-280; TERRY packeted) · BD-23 Federal Register poll DROPPED · BUILD_DEBT split, live rows only, closed → `BUILD_DEBT_CLOSED.md`. 🔧 Owed, not urgent: BD-32 · CORRECTIVE column (BD-42) · L-34 re-check. (Pepsi Knoxville WARN 112 booked to `docket/WARN_COHORT.tsv` 11/29 as a `[2ND]` LEAD-UNVERIFIED row; the TN primary refused 10/21 and is not retried.) 🔧 Spine gate: one `obs` token per live row. Both verbatim → DETAIL § `status-rotated-20261108`.

<a id="status-rotated-20261129c"></a>
## § `status-rotated-20261129c` — STATUS.md lines rotated at the 11/29 Sunday-night session (verbatim from commit HEAD 46258daf24 vintage, original STATUS line number)

L2: **Last Updated:** 2026-11-29 13:36 ET *(PROME fix-now session on Will's word 11/29 13:29 ET: reader list worked, 4 rows; five stale WARN_COHORT statuses closed as pre-committed and the Pepsi lead booked; the 12/11 funding expiry read at the statute and DOL's lapse plan (KB-LAB-283); vector 1's drop letter found to have no window and returned to Will, not graded; no score move)* · *Prior headers (11/29 01:31; 11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261129b`, § `status-rotated-20261129`, § `status-rotated-20261126`.*
L16: | 1 | WARN pipeline | **3** 🟠 | ↓5 | ✅ **T-07 REVIVED 10/28 (Will) on LayoffAlert monthly [2ND]:** Oct '26 **22,910** affected (page updated 11/23; was 22,453), Sep rev 27,092 (bar >50K; peak Apr '26 49,538). Newest cohort: **Oracle Sep round — CA 441 `[CONF EDD]` + WA 359 `[CONF WA ESD 11/8]`, effective 11/13** (claims w/e Nov 14; `800 / 197,000 = 0.4%` of a week — state-level only, L-08). Drop to 2 if claims MA stays <225K (framework lag failed on the cohort). ⚠️ **Not graded 11/29: this letter names no window** (its 7/2 original read *"4-wk MA <225K through Aug 6"*; the 9/29 read-cap trim dropped the window), and the cohort is `800 / 197,000 = 0.4%` of a week, below L-08's ~10% floor. Returned to Will via PROME as NEEDS WILL (`PROME/inbox/2026-11-29_from-LABOR_fix-now.md`); held at 3, not moved |
L108: 0. ⏰ **ARMED FOR NEXT WAKE (re-armed 2026-11-25; re-checked 2026-11-29 catch-up: all four cards present, nothing owed, nothing graded):** ① **Thu 12/3 claims** off `docket/GRADING_CARD_20261203_claims.md` (frozen 11/25), then build the w/e Dec 5 card (Thu 12/10). ② **Tue 12/1 JOLTS** off `docket/GRADING_CARD_20261201_JOLTS.md` (frozen 11/25, one day late; date verified at BLS; LAB-21 resolves; LEG C and v4 record-only). Challenger 12/3 and NFP 12/4 cards frozen 11/26 (`docket/GRADING_CARD_20261203_Challenger.md`, `docket/GRADING_CARD_20261204_NFP.md`; 0 defects + hand proof, detail → DETAIL § `status-rotated-20261129b`). ③ A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word; nothing is written (WQ-634 A ruled 11/6). ④ Combination watch (`grep combo: workbook/KB.tsv`): update at every card, sweep and grade; scores nothing. ⑤ Client string: every LABOR fetch sends `research-bot/1.0` only (WQ-723 A, WQ-735); a refusal is final — mark the reading unavailable, name it to PROME, never switch back. ⑥ **T-07 November** grades at the first boot on or after 12/1 (November completes 11/30) via `tools/warn_monthly.py`; LayoffAlert page still dated 11/23 on 11/29. ⑦ **Funding lapse risk 12/11:** date read at the statute 11/29 (P.L. 119-103 Div. A §106(3): funds end Dec 11, 2026 unless full-year funding comes first) and the consequence at DOL's lapse plan (1/30/2026: BLS releases nothing scheduled during a lapse and stops survey collection; UI benefits still paid) plus the 2025 precedent (ETA TEN 02-25 Q42: no weekly claims report) — KB-LAB-283. No-deal reporting is still secondary (KB-LAB-282); whether any FY27 act passed since 9/2 is NOT verified. Re-read at the 12/10 claims grade; a lapse re-dates every BLS row per the 12/11 CATALYSTS row. ⑧ **BD-43:** `predictions_due.py` misreads LAB-22's due date as 2027-11-07; read it from this file (Dec 31).
L109: 1. ✅ Will's three 11/26 rulings executed (verbatim → DETAIL § `status-rotated-20261129b`). 🔧 Owed, not urgent: BD-32 · CORRECTIVE column (BD-42) · L-34 re-check · spine gate: one `obs` token per live row. Pepsi Knoxville WARN 112 booked to `docket/WARN_COHORT.tsv` 11/29 as a `[2ND]` lead (TN primary refused 10/21, not retried).
L111: 3. ✅ C5 retirement scan 11/26 and file sweep 11/26 (CA SB 951 PARKED, fold-by 2027-01-15) → verbatim DETAIL § `status-rotated-20261129b`. Still open, no WILL_QUEUE row found 11/29: LAB-04 status token (B18) · optional K55/K58/K59 (L6) — returned to PROME 11/29 as NEEDS WILL.
L121: **2026-11-29 — Nothing new from the labor agencies since the 11/25 claims report: no labor release was scheduled over the Thanksgiving weekend.** The eight news cards in my inbox move no rule. The job-cut headlines (SAP weighing at least 10,000 cuts, which SAP says is undecided and which may be its 2024 figure recirculating; an Oklahoma gypsum plant closing; Norse Atlantic grounding its flights) are logged as leads, not facts. The thing to watch this week is outside the data: federal funding runs out Fri 12/11 with no deal reported, and a lapse would stop the weekly claims report and BLS releases. Score 22/80, unchanged. *Update 13:36 ET:* the 12/11 date is now read in the law itself, and the Labor Department's own lapse plan says BLS would publish nothing during a lapse (unemployment benefits keep paying); this week's and next week's reports all come before the deadline.
KT-CC (KEY THRESHOLDS, Continuing claims row, State cell, moved verbatim 2026-11-29 22:58 ET): Seasonal-factor swing both ways: 11/19 NSA +42,996 vs factors −18,620; 11/25 NSA −5,578 vs factors +82,453; NSA 1,562,814 vs 1,781,543 a year earlier.

<a id="status-rotated-20261201"></a>
## § `status-rotated-20261201` — STATUS.md lines replaced or rotated at the 12/1 JOLTS session (verbatim from commit 63de96dffc vintage, original STATUS line number)

L2: **Last Updated:** 2026-11-29 22:56 ET *(PROME Sunday-night drain on Will's word 11/29 22:37 ET: inbox 1 + WALTER 1 → 0; WQ-764 A encoded on the v1 letter (score stays 3); COR-20261129-01 NO-OP; T-07 November not yet gradable; no print since DOL 11/25, no grade, no score move)* · *Prior headers (11/29 13:36; 11/29 01:31; 11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261129c`, § `status-rotated-20261129b`, § `status-rotated-20261129`, § `status-rotated-20261126`.*
L3: **Status:** 🟡 **FREEZE THESIS STOOD DOWN ON ITS LETTER (v2 fired 11/6): low-fire holds, low-hire is the half that failed.** Claims 189K / MA 196,000 · CC 1,697K (w/e Nov 14; record-only run restarts at 1) · JOLTS hires 5,402K / 3.4% · layoffs rate 1.0% · NFP Oct **+165K** first print (Aug rev +186K, Sep rev +60K, 3-mo avg 137K) · U-3 4.1% on LFPR 61.9% · EPOP 59.3%. ⚠️ First print cleared by 15K; involuntary part-time +339K; Sep JOLTS preliminary (card §8.3).
L16: | 1 | WARN pipeline | **3** 🟠 | ↓5 | ✅ **T-07 REVIVED 10/28 (Will) on LayoffAlert monthly [2ND]:** Oct '26 **22,910** affected (page updated 11/23; was 22,453), Sep rev 27,092 (bar >50K; peak Apr '26 49,538). Newest cohort: **Oracle Sep round — CA 441 `[CONF EDD]` + WA 359 `[CONF WA ESD 11/8]`, effective 11/13** (claims w/e Nov 14; `800 / 197,000 = 0.4%` of a week — state-level only, L-08). Drop to 2 if, for a WARN cohort ≥20,000 separations effective in one claims week (L-08 floor), the initial-claims 4-week MA stays <225K through the sixth week after that week (the framework's r=0.78 lag). A smaller cohort is a state-level read only and does not grade this letter. ✅ **Letter RULED by Will 2026-11-29 15:23 ET, WQ-764 A** (verbatim *"okay go with both your recs"*; record `PROME/proposals/2026-11-29_wq763-764-RULED.md`), encoded 11/29 22:56 ET: reading (b) of LABOR's 11/29 draft, replacing the windowless letter; the 7/2 wording is not graded late. Dormant: no qualifying cohort since July (Oracle `800 / 197,000 = 0.4%` of a week). Score stays 3 |
L18: | 3 | ISM/survey employment | **1** ⚪ | ↓1 | ✅ **Graded LATE 10/28 (Sep prints, early Oct): Mfg Emp 52.7 ∧ Svs Emp 50.1 — both >50 same month ⇒ 2 → 1** (9/3 card letter; KB-LAB-223). Svs margin 0.1pt. **Return letter R3-B ADOPTED 10/28 (Will):** both Emp indexes <50 in two consecutive months ⇒ 1 → 2. ⚠️ POST-HOC, weak: 3 episodes 2021–26, 2 hit; lift ~1.4 inside 2024–25 (`domain/sources/2026-10-28_V3_RETURN_LETTER_BASE_RATES.md`). **Oct Mfg 52.4 ∧ Svs 51.4 [ISM 11/2, 11/4]: leg 1 NOT met, 0 of 2;** earliest fire = Dec prints, early January (Nov can only start the count) |
L19: | 4 | JOLTS hire-rate freeze | **1** ⚪ | ↓1 | 🛑 **STOOD DOWN 11/6 (v2 fired; was 2).** Last read: Aug rev NET +96K ∧ Sep P +83K, hires rate 3.4%, layoffs 1.0%, quits 2.1%. Own letters print as record only (NET ≤0 in a month; NET ≤0 ×2 AND hires rate ≤3.2%; hires >5.5M ×2 = thawed, `5,500 − 5,402 = 98K`). No re-arm letter exists; re-arming needs Will |
L49: | JOLTS hires (gross — never without NET) | **5,402K / 3.4%** [Sep P · obs 2026-09-01 · BLS 2026-11-03]; Aug rev 5,271K | <5.0M ×2 = T-10 | `402K` away on Sep, `271K` on Aug |
L50: | **JOLTS NET** | **+83K** [Sep P] · Aug rev **+96K** (was +122K) · Jul +18K · Jun −5K | >0 both recent months = **v2 LEG C** | ✅ **MET, graded 11/5** (`5,271 − 5,175`, `5,402 − 5,319`; pair rolled to Aug rev ∧ Sep P). ⚠️ Sep preliminary, revises Dec 1, after the 11/6 draw |
L51: | JOLTS openings (LEVEL — no band) | **7,523K / 4.5%** [Sep P], **+333K** (Aug rev 7,190K, +111K); 3-mo `7,523 / 7,182 − 1 = +4.75%` | **NO BAND — decided 10/21** (REGINALD 9/29 (b) answered, `0122dd67b`) | Since 2001 a 3-mo fall ≤ −5% led two negative NET months `4/17 = 23.5%` vs base `74/272 = 27.2%` (lift 0.86) (KB-LAB-218). Reported beside NET only |
L52: | JOLTS layoffs rate | **1.0%** (1,641K) [Sep P]; Aug rev 1.1% (1,768K, +127K) | **≥1.2% ⇒ CARL + REGINALD same-day** 🔴 | `0.2pp` away. ⚠️ Sep 1,641K is Aug's first print to the unit, and Aug then revised +127K; the same move gives 1.1%, still under |
L53: | WARN monthly (T-07) | **22,910** affected [Oct '26, effective-date basis, 45 jurisdictions; LayoffAlert chart data, page updated 2026-11-23, read 11/25 via the honest name; re-read 11/29, unchanged] `[2ND]`; Sep rev 27,092; was 22,453 on the 11/2 page | completed month >50K affected = **T-07** → CARL, REGINALD (graded the following month) | Not fired · `50,000 − 22,910 = 27,090` below · peak Apr '26 49,538 · revived 10/28 (Will; KB-LAB-226) |
L76: | LAB-21 | Sep JOLTS layoffs level revises up at the Dec 1 release (>1,641K) | **68%** | Dec 1 | Registered 11/5. ALFRED first → second `30/44 = 68.2%` up. NO-VERDICT within 5K |
L80: ✅ LAB-23 resolved TRUE 11/20 (book n=15, mean Brier `4.8614 / 15 = 0.324`) · ✅ LAB-19 TRUE 11/6 · ⛔ LAB-11 voided 10/28 (Will) — notes verbatim → DETAIL § `status-rotated-20261129b`, § `status-rotated-20261108`.
L84: ## EXIT RULES · vintage sweep (C1) run 2026-11-29 22:57 ET: 4/4 rails re-read; no release since DOL 11/25 (spine gate FRESH 11/29 22:55 ET) ⇒ every rail stands on its 11/25 (DOL) or 11/6 (CES/CPS, JOLTS) vintage, nothing re-stamped · prior sweeps 11/29 01:31, 11/26, 11/25
L89:   - **LEG A ✅** bar `max(150, 300 − (186 + 60)) = +150K`; Oct +165K; avg `411/3 = 137.0K ≥ 100K`. **LEG B ✅** EPOP 59.3 ≥ 58.9 (Jul). **LEG C ✅** Aug rev NET +96K ∧ Sep P +83K (11/5).
L90:   - ⚠️ Sep JOLTS is preliminary and revises Tue Dec 1; with LEG B met a lost LEG C still fires (row 2). +165K is a first print, `15K` over the bar (LAB-24, 50%). **No un-fire and no re-arm letter exists; none is improvised; either needs Will.** Grade → `docket/graded/GRADING_CARD_20261106_NFP.md` §8.
L101: | 📅 Dec 1 · Dec 1 · Dec 2 · **Thu Dec 3** · Dec 3 · Dec 3 · Dec 4 · Dec 11 · Dec 18 | JOLTS Oct (card frozen 11/25, one day late; LAB-21 resolves) + T-07 Nov · ISM Mfg Nov · BLS metro Oct (FL metros, record only, `combo:florida`) · **claims w/e Nov 28 (card frozen 11/25)** · Challenger Nov (**v5 demote live**, LAB-20; card frozen 11/26) · ISM Svs Nov · NFP Nov (card frozen 11/26; LAB-18, LAB-24, v8 counter leg 2, v17, T-06 referent Aug) · **CR expiry — a lapse halts BLS and weekly claims** · FL UR Nov (T-11) | CATALYSTS rows carry the letters; R3-B cannot fire on Nov ISM, 12/3 ISM card no longer owed |
L102: | 📅 ~Mon 2027-01-04 · Tue 2027-01-05 · ~Wed 2027-01-06 · Thu 2027-01-07 · Fri 2027-01-08 | ISM Mfg Dec · JOLTS Nov · ISM Svs Dec · Challenger Dec · NFP Dec — BLS and Challenger dates confirmed at the issuers 11/26; ISM modeled (Jan dates unpublished) | ISM Dec is R3-B's earliest fire, live only if both Nov Emp indexes print <50; cards owed ~7 days ahead (C2a) |
L108: 0. ⏰ **ARMED FOR NEXT WAKE (re-checked 2026-11-29 22:55 ET Sunday-night boot: four cards present, spine FRESH, nothing owed, nothing graded; pre-reads for 12/1 to 12/4 in `PROME/inbox/2026-11-29_from-LABOR_sunday-night.md`; the 11/25 to 11/29 text of this item verbatim → DETAIL § `status-rotated-20261129c` L108):** ① **Tue 12/1 10:00 ET JOLTS** off `docket/GRADING_CARD_20261201_JOLTS.md` (LAB-21 resolves; LEG C and v4 record-only) + ISM Mfg Nov (record; R3-B can only start its count) + **T-07 November** via `tools/warn_monthly.py`, only on a LayoffAlert page updated after 11/30 (still dated 11/23 at 22:55 ET 11/29; Oct 22,910 last completed), otherwise UNKNOWN that session and re-read the next. ② **Thu 12/3** claims (08:30 ET) off `docket/GRADING_CARD_20261203_claims.md`, then build the w/e Dec 5 card; Challenger (05:30 ET) off `docket/GRADING_CARD_20261203_Challenger.md` (LAB-20, v5 demote). **Fri 12/4 08:30 ET** NFP off `docket/GRADING_CARD_20261204_NFP.md` (LAB-24, LAB-18, v8, v17). ③ A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word (WQ-634 A). ④ Combination watch: update at every card, sweep and grade; scores nothing. ⑤ Client string `research-bot/1.0` only; a refusal is final (WQ-723 A, WQ-735). ⑥ **Funding ends Fri 12/11** (P.L. 119-103 §106(3)); a lapse stops BLS releases and the weekly claims report (KB-LAB-283); FY27 passage since 9/2 NOT verified; re-read at the 12/10 claims grade. ⑦ **BD-43:** read LAB-22's due date from this file (Dec 31), not `predictions_due.py`.
L119: **2026-11-29 22:56 ET — No labor data has printed since the 11/25 claims report; the week's four prints are armed on frozen cards.** Will ruled the vector-1 rule (WQ-764 A): it now needs a layoff-notice cohort of 20,000 or more in one week before it can grade, so it is dormant and the score stays 3. Score 22/80, unchanged. The week's real risk is still outside the data: federal funding ends Fri 12/11, and a lapse would stop BLS and the weekly claims report; every print this week lands before that.

<a id="status-rotated-20261203"></a>
## § `status-rotated-20261203` — STATUS.md lines replaced or rotated at the 12/3 Challenger + claims session (verbatim from commit 9c9b6e4f26 vintage, original STATUS line number)

L2: **Last Updated:** 2026-12-01 10:16 ET *(PROME wake prome-9a, D:L944, session labor-2026-12-01-285aad5a: JOLTS Oct graded off the frozen card, LAB-21 ✅ TRUE (Brier 0.1024); ISM Mfg Emp 54.2; T-07 Nov 34,241 provisional; inbox 2 + WALTER 6 → 0; no score, letter or gate moved)* · *Prior headers (11/29 22:56; 11/29 13:36; 11/29 01:31; 11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261201`, § `status-rotated-20261129c`, § `status-rotated-20261129b`, § `status-rotated-20261129`, § `status-rotated-20261126`.*
L3: **Status:** 🟡 **FREEZE THESIS STOOD DOWN ON ITS LETTER (v2 fired 11/6): low-fire holds, low-hire is the half that failed.** Claims 189K / MA 196,000 · CC 1,697K (w/e Nov 14) · JOLTS Oct hires 5,365K / 3.4%, layoffs 1,567K / 1.0%, NET +163K (Sep rev +69K) · NFP Oct **+165K** first print (Aug rev +186K, Sep rev +60K, 3-mo avg 137K) · U-3 4.1% on LFPR 61.9% · EPOP 59.3%. ⚠️ First print cleared by 15K (LAB-24 grades it Fri 12/4); involuntary part-time +339K. The JOLTS leg of the 11/6 fire survived its revision (Sep NET stays positive).
L16: | 1 | WARN pipeline | **3** 🟠 | ↓5 | ✅ **T-07 REVIVED 10/28 (Will) on LayoffAlert monthly [2ND]:** **Nov '26 34,241** affected (page updated 11/30, PROVISIONAL, finalize 12/3; +49.5% on Oct), Oct 22,910 (bar >50K; peak Apr '26 49,538). Newest cohort: **Oracle Sep round — CA 441 `[CONF EDD]` + WA 359 `[CONF WA ESD 11/8]`, effective 11/13** (claims w/e Nov 14; `800 / 197,000 = 0.4%` of a week — state-level only, L-08). Drop to 2 if, for a WARN cohort ≥20,000 separations effective in one claims week (L-08 floor), the initial-claims 4-week MA stays <225K through the sixth week after that week (the framework's r=0.78 lag). A smaller cohort is a state-level read only and does not grade this letter. ✅ **Letter RULED by Will 2026-11-29 15:23 ET, WQ-764 A** (verbatim *"okay go with both your recs"*; record `PROME/proposals/2026-11-29_wq763-764-RULED.md`), encoded 11/29 22:56 ET: reading (b) of LABOR's 11/29 draft, replacing the windowless letter; the 7/2 wording is not graded late. Dormant: no qualifying cohort since July (Oracle `800 / 197,000 = 0.4%` of a week). Score stays 3 |
L17: | 2 | Sector cuts | **1** ⚪ | flat | Challenger **Oct 43,994** (Sep 43,281; both <80K) — counter 0 of 2. Re-spike >80K/mo ×2 → restore 4 |
L18: | 3 | ISM/survey employment | **1** ⚪ | ↓1 | ✅ **Graded LATE 10/28 (Sep prints, early Oct): Mfg Emp 52.7 ∧ Svs Emp 50.1 — both >50 same month ⇒ 2 → 1** (9/3 card letter; KB-LAB-223). Svs margin 0.1pt. **Return letter R3-B ADOPTED 10/28 (Will):** both Emp indexes <50 in two consecutive months ⇒ 1 → 2. ⚠️ POST-HOC, weak: 3 episodes 2021–26, 2 hit; lift ~1.4 inside 2024–25 (`domain/sources/2026-10-28_V3_RETURN_LETTER_BASE_RATES.md`). **Nov Mfg Emp 54.2 [ISM 12/1, +1.8]: ≥50, so November cannot start the count, 0 of 2;** earliest fire = Jan prints, early February 2027 (Dec can only start it). Oct Mfg 52.4 ∧ Svs 51.4 |
L20: | 5 | AI displacement | **4** 🔴 | flat | ✅ **Graded 11/5:** Challenger Oct AI `1,265 / 43,994 = 2.88%`, lowest month this year (YTD 121,401 ≈ 20%, now behind Market/Economic 130,531). Share leg **2 of 2 MET**; tech leg **FAILS by 0.0149: `171,501 / 141,159 − 1 = +21.5%`** ⇒ holds at 4. Demote needs share <20% ×2 AND tech YTD <+20% in the same read — live on the Dec 3 report |
L22: | 7 | UI exhaustion / CC grind | **1** ⚪ | ↓1 | 🛑 **STOOD DOWN 11/6 (was 2).** CC **1,697K** (w/e Nov 14, −95K SA; NSA −5.6K where factors expected +82.5K) restarts the <1,750K run at 1, record-only (11/25); w/e Nov 7 revised 1,763K → 1,792K. Return letter: NONE, decided 10/21 (KB-LAB-218) |
L27: | 13 | Claims / shadow gap | **1** ⚪ | ↓1 | ✅ Graded 10/8: <200K ×4 ⇒ 2 → 1. **11/25: 189,000, band B** — `<200,000` run restarts at 1, record-only. **Return letter R13-c (adopted 10/21):** published 4-wk MA ≥ `1.15 ×` its prior-52-week min ⇒ 1 → 2 — **graded 11/25: `196,000 / 195,250 = 1.0038`, no action**; next min 195,250 ⇒ ~224,538, `X ≥ 306,000` (12/3 card §5d; lift `0.350/0.196 = 1.78`, but 0 of 2 since 2022). 230–250K single ⇒ → 3 (band C; higher assignment governs). >250K sustained → T-01 |
L41: | Initial claims (MA basis) | **189K / MA 196,000** [w/e Nov 21 · obs 2026-11-21 · DOL 2026-11-25] · window 191/202/202/189 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** · R13-c MA ≥ 1.15 × 52-wk min ⇒ v13 → 2 | Band B 11/25 (w/e Nov 14 rev 203 → 202K, its MA 197,750 → 197,500; ΔMA `(189,000 − 195,000)/4 = −1,500` = DOL, mechanical). T-01 `250,000 − 196,000 = 54,000` away · T-02 `300,000 − 189,000 = 111,000` away. **Next (Thu 12/3, w/e Nov 28, Thanksgiving week) `R` = 191,000 (w/e Oct 31) ⇒ `(X − 191,000)/4`; T-01 MA bound `X > 407,000`; a 189K repeat ⇒ MA −500 (mechanical).** RAW SA only |
L42: | Initial claims (bull) | `189,000 − 185,000 = 4,000` above | ≤185K ×5 = Kill B | 0 of 5 · LAB-22 draws 1–3 of 8 (w/e Nov 7 202,000 rev · Nov 14 202,000 rev · Nov 21 189,000 advance): no |
L43: | Continuing claims | **1,697K** [w/e Nov 14 · obs 2026-11-14 · DOL 2026-11-25]; 4-wk MA 1,724,750; IUR 1.1%; w/e Nov 7 rev 1,763 → 1,792K | v7 drop needed <1,750K ×4 | ✅ MET 10/8; v7 at floor 1 since 11/6; **run restarts at 1 on 11/25, record-only** (`1,750,000 − 1,697,000 = 53,000` inside). Seasonal-factor detail → DETAIL § `status-rotated-20261129c` (KT-CC). A cost/duration gauge, not early warning |
L53: | WARN monthly (T-07) | **34,241** affected [Nov '26, effective-date basis, 45 jurisdictions; LayoffAlert chart data, page updated 2026-11-30, read 12/1 via the honest name] `[2ND]`; Oct 22,910 (unchanged); Florida Nov 338, lowest of six months | completed month >50K affected = **T-07** → CARL, REGINALD (graded the following month) | Not fired · `50,000 − 34,241 = 15,759` below · ⚠️ PROVISIONAL: the page is dated 11/30, not after it (my 11/29 letter); finalize 12/3 (firing needs +46%; Oct moved +2.0% between pages) · KB-LAB-286 |
L55: | Challenger AI share | **2.88%** [Oct, `1,265 / 43,994`; Challenger 11/5]; Sep 9.15% | >40% ×2 = T-09 | 0 of 2. Next report Thu 12/3 |
L75: | LAB-20 | Challenger tech YTD growth <+20% in the Nov report | **55%** | Dec 3 | Registered 11/5 (Will via PROME). On printed levels needs Nov tech cuts `< 12,742` [illustration]; last four months all under. NO-VERDICT 0.199–0.201 |
L76: | LAB-22 | ≥1 of the next 8 advance claims prints ≤185,000 | **27%** [11/25] *(as-made 40%)* | Dec 31 | Draws 1–3 missed (200,000; 203,000; 189,000, the nearest yet at `4,000` above). Mechanical re-mark on the row's `6.2%` per draw: `1 − 0.938^5 = 27.4%`; ORACLE priced ~6–7 per draw (11/18). Not Kill B |
L79: ✅ **LAB-21 resolved TRUE 12/1** (Sep JOLTS layoffs 1,641K → 1,657K, BLS Table 5 SA, second published estimate; Brier `(1 − 0.68)² = 0.1024`; book n=16, mean `4.9638 / 16 = 0.310`) · ✅ LAB-23 resolved TRUE 11/20 · ✅ LAB-19 TRUE 11/6 · ⛔ LAB-11 voided 10/28 (Will) — notes verbatim → DETAIL § `status-rotated-20261129b`, § `status-rotated-20261108`.
L83: ## EXIT RULES · vintage sweep (C1) run 2026-12-01 10:16 ET: 4/4 rails re-read; JOLTS vintage rolled (USDL-26-1744, 12/1): LEG C re-stamped, still met; claims rails stand on DOL 11/25 (spine FRESH 10:05 ET), Kill A and the CES/CPS legs on 11/6 · prior sweeps 11/29 22:57, 11/29 01:31, 11/26, 11/25
L86: - **Kill B:** claims ≤185K ×5 clean sessions. 0 of 5 (11/25: 189,000, `4,000` above).
L90: - **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%. 11/25: MA 196,000, `54,000` below; LT share 27.6% [Oct], `2.4pp` under 30%.
L100: | ✅ Dec 1 | JOLTS Oct: LAB-21 ✅ TRUE, card §3b row 1 no change, layoffs 1.0, T-10 no (card → `docket/graded/`) · ISM Mfg Nov Emp 54.2 (R3-B cannot start) · T-07 Nov 34,241 provisional | KB-LAB-284 to 286 |
L101: | 📅 Dec 2 · **Thu Dec 3** · Dec 3 · Dec 3 · Dec 3 · Dec 4 · Dec 11 · Dec 18 | BLS metro Oct (FL metros, record only, `combo:florida`) · **claims w/e Nov 28 (card frozen 11/25)** · Challenger Nov (**v5 demote live**, LAB-20; card frozen 11/26) · ISM Svs Nov (record; read the Dec release date) · T-07 Nov finalize · NFP Nov (card frozen 11/26; LAB-18, LAB-24, v8 counter leg 2, v17, T-06 referent Aug) · **CR expiry — a lapse halts BLS releases; the weekly claims report stopped in 2025 (the 2026 plan is silent)** · FL UR Nov (T-11) | CATALYSTS rows carry the letters |
L102: | 📅 Tue 2027-01-05 · Tue 2027-01-05 · ~Wed 2027-01-06 or Thu 2027-01-07 · Thu 2027-01-07 · Fri 2027-01-08 | ISM Mfg Dec (date CONFIRMED in ISM's Nov release) · JOLTS Nov · ISM Svs Dec (modeled; re-read 12/3) · Challenger Dec · NFP Dec | R3-B cannot fire on Dec (Nov Mfg 54.2 ≥50); earliest Jan prints, early February; Jan prints dated in a lapse would move |
L108: 0. ⏰ **ARMED FOR NEXT WAKE (2026-12-01 10:16 ET; the 11/29 text of this item verbatim → DETAIL § `status-rotated-20261201`):** ① **Thu 12/3** claims (08:30 ET) off `docket/GRADING_CARD_20261203_claims.md`, then build the w/e Dec 5 card; Challenger (05:30 ET) off `docket/GRADING_CARD_20261203_Challenger.md` (LAB-20, v5 demote); **T-07 November finalize** on a LayoffAlert page dated after 11/30 (12/1 read 34,241 provisional), then re-docket December; ISM Services Nov (record; read its Dec release date). **Fri 12/4 08:30 ET** NFP off `docket/GRADING_CARD_20261204_NFP.md` (LAB-24, LAB-18, v8, v17). ② A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word (WQ-634 A). ③ Combination watch: update at every card, sweep and grade; scores nothing. ④ Client string `research-bot/1.0` only; a refusal is final (WQ-723 A, WQ-735). ⑤ **Funding ends Fri 12/11** (P.L. 119-103 §106(3)); a lapse stops BLS releases (DOL plan); the weekly claims report stopped in the 2025 lapse, the 2026 plan does not mention it; rows at risk → KB-LAB-288; FY27 passage since 9/2 NOT verified; re-read at the 12/10 claims grade. ⑥ **BD-43:** read LAB-22's due date from this file (Dec 31), not `predictions_due.py`.
L119: **2026-12-01 10:16 ET — The October job-openings report keeps the labor market where I had it: few layoffs, hiring holding up.** Layoffs fell to 1.57 million (rate 1.0%), employers hired 5.37 million, and hires beat separations by 163,000. My registered call that September's layoffs would be revised up came true (1,641,000 → 1,657,000), and that revision did not change the hiring leg behind the 11/6 kill. Workers quit less than in September but more than in the summer, which reads as confidence holding, not cracking. The factory survey's jobs gauge rose to 54.2. Layoff notices rose to 34,241 for November, still under the 50,000 trigger. Score 22/80, unchanged; Friday's payroll revision is the next real test of the hiring recovery.
L16b (12/3 vintage, after the FINAL edit): | 1 | WARN pipeline | **3** 🟠 | ↓5 | ✅ **T-07 REVIVED 10/28 (Will) on LayoffAlert monthly [2ND]:** **Nov '26 34,241** affected, **FINAL** (page updated 12/1, unchanged from 11/30; +49.5% on Oct; KB-LAB-293), Oct 22,910 (bar >50K; peak Apr '26 49,538). Newest cohort: **Oracle Sep round — CA 441 `[CONF EDD]` + WA 359 `[CONF WA ESD 11/8]`, effective 11/13** (claims w/e Nov 14; `800 / 197,000 = 0.4%` of a week — state-level only, L-08). Drop to 2 if, for a WARN cohort ≥20,000 separations effective in one claims week (L-08 floor), the initial-claims 4-week MA stays <225K through the sixth week after that week (the framework's r=0.78 lag). A smaller cohort is a state-level read only and does not grade this letter. ✅ **Letter RULED by Will 2026-11-29 15:23 ET, WQ-764 A** (verbatim *"okay go with both your recs"*; record `PROME/proposals/2026-11-29_wq763-764-RULED.md`), encoded 11/29 22:56 ET: reading (b) of LABOR's 11/29 draft, replacing the windowless letter; the 7/2 wording is not graded late. Dormant: no qualifying cohort since July (Oracle `800 / 197,000 = 0.4%` of a week). Score stays 3 |
L107: 1. ✅ Will's three 11/26 rulings executed (DETAIL § `status-rotated-20261129b`). 🔧 Owed, not urgent: BD-32 · BD-42 · L-34 re-check · one `obs` token per live row. Pepsi Knoxville WARN 112 booked 11/29 as a `[2ND]` lead (prior line verbatim → DETAIL § `status-rotated-20261129c` L109).
L109: 3. ✅ C5 retirement scan 11/26 and file sweep 11/26 (CA SB 951 PARKED, fold-by 2027-01-15) → DETAIL § `status-rotated-20261129b`. **WQ-764 answers to PROME 11/29 (D:L1323 item 2, D:L1326):** LAB-04 token (B18) is NOT a decision for Will — he ruled the re-home 7/9; the token is a vocabulary question that moves no score · K55/K58/K59 (L6) are NOT a decision unless Will raises them — optional wording, PROME's note "leave unless raised" stands. Prior line verbatim → DETAIL § `status-rotated-20261129c`.
L47: | ECI | Civ comp **3.4%** / private wages **3.1%** [Q3 · Sep 2026 obs · BLS USDL-26-1620, 10/30]; Q2 3.4 / 3.1; benefits 3.9, private health 6.4; real private wages −0.6 | ≥3.6% pressure real · ≤3.4% with AHE up = composition · 3.5% indeterminate | ✅ **Graded 10/30: E1-c; composition branch NOT fired (AHE fell 3.5 → 3.0); wedge `3.0 − 3.1 = −0.1` CLOSED from the AHE side (ECI flat, `3.1 − 3.1 = 0.0`) ⇒ no re-open** (DETAIL § `eci-q3-grade-20261030`). Next: ECI Q4 Fri 2027-01-29 — the FIRST print on BLS's new fixed weights with workers' comp removed (release notice), i.e. a basis break its card must handle |
L56: | FL UR | **4.3%** [Oct(p) · obs 2026-10-01 · BLS USDL-26-1713, 2026-11-20] · 4.4 · 4.5 · 4.6 · 4.7 · 4.8 — 5 declines, the Oct −0.1 statistically significant (Table B); not significantly different from US 4.1 (Table A) | >5.0% or 5th rise = T-11 | Not fired. `5.0 − 4.3 = 0.7pp` headroom. LF 11,120,536 (+6,913), unemployed 477,414 (−11,420) [Table 1]. Payrolls Oct +8.0K (n.s.), +100.2K OTY (+1.0%); financial activities −10.6K OTY [Table 3]. Next: Nov print Fri 12/18 |
L25: | 11 | ICE worksite → layoffs | **1** ⚪ | ↓1 | Floor. → 2 only on a **raid-linked WARN/layoff filing — any state, any sector** (letter text since 8/21; KS meatpacking was always in scope, KS check 10/15 SEARCH-NOT-FOUND, KB-LAB-216). **Decided 10/21: scope NOT widened.** The TX/FL construction proxy leg (Aug+Sep negative) graded **NOT MET** — TX Aug +0.7K, Sep −2.4K; FL +0.1K, +0.1K [FRED TXCONS/FLCONS obs 2026-09-01; KB-LAB-219] — expired, not re-armed without a base rate (L-15) |
L28: | 14 | Staffing canaries | **1** ⚪ | ↓1 | Floor. Re-arm on a guide-down from RHI/KFRC/MAN + TEMPHELPS −20K ×2 → 3, T-12 to PROME. **Q3 read 11/8 (8-K Ex 99.1): NOT MET** — RHI talent +2% adj YoY, MAN +6% organic, KFRC +7.5% and guided up; RHI guide `[2ND]`; Kelly cut (not in letter) (KB-LAB-262 to 264) |
L21: | 6 | Long-term unemployed | **1** ⚪ | ↓2 | 🛑 **STOOD DOWN 11/6 (was 3).** ⚠️ Its own data did not improve: LT share **27.6%** (1.963M, Table A-12; Sep 27.1%), over the >27% bar; restore's 2nd leg absent (BLS text "changed little", no YoY, Oct 2025 not collected); drop letter <24% ×2 not met. The kill overrides this vector, it does not refute it |
L26: | 12 | Public-sector employment | **1** ⚪ | flat | Federal Oct **−1K** (ex-USPS −5.0K) vs ≤−25K T-13 bar — no fire; BD-17: payroll line alone never moves it |
(Item 0 ⑥ of 12/3 dropped as moot: LAB-22 resolved 12/3; BD-43 itself stays in BUILD_DEBT.md.)
L24: | 10 | Healthcare | **1** ⚪ | flat | Oct **+42K** (hospitals +16K, home health +11K; 12-mo avg +31K, BLS text). Net-negative aggregate → T-08, restore 4 |
L30: | 16 | Temp employment | **1** ⚪ | flat | −6% YoY revives a LAB-01-class call (nowhere near) |

<a id="status-rotated-20261204"></a>
## § `status-rotated-20261204` — STATUS.md lines replaced or rotated at the 12/4 NFP grade (verbatim from commit 7601cca44a vintage, original STATUS line number)

L2: **Last Updated:** 2026-12-03 10:41 ET *(PROME wake prome-58, D:L943: Challenger Nov graded, LAB-20 ✅ TRUE (Brier 0.2025), v5 HOLDS at 4 (share leg reset 0.2787, tech leg met 0.1623); claims w/e Nov 28 181,000 band A, Kill B 1 of 5, LAB-22 ✅ TRUE (Brier 0.36); ISM Svs Emp 48.9; T-07 Nov FINAL 34,241; next claims card frozen; NFP forward view written UNSCORED; inbox 1 + WALTER 8 → 0; score 22/80 unchanged)* · *Prior headers (12/1 10:16; 11/29 22:56; 11/29 13:36; 11/29 01:31; 11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261203`, § `status-rotated-20261201`, § `status-rotated-20261129c`, § `status-rotated-20261129b`, § `status-rotated-20261129`, § `status-rotated-20261126`.*
L3: **Status:** 🟡 **FREEZE THESIS STOOD DOWN ON ITS LETTER (v2 fired 11/6): low-fire holds, low-hire is the half that failed.** Claims **181K** (w/e Nov 28, Thanksgiving week; lowest SA week since 1969) / MA 194,000 · CC 1,730K (w/e Nov 21) · JOLTS Oct hires 5,365K / 3.4%, layoffs 1,567K / 1.0%, NET +163K · NFP Oct **+165K** first print (3-mo avg 137K) · U-3 4.1% on LFPR 61.9% · EPOP 59.3% · ISM Emp Mfg 54.2 / Svs 48.9. ⚠️ Challenger Nov 75,321 announced, AI 28%: announcements up, filings down.
L21: | 6 | Long-term unemployed | **1** ⚪ | ↓2 | 🛑 **STOOD DOWN 11/6 (was 3).** ⚠️ Its own data did not improve: LT share **27.6%** [Oct, Table A-12], over the >27% bar; drop letter <24% ×2 not met. The kill overrides this vector, it does not refute it. Full row → DETAIL § `status-rotated-20261203` |
L23: | 8 | BLS data degradation | **2** 🟡 | flat | ✅ Graded 11/6: net Aug+Sep rev `(186 − 133) + (60 − 29) = +84K` (≥0) ⇒ restore counter **0 → 1 of 2**, no score move. Net ≥0 again on Dec 4 completes it. No downward band exists; none improvised |
L24: | 10 | Healthcare | **1** ⚪ | flat | Oct **+42K** [BLS 11/6]. Net-negative aggregate → T-08, restore 4. Full row → DETAIL § `status-rotated-20261203` |
L26: | 12 | Public-sector employment | **1** ⚪ | flat | Federal Oct **−1K** vs ≤−25K T-13 bar — no fire; BD-17: payroll line alone never moves it. Full row → DETAIL § `status-rotated-20261203` |
L31: | 17 | Payroll momentum | **1** ⚪ | ↓1 | ✅ Graded 11/6: `M = (186 + 60 + 165)/3 = 137.0K ≥ 100K` ⇒ 2 → 1 (card §5a-1). Dec 4 on today's vintage: `N ≥ 300 − 225 = +75K` ⇒ 1, `N < 150 − 225 = −75K` ⇒ 3 (re-solve on revisions). ⚠️ POST-HOC; <50K-equiv led a recession within 12 mo `12/36 = 33%` vs base 18% since 1950, false in 2025-03/06, 2026-02 |
L33: **Total 22/80** (`22/80 = 27.5%`; 27/80 before: v17 −1, v4 −1, v6 −2, v7 −1) · 🔴 1 (v5) · 🟠 1 (v1) · 🟡 1 (v8) · ⚪ 13. ✅ **WQ-634 A (Will, 11/6, `PROME/proposals/2026-11-06_wq627-628-629-634-RULED.md`): v4/v6/v7 at the floor of 1, 27 → 22/80.** The v2 letter names no score; the floor was my reading (card §8.4) and is now his ruling. ⚠️ Long-term unemployment worsened to 27.6%: the rule overrides that line, it does not refute it. No re-arm rule exists; adding one needs Will's word. v9 merged into v6.
L44: | EPOP (trigger gauge) | **59.3%** [Oct, BLS 11/6]; 3m `59.3 − 58.9 = +0.4` · 6m `59.3 − 59.1 = +0.2` | **T-03 🟠** fell ≥0.3pp/3m · **T-04 🔴** ≥0.5pp/6m AND ≥0.3pp/3m | **Oct NOT fired (bar ≤58.6)** · next T-03 bars Nov ≤58.8 (Aug 59.1) · Dec ≤58.9 (Sep 59.2) → LAB-18 |
L45: | U-3 (reported gauge, NO trigger since 8/7) | **4.1%** [Oct, BLS 11/6] on LFPR 61.9%, LF **+421K** to 170,683K (3rd straight gain; Jul→Oct `+1,589K`; `+605K` above May) | T-03/T-04 U-3 bars RETIRED | Reported only. Absorption cell (card §3b). Prime-age LF 109,059K, `142K` below May |
L46: | NFP (revised, L-02) | **+165K** [Oct first print, BLS 11/6]; Aug rev **+186K** (third estimate, was +133K; ALFRED vintage 20261106 confirms, read 11/6 18:04 ET) · Sep rev **+60K** (was +29K) · net +84K; run Jun–Oct 31/−10/186/60/165; 3-mo avg `411/3 = 137.0K`; 12-mo avg +48K | ≥200K ×3 = Kill A · **T-06 = <100K AND (U-3 +0.2pp OR EPOP −0.3pp over 3 mo)** (TRADE.md §1) | Kill A 0 of 3; **T-06 NOT fired 11/6** (`165 ≥ 100`). §2.5 referent defect → card §8.5, 12/4 card states it |
L48: | AHE (NO band by design) | **$38.00, +3.1% YoY** [Oct, BLS 11/6]; +0.4% MoM; workweek 34.4; Sep rev $37.86 (was $37.81) · REAL AHE −0.7% y/y [Sep, USDL-26-1575, 10/14] | any published change ⇒ 1c packet CARL + HENRY | **3.0 → 3.1 packets sent 11/6.** Oct real AHE has no read until CPI; the real-income read is CARL's |
L54: | Healthcare NFP | **+42K** [Oct, BLS text + Table B-1] | net-negative aggregate = T-08 | Not fired 11/6 |
L57: | Federal payrolls | **−1K** [Oct; ex-USPS −5.0K; Table B-1] | <−25K single OR cumulative >400K = T-13 | MoM leg not fired; cumulative leg long since hit (BD-17: the payroll line alone never moves v12) |
L73: | LAB-12 | U-3 ≥5.0% Q3–Q4 | **2%** [11/19] *(scores as-made 60%)* | Q3–Q4 | U-3 4.1 needs `5.0 − 4.1 = 0.9pp` by the Nov print (or Dec if Q4 obs). Re-marked 8 → 2 on the base rate: ≥0.9pp rise within 2 months `16/943 = 1.70%` (FRED UNRATE since 1948, recessions included); ORACLE 11/18: priced Nov ≥5.0 under 1 |
L74: | LAB-18 | T-03 fires on ≥1 print Sep–Nov | **5%** *(scores as-made 15%)* | Sep–Nov | Draw 2 (Oct 59.3) NO-FIRE ⇒ card §3g value 5%. Left: Nov ≤58.8. Defeat: EPOP ≥58.9 at Nov |
L75: | LAB-24 | October payrolls as carried by the Dec 4 release fall below +150K | **50%** | Dec 4 | Registered 11/6. ALFRED first → second fell ≥16K `22/44 = 50.0%`. Moves no rule: v2 has no un-fire letter |
L77: ✅ **LAB-20 resolved TRUE 12/3** (Challenger tech YTD `178,450 / 153,536 − 1 = 0.16227 < 0.199`; Brier `(1 − 0.55)² = 0.2025`) · ✅ **LAB-22 resolved TRUE 12/3** (advance claims 181,000 ≤ 185,000 at draw 4; as-made 40% ⇒ Brier `(1 − 0.40)² = 0.36`, latest-mark 27% ⇒ 0.5329) · book n=18, mean `5.5263 / 18 = 0.307` · ✅ LAB-21 TRUE 12/1 · ✅ LAB-23 TRUE 11/20 · ✅ LAB-19 TRUE 11/6 · ⛔ LAB-11 voided 10/28 (Will) — notes → DETAIL § `status-rotated-20261203`, § `status-rotated-20261129b`, § `status-rotated-20261108`.
L81: ## EXIT RULES · vintage sweep (C1) run 2026-12-03 10:41 ET: 4/4 rails re-read; claims vintage rolled (DOL 12/3): Kill B re-stamped 0 → 1 of 5, break-confirm MA 194,000; Kill A and the CES/CPS legs stand on 11/6, LEG C on JOLTS 12/1 · prior sweeps 12/1 10:16, 11/29 22:57, 11/29 01:31
L83: - **Kill A:** NFP ≥+200K ×3, revised. 11/6 vintage Aug +186 / Sep +60 / Oct +165 ⇒ 0 of 3. Dormant.
L86:   - **LEG A ✅** bar `max(150, 300 − (186 + 60)) = +150K`; Oct +165K; avg `411/3 = 137.0K ≥ 100K`. **LEG B ✅** EPOP 59.3 ≥ 58.9 (Jul). **LEG C ✅** Aug rev NET +96K ∧ Sep P +83K (11/5); **re-read 12/1 on the rolled pair: Sep rev +69K ∧ Oct P +163K, still met.**
L87:   - ⚠️ +165K is a first print, `15K` over the bar (LAB-24, 50%, Fri 12/4). The September JOLTS revision did not touch LEG C (12/1). **No un-fire and no re-arm letter exists; none is improvised; either needs Will.** Grade → `docket/graded/GRADING_CARD_20261106_NFP.md` §8.
L88: - **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%. 12/3: MA 194,000, `56,000` below; LT share 27.6% [Oct], `2.4pp` under 30%.
L98: | ✅ Dec 1 · Dec 2 · Dec 3 | JOLTS Oct: LAB-21 ✅ TRUE, layoffs 1.0, T-10 no · ISM Mfg Nov Emp 54.2 · BLS metro Oct, 12 FL metros flat to down (WALTER via BLS API, record only) · **claims w/e Nov 28 181,000 band A, Kill B 1 of 5, LAB-22 ✅** · **Challenger Nov 75,321, AI 27.9%, LAB-20 ✅, v5 holds** · ISM Svs Nov Emp 48.9 (R3-B not started) · T-07 Nov FINAL 34,241 | KB-LAB-284 to 296 |
L99: | 📅 **Fri Dec 4** · Thu Dec 10 · Fri Dec 11 · Fri Dec 18 | **NFP Nov (card frozen 11/26; LAB-18, LAB-24, v8 counter leg 2, v17, T-06 referent Aug; forward view UNSCORED in `domain/sources/2026-12-03_NFP_NOVEMBER_FORWARD_VIEW_UNSCORED.md`)** · claims w/e Dec 5 (card frozen 12/3) · **CR expiry — a lapse halts BLS releases; the weekly claims report stopped in 2025 (the 2026 plan is silent)** · FL UR Nov (T-11) | CATALYSTS rows carry the letters |
L106: 0. ⏰ **ARMED FOR NEXT WAKE (2026-12-03 10:41 ET; the 12/1 text of this item verbatim → DETAIL § `status-rotated-20261203`):** ① **Fri 12/4 08:30 ET** NFP off `docket/GRADING_CARD_20261204_NFP.md` (LAB-24, LAB-18, v8, v17; write §8.0 revisions BEFORE reading November); the pre-print view is UNSCORED in `domain/sources/2026-12-03_NFP_NOVEMBER_FORWARD_VIEW_UNSCORED.md` (v17's edge `N ≥ +75K` sits 10K under consensus). **Thu 12/10** claims off `docket/GRADING_CARD_20261210_claims.md`, then build the w/e Dec 12 card. ② A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word (WQ-634 A); Kill B's reset rule is unwritten (flagged to PROME 12/3). ③ Combination watch: update at every card, sweep and grade; scores nothing. ④ Client string `research-bot/1.0` only; a refusal is final (WQ-723 A, WQ-735). ⑤ **Funding ends Fri 12/11** (P.L. 119-103 §106(3)); a lapse stops BLS releases (DOL plan); the weekly claims report stopped in the 2025 lapse, the 2026 plan does not mention it; rows at risk → KB-LAB-288; FY27 passage since 9/2 NOT verified; re-read at the 12/10 claims grade.
L117: **2026-12-03 10:41 ET — Layoff announcements jumped in November while people filing for benefits fell to a 57-year low; neither moves my score.** Employers announced 75,321 cuts (Challenger, highest November since 2022), with AI named for 28% of them, mostly by consumer-products makers and an insurer rather than tech, and technology's own cuts for the year slowed enough that my registered call (tech growth under +20%) came true. Initial claims fell to 181,000 in Thanksgiving week, partly because holiday filings dropped more than the seasonal adjustment expects; my contrarian call that one of eight prints would hit 185,000 or lower also came true. The services survey's hiring gauge slipped to 48.9 while orders surged. Score 22/80, unchanged; tomorrow's payrolls (consensus about +86,000) decide whether vector 17 moves.
L119: **Next — Thu 12/3 claims, Challenger Nov and T-07 finalize · Fri 12/4 NFP Nov · Fri 12/11 funding deadline.**

<a id="status-rotated-20261205"></a>
## § `status-rotated-20261205` — STATUS.md lines replaced or rotated at the 12/5 catch-up (verbatim from commit 3baf31b4f9 vintage, original STATUS line number)

L2: **Last Updated:** 2026-12-04 10:05 ET *(Will window; PROME prome-8d DOCKET L1021: NFP November graded off the frozen card from the BLS PDF (USDL-26-1747, client research-bot/1.0, HTTP 200): Nov −6K, Sep +3K, Oct +144K; LAB-24 ✅ TRUE (Brier 0.25), LAB-18 ❌ FALSE (Brier 0.0225); v17 1 → 3, v8 counter resets 0 of 2; T-03/T-04/T-06/T-08/T-13 not fired; score 22 → 24/80; WALTER 3 → 0. **15:22 ET closeout (Will):** WQ-833 recorded; WALTER 005/010 and MARCO's nativity packet filed (inbox 0); KB-LAB-300 to 302; no figure changed)* · *Prior headers (12/3 10:41; 12/1 10:16; 11/29 ×3; 11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261204`, § `status-rotated-20261203`, § `status-rotated-20261201`, § `status-rotated-20261129c`, § `status-rotated-20261129b`, § `status-rotated-20261129`, § `status-rotated-20261126`.*
L46: | NFP (revised, L-02) | **−6K** [Nov first print, BLS 12/4]; Sep rev **+3K** (third estimate, was +60K) · Oct rev **+144K** (was +165K) · net −78K; run Aug–Nov 186/3/144/−6; 3-mo avg `141/3 = 47.0K`; prior 12-mo avg +67K (BLS text) | ≥200K ×3 = Kill A · **T-06 = <100K AND (U-3 +0.2pp OR EPOP −0.3pp over 3 mo)** (TRADE.md §1) | Kill A 0 of 3; **T-06 NOT fired 12/4** (payroll leg met; U-3 4.0 < 4.3, EPOP 59.3 > 58.8). Next Fri 2027-01-08 |
L48: | AHE (NO band by design) | **$38.10, +3.0% YoY** [Nov, BLS 12/4]; +0.2% MoM; workweek 34.4; Oct rev $38.02 (was $38.00) · REAL AHE −0.7% y/y [Sep, USDL-26-1575, 10/14] | any published change ⇒ 1c packet CARL + HENRY | **3.1 → 3.0 packets sent 12/4.** The real-income read is CARL's |
L79: ## EXIT RULES · vintage sweep (C1) re-run 2026-12-04 15:22 ET: 4/4 rails re-read, no input vintage rolled since 10:05 (no print since BLS 12/4) · run 2026-12-04 10:05 ET: 4/4 rails re-read; CES/CPS vintage rolled (BLS 12/4): Kill A re-stamped on Sep +3 / Oct +144 / Nov −6, v2 LEG A caveat restated on the revised figures, LEG B on Nov EPOP 59.3; Kill B and break-confirm on claims 12/3 · prior sweeps 12/3 10:41, 12/1 10:16, 11/29 22:57
L104: 0. ⏰ **ARMED FOR NEXT WAKE (2026-12-04 10:05 ET; the 12/3 text of this item verbatim → DETAIL § `status-rotated-20261204`):** ① **Thu 12/10** claims off `docket/GRADING_CARD_20261210_claims.md`, then build the w/e Dec 12 card; forward view in the 12/4 PROME memo (`PROME/inbox/2026-12-04_from-LABOR_nfp-november-graded.md`), UNSCORED. ② **v2 reopening: WQ-833 KEPT AS IS 12/4 (v2 stays fired, no un-fire letter).** Re-ask at the 2027-01-08 grade if October stays under +150K AND the three-month average under 100K: write that test into the December card. A re-arm or un-fire letter for v2 or v4/v6/v7 needs his word; Kill B's reset rule is unwritten (flagged 12/3). ③ Combination watch: update at every card, sweep and grade; scores nothing. ④ Client string `research-bot/1.0` only; a refusal is final (WQ-723 A, WQ-735); it returned BLS 200 on 12/4 while WALTER got 403. ⑤ **Funding ends Fri 12/11** (P.L. 119-103 §106(3)); a lapse stops BLS releases; rows at risk → KB-LAB-288; FY27 passage NOT verified; 12/4 13:20 ET: no new CR text in either chamber, Senate leaders cautiously optimistic 12/3, a military-spending and Iran dispute could derail it (secondaries, KB-LAB-301); re-read at the 12/10 claims grade. ⑥ NFP Dec Fri 2027-01-08: v17 re-solve, LAB-12 last draw, T-03 bar ≤58.9; card owed by ~1/1.
L111: **National picture unchanged since 11/6:** my hiring-freeze idea stands down on its own kill rule (October payrolls +165K, three-month average 137K, BLS 11/6) and layoffs stay low (claims 189,000, four-week average 196,000, DOL 11/25). *Full 11/6 and 11/12–11/19 bottom lines → DETAIL § `status-rotated-20261120`.*
L115: **2026-12-04 10:05 ET — Hiring has stalled again on the revised numbers, while layoffs stay near record lows.** Employers cut a net 6,000 jobs in November, and BLS took 78,000 off September and October, so the last three months average 47,000 a month (BLS, 12/4); that moves my payroll-momentum vector from 1 to 3 and the score from 22 to 24 of 80. The unemployment rate fell to 4.0%, but almost nine-tenths of that drop is people leaving the labor force rather than finding work, which my card scores as no signal; the household survey itself shows no deterioration (employment rate flat at 59.3%). ⚠️ October's revision to +144,000 removes the single-month figure that retired my hiring-freeze thesis on 11/6; nothing un-retires on its own. **Decided 12/4 (WQ-833, kept as is):** the thesis stays retired; the question comes back only if the January 8 report leaves October under +150,000 and the three-month average under 100,000.
L117: **Next — Thu 12/10 claims · Fri 12/11 funding deadline · Fri 12/18 Florida November · Fri 2027-01-08 NFP December.**

## § `status-rotated-20261210` — STATUS.md lines replaced or rotated at the 12/10 claims grade (verbatim from commit 86ecdbec05 vintage, original STATUS line number)

L2: **Last Updated:** 2026-12-05 22:04 ET *(PROME catch-up spawn, prome-ba, Will 12/5 21:36 ET: November jobs report read whole at the BLS PDF, re-fetched, same sha256 `85892784e40097d1` as 12/4: error band, hours, breadth, industry detail → KB-LAB-303; CARL real-pay and HOMER residential-construction figures checked at the primary, both hold → KB-LAB-304, basis note to CARL; WALTER 004/007 filed, inbox 2 → 0, KB-LAB-305/306; **no figure, band, score or prediction changed**)* · *Prior headers (12/4 10:05 + 15:22; 12/3 10:41; 12/1 10:16; 11/29 ×3; 11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261205`, § `status-rotated-20261204`, § `status-rotated-20261203`, § `status-rotated-20261201`, § `status-rotated-20261129c`, § `status-rotated-20261129b`, § `status-rotated-20261129`, § `status-rotated-20261126`.*
L3: **Status:** 🟡 **LOW-HIRE IS BACK ON THE REVISED DATA; the freeze thesis stays stood down on its letter (v2 fired 11/6; no un-fire letter).** NFP Nov **−6K**, Sep rev **+3K**, Oct rev **+144K** (3-mo avg `141 / 3 = 47.0K`, BLS 12/4) · U-3 4.0% on LFPR 61.8% (89% of the unemployment drop is labor-force exit) · EPOP 59.3% · Claims **181K** (w/e Nov 28) / MA 194,000 · CC 1,730K (w/e Nov 21) · JOLTS Oct hires 5,365K / 3.4%, layoffs 1.0%, NET +163K · ISM Emp Mfg 54.2 / Svs 48.9. ⚠️ CES (hiring stalled) and CPS (EPOP flat, U-6 7.5%) disagree; recorded, not resolved.
L22: | 7 | UI exhaustion / CC grind | **1** ⚪ | ↓1 | 🛑 **STOOD DOWN 11/6 (was 2).** CC **1,730K** (w/e Nov 21, +44K SA; NSA −47.7K where factors expected −86.0K; w/e Nov 14 rev 1,686K) ⇒ <1,750K run **2**, record-only (12/3). Return letter: NONE, decided 10/21 (KB-LAB-218) |
L27: | 13 | Claims / shadow gap | **1** ⚪ | ↓1 | ✅ Graded 10/8: <200K ×4 ⇒ 2 → 1. **12/3: 181,000, band A** — `<200,000` run **2**, record-only. **Return letter R13-c (adopted 10/21):** published 4-wk MA ≥ `1.15 ×` its prior-52-week min ⇒ 1 → 2 — **graded 12/3: `194,000 / 195,250 = 0.9936`, no action**; next min 194,000 ⇒ 223,100, `X ≥ 319,000` (12/10 card §5d). 230–250K single ⇒ → 3 (band C; higher assignment governs). >250K sustained → T-01 |
L41: | Initial claims (MA basis) | **181K / MA 194,000** [w/e Nov 28 · obs 2026-11-28 · DOL 2026-12-03] · window 202/202/191/181 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** · R13-c MA ≥ 1.15 × 52-wk min ⇒ v13 → 2 | **Band A 12/3** (w/e Nov 21 rev 189 → 191K, its MA 196,000 → 196,500; ΔMA `(181,000 − 191,000)/4 = −2,500` = DOL, mechanical). Thanksgiving week: NSA −31,972 where factors expected −22,679. T-01 `250,000 − 194,000 = 56,000` away · T-02 `300,000 − 181,000 = 119,000` away. **Next (Thu 12/10, w/e Dec 5) `R` = 202,000 (w/e Nov 7) ⇒ `(X − 202,000)/4`; T-01 MA bound `X > 426,000`; after a late Thanksgiving the next week rose 15–19K in 4 of 4 years read, and any print ≤201,000 still lowers the MA.** RAW SA only |
L42: | Initial claims (bull) | `185,000 − 181,000 = 4,000` below | ≤185K ×5 = Kill B | **1 of 5** (12/3). ⚠️ The letter does not say whether a band-B print between legs resets the count (flagged to PROME 12/3, not decided) · LAB-22 ✅ TRUE at draw 4 |
L43: | Continuing claims | **1,730K** [w/e Nov 21 · obs 2026-11-21 · DOL 2026-12-03]; 4-wk MA 1,725,250; IUR 1.1%; w/e Nov 14 rev 1,697 → 1,686K | v7 drop needed <1,750K ×4 | ✅ MET 10/8; v7 at floor 1 since 11/6; **run 2, record-only** (`1,750,000 − 1,730,000 = 20,000` inside). Seasonal factors made the SA move three weeks running. A cost/duration gauge, not early warning |
L79: ## EXIT RULES · vintage sweep (C1) re-run 2026-12-05 22:04 ET: 4/4 rails re-read, no input vintage rolled (no labor print since BLS 12/4; the PDF re-fetched 12/5 is the same file) · 12/4 15:22 ET: 4/4, no roll since 10:05 · run 2026-12-04 10:05 ET: 4/4 rails re-read; CES/CPS vintage rolled (BLS 12/4): Kill A re-stamped on Sep +3 / Oct +144 / Nov −6, v2 LEG A caveat restated on the revised figures, LEG B on Nov EPOP 59.3; Kill B and break-confirm on claims 12/3 · prior sweeps 12/3 10:41, 12/1 10:16, 11/29 22:57
L82: - **Kill B:** claims ≤185K ×5 clean sessions. **1 of 5** (12/3: 181,000, Thanksgiving week, `4,000` under). Reset rule unwritten (flagged to PROME).
L86: - **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%. 12/3: MA 194,000, `56,000` below; LT share 28.0% [Nov, BLS 12/4], `2.0pp` under 30%.
L97: | 📅 Thu Dec 10 · Fri Dec 11 · Fri Dec 18 | claims w/e Dec 5 (card frozen 12/3) · **CR expiry — a lapse halts BLS releases; the weekly claims report stopped in 2025 (the 2026 plan is silent)** · FL UR Nov (T-11) | CATALYSTS rows carry the letters |
L98: | 📅 Tue 2027-01-05 · Tue 2027-01-05 · Tue 2027-01-05 · Thu 2027-01-07 · Thu 2027-01-07 · Fri 2027-01-08 | ISM Mfg Dec · JOLTS Nov · T-07 Dec · ISM Svs Dec (date CONFIRMED in ISM's Nov Services release, 12/3) · Challenger Dec (v5 cannot demote on it) · NFP Dec | R3-B cannot fire on Dec (Nov Mfg 54.2 ≥50); earliest Jan prints, early February; Jan prints dated in a lapse would move |
L104: 0. ⏰ **ARMED FOR NEXT WAKE (2026-12-04 10:05 ET; the 12/3 text of this item verbatim → DETAIL § `status-rotated-20261204`):** ① **Thu 12/10** claims off `docket/GRADING_CARD_20261210_claims.md`, then build the w/e Dec 12 card; forward view in the 12/4 PROME memo (`PROME/inbox/2026-12-04_from-LABOR_nfp-november-graded.md`), UNSCORED. ② **v2 reopening: WQ-833 KEPT AS IS 12/4 (v2 stays fired, no un-fire letter).** Re-ask at the 2027-01-08 grade if October stays under +150K AND the three-month average under 100K: write that test into the December card. A re-arm or un-fire letter for v2 or v4/v6/v7 needs his word; Kill B's reset rule is unwritten (flagged 12/3). ③ Combination watch: update at every card, sweep and grade; scores nothing. ④ Client string `research-bot/1.0` only; a refusal is final (WQ-723 A, WQ-735); it returned BLS 200 on 12/4 while WALTER got 403. ⑤ **Funding ends Fri 12/11** (P.L. 119-103 §106(3)); a lapse stops BLS releases; rows at risk → KB-LAB-288; FY27 passage NOT verified; 12/4 13:20 ET: no new CR text in either chamber, Senate leaders cautiously optimistic 12/3, a military-spending and Iran dispute could derail it (secondaries, KB-LAB-301); 12/5 22:04 ET: a search found nothing newer than the September passage (secondaries); still NOT verified; re-read at the 12/10 claims grade. ⑦ **Fed Wed 12/09:** the rate path is BOND, HENRY and ORACLE; no LABOR card is owed (C2a) and none was written; the statement labor sentence is record only. ⑥ NFP Dec Fri 2027-01-08: v17 re-solve, LAB-12 last draw, T-03 bar ≤58.9; card owed by ~1/1.
L111: *Prior bottom lines verbatim → DETAIL: 11/25 claims § `status-rotated-20261129` (→ 11/20 Florida, § `status-rotated-20261125`) · 11/26 § `status-rotated-20261129b` · 11/29 13:36 § `status-rotated-20261129c` · 11/29 22:56 § `status-rotated-20261201` · 12/1 JOLTS § `status-rotated-20261203` L119. · 11/6 national picture and 12/4 10:05 § `status-rotated-20261205`.*
L113: **2026-12-05 22:04 ET — Hiring has stalled on the revised numbers, layoffs stay near record lows, and November alone proves little.** Employers cut a net 6,000 jobs in November and BLS took 78,000 off September and October, so the last three months average 47,000 a month (BLS, 12/4); that moved my payroll-momentum vector from 1 to 3 and the score to 24 of 80. Read whole, the report is a stall, not a collapse: BLS's own error band on one month is about ±122,000, so November cannot be told from zero or from +100,000; total hours worked still edged up 0.1%, and more industries added jobs than cut (diffusion index 56.8). The fall in the unemployment rate to 4.0% is mostly people leaving the labor force, which my card scores as no signal. ⚠️ October's revision to +144,000 removes the single month that retired my hiring-freeze thesis on 11/6; it stays retired (WQ-833, kept as is) and the question returns only if the January 8 report leaves October under +150,000 and the three-month average under 100,000.
L115: **Next — Wed 12/9 Fed (not graded here) · Thu 12/10 claims · Fri 12/11 funding deadline · Fri 12/18 Florida November · Fri 2027-01-08 NFP December.**


## § `status-rotated-20261213` — STATUS.md lines replaced or rotated at the 12/13 Monday-readiness drain (verbatim from commit 53cd4038c7 vintage, original STATUS line number)

L2: **Last Updated:** 2026-12-10 09:10 ET *(PROME wake prome-82, D:L1475: initial claims w/e Dec 5 graded at the DOL PDF, **193,000, band B, no action, no score move (24/80)**; w/e Dec 12 card frozen; funding re-read at senate.gov, not funded past 12/11 at 09:05 ET, and post-12/11 BLS and DOL rows marked CONDITIONAL; inbox 1 + 6 → 0; KB-LAB-307 to 310)* · *Prior headers (12/5 22:04; 12/4 10:05 + 15:22; 12/3 10:41; 12/1 10:16; 11/29 ×3; 11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261210`, § `status-rotated-20261205`, § `status-rotated-20261204`, § `status-rotated-20261203`, § `status-rotated-20261201`, § `status-rotated-20261129c`, § `status-rotated-20261129b`, § `status-rotated-20261129`, § `status-rotated-20261126`.*
L41: | Initial claims (MA basis) | **193K / MA 191,750** [w/e Dec 5 · obs 2026-12-05 · DOL 2026-12-10] · window 202/191/181/193 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** · R13-c MA ≥ 1.15 × 52-wk min ⇒ v13 → 2 | **Band B 12/10, no action** (no initial-claims week revised; ΔMA `(193,000 − 202,000)/4 = −2,250` = DOL, mechanical). Post-holiday rise `+12,000`, under the 15–19K of the 4 late-Thanksgiving years read; NSA `264,267 / 314,915 − 1 = −16.1%` on the comparable 2025 week. T-01 `250,000 − 191,750 = 58,250` away · T-02 `300,000 − 193,000 = 107,000` away. **Next (Thu 12/17, w/e Dec 12, CONDITIONAL on funding) `R` = 202,000 (w/e Nov 14) ⇒ `(X − 202,000)/4`; T-01 MA bound `X > 435,000`; the second week after a late Thanksgiving fell 11–16K in 4 of 4 years read, so a band-A print (≤185,000, a Kill B leg) is within reach.** RAW SA only |
L79: ## EXIT RULES · vintage sweep (C1) re-run 2026-12-10 09:10 ET: 4/4 rails re-read; claims vintage rolled (DOL 12/10): Kill B and break-confirm re-stamped on 193,000 / MA 191,750; Kill A and FREEZE-THAW v2 unchanged (no CES, CPS or JOLTS print since 12/4) · prior sweep stamps verbatim → DETAIL § `status-rotated-20261210`
L97: | ✅ **Dec 10** · 📅 Fri Dec 11 · Thu Dec 17 · Fri Dec 18 | **claims w/e Dec 5 193,000, band B, no action, MA 191,750** · **CR expiry: not funded past it at 09:05 ET 12/10; a lapse halts BLS releases and, on the 2025 precedent, DOL's weekly claims report (no 2026 DOL plan found)** · claims w/e Dec 12 (card frozen 12/10, CONDITIONAL) · FL UR Nov (T-11, CONDITIONAL) | KB-LAB-307, 308; CATALYSTS rows carry the letters |
L98: | 📅 Tue 2027-01-05 · Tue 2027-01-05 · Tue 2027-01-05 · Thu 2027-01-07 · Thu 2027-01-07 · Fri 2027-01-08 | ISM Mfg Dec · JOLTS Nov · T-07 Dec · ISM Svs Dec (date CONFIRMED in ISM's Nov Services release, 12/3) · Challenger Dec (v5 cannot demote on it) · NFP Dec | R3-B cannot fire on Dec (Nov Mfg 54.2 ≥50); earliest Jan prints, early February; JOLTS and NFP are CONDITIONAL on funding past 12/11 (marked 12/10); Jan prints dated in a lapse would move |
L104: 0. ⏰ **ARMED FOR NEXT WAKE (2026-12-10 09:10 ET; the 12/4 text of this item verbatim → DETAIL § `status-rotated-20261210`):** ① **Thu 12/17** claims off `docket/GRADING_CARD_20261217_claims.md` (CONDITIONAL: no release in a lapse ⇒ UNKNOWN, the card rolls forward), then build the w/e Dec 19 card (Thu 12/24 is Christmas Eve: check DOL's release day, never model it). ② **v2: WQ-833 KEPT AS IS 12/4 (stays fired, no un-fire letter).** Re-ask at the 2027-01-08 grade if October stays under +150K AND the three-month average under 100K: write that test into the December card. A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word; Kill B's reset rule is unwritten (flagged 12/3 and 12/10; it decides the count at the next print ≤185,000). ③ Combination watch: update at every card, sweep and grade; scores nothing. ④ Client string `research-bot/1.0` only; a refusal is final (WQ-723 A, WQ-735); DOL and senate.gov returned 200 on 12/10. ⑤ **Funding ends Fri 12/11** (P.L. 119-103 §106(3)): NOT funded past it at 09:05 ET 12/10. House stopgap to 2027-03-19 passed 344–74 on 12/09 (HAWK's record `AGENTS/HAWK/research/2026-12-09_funding-lapse-L1507.md`); Senate rejected cloture on its own vehicle H.R. 2913 45–50 (senate.gov vote 300, my read); lapse odds are HAWK's (30%, 12/09). CONDITIONAL rows: claims 12/17, FL UR 12/18, JOLTS 1/5, NFP 1/8, ECI 1/29 (KB-LAB-308). Next wake: read whether a law was signed; re-date any halted row from the agency's revised schedule, never modeled. ⑥ NFP Dec Fri 2027-01-08: v17 re-solve, LAB-12 last draw, T-03 bar ≤58.9; card owed by ~1/1.
L111: *Prior bottom lines verbatim → DETAIL: 11/25 claims § `status-rotated-20261129` (→ 11/20 Florida, § `status-rotated-20261125`) · 11/26 § `status-rotated-20261129b` · 11/29 13:36 § `status-rotated-20261129c` · 11/29 22:56 § `status-rotated-20261201` · 12/1 JOLTS § `status-rotated-20261203` L119. · 11/6 national picture and 12/4 10:05 § `status-rotated-20261205` · 12/5 22:04 § `status-rotated-20261210`.*
L113: **2026-12-10 09:10 ET — Layoffs are still not showing up: new jobless claims were 193,000 in the week after Thanksgiving, an ordinary holiday rebound that moves nothing.** Claims rose 12,000 from the holiday week's 181,000, a little less than the 15,000 to 19,000 of past late-Thanksgiving years, and the four-week average fell to 191,750 only because a higher week rolled off (DOL, 12/10). No vector moved; the score stays 24 of 80, with hiring stalled (three-month payroll average 47,000, BLS 12/4) and firing still near record lows. ⚠️ Federal funding runs out at midnight Friday and the Senate had passed nothing at 09:05 ET today; if DOL repeats its 2025 practice (its 2026 plan was not found), a lapse would stop next Thursday's claims report, and it would stop every BLS release, so my next reads could come late.
L115: **Next — Fri 12/11 funding deadline · Thu 12/17 claims (CONDITIONAL) · Fri 12/18 Florida November (CONDITIONAL) · Fri 2027-01-08 NFP December.**

## § `status-rotated-20261213b` — STATUS.md read-cap rotation at the 12/13 drain (verbatim from the 12/13 working copy over commit 53cd4038c7, original STATUS line number; moved, not edited)

L2 (tail of the 12/13 20:48 header, prior-headers pointer list): *Prior headers (12/10 09:10 → DETAIL § `status-rotated-20261213`; 12/5 22:04; 12/4 10:05 + 15:22; 12/3 10:41; 12/1 10:16; 11/29 ×3; 11/26; 11/25, 11/20, 11/6) verbatim → DETAIL § `status-rotated-20261210`, § `status-rotated-20261205`, § `status-rotated-20261204`, § `status-rotated-20261203`, § `status-rotated-20261201`, § `status-rotated-20261129c`, § `status-rotated-20261129b`, § `status-rotated-20261129`, § `status-rotated-20261126`.*
L75: ✅ **LAB-24 resolved TRUE 12/4** (Oct as carried +144K ≤ +149K; Brier `(1 − 0.50)² = 0.25`) · ❌ **LAB-18 resolved FALSE 12/4** (Nov EPOP 59.3, `+0.2` vs Aug; as-made 15% ⇒ `0.15² = 0.0225`) · ✅ LAB-20 TRUE 12/3 · ✅ LAB-22 TRUE 12/3 · book n=20, mean `5.7988 / 20 = 0.290` · ✅ LAB-21 TRUE 12/1 · ✅ LAB-23 TRUE 11/20 · ✅ LAB-19 TRUE 11/6 · ⛔ LAB-11 voided 10/28 (Will) — notes → DETAIL § `status-rotated-20261203`, § `status-rotated-20261129b`, § `status-rotated-20261108`.
L84:   - **LEG A ✅ (as graded 11/6)** bar `max(150, 300 − (186 + 60)) = +150K`; Oct +165K; avg `411/3 = 137.0K ≥ 100K`. **LEG B ✅** EPOP 59.3 ≥ 58.9 (Jul); Nov 59.3. **LEG C ✅** Aug rev NET +96K ∧ Sep P +83K (11/5); **re-read 12/1 on the rolled pair: Sep rev +69K ∧ Oct P +163K, still met.**
L85:   - ⚠️ **On the 12/4 vintage LEG A's single-month input no longer holds:** Oct revised `+165 → +144`, under the bar, which re-solves to `max(150, 300 − (186 + 3)) = +150K` (LAB-24 ✅); the 3-mo average to October is `(186 + 3 + 144)/3 = 111.0K` (still ≥100K) and to November `47.0K`. **No un-fire and no re-arm letter exists; none is improvised.** ✅ **Decided 12/4: WQ-833 KEPT AS IS (class C3, LABOR + PROME both recommended, no money; named to Will 10:10 ET, he undoes it by naming it): v2 stays fired, no un-fire letter.** Re-ask condition on the row: the December report (2027-01-08) leaves October under +150K AND the three-month average under 100K. Grade → `docket/graded/GRADING_CARD_20261106_NFP.md` §8; 12/4 → `docket/graded/GRADING_CARD_20261204_NFP.md` §8.3.
L111: *Prior bottom lines verbatim → DETAIL: 11/25 claims § `status-rotated-20261129` (→ 11/20 Florida, § `status-rotated-20261125`) · 11/26 § `status-rotated-20261129b` · 11/29 13:36 § `status-rotated-20261129c` · 11/29 22:56 § `status-rotated-20261201` · 12/1 JOLTS § `status-rotated-20261203` L119. · 11/6 national picture and 12/4 10:05 § `status-rotated-20261205` · 12/5 22:04 § `status-rotated-20261210` · 12/10 09:10 § `status-rotated-20261213`.*
L18: | 3 | ISM/survey employment | **1** ⚪ | ↓1 | ✅ **Graded LATE 10/28 (Sep prints, early Oct): Mfg Emp 52.7 ∧ Svs Emp 50.1 — both >50 same month ⇒ 2 → 1** (9/3 card letter; KB-LAB-223). Svs margin 0.1pt. **Return letter R3-B ADOPTED 10/28 (Will):** both Emp indexes <50 in two consecutive months ⇒ 1 → 2. ⚠️ POST-HOC, weak: 3 episodes 2021–26, 2 hit; lift ~1.4 inside 2024–25 (`domain/sources/2026-10-28_V3_RETURN_LETTER_BASE_RATES.md`). **Nov Mfg Emp 54.2 [ISM 12/1] ∧ Svs Emp 48.9 [ISM 12/3, −2.5, first <50 in three months]: Mfg ≥50, so November cannot start the count, 0 of 2;** earliest fire = Jan prints, early February 2027 (Dec can only start it). Oct Mfg 52.4 ∧ Svs 51.4 |

## § `status-rotated-20261217` — STATUS.md lines replaced at the 12/17 claims grade (verbatim from commit 24c92001ab vintage, original STATUS line number)

L2: **Last Updated:** 2026-12-13 20:48 ET *(PROME Monday-readiness sweep prome-d2f: inbox 3 + 9 → 0; **funding resolved, H.R. 1520 signed Sat 12/12, funded through 2027-03-19 (WALTER at whitehouse.gov, relayed): every CONDITIONAL row cleared**; **pre-print caveat for the 12/17 claims card written** (`docket/PREPRINT_CAVEAT_20261217_claims.md`; state UI intake outages MD/KS/NJ/WI, undercount 3,314 to 10,804 SA); WQ-884 A masked (1 → 0); no print since 12/10, no score move (24/80); KB-LAB-311 to 313)* · *Prior headers and their DETAIL sections → DETAIL § `status-rotated-20261213b`.*
L3: **Status:** 🟡 **LOW-HIRE IS BACK ON THE REVISED DATA; the freeze thesis stays stood down on its letter (v2 fired 11/6; no un-fire letter).** NFP Nov **−6K**, Sep rev **+3K**, Oct rev **+144K** (3-mo avg `141 / 3 = 47.0K`, BLS 12/4) · U-3 4.0% on LFPR 61.8% (89% of the unemployment drop is labor-force exit) · EPOP 59.3% · Claims **193K** (w/e Dec 5) / MA 191,750 · CC 1,661K (w/e Nov 28) · JOLTS Oct hires 5,365K / 3.4%, layoffs 1.0%, NET +163K · ISM Emp Mfg 54.2 / Svs 48.9. ⚠️ CES (hiring stalled) and CPS (EPOP flat, U-6 7.5%) disagree; recorded, not resolved.
L22: | 7 | UI exhaustion / CC grind | **1** ⚪ | ↓1 | 🛑 **STOOD DOWN 11/6 (was 2).** CC **1,661K** (w/e Nov 28, −51K SA; NSA +269.6K where factors expected +323.5K; w/e Nov 21 rev 1,712K) ⇒ <1,750K run **3**, record-only (12/10). Return letter: NONE, decided 10/21 (KB-LAB-218) |
L27: | 13 | Claims / shadow gap | **1** ⚪ | ↓1 | ✅ Graded 10/8: <200K ×4 ⇒ 2 → 1. **12/10: 193,000, band B, no action** — `<200,000` run **3**, record-only. **Return letter R13-c (adopted 10/21):** published 4-wk MA ≥ `1.15 ×` its prior-52-week min ⇒ 1 → 2 — **graded 12/10: `191,750 / 194,000 = 0.9884`, no action**; next min 191,750 ⇒ 220,512.5, `X ≥ 318,000` (12/17 card §5d). 230–250K single ⇒ → 3 (band C; higher assignment governs). >250K sustained → T-01 |
L41: | Initial claims (MA basis) | **193K / MA 191,750** [w/e Dec 5 · obs 2026-12-05 · DOL 2026-12-10] · window 202/191/181/193 | <230K drift · 230–250K accelerating (v13 → 3) · **>250K 4+wk = T-01** · 251–300K single = ARM T-01 · **>300K single = T-02** · R13-c MA ≥ 1.15 × 52-wk min ⇒ v13 → 2 | **Band B 12/10, no action** (no initial-claims week revised; ΔMA `(193,000 − 202,000)/4 = −2,250` = DOL, mechanical). Post-holiday rise `+12,000`, under the 15–19K of the 4 late-Thanksgiving years read; NSA `264,267 / 314,915 − 1 = −16.1%` on the comparable 2025 week. T-01 `250,000 − 191,750 = 58,250` away · T-02 `300,000 − 193,000 = 107,000` away. **Next (Thu 12/17, w/e Dec 12; funded, H.R. 1520 signed 12/12; ⚠️ PRE-PRINT CAVEAT `docket/PREPRINT_CAVEAT_20261217_claims.md`: four states' intake down, a band-A print carries it) `R` = 202,000 (w/e Nov 14) ⇒ `(X − 202,000)/4`; T-01 MA bound `X > 435,000`; the second week after a late Thanksgiving fell 11–16K in 4 of 4 years read, so a band-A print (≤185,000, a Kill B leg) is within reach.** RAW SA only |
L42: | Initial claims (bull) | `193,000 − 185,000 = 8,000` above | ≤185K ×5 = Kill B | **1 of 5, not advanced 12/10** (193,000, band B). ⚠️ The letter does not say whether a band-B print between legs resets the count (flagged to PROME 12/3 and 12/10, not decided); it decides the count at the next print ≤185,000 · LAB-22 ✅ TRUE at draw 4 |
L43: | Continuing claims | **1,661K** [w/e Nov 28 · obs 2026-11-28 · DOL 2026-12-10]; 4-wk MA 1,712,750; IUR 1.1%; w/e Nov 21 rev 1,730 → 1,712K | v7 drop needed <1,750K ×4 | ✅ MET 10/8; v7 at floor 1 since 11/6; **run 3, record-only** (`1,750,000 − 1,661,000 = 89,000` inside). Seasonal factors made the SA move four weeks running. A cost/duration gauge, not early warning |
L79: ## EXIT RULES · vintage sweep (C1) re-run 2026-12-13 20:48 ET: 4/4 rails re-read; NO input vintage rolled since 12/10 (no claims, CES, CPS or JOLTS print; FRED claims obs 2026-12-05 = STATUS, spine gate FRESH 20:44 ET); all four stamps stand as written 12/10 · prior sweep stamps verbatim → DETAIL § `status-rotated-20261213`, § `status-rotated-20261210`
L82: - **Kill B:** claims ≤185K ×5 clean sessions. **1 of 5, not advanced** (12/3: 181,000; 12/10: 193,000, band B). Reset rule unwritten (flagged to PROME 12/3 and 12/10).
L85: - **Break-confirm (bear):** claims >250K 4+wk (T-01) or LT-unemployed share >30%. 12/10: MA 191,750, `58,250` below; LT share 28.0% [Nov, BLS 12/4], `2.0pp` under 30%.
L96: | ✅ **Dec 10** · ✅ **Dec 11–12** · 📅 Thu Dec 17 08:30 · Fri Dec 18 10:00 | **claims w/e Dec 5 193,000, band B, no action, MA 191,750** · **CR expiry resolved: Senate passed H.R. 1520 82-14 Fri 12/11, signed Sat 12/12, funded through 2027-03-19 (whitehouse.gov notice read by WALTER, relayed); weekend gap only; CATALYSTS row pruned 12/13, successor 2027-03-19** · claims w/e Dec 12 (card frozen 12/10; ⚠️ pre-print caveat 12/13, state UI intake outages) · FL UR Nov (T-11) | KB-LAB-307, 308, 311, 312; CATALYSTS rows carry the letters |
L103: 0. ⏰ **ARMED FOR NEXT WAKE (2026-12-13 20:48 ET; the 12/10 text of this item verbatim → DETAIL § `status-rotated-20261213`):** ① **Thu 12/17 08:30 ET** claims off `docket/GRADING_CARD_20261217_claims.md` (funded; no release ⇒ UNKNOWN, card rolls forward). **Read `docket/PREPRINT_CAVEAT_20261217_claims.md` §3 FIRST** (state UI intake outages MD/KS/NJ/WI: DOL's text and state table for the nine states, Maryland's w/e Dec 5 revision, then the card; a band-A print carries the caveat, no attribution). Then build the w/e Dec 19 card (Thu 12/24 is Christmas Eve: check DOL's release day, never model it) and give it the caveat's mirror image (backdated catch-up inflating a print is not a layoff signal). ② **v2: WQ-833 KEPT AS IS 12/4 (stays fired, no un-fire letter).** Re-ask at the 2027-01-08 grade if October stays under +150K AND the three-month average under 100K: write that test into the December card. A re-arm or un-fire letter for v2 or v4/v6/v7 needs Will's word; Kill B's reset rule is unwritten (flagged 12/3 and 12/10; it decides the count at the next print ≤185,000). ③ Combination watch: update at every card, sweep and grade; scores nothing. ④ Client string `research-bot/1.0` only; a refusal is final for the session (WQ-723 A, WQ-735, WQ-897 A). **www.dol.gov is on the fleet stop list (CARL 12/10, browser-style name); my one ordinary logged try 2026-12-13 20:46 ET (`/ui/data.pdf`, `research-bot/1.0`) returned HTTP 200, the 12/10 release, sha256 `200151ff70864c30`: open again under WQ-897 A, told to PROME.** ⑤ ✅ **Funding resolved 12/12: H.R. 1520 signed, through 2027-03-19** (WALTER at whitehouse.gov, relayed; KB-LAB-311). CONDITIONAL cleared on claims 12/17, FL UR 12/18, JOLTS 1/5, NFP 1/8, ECI 1/29. Next deadline row 2027-03-19 (NOCARD). ⑥ NFP Dec Fri 2027-01-08: v17 re-solve, LAB-12 last draw, T-03 bar ≤58.9; card owed by ~1/1.
L112: **2026-12-13 20:48 ET — Nothing has printed since Thursday; the labor picture is unchanged (hiring stalled, layoffs low, score 24 of 80), and the government stays open, so this week's data arrive on schedule.** The stopgap was signed Saturday and funds most agencies to March 19, 2027 (White House notice, as read by WALTER), which clears the lapse risk I flagged on 12/10. ⚠️ The one thing to know before Thursday's 08:30 claims report: unemployment websites in Maryland, Kansas, New Jersey and Wisconsin were down or not taking new claims through at least Friday (state pages read by CYPHER 12/11), and those four states filed about 8% of the nation's claims in the same week last year. That can hold Thursday's number down by roughly 3,000 to 11,000 (25,750 if all nine states AP named were half-dark), which is about the size of the drop that would count toward my bullish "layoffs stay low" kill rule; I wrote before the print that such a low reading carries that caveat and that I will not attribute it either way.
L114: **Next — Thu 12/17 08:30 claims (pre-print caveat) · Fri 12/18 10:00 Florida November · Fri 2027-01-08 NFP December · 2027-03-19 next funding deadline.**

## § `status-rotated-20261218` — STATUS.md lines replaced at the 12/18 Florida grade (verbatim from commit ccd5499989 vintage, original STATUS line number)
L2: **Last Updated:** 2026-12-17 12:58 ET *(PROME wake prome-8fb, D:L1586: **claims w/e Dec 12 181,000, band A, a Kill B leg; no score move (24/80)**; MA 187,000, CC 1,683,000; state outage check done at DOL's state table; **the Kill B "reset rule" turned out to be in the original March letter ("5+ consecutive clean sessions"); options with Will**; w/e Dec 19 card frozen; inbox 1 + 11 → 0; KB-LAB-314 to 317)* · *Prior header verbatim → DETAIL § `status-rotated-20261217`.*
L43: | Continuing claims | **1,683K** [w/e Dec 5 · obs 2026-12-05 · DOL 2026-12-17]; 4-wk MA 1,683,500; IUR 1.1%; w/e Nov 28 rev 1,661 → 1,653K | v7 drop needed <1,750K ×4 | ✅ MET 10/8; v7 at floor 1 since 11/6; **run 4, record-only** (`1,750,000 − 1,683,000 = 67,000` inside). ⚠️ Texas CC −20.9% in w/e Dec 5; w/e Dec 12 is the first CC week inside the outages. A cost/duration gauge, not early warning |
L56: | FL UR | **4.3%** [Oct(p) · obs 2026-10-01 · BLS USDL-26-1713, 2026-11-20]; 5 straight declines, Oct −0.1 significant | >5.0% or 5th rise = T-11 | Not fired. `5.0 − 4.3 = 0.7pp` headroom. Metros Oct (NSA, 12/2): 12 flat to down (KB-LAB-296). Next: Nov print Fri 12/18. Full row → DETAIL § `status-rotated-20261203` L56 |
L79: ## EXIT RULES · vintage sweep (C1) re-run 2026-12-17 12:58 ET: 4/4 rails re-read; claims vintage rolled (DOL 12/17): Kill B and break-confirm re-stamped on 181,000 / MA 187,000; Kill A and v2 legs stand on BLS 12/4 and JOLTS 12/1 · prior sweep stamps verbatim → DETAIL § `status-rotated-20261217`, § `status-rotated-20261213`
L96: | ✅ **Dec 10 · Dec 11–12 · Dec 17** · 📅 Fri Dec 18 10:00 · **Thu Dec 24 08:30** (FRED calendar; could move to Wed 12/23) | claims w/e Dec 5 193,000 band B · funded through 2027-03-19 · **claims w/e Dec 12 181,000, band A, Kill B leg, MA 187,000** · FL UR Nov (T-11; not reachable from 4.3%) · claims w/e Dec 19 (card frozen 12/17; catch-up caveat on the card) | KB-LAB-307, 308, 311, 314 to 317; CATALYSTS rows carry the letters |
L97: | 📅 Tue 2027-01-05 · Tue 2027-01-05 · Tue 2027-01-05 · Thu 2027-01-07 · Thu 2027-01-07 · Fri 2027-01-08 · Fri 2027-03-19 | ISM Mfg Dec · JOLTS Nov · T-07 Dec · ISM Svs Dec (date CONFIRMED in ISM's Nov Services release, 12/3) · Challenger Dec (v5 cannot demote on it) · NFP Dec · next funding deadline | R3-B cannot fire on Dec (Nov Mfg 54.2 ≥50); earliest Jan prints, early February; the funding CONDITIONAL on JOLTS and NFP was cleared 12/13 (H.R. 1520 signed 12/12) |
L103: 0. ⏰ **ARMED FOR NEXT WAKE (2026-12-17 12:58 ET; the 12/13 text of this item verbatim → DETAIL § `status-rotated-20261217`):** ① **Fri 12/18 10:00 ET** BLS state employment, November: FL UR row and T-11 (not reachable: needs `>5.0%` from 4.3%, 0 rises in a row); can ride with the next wake. ② **Thu 12/24 08:30 ET** (check from Wed 12/23) claims off `docket/GRADING_CARD_20261224_claims.md`; read its §4 state-systems block FIRST, compare advance with advance (DOL 12/17: nine states 39,234; Texas 7,309). ③ **Kill B: apply Will's ruling when it comes** (options: 12/17 memo); until then record both counts and choose neither. ④ **v2: WQ-833 KEPT AS IS 12/4.** Re-ask at the 2027-01-08 grade if October stays under +150K AND the three-month average under 100K: write that test into the December card. A re-arm or un-fire letter needs Will's word. ⑤ JOLTS card freeze by 12/29, Challenger and ISM by 12/31, NFP Dec (Fri 2027-01-08: v17 re-solve, LAB-12 last draw, T-03 bar ≤58.9) by ~1/1. ⑥ Stellantis plant idling from Jan 4: possible temporary-layoff claims in w/e Jan 9 (print about 1/14); no worker count yet. ⑦ Combination watch: update at every card, sweep and grade; scores nothing. ⑧ Client string `research-bot/1.0` only. **www.dol.gov answered HTTP 200 on 12/13 and again 12/17 12:53 ET, so it is open under WQ-897 A**; one request per print is enough. Next funding deadline 2027-03-19.
L112: **2026-12-17 12:58 ET — New jobless claims fell back to 181,000, matching the lowest week since 1969, and the labor picture does not change: hiring stalled, layoffs low, score 24 of 80.** ⚠️ The number is softer evidence than it looks. Filings in Texas fell by half in one week, where a year ago the same week fell by a sixth, and reports put Texas's filing site among those knocked out; a hole that size is about as big as the gap between this print and my 185,000 line. I do not blame the outage, because the normal post-holiday drop also explains the week. The reading counts toward my "layoffs stay low, the bearish view is wrong" rule, as the first or second of five depending on a wording question now with Will; the rule cannot complete before January 7. **What I expect next:** another low print on 12/24, about 174,000 to 190,000; if it jumps instead, check Texas first, because late filings arriving all at once would look like layoffs and not be.
L114: **Next — Fri 12/18 10:00 Florida November · Thu 12/24 claims (check Wed 12/23) · Fri 2027-01-08 NFP December · 2027-03-19 next funding deadline.**

## `status-rotated-20261219` — rows replaced 2026-12-19 15:07 ET, verbatim

**Last Updated:** 2026-12-18 16:09 ET *(PROME wake prome-f62, calendar row 2026-12-18: **Florida unemployment November 4.1%, a significant −0.2; T-11 not fired; no score move (24/80)**; on the month the fall is jobs, not exit; **my continuing-claims outage note was one week late and is corrected**; inbox 1 + 3 → 0; KB-LAB-318 to 320)* · *Prior header verbatim → DETAIL § `status-rotated-20261218`.*

| 1 | WARN pipeline | **3** 🟠 | ↓5 | T-07 on LayoffAlert monthly [2ND] (revived 10/28, Will): **Nov '26 34,241 FINAL** (page 12/1), Oct 22,910; bar >50K. **Letter (WQ-764 A, Will 11/29):** drop to 2 if, for a WARN cohort ≥20,000 separations effective in one claims week (L-08), the initial-claims 4-week MA stays <225K through the sixth week after that week; a smaller cohort is state-level only. Dormant: no qualifying cohort since July (Oracle `800 / 197,000 = 0.4%`). Score 3. Full row → DETAIL § `status-rotated-20261203` L16b |

| WARN monthly (T-07) | **34,241** affected [Nov '26 **FINAL**, effective-date basis, 45 jurisdictions; LayoffAlert chart data, page updated 2026-12-01, read 12/3] `[2ND]`; Oct 22,910; Florida Nov 338 | completed month >50K affected = **T-07** → CARL, REGINALD (graded the following month) | Not fired · `50,000 − 34,241 = 15,759` below · December at the first boot of January · KB-LAB-293 |

## EXIT RULES · vintage sweep (C1) re-run 2026-12-18 16:09 ET: 4/4 rails re-read, no input vintage rolled since 12/17 (claims DOL 12/17; Kill A and v2 legs BLS 12/4 and JOLTS 12/1; no rail reads the Florida release) · prior sweep stamps verbatim → DETAIL § `status-rotated-20261218`, § `status-rotated-20261217`, § `status-rotated-20261213`

---

## status-rotated-20261223

*Rotated 2026-12-23 10:41 ET, verbatim: the STATUS header of 12/19 and pickup item 0 of 12/18.*

**Last Updated:** 2026-12-19 15:07 ET *(PROME wake prome-a33: **Kill B rule DRAFTED for Will, not installed** (`docket/DRAFT_KILL_B_RULE_20261219.md`, WQ-936); T-07 November revised by its source 34,241 → 35,142, not fired; no score move (24/80); inbox 1 + 1 → 0; KB-LAB-321, 322)* · *Prior header verbatim → DETAIL § `status-rotated-20261219`.*

0. ⏰ **ARMED FOR NEXT WAKE (2026-12-18 16:09 ET; the 12/17 text of this item verbatim → DETAIL § `status-rotated-20261218`):** ① ✅ **Florida November graded 12/18** (4.1%, T-11 not fired); next state print Tue 2027-01-26 10:00, can ride with a January wake. ② **Thu 12/24 08:30 ET** (check from Wed 12/23) claims off `docket/GRADING_CARD_20261224_claims.md`; read its §4 state-systems block FIRST, compare advance with advance (DOL 12/17: nine states 39,234; Texas 7,309). Then the addendum `docket/PREPRINT_CAVEAT_20261224_claims.md` (Texas dates from CYPHER; the CC note on card §5c is a week late). ③ **Kill B: the draft rule waits on Will** (`docket/DRAFT_KILL_B_RULE_20261219.md`). If he says it stands, encode it here, in `CATALYSTS.tsv` and NEXUS_BRIEF, and on 12/24 grade the week ended Dec 12 on its revised figure; until then record both counts and choose neither. ④ **v2: WQ-833 KEPT AS IS 12/4.** Re-ask at the 2027-01-08 grade if October stays under +150K AND the three-month average under 100K: write that test into the December card. A re-arm or un-fire letter needs Will's word. ⑤ JOLTS card freeze by 12/29, Challenger and ISM by 12/31, NFP Dec (Fri 2027-01-08: v17 re-solve, LAB-12 last draw, T-03 bar ≤58.9) by ~1/1. ⑥ Stellantis plant idling from Jan 4: possible temporary-layoff claims in w/e Jan 9 (print about 1/14); no worker count yet. ⑦ Combination watch: update at every card, sweep and grade; scores nothing. ⑧ Client string `research-bot/1.0` only. **www.dol.gov answered HTTP 200 on 12/13 and again 12/17 12:53 ET, so it is open under WQ-897 A**; one request per print is enough. Next funding deadline 2027-03-19.

*Rotated 2026-12-23 10:47 ET, verbatim: the Kill B exit-rule line replaced at the install.*

- **Kill B:** claims ≤185K ×5 clean sessions. **2 of 5 with no reset · 1 of 5 with a reset** (181,000 on 12/3 and 12/17, 193,000 between). Cannot fire before 1/7 (no reset) or 1/14 (reset). ⚠️ The March original read "consecutive clean" plus a WARN <200-active-notices leg; both were dropped 3/26 with no ruling found. **Will ruled 12/19 (WQ-945 B with bounded edits). Nothing installed yet:** amend `docket/DRAFT_KILL_B_RULE_20261219.md` and install at line 1723.
