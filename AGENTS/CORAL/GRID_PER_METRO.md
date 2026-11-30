# CORAL — Per-Metro Convergence Grid

> 🧊 **FROZEN 2026-11-29 — not maintained; STATUS is canonical, do not cite rows as current.** Grid as of 2026-07-17 with 7/21 annotations; the promised post-Q2 rebuild was never run (reader sweep 11/29, PROME G6 row 7). Current per-metro reads live in `STATUS.md` and `STATUS_DETAIL.md`.

**Built:** 2026-07-17 (CORAL) — the multi-session open build item, seeded by the ATTOM H1-2026 foreclosure print (Jacksonville named = a grid-cell datum, not just a state read).
**Purpose:** CORAL's edge is the geography-convergence read — no other agent sees ALL of Florida's channels stacking on the SAME metros. This grid is where per-metro channel-stacking is scored. Rows = FL metros; columns = the stress channels; a metro "lights up" when multiple channels stack on it.
**Owner doc:** live per-metro state. STATUS carries the summary read; this carries the grid. Reconcile shared metrics (foreclosure, migration, inventory) to ONE figure with HOMER (housing mechanics) / MARCO (migration/tourism).

**Legend:** ● = channel firing / stressed · ◐ = partial / watch · ○ = benign / not implicated · — = data gap

---

## The grid (as of 2026-07-17; 7/21 annotations below — full rebuild due after the Q2 bank prints)

> **7/21 partial-refresh annotations (audit fix):** (a) Labor column header basis is now **FL UR 4.7% SA (June, first decline since 2024)** — cells unchanged (all ◐, still valid). (b) MSI cells below are **BUILDER-specific** (DRH/Toll/Pulte/Century, late-Jun vintage); the fresher **metro-level** Parcl 7/8 basis reads Tampa 6.9 / Punta Gorda 6.9 / North Port 6.45 / Cape Coral 6.12 / Lakeland 6.09 — the ARMED tripwire runs on the metro basis (KB ML-CORAL-034); grid cells keep the builder basis until rebuild. (c) June condo/SF statewide refresh (condo +1.7%/8.1mo, SF $432K +4.9%) does not change any cell scoring.

| Metro | Region | FC rate H1'26 (ATTOM) | Neg-equity | SF price correction | Builder fire-sale/MSI | Condo stress | Migration / snowbird loss | Labor (FL UR 4.7% Jun) | Insurance / assessment burden | **Channels lit** |
|---|---|---|---|---|---|---|---|---|---|:---:|
| **Punta Gorda** | SW Gulf | ● **0.50% — #1 in NATION** | ● (overlap, ML-021) | ● SW-FL correction | ◐ | ◐ | ● snowbird | ◐ | ● coastal cat | **6-7 ●** |
| **Cape Coral–Ft Myers** | SW Gulf | ● **0.35%** (Q2 1 in 512) | ● **#1 US, 11.1%; '24-vintage 35.4%** | ● **−10% "worst in US", rolling neg YoY** | ● Ft Myers 30%+ cut | ◐ | ● **worst Canadian-snowbird loss** | ◐ | ● coastal cat | **7 ●** |
| **Lakeland–Winter Haven** | Central/Polk | ● **0.48% — #2 in NATION** (Q2 1 in 421 = #1 large-metro) | ● **10.8% (2nd major >10%)** | ◐ | ● **Century MSI 7.1** | ○ | ◐ | ◐ | ◐ | **4-5 ●** |
| **North Port–Sarasota** | SW Gulf | ◐ (SW-FL, not top-5) | ◐ | ● −3 to −9% | ● DRH MSI 5.3 | ◐ | ● snowbird | ◐ | ● coastal cat | **4 ●** |
| **Tampa–St Pete** | Gulf metro | ◐ **dropped from H1 top-5** (was May) | ○ | ◐ SF +2.5% (mild); C-S −3.9%, 13 declines | ● 30%+ submarkets; DRH 7.0 | ◐ MF vacancy 10.3% | ◐ | ◐ | ◐ | **3 ●** |
| **Jacksonville** | NE/Duval | ● **0.31% — NEW ENTRANT** (Q2 1 in 635) | ○ | ○ | ◐ | ◐ MF concessions rising (oversupply) | ○ (not migration-central) | ◐ | ◐ | **1-2 ●** |
| **Ocala** | Central/Marion | ● **0.31% — NEW ENTRANT** | — | — | — | — | — | — | — | **1 ● (DATA GAP)** |
| **Orlando** | Central | ◐ **dropped from H1 top-5** (was May) | ○ | ● −5% below peak | ◐ | ◐ | ○ **tourism STRONG** (TDT record, Epic Universe) | ◐ | ◐ | **1-2 ●** |
| **Miami-Dade** | SE | ○ (NOT in FC top-5 — condo, not SF-FC) | ○ | ◐ −0.4% | ○ | ● **condo epicenter: 12.9mo, −10% median, master-policy +10.4%** | ● metro net-negative (BofA) | ◐ | ● **condo-assoc / SB-4-D** | **2-3 ● (condo-channel)** |
| **Broward** | SE | ○ | ○ | ◐ | ○ | ● 11.0mo, −8% median, DOM +22 | ◐ | ◐ | ● condo-assoc | **2 ● (condo-channel)** |

*Cells sourced from STATUS.md dashboard + KB.tsv (ML-CORAL-008/019/021, 029) + ATTOM H1-2026 (`sources/ATTOM_H1_2026_foreclosure.md`). Foreclosure column is the ONE figure reconciled with HOMER.*

---

## Convergence read (what the H1 print changes)

**1. Core epicenter = UNCHANGED but HARDENED.** The SW/Central Gulf Coast (Punta Gorda, Cape Coral, Lakeland) is where foreclosure + negative-equity + SF-correction + fire-sale + snowbird/migration loss ALL stack — the maximum-convergence cells. The H1 print **hardens** this: FL now holds the nation's **#1 (Punta Gorda 0.50%) and #2 (Lakeland 0.48%)** metros by foreclosure rate, and Cape Coral carries the #1 US negative-equity share. This is not new geography — it is the same metros getting a harder foreclosure confirmation.

**2. Foreclosure channel BROADENED (geography), but multi-channel convergence did NOT.** Jacksonville + Ocala are **new foreclosure entrants** (not in the May top-5). But they light **1–2 channels only** — Jacksonville has MF oversupply and a decent fiscal/labor base (not migration-central); Ocala is a near-total data gap. So the foreclosure channel spread NE/Central, but no NEW metro has begun stacking channels. Watch NE-FL for channel-stacking; do not yet treat Jax/Ocala as convergence metros.

**3. Tampa + Orlando ROTATED OUT of the FC top-5** (were named in May, absent H1). Both were never the multi-channel leaders (Tampa MF-driven; Orlando tourism-strong). Read as within-noise metro rotation, NOT a de-escalation of the core.

**4. Driver signature — the load-bearing nuance.** The metros lighting up on foreclosure (SW/Central Gulf Coast SF metros) are **negative-equity / carrying-cost driven** (2024-vintage underwater + insurance/assessment cost-stack), NOT the Miami-Dade/Broward condo-tower metros that CORAL's *condo-recap* thesis mechanism runs through. The foreclosure epicenter and the condo-assessment epicenter are **different geographies**. This matters for the bank-transmission read (below): the H1 print does NOT show foreclosure broadening INTO SE-FL condo collateral — the specific bridge condition the thesis pre-registered.

**Grid verdict: 🟠 holds. Epicenter hardened, foreclosure channel broadened NE, no new multi-channel metro. Convergence read does NOT upgrade.**

---

## Data gaps (next-session fill)

- **Ocala** — new FC entrant, near-total gap on every other channel. Pull neg-equity / SF / MF / labor for Marion County.
- **Jacksonville** — confirm whether the FC rise ties to its MF oversupply, its labor base, or insurance — determines whether it's a channel-stacking risk or a one-channel outlier.
- **Punta Gorda** — thin on neg-equity/condo specifics; carried on SW-FL regional overlap, not metro-discrete pulls.
