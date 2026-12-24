# SHADE STATUS

**Last Updated:** 2026-12-24T09:39:29-05:00 — F-SHADE-01 LEG 3 AMENDED (Will, WILL_QUEUE 956 A; PROME prome-a29): the test of the Athene claim is live again. Athene's ratings checked today; no market read, so every other reading is as of 12/22 (§0ar). No score, band, threshold, forecast odds or X1 state moved. Prior header → `git show c2092d5bb6:AGENTS/SHADE/STATUS.md`.

**Signal Status:** 🟠 **STRUCTURAL / LATENT INSURER-WRAPPER STRESS, ONE vector FIRING (Mark Walter's borrower network: Delaware Life, and since 12/19 EquiTrust).** 🆕 **12/18: AM Best cut Delaware Life, Clear Spring Life and Gainbridge to B++ / bbb+, under review negative; with S&P (12/2) and Fitch (12/9) all three agencies are at the BBB+ tier (§0aq).** SHD-03 HIT 12/2 (no regrade); basis change, score at maximum. **🆕 `T-SHADE-01` MET at the 12/21 close (§0ar); MET at 12/18, 12/15 (thin), 12/11 and 12/07; NOT MET at 12/14 and 12/04.** Dig executed 12/8: Athene's AAIA is an Apollo Debt Solutions creditor ($526.6M par notes, 12.83% of surplus at 12/31/2025), not an owner by name; no new dig on a repeat. X1 unchanged; the 10/10 owner fire stays PROVISIONAL. HY environment band RED: 371 [12/17], 365 [12/18] (LIQUID's series). Athene bought ~$2.4B of AI-linked paper in Q3 at AAIA (read 11/26). SHADE tests how insurers absorb, hide, finance or amplify fund stress; no cohort cascade proven. Full prior paragraph → archive 12-19.
**⚠️ KB WARNING:** `domain/sources/` 01–08 are Mar'26 vintage — check `LAST_REVIEWED` before citing.

---

## 0. WHERE EVERYTHING IS

| Surface | Holds | Treat as |
|---|---|---|
| **`STATUS.md`** (this) | Live verdict + rails (§0ad), top-line, vector dashboard (§3), stages (§4), forward calendar + ladder (§6), owners (§7), owed list (§10) | **Boot-read whole. Canonical on live state.** Budget 32,550 B; `python3 scripts/read_cap_check.py --agent SHADE` every closeout. |
| **`REFERENCE.md`** | §2 carried figures (§2Q Delaware Life primary) · §3D/§3R per-vector evidence · §4 map · §5 watchlist · §6M monitor rows · §8 questions | **On demand, by section. STATUS wins on disagreement.** |
| **`research/`** | Per-session deltas — **12/22: `SCHEDULE_S_TSHADE01_NAIC_2026-12-22.md`** · **12/19: `AMBEST_GROUP1001_EQUITRUST_2026-12-19.md`** · **12/16: `SDNY_LETTERS_AND_TSHADE01_2026-12-16.md`** · **12/15: `NAIC_PLENARY_PFG_GRADE_TSHADE01_2026-12-15.md`** · **12/13 evening: `NAIC_PRIMARY_AND_OFFSHORE_CESSIONS_2026-12-13.md`** · **12/12–13: `LIFE_INSURER_FALL_SPONSOR_SORT_2026-12-12.md` (+ `life_fall_2026-12-12/`)** · 12/8 to 12/12 → archive 12-19; older (11/29 night back to 8/28) → `archive/STATUS_ROTATED_SECTIONS_2026-12-13.md` block A | When a verdict needs its evidence. |
| **`archive/STATUS_PRE-ROTATION_*`** | Verbatim prior STATUS files | **Provenance only.** |
| **`instruments/FABN_SUPPLY_ADJUSTED_CANARY_SPEC_2026-08-13.md`** | S1/S2/S3 canary, no-bands rule | Before grading the canary. |

⛔ **Standing rules:** the session delta lives in `research/`; STATUS carries the verdict and live rails only · never raise the budget · rotate verbatim + crc-verify (**the 10/1 banner was written with the wrong offset and the crc caught it — same 15-B defect as 8/28; run the check, never trust the banner**).

---

## 0ar. 2026-12-22 — LINCOLN'S SCHEDULE S, F&G'S NOTES, `T-SHADE-01`

**Record:** `research/SCHEDULE_S_TSHADE01_NAIC_2026-12-22.md`.

| Item | Read |
|---|---|
| ★ Lincoln National Life, Schedule S YE2025 (PRIMARY) | Barbados affiliate, unauthorized: reserve credit **$18,220.2M**, trusts plus funds withheld **111.1%**, above the 104.81% the exposed NAIC text recognizes. Excluding $1,665.6M on an annuity treaty with no reserve credit: 101.9%, about $522M short (illustration, not a computed charge) |
| ★ Correction | Lincoln's $14.1B (12/15) was already out of date: restated to **$13.3B at 12/31/2025; $12.1B at 9/30/2026**. GAAP-only journal error, material weakness; statutory surplus unaffected (8-K 11/16, PRIMARY) |
| ★ F&G | YE2025 Schedule S **not found 12/22**; audited statutory notes used. Own Cayman affiliate: $324.1M on funds withheld, **$390.2M backed by a letter of credit** (22.5% of $1,735.1M surplus; not recognized collateral in the exposed text), $6,289.3M modified coinsurance |
| Key Ratio 1 | Lincoln **493%**, F&G **at least 252%**: "critical" by the letter, first computed here. Dependence on own affiliates, not a loss; no consequence registered |
| `T-SHADE-01` at 12/21 | **MET.** HY 365 [12/18]. 9/24 → 12/21 raw: wrappers −4.99%, managers +2.92%; adjusted −1.36% against +3.76%. Margin narrowing; managers' gain is Ares alone |
| NAIC | content.naic.org challenged again 12/22 08:15 ET: adopted text and letters **not read** |
| Group 1001, EquiTrust | Nothing new after 12/19. EquiTrust's Fitch cut still rests on one Bloomberg excerpt |
| Brighthouse, Apollo mortgages | WALTER's chart is right; $95M is one early bucket (30 to 59 days, 1.5% of book), 60+ days +$11M. Apollo's $2,060M is Athene's own 10-Q, already read. SHD-04 unchanged. New: $750M bank loan committed 12/16 to refinance June 2027 notes |
| **F-SHADE-01** | **LIVE under amended leg 3 (Will 12/24, WILL_QUEUE 956 A):** no Athene downgrade or surplus restatement, 11/06 to 2027-03-31. It could not fire 12/02 to 12/24. The amendment loosens the test after the fact. **Leg 3 at 12/24: not failed; none found** (agencies' own pages not read). Gate, date, legs 1 and 2 unchanged. Letter: `research/L185_Q3_INSURER_READ_2026-11-06.md` §11 |

## Rotated sections — pointers

- **12/22** → `archive/STATUS_ROTATED_SECTIONS_2026-12-22.md` (crc32 `6f5a4a6b`, `tail -n +5`): §0aq (12/19: AM Best, EquiTrust), the 12/19 header and bottom line, verbatim.
- ⚠️ **Still live from §0aq:** A- is not a hard retail floor, **B+ is the next line that matters**; EquiTrust names no Walter-linked investment in its audited YE2025 statement, $12.3B is press; Athene preferreds warning line not met. Unscored: SHD-05 current view 12%; further S&P or Fitch cut of Delaware Life by 3/31 35%; EquiTrust cut or negative watch at S&P or AM Best by 3/31 50%; Truist or Fifth Third resumes by 3/31 10%.
- **12/19** → `archive/STATUS_ROTATED_SECTIONS_2026-12-19.md` (crc32 `5be7c495`, `tail -n +5`): §0ap (12/16: prosecutors' letters), the 12/16 header and bottom line, verbatim.
- ⚠️ **Still live from §0ap:** Delaware Life, Clear Spring and Gainbridge are no longer subjects or targets (letter 11/09), which clears nobody else; Guggenheim's 12/15 letter covers the Guggenheim Private Investments matter ONLY; Walter and TWG reported in settlement talks (WSJ 12/16, SECONDARY); insurer charged by 3/31 3% unscored.
- **12/16** → `archive/STATUS_ROTATED_SECTIONS_2026-12-16.md` (crc32 `4a24f697`, `tail -n +5`): §0ao (12/15: NAIC, Principal, Lincoln and F&G cessions, Athene 8-K), the 12/15 header and bottom line, verbatim.
- ⚠️ **Still live from §0ao:** NAIC 2026-17-L offshore charge [4.81%] pre-tax bracketed, collateral shortfall adds, Bermuda out; Lincoln → own Barbados affiliate: see §0ar (the $14.1B is superseded); F&G Cayman Re surplus $57M without two permitted practices [9/30]. Unscored: some charge for YE2027 ~60%.
- Older pointers (12/15, 12/13b, 12/13) → archive 12-19.
- ⚠️ **Still live from §0am (CATO corrections, 12/13):** ① the Rowan 'insurer collapses in 27' remark carries NO WEIGHT until a primary dates it; ② stress channels are possible, not an established order; ③ say "no new public valuation found", never "not revalued"; ④ NAIC: a distant effective date does not make a proposal irrelevant to near-term prices, and a comment deadline is not an economic event (12/13: no new NAIC document fell in 11/27–12/11).

⛔ **GUARDS still live (from 10/1):** 12× leverage RETRACTED, filing says 5.1× · n=2 distributors of an unknown denominator, "paused" ≠ terminated; refutation pre-registered (probes close with no charges AND a distributor resumes ⇒ marker (0) FALSE POSITIVE) · never quote S2 without S1; never difference NPORT +37.8bp (pooled) against +40.2bp (paired). Guard (1) "no post-pause flow figure" RETIRED 11/18 (§0y, archived 11/26).

## 1. Top-line read

**Fund-level stress is BROCK's confirmed domain; a live insurer-wrapper systemic cascade remains unproven.** `T-SHADE-01` MET at the 12/07, 12/11, 12/15, 12/18 and 12/21 closes, NOT MET at 12/14 (dated readings; dig executed 12/8); the 10/10 owner fire remains provisional. Life insurers fell −16.8 log 11/27→12/11 (§0am): documented affiliated arrangements, **no evidence of losses found**; a basket reading supplies no insurer loss by itself.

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

**Composite (#1–5,7): 20/30, unchanged.** ⚠️ **The firing vector is ONE BORROWER NETWORK (two insurer groups, not independent; re-worded 12/19 from "single-name") and moved on mechanism, not realized loss — guard against reading it as cohort credit stress.** Per-vector evidence → `REFERENCE.md` §3D/§3R.

| Vector | Live read |
|---|---|
| **#1 Asset-transfer** | 🔴🔴 Delaware Life: affiliate-contingent **$16,822M = 32.82% GA** (pair: +2.75% $ / −2.85pp share). SSAP-25 filer-self-defined test. S&P **BBB+ CreditWatch Negative (cut from A- 12/2, §0ae)**; **Fitch BBB+ Negative Watch 12/9 (§0aj)**; 🆕 **AM Best B++ under review negative 12/18 (§0aq)**. Marker (0) MET 8/28. 🆕 **11/18: $16,820M = 32.64% GA at 9/30 (flat); $2.7B of the parent exchange settled after quarter end; LP/equity received; DLIC paid $303.5M of an affiliate's bank loan (11/18, archived). Basis change, score at max.** ⚠️ No realized loss established; 🆕 12/16: prosecutors dropped DLIC, Clear Spring and Gainbridge as subjects or targets (letter 11/09); investigation open, owner in reported settlement talks (§0ap, archived). 🆕 12/19: EquiTrust added to the read (Fitch BBB+, §0aq). |
| **#2/#5 Ratings, AMAPS, Athene perimeter** | **Six named AMAPS positions $17,013M at 9/30** (Athene Q3 10-Q; five were $13.515B at 6/30) — a named floor, not a total; AHL/WHCOguarantee primary15%O, Ounknown. **Athene's US insurer detail PUBLIC quarterly**; economicallocation remainsmissing. ~$7.4B ≈ 85% of the ARI price landed at AAIA BY DATE — ⚠️ ARI identity UNDETERMINED by the 10/1 rule-based match (31.4% matched; `research/ARI_ATTRIBUTION_MATCH_2026-10-01.md`). Egan-Jones: 8/12 denial ≠ revocation, ladder 🟢 not advanced. |
| **#3 FABN/FHLB** | 🟠 kill-path-1 **YELLOW**; **Q3 deck (Bloomberg data as of 11/9, read 11/16): Athene 5Y FABN T+117, peer penalty +25.25 bp like-for-like / +21.33 bp ex-LNC** (Q2 deck T+110, J.P. Morgan 8/7; vendor changed); holder-side NPORT +37.8bp is a 6/30 estimate. RED bar >250bp or a pulled syndication, far. 9/30: S2 34.2%, FHLB room $3.9B (11/6, archived 11/18). |
| **#4 NAIC/AG55/SVO** | 🟠→🟡 Adopted AG55 + final2025YE template read: scoped/confidential analysis; dedicated L3/PIK/PLR fields absent there, blanket public mandate unsupported. Final2026 template unresolved; no frozen-spec change. 🆕 **Fall NM 11/14–17, CRP framework ADOPTED by Plenary 12/14 (§0ao, one press root); offshore non-reciprocal charge exposed (comments 12/15, YE2027; collateral shortfall adds); affiliated-investment model law = request, EX approval pending. Score unchanged.** |
| **#7–9** | Double-jeopardy lender leg refuted at named-entity level · Robinson allegation-grade · system 🟡/🟠: **HY 365 [12/18], LIQUID's series ⇒ environment band RED (>350).** 🆕 Altana (Robinson) holds CDS on unnamed US life insurers (CNBC 12/14, no size): vector #8 unchanged. **`T-SHADE-01`: MET at the 12/21 close (§0ar), 12/18, and 12/15, thin; NOT MET at 12/14; MET at 12/11 and 12/07; dig executed 12/8 (double jeopardy not established; score unchanged).** Prior row (HY 348 [12/02]) → archive 12-13. |

---

## 4. Insurer-wrapper transmission map

**Full map → `REFERENCE.md` §4.** Stages: **1** BROCK fund stress → **2** assets move into insurer/captive/rated structure → **3** capital/rating treatment masks risk → **4** funding channel accelerates → **4b** distribution channel closes (liability-side inflow; added 8/28) → **5** system bridge. 🆕 **10/1: stage 2 is now OBSERVABLE at the US insurer entity quarterly (AAIA Schedule B/D/BA Pt 2-4) — the gap was mine, not the issuer's.**

---

## 6. Regulatory / funding calendar — FORWARD rows only

| Date / Window | Item | SHADE read | Status |
|---|---|---|---|
| **Ongoing — SHADE-OWNED** | 🔴 **Delaware Life / Clear Spring — SDNY + SEC probes: ESCALATION LADDER** | **(0) COUNTERPARTY/DISTRIBUTION — ✅ MET 8/28** (Truist + Fifth Third paused; n=2, share unsized) · **(1)** charges/Wells — not met; 🆕 three insurers dropped as subjects or targets (§0ap), talks reported at the owner · **(2)** further rating action — ✅ **MET 12/2: S&P A- → BBB+, CreditWatch Negative (§0ae)**; 🆕 **Fitch A- → BBB+, Negative Watch, 12/9 (§0aj)**; 🆕 **AM Best A- → B++, under review negative, 12/18 (§0aq)** · **(3)** Delaware DOI action (permitted-practice change, corrective order, RBC-driven intervention) — not met; 🆕 the department has announced its own investigation (SECONDARY), corrects the 11/20 and 11/29 basis · **(4)** remediation size/timetable — 🆕 **EXECUTING (Q3 Note 22, 11/18): $3.8B approved 10/21, $2.7B settled to 11/16, $1.2B filed; wind-down to zero by 6/30/27 (issuer deck); APA unapproved** · **(5)** Clear Spring own restatement — issuer table read,83607 verified; full statutory capital/funding bridge owed · **(6)** probe widens to Guggenheim AM — not met; 🆕 premise corrected: Bloomberg 7/22 says prosecutors began there, before the insurers (§0ap); Guggenheim added to Schedule Y 9/30 (ownership, not probe). Civil class actions (Rosner, Kalinsky) are not a rung. Rungs are INDEPENDENT unless ordering is sourced. ⚠️ No rung covers EquiTrust; asked 12/19, closed NO CHANGE. | **Live — (0) MET, (4) EXECUTING** |
| **After Tue 2026-12-15** | **Offshore-reinsurance charge: comment letters, next Life RBC WG text** | Comments close 12/15 (procedural). Watch: the bracketed factor, the collateral forms recognized, any carve-out for affiliates. UNSCORED ~60% some form for YE2027. content.naic.org was a stop 12/15 and 12/22. 🆕 Main exposed point is F&G's $390.2M on a letter of credit (§0ar); watch that facility in its FY2026 notes | Forward |
| **By 2027-03-31** | **SHD-06: criminal resolution with, or charges against, Walter or TWG made public** | **Registered 12/16 at 40%.** DOCKET line 1712. Cash paid in a settlement would compete with the DLIC swaps (INFERRED) | Forward |
| **Next completed close with a new HY cell** | **`T-SHADE-01`** | MET at 12/21 (§0ar), 12/18 and 12/15; NOT MET at 12/14; MET at 12/07 and 12/11; dig done 12/8. Fresh read of both legs; no new dig on a repeat MET | Standing |
| **Read by 2027-03-31** | **SHD-05: Delaware Life affiliated share ≤25.0% at 12/31/2026** (APA target 20–25%) | **Registered 12/13 at 20%.** 35% pro forma 11/16; approved + filed pipeline ≈31%; APA unapproved; parent reported short of cash (§0am). 🆕 AM Best 12/18: transfers slower than first expected; unscored view 12% | Forward |
| **By 2027-06-30** | 🆕 **SHD-07: AM Best cuts Delaware Life below B++** | **Registered 12/19 at 25%.** Under review negative; the trigger AM Best names is a missed decline in affiliated holdings. DOCKET line 1762 | Forward |
| **Mon 2027-05-03** | 🆕 **EquiTrust FY2026 audited statement on EDGAR** (last year's was filed 4/30) | Related-party note naming Walter entities, any reclassification, the permitted practice, Level 3 share (49.5% of bonds at YE2025) | Forward |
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
3f. Done items 3 and 3f → archive 12-19; WQ-678 Changelist B (9 optional charter trims) still deferred.
3e. **EquiTrust / Guggenheim Universe lead:** ✅ 12/19 EquiTrust FY2025 audited statement read (§0aq): dated next read **Mon 2027-05-03**. Open: Heritage Life and Security Benefit statutory (not dated), and the "Chicago-street" LLC family in DLIC's Q2 Schedule D. Prior text → archive 12-19.
4. **Delaware Life TWG implementation** — ✅ 11/18: $3.8B approved, $2.7B settled (Note 22). Next: Q4 settlement of the rest, $1.2B approval, APA approval, composition of TWG assets received (issuer quarterly disclosure page, "Affiliated Investments Reduction Update"), 1001CF repayment. FY2026 annual ~2027-03-01.
5. **AG55 residual:** adopted text/final2025YE template recovered10/12; final2026 revision/completed filings unverified. Blanket public L3/PIK/PLR premise unsupported; re-spec belongs to PROME/Will.
6. **Clear Spring fullstatutory** (marker5);83607 verified, freefinancialsummary notobtained; own correctedFY25/Q1/Q2 needed.
8. ✅ **L673:** MET at 12/21 (§0ar), 12/18 and 12/15, thin; NOT MET at 12/14; MET at 12/11 and 12/07; dig EXECUTED 12/8 on D:L1523. Open: Brighthouse Life FY2025 annual statement and FGLIC's FY2025 Schedule S if Will fetches them; AAIA FY2026 annual for impairment/designation (~2027-03-01). Next assessment re-reads both legs fresh on the latest completed close. **No dig absent a qualifying trigger.** Full chain → archive 12-13.
8b. 🆕 **Life-insurer read follow-ups (12/13):** date the Rowan remark at a primary (FT, Apollo or Goldman transcript); re-verify the sponsor classification (CRBG, FG, JXN, LNC; Athene's Jackson stake) at filings; (b) private-credit/affiliated share, (c) offshore-reinsured share (12/13: counterparties named at SEC basis for PFG, LNC, FG; 12/15: GAAP amounts, §0ao; ✅ 12/22 Lincoln Schedule S read; **still owed: FGL Insurance YE2025 Schedule S**, not found 12/22, and whether an unauthorized Bermuda reinsurer is in scope), (e) Level 3/equity need statutory Schedule D/BA/S and 10-K fair-value notes per writer: open only on Will's ask. ✅ Up-day check graded 12/19, mixed (§0aq).
9. **Watch:** a THIRD named distributor pausing · the next public FABN syndication · 🆕 **Blue Owl's insurance mandate push** (FT 10/7 relay; no insurer purchase).

---

## BOTTOM LINE

**[2026-12-22 08:21] Nothing new broke at the Walter-linked insurers, and the offshore question got smaller.** Lincoln's own schedule shows its $18.2B Barbados cession covered 111% by trusts and withheld assets, so the proposed charge mostly misses it unless one $1.7B balance is thrown out. The exposed spot is F&G: $390.2M ceded to its own Cayman company rests on a letter of credit, a form the proposal does not count. That is about a fifth of its surplus, but the proposal is not adopted and swapping the collateral would cure it. The stress trigger stayed on, by a thinner margin. I still expect a slow squeeze at Delaware Life and EquiTrust into mid-2027, not a run. Next: the 12/31 affiliated share, the AM Best review, a third seller stopping, a settlement with prosecutors.

Prior bottom lines: 12/19 10:34 → the 12/22 archive above; 12/16 13:58 → the 12/19 archive above; 12/15 09:01 → the 12/16 archive above; 12/13 20:47 → the 12/15 archive above; 12/13 00:05 → `archive/STATUS_ROTATED_SECTIONS_2026-12-13b.md`; 12/12 22:06 and older → `archive/STATUS_ROTATED_SECTIONS_2026-12-13.md`, last block.
