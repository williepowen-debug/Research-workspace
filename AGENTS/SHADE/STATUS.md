# SHADE STATUS

**Last Updated:** 2026-12-05T21:48-05:00 — PROME prome-ba Saturday catch-up (Will 12/5 21:36 ET): ★ S&P cut Delaware Life A- → BBB+ CreditWatch Negative 12/2 ⇒ SHD-03 HIT, ladder rung (2) MET; `T-SHADE-01` NOT MET at the 12/04 close; inbox 1+22 → 0 (§0ae). Prior header 11/29 23:14 (W3 ch 3, FHLB collateral, §0ad).
**Prior sessions:** 10/21 L726/L727 proposals; 10/15 L673 first grade; 10/10 L0 drain; 10/1 W1/ARI; 8/28 Delaware Life pause. Historical chain → `archive/STATUS_PRE-ROTATION_2026-10-01.md` (32,462 B, crc32 `8f171d07`, `tail -n +5`) / `archive/STATUS_PRE-ROTATION_2026-08-28.md`.

**Signal Status:** 🟠 **STRUCTURAL / LATENT INSURER-WRAPPER STRESS, ONE vector FIRING (single-name Delaware Life).** 🆕 **12/2: S&P cut Delaware Life A- → BBB+, CreditWatch Negative (governance); Fitch A- watch negative and AM Best A- negative unchanged (issuer table, 12/5). SHD-03 HIT; basis change, score at max.** **`T-SHADE-01` NOT MET at the 12/04 close (read 12/5):** level MET (HY 348 [12/02], 351 [12/01], LIQUID); sign 9/24→12/04 RAW wrappers −0.37% vs managers +7.27% ⇒ WQ-756 A branch, ADJ wrappers +1.68% ⇒ NOT MET. No dig. 10/10 owner fire stays PROVISIONAL. HY environment band RED 11/19 to 12/01 (377 peak [11/25]); **348 [12/02] YELLOW**. 11/26: Athene bought ~$2.4B of AI-linked paper in Q3 at AAIA. SHADE tests how insurers absorb, hide, finance or amplify fund stress; no cohort cascade proven.
**⚠️ KB WARNING:** `domain/sources/` 01–08 are Mar'26 vintage — check `LAST_REVIEWED` before citing.

---

## 0. WHERE EVERYTHING IS

| Surface | Holds | Treat as |
|---|---|---|
| **`STATUS.md`** (this) | Live verdict + rails (§0ad), top-line, vector dashboard (§3), stages (§4), forward calendar + ladder (§6), owners (§7), owed list (§10) | **Boot-read whole. Canonical on live state.** Budget 32,550 B; `python3 scripts/read_cap_check.py --agent SHADE` every closeout. |
| **`REFERENCE.md`** | §2 carried figures (§2Q Delaware Life primary) · §3D/§3R per-vector evidence · §4 map · §5 watchlist · §6M monitor rows · §8 questions | **On demand, by section. STATUS wins on disagreement.** |
| **`research/`** | Per-session deltas — **11/29 night: `SUNDAY_NIGHT_W3_CH3_FHLB_COLLATERAL_2026-11-29.md`** · **11/29 14:00: `FIX_NOW_READER_SWEEP_2026-11-29.md`** · **11/29: `CATCHUP_WQ756_GRADE_AND_INBOX_2026-11-29.md` (+ `L673_CLOSES_END_2026-11-27_read2026-11-29.json`)** · **11/26: `INBOX_DRAIN_AND_INSURER_AI_HOLDERS_2026-11-26.md` (+ `L673_CLOSES_END_2026-11-25_read2026-11-26.json`)** · 11/20: `L241_SVO_OVERRIDE_COUNT_2026-11-20.md` · **11/18: `L240_DLIC_Q3_FLOWS_AND_L185_CLOSE_2026-11-18.md`** · **11/6: `L673_CLOSE_READ_2026-11-06.md`, `L185_Q3_INSURER_READ_2026-11-06.md`** · 10/29: `L781_RATIO_ENCODE_AND_FIRST_READINGS_2026-10-29.md` · **10/10: `T-SHADE-01_FIRE_AND_L0_DRAIN_2026-10-10.md` (+ `tshade01_signleg_2026-10-10.py`)** · 10/1: `W1_OPACITY_LEGS_AND_CATCHUP_2026-10-01.md` · 8/28: `DELAWARE_LIFE_DISTRIBUTION_PAUSE_…`, `DELAWARE_LIFE_Q2_2026_STATUTORY_…`, `FABN_CANARY_RERUN_AND_AG55_…` | When a verdict needs its evidence. |
| **`archive/STATUS_PRE-ROTATION_*`** | Verbatim prior STATUS files | **Provenance only.** |
| **`instruments/FABN_SUPPLY_ADJUSTED_CANARY_SPEC_2026-08-13.md`** | S1/S2/S3 canary, no-bands rule | Before grading the canary. |

⛔ **Standing rules:** the session delta lives in `research/`; STATUS carries the verdict and live rails only · never raise the budget · rotate verbatim + crc-verify (**the 10/1 banner was written with the wrong offset and the crc caught it — same 15-B defect as 8/28; run the check, never trust the banner**).

---

## 0ae. 2026-12-05 21:50 — SATURDAY CATCH-UP: DELAWARE LIFE CUT TO BBB+ (SHD-03 HIT); `T-SHADE-01` NOT MET AT 12/04

**Record:** `research/CATCHUP_SHD03_TSHADE01_INBOX_2026-12-05.md` (+ `L673_CLOSES_END_2026-12-04_read2026-12-05.json`). Inbox 1+22 → 0+0. No threshold, band, gate letter or instrument moved. TERRY packet: no card (record §8).

| Read | Result |
|---|---|
| ★ **Delaware Life, S&P, 12/2** | **A- → BBB+, CreditWatch Negative**, governance; FABN (Delaware Life Global Funding) issue ratings also lowered (search excerpt). VERIFIED at the issuer's ratings table and update page (12/5); S&P's page refused (spglobal.com now a WQ-847 B stop). Fitch A- RWN (7/22), AM Best A- neg (7/31) unchanged. **Ladder rung (2) MET; SHD-03 HIT** (registered 30%). Vector #1 at max: basis change only |
| Issuer's affiliated share (its definition) | $20,076M = 41% of GA invested assets at 9/30; **$17,405M = 35% pro forma 11/16** after $2.7B of exchanges. ⚠️ Not my SSAP-25 line ($16,820M = 32.64% GA at 9/30): two perimeters, never merged |
| `T-SHADE-01` @ 12/04 close | Level MET (HY 348 [12/02], LIQUID). Sign 9/24→12/04: RAW W −0.37% / M +7.27%; ADJ W +1.68% ⇒ **NOT MET** (WQ-756 A). Diagnostic 11/27→12/04 both down, wrappers more (−1.13 vs −0.53): cannot grade. Endpoints 11/30–12/03 unassessed |
| SoftBank (PROME 11/30) | My 11/29 line "S&P negative since March" was wrong: S&P BB+ **Stable since 7/16**. S&P's 35% = level where S&P considers a downgrade, on S&P's LTV measure (>30%, RELAYED), not SoftBank's own 15.9% [9/30]. Two records corrected. AAIA SVF II read unchanged |
| Corrections | COR-20261201-01, COR-20261205-05 NO-OP: nothing of mine rested on the Mark-to-Swap levels or the June five-bank 9–11 bps range |

## Rotated sections — pointers

- **12/05** → `archive/STATUS_ROTATED_SECTIONS_2026-12-05.md` (crc32 `1797c136`, `tail -n +5`): §0ad (11/29 night: W3 channel 3 NOT REVERSED, BROCK writes W3; AAIA Q3 FHLB collateral cover 154% of CV, headroom $3,855.1M; Florida L784 insurer side no exposure) and the closed §6 rows NAIC Fall NM (read 11/29), DLIC Q3 (read 11/18), Athene Q3 deck + AAIA Q3 (done), C2 withdrawal test (executed 11/16), verbatim.
- **11/29 night** → `archive/STATUS_ROTATED_SECTIONS_2026-11-29-night.md` (crc32 `38f4414b`, `tail -n +5`): §0ab (WQ-756 A encoded; `T-SHADE-01` NOT MET at 11/25 and 11/27; ⚠️ its D:L183 cell is the error corrected in §0ad), §0ac (11/29 14:00 fix-now: six stale lines fixed), the older pointer stubs, the prior header stamps and the closed §6 rows MBA Q2 (FALSE, 9/29) and W1 (WQ-364 RULED 10/15), verbatim.
- Older: `archive/STATUS_ROTATED_SECTIONS_2026-11-29.md` (§0aa AAIA AI buys, §0z SVO count) · `-11-26` (§0y DLIC Q3) · `-11-20` (§0x 11/16 rows) · `-11-18` (§0w–§0m) · `-11-11`, `-11-06`, `-10-21`. crc32s are in each file's pointer stub (night file).

⛔ **GUARDS still live (from 10/1):** 12× leverage RETRACTED, filing says 5.1× · n=2 distributors of an unknown denominator, "paused" ≠ terminated; refutation pre-registered (probes close with no charges AND a distributor resumes ⇒ marker (0) FALSE POSITIVE) · never quote S2 without S1; never difference NPORT +37.8bp (pooled) against +40.2bp (paired). Guard (1) "no post-pause flow figure" RETIRED 11/18 (§0y, archived 11/26).

## 1. Top-line read

**Fund-level stress is BROCK's confirmed domain; a live insurer-wrapper systemic cascade remains unproven.** The fixed-window `T-SHADE-01` grade was NOT MET at the 11/6 close (read 11/6, dated reading); the 10/10 owner fire remains provisional. The conditional statutory dig tests collateral re-marking and overlapping insurer equity/lending exposure. A basket reading supplies no insurer loss by itself.

---

## 3. Signal dashboard

**Convergence index:** 5 🔴🔴 firing → 4 🔴 → 3 🟠 → 2 🟡 → 1 ⚪/🟢. Independence = shared-antecedent flag.

| # | Vector | Score | Independence |
|---|---|---:|---|
| 1 | Insurer asset-transfer / affiliated exposure | **5 🔴🔴 FIRING** *(since 7/27; 8/28 + 10/1 = BASIS changes, scale max)* | Independent |
| 2 | AMAPS / rated structured wrappers | 4 | Independent |
| 3 | Funding fragility: FABN/FHLB | 3 | Independent |
| 4 | Regulatory capital: NAIC/AG55/SVO | 2 | Independent |
| 5 | Ratings / valuation machinery | 3 | Independent |
| 6 | BROCK stress translation | 4 | ⟂ BROCK-owned; shares Q2 wave w/ #7,#8 |
| 7 | Insurer-lender double-jeopardy | 3 | ⟂ count the wave ONCE |
| 8 | Lee Robinson $1.8T insurer-short | 3 | ⟂ corroborates #7 |
| 9 | System transmission | 2 | ⟂ LIQUID/REGINALD/NEXUS-owned |

**Composite (#1–5,7): 20/30, unchanged.** ⚠️ **The firing vector is SINGLE-NAME and moved on mechanism, not realized loss — guard against reading it as cohort credit stress.** Per-vector evidence → `REFERENCE.md` §3D/§3R.

| Vector | Live read |
|---|---|
| **#1 Asset-transfer** | 🔴🔴 Delaware Life: affiliate-contingent **$16,822M = 32.82% GA** (pair: +2.75% $ / −2.85pp share). SSAP-25 filer-self-defined test. S&P **BBB+ CreditWatch Negative (cut from A- 12/2, §0ae)**. Marker (0) MET 8/28. 🆕 **11/18: $16,820M = 32.64% GA at 9/30 (flat); $2.7B of the parent exchange settled after quarter end; LP/equity received; DLIC paid $303.5M of an affiliate's bank loan (11/18, archived). Basis change, score at max.** ⚠️ No realized loss established; no newer enforcement disposition recovered, absence not proved. |
| **#2/#5 Ratings, AMAPS, Athene perimeter** | FiveQ2AMAPS positions$13.515B namedfloor; AHL/WHCOguarantee primary15%O, Ounknown. **Athene's US insurer detail PUBLIC quarterly**; economicallocation remainsmissing. ~$7.4B ≈ 85% of the ARI price landed at AAIA BY DATE — ⚠️ ARI identity UNDETERMINED by the 10/1 rule-based match (31.4% matched; `research/ARI_ATTRIBUTION_MATCH_2026-10-01.md`). Egan-Jones: 8/12 denial ≠ revocation, ladder 🟢 not advanced. |
| **#3 FABN/FHLB** | 🟠 kill-path-1 **YELLOW**; **Q3 deck (Bloomberg data as of 11/9, read 11/16): Athene 5Y FABN T+117, peer penalty +25.25 bp like-for-like / +21.33 bp ex-LNC** (Q2 deck T+110, J.P. Morgan 8/7; vendor changed); holder-side NPORT +37.8bp is a 6/30 estimate. RED bar >250bp or a pulled syndication, far. 9/30: S2 34.2%, FHLB room $3.9B (11/6, archived 11/18). |
| **#4 NAIC/AG55/SVO** | 🟠→🟡 Adopted AG55 + final2025YE template read: scoped/confidential analysis; dedicated L3/PIK/PLR fields absent there, blanket public mandate unsupported. Final2026 template unresolved; no frozen-spec change. |
| **#7–9** | Double-jeopardy lender leg refuted at named-entity level · Robinson allegation-grade · system 🟡/🟠: **HY 348 [12/02], 351 [12/01], LIQUID's series; environment band RED 11/19–12/01, YELLOW 12/02.** **`T-SHADE-01`: NOT MET at the 12/04 close (WQ-756 A branch, ADJ wrappers +1.68%), §0ae; earlier NOT MET 11/25, 11/27; 10/10 fire PROVISIONAL. Dig conditional on MET (§10 #8); score unchanged.** 🆕 Athene Q3 AI-credit buys ~$2.41B par (§0aa, archived 11/29): context for #7, no score move. |

---

## 4. Insurer-wrapper transmission map

**Full map → `REFERENCE.md` §4.** Stages: **1** BROCK fund stress → **2** assets move into insurer/captive/rated structure → **3** capital/rating treatment masks risk → **4** funding channel accelerates → **4b** distribution channel closes (liability-side inflow; added 8/28) → **5** system bridge. 🆕 **10/1: stage 2 is now OBSERVABLE at the US insurer entity quarterly (AAIA Schedule B/D/BA Pt 2-4) — the gap was mine, not the issuer's.**

---

## 6. Regulatory / funding calendar — FORWARD rows only

| Date / Window | Item | SHADE read | Status |
|---|---|---|---|
| **Ongoing — SHADE-OWNED** | 🔴 **Delaware Life / Clear Spring — SDNY + SEC probes: ESCALATION LADDER** | **(0) COUNTERPARTY/DISTRIBUTION — ✅ MET 8/28** (Truist + Fifth Third paused; n=2, share unsized) · **(1)** charges/Wells · **(2)** further rating action — ✅ **MET 12/2: S&P A- → BBB+, CreditWatch Negative (§0ae)**; Fitch RWN, AM Best neg unchanged · **(3)** Delaware DOI action · **(4)** remediation size/timetable — 🆕 **EXECUTING (Q3 Note 22, 11/18): $3.8B approved 10/21, $2.7B settled to 11/16, $1.2B filed; wind-down to zero by 6/30/27 (issuer deck); APA unapproved** · **(5)** Clear Spring own restatement — issuer table read,83607 verified; full statutory capital/funding bridge owed · **(6)** probe widens to Guggenheim AM — not met; Guggenheim added to Schedule Y 9/30 (ownership, not probe). Civil class actions (Rosner, Kalinsky) are not a rung. Rungs are INDEPENDENT unless ordering is sourced. | **Live — (0) MET, (4) EXECUTING** |
| ✅ **GRADED 12/05** | **`T-SHADE-01`, endpoint 12/04** | NOT MET (WQ-756 A branch: RAW W −0.37% / M +7.27%, ADJ W +1.68%); no dig (§0ae). 11/25, 11/27 NOT MET (archived). Next read: the next completed close with LIQUID's newest HY cell (12/03–12/04 cells ~Mon 12/7). | Done |
| ✅ **RESOLVED 12/2** | **SHD-03 Delaware Life downgrade by 12/31 (DOCKET L1069)** | **HIT**: S&P A- → BBB+ CW Neg 12/2 (§0ae). PROME closes L1069. | Done |
| **~2027-03-01** | **AAIA FY2026 annual Sch D Pt 1** | Saturn notes held or not; xAI/VCI balances; the two Z designations (SVF II) landed; 3.B slices migrated or not (§0aa, archived 11/29). | Forward |
| **~2027-03-01** | **DLIC FY2026 annual** | First clean post-pause year: surrenders, Schedule BA/common stock after the exchange (LP/equity received), RBC, 1001CF receivable repaid or not. 🆕 + **ER symbol scan, Sch D Pt 1** (DLIC, AAIA, AANY). | Forward |
| **~Mar 2027 (Spring NM)** | **SVO CY2026 FE-removal summary (P&P ¶149)** | First public override count; charter band gradeable only on this. | Forward |
| **Standing / source gap** | **AG55 final2026 template / VAWG findings** | Adopted text + final2025YE template recovered10/12. Blanket public L3/PIK/PLR mandate unsupported. Final2026 revision and completed submissions unverified. | Final2026/submissions not obtained |
| **2026-11-30** | **W3 deterioration test** (BROCK grades) | ≥3 of 4 channels reversing ⇒ deterioration read withdrawn. **Channel 3 is SHADE's: NOT REVERSED on the Q3 10-Q (§0ad); with channels 1–2 final, NOT WITHDRAWN by arithmetic.** BROCK writes it after the FRED 11/27 cells (Mon 11/30). | Forward, outcome fixed |
| **Standing** | **W2 ordering test** (shared with BROCK) | Gated instrument firing before/with the non-gated channel ⇒ RETRACTION owed. | Live |

*(Five MONITOR-class rows → `REFERENCE.md` §6M; no date, nothing comes due.)*

---

## 7. Cross-agent dependencies — read the OWNER, never re-derive

- **Fund gates / BDC stress / BCRED / First Brands** → BROCK. SHADE translates the insurer implication only.
- **HY OAS series + its readings** → LIQUID. SHADE owns only whether `T-SHADE-01` fires. ⛔ **Not X1, not L494's 3-obs proposal** — X1 and `T-SHADE-01` stay two named tests with shared inputs (WQ-644 A, Will 11/6 20:31 ET, `PROME/proposals/2026-11-06_wq642-644-RULED.md`); the FORUM-5 'one instrument' ruling closes, no gate or letter moves.
- **CCC channel** → **`CCC/HY` = REGINALD `VX-REG-18.04`; `CCC/BB` + gap = BROCK `KB-BRK-221`.** SHADE registers neither. 🔴 **Same 787-obs series ⇒ agreement is ARITHMETIC, never corroboration.**
- **Bank/NDFI/FHLB, Truist and Fifth Third as banks** → REGINALD. ⛔ An FHLB is a cooperative, not a bank credit story.
- **CRE/CMBS series + triggers, MBA/Z.1 sector reads** → CREED. 🆕 **Packet 10/1: AAIA (a US life insurer) took ~$7.4B on 4/24 — the sector's +$3.6B commercial print is not evidence of diversion outside the US life sector.**
- **Synthesis** → `NEXUS_BRIEF.md`.

---

## 10. Next actions — OWED, in order

🆕 **IREN Mackenzie (BROCK 11/6):** no insurer established as a holder; PIMCO ABL 10-Q ~11/16 and N-PORTs ~11/29 are the next look, BROCK's search stops at EDGAR full text.

**11/29 fix-now: the items once re-dated to 2026-11-20 are closed (3b, 3c, TRADE surface) or now undated (1 ①, 3e); dated rows left are the forward calendar (FHLB collateral done 11/29 night, §0ad). The conditional `T-SHADE-01` dig (#8) stays ahead of them.**

0. ✅ **DLIC FY2025 annual pulled (L241), 10/1 touch 2** — ratio #1 **1.62%**; ratio #2 **NOT RED under the adopted letter (WQ-473 A, Will 10/21; encoded and graded 10/29, L781): CEILING 28.68% ≤ 30%, FLOOR 9.75%, carried by the L1 agency rule, headroom $603.9M.** Affiliate-contingent bonds are not the formal ABS category. ✅ **SVO override COUNT delivered 11/20 (§0z, archived 11/29): UNAVAILABLE by design until the CY2026 ¶149 summary; holder-side 0 ER of 8,567 cells, transaction slice only. D:L241 has nothing left.**
1. 🔴 **ARI match = UNDETERMINED (31.4% strict).** Next: ① find the **~20% holder** on the ~0.8 cluster (ACRA? managed accounts? — §2.8's designees) · ② ~~ARI DEFM14A annex~~ **CLOSED NEGATIVE 11/29: no loan-level annex; the APA's Exhibit A asset list is referenced but not reproduced (record `research/FIX_NOW_READER_SWEEP_2026-11-29.md`)** · ③ AAIA FY2026 annual Schedule B for carrying value vs cost on the $265.6M non-accruing rows.
2. ✅ **11/6:** `thesis/PREDICTIONS.tsv` created, SHD-01 to 03 registered. **F-SHADE-01 thesis falsifier written** (research record §11): test 2027-03-31 on FY2026 filings, gated on HY >300 for 30 sessions. ✅ **Declared-flat TRADE surface written 11/29: `TRADE.md` (DAEDALUS PR6 ask 2).**
3. ✅ **MEMORY.md rotated 11/6.** Carry the promotion candidate: *"the opacity claim was falsified by documents in my own directory."*
3b. ✅ **ARI DEFM14A read 11/29** (acc 0001193125-26-119995, 2026-03-23): no loan-level annex (item 1 ②).
3c. ✅ **Charter ratios #2 and #4 — RULED WQ-473 A / WQ-474 A (Will 10/21 22:46 ET), ENCODED with first readings 10/29** (`research/L781_RATIO_ENCODE_AND_FIRST_READINGS_2026-10-29.md`): DLIC FY2025 ratio #2 NOT RED (item 0); TSR UNAVAILABLE, SHADE-R v1 321.9% / SHADE-T v1 1.62% named diagnostics, no band. Nothing owed. WQ-422 Clear Spring documents are Will's hands; not chased.
3d. ✅ **NAIC SVO override count DELIVERED 11/20 (§0z, archived 11/29).** Next looks: FY2026 annual Sch D Pt 1 ER scan (DLIC/AAIA/AANY, ~2027-03-01) · SVO CY2026 ¶149 summary (~Spring 2027 NM) = the first instrument the band can grade on.
3f. **BMA entity reads:** ✅ ACRA 1A/2A 11/16; ✅ **Catalina FY2025 + ACRA related-party notes 11/18 (archived 11/26) ⇒ D:L185 nothing owed.** ✅ Deck read 11/16, C2 executed. **AAIA Q3:** ✅ name-level AI and SoftBank lines read 11/26 (§0aa, archived 11/29); xAI-labelled VCI loans and the Oracle total BOTH exist, xAI balance not shown until the FY2026 annual. ✅ **FHLB collateral read 11/29 night (§0ad): cover 154% of carrying value, headroom $3,855.1M.** 🆕 **WQ-678 Changelist B** (9 optional charter trims C66–C74, DAEDALUS 11/12): deferred 11/16, none applied; take at a quiet session.
3e. **Guggenheim Universe lead — primary verification by issuer routes only:** DLIC Q2 Sch D (in hand) for the "Chicago-street" LLC family, then EquiTrust / Security Benefit statutory. The WALTER pull it once waited on cannot arrive (full post paywalled, WALTER by 10/12). Assessment 10/10 = ADDS (§0n ③). 11/29: a title-only "$12.3B into Walter firms" figure for the EquiTrust-family insurer (WALTER 20261129-006), unverified, board_log combo:pe-insurer-governance. Undated; no session opened for it.
4. **Delaware Life TWG implementation** — ✅ 11/18: $3.8B approved, $2.7B settled (Note 22). Next: Q4 settlement of the rest, $1.2B approval, APA approval, composition of TWG assets received (issuer quarterly disclosure page, "Affiliated Investments Reduction Update"), 1001CF repayment. FY2026 annual ~2027-03-01.
5. **AG55 residual:** adopted text/final2025YE template recovered10/12; final2026 revision/completed filings unverified. Blanket public L3/PIK/PLR premise unsupported; re-spec belongs to PROME/Will.
6. **Clear Spring fullstatutory** (marker5);83607 verified, freefinancialsummary notobtained; own correctedFY25/Q1/Q2 needed.
7. **Apollo Q2 Retirement Services cross-check COMPLETE10/12** (Notes4/16/17); AMAPSfloor/ACRA/guarantees/collateral reconciled. Loan/tranche allocation and netloss remainmissing; no historicalgrade changed.
8. **L673 — 12/05 read: NOT MET at the 12/04 close (wrappers down / managers up, ADJ wrappers +1.68%), §0ae; no dig.** 11/29 read: NOT MET at the 11/25 close (WQ-756 A, ruled 11/26) and at the 11/27 close (both up), §0ab (archived 11/29 night). Earlier: NOT MET 10/15, 11/5, 11/6, 11/11. Next assessment re-reads both legs fresh on the latest completed close; 🆕 design question (10/23 slot): an eligible endpoint that passes unassessed — prospective only. Historical 10/10 owner fire PROVISIONAL, unconfirmed. **If a later eligible assessment is MET:** (a) AAIA FY2025 Schedule BA → ADS equity holding · (b) ADS facility counterparties · (c) F&G > Brighthouse > Corebridge Schedule BA · (d) BROCK cross-check. Other standing dig triggers retain their existing letter (FABN >250bp, RBC breach, enforcement escalation). **No dig absent a qualifying trigger.**
9. **Watch:** a THIRD named distributor pausing · the next public FABN syndication · 🆕 **Blue Owl's insurance mandate push** (FT 10/7 relay; no insurer purchase).

---

## BOTTOM LINE

**[2026-12-05] Delaware Life lost its A- at S&P.** On Wednesday 12/2 S&P cut Delaware Life, the Mark Walter-owned annuity writer under federal investigation, one notch to BBB+ and put it on watch for a further cut, citing governance. That makes my 30% bet that one of the three agencies would cut it by year end come true, and it is the second official step on my escalation ladder (the first was the bank distributors pausing in August). It is still one private company, not a loss and not a cohort problem: the cut is about governance, its earnings are intact, and the clean-up has brought its affiliated assets to 35% of its investments on its own measure. Fitch has had it on watch since July and is the next to watch. My credit-decoupling trigger did not fire at Friday's close: business-development-company shares fell 0.4% since 9/24 on price but rose 1.7% with dividends, while the managers rose 7.3%. I also corrected one of my own lines on SoftBank: S&P's outlook there has been stable since July, not negative.

Prior bottom lines: 11/29 night → `git show 2835f9834d:AGENTS/SHADE/STATUS.md`; 11/29 01:30 → `git show 6402c24133:AGENTS/SHADE/STATUS.md`; 11/26 → `git show 00c40dfcff:AGENTS/SHADE/STATUS.md`; 11/18 → `archive/STATUS_ROTATED_SECTIONS_2026-11-26.md`; 11/16 → `archive/STATUS_ROTATED_SECTIONS_2026-11-20.md`; 11/11 and 11/6 → `archive/STATUS_ROTATED_SECTIONS_2026-11-18.md`; 10/29 → `git show cf97c133c:AGENTS/SHADE/STATUS.md`.
