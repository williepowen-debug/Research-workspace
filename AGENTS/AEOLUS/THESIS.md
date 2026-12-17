# AEOLUS — THESIS (per-channel transmission tables)

**Owner:** AEOLUS · The richness layer. STATUS.md carries the live reads + 5-pt handles; this file carries the full `stage → mechanism → state` transmission tables per channel.

> **Sync note (2026-11-23):** C2, C5 and C6 stage cells brought to STATUS of 11/23; fires and earlier levels kept as dated history. Current state lives in STATUS.
> **Sync note (2026-11-05):** C3, C4, C5 and C6 live cells refreshed to STATUS of 11/05. Older note below stands for C2 and the method changes.
> **Sync note (2026-10-10):** C2 and C3 rewritten for the El Niño winter (Will-ruled bands, KB-200); C4/C5/C6 stage-state cells refreshed to STATUS of 10/10; C5 flip cell now points to the charter letter (it still carried the retired 10-day clause). C1 refreshed 10/8. Prior C2/C3 text verbatim in git (`git log -p -- AGENTS/AEOLUS/THESIS.md`).

**Core thesis:** Climate and weather reprice markets through a small, fixed set of causal channels. The edge is positioning ahead of consensus on tradeable-horizon weather events (Tier 1) while a structural-climate backdrop (Tier 2) tells us which direction the slow drift runs. We win by keeping each channel *live and falsifiable*, not by forecasting weather better than NOAA.

---

## C1 — INSURANCE / REINSURANCE

**Line:** catastrophe losses → reinsurance rate-on-line ↑ → primary insurer solvency stress + coastal insurability collapse → repricing of (re)insurers, P&C carriers, coastal property.

| Stage | Mechanism | State (confirmed/open/falsified) |
|---|---|---|
| 1 | Active season / major landfall → insured losses spike | **open — the season's one test FAILED to fire it [graded 10/9, KB-189]:** Isaias landed near Destin 0130Z 10/10 as a **Cat 2 (90 kt)**, below the ≥96 kt major letter; post-landfall insured loss **$1–4.5bn** on four modelers (KB-210), no DR. ACE **18.63 = 16.91%** of the to-date normal [10/22 00Z]. Re-arms on the next Gulf/FL system; channel-kill leg resolves 11/30. *(Superseded 10/21: the 10/8 pre-landfall forecast text — KB-AEO-164.)* |
| 2 | Losses exceed cat budgets → reinsurance ROL ↑ at next renewal (Jan/Jun) | **falsified-direction** — soft market at the Jun-1 renewal. **Florida figure (ONE, reconciled with CORAL 10/8): Guy Carpenter −15/−20% risk-adjusted**; Citizens' own program −29% (net ROL 8.46% vs 11.95%, one program only). *(Superseded wording: "ROL DOWN 15-30% YoY" [6/28] — a three-publisher envelope, not a Florida number. KB-AEO-167.)* Cat-bond spread 4.57% [9/25], lowest since 2020 — still softening into Isaias (KB-AEO-166) |
| 3 | Higher ceded cost → primary insurer margin/solvency stress; some exit markets | open — soft market, no stress |
| 4 | Coastal insurability collapse → property values / mortgage availability hit | open → hand FL specifics to CORAL (FL stabilizing [6/28]) |

**Tradeable surface:** reinsurers, P&C insurers, coastal carriers. **Owner handoffs:** FL → CORAL; bank exposure → REGINALD; PE-insurance captive angle → SHADE.
**Bidirectional flip:** *bear-kill* = ACE <90% normal + no major US landfall by Nov 30; *bull-confirm* = ≥150% ACE with a major metro landfall.

## C2 — AGRICULTURE / FOOD

**Line:** El Niño drought/heat in the teleconnected crop regions → yield ↓ → grain prices + regional food CPI ↑ → import demand / fertilizer shift.
*RE-POINTED 2026-10-10 (Will-ruled bands, KB-200): the US summer crop is a CPI-bridge input with no reliable ENSO signal; the El Niño driver is the SOUTHERN-HEMISPHERE harvest.*

| Stage | Mechanism | State [2026-10-10] |
|---|---|---|
| 1 | Strong El Niño → DJF drought in the southern-Africa maize belt (and Aus Aug–Oct) | **open, forward** — El Niño historic-strength (ONI ASO +2.46; CPC 11/12: historic ~60% for OND/NDJ). SA corn ≤−15% in **5/6** strong harvests vs 1/17 neutral (KB-198). Rains Dec–Feb decide it |
| 2 | Production forecasts cut vs trailing 5-yr | **open** — USDA 11/10: SA corn **15.0 MMT = −8.65%** (from the 16.5 placeholder), Aus wheat **32.5 MMT = −5.98%**; neither at −15% (KB-273). SA CEC area −12.37% y/y [10/27]; first CEC forecast ~late Feb |
| 3 | Grain prices reprice | **moving, cause NOT El Niño** — FAO cereals **116.8, +12.5% y/y** [Oct] (Sept was 122.3 revised) while USDA raised Aus wheat; fertilizer/freight/war drivers are other desks' (KB-260) |
| 4 | Pass-through to food CPI / import bills | open → **CARL** (CPI instrument); southern Africa transmits mostly outside US tickers |

**Tradeable surface:** grain/oilseed futures, regional food importers, fertilizer — none chosen; **watch only** (TRADE.md #5). **Shared antecedent:** the ENSO root also drives C3 — count it once.
**Bidirectional flip (2026-27 season):** *bull-confirm* = **SA corn ≤13,958 kt** (Yellow, ≤−15% vs 16,421) on any WASDE/CEC read, or Aus ≤−15%. *bear-kill* = DJF ONI ≥1.5 **AND** SA corn still >13,958 kt at the **5/12/27 WASDE** **AND** Aus final >−15% — the teleconnection failed in the strongest event on record. **AEO-13 (65%)** prices the bull side. The 2026 US exit (either crop <55% G/E before 90% dented) is graded **NOT FIRED** (corn low 56%, KB-197).

## C3 — ENERGY DEMAND

**Line:** temperature extremes → power/heating demand → nat-gas / power price moves.
*RE-POINTED 2026-10-10 from summer heat to WINTER heating (Will-ruled band, KB-200). Summer has its own band since 2026-12-17: US 30-day cooling degree days, windows ending July 15 to August 31, +10/+15/+20% (charter § THRESHOLDS; WQ-924 A).*

| Stage | Mechanism | State [2026-10-10] |
|---|---|---|
| 1 | Polar vortex / cold (winter) or heat dome (summer) → demand spike | **winter watch:** vortex reversed briefly 11/05–11 (low −2.71) and has rebuilt to +23.22 [11/23] (KB-286/309). Any reversal is step one only: persistence, downward coupling and regional surface cold are still needed. **Summer CLOSED**: 4 PJM emergencies in 2026, all closed |
| 2 | 30-day HDD vs 1991-2020 breaches the band (MidAtl/ENC, DJF windows) | **out of window to 12/30** — strong-El-Niño composite: DJF HDD **5/5 below normal** (MidAtl median −11.9%), **0/5** with a ≥+10% window; official forecasts −4 to −7% vs 1981–2010 (CPC 11/19, KB-317; KB-195/196) |
| 3 | Nat-gas / power reprice | open → **BRENT** (Dec NGZ26 $2.96, 11/05 ~10:02 ET intraday, not a settle) · **WATT** (PJM) |

**Tradeable surface:** nat gas, power, utilities — **BRENT/WATT price it; AEOLUS supplies the weather base rate** (TRADE.md #3, watch). **Owner handoff:** energy pricing → BRENT; geopolitical energy → HAWK.
**Bidirectional flip (winter, registered):** *bull-confirm* = any DJF 30-day **MidAtl or ENC HDD ≥0%** vs 1991-2020 (Yellow; ≥+10% Orange, ≥+20% Red) — the mild call failing; *bear-kill* = **both legs <0% for 4+ sessions** — the mild winter confirmed, the channel benign. ⚠️ n=5; 2009-10 (ONI +1.47) ran cold; Nov–Dec does not discriminate.

## C4 — PROPERTY / PHYSICAL ASSETS

**Line:** chronic peril (SLR, wildfire, flood, repeat hurricane) → insurability loss + property-value impairment → mortgage/CRE/muni collateral & credit risk → repricing of peril-exposed regional banks, REITs, munis.
*Promoted Tier-2 → core 2026-06-28. The deepest systemic link — plugs climate into the operation's core credit chain.*

| Stage | Mechanism | State (confirmed/open/falsified) |
|---|---|---|
| 1 | Peril trend/event (wildfire acreage, flood, SLR, repeat landfall) → physical-risk repricing of a region | **open** [11/05] — wildfire PL 1, NIFC November normal; **Isaias** industry $1–4.5bn, below the >$10B leg; record Florida tides, the Palm Beach rain and the live November floods in FL and CA are not band inputs (KB-216, KB-242, KB-318) |
| 2 | Insurers raise rates / non-renew / exit → insurability gap | **open, soft market** [10/10] — Gallagher Re: Isaias won't meaningfully move Jan-1; CA non-renewals censored by moratorium (KB-130); FL losses inside Citizens' ~$0.84B retention (CORAL, KB-194) |
| 3 | Uninsurable/underinsured property → value impairment + financing harder | open — CA the watch zone |
| 4 | Collateral impairment → mortgage/CRE/muni credit risk → bank/REIT/muni repricing | open → REGINALD/CREED (CORAL if FL) |

**Tradeable surface:** peril-exposed regional banks, REITs, munis. **Owner handoffs:** FL → CORAL; bank exposure → REGINALD; CRE/CMBS → CREED. **Links to C1** (insurability is the shared hinge — count the shared root once).
**Bidirectional flip:** *bear-kill* = reinsurer cat-loss tally (Gallagher Re/Munich Re) <110% of 10-yr avg AND non-renewal rates stable for 2+ quarters; *bull-confirm* = accelerating non-renewals (+40% YoY / carrier exit) with measurable property-value declines in peril zones. *(NOAA NCEI billion-$ DB discontinued 2025 — use reinsurer tallies; LESSON L-05.)*

## C5 — SUPPLY CHAIN / LOGISTICS

**Line:** drought / low-water / storms → chokepoint capacity cut + freight disruption → shipping-rate spike + goods delays → goods-price pass-through → goods CPI.
*Promoted Tier-2 → core 2026-06-28. Most event-driven/tradeable of the structural channels (Panama 2023–24 was a real repricing event).*

| Stage | Mechanism | State |
|---|---|---|
| 1 | Hydrological/storm event (Panama drought, Rhine/Mississippi low water, port storm) | 🟠 **CURRENT [11/23]: Rhine RECOVERED** (Kaub 180.1, Duisburg 413.0 cm [11/21]); Mississippi FORECAST to fall (Memphis −7.8 ft by 12/21, levels only); Panama eased. *History:* **fired** 11/04–11/12 windows, Kaub ≤40 AND Duisburg ≤180 from complete days 11/02–04, exited with the window ending 11/13 (KB-237, KB-279). Danube above LKV at the five gauges read 11/05. European basin root, not ENSO |
| 2 | Chokepoint capacity cut (draft restrictions, transit caps) or route closure | **CURRENT: not binding** (Contargo page of 11/19: no tier from 11/21; Panama 50.0 ft). *History [11/05]:* Contargo's obligation had ended at all four gauges but it still tried to move containers; Upper Rhine loads limited through 10/30, no tonnage (KB-249). Panama draft 49.0 ft, Gatún 87.08 ft [11/04] |
| 3 | Freight rates spike + delivery delays | **CURRENT: no river surcharge; St. Louis barge 529.7% = 1.06 times its same-week 5-yr mean [11/17] (KB-324).** *History [11/05], operator surcharges only:* Contargo €1,075/20′ at Kaub (saturated at ≤40 cm), Ruhrort €335 [11/05]; Lower Rhine rates flat on thin trade to 10/30; CBS Q3 not printed; **no cargo evidence for 11/02–05** (KB-249); no liquid instrument (TRADE.md #2) |
| 4 | Goods-price pass-through → goods CPI | open → **CARL** (repointed 7/31); HENRY (macro velocity). ⚠️ Stage 4 has never confirmed in this channel's life — the pass-through leg is the standing gap, not the peril leg |

**Tradeable surface:** shipping/freight names, goods-CPI-sensitive trades. **Owner handoffs:** goods/food-CPI → **CARL** (repointed from MARCO 2026-07-31 — MARCO holds no CPI transmission instrument after 3 pre-registered nulls; the food leg transferred MARCO→CARL Jan-2026); macro pass-through → HENRY.
**Bidirectional flip — RE-SPECIFIED 2026-08-21. C5 has TWO independent chokepoint systems and the old flip could only grade ONE of them.**

> 🔴 **The defect, stated plainly because it is the same class I fixed on 8/13 one level up.** The superseded flip was *"bear-kill = chokepoints at normal capacity (Panama ≥32 transits) AND freight index normalized for 3+ sessions; bull-confirm = sustained draft restrictions (≤22 transits) with a freight-rate spike"* — **entirely Panama-keyed.** C5 has scored **4 (RED) since 8/03 on European-river evidence**, and *neither* branch of its own written flip test mentions a river. **The channel could not have been killed or confirmed by its own falsifier while it was firing.** On 8/13 I fixed a C5 *upgrade* trigger that named a station and no level; this is the same failure at the *flip* layer, and I did not look one line further down. **A registered gate with no instrument behind it — third instance (ACE, Duisburg, this).**
> ⚠️ **Correcting DAEDALUS PR#4 ACTION 2 on the pointer:** it reported `:80` as "still publishes the RETIRED C5 trigger (superseded 8/13 by Kaub≤25∧Duisburg≤153×10d)." **It does not — the string "Duisburg" appears nowhere in `THESIS.md`.** The retired trigger lived in `CLAUDE.md` and was replaced there. The line was stale in a **different and worse** way than reported, and the finding survives the corrected pointer.

| Leg | *bear-kill* (channel dies) | *bull-confirm* (channel fires) |
|---|---|---|
| **European rivers** (Rhine/Danube — recovered since 11/13) | **Kaub daily mean back above `GlW` 78 cm for 10 consecutive days** AND Rhine spot freight back under €40/t — ⚠️ **NOT GRADEABLE as written:** no free €/t source exists (`rhine_freight_eur_t` never created) and WSV `GlW` reads 77.0. Kept as written by Will 2026-12-10 16:46 ET (WQ-892 A, 'go with your rec'; KB-AEO-390) | **the charter's C5 →5 trigger** — Kaub ≤40 AND Duisburg-Ruhrort ≤180 on the **3 most recent complete days** (re-keyed from 25/153 on 2026-10-31, WQ-562; the 10-day clause was retired 8/21; read the letter in `CLAUDE.md`, never this cell). FIRED 9/28 under 25/153, exited 10/22; NOT MET on the new key at encoding |
| **Panama** (dormant leg) | transits ≥32/day sustained AND no draft restriction | binding draft/transit restriction, ≤22 transits/day, with a freight-rate spike |
| **Freight pass-through** — ⛔ **KILL SIDE RETIRED 2026-12-10** (Will 15:46 ET, verbatim *"ok do all of this in order pelase"*, on AEOLUS's recommendation; DAEDALUS L5 confirm-read item): the goods-CPI instrument is CARL's and was never measurable here, so the kill could only read UNKNOWN. Prior text verbatim in KB-AEO-384 | — (retired) | a measured river-attributable goods-CPI contribution at CARL (unchanged; CARL's to report) |

**Grade the legs separately and do NOT average them.** Both chokepoint systems can be benign while the channel still fires on the third leg, and the current state is the reverse: **peril confirmed hard, pass-through never confirmed once.** ⚠️ **Use UNROUNDED daily means** — `water/workbook/SERIES.tsv` rounds to whole cm and a true mean of 25.4 rounds to 25.

## C6 — WATER SCARCITY / ALLOCATION

**Line:** reservoir depletion + snowpack/aquifer decline → Reclamation shortage-tier / compact-guideline **decision** → mandatory delivery cuts + hydropower generation loss → repricing of ag allocations, SW municipal supply, industrial (data-center) siting, and the ag-lending / muni credit that sits on them.
*Promoted Tier-2 → core 2026-08-03 by Will (via WALTER 7/28). The channel that behaves like a policy meeting, not a weather condition — dated instruments, not the word "drought." Discriminator + kill rules in CLAUDE.md §THE CHANNELS.*

| Stage | Mechanism | State (confirmed/open/falsified) |
|---|---|---|
| 1 | Reservoir/snowpack/aquifer decline vs the level that triggers an allocation decision | 🔴 **CONFIRMED AND THROUGH THE THRESHOLD.** **Powell broke its all-time record low 2026-08-15** (3,519.91 vs 3,519.92 ft set 2023-04-13). **Current: Powell 3,541.92, Mead 1,041.88 [12/16]; December study: first month-end under 1,035 is April 2027, low 1,017.06 (KB-421)** **Earlier: Powell 3,540.62 [11/19], Mead 1,041.33 [11/22] (physical band ORANGE); November 24MS min 1,014.00 in July 2027, below 1,035 from March 2027 (KB-280).** *Prior [11/04]: Powell 3,535.89, Mead 1,039.29 ft. Prior [10/20]: Powell 3,520.77 ft* (10.77 ft above the ROD's 3,510 protection line; ≥3,520 on 10/16–20 with releases flat — driver unverified) · **Mead 1,037.18 ft** (2.18 ft above the binding Hoover 1,035 line, falling ~0.06 ft/day). **The October 2026 Most Probable 24-Month Study (6 maf) puts Mead below 1,035 from November (1,033.97) and at a 12-month low of 1,007.73 ft in July 2027** (KB-212). *(Superseded 10/21, DAEDALUS refresh item 1: the 8/26 levels and the 'fallen every day since' narrative.)* [USBR 919/49 + 921/49 + 24Month_10_6.pdf, primary] |
| 2 | Instrument/decision milestone (shortage-tier declaration, compact/guideline EIS→ROD) | 🟡 **Milestone band YELLOW on the letter since 11/02** (KB-238). ✅ **ROD signed 2026-08-21** — ⚠️ **but the 2027-28 Guidelines take effect only on Secretary execution AND executed Lower Basin implementing + parallel agreements (§3/§5.9); no 10/01 date exists in the text and execution is UNVERIFIED** (KB-185); **UNSIGNED at 11/23 (KB-307); MWD vote 12/08; agreement band Orange from 12/02.** *10/10 search: unsigned on every primary read; Arizona legislature must approve; Jan 1, 2027 deadline (secondary); *Nevada v. Burgum* seeks vacatur* (KB-202/203). Unexecuted ⇒ §5.3.A.3 *"the Secretary shall determine"* |
| 3 | Mandatory delivery cuts + hydropower loss reprice ag/municipal/industrial water | 🔴 **NOW SCHEDULED, NOT MODELLED.** The ROD cuts the Lower Basin **1.25 maf in EACH of 2027 and 2028 — AZ 760 kaf · CA 440 · NV 50** (verbatim). ⚠️ **FOUR NUMBERS, FOUR JOBS — do not collapse them:** **1.25 maf** = the binding scheduled cut · **3.6 maf** (AZ 1.96 / CA 0.90 / NV 0.21) = the Preferred Alternative's *modelled maximum*, a tail across futures, real but not a schedule · **"up to 3.0 maf"** = the *operational sideboard* for Hoover critical-infrastructure protection · **1.5 maf** = a distribution-**METHOD** breakpoint, not a volume. 🔑 **And the ROD states the modelled assumptions do NOT bind operations** — *"the assumptions… do not limit future agreements, nor do they preclude or predetermine other legally permissible applications"* — so the matrix was never the referent for an operating-year cut (KB-085). ⚠️ **If the Lower Basin implementing agreements go unexecuted, the ROD's default is apportionment by the Law of the River — i.e. BY PRIORITY**, shielding CA's senior rights and concentrating the cut on AZ's junior CAP. **That clause carries an apparent erratum** (the same provision appears twice with opposite negation) — KB-087, route with the caveat attached. |
| 4 | Pass-through to ag prices / SW muni fiscal / data-center siting / ag-lending + muni credit | open → WATT (hydro), CARL/MARCO (ag & SW municipal), VULCAN (data-center water), REGINALD/CREED (credit) |

**Tradeable surface:** hydro-exposed utilities, SW munis, ag-water names, data-center siting. **Owner handoffs:** hydro gen → WATT; ag/food + SW municipal → CARL/MARCO; data-center water (3rd AI-capex constraint after credit + power) → VULCAN; ag-lending/muni credit → REGINALD/CREED; **FL water stays CORAL** (not imported here).
**Shared antecedent:** El Niño drives C6 (Western hydrology) alongside C2/C3/C5 — but the European-autumn/Rhine teleconnection is weak/contested; do NOT weld C5-Rhine to the same ENSO root as C6-Colorado. Count roots per basin.
**Bidirectional flip — instruments named 2026-08-21** *(the old text said "reservoirs recover above tier thresholds," which stopped being gradeable when the 8/12 Will-ruled re-key moved the binding metric off shortage tiers and onto **Hoover at Mead 1,035 ft**)*:
- *bear-kill* = **Mead sustained ≥1,045 ft for 5 consecutive daily prints** (10 ft of margin, the Yellow band) **AND** the **Most Probable 24-Month Study projecting no breach of 1,035 ft within the succeeding 12 months**.
> 🔴 **RE-SPECIFIED 2026-08-27 — the previous second leg died the moment the ROD was read.** It required *"a signed ROD whose adopted alternative is identified **from the EIS matrix**."* **The ROD adopts NO alternative** — it adopts a *Decision Framework* (a process) *based upon* the Preferred Alternative, and explicitly disclaims the modelled assumptions as limits on operations. **The leg asked the document for a thing it does not contain, so it could never have been graded** — the eighth dead gate found since 8/13, and the second whose defect was a wrong premise rather than a wrong level. Replaced with an instrument that exists and prints monthly.
- *bull-confirm* = **Mead at/below 1,035 ft** OR a **Tier-2/3 shortage declaration** OR **the Lower Basin agreement unexecuted at 2027-01-01 (§5.3.A.3) or a court vacating/enjoining the ROD** (milestone band re-keyed 10/10, KB-205; the old "12/31/2026 with no successor regime" leg is spent — the ROD exists) (governance vacuum — a missed deadline is itself the event).
- ⚠️ **Powell is NOT a flip instrument.** It broke its record on 8/15, which confirms *stage 1* — but Powell and Mead are **one coupled system with a lag** (Powell's releases are what refill Mead), so grading both would count one root twice. **Powell leads; Mead binds.** The leading indicator is **USGS Lees Ferry (09380000) discharge**, which measures the input rather than the stock.
- ⚠️ **The ROD adopts NO alternative** (re-spec 8/27 above) — **never grade it by naming an adopted EIS alternative.** Grade operations against the Decision Framework's instruments: the scheduled 1.25 maf cut, the 24-Month Study path, and the Guidelines' consultation lines (C6 leg 2). The alternatives matrix is a MAGNITUDE reference only (the Preferred Alternative's modelled maximum), never a referent; trade-press figures understated it by **2.0–4.2×** (KB-060 CORRECTED → KB-063). *(Superseded 10/21, DAEDALUS refresh item 1: 'Grade the ROD against the alternatives MATRIX, naming which alternative it adopts' — that instruction contradicted the 8/27 correction directly above it.)*

---

## TIER-2 BACKDROP (structural, multi-year — slow thesis, tested by Tier-1 events)
- **Insurance retreat** (validates C1 structurally): carriers exiting CA/FL/Gulf markets.
- **Sea-level rise / chronic flood** (feeds C4): coastal property + muni credit.
- **Aquifer depletion** (feeds C6, and C2): Ogallala/High Plains — decades-horizon, carried as a watch-note with the horizon stated; not a score-mover until it reaches an acreage/cost/water-rights-pricing decision. *(Chronic drought / water stress / Colorado River graduated to core C6 2026-08-03.)*
- **Climate migration** (→ MARCO): population shifts repricing regional housing/labor.

EXPECTED_SIGNALS discipline: if the structural thesis holds, these should appear in Tier-1 events over time — their *absence* is data against the backdrop.

---

## CHANNEL ROSTER NOTE
Six channels **core**: C1–C3 (2026-06-28), C4/C5 promoted from Tier-2 by Will 2026-06-28, **C6 water scarcity/allocation promoted from Tier-2 by Will 2026-08-03** (assigned via WALTER 7/28; cleared the #1-guard empty-channel test because a standing live read exists — Powell/Mead vs shortage tier + the Colorado River guideline calendar). Any *new* channel beyond C6 must be added deliberately — by an explicit promotion decision, never by drift (PAT-018). Candidate future lines if ever needed: tourism/coastal-recreation weather, labor-productivity heat effects. **C6 standalone-agent promotion trigger** (WALTER): sustained ~6 weeks OR the AI-water join producing its own dispatches → DAEDALUS maturity review, Will-gated.
