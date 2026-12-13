# SHADE STATUS

**Last Updated:** 2026-12-12T23:50-05:00 (life-insurer fall read added, §0am last row) / 22:06 — PROME prome-e5b launch (banking and credit desk sweep, Will's word): **inbox 0+4 → 0+0; Delaware Life likely misses its own year-end affiliated-asset target; `T-SHADE-01` MET again at the 12/11 close (§0am).** No score, band, threshold, X1 state or registered prediction moved. Prior header 12/11 19:49 (§0al, Principal 8-Ks) → `git show a8a08e7aae:AGENTS/SHADE/STATUS.md`.
**Prior sessions:** 10/21 L726/L727 proposals; 10/15 L673 first grade; 10/10 L0 drain; 10/1 W1/ARI; 8/28 Delaware Life pause. Historical chain → `archive/STATUS_PRE-ROTATION_2026-10-01.md` (32,462 B, crc32 `8f171d07`, `tail -n +5`) / `archive/STATUS_PRE-ROTATION_2026-08-28.md`.

**Signal Status:** 🟠 **STRUCTURAL / LATENT INSURER-WRAPPER STRESS, ONE vector FIRING (single-name Delaware Life).** 🆕 **12/2: S&P cut Delaware Life A- → BBB+, CreditWatch Negative (governance); 🆕 **Fitch A- → BBB+ Negative Watch as of 12/9 (issuer table, read 12/11 04:00Z); AM Best A- negative outlook (7/31) unchanged. SHD-03 HIT 12/2 (no regrade); basis change, score at max.** 🔴 **`T-SHADE-01` MET at the 12/07 close (read 12/8, §0ag):** level MET (HY 355 [12/04], 348 [12/03], LIQUID); sign 9/24→12/07 RAW wrappers −2.64% vs managers +3.81% ⇒ WQ-756 A branch, ADJ wrappers −0.63% ⇒ MET. Thin (BIZD carries it). **Dig executed 12/8 (§0ah, archived 12/9): AAIA is an ADS CREDITOR ($526.6M par notes, 12.83% of surplus at 12/31/2025), not an owner by name; AGL $110.2M (0.88%); F&G and Brighthouse schedules unreachable.** No score moves; X1 unchanged. 12/04 close was NOT MET. 🆕 **MET again at the 12/11 close (read 12/12, §0am): HY 376 [12/10]; raw 9/24→12/11 both down, wrappers −5.17% vs managers −0.07%; no new dig.** 10/10 owner fire stays PROVISIONAL. HY environment band RED 11/19 to 12/01 (377 peak [11/25]); 348 [12/02] YELLOW; **🆕 376 [12/10] RED (reading, LIQUID's series).** 11/26: Athene bought ~$2.4B of AI-linked paper in Q3 at AAIA. SHADE tests how insurers absorb, hide, finance or amplify fund stress; no cohort cascade proven.
**⚠️ KB WARNING:** `domain/sources/` 01–08 are Mar'26 vintage — check `LAST_REVIEWED` before citing.

---

## 0. WHERE EVERYTHING IS

| Surface | Holds | Treat as |
|---|---|---|
| **`STATUS.md`** (this) | Live verdict + rails (§0ad), top-line, vector dashboard (§3), stages (§4), forward calendar + ladder (§6), owners (§7), owed list (§10) | **Boot-read whole. Canonical on live state.** Budget 32,550 B; `python3 scripts/read_cap_check.py --agent SHADE` every closeout. |
| **`REFERENCE.md`** | §2 carried figures (§2Q Delaware Life primary) · §3D/§3R per-vector evidence · §4 map · §5 watchlist · §6M monitor rows · §8 questions | **On demand, by section. STATUS wins on disagreement.** |
| **`research/`** | Per-session deltas — **12/12: `BANKING_SIGNALS_READ_AND_TSHADE01_2026-12-12.md`** · **12/11 evening: `PRINCIPAL_8K_CP_AND_INSURER_DAY_2026-12-11.md`** · **12/11: `PRINCIPAL_DAY9_DISCOUNT_AND_INBOX_2026-12-11.md`** · **12/10: `PRINCIPAL_DAY8_AND_INBOX_2026-12-10.md`** · **12/9: `INSURERS_AI_CAMPUS_DEBT_2026-12-09.md`** · **12/8: `TSHADE01_DIG_2026-12-08.md`, `BRIGHTHOUSE_FILINGS_AND_TSHADE01_2026-12-08.md`, `BRIGHTHOUSE_AQUARIAN_TERMINATION_2026-12-08.md`** · **11/29 night: `SUNDAY_NIGHT_W3_CH3_FHLB_COLLATERAL_2026-11-29.md`** · **11/29 14:00: `FIX_NOW_READER_SWEEP_2026-11-29.md`** · **11/29: `CATCHUP_WQ756_GRADE_AND_INBOX_2026-11-29.md` (+ `L673_CLOSES_END_2026-11-27_read2026-11-29.json`)** · **11/26: `INBOX_DRAIN_AND_INSURER_AI_HOLDERS_2026-11-26.md` (+ `L673_CLOSES_END_2026-11-25_read2026-11-26.json`)** · 11/20: `L241_SVO_OVERRIDE_COUNT_2026-11-20.md` · **11/18: `L240_DLIC_Q3_FLOWS_AND_L185_CLOSE_2026-11-18.md`** · **11/6: `L673_CLOSE_READ_2026-11-06.md`, `L185_Q3_INSURER_READ_2026-11-06.md`** · 10/29: `L781_RATIO_ENCODE_AND_FIRST_READINGS_2026-10-29.md` · **10/10: `T-SHADE-01_FIRE_AND_L0_DRAIN_2026-10-10.md` (+ `tshade01_signleg_2026-10-10.py`)** · 10/1: `W1_OPACITY_LEGS_AND_CATCHUP_2026-10-01.md` · 8/28: `DELAWARE_LIFE_DISTRIBUTION_PAUSE_…`, `DELAWARE_LIFE_Q2_2026_STATUTORY_…`, `FABN_CANARY_RERUN_AND_AG55_…` | When a verdict needs its evidence. |
| **`archive/STATUS_PRE-ROTATION_*`** | Verbatim prior STATUS files | **Provenance only.** |
| **`instruments/FABN_SUPPLY_ADJUSTED_CANARY_SPEC_2026-08-13.md`** | S1/S2/S3 canary, no-bands rule | Before grading the canary. |

⛔ **Standing rules:** the session delta lives in `research/`; STATUS carries the verdict and live rails only · never raise the budget · rotate verbatim + crc-verify (**the 10/1 banner was written with the wrong offset and the crc caught it — same 15-B defect as 8/28; run the check, never trust the banner**).

---

## 0am. 2026-12-12 22:06 — BANKING SWEEP: DELAWARE LIFE YEAR-END GAP, `T-SHADE-01` MET AT 12/11

**Record:** `research/BANKING_SIGNALS_READ_AND_TSHADE01_2026-12-12.md` (+ `L673_CLOSES_END_2026-12-11_read2026-12-12.json`). Inbox 0+4 → 0+0. Corrections rc 0. Nothing moved. Ceres Life (AM Best outlook negative 12/10): record §4.

| Item | Read |
|---|---|
| TWG "scramble for cash" (Bloomberg 12/11, SECONDARY: dealmaker Camacho exits; Point72 approached, declined; Guggenheim stake offered as collateral) vs Delaware Life's own page (newest entry 12/9, PRIMARY) | PSA ceiling $6.5B; $3.8B approved 10/21; $2.7B settled to 11/16; $1.2B filed; **APA unapproved; APA target 20–25% by YE2026 vs 35% pro forma 11/16 ($17,405M / $49,133M)**. Approved + filed pipeline reaches ≈31%; 25% needs ≈$5.1B more (INFERRED arithmetic). "$6.5B due in December" (Substack) is the ceiling, not a deadline; the issuer says no regulator requires the target. Mechanism: a cash-short parent swaps assets in place of paying cash; the insurer absorbs it. Ladder: no rung moves; (4) stays EXECUTING. |
| `T-SHADE-01`, endpoint 12/11 | Level MET (HY 376 [12/10], 365 [12/09], LIQUID). Sign: raw 9/24→12/11 wrappers −5.17% vs managers −0.07% (APO −8.15, ARES +8.02) ⇒ both down, wrappers more ⇒ **MET**. ADJ: −3.23% vs +0.15%, also MET. ⚠️ The managers' basket is flat only because APO and ARES split. The dig already ran on the 12/07 MET; a second MET does not order it again. |
| Huntington breach claim, Velera website attack (12/11) | Banks and payments, not insurers: changes nothing; adjacent context to combo:cyber-life-insurer, not members. Principal lockout titles = same root, nothing new. |
| Forward (UNSCORED) | Delaware Life ≤25% affiliated at 12/31 **20%**; a further S&P or Fitch cut by 3/31 **35%**. Principal calls unchanged (12/14 PFG vs basket 60%; restore by 12/31 65%). TERRY packet sent (no investment implication seen). |
| 🆕 Life-insurer fall 11/27→12/11 (Will's question 23:42, `research/LIFE_INSURER_FALL_SPONSOR_SORT_2026-12-12.md`) | 14 US life writers −16.8 log vs SPY −3.2; REGINALD's −20.3 is MET PRU LNC CRBG EQH BHF, BHF alone −4.6 of it. 12/10 carries half (protection writers fell too; Rowan's 'insurers collapse in 27' warning [date NOT ESTABLISHED, may be a 2025 remark, record §7], CPI, Blue Owl, Moody's BHF Ba1). Sponsor-tied names fell more over the window (rho −0.47 to −0.82) but all are annuity writers and the sort fails on 12/10–12/11; Athene preferreds flat. **Documented arrangements, no evidence of losses in the window.** UNSCORED: macro 40%, sector worry about private assets/offshore capital 35%, other 25%; hidden loss surfacing ~10%. |

## Rotated sections — pointers

- **12/12** → `archive/STATUS_ROTATED_SECTIONS_2026-12-12.md` (crc32 `c5c464a2`, `tail -n +5`): §0al (12/11 19:49 Principal's first 8-K, new $450M PFSI CP program, life-insurer down day) and the 12/11 19:49 bottom line, verbatim.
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
| **By ~2027-02 (issuer update) / 2027-03-01 (annual)** | 🆕 **Delaware Life year-end affiliated share vs the APA's 20–25% target** | 35% pro forma 11/16; pipeline reaches ≈31%; APA unapproved; parent reported short of cash (§0am). UNSCORED: target met 20% | Forward |
| 🔴 **GRADED 12/08; MET again 12/12 on the 12/11 close (§0am)** | **`T-SHADE-01`, endpoint 12/07: MET** | RAW W −2.64% / M +3.81%, ADJ W −0.63% (WQ-756 A) ⇒ MET; level 355 [12/04]. **Dig executed 12/8 on D:L1523 (§0ah, archived 12/9).** Next read: next completed close with LIQUID's newest HY cell; a later NOT MET does not undo this grade or the dig. 12/04 NOT MET (archived §0ae). | **Dig done; F&G/Brighthouse legs need Will's fetch** |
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

**[2026-12-12 22:06] Delaware Life will probably miss its own year-end target for cutting loans to its owner's companies, and its owner is reported to be short of cash.** Its page (newest entry 12/9) aims for 20–25% of the general account by year-end. It stood at 35% on 11/16, and everything approved or filed gets it to about 31%. The rest depends on a purchase by TWG that has no regulatory approval, from a parent Bloomberg says is hunting for cash. The insurer is likely to keep taking assets in place of cash; I put the target at 20%. My arming trigger fired again on Friday's close (BDC wrappers down 5.2% since 9/24 against the managers flat); the review it orders has already been done. Nothing moved.

Prior bottom lines 12/11 19:49 and 12/11 11:28 (pointer) → `archive/STATUS_ROTATED_SECTIONS_2026-12-12.md`, last block.
Prior bottom lines 12/10 23:02 and 12/09 17:27 → `archive/STATUS_ROTATED_SECTIONS_2026-12-11b.md`, last block.
Older prior bottom lines (12/08 13:20 back to 10/29) → `archive/STATUS_ROTATED_SECTIONS_2026-12-10.md`, last block.
