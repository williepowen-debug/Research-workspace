# FERT — Status

**Domain:** Fertilizer supply/price/policy → food-CPI transmission → CF Industries positioning
**Class:** Market domain — EVENT-DRIVEN SPECIALIST (wakes on named triggers; no standing daily desk)
**Last real data refresh:** 2026-12-10 10:47 ET (housekeeping session in FERT's own window, Will's word): **USDA ERS farm income, December 2 release** loaded into `data/FARM_ECONOMICS.tsv` (2026F net farm income $143.58B, −9.3% vs the September forecast; fertilizer spend $39.92B, +16.3% y/y; `KB-FERT-180`, PRIMARY). Prior: 2026-12-10 09:05 ET (due-row wake D:L1102: T3 graded, `KB-FERT-178`; NFL to 12/15, `KB-FERT-179`). History: `archive/STATUS_rotated_2026-12-10.md` (prior file at 210c762d2c). **Last price refresh:** DTN retail 2026-12-09 (next 12/16); AFC w/e 04.12 (published 12/06–12/07); Green Markets headlines 12/04; Pink Sheet 12/02 (next 1/05/27); ERS farm income 12/02 (next 2/04/27).
**Session wall clock:** 2026-12-10 09:24 Thursday (boot.py). Housekeeping session in FERT's own window (Claude Code, Opus 5.5, Will's launch): inbox drained (DAEDALUS confirm-read), farm-economics refresh, FLOW re-cut, KB group labels, STATUS and TRIGGERS rotation. Prior session: 2026-12-10 09:03 Thursday (due-row wake D:L1102, PROME prome-82).
**Situation Tier:** 🟠 ELEVATED (phosphate retail level). **Retail MAP $1,003 / DAP $946 [DTN 12/09, wk Nov 30–Dec 4]:** GATE-FERT-G5 FIRED 11/25, state ABOVE; next read 12/16. **November food at home +0.648% m/m SA** (second month at or above +0.4): the transmission question stays OPEN and its new close window is Will's (WQ-879). India's NFL urea tender now closes **12/15 11:00 IST**; urea softening into it, AFC expects an L1 about $360/mt CFR (expectation). Phosphate wholesale and sulfur softening; ammonia firm. G3 NOT FIRED. A federal funding lapse from 12/12 would hold ERS 12/23 and the December CPI 1/13/27 (both CONDITIONAL).
---

## Price Panel — benchmark-split (never one row called "urea")

| Benchmark (full name) | Unit | Level | As-of | Source authority |
|---|---|---|---|---|
| DTN retail urea, US national avg | **$/ton** | **$655** (−$1 w/w; +12% YoY) | data wk Nov 30–Dec 4 2026 | PRIMARY-publisher — DTN 12/09/26 `KB-FERT-172` |
| NOLA granular urea barge FOB | **$/st** | **$395–405, "traded at a low of"** [Green Markets 12/04 headline; 11/25 $410–420]. Intermittent headline levels, not a weekly series. ⚠️ AFC "PMT equivalent" NOLA quotes are AFC's basis and unit, **not** this $/st FOB benchmark. 🧊 Advanced Turf = FROZEN 8/7 vintage | 12/04/26 | MIRROR headline — Green Markets `KB-FERT-167` |
| India CFR, **lowest OFFER per coast** | **$/mt CFR** | Last tender (IPL 1.7 Mt, closed 10/07): **$352.10 east / $356.25 west**, ~410,000 t secured, awarded CFR NOT STATED (`KB-FERT-080`). **Next tender: NFL/UREA/2026-27/02, 1.5 Mt (0.7 East, 0.8 West), issued 11/27; closes 12/15 11:00 IST after two corrigenda; validity 12/28, shipment by 2/07/27** (PRIMARY, `KB-FERT-161`, `KB-FERT-171`, `KB-FERT-179`). No offer opened yet. AFC expects L1 about $360 (not a bid) | offers 10/07/26 · corrigendum 12/09/26 | MIRROR (offers) · PRIMARY (tender) |
| World Bank Pink Sheet urea, **prill spot FOB Middle East** (series name "Urea, E. Europe") | **$/mt** | **$414.4** (Nov) ← $420.0 (Oct) ← $407.5 (Sep) ← $390.0 (Aug) ← **$856.9** (Apr) | monthly, Nov 2026 | PRIMARY — Pink Sheet 12/02/26 `KB-FERT-166` |
| Urea FOB **Egypt** granular · **Indonesia** granular · **Iran** (AFC weekly) | **$/mt** | Egypt **$480–500** [w/e 27.11, not re-quoted] · Indonesia (tender, cargo to Australia) **$407.50** · Iran about **$335** nominal (about 5 of 8.5 Mt/yr capacity idled by winter gas) | w/e 04.12/26 | MIRROR — AFC `KB-FERT-173` |
| Urea **CFR Brazil** granular · China **granular** FOB · China **prilled** FOB (AFC) | **$/mt** | Brazil **low $440s** CFR (from about $455) · China granular **$400–405** FOB (from $410–415) · China prilled **$340–350** FOB, about **$334–335** into a separate 30,000 t Indian tender | w/e 04.12/26 | MIRROR — AFC `KB-FERT-173` |
| Brazil **MAP** CFR · India **DAP** CFR · Argentina **MAP** CFR (AFC weekly) | **$/mt** | Brazil MAP **$830–850** · India DAP **about $880** · Argentina MAP about **$850**; AFC: 'softening', 'increasing downward price pressure' | w/e 04.12/26 | MIRROR — AFC `KB-FERT-174` |
| DTN retail **DAP**, US national avg | **$/ton** | **$946** (−$2 w/w; +3% YoY) | data wk Nov 30–Dec 4 2026 | PRIMARY-publisher — DTN 12/09/26 |
| DTN retail **MAP**, US national avg | **$/ton** | **$1,003** (−$1 w/w; +9% YoY) — **G5 FIRED 11/25, state ABOVE 12/09** | data wk Nov 30–Dec 4 2026 | PRIMARY-publisher — DTN 12/09/26 |
| DTN retail **potash**, US national avg *(triage-depth row)* | **$/ton** | **$507** (+4% YoY) | data wk Nov 30–Dec 4 2026 | PRIMARY-publisher — DTN 12/09/26 |
| DTN retail **anhydrous** | $/ton | **$1,011** (−$2 w/w; +17% YoY) | data wk Nov 30–Dec 4 2026 | PRIMARY-publisher — DTN 12/09/26 |
| DTN retail UAN28 / UAN32 / 10-34-0 | $/ton | **$427** / **$484** / **$704** | data wk Nov 30–Dec 4 2026 | PRIMARY-publisher — DTN 12/09/26 |
| NOLA **DAP** barge FOB · NOLA **MAP** barge | $/st | DAP **about $755** (−$22–23) · MAP **$800 offered** Dec–Jan, bids about $785 (Mosaic business $820) [AFC w/e 27.11]. 🧊 Advanced Turf weekly series FROZEN 8/7, no free successor | 11/27/26 | MIRROR — AFC `KB-FERT-163` |
| Pink Sheet **DAP**, spot FOB US Gulf | $/mt | **$779.8** (Nov) ← $803.1 (Oct) ← $800.6 (Sep) | Nov 2026 | PRIMARY — Pink Sheet 12/02/26 |
| Pink Sheet **TSP**, spot import US Gulf · NOLA **TSP** barge | $/mt · $/st | **$675.6** (Nov) ← $692.0 (Oct) · NOLA TSP **$650–660/st FOB** [Green Markets 12/04, "softened"; 11/25 $665] | Nov · 12/04 | PRIMARY · MIRROR `KB-FERT-167` |
| Pink Sheet **phosphate rock**, FOB North Africa | $/mt | **$130.0** (Nov) ← $170.0 (Oct = Sep = Aug = Jul) ← $156.9 (Jun) ← $152.5 flat 30 mo (`KB-FERT-110`). ⚠️ −$40 in one month, one source, no footnote; January edition is the check | Nov 2026 | PRIMARY — Pink Sheet 12/02/26 `KB-FERT-166` |
| **Tampa molten sulfur**, quarterly contract *(phosphate cost input, `VX-FERT-09`, watch-only)* | **$/long ton** | **$615** (Q4, −$90; "continued" per Green Markets 11/25) ← $705 (Q3). ⚠️ Mosaic guides Q4 realized $800–850/ton | Q4 2026 | two-sourced (`KB-FERT-123`, `KB-FERT-151`) |
| **Middle East sulfur**, monthly FOB *(different benchmark and unit from Tampa; never compare levels)* | $/mt FOB | QatarEnergy December **$570** (−$165) · Kuwait (KPC) **$530** (−$190) | Dec 2026 | MIRROR — AFC w/e 04.12 `KB-FERT-174` |
| Pink Sheet **potassium chloride**, granular CFR Brazil *(triage-depth row)* | $/mt | **$354.3** (Nov) | Nov 2026 | PRIMARY — Pink Sheet 12/02/26 `KB-FERT-169` |
| **Tampa ammonia**, monthly contract | $/mt CFR | **$690** (December, +$50; Yara–Mosaic) ← $640 working value (November); NW Europe $800–850/mt CFR duty paid [AFC w/e 04.12] | Dec 2026 | two MIRRORs — AFC `KB-FERT-162`/`173` + Green Markets 12/04 `KB-FERT-167`; settlement document not read |

⚠️ **Cross-benchmark spreads are real, not error.** DTN retail urea **$655/ton** vs NOLA barge low **$395–405/st** vs Pink Sheet Middle East prill **$414.4/mt** — same nutrient, three instruments, ~$240–260 apart. The March desk's gate died on exactly this. **DTN retail lags international by weeks.**

---

## Registered Gates (both watch-only; no capital path)

**GATE-FERT-G5 — 🔴 FIRED 2026-11-25; state ABOVE the line at the 2026-12-09 read (print 17).** Letter (home = `workbook/TRIGGERS.tsv` **T4**): *DTN retail **DAP OR MAP > $1,000/ton***, US national average as printed, strictly greater at whole-dollar precision (WQ-351). DTN 12/09 (data wk Nov 30–Dec 4), first-party: **MAP $1,003** (−$1, $3 over), DAP $946 ($54 under). `KB-FERT-172`; working in `workbook/GATE_GRADES.md`. ⛔ Never Pink Sheet $/mt, never NOLA $/st. **Fire-once clause RULED 2026-12-05 (WQ-834 A)**, full text at the T4 letter: a print at or below $1,000 does not un-fire it; re-arms only on Will's word. Consequence done 11/25 (CARL, HENRY cc, PROME); not re-sent. Watch-only: **no capital path; any threshold move is Will's.** **Grade for PROME's GATES mirror (review_by 12/09): FIRED, state ABOVE ($1,003, DTN 12/09). Next owner state read: 12/16 DTN.**

**GATE-FERT-G3 — NOT FIRED (both legs; 9th re-read 2026-12-09, on review_by 12/09; next 12/16, T10).** Letter: *China 2026 urea export quota revised **DOWN**, OR a guidance floor reimposed **ABOVE prevailing intl FOB***. **Leg 1:** no downward revision found; AFC w/e 04.12 asks only whether China will release an ADDITIONAL quota before India's tender (an up move cannot fire leg 1); Jan–Oct exports **4.92 Mt** (AFC w/e 20.11, `KB-FERT-157`). "3.3 Mt" = China's urea **IMPORT** quota (`KB-FERT-117`). **Leg 2:** no floor reimposition found; China prilled $340–350/mt FOB, about $334–335 into a separate Indian tender, granular $400–405 [AFC w/e 04.12]. `KB-FERT-176`. ⚠️ Absence rests on free sources. **WQ-834 A RULED 2026-12-05:** definition pointer and leg 1 wording approved as FERT proposed (letter home is the GATES cell; returned to PROME 12/05); **leg 2 HELD.** **Floor-setting date: INFERRED June 2026** on one MIRROR (`KB-FERT-176`; full reasoning in `archive/STATUS_rotated_2026-12-10.md`); not settled, so leg 2 stays with Will (WQ-872: kept as is 12/09). ⛔ The $660 floor was lifted in early June; never a live constraint. **Grade for PROME's GATES mirror (review_by 12/09): NOT FIRED, both legs.** Working → `workbook/GATE_GRADES.md` § G3.

---

## Live Vectors

| # | Vector | Live read (dated) | State | Score /5 | Independence | Next re-read |
|---|---|---|---|---|---|---|
| 1 | **China export regime** | Jan–Oct exports **4.92 Mt**, highest for the period since 2016 [AFC w/e 20.11, MIRROR, `KB-FERT-157`]. Floors **not binding**: prilled $334–350/mt FOB, granular $400–405 [AFC w/e 04.12]; 500,000–600,000 t granular at Chinese ports; market asks whether China releases MORE quota before India's tender. G3 9th re-read NOT FIRED (`KB-FERT-176`). Fire path (AFC 10/12, conditional): a domestic urea price rise "could prompt renewed intervention" | 🟢→🟡 supply RETURNED and large | **1** | High | **every wake** (T10 → 12/16) |
| 2 | **Phosphate tight leg** | Retail DAP **$946** / MAP **$1,003** [DTN 12/09, wk Nov 30–Dec 4], both −$1 to −$2 w/w — **G5 FIRED 11/25, state ABOVE** (third read above $1,000). **Wholesale and inputs softening:** AFC w/e 04.12 processed phosphates 'softening', India DAP about $880/mt CFR, Brazil MAP $830–850/mt CFR; Middle East December sulfur cut **$165–190/mt** (Qatar $570, Kuwait $530 FOB) (`KB-FERT-174`); NOLA DAP barge about $755/st [AFC w/e 27.11]; Pink Sheet rock **$130.0/mt Nov** (from $170.0; ⚠️ single source), Pink Sheet DAP $779.8, NOLA TSP $650–660/st (`KB-FERT-166/167`). **Supply exits persist:** Nutrien White Springs shuts Q2 2027 (`KB-FERT-154`); Mosaic curtailments and South Fort Meade suspended; older exit relays in the archive | 🔴 RED on its own band (VX-02 >1000) *(retail level)* — wholesale and root softening | **3** — HELD: no written rule moves the score | Med | T4 **12/16** · T11 **1/05/27** · T12 **12/31** |
| 3 | Hormuz transit | **About a third of pre-war traffic on UKMTO's basis** (38–46 transits/day, weeks to 11/18), mostly US-escorted with AIS off; PortWatch's 1–4/day is the AIS-visible slice only [FALCON KB-612, 12/02; ⚠️ the US-facilitated share is a party's number UKMTO cannot verify; no cargo-type split, so fertilizer's share is UNKNOWN]. Urea still exits: eleven non-Iranian urea vessels left Hormuz in November, second-highest month of the conflict [Kpler via AFC w/e 27.11]. 12/04–12/05 Gulf incidents: no fertilizer price or shipment effect seen yet; urea softer since (`KB-FERT-168`, `KB-FERT-173`). UN fertilizer corridor not activated (`KB-FERT-076`) | 🔴 but **priced** | 3 | Med (BRENT/HAWK own the theater) | via OSPREY/FALCON · AFC w/e 04.12 |
| 4 | Nitrogen price level | Pink Sheet urea $856.9/mt Apr → $420.0 Oct → **$414.4 Nov** (`KB-FERT-166`; FERT-14 MISS). Retail urea **$655** (−$1), anhydrous **$1,011** (−$2) [DTN 12/09]. NOLA urea traded at a low of $395–405/st [Green Markets 12/04]. **Urea softening into India's tender:** China granular $400–405/mt FOB (−$10), Brazil low $440s/mt CFR (−about $15), Iran about $335/mt FOB with about 5 of 8.5 Mt/yr idled by winter gas [AFC w/e 04.12, `KB-FERT-173`]. **Ammonia is the firm leg:** Tampa **$690/mt CFR** (December), NW Europe $800–850/mt CFR [AFC w/e 04.12; Tampa also Green Markets 12/04] | 🟢 NORMALISED *(urea level)* — ammonia firming | 1 | High | T1 **12/16** (NFL L1) · T4 **12/16** |
| 5 | India import demand | Last tender: IPL 1.7 Mt, offers $352.10 East / $356.25 West CFR (10/07), ~410,000 t secured, **awarded CFR NOT STATED** (`KB-FERT-080`). ⛔ A counter is a bid, not an award. **NFL 1.5 Mt tender** (0.7 East, 0.8 West): closes **12/15 11:00 IST** after two corrigenda (PRIMARY, `KB-FERT-171`, `KB-FERT-179`); no offer opened yet. AFC expects the L1 about **$360/mt CFR** (expectation); Chinese prilled about $334–335/mt FOB into a separate 30,000 t Indian tender. FERT-15 grades on the L1. Re-open line = **G2 = AWARDED CFR > $600/mt** (`EXIT_PROTOCOL.md` §1A) | 🟢 *(level; ~41% below the $600 RED edge)* | 2 — HELD: no stated award price | High | T1 **12/16** |
| 6 | Food-CPI transmission | **November** food at home **+0.648% m/m SA** index-derived (324.625 vs 322.535, BLS API PRIMARY 12/10; BLS one-decimal not read, rounds to +0.6); NSA +3.06% y/y index-derived. Broad: produce +1.45, cereals and bakery +0.50 (Oct 0.0), beef +1.37; group detail `KB-FERT-178`. October +0.443% (`KB-FERT-138`). ERS **11/24**: FAH 2027 **1.9%** (up from 1.0%), **no input cited** → T2 **NOT FIRING** (`KB-FERT-146`) | 🔴 RED on its own band (≥0.4 ×2 consecutive) — broad, not grain-led; fertilizer causation NOT ESTABLISHED | **2** — HELD: no written rule moves the score | High | T3 Dec CPI **1/13/27** · T2 ERS **12/23** (both CONDITIONAL on the funding lapse, `KB-FERT-177`) |
| 7 | Qatar LNG → fertilizer capacity | 12.8 mtpa (Trains 4 & 6) ≈ 17% of Qatar LNG export capacity; 3–5 yr repair CONFIRMED. **No primary links this damage to ammonia/urea output** — inference not carried | 🟡 | 2 | Low | on QAFCO/Mesaieed disclosure |
| 8 | European and other production economics | CF 8-K 11/04: an estimated **37%** of Europe's nameplate ammonia capacity "reportedly" offline or reduced in October; about 35% of Trinidad ammonia permanently shutting; Nutrien Trinidad indefinite shutdown 10/05 (Nutrien 6-K). **New (AFC, MIRROR):** Egypt gas supply cut 33% to MOPCO, Abu Qir and EFC (4.82 Mt/yr urea nameplate) and 20% to four others (2.24 Mt/yr); Egypt gas $8.50 → $12.50/MMBtu for ~67% of output; Fertiberia Huelva suspended; TTF ~EUR 85/MWh. ⚠️ Nameplate under a cut is not lost tonnes. Yara 10/22 range: `KB-FERT-104`. FERT's own margin calc stays withdrawn (`KB-FERT-090`) | 🟡 → curtailment EVIDENCED, wider | 2 — HELD by card | Med | on BRENT gas signal |

**Convergence: 16/40** — unchanged since 11/10. No vector at 5. Nothing scored this session.

---

## Current Work — 2026-12-10

- **12/10 from 09:24 ET (boot.py), housekeeping in FERT's own window (Will's word 10:46 ET):** inbox: 1 packet consumed (DAEDALUS confirm-read of the 09:03 wake, `acted`; its three items done here). **ERS December 2 farm income** loaded (`KB-FERT-180`, PRIMARY; `data/FARM_ECONOMICS.tsv` now carries `Cadence: SCHEDULED next_due=2027-02-04`, closing DOCKET L1416 leg 2); logged to combo:under-application-yield (`KB-FERT-135`). `workbook/FLOW.tsv` evidence re-cut on FL-02/03/04/05/06, no grade changed. KB group labels: 11 rows off the vocabulary (FERTILIZER_P) remapped, CPI rows now FOOD_CPI. STATUS and TRIGGERS rotated under the read budget. No score, vector, threshold, gate letter or prediction moved.
- **12/10 from 09:03 ET (boot.py), due-row wake D:L1102 (PROME prome-82):** T3 consumed: **November food at home +0.648% m/m SA** index-derived (api.bls.gov PRIMARY; `www.bls.gov` stopped) → **transmission question stays OPEN**, new window to Will (WQ-879). VX-06 ORANGE → RED on its own band; score held at 2 (`KB-FERT-178`). NFL Corrigendum No. 2: closing 12/15 (`KB-FERT-179`). Packets: CARL + HENRY, TERRY. No threshold, gate letter or score moved.
- **⏭ NEXT:** **Tue 12/15** — NFL tender closes and technical bids open 11:00 IST (00:30 ET). **Wed 12/16** — next FERT wake: NFL L1 per coast (FERT-15), DTN (T4, G5), China (T10, G3), TRADE / EXIT re-look (D:L1151). **Wed 12/23** — ERS (T2, CONDITIONAL). **Thu 12/31** — FERT-16 resolves. **Wed 1/13/27** — December CPI (T3, CONDITIONAL; FERT-05 final grade). **Tue 1/05/27** — Pink Sheet January edition (T11; rock leg 2 of 2).

## Open Predictions (the live loop — 3 OPEN, 14 resolved)

**Resolved:** ❌ FERT-14 12/05 · ✅ FERT-13 11/25 · ❌ FERT-12 10/14 · ✅ FERT-11 10/07 (details on the rows). **OPEN (3):** **FERT-15** 42%, next India tender L1 > $375/mt CFR on either coast, resolve 1/08 (the NFL tender, closing moved to **12/15**, is the candidate; ⚠️ AFC now expects about $360, an expectation, not a grade; FERT's forward view: a MISS is the more likely outcome) · **FERT-16** 40%, DTN anhydrous > $1,050/ton by 12/31 (now $1,011, $39 under, moving down) · **FERT-17** 40%, China calendar-2026 urea exports ≥ 7.0 Mt, resolve 2/15/27 (needs ~2.08 Mt Nov–Dec, `KB-FERT-157`). Calibration → `workbook/PREDICTIONS_SCOREBOARD.md` (**n=4 resolved, mean Brier 0.306**). ⚠️ **FERT-05** (March charter) is a provisional MISS with its window open to 12/31: final grade after the December CPI (mid-Jan 2027); the boot scan cannot see it. *Letters and post-mortems: `workbook/PREDICTIONS.tsv`.*

---

## Exit Rules / Kill Rail

**Kill rail re-derived: 2026-11-16** (D:L579; rules UNCHANGED). Durable rules + bidirectional flip: **`workbook/EXIT_PROTOCOL.md`**. Live distance to each leg:

- **Nitrogen channel — DEAD** (channel-kill, not thesis-kill; killed by China's quota resumption). Migration: phosphate leg + CF single-name. Re-open only via an **India AWARD > $600/mt CFR (G2)** while T5 is retired; last tender any award ≤ the counters, ~41% below $600 (INFERRED); next tender NFL 1.5 Mt now closes **12/15** (`KB-FERT-161`, `KB-FERT-179`).
- **Phosphate channel — LIVE.** Kill needs **BOTH**: Pink Sheet rock ≤ **$152.5/mt** ×2 consecutive editions **AND** DTN retail MAP < **$900/ton** ×2 consecutive articles. **Rock leg: 1 of 2 consecutive editions met** — rock **$130.0 [Nov, Pink Sheet 12/02]**, $22.5 under its $152.5 line (⚠️ single source); the January edition (1/05/27) at or under $152.5 completes it. **MAP leg not met, not close:** MAP **$1,003 [wk Nov 30–Dec 4]** = 11.4% above its $900 line. Both legs are required, so the channel stays LIVE. Wholesale and root softening is the move toward the kill, not the kill. Retail T4 **12/16**.
- **Transmission question — OPEN, not a carried prediction.** November printed +0.648% index-derived (`KB-FERT-178`), so the ruled Nov 2026–Jan 2027 window (WQ-665 B + WQ-666 A) can no longer close it. A fresh end window is with Will (**WQ-879**, registered 12/10); no automatic roll, and no live close window until he rules. Oct +0.443, Nov +0.648: broad, fertilizer causation not established; ERS 11/24 up with no inputs cited (`KB-FERT-146`).
- **Timing vs mechanism:** the March *timing* claim is graded **MISS**; the mechanism is **not** refuted — it is **un-instrumented**.

---

## Named Blind Spots (exclusions register — I do not cover these)

Canonical register → `CLAUDE.md` §Exclusions. Live state only:

| Excluded | Owner | On sighting |
|---|---|---|
| **Potash supply shock** | ⚠️ **FERT owns it at TRIAGE DEPTH ONLY** (Will-ruled 2026-08-18) | KB row + PROME flag. **No deep-dive, no comparison, no trend adjective.** *Live triage cells: DTN retail potash **$507/ton** [wk Nov 30–Dec 4, DTN 12/09]; AFC w/e 04.12: Brazil granular MOP **$360–375/mt CFR**, Pupuk Indonesia 150,000 t standard MOP tender expected marginally above **$400/mt CFR**, BHP Jansen first output mid-2027 (`KB-FERT-175`); older triage reads (AFC w/e 27.11, Nutrien investor day 11/30): `KB-FERT-165`, `KB-FERT-158`, `KB-FERT-150`; Pink Sheet potassium chloride granular CFR Brazil **$354.3/mt** [Nov, Pink Sheet 12/02, `KB-FERT-169`].* ✅ CBP's §338 Canada enumeration carries **zero Chapter 31 lines** (`KB-FERT-030`) |
| Clean-ammonia / ammonia-as-fuel demand | NO OWNER | KB row + PROME flag. Sightings: `KB-FERT-136`, `KB-FERT-155` |
| Qatar QAFCO/Mesaieed physical damage | OSPREY/FALCON | Consume their signal; I own the **capacity consequence** only |

---

## Open Instrument Gaps — load-bearing only (full register → `workbook/INSTRUMENT_GAPS.md`)

| Item | Class | Note |
|---|---|---|
| **NOLA $/st weekly LEVEL (T5)** | **🧊 RETIRED-PENDING-REPLACEMENT — WQ-257, Will 2026-09-26** | Headlines give a level only when quoted (latest: price panel above). CME/Barchart/Yahoo refuse this box |
| **India tender awards, same-day** | LABELLED INFERENCE — WQ-466 C | Offers and counters reach free relays in about a day; an official awarded price is not recovered. Next test: NFL tender, closing moved to **12/15** |
| Phosphate supply exits in tonnes | **ISSUER-STATED, UNSIZED** | White Springs, South Fort Meade, Miski Mayo: issuers name the sites, not tonnes (`KB-FERT-154`, `KB-FERT-121`) |
| China export series + floor primary | **PARTIAL** | 3.3 Mt basis RESOLVED (`KB-FERT-117`). Official Customs HS 310210 not reached; running totals are relays (`KB-FERT-127/157`). Current floor level unverified |

---

## BOTTOM LINE

November grocery prices (food at home) rose +0.65% on the month, the second month at or above the +0.4% line, so the fertilizer-to-food-price question stays open and its new closing window is Will's call (WQ-879); the rise is broad and fertilizer is not shown to be the cause. Retail MAP is still just above $1,000 a ton ($1,003, DTN week of Nov 30–Dec 4), gate G5 stays fired, and upstream phosphate keeps easing; USDA's December farm-income forecast cut 2026 net farm income 9% while fertilizer spend runs +16% a year, a squeeze on farm budgets going into 2027 buying. This session ran for housekeeping only (inbox, ledgers, rotation). Next wakes: **12/16** (India tender offers, DTN, China), ERS **12/23** and December CPI **1/13/27** if the government stays funded.
