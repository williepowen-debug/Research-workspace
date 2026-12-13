# SHADE STATUS

**Last Updated:** 2026-12-13T00:04-05:00 — FULL CLOSEOUT (PROME closeout ask on Will's word 00:01 ET 12/13) of the prome-e5b window: banking sweep (inbox 0+4 → 0+0; Delaware Life year-end gap; `T-SHADE-01` MET at 12/11) **+ Will's life-insurer question (§0am last rows): documented affiliated arrangements, no evidence of losses found in the window; CATO's corrections applied; SHD-05 registered 20%.** No score, band, threshold or X1 state moved. Prior header 12/12 23:50 → `git show cb54d5e868:AGENTS/SHADE/STATUS.md`.
**Prior sessions:** 10/21 L726/L727 proposals; 10/15 L673 first grade; 10/10 L0 drain; 10/1 W1/ARI; 8/28 Delaware Life pause. Historical chain → `archive/STATUS_PRE-ROTATION_2026-10-01.md` (32,462 B, crc32 `8f171d07`, `tail -n +5`) / `archive/STATUS_PRE-ROTATION_2026-08-28.md`.

**Signal Status:** 🟠 **STRUCTURAL / LATENT INSURER-WRAPPER STRESS, ONE vector FIRING (single-name Delaware Life).** 🆕 **12/2: S&P cut Delaware Life A- → BBB+, CreditWatch Negative (governance); 🆕 **Fitch A- → BBB+ Negative Watch as of 12/9 (issuer table, read 12/11 04:00Z); AM Best A- negative outlook (7/31) unchanged. SHD-03 HIT 12/2 (no regrade); basis change, score at max.** 🔴 **`T-SHADE-01` MET at the 12/07 close (read 12/8, §0ag):** level MET (HY 355 [12/04], 348 [12/03], LIQUID); sign 9/24→12/07 RAW wrappers −2.64% vs managers +3.81% ⇒ WQ-756 A branch, ADJ wrappers −0.63% ⇒ MET. Thin (BIZD carries it). **Dig executed 12/8 (§0ah, archived 12/9): AAIA is an ADS CREDITOR ($526.6M par notes, 12.83% of surplus at 12/31/2025), not an owner by name; AGL $110.2M (0.88%); F&G and Brighthouse schedules unreachable.** No score moves; X1 unchanged. 12/04 close was NOT MET. 🆕 **MET again at the 12/11 close (read 12/12, §0am): HY 376 [12/10]; raw 9/24→12/11 both down, wrappers −5.17% vs managers −0.07%; no new dig.** 10/10 owner fire stays PROVISIONAL. HY environment band RED 11/19 to 12/01 (377 peak [11/25]); 348 [12/02] YELLOW; **🆕 376 [12/10] RED (reading, LIQUID's series).** 11/26: Athene bought ~$2.4B of AI-linked paper in Q3 at AAIA. SHADE tests how insurers absorb, hide, finance or amplify fund stress; no cohort cascade proven.
**⚠️ KB WARNING:** `domain/sources/` 01–08 are Mar'26 vintage — check `LAST_REVIEWED` before citing.

---

## 0. WHERE EVERYTHING IS

| Surface | Holds | Treat as |
|---|---|---|
| **`STATUS.md`** (this) | Live verdict + rails (§0ad), top-line, vector dashboard (§3), stages (§4), forward calendar + ladder (§6), owners (§7), owed list (§10) | **Boot-read whole. Canonical on live state.** Budget 32,550 B; `python3 scripts/read_cap_check.py --agent SHADE` every closeout. |
| **`REFERENCE.md`** | §2 carried figures (§2Q Delaware Life primary) · §3D/§3R per-vector evidence · §4 map · §5 watchlist · §6M monitor rows · §8 questions | **On demand, by section. STATUS wins on disagreement.** |
| **`research/`** | Per-session deltas — **12/12–13: `LIFE_INSURER_FALL_SPONSOR_SORT_2026-12-12.md` (+ `life_fall_2026-12-12/`)** · **12/12: `BANKING_SIGNALS_READ_AND_TSHADE01_2026-12-12.md`** · **12/11 evening: `PRINCIPAL_8K_CP_AND_INSURER_DAY_2026-12-11.md`** · **12/11: `PRINCIPAL_DAY9_DISCOUNT_AND_INBOX_2026-12-11.md`** · **12/10: `PRINCIPAL_DAY8_AND_INBOX_2026-12-10.md`** · **12/9: `INSURERS_AI_CAMPUS_DEBT_2026-12-09.md`** · **12/8: `TSHADE01_DIG_2026-12-08.md`, `BRIGHTHOUSE_FILINGS_AND_TSHADE01_2026-12-08.md`, `BRIGHTHOUSE_AQUARIAN_TERMINATION_2026-12-08.md`** · older entries (11/29 night back to 8/28) → `archive/STATUS_ROTATED_SECTIONS_2026-12-13.md` block A | When a verdict needs its evidence. |
| **`archive/STATUS_PRE-ROTATION_*`** | Verbatim prior STATUS files | **Provenance only.** |
| **`instruments/FABN_SUPPLY_ADJUSTED_CANARY_SPEC_2026-08-13.md`** | S1/S2/S3 canary, no-bands rule | Before grading the canary. |

⛔ **Standing rules:** the session delta lives in `research/`; STATUS carries the verdict and live rails only · never raise the budget · rotate verbatim + crc-verify (**the 10/1 banner was written with the wrong offset and the crc caught it — same 15-B defect as 8/28; run the check, never trust the banner**).

---

## 0am. 2026-12-12 22:06 → 12/13 00:04 — BANKING SWEEP, DELAWARE LIFE YEAR-END GAP, `T-SHADE-01` MET AT 12/11, LIFE-INSURER FALL

**Record:** `research/BANKING_SIGNALS_READ_AND_TSHADE01_2026-12-12.md` (+ `L673_CLOSES_END_2026-12-11_read2026-12-12.json`). Inbox 0+4 → 0+0. Corrections rc 0. Nothing moved. Ceres Life (AM Best outlook negative 12/10): record §4.

| Item | Read |
|---|---|
| TWG "scramble for cash" (Bloomberg 12/11, SECONDARY: dealmaker Camacho exits; Point72 approached, declined; Guggenheim stake offered as collateral) vs Delaware Life's own page (newest entry 12/9, PRIMARY) | PSA ceiling $6.5B; $3.8B approved 10/21; $2.7B settled to 11/16; $1.2B filed; **APA unapproved; APA target 20–25% by YE2026 vs 35% pro forma 11/16 ($17,405M / $49,133M)**. Approved + filed pipeline reaches ≈31%; 25% needs ≈$5.1B more (INFERRED arithmetic). "$6.5B due in December" (Substack) is the ceiling, not a deadline; the issuer says no regulator requires the target. Mechanism: a cash-short parent swaps assets in place of paying cash; the insurer absorbs it. Ladder: no rung moves; (4) stays EXECUTING. |
| `T-SHADE-01`, endpoint 12/11 | Level MET (HY 376 [12/10], 365 [12/09], LIQUID). Sign: raw 9/24→12/11 wrappers −5.17% vs managers −0.07% (APO −8.15, ARES +8.02) ⇒ both down, wrappers more ⇒ **MET**. ADJ: −3.23% vs +0.15%, also MET. ⚠️ The managers' basket is flat only because APO and ARES split. The dig already ran on the 12/07 MET; a second MET does not order it again. |
| Huntington breach claim, Velera website attack (12/11) | Banks and payments, not insurers: changes nothing; adjacent context to combo:cyber-life-insurer, not members. Principal lockout titles = same root, nothing new. |
| Forward | Delaware Life ≤25% affiliated at 12/31: **REGISTERED SHD-05 at 20% (12/13, `thesis/PREDICTIONS.tsv`)**; a further S&P or Fitch cut by 3/31 **35%** (UNSCORED). Principal calls unchanged (12/14 PFG vs basket 60%; restore by 12/31 65%). TERRY packet sent (no investment implication seen). |
| Life-insurer fall 11/27→12/11 (Will 23:42/23:45 via PROME; record `research/LIFE_INSURER_FALL_SPONSOR_SORT_2026-12-12.md`, prices Yahoo 12/11 closes, exposures SEC XBRL 9/30 10-Qs + issuer pages, graded PRIMARY/SECONDARY per row) | 14 US life writers −16.8 log vs SPY −3.2; REGINALD's −20.3 = MET PRU LNC CRBG EQH BHF, BHF alone −4.6 of it. 12/10 carries about half (protection writers fell too: CPI, market −2.9%, Blue Owl's shelved sale, Moody's BHF Ba1). Sponsor sort (my classification, **NOT re-verified at filings**): leans yes over the window (rho −0.47 to −0.82), fails on 12/10–12/11, confounded 4/4 with annuity weight; (b)(c)(e) NOT TESTABLE as asked. Athene preferreds flat. **Documented arrangements (Delaware Life 35%; Athene Level 3 $158.5B, digital infra $12.9B, FHLB $29.9B at 9/30); no evidence of losses found; no new public valuation found (a disclosure gap, not a fact about internal valuation).** UNSCORED: rates/macro **45%**, sector worry about private assets and offshore capital **30%**, other 25% (was 40/35/25 before the Rowan correction); hidden loss surfacing as main driver ~10%. TERRY packets 12/12 sent. |
| Corrections carried 12/13 (CATO via PROME; record §4b, §5, §7) | ① The **Rowan 'insurer collapses in 27' remark carries NO WEIGHT** until a primary dates it (Insurance Business 12/10/2026 vs an apparent Insurance Journal 2025-12-12 report of the same comments; FT and transcripts not reached). ② The stress channels are **possible channels, not an established order**; nothing supports equity moving last; a rating cut or parent-linked swap does not show the steps between happened or must. ③ "No new public valuation found" replaces any "not revalued" claim. ④ NAIC proposals: a distant effective date does not make them irrelevant to near-term prices, a comment deadline is not an economic event, and **whether they carry new information for exposed firms is NOT ASSESSED**. |

## Rotated sections — pointers

- **12/13** → `archive/STATUS_ROTATED_SECTIONS_2026-12-13.md` (crc32 in its header, `tail -n +5`): research-list tail, prior pointer bullets (12/12 `c5c464a2`, 12/11b `2887be52`, older), §1 and #7–9 rows, §10 items 3f and 8, the 12/12 22:06 bottom line and its pointer lines, all verbatim.

⛔ **GUARDS still live (from 10/1):** 12× leverage RETRACTED, filing says 5.1× · n=2 distributors of an unknown denominator, "paused" ≠ terminated; refutation pre-registered (probes close with no charges AND a distributor resumes ⇒ marker (0) FALSE POSITIVE) · never quote S2 without S1; never difference NPORT +37.8bp (pooled) against +40.2bp (paired). Guard (1) "no post-pause flow figure" RETIRED 11/18 (§0y, archived 11/26).

## 1. Top-line read

**Fund-level stress is BROCK's confirmed domain; a live insurer-wrapper systemic cascade remains unproven.** `T-SHADE-01` MET at the 12/07 and 12/11 closes (dated readings; dig executed 12/8); the 10/10 owner fire remains provisional. Life insurers fell −16.8 log 11/27→12/11 (§0am): documented affiliated arrangements, **no evidence of losses found**; a basket reading supplies no insurer loss by itself.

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
| **#4 NAIC/AG55/SVO** | 🟠→🟡 Adopted AG55 + final2025YE template read: scoped/confidential analysis; dedicated L3/PIK/PLR fields absent there, blanket public mandate unsupported. Final2026 template unresolved; no frozen-spec change. 🆕 **Fall NM 11/14–17 (Debevoise, SECONDARY): CRP framework to Plenary 12/14; offshore non-reciprocal charge exposed (comments 12/15, YE2027); affiliated-investment model-law drafting approved 11/17 (§6). Score unchanged.** |
| **#7–9** | Double-jeopardy lender leg refuted at named-entity level · Robinson allegation-grade · system 🟡/🟠: **HY 376 [12/10], 365 [12/09], LIQUID's series ⇒ environment band RED (>350).** **`T-SHADE-01`: MET at the 12/11 close (read 12/12, §0am) and the 12/07 close; dig executed 12/8 (double jeopardy not established; score unchanged).** Prior row (HY 348 [12/02]) → archive 12-13. |

---

## 4. Insurer-wrapper transmission map

**Full map → `REFERENCE.md` §4.** Stages: **1** BROCK fund stress → **2** assets move into insurer/captive/rated structure → **3** capital/rating treatment masks risk → **4** funding channel accelerates → **4b** distribution channel closes (liability-side inflow; added 8/28) → **5** system bridge. 🆕 **10/1: stage 2 is now OBSERVABLE at the US insurer entity quarterly (AAIA Schedule B/D/BA Pt 2-4) — the gap was mine, not the issuer's.**

---

## 6. Regulatory / funding calendar — FORWARD rows only

| Date / Window | Item | SHADE read | Status |
|---|---|---|---|
| **Ongoing — SHADE-OWNED** | 🔴 **Delaware Life / Clear Spring — SDNY + SEC probes: ESCALATION LADDER** | **(0) COUNTERPARTY/DISTRIBUTION — ✅ MET 8/28** (Truist + Fifth Third paused; n=2, share unsized) · **(1)** charges/Wells · **(2)** further rating action — ✅ **MET 12/2: S&P A- → BBB+, CreditWatch Negative (§0ae)**; 🆕 **Fitch A- → BBB+, Negative Watch, 12/9 (§0aj)**; AM Best A- negative unchanged · **(3)** Delaware DOI action · **(4)** remediation size/timetable — 🆕 **EXECUTING (Q3 Note 22, 11/18): $3.8B approved 10/21, $2.7B settled to 11/16, $1.2B filed; wind-down to zero by 6/30/27 (issuer deck); APA unapproved** · **(5)** Clear Spring own restatement — issuer table read,83607 verified; full statutory capital/funding bridge owed · **(6)** probe widens to Guggenheim AM — not met; Guggenheim added to Schedule Y 9/30 (ownership, not probe). Civil class actions (Rosner, Kalinsky) are not a rung. Rungs are INDEPENDENT unless ordering is sourced. | **Live — (0) MET, (4) EXECUTING** |
| **Mon 2026-12-14 close** | **PFG vs life basket (PRU MET LNC VOYA EQH CRBG), 12/11 close → 12/14 close** | UNSCORED 60% PFG beats (12/11 record §6). Grade on FORGE closes Monday evening | Due |
| **Mon 2026-12-14** | **NAIC Executive Committee + Plenary: CRP Due Diligence Framework** | Already adopted by the CRP WG, Invested Assets TF, Financial Condition (E) Cttee. No immediate capital charge or disclosure; builds the process by which private letter ratings could later lose reliance (Tier 2 needs Plenary again; 120-day re-rate). Implementation date not specified. UNSCORED: adopted ~85%; a Tier 2 action by 12/31/2027 ~25%. Source Debevoise 12/4 (SECONDARY); NAIC Attachment Seven not opened (record §7) | Due |
| **Tue 2026-12-15** | **Comments due: Life RBC WG offshore-reinsurance charge** (3.8% after-tax on reserves/modco ceded outside reciprocal jurisdictions, Cayman in scope; no grandfathering; YE2027 RBC) | Procedural date, not an economic event; new information for exposed firms NOT ASSESSED. UNSCORED: some form adopted for YE2027 ~60%, likely softened. Debevoise (SECONDARY) | Forward |
| **Read by 2027-03-31** | **SHD-05: Delaware Life affiliated share ≤25.0% at 12/31/2026** (APA target 20–25%) | **Registered 12/13 at 20%.** 35% pro forma 11/16; approved + filed pipeline ≈31%; APA unapproved; parent reported short of cash (§0am). Resolution date → PROME for a DOCKET row (WQ-596) | Forward |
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
3f. BMA entity reads, AAIA Q3 name-level lines, FHLB collateral (cover 154%, headroom $3,855.1M, 11/29): ✅ done; **WQ-678 Changelist B** (9 optional charter trims, DAEDALUS 11/12) deferred, none applied. Full item → archive 12-13.
3e. **Guggenheim Universe lead — primary verification by issuer routes only:** DLIC Q2 Sch D (in hand) for the "Chicago-street" LLC family, then EquiTrust / Security Benefit statutory. The WALTER pull it once waited on cannot arrive (full post paywalled, WALTER by 10/12). Assessment 10/10 = ADDS (§0n ③). 11/29: a title-only "$12.3B into Walter firms" figure for the EquiTrust-family insurer (WALTER 20261129-006), unverified, board_log combo:pe-insurer-governance. Undated; no session opened for it.
4. **Delaware Life TWG implementation** — ✅ 11/18: $3.8B approved, $2.7B settled (Note 22). Next: Q4 settlement of the rest, $1.2B approval, APA approval, composition of TWG assets received (issuer quarterly disclosure page, "Affiliated Investments Reduction Update"), 1001CF repayment. FY2026 annual ~2027-03-01.
5. **AG55 residual:** adopted text/final2025YE template recovered10/12; final2026 revision/completed filings unverified. Blanket public L3/PIK/PLR premise unsupported; re-spec belongs to PROME/Will.
6. **Clear Spring fullstatutory** (marker5);83607 verified, freefinancialsummary notobtained; own correctedFY25/Q1/Q2 needed.
8. ✅ **L673:** MET at the 12/11 close (§0am) and 12/07 close; dig EXECUTED 12/8 on D:L1523. Open: FGLIC and Brighthouse Life FY2025 annual statements if Will fetches them; AAIA FY2026 annual for impairment/designation (~2027-03-01). Next assessment re-reads both legs fresh on the latest completed close. **No dig absent a qualifying trigger.** Full chain → archive 12-13.
8b. 🆕 **Life-insurer read follow-ups (12/13):** date the Rowan remark at a primary (FT, Apollo or Goldman transcript); re-verify the sponsor classification (CRBG, FG, JXN, LNC; Athene's Jackson stake) at filings; (b) private-credit/affiliated share, (c) offshore-reinsured share, (e) Level 3/equity need statutory Schedule D/BA/S and 10-K fair-value notes per writer: open only on Will's ask. Grade on the next up day: sponsor-tied names vs EQH and AFL (record §6).
9. **Watch:** a THIRD named distributor pausing · the next public FABN syndication · 🆕 **Blue Owl's insurance mandate push** (FT 10/7 relay; no insurer purchase).

---

## BOTTOM LINE

**[2026-12-13 00:05] Life insurers' two-week fall (−16.8 log 11/27→12/11 across 14 US writers, S&P −3.2) is mostly rates plus worry about private-asset and offshore arrangements; I found no evidence of losses at any insurer.** The arrangements are real and documented: Delaware Life holds 35% of its investments in owner-linked assets and will probably miss its 20–25% year-end target (registered SHD-05 at 20%). Athene's model-valued assets, AI loans and FHLB borrowing are large but carry no new public valuation yet. Sponsor-tied insurers fell more, but they are all annuity writers and the gap vanishes on the days that carry the fall. Rowan's remark carries no weight until dated. Next: PFG call graded at Monday's close, NAIC Plenary 12/14, offshore-charge comments 12/15. Nothing moved.

Prior bottom lines (12/12 22:06 and older pointers) → `archive/STATUS_ROTATED_SECTIONS_2026-12-13.md`, last block.
