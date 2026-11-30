# REGINALD STATUS

**Last Updated:** 2026-11-30 00:22 ET: organisation pass (Will 00:20 ET). The top of this file is now one NOW block; the dated update paragraphs (11/27 to 11/30), the stamp chain and the old next-work line moved verbatim to `archive/STATUS_rotation_2026-11-30.md` BLOCK T81, crc32 `fbbf57c4`. No figure, trigger, prediction or judgment changed.

## NOW: read this first (as of Mon 2026-11-30 00:22 ET)

**Where things live:** this block is the current situation. Dated items for this week, with times and what each result would mean, are in `CALENDAR.md` § THIS WEEK, the only home for dates. Trigger levels are in § THRESHOLD STATUS below. How each figure was obtained is in the KB row or report cited.

| Item | State (dated) | Evidence |
|---|---|---|
| United Fidelity Bank, fsb (Indiana, cert 29566) | Failed Fri 11/27: the 7th US bank failure of 2026, not one of my 14 names. Assets $5.9B; First Citizens took $4.5B of $5.37B deposits; FDIC cost estimated $1.83B (30.9% of assets). Cause: a related-party multifamily book. FDIC purchase agreement, bid summary and First Citizens 8-K NOT POSTED [11/29 21:2x ET] | KB ML-REG-333, 338, 339; `reports/2026-11-27_united-fidelity-failure/` |
| Weekend | No second failure and no FDIC, OCC or Fed action on another bank found through 11/29 21:22 ET | report `reports/2026-11-29_preopen-UF-legs/REPORT.md` §1 |
| Is it contained? | Working read: yes. It rests on (1) the 2026 failure record: all 7 failures had prior formal regulator action, and five failed on five unrelated causes; (2) Monday's market test (T1 to T4, `CALENDAR.md` § THIS WEEK). DEWEY's look-alike screen (no second bank with United Fidelity's pattern at 9/30) is supporting context only, because it was built from that bank's own pattern (RED 11/29, accepted) | report 11/29 §2, §4; `ADDENDUM_sunday-night.md` §C |
| Credit market | High-yield spread 377bp [11/25]: `REG-T-04` FIRED 11/23, exit run 0 of 5. Banks are not driving it: bank-credit cross-check BANK-ABSENT; the 11/23 to 11/27 window closed with the bank preferred basket −0.75% | § THRESHOLD STATUS; KB ML-REG-346 |
| WAL | `REG-T-02` FIRED since 9/1, exit 0 of 3; $71.38 [11/27] against the $81.90 exit | § THRESHOLD STATUS; `registry/REG_T02_EXIT_LOG.tsv` |
| Thesis | Severity is CONCENTRATED, not tier-wide (FLG 6, EGBN 5, AMTB 5 on the 0–6 matrix). Carries an open 11/07 qualifier: the breadth test read BROADER on its letter, weakly | § THESIS below |
| Side list | Union County Savings Bank (NJ, cert 12013; mutual, no stock): negative margin and GAAP equity −$69.9M [9/30], a rate-loss shape, not United Fidelity's. Read at the 12/31 Call Report | KB ML-REG-344 |
| DEWEY weak-bank pool (corrected 11/29) | Below adequately capitalized, ex United Fidelity: 4 banks, $208.9M. Texas-ratio group: $46.7B (MidFirst, Newtek), but both fall out once U.S.-guaranteed loans are set aside | KB ML-REG-347 |

**Live projections (unscored):** Monday shows no transmission, about 80%. United Fidelity stays a one-bank event through 12/28, about 80%. No HY close at or under 330 by 12/11, about 65%; the bank leg stays absent through 12/11, about 70%. 2026 ends at 7 failures, about 75%.

**Open, not dated:** (1) Resolve the 11/07 qualifier. Both inputs it waited on are in (FDIC population counts 11/17, Q3 QBP 11/25), but the judgment has not been re-read; this is a thesis-level read and goes to `thesis/CHANGELOG.md` if it changes anything. (2) Leg 1 when the FDIC documents post. (3) The frozen Q3 per-bank borrowing screen can now run: FDIC 9/30 data is posted (API read 11/29). (4) GDOT 10-Q still unfiled [11/06]; Nano Banc L515, L517; Fed OIG review ~3/25/27.

**Codes used in these files:** `REG-T-nn` = a registered trigger (`registry/THRESHOLDS.tsv`). `REG-nn` = a scored prediction (`workbook/PREDICTIONS.tsv`). `ML-REG-nnn` = an evidence row in `workbook/KB.tsv`. `SIG-W-…` = a WALTER news card. `D:Lnnn` or `Lnnn` = a line of `PROME/DOCKET.tsv`. `WQ-nnn` = a Will ruling (`PROME/WILL_QUEUE.md`). "Legs 1 to 8, D" = steps of PROME's United Fidelity plans (`PROME/plans/2026-11-27_bank-failure-investigation-PLAN.md`, `PROME/plans/2026-11-28_why-seven-failures-PLAN.md`). T1 to T4 = Monday's transmission tests. BANK-ABSENT = the bank-credit cross-check finds banks are not part of a wide HY move (`reports/2026-07-30_bank-side-HY-attribution.md`). Texas ratio = noncurrent loans plus foreclosed property over tier 1 capital plus allowance. `BLOCK Tnn, crc32 xxxxxxxx` = a passage moved verbatim to `archive/`, with its checksum. A date in [brackets] after a figure is its observation date.

**Current judgment (11/07 qualifier):** the registered breadth test reads BROADER on its letter, weak, so the line below no longer stands unqualified until the FDIC population count and Q3 QBP read → `thesis/CHANGELOG.md`. **Judgment 10/30, substance unchanged from 10/22:** severity is concentrated, not tier-wide. Q3 problem loans rose at 7 of 10 names: **the leg with history behind it, KEPT** (2007–10 problem-loan rise vs later charge-offs ρ +0.46, DEWEY). Coverage fell at 6 of 8, and **L801 (10/30) DROPS coverage decline as a predictor**: the joint pattern preceded a ≥25bp charge-off jump in 2 of 10 episodes vs 25% of all quarters, and coverage change added nothing once the problem-loan rise was counted (ρ −0.06). Coverage stays a question about loans called safe on collateral (FLG $1,548M without allowance [9/30]; FLG exit shares 87.5% payoff / 1.6% cure were H1 only: 9M 75.3% / 13.1%, Q3 29.7% / 56.3% derived, one quarter, class and cause undisclosed → FLG 10-Q leg 11/07), graded by loss on exit. Matrix coverage point stays frozen: the 11/07 test shows S1 no better than S2, so L801 stands → `reports/2026-10-30_L801/REPORT.md`. The FL books hold. Rates move regionals (10Y ~5.0%; SBCF lost ~$1.63/share of TBV to AOCI in Q3). The HY widening was BANK-ABSENT and had partly reversed by 10/30; it re-widened to 377 [11/25] with the bank leg still absent (update 11/27). Small-bank borrowing rose fast (+11.8% in 6 weeks, 97.5th pct since 2010) from a low base (4.55% of assets, 18th pct), mostly funding loan growth while deposits rise. No forward edge for KRE (n=5); descriptive, no registered line → `reports/2026-10-28_small-bank-borrowing-deep-dive.md`.

*Evidence limits (10/22 to 11/06: EGBN Q4 wall unobservable at the 10-Q, VLY and FLG disclosure gaps, SBCF reserve unexplained; reported provisions do not prove loss completeness, Will 10/20) → `archive/STATUS_rotation_2026-11-27.md` BLOCK T74, crc32 `0795892d`.*

## THESIS: The Convergence

> *8/20 reconciliation note (the retired eight-channel framing sat here 7 days after THESIS was retired for it) → BLOCK T12, crc32 `ff770d7b`.*
> ⚠️ **11/07 qualifier: L180 reads BROADER on its letter, weak; the 11/25 QBP put ~3/4 of the regional foreclosed-CRE rise at Bank OZK.** No score moved. Full text → `archive/STATUS_rotation_2026-11-27.md` BLOCK T80, crc32 `62f52c8d`.
> **LIVE CLAIM: severity is CONCENTRATED, not tier-wide** — of 14 primary-sourced filers, **3 elevated, 8 score ≤2** (`BANK_EXPOSURE_MATRIX.md` v2.0). Concordant with the FL card (4-of-4 REVERT, 8/10) and the Q1 cohort NCO decomposition (Hyp A, 6/8). ⚠️ **The concentration is at DIFFERENT NAMES than assumed — FLG/EGBN/AMTB on instruments; WAL and OZK mid-pack.** ★ **9/26 CRE-specific cut (Will-asked): the three most worth investigating for CRE are FLG · EGBN · OZK. AMTB's score is mostly NON-CRE credit (CRE = 30% of nonaccruals on the Call Report, 5.8% on its own basis), and OZK's $288M of foreclosed CRE is invisible to the matrix credit leg.** → `reports/2026-09-26_CRE_vulnerability_top3.md`. Matrix scores unchanged: the 11/07 frozen test showed no skill, and the re-score has no registered letter. ⚠️ **Only 2 of the 8 channels below are instrumented here; the rest are owner-held** (map → matrix §6).

This desk instruments **2 channels**: CRE and Hidden CRE (MI3, `workbook/MI3_COHORT_SUMMARY.md`); the rest are owner-held (map → `BANK_EXPOSURE_MATRIX.md` §6). Full note incl. the rotated channel table pointer (BLOCK T34) → `archive/STATUS_rotation_2026-11-17.md` BLOCK T59, crc32 `533edab4`.

---

## SIGNAL DASHBOARD → **`STATUS_DASHBOARD.md`** (cold, on-demand — NOT a boot read)

*42 channel rows split out 9/02 (crc `1585e8e9`); live levels stay in §THRESHOLD STATUS. Note → BLOCK T13, crc32 `eb9e9c85`.* Re-check size at any append.

## RESEARCH — POSITION NAMES (pointers to canonical state)

⚠️ **OZK and WAL are PEER AGENTS: read `../OZK/STATUS.md` / `../WAL/STATUS.md`. Their version, EV and PT are never mirrored here.** Full note → `archive/STATUS_rotation_2026-09-24c.md`.
*(→ BLOCK T29, `72424e60`)*

---

## CONVERGENCE MATRIX — Targets & Positions

> **Matrix detail (method notes, runway/reserve legs, per-bank narrative rows) → `STATUS_MATRIX.md` — COLD, on-demand, NOT a boot read; split verbatim 2026-09-24, crc-stamped.** Scores below are the live line; ⚠️ a `0` means clean on the scored channels only, not a clean bill of health. Method + full table → `BANK_EXPOSURE_MATRIX.md`.
> **🔴 FLG 6** *(was LAST)* · **🟠 EGBN 5** · **🟠 AMTB 5** *(absent from v1 entirely)* · VLY 3 · **OZK/WAL/SSB/BKU/SBCF 2** *(WAL was 1st=)* · ZION/MTB/CUBI 1 · **CFG/HBAN 0** *(CFG was 3rd)*.
> 🔴 **FLG price ladder `VX-REG-6.03` RED since 10/7** (band 3 $11.39 broken at $11.30 [10/7]). **Last settled $10.75 [11/27 half session] = −24.5% vs FROZEN $14.24; 36 settled closes below RED since 10/7** (detector 11/29, state unchanged; ladder exhausted). Insider buys: CFO Lee Smith 5,000 sh at $9.93 [11/20], CEO Joseph Otting 47,324 sh at $10.49 [11/10], director Alan Frank 10,000 sh at $10.14 [10/27] (KB ML-REG-318, 306, 254). Matrix score unchanged (price is not an input). Prior line → `archive/STATUS_rotation_2026-11-27.md` BLOCK T75, crc32 `8c2106b3`.



*Cohort Signal (Hyp A, 6/8) + Life-Sci sector signal: graded and canonical elsewhere → `archive/STATUS_rotation_2026-09-14.md` BLOCKS P+Q; stub → BLOCK T11, crc32 `18724a40`.*

---

## KEY CATALYSTS

*Forward dates/status are owned by `CALENDAR.md`; read plan → `reports/2026-10-09_Q3_earnings_read_plan.md`. CUBI/FLG are issuer-confirmed there. Prior stale date mirror preserved in `archive/STATUS_catalyst-pointer_closeout_2026-10-20.md`, crc32 `6b4a6b58`. Do not infer a completed grade from elapsed time.*

---

## CROSS-AGENT TRIGGERS

> ⛔ **THIS TABLE CARRIES THE ROUTING, NEVER THE LEVEL — every level is canonical in §THRESHOLD STATUS above. Duplicating a level IS the drift vector; point at the owner, never restate.** *(9/02 de-dup rationale + worked example → BLOCK T6, crc32 `1b7dacdf`; the example is quoted live in `NEXUS_BRIEF.md`.)* `[[finding_a_ruling_governs_the_next_write_not_the_existing_state]]`

| Condition | Level | Routing on fire |
|---|---|---|
| Claims >300K | → §THRESHOLD STATUS | LABOR → all ORANGE banks escalate to RED |
| HY OAS >320bps (`REG-T-03`) | → §THRESHOLD STATUS | CARL → credit transmission confirmed. ⚠️ **A wide HY print is NOT self-evidently bank transmission** — run the bank-credit cross-check first (`reports/2026-07-30_bank-side-HY-attribution.md`; the 7/27-29 sustain was `BANK-ABSENT`). |
| HY OAS >350 (`REG-T-04`) | → §THRESHOLD STATUS | LIQUID + Will → issuance freeze. **Single-issuer disclosure rider (WQ-512 RULED APPROVE A, Will 2026-10-23 17:01 ET):** at a fire, the Will-facing consequence states named-issuer contribution (CSC/Optimum 0.47% of HYG [10/22]; +1,000bp on CSC ≈ +4.7bp) and the index level without those issuers; no level, operator, instrument or consequence moves; exit (≤330 ×5) read with the 10/31 index-rebalance caveat → `registry/NOTES.md`. |
| ⚠️ HY OAS <260 | → §THRESHOLD STATUS | **REVIEW trigger, NOT auto-exit** (re-anchored 6/19, Will-confirmed). Anchor-drift: the thesis narrowed to WAL-idiosyncratic + CRE; broad HY does not print it. |
| **CCC/HY >3.6× (3 consec)** — `VX-REG-18.04`, **MINE** (PROME 8/28) | → §THRESHOLD STATUS | LIQUID/BROCK → tail-decoupling. ⛔ **The vector's own rule decides escalation, not the level: HY-tightening-led = denominator artifact = NO escalate; only a CCC-LED re-cross escalates.** Escalation STOOD DOWN 8/13 (Will). Full definition → `research/CCC_HY_TRIPWIRE_2026-06-25.md`. |
| CLO AAA >165bps · iTraxx Sr Fin >100bps | **[STALE — no vintage; do not cite]** | LIQUID → BDC transmission (LIQUID-owned, ask don't re-derive) · HANS → EU→US contagion (a DATA-SOURCE gap, not an instrument-identification one). Rows → BLOCK T10, crc32 `9867efbc`. |
| SOFR−IORB >+15bps (`REG-T-08`) | → §THRESHOLD STATUS | LIQUID → FHLB spike. See §THRESHOLD STATUS §Funding plumbing for the structural read (the repo-to-IORB cushion has been consumed; it changes the CONVERSION RATE, not any level). |

## FRAMEWORKS (detail in workbook/)

*Framework files: `workbook/CHANNELS.md` · `workbook/CRE_ARCHITECTURE.md` · `workbook/CONVERGENCE.md` (retired framing, history) · `workbook/NDFI_RESEARCH.md`. Full line → `archive/STATUS_rotation_2026-11-17.md` BLOCK T60, crc32 `a9572203`.*

---

## SUB-AGENTS & PEER COORDINATION

*Peer snapshot table (CREED/BROCK/CORAL/BELT/RENO rows, Apr–Jul vintages) → BLOCK T7, crc32 `8e07393b`. **Read each peer's own `STATUS.md`** (`../CREED/`, `../BROCK/`, `../CORAL/`, `../OZK/`, `../WAL/`, `../FLG/`). Two fences travel with any CREED cite: ① the `$875B` 2026 maturity wall is MINE (MBA, ALL-CRE), not CREED's CMBS-only figure (~9× apart); ② CREED's DQ/SS are RATES, WALTER's 'distress −$3.49B' is a BALANCE.*

---

## PREDICTIONS

**Canonical state: `workbook/PREDICTIONS.tsv`; resolve-by dates `registry/PREDICTION_RESOLVE_BY.tsv`.** Open: REG-01, 03, 06, 27, 28, 29, 30, 33, 35. **REG-37 (30%) and REG-34 (25%) RESOLVED TRUE 11/24** on HY 352, 376, 363 (both forecasts on the wrong side; REG-34's near-miss exception not engaged); **REG-36 VOID 11/20 (Will WQ-722, superseded by REG-37; encoded 11/23, no grade, cells byte-preserved)**. Dated registration and resolution prose (10/16 to 11/11: REG-31 TRUE, REG-32 FALSE, REG-35 registered, REG-08/10 corrected) → `archive/STATUS_rotation_2026-11-17.md` BLOCK T51, crc32 `05bf3bde`.

---

## EXIT RULES

**Kill rail re-derived: 2026-10-22** (DAEDALUS D:L793 item 1; prior text → `git log -p -- AGENTS/REGINALD/STATUS.md`, unchanged since 2026-03-05 except the 6/19 re-anchor). These are **thesis stand-down rules for this desk**, not trade orders: positions are Will's, cards are TERRY's (root rule #5).

| Rule | Letter (each leg countable) | State (dated per cell; refreshed 2026-10-28) | Status of the rule |
|---|---|---|---|
| **Systemic backstop** | BTFP 2.0 (or equivalent Fed term-funding facility for banks) announced | NOT FIRED | **In force, auto stand-down** (unchanged) |
| **Broad credit** | HY OAS < 260bp | NOT FIRED (377 [11/25]) | **REVIEW trigger only** (Will 6/19, unchanged) |
| ~~Exit 50%~~ | RETIRED as an exit 2026-10-22 (anchor-drifted); Claims >300K stays a LABOR → REGINALD escalation | — | Full row → `archive/STATUS_rotation_2026-11-17.md` BLOCK T52, crc32 `fd6f793e` |
| **CRE anchor — WAL source** | Stand-down REVIEW if WAL Q3 ex-fraud NCO <25bp AND office classified ≤$500M at WAL's Q3 10-Q | NCO 30bp, no fraud attribution; office classified $272.75M [10-Q 10/30] | **NOT FIRED, FINAL for Q3.** Full row → `archive/STATUS_rotation_2026-11-27.md` BLOCK T76, crc32 `d68527aa` |
| **CRE anchor — CMBS flows** (kept from the 6/19 text) | Office CMBS new-delinquency month-over-month negative **2 consecutive Trepp prints** AND bank CRE-DQ tier-creep reverses (FDIC QBP by size tier, 1 quarter) | **Run 0 [Oct, 11/05]:** office DQ rose 12.16 → 12.33 (Trepp Table 2 via CREED); office-only new-delinquency dollars are not printed, so the month-over-month grain stays UNREAD. Tier leg: Q3 QBP read 11/25 (>$250B NFNR PDNA 2.48 → 2.27; $10-250B 1.22 → ~1.18 weighted from the split tiers); the AND needs the Trepp leg first, so no grade | **In force.** Read via CREED at each Trepp print |
| **CRE anchor — recognition lane** (re-keyed to current quarters, existing pre-registered instruments only; no new threshold) | Stand-down REVIEW if **all three** hold: (1) FL frame aggregate = NO TRANSMISSION (≥3 of 4 HOLDS, frozen frame 9/24); (2) L180 breadth test at the 11/07 Call Report run = NOT BROADER; (3) REG-03 resolves FALSE (FDIC Q4 QBP, ~late Feb 2027) | (1) **NO TRANSMISSION, FINAL [11/06]:** AMTB, SSB, SBCF final HOLDS; BKU final MIXED, its primary cell transmitted alone on one modified credit (A3: H=3, T=0, m=0); (2) **BROADER on the letter [11/07], so this leg is NOT met and the REVIEW cannot fire this cycle**, through the unsized foreclosure limb; (3) OPEN | **In force.** The AND structure is three independent dated instruments; each already has its own base rate in its frame. A REVIEW re-opens the thesis claim, not a position |

## ⚠️ THRESHOLD STATUS — observations retain each row’s source date; cleanup is not a refresh

> *(→ BLOCK T30, `597017ec`)*

| Metric | Threshold | Current | Note |
|--------|-----------|---------|------|
| **FHLB advances** | **>$700B, sustain 3 official qtrs; exit <=$650B ×2** | **$798.428B** [9/30/26, Combined Financial Report Q3]; $810.7B [6/30] | 🟠 **`REG-T-06` REVIEW, official run 3 of 3 (graded 11/16).** Breadth recorded 11/16: concentrated (top four ≥52.1% of YTD growth; SEC-panel median −0.4% YTD, 0.0% Q3); no escalation. REVIEW is not a crisis label (WQ-414). Procedure `registry/NOTES.md` §REG-T-06; hub `research/FHLB/README.md`. Full cell (sources, sha256, nowcast, Q2 instrument note) → `archive/STATUS_rotation_2026-11-17.md` BLOCK T53, crc32 `f2cf9b3e`. |
| **WAL** | **<$78** | **$71.38** [11/27 half session, settled, Yahoo only, single witness; graded 11/28]; $70.76 [11/25 settled; Yahoo/Nasdaq agree]; 70.43 [11/24] | 🔴 REG-T-02 FIRED; exit 0-of-3; 62 rows through 11/27 in `registry/REG_T02_EXIT_LOG.tsv`. Suppressed sub-$78 re-entries, no new fire; needs +14.74% to reach $81.90. Rows of this table before 11/27 → `archive/STATUS_rotation_2026-11-27.md` BLOCK T73, crc32 `fe713cf3`. |
| KRE | <$60 | **$70.35** [11/27 half session, vendor last via `market.py`, retrieved 11/29 ~14:15 ET; no second witness]; $69.83 [11/25 settled; Yahoo/Nasdaq agree]; 69.76 [11/24] | 🟡 `REG-T-01` UN-FIRED; $10.35 above line. 11/23 → 11/25: KRE +0.42% vs SPY −0.77%. |
| HY OAS | >320 (`REG-T-03`) · >350 (`REG-T-04`) | **377bp** [FRED 11/25 first-published, posted 11/27 ~12:35 ET]; **372 [11/24]**; 363 [11/23]; 376 [11/20]; 352 [11/19] | REG-T-03 CREDIT-CANARY-FIRED remains (exit ≤300 ×5, run 0). 🔴 **REG-T-04 FIRED 11/23 (352, 376, 363); ISSUANCE-FREEZE to LIQUID and Will 11/24; exit ≤330 ×5, run 0 through 11/25** (LIQUID 11/24: "not a freeze, selective"). ⚠️ A CSC default plus the 11/30 month-end rebalance can lower the index mechanically. WQ-512 rider: issuer effect UNMEASURED. Wide HY alone is not bank transmission: cross-check 11/23 → 11/25 BANK-ABSENT, softer (update 11/27). |
| **CCC/HY ratio** | >3.6× (3 consec) | **3.76×** [CCC 1,417 / HY 377, FRED 11/25]; 3.78× [11/24]; 3.82× [11/23] | HARD-FIRE continues. 11/24 → 11/25: CCC +12, HY +5, ratio down: NO escalate (only a CCC-LED re-cross escalates). **B 413 [11/25], above ORANGE 330 since 10/29;** BB 228 [11/25]. Watch row, no trigger. LIQUID owns re-entry. |
| **Office CMBS DQ** (`REG-T-07`) | >15% ×3 Trepp prints | **12.33%** [Oct 2026, Trepp Table 2 via CREED, print 11/2]; 12.16% [Sep] | 🟠 NOT FIRED, 2.67pp below, sustain 0. Bank transmission NOT established. REG-01 on track. Full cell → `archive/STATUS_rotation_2026-11-17.md` BLOCK T55, crc32 `e43f940b`. |
| Claims | >300K | **189K** [w/e 11/21, investingLive via WALTER -007; dol.gov 403 to WALTER, not read at issuer]; 202K [w/e 11/14, revised from 203K]; continuing 1,697K [w/e 11/14] | 🟢 111K of buffer. LABOR owns the read. |
| VIX | n/a | vendor ^VIX close **26.36** [11/24], premarket high 30.40 (WALTER SIG-W-20261124-001, Cboe not read); **35.89** [VIXCLS 11/20]; 28.44 [11/19] | 🟠 No volatility grade (VIOLET owns); WALTER FLASH legs >30 and +5 met 11/20. |
| Brent | n/a | `BZ=F` $90.84 [11/27 half session, vendor last, retrieved 11/29 ~14:15 ET; not a settle; contract month UNKNOWN to the tool]; WTI `CL=F` $83.08 [11/27, Jan 2027 contract]; prior $92.90 [11/11 09:50 ET vendor] | 🟠 BRENT owns the level and the verdict (L891). |
| 10Y UST | n/a | **4.85%** [FRED DGS10 11/25, read 11/29]; 4.91 [11/24]; 4.92 [11/23]; 5.04 [11/19]; 2Y **4.61** [DGS2 11/25], 4.63 [11/24]; ^TNX 4.94 vendor [11/27 half session], not a settle | 🔴 The rate that moves KRE on the 57-day test → `reports/2026-10-23_boot/REPORT.md` §4. SBCF Q3: AOCI took ~$1.63 of TBV/share. BOND owns the curve. |
| **30Y UST** | n/a | **5.24%** [FRED DGS30 11/25, read 11/29]; 5.30 [11/24]; 5.29 [11/23]; prior 5.35 [Treasury par 11/10] | 🔴 BOND owns the series and the high-water claim. |
| **Funding plumbing** | *(`REG-T-08` SOFR−IORB >+15 ×3)* | SOFR−IORB **+5bp** [11/25: SOFR 3.95 − IORB 3.90, FRED, SOFR cell posted 11/27]; +4 [11/24]; +2 [11/23]; +2 [11/20]; −2 [11/09]. No SOFR print 11/11 or 11/26 (holidays, bridged); the 11/27 rate prints Mon 11/30. Discount window primary credit **$8.886B** [Wed 11/25, H.4.1 via FRED `WLCFLPCL`, posted 11/27]; $9.055B [11/18]; $9.219B [11/04]. Standing Repo Facility $23.15B accepted Fri 11/27 after $0 to $0.10B 11/12–11/25 (NY Fed, WALTER SIG-W-20261129-009; not a REG-T-08 input) | **`REG-T-08` NOT FIRED, run 0 of 3** (>+15 on 3 consecutive daily prints; highest print since 11/09 is +5); 10bp under. Up 7bp over 11 prints into month-end; descriptive; LIQUID owns the structural read. Full cell → `archive/STATUS_rotation_2026-11-17.md` BLOCK T56, crc32 `22cc40da`. |
| **Financial stress** | *(no registered line)* | **STLFSI4 −0.070** · **NFCI −0.444** [both w/e **11/20**, FRED read 11/29]; −0.866 / −0.450 [11/13]; −0.490 / −0.455 [11/06, as revised; first read −0.492 / −0.462] | 🟡 Still the loose side of zero. STLFSI4 rose 0.80 in the week to 11/20 (VIX 35.89 and HY 376 that week); NFCI barely moved. Not systemic stress. |
| **Bank failures, 2026 (FDIC)** | *(no registered line)* | **7** [FDIC CSV re-pulled 11/29 21:19 ET, unchanged from 11/27 23:0x ET; latest **United Fidelity 11/27**, $5.9B assets, DIF cost $1.83B]; 2026 total ≈ $7.36B assets, ≈ $2.07B cost; problem banks 39 [9/30] | 🟠 Still a count, not a channel; none in my 14. Causes differ at 5 of 7; real estate at 2 (KB ML-REG-334). Re-pull the CSV for the count. Prior cell → `archive/STATUS_rotation_2026-11-17.md` BLOCK T57, crc32 `e11de07c`. |
| **Small-bank borrowings (H.8, FHLB + other)** | *(no registered line)* | **$301.1B SA [w/e 11/18]** (Fed H.8 via FRED `H8B3094NSMA`, vintage 11/27); $298.1B [11/11]; $300.8B [11/04]; $307.0B [10/28, revised from first-read $309.7B]; deposits $5,710.5B [11/18] vs $5,708.5B [10/28] | Borrowings −$5.9B (−1.9%) since 10/28 with deposits flat to up: the October rise partly reversed. Non-bank lending not re-pulled 11/29. Descriptive; no forward edge (n=5). Per-bank Q3 FFIEC screen: 6 frozen-rule flags, none routed. Full cell → `archive/STATUS_rotation_2026-11-17.md` BLOCK T58, crc32 `3cd2f861`. |

*(→ BLOCK T31, `54808dfd`)*

---

## BOTTOM LINE

*Prior dated evidence → `archive/STATUS_bottomline-catchup_rotation_2026-10-20.md` (verbatim, crc32 `ec49b491`). Current result → `reports/2026-10-20_reported-bank-earnings-catchup.md`; original judgments remain dated. Re-check at any append.*

**Standing bear ledger → `STATUS_BEAR_LEDGER.md` (COLD, not a boot read).** Prior BOTTOM LINE (9/11, incl. the 9/14 WHAT-CHANGED and watch-list) → `archive/STATUS_rotation_2026-09-24b.md`.

⚠️ **Standing caveat: every instrument this desk owns measures CREDIT or a CLOSED QUARTER.** A non-credit repricing is invisible to it.

## OPEN PROCESS ASKS — dated answers (DAEDALUS 10/8 packets; DONE-WHEN = fixed or answered here)

| Ask | Answer 10/9 | Review by |
|---|---|---|
| *(six DONE rows: Prose-Remedy #1 · F#4 minor · F#4 flags · F#4 neg-res · wiring ⑰ · PR#6 ask 3)* | → BLOCK T32, `2f23b1f6` | — |
| *(V1V3 token rename, DONE 11/17)* | → `archive/STATUS_rotation_2026-11-27.md` BLOCK T77, crc32 `d7660f9a` | — |
| L546 float-tie: `kre_float.py:102`, `si_refresh.py:45` round before compare | DEFERRED to next touch of either file (DAEDALUS: no deadline, LATENT) | next touch |
| *(WALTER -033, DONE 10/9)* | → BLOCK T33, `a100038c` | — |
