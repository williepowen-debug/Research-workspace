# FALCON — Exit Protocol & Falsification Criteria (v4)

**v4 2026-11-06** (DOCKET L977, §5 trigger fired on the dated limb and on FAL-06 resolving; bounded under WQ-626 A). Scope of v4: §0 result of FAL-06, §1 and §3 stamps, the pointer from FAL-06 to FAL-08, §5 re-dated. **No gate, band, threshold or mark changed; §2a is byte-identical to v3.** **v3 (2026-10-01 → 11-05) archived VERBATIM at `archive/EXIT_PROTOCOL_archive_2026-11-06.md`**, checked by `grep -F` before this edit. **v2 at `archive/EXIT_PROTOCOL_archive_2026-10-01.md`**, which holds the D 75→85 letter.
**Last weekly review 2026-11-04; next 2026-11-11.** Current marks and evidence are in STATUS.md.

**Amended 2026-10-01 ~21:5x ET:** production rung D 85→ 92 REGISTERED by Will (WQ-355) and encoded at §2a; no other change.
**Amended 2026-11-19 (FALCON, PROME prome-36 wake):** §1 row 2 wording replaced by the Draft wording block of `proposals/2026-11-18_thesis-kill-2-instrument-draft.md`, byte for byte, as Will ruled (WQ-720 A, 2026-11-18 12:10 ET, relayed by PROME packet of 11/18). It names the instrument (IMF PortWatch `chokepoint6`, `n_total`), reads "10 days" as each of 10 consecutive calendar days at 45 or more, and makes a missing print break the run. No level, other kill row, rung or gate changed; §2a byte-identical.
**This is FALCON's live falsification rail.** `STATUS.md` is canonical for marks; `thesis/PREDICTIONS.tsv` is canonical for prediction text. Where a condition is also a prediction, this file REFERENCES it (HAW-10) and never restates it.
**Why v3:** v2's §1 tested "the CRUDE leg of the premium regime", and that leg is falsified on the letter (FAL-05 FAILED 9/28). A kill table framed around a falsified premise needed re-framing, not annotation. v2 had also grown to 44,914 B, over the fleet read cap, through in-place amendments.

---

## 0. THE REGIME, STATED AS TWO TRUE STATEMENTS (carry both; never let one rescue the other)

| Statement | Basis |
|---|---|
| **On the letter:** the crude premium regime is falsified. FAL-05 (registered crude-leg test) FAILED on route (c): Yanbu crude loadings were suspended ≥72h from 9/11 on two dark-fleet-capable vendors. The D 75→85 rung fired; **D 85 stands** | Kpler blog 9/17 · Vortexa via Argus/OilPrice 9/15 · `reports/2026-09-28_fal05-FAILED-route-c-and-d85-rung.md` |
| **On the composition:** the 9/11–9/28 loss was a **ROUTE loss**, not a demonstrated **BARREL** loss. Aggregate Saudi crude reached market by re-routing | Sept Saudi exports >5 mb/d (Bloomberg 9/28) · Aramco CEO 9/24 *"We never stopped"* · Kpler 7-day Saudi loadings 8.5 mb/d, "highest of the war" (AGBI 9/30) |
| **FAL-06 result, added 2026-11-06:** CONFIRMED at 70%: no route fired on available evidence 10/1 to 11/5. This supports the composition statement and does **not** erase the letter statement. ⚠️ Route (c) was never graded because no weekly vendor print was published, so this is **not proof that no net loss happened** | `thesis/PREDICTIONS.tsv#FAL-06`, KB-399 · Kpler Saudi October-to-date −15% to −19% vs September, wrong basis, Vortexa steady (Reuters 11/3) |

**Molecule split (unchanged since 7/30):** GAS supply-loss since 2026-03-24 (Ras Laffan FM) · PRODUCT supply-loss since 2026-07-27 (Jazan) · CRUDE: route loss 9/11–9/28 (letter fired); net barrel loss NOT demonstrated; **FAL-06 CONFIRMED 11/06** with route (c) ungraded. **Live test FAL-08** (registered 2026-11-06, resolves 2026-12-31) tests a STATED crude loss from new hostile action; it cannot see an unstated barrel loss, and export flow is BRENT's.
**Four quantities, never collapsed:** nameplate ≠ routed flow ≠ stated offline capacity ≠ net supply loss.

---

## 1. THESIS KILL — exit 100% of the geopolitical overlay (all 7 required; status 2026-11-06)

| # | Kill condition | Status |
|---|---|---|
| 1 | Ceasefire signed AND credibly held 72h+ (a pause is not a ceasefire) | ❌ No ceasefire: US struck Qeshm 11/2; VELOS SAPPHIRE hit 11/4 23:20Z, one killed; Iran claims more tanker hits 11/5; proposals in mediation, no signed text |
| 2 | **2. Hormuz verifiably reopened:** mine clearance complete AND, on the IMF PortWatch daily chokepoint series for the Strait of Hormuz (`Daily_Chokepoints_Data`, `portid = chokepoint6`, field `n_total`, all vessel types), a total of **45 or more transits on each of 10 consecutive calendar days**. 45 is the first whole number above half of 88/day, the median of this same series over 2025-02-28 to 2026-02-27. Grade only published print-days, on the series as it stands when graded. A calendar day with no print breaks the run. No other tracker's count substitutes; if PortWatch cannot be read, this limb is UNGRADEABLE, never graded on a substitute. | ❌ PortWatch 2/88, 0 tankers (newest print 11/15, own run 11/19, DEEPENING); no day at 45 or more since 6/25. Iranian mine claims unverified; clearance not complete. **Wording encoded 2026-11-19 per WQ-720 A** (Will 2026-11-18 12:10 ET, "719 A, 720 A approved"); level unchanged (half of 88); prior wording verbatim in `proposals/2026-11-18_thesis-kill-2-instrument-draft.md` |
| 3 | War-risk normalized: Hormuz hull premium back toward 1–3% | ❌ 6–10% (FT brokers ~10/06, WARRISK row, EXPIRED); WC-Saudi ~3% vs 0.1% baseline (9/24, EXPIRED). No newer quote; cannot show normalization |
| 4 | Brent sustained below $80 (BRENT's number; "sustained" duration bar still owed) | ❌ Live pull 2026-11-29 22:42 ET (`FORGE/tools/market-data/fetch.py`, Sunday-evening non-session bar, Monday's session, not a settle): BZG27 $91.60, the contract pinned from Mon 11/30 under BRENT's roll rule (BZF27 $95.63 last trades 11/30), $11.60 above $80 (KB-585). Earlier pull 11/29: BZ=F $90.84 close Fri 11/27 (half-day), FRED Brent spot DCOILBRENTEU $91.80 on 11/24. **Series and roll rule supplied by BRENT 11/29 21:23 ET (pinned front ICE Brent contract, settle or labelled VWAP proxy); wording with the 20-session bar drafted for DAEDALUS ratification, `reports/2026-11-29_kill4-duration-bar-wording-draft.md`, DOCKET L1322 12/02; NOT ENCODED.** BRENT owns the number (series and level). The duration bar is FALCON's to propose under Will's 8/17 ruling (spec batch item ③, `PROME/proposals/2026-08-17_war-triad-spec-batch-RULED.md`); Set by FALCON 11/29 at 20 sessions with a base rate (`PROME/inbox/processed/2026-11-29_from-FALCON_fix-now.md`; Will told 11/29, may strike it); not in force until ratified and encoded. *(Corrected 11/29: this cell read "January $98.29 11/5 [EST] per BRENT; BRENT owns the number and the duration bar"; the second half misread the 8/17 ruling.)* |
| 5 | Blockade lifted | ❌ In effect; Tehran still demands it end (Gulf News 11/5) |
| 6 | Emergency Fed facility (BTFP 2.0 class) — overrides all stress | ❌ None |
| 7 | Iran-aligned axes stand down (Tehran, Houthi, Iraqi militias) | ❌ None; Houthi fire on Saudi Arabia continues 11/5; Iraqi militias threaten response (CTP 11/2, not re-read 11/06) |

**0/7.** Two-clock insight (durable, from March; archive §6): the headline trade unwinds in minutes, physical normalization (demining, insurance, re-contracting) lags months. Do not exit the fundamental view on a headline.

---

## 2. SCENARIO LADDER — 3-tier B/C/D (no Scenario A)

**Marks B 1 / C 14 / D 85** (re-marked 2026-09-28 by the registered rung; last full review HELD 2026-11-04; next due 2026-11-11 — §5 governs these dates; reconciled 2026-10-30 on DAEDALUS falsification sweep #5). Mark moves are by registered letter only. A mark reverts only via a registered downgrade trigger.

| Move | Registered trigger | Status (dated per row) |
|---|---|---|
| D → C | Strikes halt 72h two-sided (necessary, not sufficient: HAW-06) | ❌ Newest reported hull event UKMTO 197-26, unnamed, 11/5 22:00Z (KB-411); last named hull hit VELOS SAPPHIRE 11/4 23:20Z (KB-395); US strike 11/2; Saudi-Houthi exchange 11/6 (KB-415). No 72h two-sided halt has started. **The downgrade test THESIS v3.0 pre-registered on a FAL-06 CONFIRMED was run 11/06: NOT MET, D 85 HELD (KB-403)** |
| C → B | DATED Oman/Doha framework AND verified Hormuz reopening steps | ❌ October 26 close: L229 LAPSED / NOT VERIFIED AS AGREED. Oman describes a temporary outline with political obstacles; no qualifying permanent agreement or verified reopening. KB-340; evening report. |
| B → below 5 | Strikes resume | ✅ fired 7/29 |
| C → D | Resumed strikes OR a confirmed capacity loss | ✅ fired 7/27–29 |
| D → 75 (trip) | class-(iii) hull total loss | ✅ fired 9/5 (M/T Kylo) |
| **D 75 → 85** | (a) iii-A total loss · (b) FAL-05 FAILS · (c) hit IN a GCC port/anchorage · (d) US service member KILLED on/after 9/8. **Canonical letter, immutable, verbatim: `archive/EXIT_PROTOCOL_archive_2026-10-01.md` §2** (registered by Will 2026-09-08; clarifications `reports/2026-09-08_theater-catchup-and-ladder-proposal.md` §3.5) | ✅ **FIRED 2026-09-28 on (b).** One move; cannot fire again |
| **D 85 → 92 (production rung)** | **REGISTERED 2026-10-01 by Will** (21:40 ET, verbatim *"all with your recs"*, WQ-355; FALCON's §1a draft as written; minor-damage hits COUNT). **Canonical letter, immutable: §2a below.** | ARMED · not fired |

### 2a. Production rung D 85 → 92 — registered letter (revision only via PROME → Will, prospective, with a base rate)

**FIRES** when a **hostile-action strike** on a **Gulf-ally crude PRODUCTION-class facility** is **confirmed by a counting source**, strike on/after **2026-09-29**. **A TARGETING threshold, not a damage threshold: a minor-damage hit (Abqaiq 7/27 class) COUNTS.**

| Element | Letter |
|---|---|
| Gulf-ally | Saudi Arabia · UAE · Kuwait · Qatar · Bahrain · Oman |
| Production-class (IN) | oil/condensate field wellheads and gathering · gas-oil separation plants (GOSPs) · central processing facilities · crude stabilisation plants (Abqaiq, Khurais CPF class) · offshore PRODUCTION platforms |
| NOT production-class (OUT) | pipelines and pumping stations (route) · export terminals, SPMs, loading berths (route) · refineries (Jazan class) · gas plants, LNG trains · storage tanks · drilling rigs · tankers · power/desalination |
| Counting sources (must confirm BOTH the hostile strike AND an IN-class facility) | the state (Saudi MoE/SPA/MoD · Kuwait MoD/KPC/KOC/KUNA · UAE MoD/ADNOC/WAM · QatarEnergy/QNA · BNA · ONA) · the operator (Aramco statement or Tadawul disclosure; ADNOC; KPC) · CENTCOM/DoD naming the facility · a named wire (Reuters/Bloomberg/AP) citing a named official OR ≥2 independent industry sources, and naming the facility class |
| NEVER count | satellite thermal or plume imagery (FIRMS, Meteosat, Sentinel) · OSINT accounts · claimant media (Saba, Al-Masirah, IRNA, Tasnim, Fars, IRGC/Houthi statements, Yemen Press Agency; attribution only after a counting source confirms) · aggregators/Substacks · unverified video · prediction markets · a capacity share quoted as a loss |
| Moves | **D 85 → 92; C 14 → 7; B stays 1** (floor, disclosed). One move; cannot fire again |
| Does NOT | fire FAL-06 · touch §1 · constitute a trade signal — WQ-192's stand-down on new energy capital holds |
| VOID | within 7 days of the fire, a counting source attributes the event to a non-hostile cause, or the confirming wire retracts ⇒ VOID, marks revert the same day. After 7 days, reversion only via the §2 downgrade triggers |

⚠️ **Caveats that travel with this letter (WQ-355):** the base rate rests on **two past episodes** (April Khurais/Manifa · Abqaiq 7/27; ≈24% P(≥1 in 30 days)); the **counting-source list has not been independently reviewed**; the rung **moves scenario numbers only** — no trade follows, WQ-192 holds, FAL-06 is not fired by it. **The 9/29–9/30 Ghawar/Ain Dar-area heat stays NOT ESTABLISHED** (FIRMS and OSINT only; re-checked 10/01 ~21:5x ET, no counting source). Derivation and acceptance tests A1–A6: `reports/2026-10-01b_production-rung-proposal-fal06-rewrite.md` §1.

---

## 3. SCENARIO D CONFIRMATION INDICATORS (8; status 2026-11-06)

| # | Indicator | State |
|---|---|---|
| 1 | Confirmed CRUDE capacity offline — governed by the live crude prediction's text (now **FAL-08**) | 🔴 LIT 9/28 on FAL-05's route-(c) fire; net barrels not demonstrated; FAL-06 CONFIRMED 11/06 with route (c) ungraded. The lit state stands, no repeat clause |
| 2 | Second salvo at Yanbu, or the Petroline | ✅ FIRED 9/11 (Petroline limb, MoE shutdown). No repeat clause |
| 3 | US strike tempo NIGHTLY, or the US target set crosses into energy | ✅ energy limb FIRED 9/5 (tankers) · ❌ nightly limb: not established. US strike on Qeshm 11/2 confirmed; officials describe undated limited strikes in recent weeks (KB-379), so "no US strike since 9/8" is withdrawn as a coverage statement |
| 4 | Iraq/PMF backlash turns kinetic; next rung = a damaging follow-on | 🔴 firing on the actor axis since 7/27 · ❌ no damaging follow-on at the 9/30 withdrawal deadline (US out of federal Iraq 9/30) |
| 5 | Casualty ratchet (`domain/CASUALTY_RATCHET.md` §2) | 🔴 RED recorded-killed rate-step, recomputed 11/06: 23 October 8–November 6 versus 5 September 8–October 7; one 10/10 event is 12 of the 23. Injury comparison incomplete; no fresh firm ORANGE ratio. WQ-434 class-step anchor 9/8 unchanged. See domain/CASUALTY_RATCHET.md §3 and CASUALTIES.tsv. |
| 6 | Vessel confirmed SUNK / mine detonation on a hull | ✅ Fired September 5, no repeat clause. **[Nov6 receipt]** UKMTO 197-26 waterline explosion, cause unstated, not a confirmed mine; census 7; FAL-12 tests the mine claim (KB-411/417). October 26 census 5 confirmed (class i1 / ii2 / iii-B2 / iii-A0); Cape Dao dispute resolved on own IMO Sunk and NAVAREA 403/26, KB-341. Old non-tanker episode, WQ-431 HOLD. No named-hull mine detonation established by the reviewed evidence. **[Nov4 receipt]** Census 7 (SELAT STORM, NAVAREA IX 425/26; IMO table still "Damaged"). IRGC mine claims 10/29–11/4 remain claim-only. No repeat clause. **[Oct30 receipt]** LOUISE 1 (UKMTO 187-26, 10/29): two explosive devices attached above the waterline detonated on a named hull ('limpet' per Reuters' security sources), not sunk — the limb's substance is met at C2, but #6 has no repeat clause ⇒ no ladder effect (KB-370). Census 6 unchanged. |
| 7 | Bypass breakage: Fujairah+Sohar below the ROLLING floor AND transits collapsed — read the floor from a live `bypass_watch.py` run, never from a document | Two-port gauge RESTORED (Sohar back upstream, DAEDALUS item 4 overtaken). Own run 11/04: newest print 10/30, combined trail-14d 108,790 t/d vs run-time floor 34,234, HOLDING. Predates the November hull run; not a current all-clear. Empty-series guard kept. |
| 8 | WC-Saudi war-risk rising from 0.1% (transit → origin migration) | 🔴 LIT 9/28 (~3%, Reuters 9/25) |

**Indicator posture:** seven previously lit/fired limbs remain carried; #5 RED rechecked on 11/06 windows; #7 HOLDING to 10/30, not re-read 11/06 (PortWatch rate limit). No barrels are inferred from indicator counts. FAL-08 governs a stated crude loss; no FALCON row now tests net barrels, BRENT holds flows.

---

## 4. CROSS-AGENT THRESHOLDS (the owner's value governs; I carry none)

| Threshold | Owner |
|---|---|
| Oil below pre-war for 5+ sessions → de-escalation confirmed | BRENT |
| VIX sustained <20 for 2 weeks → market shrugging off the conflict | HENRY (level and duration both theirs) |
| HY OAS break | LIQUID / REGINALD |

---

## 5. TIME-BASED REVIEW (the reader of every date below = closeout step 11, which compares each date to today)

- **Scenario review every 7 days.** Last full review: **2026-11-18, on date, HELD B 1 / C 14 / D 85** (`reports/2026-11-18_weekly-review-gate001-tk2.md`, KB-515). **Next due 2026-11-25.** Prior: 2026-11-11 on date, HELD; re-read 2026-11-13, 11/16, 11/17 (three wakes), all HELD. *(State cell re-stamped 2026-11-13 at closeout step 11; it still read 11/04 and 'next due 11/11'.)*
- **Rewrite trigger (DATED):** FAL-08 resolving (by **2026-12-31**) · a fifth belligerent axis · a dated Iran-Oman PERMANENT-corridor framework · a third class-(iii) hull loss · or **2026-12-31**, whichever is first. *(Discharged 2026-11-06: the prior trigger fired on 11/05 on the dated limb and on FAL-06 resolving; this v4 is the rewrite. Prior checks are in the v3 archive. Census 7, class (iii) 2. **Reader:** closeout step 11 compares these dates to today.)*
- **Cap discipline:** this file is a boot-adjacent reference; keep it under the read cap by moving resolved detail to `archive/`. Do not amend it in place past the cap (the v2 failure).

---

## 6. ARCHIVE

v3: `archive/EXIT_PROTOCOL_archive_2026-11-06.md`. v2 (with v1 March content in its own §6): `archive/EXIT_PROTOCOL_archive_2026-10-01.md`. It holds the D 75→85 canonical letter, every dated adjudication 7/30–9/28, and the durable March insights (the Perera insight; the two-clock trade). Cite it as history; the letter in its §2 stays canonical for that rung.
