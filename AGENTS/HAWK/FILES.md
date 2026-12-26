# HAWK file inventory

Moved from `CLAUDE.md` on 2026-09-08 to keep boot instructions within the whole-read byte budget. Reference-only: read before changing file lifecycle, running a legacy script, adding files, or conducting an inventory/banner sweep. Boot and closeout rules remain in `CLAUDE.md`.

| File | Purpose |
|------|---------|
| `STATUS.md` | **Live, HOT half.** Cross-war reconciliation dashboard + dormant book. (boot 1 / closeout 10) **Read-cap budget 32,550 B — measure with `PROME/tools/measure.py` at every closeout, never by eye.** ⚠️ The ≤120-line target is retained as intent but **the LINE COUNT IS THE WRONG DIMENSION** — this file is long single-line paragraphs, so cutting four whole sections moved the line count ~12. **Bytes bind; lines advise.** |
| `STATUS_COLD.md` | 🧊 **Archived STATUS detail, created 2026-09-02** by the read-cap hot/cold split. Holds the 2026-08-22 §2 / §5b / §7 / §8 blocks **VERBATIM** (crc32-verified at the split). **NOT boot-read** — opened on demand behind a pointer. Pointers run both ways. Never cite as current; where a live successor exists it wins. |
| `SCRATCH.md` | **Live.** Canonical session handoff. Read at boot (2), rewritten at closeout (14). Template: `templates/SCRATCH.template.md`. |
| `MEMORY.md` | **Live** (HAWK's own). Durable cross-session learnings only — NOT the per-session handoff. |
| `NEXUS_BRIEF.md` | **Live.** Cross-war synthesis brief — the external twin of SCRATCH; NEXUS reads it at boot. Refreshed every session (closeout 15). |
| `SOURCES.md` | **Live**, split 2026-07-12 — generic sections + China/Taiwan + Venezuela/LatAm regional; Iran/ME → FALCON, Russia/Ukraine → OSPREY. |
| `LESSONS.md` | **Live.** Items 1-2 primary-inherited by FALCON, item 4 by OSPREY (copies made 7/12); HAWK retains full history; item 3 (dormant re-sweep) is HAWK's own operating lesson. |
| `board_log.tsv` | **Live**, continues (not reset) — pre-7/12 entries span both theaters; a split-marker comment line separates them from HAWK's own post-split entries. Siblings started fresh logs. |
| `workbook/KB.tsv` | **Live**, 13-column factual claims. Rows ≤223 = pre-split both-theater history (frozen, incl. dup IDs 131/132); rows 224+ = synthesis/dormant only. |
| `workbook/KURA.md` + `KURA_MEMORY.md`, `KURA_QUEUE.tsv`, `KURA_QUEUE_ARCHIVE.tsv`, `kura_runs/` | **Live.** KURA, workbook librarian: proposes corrections to `KB.tsv`, never edits it. Desk sheet · state · open asks · closed asks · reports. |
| `workbook/SCHEMA.tsv` | **Live.** Data dictionary — defines every KB column. Read before writing to KB.tsv. |
| `workbook/VX.tsv` | **Live**, HAWK's **12** dormant vectors *(12 since 2026-12-22, CUBA-01; count corrected 2026-08-15 from "8"; again 2026-09-18 from "10" on the EURMIL-01 registration)*: European military posture/rearmament (EURMIL-01, registered 2026-09-18 — RU↔NATO dyad, bands score the escalation ladder NOT spending), Venezuela, Taiwan LNG/TSMC + Taiwan military/chokepoint (split 7/28 into TWN-01/TWNMIL-01), Trade×2, Sulphur→Copper (RULED to DELIVERED-basis RED 8/15), Gulf FinInfra, Iraq oil-production [deferred-to-BRENT], Ceasefire-01 historical anchor, Codification-01 (registered 8/10, cross-theater axis). 10 theater rows moved to OSPREY(3)/FALCON(7), IDs unrenamed at their new homes — full 18-row pre-split file in git history. |
| `workbook/FLOW.tsv` | **Live**, 8 rows: FLOW-19 (canonical synthesis) + FLOW-20 (buffer-stack successor) + 5 legacy/dormant endpoint rows (10/13/15/16/18). 14 rows moved to FALCON(11)/OSPREY(3). |
| `thesis/PREDICTIONS.tsv` | **Live.** ⛔ **96616 B — OVER the harness read cap; NEVER read whole** (boot step 6 reads two scoped slices; a whole read truncates silently). HAW-01..17 = frozen pre-split historical record (HAW-16→FAL-01, HAW-17→OSP-01 rehomed 2026-07-12, marked REHOMED here). HAW-18+ = synthesis/dormant-book predictions only. Scan at boot (step 6). |
| `thesis/PREDICTIONS_ARCHIVE.md` | Reference-only post-mortems for closed HAW-xx predictions, keyed `#hawk-NN`. Backfilled complete (HAW-01..15, minus VOIDED HAW-07 which carries no separate archive section) at the 2026-07-12 split. |
| `thesis/THESIS.md`, `TIMELINE.md`, `CHANGELOG.md` | 🧊 **Frozen historical** — 100% pre-split Iran/US content; FALCON inherited a working copy (`AGENTS/FALCON/thesis/`) and owns the forward version. THESIS.md already carries its own SUPERSEDED banner (pre-existing, Apr 20). |
| `domain/energy-strikes/STRIKES.tsv`, `SUMMARY.md` | 🧊 **FROZEN 2026-07-12** — successors: `AGENTS/OSPREY/domain/energy-strikes/` (RU-UA, 32 rows) + `AGENTS/FALCON/domain/energy-strikes/` (GULF-IRAN, 4 rows). |
| `domain/energy-strikes/CROSS_WAR_SUMMARY.md` | **New, live-thin.** Derived (regenerated, not maintained) cross-theater aggregate table — one row per theater pointing at the siblings' own ledgers + the one genuine cross-war timing observation. Refreshed at closeout (step 13). |
| `domain/war-risk/CROSS_THEATER_WAR_RISK.md` | **New 2026-07-25, live-thin, STANDING (Will-approved).** The only fleet surface comparing war-risk pricing *across* theaters — neither sibling can see this from inside its own lane. Derived: legs cite FALCON (Gulf/Hormuz/Red Sea/Bab) and OSPREY (Black Sea); HAWK owns the cross-leg comparison + stale-carry catches. Refreshed at closeout (step 13a); staleness bar 10d/leg. |
| `domain/europe-rearm/README.md` | **New 2026-09-18, Will-directed. Folder contract — read before touching anything in this tree.** Defines the OSPREY boundary by **belligerent dyad** (RU↔UA = OSPREY; RU↔NATO/EU = HAWK) per KB-HAWK-238, the operative *"object is OSPREY's, reaction is HAWK's"* rule, the native-vs-derived split, the no-double-count rule for this dyad pair, and the **AGREED September 18** HANS fiscal/posture split. |
| `domain/europe-rearm/LADDER.md` | **New 2026-09-18, live-thin, NATIVE.** Escalation-ladder state — 6 rungs (ROE/mandate · kinetic engagement · Article 4 · Article 5 · German mobilisation law · EU counter-hybrid instrument), each with state, date and what moves it. The surface a `VX-HAWK-EURMIL-01` registration would score against. ⛔ **Spending levels are deliberately NOT rungs** (HANS's leg; money in the bands repeats the TWN-01 defect). Two-clock header; staleness bar 14d/rung. ⚠️ Rung 3's no-2026-Article-4 finding is **NOT primary-closed** through the October 25 review; current legal negatives remain unmeasured. |
| `domain/europe-rearm/INCURSIONS.tsv` | **New 2026-09-18, live, NATIVE.** 20 rows, 15 cols. NATO-**response** ledger keyed to NATO's decision, not Russia's launch. `Provenance`/`Provenance_Owner` columns encode the boundary in the schema — provenance is OSPREY's cell and must not be upgraded from a HAWK session. Rung column separates violation / engagement / incident / mandate / provenance so the engagement count cannot silently absorb the others. Bounded opening sweep — **pre-April-2026, Nordic/Danish/Norwegian and Black Sea maritime events UNSWEPT; absence of a row is not evidence of no event.** |
| `CALENDAR.md`, `TRADE.md` | 🧊 Already frozen (2026-07-09, 2026-07-01 respectively) — pre-split dead surfaces, unaffected by the split. |
| `archive/REMARK_20260628.md` (moved 2026-10-29, retirement rule: >60 days, not boot-read, no live-doc reference) | 🧊 Already SUPERSEDED (2026-07-08) — pre-split historical, Iran-theater content; FALCON should get a pointer if it wants continuity. |
| `archive/OPEN_THREADS_2026-07-09.md` (moved 2026-10-29, retirement rule) | 🧊 **SUPERSEDED 2026-07-12 (split)** — live residue migrated: Iran items → FALCON SCRATCH, Russia → OSPREY SCRATCH, Taiwan/Venezuela re-sweep → HAWK STATUS dormant book. |
| `DECK_EVIDENCE.md`, pre-split `audits/*.md`, `research/*.md` (except below), pre-split `domain/sources/*`, `memory/2026-02-18.md` | 🧊 Frozen historical (pre-split) — Iran/Gulf or Russia/Ukraine deep-dive content. Later audits/source captures are dated evidence under the class rules below. FALCON/OSPREY get pointers where load-bearing, not copies. |
| `research/RUSSIA_OIL_INFRA_STRIKES_MAY-JUN2026.md` | 🧊 Frozen here — OSPREY inherited a working copy (`AGENTS/OSPREY/research/`) and owns the forward version. |
| `scripts/` except `derived_freshness.py` | **Legacy frozen suite — READ `boot.py`'s DOCSTRING (lines 1-16) BEFORE RUNNING ANYTHING HERE.** `boot.py` (FROZEN 2026-07-09; its `BOOT_SEQUENCE` literal is **not reachable** — nothing invokes this wrapper, and HAWK's live boot checks call root `ledger_staleness.py` and `corrections_boot_check.py`, not this wrapper) + `war_monitor.py`/`thresholds.py`/`oil_infrastructure.py`/`sanctions_tracker.py`/`catalyst_countdown.py` + `PLAN.md`, all Iran-scenario-coded and stale (do not re-wire without a live-data audit — PAT-034). ⚠️ **Legacy constants are not live data.** `war_monitor.py` received a September 2 fail-loud source-accounting repair; it is still not a live HAWK monitor. From October 25, boot.py, thresholds.py, sanctions_tracker.py, oil_infrastructure.py and catalyst_countdown.py refuse direct execution with rc 2 before legacy scans/save. war_monitor.py --save also refuses before source access; its source-accounting code remains unwired. **Their mtimes are the freeze commit, not evidence of liveness** (FALCON read 2026-07-09 as "so live" 7/27 and built a decision doc on it). 🔴 **`sanctions_tracker.py`'s LANE — global war-risk / shadow-fleet ENFORCEMENT synthesis — is genuinely HAWK's per DOMAIN SCOPE and is currently unbuilt on a dead instrument (hardcoded `BASELINE_METRICS` rendered as live readings). Highest-value HAWK build candidate; FALCON has said it would consume it.** `baghdad_watch.py` + `baghdad_watch_state.json` moved to `AGENTS/FALCON/scripts/` 2026-07-12 (Iran/Iraq discriminator, FALCON-owned going forward). |
| `inbox/` | Inbound signals from other agents. Process when spawned for it. |
| `outbox/` | Outbound signals for other agents. One file per signal. 🔴 acute only — PROME scans at boot. |
| `proposals/` | **New 2026-08-10, live.** Ranked improvement/audit slates written for Will to pick from. **Proposals only — nothing in here is executed or authoritative.** Dated per slate. |
| `workbook/EXIT_PROTOCOL.md` | 🧊 **FROZEN 2026-08-10** (content last touched 2026-03-20, 143d). ⚠️ **PRESCRIPTIVE — the most dangerous dead surface in this tree**: live imperative voice, a numbered "ALL required" exit protocol, for a book **HAWK does not hold**. Contents split three ways — falsification → `thesis/PREDICTIONS.tsv`; price/normalization → **BRENT**; theater exit criteria → **FALCON**/**OSPREY**. Its banner also records the OSPREY `EXIT RULES §3` common-ancestor comparison (price-threshold-without-attribution, mirror image). |
| `workbook/POLITICAL_SUSTAINABILITY_MODEL.md` | 🧊 **FROZEN 2026-08-10** (2026-03-20, 143d). Kent-resignation war-legitimacy model. **NOTHING supersedes it** — US domestic political sustainability is outside HAWK's DOMAIN SCOPE and was not reassigned at the split, so there is no live home to redirect to. Historical snapshot only. |
| `workbook/BOOT_LOG.md` | 🧊 **FROZEN 2026-08-10** (single entry 2026-04-20, 112d). Records a boot run in which all five legacy scripts FAILED — a wiring that no longer exists. Live boot = `CLAUDE.md` § SPAWN PROTOCOL steps 0-8. |
| `workbook/FOUR_STRUCTURAL_BREAKS_MAR18.md` | 🧊 Frozen historical (2026-03-20). Carries its own dated marker. Referenced by `VX-HAWK-TWN-01`'s Notes for the Break-2 provenance; keep for that chain, do not cite as current. |
| `workbook/PRICE_BREACHES.tsv` | 🧊 **FROZEN 2026-07-09** (data 2026-04-20). Oil-price tracking is **BRENT's** since the 2026-03-06 handoff. Pointer repaired 2026-08-10 — it had redirected to a `STATUS.md` "convergence matrix" that no longer exists. |
| `workbook/STATUS_archive_*.md` | 🧊 Archived STATUS snapshots (2026-03-26, 2026-05-22). Dated records of what this desk said then. Never cite as current. |
| `OUTBOX.md` | 🧊 **FROZEN 2026-07-09** — dead stub predating the real `outbox/` directory; describes a HERMES sweep that has not run since March. **Do not write signals to this file** — use `outbox/` per the Outbox Protocol above. |

> ### ⚠️ COVERAGE RULE — read this before assuming a file is untracked
>
> **Every file in `AGENTS/HAWK/` is either named individually above or covered by one of these class rules.** Nothing in this tree is intentionally unlisted.
> - **`audits/*`** — dated audit evidence, scope inventories and validation receipts; historical evidence unless explicitly referenced by a current obligation. Covers May through September artifacts, not only May22.
> - **`domain/sources/*`** — dated source archives, saved evidence, offline verifiers and archived STATUS/aggregate copies. Same row. **These are SNAPSHOTS, not rotting live surfaces** — the distinction is deliberate and they are not banner candidates.
> - **`research/*.md`** — historical research artifacts; the two prescriptive ones (`DEADLINE_SCENARIO_TREE_APR21.md`, `POST_DEADLINE_PLAYBOOK.md`) were **bannered 2026-08-10**; `RUSSIA_OIL_INFRA_STRIKES_MAY-JUN2026.md` has its own row.
> - **`inbox/processed/`, `inbox/WALTER/processed/`, `outbox/delivered/`** — processed mail archives. Dispositions live in `board_log.tsv`, which is the queryable record; the files are kept for provenance.
> - **`templates/`, `design/`, `memory/`** — one-purpose files named in the protocol sections above.
>
> **🔴 MAINTENANCE RULE, and the reason it exists: this table must be reconciled against an actual directory listing whenever files are added, and at any banner sweep.** *Root cause found 2026-08-10: the 2026-07-01→07-09 FROZEN-banner sweep was keyed to THIS TABLE, so it was structurally blind to anything the table did not name — and it missed **five dead surfaces**, one of them a prescriptive exit protocol. The precise hole was that `audits/`, `research/` and `domain/sources/` had **glob** coverage while **`workbook/` was listed file-by-file**, so six workbook files fell through the gap.* **A scan keyed on naming reads local form as absence** (`[[finding_scan_keyed_on_naming_reads_local_form_as_absence]]`). ⇒ **When adding a file to `workbook/`, add a row here in the same commit, or extend a class rule to cover it.**


**2026-09-08 FILES additions (actual tree enumerated):** `workbook/CATALYSTS.tsv` = existing dated observation obligations; `registry/corrections_receipts.tsv` = owner R1 receipts. Dated `audits/`, `thesis/`, `outbox/` and `domain/sources/2026-09-08_*` files are catch-up evidence/receipts, source snapshots and the offline Canada verifier; no live feed.

## Current coverage supplements — 2026-09-08 cleanup

- `CLAUDE.md` is the live instruction file; `FILES.md` is this on-demand inventory.
- `thesis/FALSIFICATION.md` is the live derived falsification page; refresh at closeout without changing registered letters. `thesis/HAW-19_CONSOLIDATION.md` is the governing consolidation rationale. Dated `thesis/*.md` are registration or adjudication records, retained while their obligations are open.
- `workbook/CATALYSTS.tsv` is the existing dated-obligation ledger; `registry/corrections_receipts.tsv` holds R1 receipts.
- `inbox/**` and `outbox/**` contain mail, source/validation receipts and delivery records. A historical file saying UNCOMMITTED is not present Git state; verify the named paths in Git.
- `templates/*`, `design/*`, and `memory/*` retain their declared purpose; an inventory pointer does not reactivate a frozen design. Generated `scripts/__pycache__/*` is interpreter cache, not a live instrument.

## Approved implementation — September8

- `scripts/derived_freshness.py`: live, cwd-independent content-fingerprint checker for both derived aggregates; no network/data-age certification. Boot6a-3 and closeout13a-2 are its readers. The legacy monitors remain frozen.
- `registry/derived_inputs.json`: live reviewed-input/output receipt, recorded only after owner-source reconciliation; scope is explicitly enumerated in the checker.
- `design/VX_GUARDS_AND_CODIFICATION.md`: live approved Guard/Watch_Source and widened CODIF ownership contract; SCHEMA defines both VX fields. HAW20's registered four-instrument set is unchanged.
- `design/VESSEL_COUNTING_DICTIONARY_DRAFT.md`: draft shared vocabulary, owner confirmations pending; includes HAWK's response to FALCON's attacker-axis question.
- `proposals/2026-09-08_HAW-19_repair.md`: reviewable proposal only; no register amendment. New September8 audit JSON/Markdown and CBSA HTML follow the existing audit/source class rules.

**September8 steps1–3 follow-up:** actual added-path listing reconciled with the audit/source class rules. `audits/2026-09-08_next-steps-1-3*` and `audits/2026-09-08_HAW-19_data-feasibility.md` are dated evidence; `domain/sources/2026-09-08_next-steps-1-3/` contains public snapshots, manifest, baseline extraction and `steo_extract.py` (offline, explicit-vintage input; no live monitor). Existing proposal remains a draft.

**September8 batch2 inventory:** actual new-path listing reconciled. `proposals/2026-09-08_batch2_rule-decisions.md` is a draft decision packet; `design/HAW19_MEASUREMENT_DRAFT.md` is the current prospective measurement v2, not registered. `audits/2026-09-08_batch2*` are dated evidence/acceptance; `domain/sources/2026-09-08_batch2/` holds nine public snapshots, manifest and an offline draft/source verifier. Existing dictionary remains pending owner confirmation. No new live monitor.

## September16 synthesis inventory

Actual additions: `research/2026-09-16_cross-war-oil-review.md` is the dated commissioned synthesis; `domain/sources/2026-09-16_cross-war-route-source.md` records the bounded EIA topology check. `archive/2026-09-16_before-cross-war-review_*` preserves prior STATUS, SCRATCH and NEXUS_BRIEF verbatim. Inbox handoffs and processed mail remain under existing class rules. No new monitor or standing research mandate. **2026-09-28 addition:** `archive/2026-09-28_STATUS_prior-headers_0918-0922.md` holds the STATUS prior-header blocks 2026-09-18 → 2026-09-26 verbatim, moved out by two same-day read-cap rotations (budget rule 5, <70%). It is historical: never cite it as current, and the 9/19 Channel-3 limb-2 block in it is superseded.

## September18 Europe-rearmament inventory

Actual additions reconciled against the tree: `research/2026-09-18_european-rearmament-evidence-sweep.md` is the dated opening evidence sweep (dated-evidence class, not a live surface); `domain/europe-rearm/` is a **new live-thin domain tree** — `README.md` (contract), `LADDER.md` (native state surface), `INCURSIONS.tsv` (native ledger), each rowed individually above. **No VX row registered, no prediction written, no mark set, no monitor built, no standing research mandate created.** The HANS scope split in `README.md` §4 is a PROPOSAL awaiting a packet, not an agreed boundary.

## October10 L0-drain inventory

Actual addition reconciled against the tree: `archive/2026-10-10_STATUS_before-L0-drain.md` preserves the 9/28 STATUS verbatim (dated snapshot, never cite as current). Edited in place, no new class: `scripts/thresholds.py` (FROZEN legacy suite; one-line DAEDALUS L546 float-tie rounding at `check_proximity`, edge-tested; the suite stays frozen and unwired), `design/HAW19_MEASUREMENT_DRAFT.md` and `research/2026-09-25_L321_HAW19-successor_NOT-REGISTERED.md` (WQ-362 lapse banners). Processed mail moved under the existing `inbox/processed/` and `inbox/WALTER/processed/` class rule.

## October21 catch-up inventory

Actual additions reconciled against the tree: `archive/2026-10-21_STATUS_before-catchup.md` preserves the 10/10 STATUS verbatim (a dated snapshot; never cite as current). `research/2026-10-21_PROME-asks_L433-L439-L432.md` is a dated answer artifact (dated-evidence class, not a live surface) for PROME DOCKET L433/L439/L432 (KB-HAWK-445). Edited in place, no new class: `research/2026-09-19_L432_resolution_card.md` (additive COR-20261012-31 qualification under section 4); both derived aggregates (§October21 / 10/21 re-base). Third pass, same day: `research/2026-10-21_C3_limb2_GRADE.md` (dated grade record, KB-HAWK-449) and `archive/LESSONS_ROTATED_2026-10-21.md` (read-cap rotation; three sibling-inherited items plus one corollary paragraph, verbatim; stubs remain in LESSONS.md).

## October25 catch-up inventory

Actual additions reconciled against the tree: `research/2026-10-25_boot-obligations.md` is a dated assignment/source/DAEDALUS-disposition receipt. `proposals/2026-10-25_TRADE02_RED_L778.md` is the authorized L778 definition proposal, not a live band. `proposals/2026-10-25_HAW23_candidate.md` is a draft successor candidate, not a prediction registration. `outbox/2026-10-25_to-PROME_boot-L778-completion.md` is the dated delivery record; `outbox/2026-10-25_to-BRENT_K1-five-settle-input.md` is a prepared input request, no consumption implied. Processed mail uses existing class rules. `LAST_COMPLETION.md` is the legacy completion surface (superseded by dated deliveries); archive-file coverage follows the existing historical-snapshot class. No new script, monitor, route or workbook class.

October25 also completes the prior LESSONS rotation by moving its split note verbatim to the existing `archive/LESSONS_ROTATED_2026-10-21.md`; live pointer retained.

October25 consumer correction: `outbox/2026-10-25_to-WALTER_canada-scope-correction.md` follows the existing dated-mail class.

## October25 key-file sweep inventory

`audits/2026-10-25_key-files-sweep.md` is the user-requested ranked audit and owed-work list; matching `.json` pins 24 key-file input hashes and raw local scan observations. Both follow the dated-audit class, not a new live ledger or monitor. The audit does not repair or activate its findings. STATUS/SCRATCH/NEXUS link the report for the next owner session.

## October25 repair inventory

Will asked to update the audit findings. `design/WORKBOOK_REFERENCE.md` holds the workbook reference moved verbatim out of CLAUDE.md, on demand only. `design/2026-10-25_THESIS_TEST_COVERAGE.md` is the claim/test perimeter and proposal map, not a new registered test. Dated `research/2026-10-25_repairs.md` and `audits/2026-10-25_repairs*` are evidence/disposition and verification receipts under the existing class rules. `proposals/2026-10-25_band-definition-repairs.md` is prospective, not active. Dated outbox input/dictionary/endpoint packets follow the existing mail class. Native Europe October 25 review and row additions remain owned here. Frozen direct-entrypoint guards do not revive the suite.

`design/BOOT_REFERENCE.md` holds the split, prediction-read-cap and BOARD-matching provenance moved verbatim from the charter on October25. Reference only, not a new boot whole-read.

October 25 repair addendum: `research/2026-10-25_EURMIL_review.md` is the bounded primary-source receipt for all six native rungs. `outbox/2026-10-25_to-PROME_repairs-completion.md` is the dated completion delivery. Frozen direct-command refusal now covers boot, threshold, sanctions, infrastructure and countdown commands; war_monitor retains its September 2 source-accounting contract and remains unwired. No script is revived.

October 25 guard clarification: war_monitor source accounting remains unwired and unchanged; direct --save now refuses before source access, protecting frozen war/scenario histories.

`audits/2026-10-25_post-repair-check.md` is the user-requested follow-up completeness check and prioritized unfinished-work account. Existing dated-audit class; no new monitor or registered test.

October 25 Will-directed research prompts: `outbox/2026-10-25_to-DEWEY_01-helium-fab-evidence.md`, `outbox/2026-10-25_to-DEWEY_02-taiwan-fuel-buffer.md` and `outbox/2026-10-25_to-DEWEY_03-marine-war-risk.md` retain the three prompts supplied in chat. Exact recipient copies use DEWEY inbox date-first from-HAWK filenames under root Git carve-out ①. These follow the existing dated-mail class; delivery does not start or complete the research.

`outbox/2026-10-25_to-PROME_final-closeout.md` is the final Will-requested session completion receipt after DEWEY prompt delivery; existing dated-mail class. The three DEWEY return tasks live in CATALYSTS, not a new tracker.

October 29 additions (existing dated classes, no new tracker): `research/2026-10-31_HAW-20_GRADE_PREP.md` is the HAW-20 leg checklist for the October 31 grade (a checklist, not a grade). `proposals/2026-10-29_C3_scope-cause-qualifier_HAWK-side.md` is HAWK's WQ-470 side, superseded by OSPREY's joint text at `97f4bcff7`. `outbox/2026-10-29_to-ISHM_defense-capex-seam-confirmed.md` is the seam reply; its exact copy was dropped into ISHM's inbox 2026-10-29 on Will's word.

`LAST_COMPLETION.md`: 🧊 FROZEN 2026-10-29. Dated September 21 session record; not maintained. Current completion receipts are dated outbox packets (`outbox/*_to-PROME_*`) and STATUS/SCRATCH. Not retirement-eligible until after November 20 (60-day rule).

October 29 Will-directed checks: `research/2026-10-29_EURMIL_residuals.md` (Europe residual receipt, incl. the Croatia RED (b) defect) and `research/2026-10-29_FLOW21_Q3_TCE.md` (Q3 realized-TCE test; subagent report, DHT figures HAWK-verified). Existing dated-research class.

November 9 closeout: `archive/LESSONS_ROTATED_2026-11-09.md` (read-cap rotation; seven July 12 to August 20 entries moved verbatim, each Rule line and a pointer left in LESSONS.md). Existing rotated-lessons class.

November 18 session: `archive/STATUS_ROTATED_2026-11-18.md` (the 11/11, 11/9 and 11/6 STATUS blocks moved verbatim to keep the live surface thin; historical, never cite as current). Existing archived-STATUS class.

November 26 session: `research/2026-11-26_C3-limb2-canvass-prep.md` (C3 limb-2 canvass day 2 and grade prep, no grade; existing dated-research class) and `archive/CROSS_WAR_SUMMARY_ROTATED_2026-11-26.md` (the aggregate's historical refreshes, October 21 back to September 11, moved verbatim with bytes and crc32 in its header; historical, never cite as current). New rotated-aggregate class, same rule as rotated STATUS and LESSONS.

November 27 session: `research/2026-11-27_C3-limb2-GRADE.md` (C3 limb-2 grade for grade date 11/27, (c) NOT MEASURED; existing dated-research class) and `archive/STATUS_ROTATED_2026-11-27.md` (the 11/20 STATUS block and the 11/26 and 11/18 bottom-line paragraphs, moved verbatim by read-cap rotation; historical, never cite as current). Existing archived-STATUS class.

December 1 session: `archive/STATUS_ROTATED_2026-12-01.md` (the two November 29 STATUS blocks, moved verbatim by read-cap rotation), `archive/CROSS_WAR_SUMMARY_ROTATED_2026-12-01.md` (aggregate passes 11/20 back to the October 25 regeneration, moved verbatim) and `archive/FALSIFICATION_REVIEWS_ROTATED_2026-12-01.md` (FALSIFICATION review lines 11/20 back to 10/25, moved verbatim at the 48,000 B line). Existing archived-STATUS and rotated-aggregate classes; historical, never cite as current. (The 11/29 rotation `archive/STATUS_ROTATED_2026-11-29.md` is the same class.)

December 4 to 8 sessions (reconciled against the tree 12/08): `research/2026-12-05_ghawar-read-L1446.md` and `research/2026-12-05_OSP-12-grade-prep.md` (12/05), `research/2026-12-08_hegseth-memo-L1507.md` (12/08, conditional grade of the Ukraine and Europe leg, D:L1507): existing dated-research class. `archive/STATUS_ROTATED_2026-12-04.md`, `archive/STATUS_ROTATED_2026-12-05.md` and `archive/STATUS_ROTATED_2026-12-08.md` (STATUS blocks, bottom lines and old rotation pointers moved verbatim by read-cap rotation; historical, never cite as current): existing archived-STATUS class. The 12/04 and 12/05 entries were missed at those closeouts and are added here.

December 8 PM session (reconciled against the tree 12/08 12:50 ET): `research/2026-12-08_dormant-resweeps-L1518.md` (VEN, TWN, CODIF re-sweeps, signed-memo re-check, one-try question, D:L1518): existing dated-research class. `archive/CROSS_THEATER_WAR_RISK_ROTATED_2026-12-08.md` (the war-risk aggregate passes of 11/11 and 11/09 13:01 ET, moved verbatim for byte headroom; historical, never cite as current): same class as the CROSS_WAR_SUMMARY rotations above.

December 9 session (reconciled against the tree 12/09 17:34 ET): `research/2026-12-09_funding-lapse-L1507.md` (House stopgap, Senate state, lapse paths, Iran guardrail grade, Hegseth draft re-stated, D:L1507): existing dated-research class. `archive/STATUS_ROTATED_2026-12-09.md` (the December 5 and December 8 AM STATUS blocks, moved verbatim by read-cap rotation; historical, never cite as current): existing archived-STATUS class.

December 10 session (reconciled against the tree 12/10 09:29 ET): `research/2026-12-10_senate-funding-L1507.md` (Senate roll call 300, H.R. 1520 cloture filing, revised lapse paths, D:L1507): existing dated-research class. `archive/STATUS_ROTATED_2026-12-10.md` (the December 8 PM STATUS block and the December 5 bottom line) and `archive/CROSS_THEATER_WAR_RISK_ROTATED_2026-12-10.md` (war-risk passes of 11/29 22:46, 11/29 13:52 and 11/27), both moved verbatim by read-cap rotation; historical, never cite as current.

December 16 session (reconciled against the tree 12/16): `archive/STATUS_ROTATED_2026-12-16.md` (December 15 header and block, its trade line, the November 18 sweep line and the December 15 bottom line), moved verbatim; historical, never cite as current: existing archived-STATUS class.

December 15 session (reconciled against the tree 12/15): `archive/STATUS_ROTATED_2026-12-15.md` (December 13 block and header, the December 1 reconciliation table, the December 1 to 13 trade lines, bottom lines of December 13, 10 and 9) and `archive/FALSIFICATION_REVIEWS_ROTATED_2026-12-15.md` (review lines of November 29 night back to November 26), all moved verbatim; historical, never cite as current: existing archived-STATUS and archived-review classes.

December 22 session: `research/2026-12-22_HAW-22_GRADE.md` (HAW-22 NO-VERDICT grade record) and `archive/STATUS_ROTATED_2026-12-22.md` (December 19 ruling-install block).

December 22 addition (dated proposals class): `proposals/2026-12-22_CUBA-01_DRAFT.md` holds draft warning levels for a Cuba row; APPROVED by Will and INSTALLED 2026-12-22 as VX-HAWK-CUBA-01 (VX now 12 rows). `archive/WAR_RISK_PASSES_ROTATED_2026-12-22.md`: rotated war-risk passes of 12/04 to 12/08, historical.

December 26 session: `archive/STATUS_ROTATED_2026-12-26.md` (the 12/24 STATUS header, block and bottom line moved verbatim; historical, never cite as current). Existing archived-STATUS class.
