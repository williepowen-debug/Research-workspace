# SHADE STATUS

**Last Updated:** 2026-12-11T19:49-05:00 — PROME prome-5ea in-session spawn (WALTER SIG-W-20261211-014, PRIORITY): **Principal Financial's first 8-K and a new $450M holding-company CP program (§0al):** incident 8-K (8.01, not 1.05): contained (belief), systems partly restoring, not material in its view, data open; facility split 12/9, Tranche B backs a NEW PFSI CP program (Principal Life's CP already existed, $149.6M at 9/30), none issued. Insurer read unchanged; sector slide mostly not Principal (basket -14.5% since 12/1; Brighthouse Moody's Ba1, secondary); F&G bond/stock divergence a timing artefact. No card. Nothing moves. Prior header 12/11 11:28 (§0ak) → `git show ae8fa585fb:AGENTS/SHADE/STATUS.md`.
**Prior sessions:** 10/21 L726/L727 proposals; 10/15 L673 first grade; 10/10 L0 drain; 10/1 W1/ARI; 8/28 Delaware Life pause. Historical chain → `archive/STATUS_PRE-ROTATION_2026-10-01.md` (32,462 B, crc32 `8f171d07`, `tail -n +5`) / `archive/STATUS_PRE-ROTATION_2026-08-28.md`.

**Signal Status:** 🟠 **STRUCTURAL / LATENT INSURER-WRAPPER STRESS, ONE vector FIRING (single-name Delaware Life).** 🆕 **12/2: S&P cut Delaware Life A- → BBB+, CreditWatch Negative (governance); 🆕 **Fitch A- → BBB+ Negative Watch as of 12/9 (issuer table, read 12/11 04:00Z); AM Best A- negative outlook (7/31) unchanged. SHD-03 HIT 12/2 (no regrade); basis change, score at max.** 🔴 **`T-SHADE-01` MET at the 12/07 close (read 12/8, §0ag):** level MET (HY 355 [12/04], 348 [12/03], LIQUID); sign 9/24→12/07 RAW wrappers −2.64% vs managers +3.81% ⇒ WQ-756 A branch, ADJ wrappers −0.63% ⇒ MET. Thin (BIZD carries it). **Dig executed 12/8 (§0ah, archived 12/9): AAIA is an ADS CREDITOR ($526.6M par notes, 12.83% of surplus at 12/31/2025), not an owner by name; AGL $110.2M (0.88%); F&G and Brighthouse schedules unreachable.** No score moves; X1 unchanged. 12/04 close was NOT MET. 10/10 owner fire stays PROVISIONAL. HY environment band RED 11/19 to 12/01 (377 peak [11/25]); **348 [12/02] YELLOW**. 11/26: Athene bought ~$2.4B of AI-linked paper in Q3 at AAIA. SHADE tests how insurers absorb, hide, finance or amplify fund stress; no cohort cascade proven.
**⚠️ KB WARNING:** `domain/sources/` 01–08 are Mar'26 vintage — check `LAST_REVIEWED` before citing.

---

## 0. WHERE EVERYTHING IS

| Surface | Holds | Treat as |
|---|---|---|
| **`STATUS.md`** (this) | Live verdict + rails (§0ad), top-line, vector dashboard (§3), stages (§4), forward calendar + ladder (§6), owners (§7), owed list (§10) | **Boot-read whole. Canonical on live state.** Budget 32,550 B; `python3 scripts/read_cap_check.py --agent SHADE` every closeout. |
| **`REFERENCE.md`** | §2 carried figures (§2Q Delaware Life primary) · §3D/§3R per-vector evidence · §4 map · §5 watchlist · §6M monitor rows · §8 questions | **On demand, by section. STATUS wins on disagreement.** |
| **`research/`** | Per-session deltas — **12/11 evening: `PRINCIPAL_8K_CP_AND_INSURER_DAY_2026-12-11.md`** · **12/11: `PRINCIPAL_DAY9_DISCOUNT_AND_INBOX_2026-12-11.md`** · **12/10: `PRINCIPAL_DAY8_AND_INBOX_2026-12-10.md`** · **12/9: `INSURERS_AI_CAMPUS_DEBT_2026-12-09.md`** · **12/8: `TSHADE01_DIG_2026-12-08.md`, `BRIGHTHOUSE_FILINGS_AND_TSHADE01_2026-12-08.md`, `BRIGHTHOUSE_AQUARIAN_TERMINATION_2026-12-08.md`** · **11/29 night: `SUNDAY_NIGHT_W3_CH3_FHLB_COLLATERAL_2026-11-29.md`** · **11/29 14:00: `FIX_NOW_READER_SWEEP_2026-11-29.md`** · **11/29: `CATCHUP_WQ756_GRADE_AND_INBOX_2026-11-29.md` (+ `L673_CLOSES_END_2026-11-27_read2026-11-29.json`)** · **11/26: `INBOX_DRAIN_AND_INSURER_AI_HOLDERS_2026-11-26.md` (+ `L673_CLOSES_END_2026-11-25_read2026-11-26.json`)** · 11/20: `L241_SVO_OVERRIDE_COUNT_2026-11-20.md` · **11/18: `L240_DLIC_Q3_FLOWS_AND_L185_CLOSE_2026-11-18.md`** · **11/6: `L673_CLOSE_READ_2026-11-06.md`, `L185_Q3_INSURER_READ_2026-11-06.md`** · 10/29: `L781_RATIO_ENCODE_AND_FIRST_READINGS_2026-10-29.md` · **10/10: `T-SHADE-01_FIRE_AND_L0_DRAIN_2026-10-10.md` (+ `tshade01_signleg_2026-10-10.py`)** · 10/1: `W1_OPACITY_LEGS_AND_CATCHUP_2026-10-01.md` · 8/28: `DELAWARE_LIFE_DISTRIBUTION_PAUSE_…`, `DELAWARE_LIFE_Q2_2026_STATUTORY_…`, `FABN_CANARY_RERUN_AND_AG55_…` | When a verdict needs its evidence. |
| **`archive/STATUS_PRE-ROTATION_*`** | Verbatim prior STATUS files | **Provenance only.** |
| **`instruments/FABN_SUPPLY_ADJUSTED_CANARY_SPEC_2026-08-13.md`** | S1/S2/S3 canary, no-bands rule | Before grading the canary. |

⛔ **Standing rules:** the session delta lives in `research/`; STATUS carries the verdict and live rails only · never raise the budget · rotate verbatim + crc-verify (**the 10/1 banner was written with the wrong offset and the crc caught it — same 15-B defect as 8/28; run the check, never trust the banner**).

---

## 0al. 2026-12-11 19:49 — PRINCIPAL'S FIRST 8-K, A NEW HOLDING-COMPANY CP PROGRAM, AND THE LIFE-INSURER DOWN DAY

**Record:** `research/PRINCIPAL_8K_CP_AND_INSURER_DAY_2026-12-11.md`. Inbox 0+2 → 0+0. COR-20261211-09 NO-OP. No score, band, X1 state, threshold or registered prediction moved.

| Item | Read |
|---|---|
| Incident 8-K, acc 0001104659-26-136587 (Item 8.01, accepted 16:56 ET 12/11, PRIMARY) | Detected 12/2; "successfully contained" (belief); "certain systems already being restored"; not "reasonably likely" material; notifications "as appropriate". **Not established:** restore date, data taken, cost. **Insurer read unchanged** (Principal Life C&S $4,802.3M; $1.5B excess capital 9/30; all ratings stable at the Q3 10-Q). |
| Facility / CP 8-K, acc 0001104659-26-136606 (accepted 17:21 ET, PRIMARY) | $900M revolver (A&R 9/9/2026 to 2031, was $800M to 2027) split 12/9: Tranche A $450M Life only; Tranche B $450M any of PFG/PFSI/Life, backing a **new $450M PFSI CP program** (12/11, none issued), priced on PFG senior ratings. **Principal Life's own CP program already existed: $0 at YE2024/YE2025, $149.6M at 9/30/2026** (10-K, 10-Q). Read: holding-company liquidity optionality, not distress; planned-before-12/2 vs outage-driven NOT established (unscored 55/45). |
| 12/11 closes (FORGE) | PFG -8.63% vs life basket -3.32% = **-5.31 pts** (the 12/10 marker confirmed on a close); 12/01→12/11 PFG -17.80% vs -14.53%, SPY -4.57%. BHF -15.92% (-39.95% since 12/01), BHFAP -14.2%. Moody's cut Brighthouse holdco to **Ba1** from Baa3, review continues (12/9; SECONDARY). Sector cause on 12/11 not found at a primary; pattern = annuity/spread names worst, protection names least. |
| F&G | FGN (7.95% 2053, listed) -3.34% on 12/10 with the stock (-8.52%), +0.10% on 12/11 while FG +5.69%: the chart's "bonds down, stock up" is mostly timing; one image, unknown vendor. Cause of the bounce not found. |
| Forward (UNSCORED) | PFG beats basket 12/11→12/14 60%; restore by 12/31 **65%** (was 60%); 8-K by 12/31 resolved YES; 1.05/material by 3/31 10%; data by 1/31 35%; outlook change by 3/31 **5%** (was 7%); PFSI CP out at 12/31 40%; basket lower 12/24 vs 12/11 45%. SHD-04 registered 20% unchanged; unscored current view ~30% after Moody's. TERRY packet: no card. |

## Rotated sections — pointers

- **12/11 evening** → `archive/STATUS_ROTATED_SECTIONS_2026-12-11b.md` (crc32 `2887be52`, `tail -n +5`): §0ak (12/11 11:28 Principal day 9: first outage-specific PFG discount, intraday; Amex Feb 2 = regular window; AMAPS $17,013M at 9/30), plus the four prior pointer bullets (§0aj back to §0af, with crc32s), verbatim.
- Older: `archive/STATUS_ROTATED_SECTIONS_2026-11-29.md` (§0aa AAIA AI buys, §0z SVO count) · `-11-26` (§0y DLIC Q3) · `-11-20` (§0x 11/16 rows) · `-11-18` (§0w–§0m) · `-11-11`, `-11-06`, `-10-21`. crc32s are in each file's pointer stub (night file).

⛔ **GUARDS still live (from 10/1):** 12× leverage RETRACTED, filing says 5.1× · n=2 distributors of an unknown denominator, "paused" ≠ terminated; refutation pre-registered (probes close with no charges AND a distributor resumes ⇒ marker (0) FALSE POSITIVE) · never quote S2 without S1; never difference NPORT +37.8bp (pooled) against +40.2bp (paired). Guard (1) "no post-pause flow figure" RETIRED 11/18 (§0y, archived 11/26).

## 1. Top-line read

**Fund-level stress is BROCK's confirmed domain; a live insurer-wrapper systemic cascade remains unproven.** The fixed-window `T-SHADE-01` grade was MET at the 12/07 close (read 12/8, dated reading, §0ag); the 10/10 owner fire remains provisional. The conditional statutory dig tests collateral re-marking and overlapping insurer equity/lending exposure. A basket reading supplies no insurer loss by itself.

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
| **#1 Asset-transfer** | 🔴🔴 Delaware Life: affiliate-contingent **$16,822M = 32.82% GA** (pair: +2.75% $ / −2.85pp share). SSAP-25 filer-self-defined test. S&P **BBB+ CreditWatch Negative (cut from A- 12/2, §0ae)**; 🆕 **Fitch BBB+ Negative Watch 12/9 (§0aj)**. Marker (0) MET 8/28. 🆕 **11/18: $16,820M = 32.64% GA at 9/30 (flat); $2.7B of the parent exchange settled after quarter end; LP/equity received; DLIC paid $303.5M of an affiliate's bank loan (11/18, archived). Basis change, score at max.** ⚠️ No realized loss established; no newer enforcement disposition recovered, absence not proved. |
| **#2/#5 Ratings, AMAPS, Athene perimeter** | **Six named AMAPS positions $17,013M at 9/30** (Athene Q3 10-Q; five were $13.515B at 6/30) — a named floor, not a total; AHL/WHCOguarantee primary15%O, Ounknown. **Athene's US insurer detail PUBLIC quarterly**; economicallocation remainsmissing. ~$7.4B ≈ 85% of the ARI price landed at AAIA BY DATE — ⚠️ ARI identity UNDETERMINED by the 10/1 rule-based match (31.4% matched; `research/ARI_ATTRIBUTION_MATCH_2026-10-01.md`). Egan-Jones: 8/12 denial ≠ revocation, ladder 🟢 not advanced. |
| **#3 FABN/FHLB** | 🟠 kill-path-1 **YELLOW**; **Q3 deck (Bloomberg data as of 11/9, read 11/16): Athene 5Y FABN T+117, peer penalty +25.25 bp like-for-like / +21.33 bp ex-LNC** (Q2 deck T+110, J.P. Morgan 8/7; vendor changed); holder-side NPORT +37.8bp is a 6/30 estimate. RED bar >250bp or a pulled syndication, far. 9/30: S2 34.2%, FHLB room $3.9B (11/6, archived 11/18). |
| **#4 NAIC/AG55/SVO** | 🟠→🟡 Adopted AG55 + final2025YE template read: scoped/confidential analysis; dedicated L3/PIK/PLR fields absent there, blanket public mandate unsupported. Final2026 template unresolved; no frozen-spec change. |
| **#7–9** | Double-jeopardy lender leg refuted at named-entity level · Robinson allegation-grade · system 🟡/🟠: **HY 348 [12/02], 351 [12/01], LIQUID's series; environment band RED 11/19–12/01, YELLOW 12/02.** **`T-SHADE-01`: MET at the 12/07 close (WQ-756 A branch, ADJ wrappers −0.63%), §0ag; NOT MET at 12/04, 11/27, 11/25; 10/10 fire PROVISIONAL. Dig executed 12/8 (§0ah, archived 12/9): AAIA holds ~$527M ADS notes, no ADS shares by name; double jeopardy not established; score unchanged.** HY 355 [12/04] = environment band RED again (>350). 🆕 Athene Q3 AI-credit buys ~$2.41B par (§0aa, archived 11/29): context for #7, no score move. |

---

## 4. Insurer-wrapper transmission map

**Full map → `REFERENCE.md` §4.** Stages: **1** BROCK fund stress → **2** assets move into insurer/captive/rated structure → **3** capital/rating treatment masks risk → **4** funding channel accelerates → **4b** distribution channel closes (liability-side inflow; added 8/28) → **5** system bridge. 🆕 **10/1: stage 2 is now OBSERVABLE at the US insurer entity quarterly (AAIA Schedule B/D/BA Pt 2-4) — the gap was mine, not the issuer's.**

---

## 6. Regulatory / funding calendar — FORWARD rows only

| Date / Window | Item | SHADE read | Status |
|---|---|---|---|
| **Ongoing — SHADE-OWNED** | 🔴 **Delaware Life / Clear Spring — SDNY + SEC probes: ESCALATION LADDER** | **(0) COUNTERPARTY/DISTRIBUTION — ✅ MET 8/28** (Truist + Fifth Third paused; n=2, share unsized) · **(1)** charges/Wells · **(2)** further rating action — ✅ **MET 12/2: S&P A- → BBB+, CreditWatch Negative (§0ae)**; 🆕 **Fitch A- → BBB+, Negative Watch, 12/9 (§0aj)**; AM Best A- negative unchanged · **(3)** Delaware DOI action · **(4)** remediation size/timetable — 🆕 **EXECUTING (Q3 Note 22, 11/18): $3.8B approved 10/21, $2.7B settled to 11/16, $1.2B filed; wind-down to zero by 6/30/27 (issuer deck); APA unapproved** · **(5)** Clear Spring own restatement — issuer table read,83607 verified; full statutory capital/funding bridge owed · **(6)** probe widens to Guggenheim AM — not met; Guggenheim added to Schedule Y 9/30 (ownership, not probe). Civil class actions (Rosner, Kalinsky) are not a rung. Rungs are INDEPENDENT unless ordering is sourced. | **Live — (0) MET, (4) EXECUTING** |
| 🔴 **GRADED 12/08** | **`T-SHADE-01`, endpoint 12/07: MET** | RAW W −2.64% / M +3.81%, ADJ W −0.63% (WQ-756 A) ⇒ MET; level 355 [12/04]. **Dig executed 12/8 on D:L1523 (§0ah, archived 12/9).** Next read: next completed close with LIQUID's newest HY cell; a later NOT MET does not undo this grade or the dig. 12/04 NOT MET (archived §0ae). | **Dig done; F&G/Brighthouse legs need Will's fetch** |
| **By 2027-03-31** | **SHD-04: AM Best on Brighthouse Life** (A / a+, under review negative since 2025-11-10) | Registered 12/8 at 20% for a cut below A; expect review lifted, A affirmed. Settle on AM Best's release via Business Wire (ambest.com is a stop). Q4 Shield sales vs ~$2.1B/q (~Feb 2027) = the flow test (§0af) | Forward |
| **~2027-03-01** | **AAIA FY2026 annual Sch D Pt 1** (+ 🆕 **AGL FY2026 annual**) | Saturn notes held or not; xAI/VCI balances (≈ $2,074.5M par 9/30 roll-forward, §0ai); the two Z designations (SVF II) landed; 3.B slices migrated or not (§0aa, archived 11/29); ADS notes still 2.C or not. AGL: CoreWeave TL (3.A), Beignet, DC ABS designations; any SB Energy PORTS paper at either. First year of the enhanced private-placement disclosures (press). | Forward |
| **~2027-02-26 (est.)** | 🆕 **Nvidia FY27 10-K** (VULCAN's row) | Does it name the two guaranteed SPEs ($9.5B)? If one is VCI, AP Compute, Big Sky or Saturn, Athene's GPU paper is partly Nvidia credit (§0ai). | Forward |
| **~2027-03-01** | **DLIC FY2026 annual** | First clean post-pause year: surrenders, Schedule BA/common stock after the exchange (LP/equity received), RBC, 1001CF receivable repaid or not. 🆕 + **ER symbol scan, Sch D Pt 1** (DLIC, AAIA, AANY). | Forward |
| **~Mar 2027 (Spring NM)** | **SVO CY2026 FE-removal summary (P&P ¶149)** | First public override count; charter band gradeable only on this. | Forward |
| **Standing / source gap** | **AG55 final2026 template / VAWG findings** | Adopted text + final2025YE template recovered10/12. Blanket public L3/PIK/PLR mandate unsupported. Final2026 revision and completed submissions unverified. | Final2026/submissions not obtained |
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

1. 🔴 **ARI match = UNDETERMINED (31.4% strict).** Next: ① find the **~20% holder** on the ~0.8 cluster (ACRA? managed accounts? — §2.8's designees) · ② ~~ARI DEFM14A annex~~ **CLOSED NEGATIVE 11/29: no loan-level annex; the APA's Exhibit A asset list is referenced but not reproduced (record `research/FIX_NOW_READER_SWEEP_2026-11-29.md`)** · ③ AAIA FY2026 annual Schedule B for carrying value vs cost on the $265.6M non-accruing rows.
3. ✅ **MEMORY.md rotated 11/6.** Carry the promotion candidate: *"the opacity claim was falsified by documents in my own directory."*
3f. **BMA entity reads:** ✅ ACRA 1A/2A 11/16; ✅ **Catalina FY2025 + ACRA related-party notes 11/18 (archived 11/26) ⇒ D:L185 nothing owed.** ✅ Deck read 11/16, C2 executed. **AAIA Q3:** ✅ name-level AI and SoftBank lines read 11/26 (§0aa, archived 11/29); xAI-labelled VCI loans and the Oracle total BOTH exist, xAI balance not shown until the FY2026 annual. ✅ **FHLB collateral read 11/29 night (§0ad): cover 154% of carrying value, headroom $3,855.1M.** 🆕 **WQ-678 Changelist B** (9 optional charter trims C66–C74, DAEDALUS 11/12): deferred 11/16, none applied; take at a quiet session.
3e. **Guggenheim Universe lead — primary verification by issuer routes only:** DLIC Q2 Sch D (in hand) for the "Chicago-street" LLC family, then EquiTrust / Security Benefit statutory. The WALTER pull it once waited on cannot arrive (full post paywalled, WALTER by 10/12). Assessment 10/10 = ADDS (§0n ③). 11/29: a title-only "$12.3B into Walter firms" figure for the EquiTrust-family insurer (WALTER 20261129-006), unverified, board_log combo:pe-insurer-governance. Undated; no session opened for it.
4. **Delaware Life TWG implementation** — ✅ 11/18: $3.8B approved, $2.7B settled (Note 22). Next: Q4 settlement of the rest, $1.2B approval, APA approval, composition of TWG assets received (issuer quarterly disclosure page, "Affiliated Investments Reduction Update"), 1001CF repayment. FY2026 annual ~2027-03-01.
5. **AG55 residual:** adopted text/final2025YE template recovered10/12; final2026 revision/completed filings unverified. Blanket public L3/PIK/PLR premise unsupported; re-spec belongs to PROME/Will.
6. **Clear Spring fullstatutory** (marker5);83607 verified, freefinancialsummary notobtained; own correctedFY25/Q1/Q2 needed.
8. ✅ **L673 — 12/08 read: MET at the 12/07 close (§0ag, archived 12/8 late) ⇒ dig EXECUTED 12/8 on D:L1523 (§0ah, archived 12/9): (a) equity clean by name, AAIA holds $526.6M ADS notes; (b) secured lenders banks only, note buyers unnamed; (c) AGL notes $110.2M, F&G/Brighthouse schedules unreachable (Will's fetch); (d) BROCK asks sent; 🆕 **12/9: BROCK answered (NAV −0.80% 6/30→10/31, Q4 tender expires 12/14 paid by note, non-accruals 1.1%/0.5%), AAIA designates the ADS public notes 2.C FE; rating question RE-DATED to the FY2026 annual / ADS 10-K (§0ai).** Open: FGLIC and Brighthouse Life FY2025 full annual statements if Will fetches them; AAIA FY2026 annual for impairment/designation (~2027-03-01).** 12/05 read: NOT MET at the 12/04 close (ADJ wrappers +1.68%), §0ae. 11/29 read: NOT MET at the 11/25 close (WQ-756 A, ruled 11/26) and at the 11/27 close (both up), §0ab (archived 11/29 night). Earlier: NOT MET 10/15, 11/5, 11/6, 11/11. Next assessment re-reads both legs fresh on the latest completed close; 🆕 design question (10/23 slot): an eligible endpoint that passes unassessed — prospective only. Historical 10/10 owner fire PROVISIONAL, unconfirmed. **If a later eligible assessment is MET:** (a) AAIA FY2025 Schedule BA → ADS equity holding · (b) ADS facility counterparties · (c) F&G > Brighthouse > Corebridge Schedule BA · (d) BROCK cross-check. Other standing dig triggers retain their existing letter (FABN >250bp, RBC breach, enforcement escalation). **No dig absent a qualifying trigger.**
9. **Watch:** a THIRD named distributor pausing · the next public FABN syndication · 🆕 **Blue Owl's insurance mandate push** (FT 10/7 relay; no insurer purchase).

---

## BOTTOM LINE

**[2026-12-11 19:49] Principal has now told the SEC, in its own name, that it contained the intrusion, is restoring some systems and does not expect a material financial hit; it still gives no restore date and does not say whether customer data was taken.** The insurer's capital and ratings are not in question. A second filing sets up a new $450 million commercial paper line at the holding company, alongside the one its life insurer already uses; nothing is borrowed, and whether it was planned before the outage is not on the record. Friday's life-insurer slide was mostly the sector, not Principal: the group is down about 14.5% since December 1 against 4.6% for the market, and Brighthouse, cut to junk at the holding company by Moody's, fell another 16%. Principal's own extra loss on Friday was about 5.3 points, roughly $1.1 billion. I now put restoration by December 31 at 65%.

Prior bottom line 12/11 11:28 (Principal day 9: first outage-specific discount, intraday) → `git show ae8fa585fb:AGENTS/SHADE/STATUS.md`.

Prior bottom lines 12/10 23:02 and 12/09 17:27 → `archive/STATUS_ROTATED_SECTIONS_2026-12-11b.md`, last block.
Older prior bottom lines (12/08 13:20 back to 10/29) → `archive/STATUS_ROTATED_SECTIONS_2026-12-10.md`, last block.
