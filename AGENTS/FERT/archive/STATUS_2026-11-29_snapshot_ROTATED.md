# ROTATED — FERT STATUS.md as it stood before the 2026-12-02 rewrite (verbatim copy below the rule)

**Rotated:** 2026-12-02 by FERT at the G5 hold-read wake (PROME prome-99, D:L1287). History only: never cite rows here as current; the live file is `AGENTS/FERT/STATUS.md`.

---

# FERT — Status

**Domain:** Fertilizer supply/price/policy → food-CPI transmission → CF Industries positioning
**Class:** Market domain — EVENT-DRIVEN SPECIALIST (wakes on named triggers; no standing daily desk)
**Last real data refresh:** 2026-11-29 13:57 ET (fix-now session, PROME prome-9b wave: `VX-FERT-04` value caught up to Green Markets 11/25; baselines `data/INTERMEDIATE_PRICES.tsv` (BLS PPI through Oct 2026) and `data/US_FERTILIZER_IMPORTS.tsv` (AMS through Sep 2026) refreshed at primary; WALTER 20261129-006 India NFL tender title logged UNCONFIRMED, `KB-FERT-134`). Earlier 11/29 01:xx (dark-desk catch-up, PROME prome-e3: Green Markets 11/25 free posts `KB-FERT-151`; AFC weekly w/e 13.11 and 20.11 `KB-FERT-152/153/157/158`; Nutrien 6-K 11/04 White Springs closure at EDGAR `KB-FERT-154`; CF 8-K 11/24 Faustina at EDGAR `KB-FERT-155`; IPL tender page `KB-FERT-156`). Prior: 2026-11-25 (G5 wake: DTN 11/25 first-party, **G5 FIRED** `KB-FERT-148`; Mosaic 8-K `KB-FERT-149`; Section 301 notices `KB-FERT-150`; ERS November outlook `KB-FERT-146`). Older refresh chain → `archive/STATUS_2026-11-25_snapshot_ROTATED.md`. **Last price refresh:** DTN retail 2026-11-25 (no DTN print since; next 12/02); international headlines 2026-11-23 to 11-25 (AFC, Green Markets). Build baselines: `data/INTERMEDIATE_PRICES.tsv` and `data/US_FERTILIZER_IMPORTS.tsv` refreshed 11/29 (revisions kept in `research/2026-11-29_refresh/REVISIONS.tsv`); `data/CHINA_UREA_EXPORTS.tsv` 11/29 row; `data/FARM_ECONOMICS.tsv` stays at the ERS 9/03 vintage until the ERS 12/02 update (DATA_ROUTES.md).
**Session wall clock:** 2026-11-29 13:53 Sunday (boot.py). Runtime Claude Code, Opus 5.5; fix-now session spawned by PROME prome-9b (Will 11/29 13:29 ET). Inbox: PROME reader-sweep packet worked; WALTER 20261129-006 noted (committed by WALTER `feadb8b27b`). Prior session: 2026-11-29 01:15 Sunday (dark-desk catch-up, `fert-2026-11-29-892a1de5`).
**Situation Tier:** 🟠 ELEVATED (phosphate retail level) — **retail MAP $1,004 / DAP $948 [DTN 11/25, wk Nov 16–20]**: **GATE-FERT-G5 FIRED** 11/25 (first fire); FERT-13 HIT. Watch-only: no capital path. **New since 11/25:** Nutrien will **shut its White Springs, Florida phosphate facility in Q2 2027** (6-K 11/04, missed at the 11/05 wake, logged now); CF states Faustina at about 300,000 tons/yr ammonia today, 480,000 in year one, about 570,000 by 2030 (8-K 11/24). International phosphate still flat (India DAP $880–895/mt CFR, Brazil MAP $830–850/mt CFR, AFC w/e 20.11), AFC outlook moved to "stable to firm". Urea keeps softening into India's delayed tender (NFL awaits clearance; L1 expected below $370/mt CFR); NOLA urea $410–420/st (Green Markets 11/25). Ammonia keeps firming (NW Europe $760–790/mt CFR; Egypt urea plants on 20–33% gas cuts). Food at home +0.4% (Oct, BLS SA); ERS 11/24 cites no input: T2 NOT FIRING.

---

## Price Panel — benchmark-split (never one row called "urea")

| Benchmark (full name) | Unit | Level | As-of | Source authority |
|---|---|---|---|---|
| DTN retail urea, US national avg | **$/ton** | **$657** ($0 w/w; +11% YoY) | data wk Nov 16–20 2026 | PRIMARY-publisher — DTN 11/25/26 |
| NOLA granular urea barge FOB | **$/st** | **$410–420** [Green Markets 11/25 headline] ← $432–438 [10/30 headline]. Intermittent headline levels, not a weekly series. ⚠️ AFC "US/NOLA about $450 PMT CFR equivalent" is AFC's basis and unit, **not** this $/st FOB benchmark. 🧊 Advanced Turf = FROZEN 8/7 vintage | 11/25/26 | MIRROR headline — Green Markets `KB-FERT-151` |
| India CFR, **lowest OFFER per coast** (IPL 1.7 Mt tender, closed 10/07) | **$/mt CFR** | **$352.10 east / $356.25 west**; ~410,000 t secured, **awarded CFR NOT STATED** (INFERRED ≤ the counters, `KB-FERT-080`). **No new tender confirmed as of 11/29** (IPL page PRIMARY, `KB-FERT-156`; NFL 1.5 Mt title 11/27 UNCONFIRMED, `KB-FERT-134`); AFC w/e 20.11: next L1 expected below $370 | offers 10/07/26 | MIRROR — AFC + Business Standard (`KB-FERT-067`) |
| World Bank Pink Sheet urea, **prill spot FOB Middle East** (series name "Urea, E. Europe") | **$/mt** | **$420.0** (Oct) ← $407.5 (Sep) ← $390.0 (Aug) ← **$856.9** (Apr) | monthly, Oct 2026 | PRIMARY — Pink Sheet 11/03/26 |
| Urea FOB **Egypt** granular · **Iran** export (AFC weekly) | **$/mt** | Egypt **~$500** · Iran **~$355** | w/e 20.11/26 | MIRROR — AFC `KB-FERT-152` |
| Urea **CFR Brazil** granular · China **granular** FOB · China **prilled** FOB (AFC) | **$/mt** | Brazil **$440–450** CFR · China granular **~$420** FOB · China prilled **$335–345** FOB | w/e 20.11/26 | MIRROR — AFC `KB-FERT-152` |
| India **DAP** CFR · Brazil **MAP** CFR (AFC weekly) | **$/mt** | India DAP **$880–895** · Brazil MAP **$830–850** | w/e 20.11/26 | MIRROR — AFC `KB-FERT-153` |
| DTN retail **DAP**, US national avg | **$/ton** | **$948** (+$1 w/w; +2% YoY) | data wk Nov 16–20 2026 | PRIMARY-publisher — DTN 11/25/26 |
| DTN retail **MAP**, US national avg | **$/ton** | **$1,004** (+$9 w/w; +8% YoY) — **G5 FIRED on this cell** | data wk Nov 16–20 2026 | PRIMARY-publisher — DTN 11/25/26 |
| DTN retail **potash**, US national avg *(triage-depth row)* | **$/ton** | **$508** (+4% YoY) | data wk Nov 16–20 2026 | PRIMARY-publisher — DTN 11/25/26 |
| DTN retail **anhydrous** | $/ton | **$1,011** (+$14 w/w; +17% YoY) | data wk Nov 16–20 2026 | PRIMARY-publisher — DTN 11/25/26 |
| DTN retail UAN28 / UAN32 / 10-34-0 | $/ton | **$427** / **$484** / **$706** | data wk Nov 16–20 2026 | PRIMARY-publisher — DTN 11/25/26 |
| NOLA **DAP** barge FOB | $/st | **$770–775** [AFC w/e 20.11, one headline]; Q4 North America DAP plant-gate guidance $820–840/st [AFC]. 🧊 Advanced Turf weekly series FROZEN 8/7, no free successor | 11/20/26 | MIRROR — AFC `KB-FERT-153` |
| Pink Sheet **DAP**, spot FOB US Gulf | $/mt | **$803.1** (Oct) ← $800.6 (Sep) | Oct 2026 | PRIMARY — Pink Sheet 11/03/26 |
| Pink Sheet **TSP**, spot import US Gulf · NOLA **TSP** barge | $/mt · $/st | **$692.0** (Oct) · NOLA TSP **$665/st FOB** [Green Markets 11/25, "declined"] | Oct · 11/25 | PRIMARY · MIRROR `KB-FERT-151` |
| Pink Sheet **phosphate rock**, FOB North Africa | $/mt | **$170.0** (Oct) = Sep = Aug = Jul ← $156.9 (Jun) ← $152.5 flat 30 mo (`KB-FERT-110`) | Oct 2026 | PRIMARY — Pink Sheet 11/03/26 |
| **Tampa molten sulfur**, quarterly contract *(phosphate cost input, `VX-FERT-09`, watch-only)* | **$/long ton** | **$615** (Q4, −$90; "continued" per Green Markets 11/25) ← $705 (Q3). ⚠️ Mosaic guides Q4 realized $800–850/ton | Q4 2026 | two-sourced (`KB-FERT-123`, `KB-FERT-151`) |
| Pink Sheet **potassium chloride**, granular CFR Brazil *(triage-depth row)* | $/mt | **$357.5** (Oct) | Oct 2026 | PRIMARY — Pink Sheet 11/03/26 |
| **Tampa ammonia**, monthly contract | $/mt CFR | **$645** (Nov, AFC; Green Markets $640) — **December not settled as of Green Markets 11/25** | Nov 2026 | secondary headlines (`KB-FERT-124`, `KB-FERT-151/152`) |

⚠️ **Cross-benchmark spreads are real, not error.** DTN retail urea **$657/ton** vs NOLA barge **$410–420/st** vs Pink Sheet Middle East prill **$420.0/mt** — same nutrient, three instruments, ~$240 apart. The March desk's gate died on exactly this. **DTN retail lags international by weeks.**

---

## Registered Gates (both watch-only; no capital path)

**GATE-FERT-G5 — 🔴 FIRED 2026-11-25 (print 15 of 15 graded; first fire).** Letter (home = `workbook/TRIGGERS.tsv` **T4**): *DTN retail **DAP OR MAP > $1,000/ton***, US national average as printed, strictly greater at whole-dollar precision (WQ-351). DTN 11/25 (data wk Nov 16–20), first-party: **MAP $1,004** ($4 over), DAP $948. `KB-FERT-148`; working in `workbook/GATE_GRADES.md`. ⛔ Never Pink Sheet $/mt, never NOLA $/st. Consequence done 11/25 (CARL, HENRY cc, PROME). Watch-only: **no capital path; any threshold move is Will's.** ⚠️ What the fire is not: a lagging retail series crossed a round line by $4 while international phosphate is flat; not evidence of food transmission. **Armed: review_by 2026-12-02** — post-fire HOLD READ on the next DTN print (if DTN skips, the next print by 12/09). The letter has no hold clause: a print back at or under $1,000 does not un-fire it; it is reported as the state, nothing re-grades. Detail of the 11/25 print → `archive/STATUS_2026-11-25_snapshot_ROTATED.md`.

**GATE-FERT-G3 — NOT FIRED (both legs; 7th re-read 2026-11-05; next re-read 12/03, T10).** Letter: *China 2026 urea export quota revised **DOWN**, OR a guidance floor reimposed **ABOVE prevailing intl FOB***. **Leg 1:** no downward revision found; exports running high: Jan–Oct **4.92 Mt** (+0.9 Mt y/y, AFC w/e 20.11, MIRROR, `KB-FERT-157`); CF: authorizations "almost nine million tons" [call 11/05, MIRROR]. "3.3 Mt" = China's urea **IMPORT** quota (`KB-FERT-117`; WQ-629 note mirrored at `KB-FERT-006`). **Leg 2:** no floor reimposition found; China prilled $335–345/mt FOB [AFC w/e 20.11]. ⚠️ Absence rests on free sources. Working → `workbook/GATE_GRADES.md` § G3.

---

## Live Vectors

| # | Vector | Live read (dated) | State | Score /5 | Independence | Next re-read |
|---|---|---|---|---|---|---|
| 1 | **China export regime** | Jan–Oct exports **4.92 Mt**, highest for the period since 2016 [AFC w/e 20.11, MIRROR, `KB-FERT-157`]; October about 1.04 Mt (FERT arithmetic vs the ~3.88 Mt Jan–Sep relay sum, mixed bases, INFERRED). CF 8-K 11/04: exports 2–4 Mt above 2025 (about 6.9–8.9 Mt on CF's base). Floors **not binding** on prilled ($335–345/mt FOB). Ammonium sulfate restriction reported (`KB-FERT-128`). Fire path (AFC 10/12, conditional): a domestic urea price rise "could prompt renewed intervention" | 🟢→🟡 supply RETURNED and large | **1** | High | **every wake** (T10 → 12/03) |
| 2 | **Phosphate tight leg** | Retail DAP **$948** / MAP **$1,004** [DTN 11/25] — **G5 FIRED**; MAP up eleven straight prints, +$45 (+4.69%) over 105 days. **Supply exits:** Nutrien **White Springs, Florida shuts Q2 2027** (6-K 11/04 PRIMARY, `KB-FERT-154`; about 20% of Nutrien 2026 phosphate sales; tonnes not stated); Mosaic curtailing South Fort Meade and Miski Mayo mines (8-K 11/03); Mosaic selling Faustina ammonia to CF with offtake back (`KB-FERT-149/155`). **International flat:** India DAP $880–895/mt CFR, Brazil MAP $830–850/mt CFR, NOLA DAP barge $770–775/st [AFC w/e 20.11]; AFC outlook "stable to firm". **Root:** rock $170.0/mt flat four months; Q4 Tampa sulfur $615/lt. **Counter:** buyers resisting; Brazil TSP imports +8.5% Jan–Sep (substitution); European imports ~25% below five-year average [AFC] | 🔴 RED on its own band (VX-02 >1000) *(retail level)* — international flat | **3** — HELD: no written rule moves the score on a G5 fire or a closure announcement | Med | T11 **12/02** · T4 **12/02** · T12 **12/31** |
| 3 | Hormuz transit | Still effectively closed [FALCON owns the count; PortWatch via FALCON STATUS 10/26, `KB-FERT-106`]. UN fertilizer corridor not activated (`KB-FERT-076`). AFC 11/20: Hormuz uncertainty still limiting Middle East ammonia exports | 🔴 but **priced** | 3 | Med (BRENT/HAWK own the theater) | via OSPREY/FALCON |
| 4 | Nitrogen price level | Pink Sheet urea $856.9/mt Apr → **$420.0 Oct**. Retail urea **$657** ($0), anhydrous **$1,011** (+$14) [DTN 11/25]. NOLA urea $410–420/st [Green Markets 11/25]. International urea **softening** while India delays: Brazil $440–450/mt CFR (from ~$460), China prilled $335–345/mt FOB [AFC w/e 20.11]. **Ammonia is the firm leg:** Tampa Nov $645/mt CFR, NW Europe $760–790/mt CFR; December Tampa not settled as of 11/25 | 🟢 NORMALISED *(urea level)* — ammonia firmer, urea waiting on India | 1 | High | T11 **12/02** · T4 **12/02** |
| 5 | India import demand | Last tender: IPL 1.7 Mt, offers $352.10 East / $356.25 West CFR (10/07), ~410,000 t secured, **awarded CFR NOT STATED** (`KB-FERT-080`). ⛔ A counter is a bid, not an award. **Next tender: none confirmed as of 11/29 13:55 ET** (IPL page PRIMARY 01:18 ET, `KB-FERT-156`); ⚠️ a Quantum title 11/27 says NFL issued a 1.5 Mt urea tender, not confirmed by search or the NFL site (`KB-FERT-134`, title only); AFC w/e 20.11: NFL awaits Department of Fertilizers clearance; expected L1 **below $370/mt CFR** (an expectation, not a bid). Re-open line = **G2 = AWARDED CFR > $600/mt** (`EXIT_PROTOCOL.md` §1A) | 🟢 *(level; ~41% below the $600 RED edge)* | 2 — HELD: no stated award price | High | T1 **12/02** |
| 6 | Food-CPI transmission | **October** food at home **+0.4% m/m SA** (index-derived +0.443%); 12-month not published [BLS, `KB-FERT-138`]. Beef +0.9, snacks +1.0, **cereals and bakery 0.0**. ERS **11/24**: FAH 2.4% (2026) / **1.9% (2027, up from 1.0%)**, **no input cited** → T2 **NOT FIRING** (`KB-FERT-146`) | 🟠 ORANGE on its own band (0.4–0.6 ×1) — composition not grain-led, fertilizer causation NOT ESTABLISHED | **2** | High | T3 Nov CPI **12/10** · T2 ERS **12/23** |
| 7 | Qatar LNG → fertilizer capacity | 12.8 mtpa (Trains 4 & 6) ≈ 17% of Qatar LNG export capacity; 3–5 yr repair CONFIRMED. **No primary links this damage to ammonia/urea output** — inference not carried | 🟡 | 2 | Low | on QAFCO/Mesaieed disclosure |
| 8 | European and other production economics | CF 8-K 11/04: an estimated **37%** of Europe's nameplate ammonia capacity "reportedly" offline or reduced in October; about 35% of Trinidad ammonia permanently shutting; Nutrien Trinidad indefinite shutdown 10/05 (Nutrien 6-K). **New (AFC, MIRROR):** Egypt gas supply cut 33% to MOPCO, Abu Qir and EFC (4.82 Mt/yr urea nameplate) and 20% to four others (2.24 Mt/yr); Egypt gas $8.50 → $12.50/MMBtu for ~67% of output; Fertiberia Huelva suspended; TTF ~EUR 85/MWh. ⚠️ Nameplate under a cut is not lost tonnes. Yara 10/22: 25–28% consultants (`KB-FERT-104`). FERT's own margin calc stays withdrawn (`KB-FERT-090`) | 🟡 → curtailment EVIDENCED, wider | 2 — HELD by card | Med | on BRENT gas signal |

**Convergence: 16/40** — unchanged since 11/10 (V6 1 → 2). No vector at 5. Nothing scored this session.

---

## Current Work — 2026-11-29

- **11/29 13:53–13:57 ET, fix-now session (PROME reader-sweep packet, Will 11/29 13:29 ET):** `VX-FERT-04` value 432–438 → **410–420 $/st** [Green Markets 11/25, `KB-FERT-151`], State GREEN unchanged on its own band. Baselines refreshed at primary: BLS PPI adds Oct 2026 (mixed fertilizers WPU0651 **285.388**, preliminary) with June–Sep revised up (Sep 283.571 → 284.109); AMS imports add Sep 2026 (phosphorus 89,244 nutrient-equivalent short tons vs 44,525 Sep 2025; Jan–Sep −4.8% y/y; nitrogen Jan–Sep −1.2% y/y), member logged in phosphate-supply-loss (`KB-FERT-131`). NFL 1.5 Mt tender title UNCONFIRMED (`KB-FERT-134`, T1 note). Nothing graded, scored or re-banded; G5 hold read stays with the 12/02 session.
- **11/29 01:15–01:4x ET, dark-desk catch-up (PROME prome-e3, Will 11/29 01:07 ET):** inbox drained (WALTER 20261125-033 info-only; 20261127-009 and -015 noted; `board_log.tsv`); COR-20261127-03 receipted NO-OP. No row due; nothing graded.
- **Caught up (all new KB rows dated 11/29):** Nutrien White Springs closure Q2 2027 at primary (`KB-FERT-154`, ⚠️ missed at the 11/05 wake); CF Faustina capacity and ramp at primary (`KB-FERT-155`, closes the 11/25 "capacity not stated" gap); Green Markets 11/25 (`KB-FERT-151`); AFC w/e 13.11 and 20.11 (`KB-FERT-152/153/157`); India still no tender (`KB-FERT-156`); potash triage (`KB-FERT-158`, PROME flagged); small news, Russia buckwheat export ban (`KB-FERT-159`). Supply events: NTR-WSPRINGS, CF-FAUSTINA, EG-GASCUT. Combo members added to phosphate-supply-loss, ammonia-capacity-exit, india-clearing-price. TERRY tradeability packet sent.
- **STATUS rotated** (read-cap rule 5): the full 11/25 file is verbatim at `archive/STATUS_2026-11-25_snapshot_ROTATED.md`; older notes → `archive/STATUS_whatchanged_*_ROTATED.md`.
- **⏭ NEXT:** **Wed 12/02** — DTN print (T4, G5 post-fire hold read) + Pink Sheet December edition (T11, FERT-14) + India check (T1) + December Tampa ammonia if settled. **Thu 12/03** — China re-read (T10, G3). **Thu 12/10** — November CPI (T3; first month of the transmission window). **Wed 12/16** — TRADE / EXIT re-look (D:L1151). **Wed 12/23** — ERS (T2).

---

## Open Predictions (the live loop — 4 OPEN, 13 resolved)

✅ **FERT-13 HIT 11/25** (55%; MAP $1,004). **OPEN:** **FERT-14** 58%, Pink Sheet urea November > $420.0/mt, resolve 12/15 (December edition ~12/02) · **FERT-15** 42%, next India tender L1 > $375/mt CFR on either coast, resolve 1/08, VOID if no bids by 12/31 (⚠️ AFC now expects below $370; an expectation, not a grade) · **FERT-16** 40%, DTN anhydrous > $1,050/ton by 12/31 (now $1,011, $39 under) · **FERT-17** 40%, China calendar-2026 urea exports ≥ 7.0 Mt, resolve 2/15/27 (needs ~2.08 Mt Nov–Dec, about the implied October pace, `KB-FERT-157`). ❌ FERT-12 MISS 10/14 · ✅ FERT-11 HIT 10/07. Calibration → `workbook/PREDICTIONS_SCOREBOARD.md` (n=3 resolved, mean Brier 0.296). ⚠️ **FERT-05** (March charter) is a provisional MISS with its window open to 12/31: final grade after the December CPI (mid-Jan 2027); the boot scan cannot see it. *Letters and post-mortems: `workbook/PREDICTIONS.tsv`.*

---

## Exit Rules / Kill Rail

**Kill rail re-derived: 2026-11-16** (D:L579; rules UNCHANGED). Durable rules + bidirectional flip: **`workbook/EXIT_PROTOCOL.md`**. Live distance to each leg:

- **Nitrogen channel — DEAD** (channel-kill, not thesis-kill; killed by China's quota resumption). Migration: phosphate leg + CF single-name. Re-open only via an **India AWARD > $600/mt CFR (G2)** while T5 is retired; last tender any award ≤ the counters, ~41% below $600 (INFERRED); no new tender as of **11/29** (`KB-FERT-156`); T1 → 12/02.
- **Phosphate channel — LIVE.** Kill needs **BOTH**: Pink Sheet rock ≤ **$152.5/mt** ×2 consecutive editions **AND** DTN retail MAP < **$900/ton** ×2 consecutive articles. **Neither met, neither close:** rock **$170.0 [Oct]** = 11.5% above its leg; MAP **$1,004 [wk Nov 16–20]** = 11.6% above its leg. White Springs (Q2 2027) is a further supply exit, the opposite of a kill. Next root read T11 **12/02**; retail T4 **12/02**.
- **Transmission question — OPEN, not a carried prediction.** Dies if BLS food-at-home m/m prints **<+0.4% in each of Nov, Dec 2026 and Jan 2027** (releases 12/10, 1/13/27, 2/11/27) with no upward ERS revision citing inputs (WQ-665 B + WQ-666 A). Oct +0.4% at the line, not grain-led. A window month at +0.4% or more keeps it OPEN and FERT brings Will a fresh window; no automatic roll. ERS 11/24 up but no inputs cited (`KB-FERT-146`).
- **Timing vs mechanism:** the March *timing* claim is graded **MISS**; the mechanism is **not** refuted — it is **un-instrumented**.

---

## Named Blind Spots (exclusions register — I do not cover these)

Canonical register → `CLAUDE.md` §Exclusions. Live state only:

| Excluded | Owner | On sighting |
|---|---|---|
| **Potash supply shock** | ⚠️ **FERT owns it at TRIAGE DEPTH ONLY** (Will-ruled 2026-08-18) | KB row + PROME flag. **No deep-dive, no comparison, no trend adjective.** *Live triage cells: DTN retail potash **$508/ton** [wk Nov 16–20, DTN 11/25]; AFC w/e 20.11: Brazil granular MOP **$350–375/mt CFR**, SE Asia standard MOP **$370–400/mt CFR**, SE Asia granular MOP **$420–430/mt CFR**, US retail potash **about $490–505/ton**, India anticipated contract **$380–400/mt**; AFC w/e 13.11: Nutrien phased halts at Allan, Lanigan, Vanscoy (~700,000 t), K+S 300,000 t reduction (relayed, not read at issuers) (`KB-FERT-158`); Section 301 China Annex A lists potassium chloride 3104.20, proposed (`KB-FERT-150`); Pink Sheet potassium chloride CFR Brazil **$357.5/mt** [Oct]. Older potash reads → `archive/STATUS_whatchanged_2026-11-11_ROTATED.md`.* ✅ CBP's §338 Canada enumeration carries **zero Chapter 31 lines** (`KB-FERT-030`) |
| Clean-ammonia / ammonia-as-fuel demand | NO OWNER | KB row + PROME flag. Sightings: CF low-carbon premium a little over $20/ton (`KB-FERT-136`); CF to evaluate CO2 capture at Faustina (`KB-FERT-155`) |
| Qatar QAFCO/Mesaieed physical damage | OSPREY/FALCON | Consume their signal; I own the **capacity consequence** only |

---

## Open Instrument Gaps — load-bearing only (full register → `workbook/INSTRUMENT_GAPS.md`)

| Item | Class | Note |
|---|---|---|
| **NOLA $/st weekly LEVEL (T5)** | **🧊 RETIRED-PENDING-REPLACEMENT — WQ-257, Will 2026-09-26** | Headlines give a level only when quoted (latest $410–420/st, Green Markets 11/25). CME/Barchart/Yahoo refuse this box |
| **India tender awards, same-day** | LABELLED INFERENCE — WQ-466 C | Offers and counters reach free relays in about a day; an official awarded price is not recovered. Review at T1 **12/02** |
| Phosphate supply exits in tonnes | **ISSUER-STATED, UNSIZED** | White Springs, South Fort Meade, Miski Mayo: issuers name the sites, not tonnes (`KB-FERT-154`, `KB-FERT-121`) |
| China export series + floor primary | **PARTIAL** | 3.3 Mt basis RESOLVED (`KB-FERT-117`). Official Customs HS 310210 not reached; running totals are relays (`KB-FERT-127/157`). Current floor level unverified |

---

## BOTTOM LINE

Retail MAP fertilizer is above $1,000 a ton ($1,004, DTN, week of Nov 16–20), so the watch-only phosphate gate G5 has fired; international phosphate prices are still flat and USDA cites no input cost in its food outlook, so this is a farm-input level, not yet a food-price signal. The new fact this session is a supply exit: Nutrien will close its White Springs, Florida phosphate site in Q2 2027 (announced 11/04, logged late), and CF says the Faustina ammonia plant it is buying will run near 480,000 tons a year in year one. Urea keeps softening while India delays its next tender, so nitrogen stays dead and ammonia is the only firm nitrogen leg. This afternoon's fix-now session only brought stale records up to date (NOLA urea $410–420/st, PPI to October, imports to September) and changed no state. Next wakes: DTN hold read, Pink Sheet and India **12/02**, China **12/03**, CPI **12/10**, re-look **12/16**, ERS **12/23**.
