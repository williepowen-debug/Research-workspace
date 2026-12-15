# Gold research and data

Gold and GLD research, real-yield sensitivity, official buying, ETF bullion flows and positioning.

This folder is the topic entry point. [STATUS](../STATUS.md) owns current state; [THESIS](../THESIS.md) owns mechanisms and standing rules; [PREDICTIONS](../workbook/PREDICTIONS.tsv) owns forecast letters. The links below are dated artifacts, not independent live summaries.

## Knowledge base

[KB.tsv](KB.tsv) contains gold entries from the [permanent MIDAS KB](../workbook/KB.tsv). This is a generated view: original IDs, sources, dates, confidence and historical corrections are preserved. Paired-metal findings appear in each relevant metal's KB and in shared. Edit the permanent ledger and [metal tags](../KB_METALS.tsv), then refresh; do not edit this view directly. [Maintenance instructions](../README.md#knowledge-bases). Current judgments remain in STATUS.

## Research and interpretation

- [Gold COT vintage #3 — GRADE (as-of Tue 2026-08-25, released Fri 2026-08-28 15:30 ET)](../analysis/2026-08-28_cot3-grade.md)
- [MIDAS-06 — PROVISIONAL READ (Fri 2026-08-28) + Gold COT #3 pre-registration](../analysis/2026-08-28_midas-06-provisional-read-and-cot3-prep.md)
- [Row 66 — DFII10 NO-VERDICT band: DESIGN DRAFT](../analysis/2026-08-28_row66-noverdict-band-DESIGN-DRAFT.md)
- [MIDAS-06 — TERMINAL GRADE: **(a) DIVERGE PERSISTS**](../analysis/2026-08-31_midas-06-TERMINAL-GRADE.md)
- [MIDAS-08 — REGISTRATION: the M1 successor test. Did the crowded gold spec long unwind into a −6.35% week?](../analysis/2026-09-02_MIDAS-08-registration-m1-cot-successor.md)
- [MIDAS-08 — TERMINAL GRADE: **(b) INDETERMINATE.** M1 holds 4. The conditional did NOT trigger.](../analysis/2026-09-05_MIDAS-08-GRADE.md)
- [MIDAS — VECTOR 3: is GLD the wrong hedge under an oil-shock / real-yield regime?](../analysis/2026-09-11_VECTOR-3-gld-under-an-oil-shock-real-yield-regime.md)
- [MIDAS — expanded M1 conditional reference](../analysis/2026-10-12_M1-expanded-reference.md)
- [M1 successor — preferred prospective DRAFT](../analysis/2026-10-12_M1-successor-DRAFT.md)
- [GLD outlook after the rate and bullion flow review](../analysis/2026-10-20_GLD-OUTLOOK.md)
- [WQ-451 — gold decomposition letter: haven vs de-dollarisation vs liquidation (2026-10-23)](research/2026-10-23_WQ451-decomposition-letter.md) — instrument in `sources/2026-10-23_wq451/`; includes the GLD outlook invalidation lines (§5).
- [MIDAS catch-up, 2026-10-23: the 10/22 liquidation day, flip-rule status, COT](../shared/research/2026-10-23_catch-up.md) — shared with all metals.
- [Gold and silver news sweep, 2026-10-23: Russia CB selling, estimated vs reported CB buying, China deleveraging](../shared/research/2026-10-23_gold-silver-news-sweep.md) — shared with silver.

**Open gold forecasts (registered; letters live in [PREDICTIONS](../workbook/PREDICTIONS.tsv)):** MIDAS-11 (11/20) · MIDAS-12 (2027-01-20) · MIDAS-13 rebound touch $378.95 (11/20) · MIDAS-16 COT as-of 10/27 (~10/30) · MIDAS-17 rate catch-up (11/20) · WQ-451 tests DOCKET L819–L822 (11/06 → early December). Grade status is in PREDICTIONS, not here.
- [MIDAS — THE 8/19 GOLD SESSION: RATES ATTRIBUTION WRITE-UP](../reports/2026-08-23_gld-rates-attribution.md)

## Data and sources

- [sources/2026-10-12_m1-draft](../sources/2026-10-12_m1-draft) — Dated material; inspect its source dates and approval status.
- [sources/2026-10-12_m1-expanded](../sources/2026-10-12_m1-expanded) — Dated material; inspect its source dates and approval status.
- [sources/2026-10-20_GLD-review](../sources/2026-10-20_GLD-review) — Dated material; inspect its source dates and approval status.
- [sources/2026-10-23_wq451](sources/2026-10-23_wq451) — WQ-451 instrument code, panel and outputs; frozen 2026-10-23 before forward grades.
- [shared/sources/2026-10-23_catch-up](../shared/sources/2026-10-23_catch-up) — Treasury curves, GLD issuer archive, vendor bars (10/23 capture).
- [shared/sources/2026-10-23_predictions](../shared/sources/2026-10-23_predictions) — base rates for MIDAS-13..17.
- [sources/cot_gold_history_2010_2026.tsv](../sources/cot_gold_history_2010_2026.tsv) — Frozen positioning reference; preserve bytes and grading basis.
- [sources/cot_vintages_consumed.tsv](../sources/cot_vintages_consumed.tsv) — Append-only consumption record used by boot; do not move or duplicate.

## Shared studies and source bundles

- [MIDAS — BOTH REMAINING OPEN PREDICTIONS ARE KEYED TO REFERENTS THAT HAVE MOVED](../analysis/2026-08-27_registered-specs-keyed-to-moving-referents.md) — shared with copper.
- [MIDAS-01 + MIDAS-02 — RESOLVED 2026-10-01 on their FROZEN LETTERS, every basis printed](../analysis/2026-10-01_MIDAS-01-02-RESOLUTION.md) — shared with copper.
- [MIDAS — news sweep, October12,2026](../analysis/2026-10-12_MIDAS-news-sweep.md) — shared with silver, platinum, palladium, copper.
- [MIDAS — due metals review and held GLD — 2026-10-12](../analysis/2026-10-12_due-metals-review-held-GLD.md) — shared with silver, platinum, palladium, copper.
- [Precious metals news and implications as of October 20 2026](../analysis/2026-10-20_PRECIOUS-METALS-NEWS.md) — shared with silver, platinum, palladium, copper.
- [MIDAS — Domain Sweep (4-lens), 2026-07-12](../archive/reports/2026-07-12_domain-sweep.md) — shared with silver, platinum, palladium, copper.
- [2026-10-12_maintenance](../sources/2026-10-12_maintenance) — shared with silver, platinum, palladium, copper.
- [2026-10-12_news-sweep](../sources/2026-10-12_news-sweep) — shared with silver, platinum, palladium, copper.
- [2026-10-12_review](../sources/2026-10-12_review) — shared with silver, platinum, palladium, copper.
- [2026-10-20_news](../sources/2026-10-20_news) — shared with silver, platinum, palladium, copper.

## Filing new work

Put new gold-specific writeups in `gold/research/` and supporting captures/calculations in `gold/sources/YYYY-MM-DD_topic/`, relative to MIDAS. Keep reports and evidence linked. Classify evidence by prices, positioning, investment flows, physical stocks, supply, demand, and macro context when relevant; create subfolders when material exists.

Put inseparable multi-metal work in [shared](../shared/README.md), once, and link it from every relevant metal. Existing `analysis/`, `reports/` and `sources/` paths remain valid for scripts, frozen references and peer citations. Add new artifacts to [METALS_CATALOG.tsv](../METALS_CATALOG.tsv) and this index. Do not create separate copies of STATUS, forecast ledgers, source registers or shared datasets.

- [Sunday October 25 catch-up and assignment reconciliation](../shared/research/2026-10-25_sunday-catch-up.md) — dated prices, source limits, completed PRD3 correction and next owner work.

- [Recent gold performance versus history](research/2026-10-25_recent-gold-versus-history.md) — October 25 study: 2004–2026 drawdowns, recoveries, recent-return percentiles and rate/holdings context. [Charts and calculations](sources/2026-10-25_historical-comparison/).

- [Gold versus equities, Treasuries and oil](../shared/research/2026-10-25_gold-versus-equities-bonds-oil.md) — October 25 cross-asset extension; matched dates, return bases, historical cases and changing relationships.

- [Why gold is weak despite bank buying](research/2026-10-25_why-weak-despite-bank-buying.md) — participant/reporting clocks, verified buying, selling evidence and causal limits.

- [Gold during war and conflict](research/2026-10-25_gold-during-war.md) — October 25 historical study; initial response versus later returns, with separate older monthly evidence and primary research.

- [Current check for evidence of a gold bottom](research/2026-10-25_bottom-evidence-check.md) — refreshed prices, issuer holdings, positioning, rates/dollar response and equity protection; source lags and small samples retained.

- [October 25 joined session findings and early signals](research/2026-10-25_session-synthesis.md) — entry point to history, cross-assets, official buying, conflict and the current bottom check; preserves the distinction between hints and confirmation.

- [October 26 certified gold settlement review](research/2026-10-26_certified-settlement-review.md) — wrong-month comparison explained; certification still missing, scoring rules preserved.

- [November 6 WQ-451 L1 grade](research/2026-11-06_WQ451-L1-grade.md) — L819 NOT TESTED, 10/30 reclassified UNEXPLAINED-DOWN (tonnes up), outlook lines read at issuer closes.
- [November 8 WQ-451 L3-SAFE grade](research/2026-11-08_WQ451-L3-SAFE-grade.md) — L820 SUPPORTS: PBoC October +25.82 t on the PRIMARY SAFE table stamped 2026-11-07. [Capture and calculation](sources/2026-11-08_L820_SAFE/).
- [October 30 July-low break: forced selling or repricing?](research/2026-10-30_july-low-break-liquidation-test.md) — PROME C9 commission (WQ-554): rates/dollar vs tape, cross-asset liquidation tests, GLD/WGC flows, COT legacy and disaggregated, frozen WQ-451 classifier applied, distinguishing evidence. [Captures and calculations](sources/2026-10-30_july-low-break/).

- [October 26 close snapshot](../shared/research/2026-10-26_close-snapshot.md) — latest completed fund prices, provisional named futures and existing band levels; no new scoring rule.

- [Precious-metals research candidates](../shared/research/2026-10-26_precious-metals-research-gaps.md) — recycling supply and mine/refinery timing; original recommendations, now executed in the reports below.

- [October 26 recycling supply test](../shared/research/2026-10-26_recycling-supply-test.md) — source-model sensitivities and actual processor evidence; completed at Will's request.

- [October 28 catch-up](../shared/research/2026-10-28_catch-up.md) — October 27–28 prices, bands, Fed hold and news; no score change.

- [BEA/Census gold trade check](sources/2026-10-29_net-exports/) — Jan–Aug 2026 nonmonetary gold exports $86.6B / imports $15.4B; dollars, not tonnes, outside GDP (KB-237).

- [Prediction post-mortems MIDAS-01..08](../analysis/2026-10-29_MIDAS-01-08-postmortems.md) — record and design rules.

- [November 11: the 11/10 gold fall graded](research/2026-11-11_1110-gold-move-grade.md) — RATE on the frozen WQ-451 classifier (KB-267).
- [November 18: TIC sign, L2 count, MIDAS-20 and the 11/18 gold class](research/2026-11-18_L819-L821-MIDAS20-close-grade.md) — L821 SUPPORTS on sign; 11/18 UNEXPLAINED-DOWN, no driver (KB-283, KB-284).
- [November 29: M1 graded on the WQ-763 B vendor pair](research/2026-11-29_WQ763-M1-grade.md) — M1 4 → 2, composite 11/20; drafts ruled WQ-768 B, 769 A, 770 A, 771 A; bundle [sources/2026-11-29_WQ763_M1_grade/](sources/2026-11-29_WQ763_M1_grade/) (KB-300, KB-302, KB-306).
- [November 27: D:L1113 backstop on the issuer row](research/2026-11-27_D-L1113-backstop-grade.md) — MIDAS-11 HIT, MIDAS-17 MISS; 11/19–11/20 LIQUIDATION; three-month trust line crossed 11/20, lean neutral (KB-292..295).
- [November 23: gold through the 11/19–11/20 equity break](research/2026-11-23_1120-close-grade.md) — MIDAS-13 HIT; MIDAS-11/17 pending the issuer row (archive refuses automation); L2 falsifier unreachable; 11/20 LIQUIDATION-candidate (KB-285..290).
- [November 14: the 11/11–11/13 gold fall graded](research/2026-11-14_1111-1113-gold-move-grade.md) — 11/12 UNEXPLAINED-DOWN, not liquidation; real 10Y 9 bp from the 3.00% line (KB-278).

- [December 11: weekly gold rail 11/20 → 12/11, MET, M1 held at 2](research/2026-12-11_rail-1120-1211-grade.md) (KB-323).
- [December 15: daily classes 11/27 → 12/14, fund tonnes, PBoC November](../shared/sources/2026-12-15_close_1215/) (KB-342, KB-343).
- Source bundles not linked above: [`2026-10-25_bottom-check`](sources/2026-10-25_bottom-check/), [`2026-10-25_war-history`](sources/2026-10-25_war-history/), [`2026-11-11_1110_grade`](sources/2026-11-11_1110_grade/), [`2026-11-14_1111-1113_grade`](sources/2026-11-14_1111-1113_grade/), [`2026-11-18_L821_TIC`](sources/2026-11-18_L821_TIC/), [`2026-11-18_close_grade`](sources/2026-11-18_close_grade/), [`2026-11-23_1120_grade`](sources/2026-11-23_1120_grade/), [`2026-11-27_backstop`](sources/2026-11-27_backstop/), [`2026-11-29_settlement-source-probe`](sources/2026-11-29_settlement-source-probe/), [`2026-12-04_WGC_October_CB`](sources/2026-12-04_WGC_October_CB/), [`2026-12-04_treasury_real`](sources/2026-12-04_treasury_real/).
