# HANS STATUS.md
**Updated:** 2026-12-02 ~00:5x ET (Wed, by `date`) — **hans-1202 (session `hans-2026-12-02-2f739602`, PROME prome-f5 wake on D:L1334): the EA Nov flash HICP was published TUE 12/01 (Eurostat 2-01122026-ap, read at the primary), not 12/02: headline 3.7, core 2.4 (under `T-16`'s 2.5; FINAL 12/17), energy −1.5 m/m; `T-15` (b) NOT-MET for Nov; German mfg FINAL 55.1; kill tree re-graded (DAEDALUS sweep #6); inbox 7 of 7.** Earlier: 2026-11-30 ~12:1x ET — **hans-1130 (session `hans-2026-11-30-51110cc6`, PROME prome-62 wake on D:L1115): `HNS-10` graded ❌ MISS on the i-i 11/30 row (139.1bp); Spain–Germany 53.7bp first session after the vote; TTF F27 named graded front; `test_hans.py` now writes only to a temp copy of the desk (owed #44 closed); inbox 2 of 2.** Older sessions (11/29 c, b, a): `SESSION_LOG.md`. *Prior STATUS verbatim → `git log -- AGENTS/HANS/STATUS.md`.*
**Boot 12/02:** rc1 (attention, no BLOCKING) · R1 corrections rc0 · no pull (other desks' work in the tree) · runtime Claude Code, Opus · I own **`EUROPE_MACRO`** (BOND = time-critical backup). **UK leg: MINE.**

---

## 🔴 CARRY FORWARD — the live consequences through **12/02**. **Narrative → `SESSION_LOG.md`** · verbatim → `workbook/`

- 🟠 **FRANCE: S&P CUT THE OUTLOOK TO NEGATIVE FRI 11/27** (A+ affirmed, after the European close; Euronews 11/28 read, Boursorama 11/27 23:34, Reuters via WALTER `-018`; S&P's own release not read). All three agencies now negative. INSEE detailed Q3 (IR 292, 27/11, read): **−0.2% after 0.0%** (flash −0.1). **Mon 11/30, first session after the cut: OAT–Bund 139.1bp, OAT 4.65, Bund 3.26 [i-i 11/30], −6.0** (TE 138.1; France −7bp, Bund −1bp on TE: France-specific). My forward view said a few bp WIDER: **wrong in direction**; neither mind-changer tripped (over 160 / under 135). `T-10` OPEN (exit 0/5). `HNS-14` ✅ HIT 11/29c. `HNS-10` ❌ **GRADED MISS 11/30** at 55% (window max 174.6 [10/22]; Brier 0.30; `KB-231`). **Forward view now:** the outlook cut was priced; I expect 130–150 into the Senate solemn vote 12/09. Alternative: a government-fall motion or a failed vote puts 160+ back in play. Mind-changer: an i-i row over 160, or under 130 (France fully re-rated).
- 🟡 **FRANCE BUDGET:** the Senate adopted the revenue part of the 2027 bill **Sun 11/29**; deficit forecast now **−5.1%** of GDP (minister Amiel, 0.1 worse than filed); Socialists voted against and meet PM Lecornu 11/30; **solemn vote on the whole bill 12/09** (Public Sénat, read; `KB-224`). 🟡 **SPAIN (11/29 vote): PP 134, PSOE 116, Vox 52 — PP + Vox 186 of 350 (176 needed)** at 99.8% counted (Publico table off the Ministry's provisional feed; `infoelectoral.interior.gob.es` and `interior.gob.es` returned 403, so this is **not read at the primary**; formal count from 12/04; `KB-226`). **Mon 11/30, first session after the vote: Spain–Germany 53.7bp [TE, Spain 3.794 − Bund 3.2575]**, from 58.0 [11/27]: under my 65 'result priced' line, as expected (ECB monthly Oct 65.0 governs `VX-3.03`). Sánchez quit as PSOE leader 11/30; press seats PP 132 (WALTER) vs 134 (Publico), both clear 176 with Vox 52 (`KB-232`). **Forward view:** under 65 this week (~75%, unscored). Alternative: Vox sets a fiscal or EU price, or the investiture fails (70–80 in play). Mind-changer: a weekly print over 70.
- 🟡 **VECTOR STATES MOVED on refresh (no `HANS-T` threshold moved):** DXY **104.01 [11/27]** puts `VX-2.03` at **ORANGE** on its own bands (above 102 on every vendor close since at least 11/17; row unwritten since 10/21; boot's display band differs, named in `KB-223`); German IP **+0.4% YoY [Sept, Destatis 11/06]** puts `VX-8.05` back to **GREEN**. TERRY packet 11/29: no investment implication.
- 🟠 **GAS: storage drawing about 0.6pp a day for four days while price eased.** EU **65.97% [gas day 11/27]**, draws 0.58 / 0.62 / 0.61 / **0.63pp/d** (11/24–11/27); gap **−18.67pp** to the AGSI 5-yr norm 84.64; `T-08` OPEN, exit 0/5. Germany **52.99% [11/27]** (0.70–0.80pp/d). TTFZ26 expired 11/27 (`KB-221`). **Graded front from 11/30 = `TTFF27`: €85.31 intraday 11/30** (vendor last trade, volume 3, not a close); F27 11/27 = bar 83.005 / previous-close field 84.85 (the 11/29 '84.85' was that field). No close ≥100, L3 not re-fired, L1+L2 OPEN (`KB-234`). **Forward view:** `HNS-12` (≥53.0% on 12/31) needs ≤0.38pp/d from here; at this week's 0.62 it ends near 44.9: unscored view down to ~30% (registered 45%, no re-mark rule). `HNS-16` (close ≥100 by 12/30, 35%) needs +17.2% on F27 from 85.31: view ~35%. Mind-changer: a cold January forecast or a Norwegian or LNG outage.
- 🟢 **GIE DATA IS NOT BLOCKED.** AGSI+ and ALSI+ return data under the honest name `research-bot/1.0` **with the fleet key** already in `FORGE/tools/market-data/.env` (`AGSI_API_KEY`) and an empty array without it (tested 11/26 12:44 ET, both sites). DEWEY's empty list is the **no-key** case, not the client name. Packet to DEWEY; no new registration needed for HANS.
- 🟡 **CREDIT:** euro high-yield spread **368bp [11/25]**, a new high since September above 364 [10/23], then **359 [11/26]** (ICE BofA via FRED); US 377 [11/25 and 11/26]. Euro Stoxx banks +2.13% on 11/27 (SX7E 281.07): the credit move is not in bank equity. **Bank FUNDING: NOT SHOWN** (no free bank CDS or senior-spread series). `T-14` NOT-MET; `KB-221` combo:european-credit-funding. **11/29c pull:** since 9/01 euro HY 260→359 and US HY 265→377 move together (levels correlation 0.93, daily changes 0.48, 63 dates): the same risk-off move, not a separate European funding leg (`KB-230`). **11/27 cells (pulled 11/30): euro HY 359, unchanged; US HY 368, −9** — euro lagged a US tightening day; not a euro-only widening (`KB-233`).
- 🟡 **PMI FINAL, manufacturing (S&P via TE, published 12/01; S&P 403):** Germany **55.1** (flash 55.0, Oct final 54.2): output fastest since Aug 2021, employment up for the first time in ~3.5 years, confidence highest since Feb 2022, input-cost inflation eased but elevated. EA 53.0, France **47.6**, Italy 50.6, Spain 52.3, UK 53.0; US final 53.8 (flash 54.5) went the other way (`KB-236`). `T-02` OPEN (re-entry, not a new fire). Services and composite finals **Thu 12/03**. Ford ends German car production (title, `KB-242` `combo:german-industry`).
- 🟡 **EA NOV FLASH HICP — published TUE 12/01 (Eurostat 2-01122026-ap, PRIMARY; my calendar said 12/02, WALTER's too):** headline **3.7e** (4.0), **core 2.4e** (2.6), energy **18.1e** (21.0) and **−1.5e m/m**, services 3.1e (3.3); DE 2.7e, FR 3.2e, IT 5.6e, ES 4.1e (`KB-235`). **`T-16`:** flash under the 2.5 line; a flash cannot change the FINAL-basis fire; Nov FINAL **12/17**. ⚠️ **No exit rule is written for `T-16`/`HANS-F-008`:** whether a 2.4 final closes the fire is undefined; for Will via PROME, not made. **Forward view:** final core 2.4 (~70%), 2.5 or higher (~20%: October was revised up 0.1), 2.3 or lower (~10%); unscored. Mind-changer: services turning back up at the final.
- 🟡 **UK:** Ofgem Jan–Mar cap **£2,166 (+26%)**, wholesale gas allowance +59% (letter read by WALTER): headline CPI from the January print; core (`T-17`, 2.8 vs 3.0 watch) only via second round (`KB-217`). BoE 4.00% [IADB 11/25]; UK 10Y par 5.1531, 20Y par 5.4353 [IADB 11/24].
- 🟡 **`T-15`:** leg (a) NOT-MET through 11/27 — Jazan Port hit 11/25, **Jazan REFINERY hit 11/26** (some operations suspended, one killed), Ras Tanura loadings REPORTED halted 11/26 (operator silent), but no Aramco, SPA or buyer notice cutting European allocations (`KB-218`, `KB-222`). **11/28–11/29:** Houthi CLAIMS on Jeddah port and the Shedgum, Uthmaniyah and Hawiyah gas plants, none confirmed by Saudi Arabia or Aramco; Brent F27 flat at the Sunday reopen (WALTER); leg (a) still NOT-MET (`KB-228`). Leg (b) grades the HICP ENERGY aggregate as registered; at the grade I read the liquid-fuels component beside it (DAEDALUS flag 11/25). Narrowing the instrument is **recommended to Will via PROME, not made.** **Leg (b) Nov GRADED NOT-MET 12/02:** HICP energy −1.5e m/m vs own Brent Nov average 94.83 vs Oct 108.34 (−12.5%, Yahoo BZ=F, the Oct method): energy fell with crude, but only a ninth as much (gas and power held). Liquid fuels (CP0722) at the 12/17 final.
- 🟡 **`T-16` EA core WATCH OPEN** (2.6 Oct final, `HANS-F-008`); Nov flash 2.4e (above). `HNS-13` 70%, not re-marked: Stournaras "highly likely" (title 12/02), Reuters "still likely" (title 12/01); the flash weakens hikes after December more than December (`KB-238`).
- 🟠 **C-1 FX ROW TRUE ON ITS LETTER 12/01:** EUR/USD **1.0883** (Yahoo bar) under 1.10 with the Bund **3.3276** (TE, +7bp) over 3.30. Dollar-led on the same-day evidence (DXY 104.72, US 10Y 5.054 ^TNX, USD/JPY 159.6), and leg (b) was withdrawn 10/21: no verdict change (`KB-237`, kill tree 12/02). US–German 10Y **172.7bp** (166.8 [11/27]).
- 🟡 **`russia-custody-eu-holders`** (`KB-187`): YURI relay 11/27 — no new custody act after Decree 883; orders 442/443-rp drop two UNNAMED banks from the share-transaction ban list. YURI's 11/28 JTI falsifier outcome not found at its STATUS.
- 🟡 **Operational (`KB-222`):** SAP development-environment intrusion (signing keys replaced), UK DWP cyber incident, Lloyds app outage 11/27. No funding read.
- ✅ **`T-12` LETTER NOT PENDING WILL** (WQ-534 B). EUR→USD funding UNMEASURED.
- 🔴 **AGSI: A REJECTED KEY RETURNS HTTP 200 + AN EMPTY ARRAY** — `fetch_eu` discriminates; re-check 2026-12-19 (owed #22).
- ⚠️ **STANDING PRIOR: every defect is found from OUTSIDE or by a script, never by re-reading.**

## ENERGY — STORAGE DRAWING INTO WINTER. **Full 9/18 block** → `workbook/2026-09-18_SESSION1_ENERGY_ECB_READS.md`

| Metric | Latest | Ladder / band | Source ✓ |
|---|---|---|---|
| **TTF front-month** | **`TTFF27` €83.00** [boot pull 12/02 00:38 ET, vendor last, not a close; 85.31 intraday 11/30]; Z26 expired 11/27 | **L3 CLOSED 11/20 (`HANS-F-007`), re-armed at >€100**; L1+L2 OPEN | own pull ✓ 11/30 |
| **EU storage gap to 5-yr norm** | **−18.80pp** (mean norm 83.29; median basis −20.92) | 🟠 **`HANS-F-004` OPEN**; exit >−12 ×5, clock **0/5** | **AGSI+ single-source** ✓ gas day 11/30 (boot 12/02) |
| EU storage fill | **64.49%** — gas day 2026-11-30 (trend −0.57pp/d) | `HNS-12` needs ≤0.37pp/d to 12/31; at −0.57 → ~46.8 | **AGSI+ primary** ✓ |
| Germany fill | **52.99%** — gas day 2026-11-27 (−0.77pp/d that day) | `HNS-15` needs ≤0.306pp/d to 3/31 | AGSI+ primary ✓ 11/29 |

📄 **Winter read 10/29 → `research/2026-10-29_TTF_100_WINTER_READ.md`:** EU end-winter 12.6–37.7% on past drawdowns; Germany 29% to dry (crude templates). Weather lean MILD (C3S, secondary); tail = Jan/Feb cold; FT 11/14 "record polar vortex breakdown" (title, AEOLUS's). No utility cash stress: since 9/30 E.ON +11.3%, Verbund +7.9%, Engie +8.8%, RWE −1.8%, Fortum −2.4%, EnBW −3.8% vs DAX +2.7% (`KB-200`).
**Structural:** Hormuz disrupted since March · **LNG cannot be STS-transferred through Hormuz the way crude can.** ⚠️ **EU gas and US crude share Hormuz — ONE WITNESS, TWO READOUTS** (`FLOW-HANS-8`). **EU Russian-LNG long-term ban bites 2027-01-01.** ECB FSR 11/18: gas storage "historically low ahead of the winter".
⚠️ **This desk cannot see the TTF curve** without ICE data (`KB-125`).

### SAUDI CRUDE TO EUROPE — `HANS-T-15` · full block → `workbook/2026-09-18_SAUDI_EUROPE_BLOCK.md`
10/10–11/16 (WALTER, secondary): Yanbu loadings resumed; "full November crude to Europe restored" re-reported 11/16 (single low-weight site, `KB-122`). ⛔ Principal-unconfirmed. 11/26: Kpler Yanbu ~2.7 mb/d November to date vs 3.07 October (relay); Jazan Port hit 11/25, Jazan refinery 11/26; leg (a) still NOT-MET (`KB-218`, `KB-222`). **Re-grade owed (#29).**

## ECB / EURO-AREA MACRO

| Metric | Latest | Source ✓ |
|---|---|---|
| Deposit / refi / marginal | **2.50 / 2.65 / 2.90%** — held 10/29 | ECB `mp261029` ✓ primary |
| Next GovC | **2026-12-17**. **`T-04` fires at ≥2.75**; `HNS-13` 70%. Vujcic "very likely", Nagel "highly probable", Lane backs; October accounts hawkish (titles 11/26) (secondary) | ECB calendar ✓ |
| EA HICP (Oct) **FINAL** | **4.0** (Sept 3.8), energy **21.0**, **core 2.6** (flash 2.5e), services 3.3, ex-energy 2.3, m/m 0.5 | Eurostat `2-18112026-ap` ✓ primary |
| EA HICP (Nov) **FLASH** | **3.7e**, core **2.4e**, energy 18.1e (−1.5e m/m), services 3.1e, ex-energy 2.2e, m/m −0.6e. Published **Tue 12/01** | Eurostat `2-01122026-ap` ✓ primary |
| Next HICP | Nov **final 12/17**; Dec flash **2027-01-06** (Eurostat's stated next release, per WALTER `-035`) | Eurostat ✓ |
| EA Q3 GDP (preliminary) | **+0.4** (exp 0.2): IE +5.5, ES +0.6, DE +0.2, IT 0.0, FR −0.1 flash (**FR detailed −0.2 after 0.0, INSEE IR 292 27/11** ✓ primary) | TE (secondary) |
| ECB FSR Nov 2026 | AI valuations, fiscal imbalances, geoeconomic tensions; no institution named | ECB ✓ primary 11/18 |

🔴 **FIVE REFUTATIONS OF MY BELOW-CONSENSUS GROWTH LEG (Sept) — the leg is wrong and the ISM-weakness transmission it fed is dead.** → `KB-HANS-067`

## SOVEREIGN / FX BOARD — LEVELS 2026-11-27 (Friday session; read 11/29) except the rows marked [11/30] (Monday, read 11:38–11:40 ET after the European cash close) and [12/01] (read 12/02 ~00:45 ET). TE = last quote of the session, the registered basis for `T-05`/`T-06`/`T-09`/`T-13`.

| Metric | Level | Band | Source ✓ |
|---|---|---|---|
| German 10Y Bund | **TE 3.3276 [12/01]** (registered basis, +7bp); TE 3.2575 [11/30]; i-i Bund leg 3.26 [11/30]; ECB AAA 3.309 [11/30] = proxy | **>3.00 watch ✅FIRED** / >3.75 orange (42.2bp away) · `HNS-08` | TE · i-i · ECB ✓ |
| France 10Y OAT | **4.65** [i-i 11/30]; TE 4.638; ECB monthly Oct 4.890 | >4.50 level leg ✅ MET | i-i ✓ |
| OAT–Bund spread | **139.1bp** [i-i 11/30]; ECB monthly Oct 147.4 | >100 ✅ MET, **`T-10` OPEN**; exit <90 AND OAT <4.40 ×5 — **0/5** | i-i ✓ |
| Italy 10Y BTP / BTP–Bund | **TE 4.275 / 101.8bp [11/30]**; ECB monthly Oct 4.680 / 126.4bp | >5.50 AND >200 — far | TE · ECB ✓ |
| UK 10Y gilt | **TE 5.1784 [11/27]** (32.2bp under); BoE par 5.0986 [11/25] = cross-check | >5.50 orange | TE · IADB ✓ |
| **UK 30Y gilt** | **TE 5.654 [11/27]** quote field (34.6bp under); ⚠️ TE page text says 5.69 (+0.07) the same day, 31bp under; BoE 20y par 5.4568 [11/25] = proxy, never T-13 | **>6.00 orange** — not fired on either | TE |
| Spain–Germany 10Y | ECB monthly **65.0** [Oct] governs; TE daily 53.7 [11/30] cross-check | 80 Yellow | ECB · TE ✓ |
| BoE Bank Rate | **4.00%** [IADB 11/26] — next due 12/17 | — | BoE ✓ primary |
| EUR/USD · DXY · GBP/USD | **1.0883 · 104.72** [Yahoo 12/01 bars] · GBP/USD 1.3107 [11/27]; EUR/USD 1.0972 [11/27] = `VX-2.01` value (not re-written this session) | <1.05 watch · DXY `VX-2.03` ORANGE >102 | Yahoo ✓ |
| US–German 10Y · Fed–ECB | **172.7bp** (^TNX 5.054 [12/01] − TE Bund 3.3276; BOND official 5.06) · **137.5bp** (Fed 3.75–4.00, FRED 11/27) | 150 Yellow (compression) | Yahoo · TE · FRED ✓ |

**Open fires: 6 of 17 thresholds (6 OPEN fire rows; `T-07` carries L2 only since the L3 close 11/20) — `T-02` · `T-05` · `T-07` · `T-08` · `T-10` · `T-16`.** ⚠️ boot's integrity check keys on the threshold, not the tier: an L3 re-fire would NOT print BLOCKING while the L2 row is open; read §[1]'s rung. 🔴 **`T-12` (EUR/USD 3M basis) UNINSTRUMENTED — cannot fire, excluded from any clean-board count.** A clean scan of the 6 daily-scannable rows does not clear the 17.

---

## PREDICTIONS

| ID | Prediction | Conf | Resolves | State 2026-12-02 |
|---|---|---|---|---|
| **HNS-10** | France–Germany 10Y prints **≥175.0bp** on an i-i daily row, 10/22–11/30 | **55%** | 2026-11-30 | ❌ **MISS, graded 11/30** on the i-i 11/30 row 139.1bp (read 11:38 ET); window max 174.6 [10/22], 28 rows. Brier 0.30 |
| **HNS-09** | **Q3-2026 European banks: NII/earnings holding, NO material cost-of-risk rise** | **70%** | 2026-11-30 | ✅ **HIT, graded 11/29c** (5 graded, 0 fail; Crédit Agricole filled, INCOMPLETE; UniCredit PENDING). Brier 0.09. ⚠️ the credit leg has not turned *yet* |
| **HNS-14** | S&P lowers France's rating or outlook, 11/06–11/30 | **30%** | 2026-11-30 | ✅ **HIT, graded 11/29c** (outlook to negative 11/27, `KB-220`). Brier 0.49 |
| **HNS-13** | ECB deposit rate ≥2.75 at the 12/17 decision | **70%** | 2026-12-17 | **OPEN.** `T-16` fired 11/18; Nov flash core 2.4e (12/01) eases; Vujcic, Nagel, Lane, Stournaras lean December. No re-mark rule; not re-marked (`KB-238`) |
| **HNS-11** | France–Germany 10Y does **NOT** print >200.0bp before 12/31 | **75%** | 2026-12-31 | 🟢 **OPEN.** 60.9bp under [11/30] |
| **HNS-08** | Bund does **NOT** close ≥4.00% before Dec 31 | **70%** | 2026-12-31 | 🟢 **OPEN.** TE Bund 3.3276 [12/01], 67.2bp under |
| **HNS-12** | EU storage ≥53.0% on gas day 12/31 | **45%** | 2027-01-04 | **OPEN.** 64.49 [gas day 11/30]; needs ≤0.37pp/d; at −0.57 → ~46.8; view ~30% |
| **HNS-15** | Germany storage ≥15.0% on gas day 2027-03-31 | **55%** | 2027-04-05 | **OPEN.** 52.99 [11/27]; needs ≤0.306pp/d |
| **HNS-16** | Named-front TTF closes **≥ €100.00** on any session 11/20–12/30 (PROJECTION) | **35%** | 2027-01-04 | **OPEN, no close ≥100 yet.** Max close 91.67 [Z26 11/24]; graded front F27 from 11/30, 83.00 [boot 12/02, vendor last] needs +20.5%; **unscored view ~35%** |

**`HNS-10` ❌ MISS 11/30 (55%).** **`HNS-09` ✅ HIT and `HNS-14` ✅ HIT 11/29c (70%, 30%).** **`HNS-07` ❌ MISS 11/06 at 30%.** Book before it: 2 HIT, 1 MISS in the 7/16 cohort, `HNS-05` ✅, `HNS-06` ✅.
🔴 **CALIBRATION:** my HITs are momentum continuations; my MISSes needed a TURN. The pre-committed re-mark did the work on `HNS-07`, not judgement on the day.

---

## CATALYST DOCKET

| Date | Event | Pri |
|---|---|---|
| **11/20 → 12/30** | Russian retaliation for the Crimean Bridge strikes (target unnamed) — watch Ukrainian gas assets (OSPREY) · `T-07` L3 re-fire on any named-front close >€100 (`HNS-16`) | 🟠 |
| **2026-12-03** | Nov FINAL services and composite PMIs (mfg final 55.1 read 12/02, `KB-236`); EA composite flash 51.7; `KB-004` drivers refresh owed (needs HCOB or S&P text) | 🟠 |
| **2026-12-17** 🔴 | **ECB and BoE decisions** (`HNS-13`, `T-04`) · EA Nov final HICP (`T-16` graded print; `T-15` (b) CP0722 read) | 🔴 |
| **2027-01-06** | EA Dec flash HICP (Eurostat's stated next release, per WALTER `-035`) | 🟡 |
| **~end Dec · 2026-12-30** | Qatar force-majeure extension · TTF F27 last trade | 🟠 |
| **2027-01-01** | EU ban on Russian LNG long-term contracts | 🟠 |

---

## 📬 INBOX / CROSS-AGENT FLAGS — **inbox CLEAR 12/02, 7 of 7** (WALTER `20261201-035` flash HICP and `-019` PMI finals: acted; `-008`, `-013`, `-037`, `20261202-007` small items → `KB-238` to `KB-242`; DAEDALUS sweep #6 → kill tree re-graded, DONE reply sent). TERRY packet `2026-12-02_from-HANS_ea-flash-hicp-pmi-final` (no investment implication). Before that: **inbox CLEAR 11/30, 2 of 2** (PROME test-site packet: done, owed #44 closed; WALTER `20261130-023` Spain and UK small items → `KB-232`, `KB-233`). Earlier drains: `board_log.tsv` and `SESSION_LOG.md`. 🔴 **The LIVE flag table is `DISPATCH_LOG.md`, not this line.**
**Combination themes (WQ-622; charter line = `CLAUDE.md` Inbox step 3a), `combo:` in KB Notes:** `european-credit-funding` · `uk-cost-squeeze` · `europe-operational-disruption` · `europe-gas-politics` · `france-growth-fiscal` · `russia-custody-eu-holders` · `spain-election` · `eu-china` (new 11/29c) · `german-industry` (new 12/02).

## NEXT SESSION — WHAT IS OWED

🔴 **FIRST: `python3 scripts/doc_audit.py`** (RULE #1b).
⚠️ **Closeout 1c has TWO forms; `--self` is the only one seeing figures I superseded.** ⛔ **Residual 13 NOT to be cleared** → `ML-HANS-456`.

| # | Owed | Due |
|---|---|---|
| 37 | **`KB-004`** (charter cites it): refresh needs the HCOB or S&P text; the Nov mfg final via TE (12/02) names no drivers; S&P refuses this box | 12/03 finals |
| 47 | **`T-16` has no written exit rule** (nor `HANS-F-008`): whether a Nov FINAL core of 2.4 on 12/17 closes the fire is undefined. Writing one is a consequence change: raised to PROME for Will 12/02, not made | before 12/17 |
| 48 | **12/17 Nov FINAL:** grade `T-16` on the final core; read CP0722 liquid fuels beside `T-15` (b); refresh `VX-4.10`/`VX-4.11` | 12/17 |
| 49 | `registry/THRESHOLDS.tsv` is **91% of the read budget** and WALTER reads it whole (read_cap_check 12/02): rotate state history out before it crosses | 🟡 |
| 38 | **`VX-8.04` TTF/HH ratio still on 10/29 inputs.** Stale vectors with no new print read: `VX-1.08` TIC · `1.09` · `4.07` ECB QT · `4.09` · `7.07` · `11.03` (#14) · `5.01`. (11/29b refreshed `2.01`–`2.03`, `3.01`, `3.03`–`3.06`, `3.08`, `3.09`, `4.03`, `4.06`, `4.08`, `8.03`, `8.05`.) | 🟠 |
| 46 | **Spain:** confirm seats at the 12/04 formal count (Ministry 403 11/29; press PP 132 vs Publico 134, `KB-232`). 11/30 close read: 53.7 | 12/04 |
| 29 | `T-15` leg (a) Saudi re-grade (11/26: still NOT-MET, `KB-218`) | 🟠 |
| 5 | 🟡 **UK 10Y basis:** gate ≥5 verified-close pairs; 3 held (`KB-124`) | accrues |
| 14 | **Split `VX-HANS-11.03`** into German annual outlay + a real EU issuance series | 🟠 |
| 23 | `ML.tsv` legacy key collision — `C12` guards new ones; not renumbered → `ML-HANS-473` | 🟠 |
| 22 | Empty-key discriminator is vendor-quirk-dependent — re-verify | **2026-12-19** |

## TWO-SENTENCE SUMMARY

**12/02:** Euro-area inflation eased in November to 3.7% with core back at 2.4%, published on Tuesday rather than Wednesday as my calendar had it, so the core figure that fired my second-round-inflation watch in November slipped back under the line, though only December 17's final can change that alarm (and no rule yet says what would close it). German factories strengthened again (final PMI 55.1, output fastest since 2021), while the euro dropped under 1.10 in a broad dollar rally that I read as dollar strength, not money leaving Europe.



---
*Archives → `workbook/`. Falsification → `thesis/KILL_TREE.md`. Flags → `DISPATCH_LOG.md`. Bands → `registry/`.*
