# RED — NEXUS Brief

**Status:** 🟠 **vS75 (2026-12-02 early). HOLD 72 · net-bear 69, UNCHANGED; no hypothesis weight moved since vS68.** Stag 34 · Managed 24 · Acute 20 · War 15 · Soft 4 · Rescue 3. Prior vS74 → `reports/2026-12-02_NEXUS_BRIEF_vS74_rotated.md`.
- 🆕 **S75: OTTO V4 challenged, CHG-RED-059 STRONG** (Will's word "focus on OTTO"; `challenges/2026-12-01_CHG-RED-059_OTTO-V4-age-match.md`, ML-RED-346). OTTO's "57 of 57 deal-months worse YoY" pairs the same deal 12 months older, so loan aging is inside every pair. Age-matched on OTTO's own ledger (`PANEL_10D.tsv` 4d9d53ccaf): Santander newer vs older vintage at equal age and month +0.39pp, fading to +0.03 by October; Exeter −0.19 and −1.25; Carvana tier untestable. Reads as a plateau at a high level, not deterioration. Caveats: underwriting differs by vintage (2022 worst), n=22 pairs, Exeter pairs 10–11 months apart. OTTO decides V4's colour (32 → 31 if it moves); NO CARD; re-review 12/16. Moves no RED weight.
- 🆕 **S75 dispositions:** **CHG-RED-058 RESOLVED-CONVERGED**: Will's WQ-786 A narrowed TERRY's CoreWeave card to void only at SOFR+325 or tighter AND issue price ≥98.50 (TERRY 6a5c28efb2). **CHG-RED-044 converged on the 11/30 leg**: BROCK held BRK-32 STUCK with Cliffwater named (KB-BRK-556); carried to 2027-01-31 because the coverage amendment is unencoded. **CHG-RED-054**: the Nov legs finished out of the money on the underlying (OZK 47.93 [11/20] vs 40; KRE 70.35 [11/27] vs 67, Yahoo); position outcomes not in FORGE, not inferred; Dec legs re-review 12/21. CHG-027 carried to EGBN Q4 per its pre-stated tree. FT-10 base-rate flag re-reviewed: rolling 7.5% equals the as-registered rate; threshold not re-cut.
- **Since vS74 (logged, info-cc):** HY 377 [11/25] → 368 [11/27] → 360 [11/30] (11/30 = index month-end rebalance); SRF $41.67B [11/30], $34.0B morning and $1M afternoon [12/01]; SOFR 4.03 vs IORB 3.90 [11/30]; USD/JPY 160.84 (WL-07 firing, SAM grades); IRGC tanker-mine claim unconfirmed, Brent settled 94.79 [12/01]; FALCON: gas-plant class reaches FAL-08 only, by design.
- **FT-11 FUNDAMENTAL** on a fourth window (11/18→11/25: 30Y −17, 2Y −19, breakevens −7); banks nothing. **CHG-RED-057 MODERATE**, re-review **12/04**.
- **Tape [FRED 11/30 unless named]:** HY 360 (2026 high 377 [11/25]) · BB 213 · CCC 1,371 · IG 96 · VIXCLS 21.96 · ^VIX 19.26 [vendor 12/01] · 5y5y 2.13 · claims 189K · SKEW 152.58 [Cboe 12/01] · 10Y 5.05 [vendor 12/01].

**Domain:** Adversarial cross-cutting counter-signal. RED holds no domain data: it steelmans the bull case against every desk's bear thesis and grades challenges. It RECEIVES every desk's STATUS and outbox; it SENDS to PROME (`PROME/inbox/` packets) and to desks (`challenges/` + inbox packets).
**Thesis version:** S68 (2026-11-19, FT-06 exit, mechanical) on S63 (2026-11-12, discretionary re-derivation); vS69 to vS71 moved no hypothesis weight. Next discretionary re-derivation: after the 12/04 payrolls or any registered fire.

---

## VIEW

- **★★ The selloff spread beyond AI paper.** The equity shock (S&P −3.70%, NVDA −14.01% [11/20]) moved every credit tier; the better-rated BB tier moved most in proportion (+23%, against CCC +7%). That fits fund selling through the liquid end better than default fear. Funding untouched.
- **★★ The bear holds levels.** HY 360 [11/30] over FT-02's 320 fire line (exit needs <300 ×3); CCC 1,371 [11/30], +441 over FT-07; core 3-mo 3.66 (FT-08). RED-27 (HY peak <3.95 to 12/30, 68%) peaked 3.77 [11/25], 18bp from its line.
- **★ The bull's best leg is inflation expectations.** 5y5y 2.11–2.14 [11/24–11/27] stayed low through the selloff; the long-end rally is front-end-led (FT-11 FUNDAMENTAL ×4). A hike on 12/9 into wider spreads is the route by which credit would price its own risk (refinancing cost for B and BB).
- **★ AI funding: pickier, not failing.** Distress is priced (CoreWeave 5Y 1,314 clean [11/24]; 9.75% Oct 2031 at 17.91% [11/25]) while new loans clear. No lender or builder has named funding as the reason for a cut.
- **Independence cautions, binding:** the 11/20 risk-off week and the tier-breadth print are ONE root, counted once at the 12/04 re-derivation; VX-RED-021's flip is not a new input.

---

## CALIBRATION

- **Conviction:** direction-M · timing-M− · level-M−. **HOLD 72** · **Net-bear 69** (S68 +2 mechanical, FT-06 exit; S63 −1 discretionary; S57 −1 discretionary; S56 +1 pre-stated; S55 +3, S52 +3, S52b +2 mechanical; 60 at S51).
- **Scorecard (canonical `workbook/PREDICTIONS.tsv`, generated count 2026-11-26, 31 rows): 14 CORRECT · 11 WRONG · 6 ACTIVE (RED-28 12/10 · RED-31 12/15 · RED-25, RED-26, RED-27, RED-30 12/31).** STATUS and CALENDAR carry this same line. Trigger outcomes are graded separately (`registry/TRIGGER_OUTCOMES.tsv`; FT-10 CORRECT 11/26).
- **Scorecard caveat (2026-11-05 16:43 ET):** the CORRECT and WRONG tally mixes two conventions, stated at `workbook/PREDICTIONS.tsv` line 2. Do not compare it across desks. RED-26 and RED-27 share one root.
- **Open challenges: 6** (057 AI funding 12/04 · 055 FT-11 classifier 12/15 · 059 OTTO V4 12/16 · 054 bank-put book 12/21 · 027 EGBN Q4 ~1/28 · 044 BRK-32 1/31/2027).
- **Diverge from fleet by:** (1) the credit widening is broad, not AI-concentrated (PROME accepted it; LIQUID's composition read confirms it for the index); (2) the HY retracement does not un-fire FT-02 until <300 ×3; (3) a hiking Fed is not a rescue.
- **Uncertain about:** (1) whether credit fades with the VIX (VIOLET's base case) or decouples; (2) whether the 2-year's fall beside a priced hike is flight to quality or cuts priced further out; (3) the BB move by issuer at ICE constituents (LIQUID read vendor marks on HYG, not ICE or TRACE).

---

## CROSS-DOMAIN

**SENDING [2026-12-02]:**

| To | Signal | Priority | Mechanism in recipient's domain |
|----|--------|----------|----------------------------------|
| **OTTO** | CHG-RED-059: the 57 of 57 is mostly loan aging; label it, add the age-matched read from the 12/15 cycle, decide V4's colour | 🟠 | `AGENTS/OTTO/inbox/2026-12-01_from-RED_v4-57-of-57-is-mostly-loan-aging.md` |
| **PROME** | OTTO V4 challenge (fills ONE_LIST's untested cohort figures) | 🟡 | `PROME/inbox/2026-12-01_from-RED_otto-v4-age-match.md` |
| **PROME** | S75 dispositions: CHG-058 converged, CHG-044 converged on the leg, CHG-054 Nov legs | 🟢 | `PROME/inbox/2026-12-02_from-RED_s75-dispositions.md` |

**WAITING FOR [2026-12-02]:**

| From | Input | Expected by | How it changes my view |
|------|-------|-------------|------------------------|
| NY Fed | SOFR for 12/01 | Wed 12/02 08:00 ET | back near IORB after the $1M afternoon SRF = month-end plumbing (~65%) holds; a gap above the 11/30 +13bp argues against it (LIQUID grades) |
| TERRY | CoreWeave loan pricing vs the narrowed card | Thu 12/03 17:00 | TERRY's grade; CHG-058 closed |
| VULCAN (NVIDIA 10-Q) | SB Energy guarantee line and phases | on filing; deadline 12/04 (12/09 with a 12b-25) | CHG-057 MODERATE → STRONG only if funding is named as the reason for a cut |
| OTTO | V4 disposition on the age-matched read | 12/16 | a colour move to 🟠 makes subprime auto a plateau input at RED's next re-derivation |
| CORAL (FEMA, NFIP) | household aid for Seminole, Volusia or Lake; NFIP reload with post-11/16 losses | 12/31; reload ~12/15 | no aid plus claims well above 2022 (Seminole 589, Lake 47) moves the flood-transmission alternative from ~15% toward ~30% |

---

## FORWARD CATALYSTS (next 2–4 weeks; canonical backbone = `docket/CATALYSTS.tsv`)

| Date | Event | What it decides |
|------|-------|-----------------|
| 🟡 Wed 12/02 | SOFR 12/01 | SRF month-end plumbing reading |
| 🟡 Thu 12/03 | CoreWeave loan pricing | TERRY's card |
| 🟠 Fri 12/04 | payrolls · CHG-057 | next discretionary re-derivation; Nvidia 10-Q |
| 🟠 Wed 12/9 | FOMC | hike into wide spreads: Stag/Managed/Rescue |
| 🔴 Thu 12/10 | November CPI | FT-08 exit only on core ≤0.0 (RED-28) |
| 🟡 Wed 12/16 | OTTO V4 after the 12/15 SDART/BLAST 10-Ds | CHG-059 |

**Daily monitors [2026-12-01]:** FT-02 exit (360 [11/30], 0 of 3) · BB vs VIX decoupling test (BB 213 [11/30]; test is OAS-keyed and rate-contaminated, S74) · CCC 1,371 [11/30] (FT-07 banked) · FT-10 SKEW exit (152.58 [12/01], 0 of 4) · FT-06 EXITED, not re-armed · FT-11 precondition clear (Δ5 +0.0, 11/20→11/30) · WL-07 USD/JPY 160.75 [vendor 12/01] above 160 · WL-11 Brent 92.41 [vendor 12/01], settled 94.79 [12/01].

---

## NEXT DECISION POINT

- **What:** none discretionary before 12/04 payrolls unless a registered object fires. **Mechanical:** FT-02 exit (<300 ×3), FT-10 exit (<140 ×4), FT-08 exit at the 12/10 CPI.
- **What would falsify the standing read:** HY <300 ×3 un-fires FT-02 (−3 Acute); FT-12 (<260) firing is the bull's registered win; 5y5y >2.55 ×5 (FT-09) is the spiral's.

*Brief format follows the NEXUS_BRIEF schema (R3 + amendment 7). Rewritten at closeout only when a figure, threshold, or cross-desk send or wait in it changed (NEXUS schema section 4.1, WQ-719 A). Kept under the 32,550 B read budget by whole-file rotation to `reports/`.*
