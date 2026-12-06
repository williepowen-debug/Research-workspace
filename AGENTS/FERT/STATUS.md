# FERT — Status

**Domain:** Fertilizer supply/price/policy → food-CPI transmission → CF Industries positioning
**Class:** Market domain — EVENT-DRIVEN SPECIALIST (wakes on named triggers; no standing daily desk)
**Last real data refresh:** 2026-12-05 21:59 ET (Saturday catch-up, PROME prome-ba, Will's word 21:36 ET): **World Bank Pink Sheet December edition read** (dated 12/02; T11 consumed; `KB-FERT-166`): November urea Middle East $414.4/mt → **FERT-14 graded MISS**; **phosphate rock $130.0/mt, down from $170.0**. Green Markets 12/04 headlines (`KB-FERT-167`); FALCON Hormuz basis + Gulf 12/04–12/05 read (`KB-FERT-168`); potash triage (`KB-FERT-169`). Prior: 2026-12-02 10:03 ET (G5 hold-read wake, D:L1287; DTN 12/02, NFL tender at the issuer, AFC w/e 27.11). Prior STATUS text: `git show 1b1dd8f5d5:AGENTS/FERT/STATUS.md`; older → `archive/STATUS_2026-11-29_snapshot_ROTATED.md`. **Last price refresh:** DTN retail 2026-12-02 (next 12/09); Green Markets headlines 12/04; AFC w/e 27.11 (w/e 04.12 not posted at 21:58 ET 12/05); Pink Sheet 12/02 (next 1/05/27). `data/FARM_ECONOMICS.tsv` stays at the ERS 9/03 vintage (ERS 12/02 update not read; boot.py flags it +37d).
**Session wall clock:** 2026-12-05 21:56 Saturday (boot.py). Runtime Claude Code, Opus 5.5; spawned by PROME prome-ba (session 6b63fab7, desktop) for one bounded catch-up session. Inbox: FALCON Hormuz-basis packet acted (vector 3 re-worded); WALTER 20261204-006 noted. Prior session: 2026-12-02 09:52 Wednesday.
**Situation Tier:** 🟠 ELEVATED (phosphate retail level) — **retail MAP $1,004 / DAP $948 [DTN 12/02, wk Nov 23–27]**: **GATE-FERT-G5 FIRED 11/25 and HELD**; next read DTN 12/09. **New since 12/02:** the phosphate **root input fell hard**: Pink Sheet rock FOB North Africa **$130.0/mt (Nov) from $170.0 (Oct)**, first value under the 30-month $152.5 plateau (⚠️ one source, no footnote, uncorroborated); Pink Sheet DAP FOB US Gulf $779.8 (−$23.3); NOLA TSP softened to $650–660/st (Green Markets 12/04). **Urea softer:** NOLA urea traded at a low of $395–405/st (Green Markets 12/04, from $410–420 on 11/25); Pink Sheet urea Middle East **$414.4 (Nov)** vs $420.0 → **FERT-14 MISS**. **Ammonia firm:** December Tampa $690/mt CFR now two-sourced. **Gulf 12/04–12/05** (Fujairah anchorage hits, F-16 loss): no fertilizer price or shipment figure after the events exists yet. India NFL 1.5 Mt urea tender closes **12/08**; CPI **12/10**.
---

## Price Panel — benchmark-split (never one row called "urea")

| Benchmark (full name) | Unit | Level | As-of | Source authority |
|---|---|---|---|---|
| DTN retail urea, US national avg | **$/ton** | **$656** (−$1 w/w; +11% YoY) | data wk Nov 23–27 2026 | PRIMARY-publisher — DTN 12/02/26 |
| NOLA granular urea barge FOB | **$/st** | **$395–405, "traded at a low of"** [Green Markets 12/04 headline; 11/25 $410–420]. Intermittent headline levels, not a weekly series. ⚠️ AFC "US/NOLA February barge $455–460 PMT equivalent" (w/e 27.11) is AFC's basis and unit, **not** this $/st FOB benchmark. 🧊 Advanced Turf = FROZEN 8/7 vintage | 12/04/26 | MIRROR headline — Green Markets `KB-FERT-167` |
| India CFR, **lowest OFFER per coast** | **$/mt CFR** | Last tender (IPL 1.7 Mt, closed 10/07): **$352.10 east / $356.25 west**, ~410,000 t secured, awarded CFR NOT STATED (`KB-FERT-080`). **Next tender ISSUED: NFL/UREA/2026-27/02, 1.5 Mt (0.7 East, 0.8 West), issued 11/27, closes 12/08 11:00 IST, shipment by 1/31/27** (PRIMARY, `KB-FERT-161`). AFC expectation L1 below $370 (not a bid) | offers 10/07/26 · tender 11/27/26 | MIRROR (offers) · PRIMARY (tender) |
| World Bank Pink Sheet urea, **prill spot FOB Middle East** (series name "Urea, E. Europe") | **$/mt** | **$414.4** (Nov) ← $420.0 (Oct) ← $407.5 (Sep) ← $390.0 (Aug) ← **$856.9** (Apr) | monthly, Nov 2026 | PRIMARY — Pink Sheet 12/02/26 `KB-FERT-166` |
| Urea FOB **Egypt** granular · **Indonesia** granular (AFC weekly) | **$/mt** | Egypt **$480–500** (some deals $480–490) · Indonesia (Pupuk tender) **$407.50** | w/e 27.11/26 | MIRROR — AFC `KB-FERT-162` |
| Urea **CFR Brazil** granular · China **granular** FOB · China **prilled** FOB (AFC) | **$/mt** | Brazil **$455–460** CFR offered (bids $440–445) · China granular **$415–420** FOB · China prilled **$340 bid / $350 target** FOB | w/e 27.11/26 | MIRROR — AFC `KB-FERT-162` |
| Brazil **MAP** CFR · Pakistan **DAP** CFR (AFC weekly) | **$/mt** | Brazil MAP **$830–850** · Pakistan DAP **about $900** offered. India DAP $880–895 [w/e 20.11, not re-quoted] | w/e 27.11/26 | MIRROR — AFC `KB-FERT-163` |
| DTN retail **DAP**, US national avg | **$/ton** | **$948** ($0 w/w; +3% YoY) | data wk Nov 23–27 2026 | PRIMARY-publisher — DTN 12/02/26 |
| DTN retail **MAP**, US national avg | **$/ton** | **$1,004** ($0 w/w; +9% YoY) — **G5 FIRED 11/25, HELD 12/02** | data wk Nov 23–27 2026 | PRIMARY-publisher — DTN 12/02/26 |
| DTN retail **potash**, US national avg *(triage-depth row)* | **$/ton** | **$508** (+4% YoY) | data wk Nov 23–27 2026 | PRIMARY-publisher — DTN 12/02/26 |
| DTN retail **anhydrous** | $/ton | **$1,013** (+$2 w/w; +17% YoY) | data wk Nov 23–27 2026 | PRIMARY-publisher — DTN 12/02/26 |
| DTN retail UAN28 / UAN32 / 10-34-0 | $/ton | **$427** / **$484** / **$706** | data wk Nov 23–27 2026 | PRIMARY-publisher — DTN 12/02/26 |
| NOLA **DAP** barge FOB · NOLA **MAP** barge | $/st | DAP **about $755** (−$22–23) · MAP **$800 offered** Dec–Jan, bids about $785 (Mosaic business $820) [AFC w/e 27.11]. 🧊 Advanced Turf weekly series FROZEN 8/7, no free successor | 11/27/26 | MIRROR — AFC `KB-FERT-163` |
| Pink Sheet **DAP**, spot FOB US Gulf | $/mt | **$779.8** (Nov) ← $803.1 (Oct) ← $800.6 (Sep) | Nov 2026 | PRIMARY — Pink Sheet 12/02/26 |
| Pink Sheet **TSP**, spot import US Gulf · NOLA **TSP** barge | $/mt · $/st | **$675.6** (Nov) ← $692.0 (Oct) · NOLA TSP **$650–660/st FOB** [Green Markets 12/04, "softened"; 11/25 $665] | Nov · 12/04 | PRIMARY · MIRROR `KB-FERT-167` |
| Pink Sheet **phosphate rock**, FOB North Africa | $/mt | **$130.0** (Nov) ← $170.0 (Oct = Sep = Aug = Jul) ← $156.9 (Jun) ← $152.5 flat 30 mo (`KB-FERT-110`). ⚠️ −$40 in one month, one source, no footnote; January edition is the check | Nov 2026 | PRIMARY — Pink Sheet 12/02/26 `KB-FERT-166` |
| **Tampa molten sulfur**, quarterly contract *(phosphate cost input, `VX-FERT-09`, watch-only)* | **$/long ton** | **$615** (Q4, −$90; "continued" per Green Markets 11/25) ← $705 (Q3). ⚠️ Mosaic guides Q4 realized $800–850/ton | Q4 2026 | two-sourced (`KB-FERT-123`, `KB-FERT-151`) |
| Pink Sheet **potassium chloride**, granular CFR Brazil *(triage-depth row)* | $/mt | **$354.3** (Nov) | Nov 2026 | PRIMARY — Pink Sheet 12/02/26 `KB-FERT-169` |
| **Tampa ammonia**, monthly contract | $/mt CFR | **$690** (December, +$50; Yara–Mosaic) ← $640 working value (November) | Dec 2026 | two MIRRORs — AFC `KB-FERT-162` + Green Markets 12/04 `KB-FERT-167`; settlement document not read |

⚠️ **Cross-benchmark spreads are real, not error.** DTN retail urea **$656/ton** vs NOLA barge low **$395–405/st** vs Pink Sheet Middle East prill **$414.4/mt** — same nutrient, three instruments, ~$240–255 apart. The March desk's gate died on exactly this. **DTN retail lags international by weeks.**

---

## Registered Gates (both watch-only; no capital path)

**GATE-FERT-G5 — 🔴 FIRED 2026-11-25, HELD at the 2026-12-02 post-fire read (print 16).** Letter (home = `workbook/TRIGGERS.tsv` **T4**): *DTN retail **DAP OR MAP > $1,000/ton***, US national average as printed, strictly greater at whole-dollar precision (WQ-351). DTN 12/02 (data wk Nov 23–27), first-party: **MAP $1,004** (unchanged, $4 over), DAP $948 ($52 under). `KB-FERT-160`; working in `workbook/GATE_GRADES.md`. ⛔ Never Pink Sheet $/mt, never NOLA $/st. Consequence done 11/25 (CARL, HENRY cc, PROME); not re-sent. Watch-only: **no capital path; any threshold move is Will's.** The letter has no hold clause: a print at or under $1,000 does not un-fire it. ⚠️ DAEDALUS Gate Basis Sweep #4: whether a re-cross is a new fire, which vintage and which date govern are undefined in the letter; FERT's proposed wording is with Will via PROME (memo 12/02); FERT's practice meanwhile: one fire, state reported weekly. **Next owner state read: 12/09 DTN.**

**GATE-FERT-G3 — NOT FIRED (both legs; 8th re-read 2026-12-02, one day before review_by 12/03; next 12/09, T10).** Letter: *China 2026 urea export quota revised **DOWN**, OR a guidance floor reimposed **ABOVE prevailing intl FOB***. **Leg 1:** no downward revision found; Jan–Oct exports **4.92 Mt** (AFC w/e 20.11, `KB-FERT-157`). "3.3 Mt" = China's urea **IMPORT** quota (`KB-FERT-117`). **Leg 2:** no floor reimposition found; China prilled $340 bid / $350 target FOB [AFC w/e 27.11]. `KB-FERT-164`. ⚠️ Absence rests on free sources. ⚠️ DAEDALUS sweep #4: the letter's pointer lands on a SUPERSEDED KB row and both legs lack a referent; wording proposed to Will via PROME (memo 12/02). Working → `workbook/GATE_GRADES.md` § G3.

---

## Live Vectors

| # | Vector | Live read (dated) | State | Score /5 | Independence | Next re-read |
|---|---|---|---|---|---|---|
| 1 | **China export regime** | Jan–Oct exports **4.92 Mt**, highest for the period since 2016 [AFC w/e 20.11, MIRROR, `KB-FERT-157`]. CF 8-K 11/04: exports 2–4 Mt above 2025. Floors **not binding**: prilled $340 bid / $350 target FOB [AFC w/e 27.11]. G3 8th re-read NOT FIRED (`KB-FERT-164`). Fire path (AFC 10/12, conditional): a domestic urea price rise "could prompt renewed intervention" | 🟢→🟡 supply RETURNED and large | **1** | High | **every wake** (T10 → 12/09) |
| 2 | **Phosphate tight leg** | Retail DAP **$948** / MAP **$1,004** [DTN 12/02], both flat w/w — **G5 FIRED 11/25, HELD**; MAP's run of eleven rises ended. **Wholesale turned down:** NOLA DAP barge −$22–23 to about $755/st; NOLA MAP $800/st offered vs $785 bids; AFC outlook "stable to soft" [w/e 27.11, `KB-FERT-163`]. **Supply exits:** Nutrien White Springs, Florida shuts Q2 2027 (`KB-FERT-154`); Mosaic curtailments (8-K 11/03); Canadian MAP imports Jul–Sep −32% y/y, Canada and US competing for Moroccan supply [DTN 12/02, relayed]. **Root fell:** Pink Sheet rock **$130.0/mt Nov** (from $170.0; VX-03 ORANGE → GREEN on its own band; ⚠️ single source, uncorroborated), Pink Sheet DAP $779.8 (−$23.3), NOLA TSP $650–660/st softened [12/02, 12/04, `KB-FERT-166/167`]; Q4 Tampa sulfur $615/lt | 🔴 RED on its own band (VX-02 >1000) *(retail level)* — wholesale and root softening | **3** — HELD: no written rule moves the score | Med | T4 **12/09** · T11 **1/05/27** · T12 **12/31** |
| 3 | Hormuz transit | **About a third of pre-war traffic on UKMTO's basis** (38–46 transits/day, weeks to 11/18), mostly US-escorted with AIS off; PortWatch's 1–4/day is the AIS-visible slice only [FALCON KB-612, 12/02; ⚠️ the US-facilitated share is a party's number UKMTO cannot verify; no cargo-type split, so fertilizer's share is UNKNOWN]. Urea still exits: eleven non-Iranian urea vessels left Hormuz in November, second-highest month of the conflict [Kpler via AFC w/e 27.11]. **12/04–12/05:** four UKMTO tanker reports at anchor off Fujairah and Dibba, F-16 lost [WALTER 20261205-001/-006]; **no fertilizer price or shipment figure after the events yet** — through 12/04 urea was softer (NOLA low $395–405/st), Tampa ammonia $690 set late November (`KB-FERT-168`). UN fertilizer corridor not activated (`KB-FERT-076`) | 🔴 but **priced** | 3 | Med (BRENT/HAWK own the theater) | via OSPREY/FALCON · AFC w/e 04.12 |
| 4 | Nitrogen price level | Pink Sheet urea $856.9/mt Apr → $420.0 Oct → **$414.4 Nov** (`KB-FERT-166`; FERT-14 MISS). Retail urea **$656** (−$1), anhydrous **$1,013** (+$2) [DTN 12/02]. NOLA urea traded at a low of $395–405/st [Green Markets 12/04]. Urea flat to soft awaiting India: Brazil $455–460/mt CFR offered, China prilled $340–350/mt FOB [AFC w/e 27.11]. **Ammonia is the firm leg:** December Tampa **$690/mt CFR (+$50)**, NW Europe $790–850/mt CFR [AFC w/e 27.11, `KB-FERT-162`; Tampa confirmed by Green Markets 12/04] | 🟢 NORMALISED *(urea level)* — ammonia firming | 1 | High | T1 **12/08** · T4 **12/09** |
| 5 | India import demand | Last tender: IPL 1.7 Mt, offers $352.10 East / $356.25 West CFR (10/07), ~410,000 t secured, **awarded CFR NOT STATED** (`KB-FERT-080`). ⛔ A counter is a bid, not an award. **Next tender ISSUED** (PRIMARY, `KB-FERT-161`): NFL 1.5 Mt (0.7 East, 0.8 West), closes **12/08 11:00 IST**, shipment by 1/31/27; AFC expects L1 below $370/mt CFR (expectation). FERT-15 grades on its L1. Re-open line = **G2 = AWARDED CFR > $600/mt** (`EXIT_PROTOCOL.md` §1A) | 🟢 *(level; ~41% below the $600 RED edge)* | 2 — HELD: no stated award price | High | T1 **12/08** |
| 6 | Food-CPI transmission | **October** food at home **+0.4% m/m SA** (index-derived +0.443%); 12-month not published [BLS, `KB-FERT-138`]. Beef +0.9, snacks +1.0, **cereals and bakery 0.0**. ERS **11/24**: FAH 2.4% (2026) / **1.9% (2027, up from 1.0%)**, **no input cited** → T2 **NOT FIRING** (`KB-FERT-146`) | 🟠 ORANGE on its own band (0.4–0.6 ×1) — composition not grain-led, fertilizer causation NOT ESTABLISHED | **2** | High | T3 Nov CPI **12/10** · T2 ERS **12/23** |
| 7 | Qatar LNG → fertilizer capacity | 12.8 mtpa (Trains 4 & 6) ≈ 17% of Qatar LNG export capacity; 3–5 yr repair CONFIRMED. **No primary links this damage to ammonia/urea output** — inference not carried | 🟡 | 2 | Low | on QAFCO/Mesaieed disclosure |
| 8 | European and other production economics | CF 8-K 11/04: an estimated **37%** of Europe's nameplate ammonia capacity "reportedly" offline or reduced in October; about 35% of Trinidad ammonia permanently shutting; Nutrien Trinidad indefinite shutdown 10/05 (Nutrien 6-K). **New (AFC, MIRROR):** Egypt gas supply cut 33% to MOPCO, Abu Qir and EFC (4.82 Mt/yr urea nameplate) and 20% to four others (2.24 Mt/yr); Egypt gas $8.50 → $12.50/MMBtu for ~67% of output; Fertiberia Huelva suspended; TTF ~EUR 85/MWh. ⚠️ Nameplate under a cut is not lost tonnes. Yara 10/22: 25–28% consultants (`KB-FERT-104`). FERT's own margin calc stays withdrawn (`KB-FERT-090`) | 🟡 → curtailment EVIDENCED, wider | 2 — HELD by card | Med | on BRENT gas signal |

**Convergence: 16/40** — unchanged since 11/10. No vector at 5. Nothing scored this session.

---

## Current Work — 2026-12-05

- **12/05 from 21:56 ET (boot.py), Saturday catch-up (PROME prome-ba, Will 21:36 ET):** Pink Sheet December edition read (T11 consumed, re-dated 1/05/27): **FERT-14 MISS** ($414.4 vs $420.0); **rock $130.0** (kill rail rock leg 1 of 2); DAP $779.8, TSP $675.6 (`KB-FERT-166`). Green Markets 12/04: NOLA urea low $395–405/st, Tampa $690 confirmed, NOLA TSP $650–660/st (`KB-FERT-167`). FALCON Hormuz basis integrated, vector 3 re-worded; Gulf 12/04–12/05: no post-event fertilizer figure yet (`KB-FERT-168`). Potash triage: Pink Sheet KCl $354.3/mt (`KB-FERT-169`, PROME flagged). Inbox: FALCON packet acted, WALTER 20261204-006 noted (item 12 fertilizer title logged in combo `KB-FERT-131`). TERRY tradeability packet sent. CF $120.31 (vendor daily bar, Fri 12/04 session, not an exchange settle). No gate graded, no score moved, no threshold touched. AFC w/e 04.12 not posted at 21:58 ET.
- **12/02 (prior wake, D:L1287):** DTN 12/02 G5 HELD (MAP $1,004); NFL tender read at the issuer; AFC w/e 27.11; G3 8th re-read NOT FIRED; DAEDALUS sweep #4 wording → Will (now **WQ-834**, OPEN; FERT's G3 leg 2 held until FERT checks the floor-setting dates, D:L1379 item 3).
- **⏭ NEXT:** **Tue 12/08** — India NFL tender closes (T1; FERT-15 on the L1). **Wed 12/09** — DTN (T4, G5 state) + China re-read and the 9/10 floor-dates check (T10, G3; D:L1379). **Thu 12/10** — November CPI (T3; first month of the transmission window; D:L1102). **Wed 12/16** — TRADE / EXIT re-look (D:L1151). **Wed 12/23** — ERS (T2). **Tue 1/05/27** — Pink Sheet January edition (T11; rock leg 2 of 2). FERT-14's DOCKET row (D:L996, 12/15) is already graded: nothing left for that date.

## Open Predictions (the live loop — 3 OPEN, 14 resolved)

❌ **FERT-14 MISS 12/05** (58%; Pink Sheet urea November $414.4/mt, not above $420.0; Brier 0.336; post-mortem on the row). ✅ FERT-13 HIT 11/25 (55%; MAP $1,004). **OPEN (3):** **FERT-15** 42%, next India tender L1 > $375/mt CFR on either coast, resolve 1/08 (the NFL tender closing 12/08 is the candidate; ⚠️ AFC expects below $370, an expectation, not a grade) · **FERT-16** 40%, DTN anhydrous > $1,050/ton by 12/31 (now $1,013, $37 under; December Tampa +$50) · **FERT-17** 40%, China calendar-2026 urea exports ≥ 7.0 Mt, resolve 2/15/27 (needs ~2.08 Mt Nov–Dec, `KB-FERT-157`). ❌ FERT-12 MISS 10/14 · ✅ FERT-11 HIT 10/07. Calibration → `workbook/PREDICTIONS_SCOREBOARD.md` (**n=4 resolved, mean Brier 0.306**). ⚠️ **FERT-05** (March charter) is a provisional MISS with its window open to 12/31: final grade after the December CPI (mid-Jan 2027); the boot scan cannot see it. *Letters and post-mortems: `workbook/PREDICTIONS.tsv`.*

---

## Exit Rules / Kill Rail

**Kill rail re-derived: 2026-11-16** (D:L579; rules UNCHANGED). Durable rules + bidirectional flip: **`workbook/EXIT_PROTOCOL.md`**. Live distance to each leg:

- **Nitrogen channel — DEAD** (channel-kill, not thesis-kill; killed by China's quota resumption). Migration: phosphate leg + CF single-name. Re-open only via an **India AWARD > $600/mt CFR (G2)** while T5 is retired; last tender any award ≤ the counters, ~41% below $600 (INFERRED); next tender NFL 1.5 Mt closes **12/08** (`KB-FERT-161`).
- **Phosphate channel — LIVE.** Kill needs **BOTH**: Pink Sheet rock ≤ **$152.5/mt** ×2 consecutive editions **AND** DTN retail MAP < **$900/ton** ×2 consecutive articles. **Rock leg: 1 of 2 consecutive editions met** — rock **$130.0 [Nov, Pink Sheet 12/02]**, $22.5 under its $152.5 line (⚠️ single source); the January edition (1/05/27) at or under $152.5 completes it. **MAP leg not met, not close:** MAP **$1,004 [wk Nov 23–27]** = 11.6% above its $900 line. Both legs are required, so the channel stays LIVE. Wholesale and root softening is the move toward the kill, not the kill. Retail T4 **12/09**.
- **Transmission question — OPEN, not a carried prediction.** Dies if BLS food-at-home m/m prints **<+0.4% in each of Nov, Dec 2026 and Jan 2027** (releases 12/10, 1/13/27, 2/11/27) with no upward ERS revision citing inputs (WQ-665 B + WQ-666 A). Oct +0.4% at the line, not grain-led. A window month at +0.4% or more keeps it OPEN and FERT brings Will a fresh window; no automatic roll. ERS 11/24 up but no inputs cited (`KB-FERT-146`).
- **Timing vs mechanism:** the March *timing* claim is graded **MISS**; the mechanism is **not** refuted — it is **un-instrumented**.

---

## Named Blind Spots (exclusions register — I do not cover these)

Canonical register → `CLAUDE.md` §Exclusions. Live state only:

| Excluded | Owner | On sighting |
|---|---|---|
| **Potash supply shock** | ⚠️ **FERT owns it at TRIAGE DEPTH ONLY** (Will-ruled 2026-08-18) | KB row + PROME flag. **No deep-dive, no comparison, no trend adjective.** *Live triage cells: DTN retail potash **$508/ton** [wk Nov 23–27, DTN 12/02]; AFC w/e 27.11: China 2027 standard MOP import contract **$355/mt CFR** (+$7, concluded 11/20), Brazil granular MOP **$350–375/mt CFR**, SE Asia standard MOP **$360–400/mt CFR**, China port stocks above 5.07 Mt; Nutrien investor day 11/30 (summaries via WALTER): potash output +about 1.3 Mt by 2029, Longview, Washington export hub without FID (`KB-FERT-165`); earlier reads `KB-FERT-158`, `KB-FERT-150`; Pink Sheet potassium chloride granular CFR Brazil **$354.3/mt** [Nov, Pink Sheet 12/02, `KB-FERT-169`].* ✅ CBP's §338 Canada enumeration carries **zero Chapter 31 lines** (`KB-FERT-030`) |
| Clean-ammonia / ammonia-as-fuel demand | NO OWNER | KB row + PROME flag. Sightings: CF low-carbon premium a little over $20/ton (`KB-FERT-136`); CF to evaluate CO2 capture at Faustina (`KB-FERT-155`) |
| Qatar QAFCO/Mesaieed physical damage | OSPREY/FALCON | Consume their signal; I own the **capacity consequence** only |

---

## Open Instrument Gaps — load-bearing only (full register → `workbook/INSTRUMENT_GAPS.md`)

| Item | Class | Note |
|---|---|---|
| **NOLA $/st weekly LEVEL (T5)** | **🧊 RETIRED-PENDING-REPLACEMENT — WQ-257, Will 2026-09-26** | Headlines give a level only when quoted (latest $410–420/st, Green Markets 11/25). CME/Barchart/Yahoo refuse this box |
| **India tender awards, same-day** | LABELLED INFERENCE — WQ-466 C | Offers and counters reach free relays in about a day; an official awarded price is not recovered. Next test: NFL tender closing **12/08** |
| Phosphate supply exits in tonnes | **ISSUER-STATED, UNSIZED** | White Springs, South Fort Meade, Miski Mayo: issuers name the sites, not tonnes (`KB-FERT-154`, `KB-FERT-121`) |
| China export series + floor primary | **PARTIAL** | 3.3 Mt basis RESOLVED (`KB-FERT-117`). Official Customs HS 310210 not reached; running totals are relays (`KB-FERT-127/157`). Current floor level unverified |

---

## BOTTOM LINE

Retail MAP is still above $1,000 a ton ($1,004, DTN week of Nov 23–27), so the watch-only phosphate gate G5 holds; but every step upstream is now falling: the World Bank's November phosphate rock price dropped to $130 a tonne from $170 (one source, unexplained, to be checked in the January edition), Gulf DAP fell $23 and New Orleans TSP softened, so FERT expects retail phosphate to plateau and ease from January rather than climb. Urea softened (New Orleans low $395–405 a short ton on 12/04; World Bank November urea $414.4, so FERT-14 missed), ammonia stayed firm ($690 Tampa), and the Fujairah tanker attacks of 12/04–12/05 have not yet shown up in any fertilizer price or shipment figure. Next wakes: India tender **12/08**, DTN and China **12/09**, November CPI **12/10**, Pink Sheet **1/05/27**.
