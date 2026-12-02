# Agent Profile — BRENT

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `TRADE.md`, `SCRATCH.md`, `README.md`, `NEXUS_BRIEF.md`, `thesis/THESIS.md`, `thesis/PREDICTIONS.tsv` (header, state counts, open rows), `thesis/CHANGELOG.md` (head), `workbook/REGISTRY.tsv` (header, kind and status counts, live falsifier and gate rows), `workbook/LEDGER_GLOB`, `workbook/LESSONS_INDEX.tsv`, `workbook/{KB,VX,FLOW,GROUP_MAP,SCHEMA}.tsv` first lines, `thesis/TIMELINE.md` banner, `setups/SPECS_GATES.md` (headings, BG-02), `demand_destruction/TRACKER.md` (headings, alert block), `SCHEDULED_RUNS.md` (routine table), `docket/CATALYSTS.tsv` header, `scripts/boot.py` (docstring, `BOOT_SEQUENCE`), `research/2026-12-01_key-file-audit/audit_{A,B,C}.md` (the ❌ sections) · listed only: `archive/`, `inbox/`, `outbox/`, `research/`, `audits/`, dated `setups/`, `USO/`, `demand_destruction/data/`, `scripts/tests/`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the boot step set 0 to 6e changes (today: git sync, STATUS, SCRATCH, newest routine output, LESSONS, REFERENCE_TABLES, boot.py, WALTER lane, inbox triage, pending-receipts guard, corrections check, combination watch) · (T3) any of `KB.tsv`, `VX.tsv`, `FLOW.tsv`, `TIMELINE.md` loses its FROZEN first line, the TRADE POSITIONS FROZEN banner disappears, or the three `setups/SPECS_*.md` files change in number · (T4) STATUS loses `## ▶ NOW` or `## 📌 STANDING STATE`, or the PREDICTIONS.tsv header changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} B=AGENTS/BRENT && echo "T1 $(git show $R:$B/CLAUDE.md | grep '^## ' | cut -c4-30 | tr '\n' '|')" && echo "T2 $(git show $R:$B/CLAUDE.md | sed -n '/^### BOOT/,/^### EXECUTE/p' | grep -oE '^[0-9]+[a-e]?\.' | tr '\n' '|')" && echo "T3 $(for f in workbook/KB.tsv workbook/VX.tsv workbook/FLOW.tsv thesis/TIMELINE.md; do git show $R:$B/$f | head -1 | grep -o 'FROZEN' | head -1; done | tr '\n' '|') trade_frozen=$(git show $R:$B/TRADE.md | grep -c '^\*\*FROZEN 2026-11-29') specs=$(git ls-tree --name-only $R $B/setups/ | grep -c 'SPECS_')" && echo "T4 $(git show $R:$B/STATUS.md | grep -c -E '^## (▶ NOW|📌 STANDING STATE)') pred_hdr=$(git show $R:$B/thesis/PREDICTIONS.tsv | grep '^Pred_ID' | tr '\t' ',')"`
*Values at cutoff:* T1 = 8 headings (the `YYYY-MM-DD — To:` one is a packet template inside a code block, CLAUDE:128) · T2 = 0, 1, 2, 2b, 3, 4, 5, 6, 6b, 6c, 6d, 6e · T3 = FROZEN ×4, trade_frozen=1, specs=3 · T4 = 2, `Pred_ID,Date_Made,Prediction,Confidence,Timeframe,Status,Date_Resolved,Outcome,Invalidation,Notes`.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Oil and energy: supply, demand, storage, tankers, cracks, OPEC+, US production, energy credit | CLAUDE:3, :162–173 |
| Class | Market | `FLEET_MAP.tsv` BRENT row |
| Thesis | Two-phase oil thesis (Phase 1 supply squeeze → Phase 2 unwind / demand destruction), framed as a race between the deficit closing and buffers declining; THESIS **v5.13** | CLAUDE:10; THESIS:1, :27 |
| Stance at cutoff | WAIT, nothing armed; opening needs BG-02 met + WQ-192 lifted + Will's [Approve] | STATUS:7–8 |
| Positions | None carried; `FORGE/STATUS.md` is the record, TRADE POSITIONS table FROZEN 2026-11-29 | STATUS:13; TRADE:49; CLAUDE:174 |
| Routing | Canonical at `AGENTS/_NETWORK.md`; the charter keeps a pointer, no mirror | CLAUDE:189 |
| Cloud routines | **Four** (Mon market open, Wed EIA, Thu EIA fallback, Fri close; claude-sonnet-5); they read TRACKER's alert block at run time and self-commit | SCHEDULED_RUNS:29–36; TRACKER:43 |
| Messaging | Direct Messaging v1 first cohort (PROME → BRENT `MSG-*`) | CLAUDE:201–216 |

## 2. File anatomy (tracked at `46bee4f26c`)

2,921 tracked files. Per folder (files / bytes): research 1,207 / 299.5 MB · inbox 935 / 2.74 MB · archive 253 / 16.2 MB · audits 165 / 4.03 MB · demand_destruction 111 / 1.33 MB · outbox 75 / 549 KB · workbook 46 / 935 KB · setups 35 / 486 KB · USO 29 / 151 KB · scripts 20 / 280 KB · thesis 17 / 413 KB · messages 4, docket 3, domain 2, refinery_damage 2, design, registry, reports, templates 1 each · root 13 files.

| File | Holds | Bytes · state |
|---|---|---|
| `CLAUDE.md` (219 ln) | boot 0–6e · execute · closeout 7–14 (numbers cited elsewhere, do not renumber) · CLOSEOUT CHECK REFERENCE · STANDING RULES · mail and outbox · OUTPUT RULES · DOMAIN SCOPE · NETWORK pointer · KEY THRESHOLDS pointer · DM v1 | 23,335 |
| `STATUS.md` (110 ln) | `## ▶ NOW` box (stance, codes, live item) · dated session blocks · official boundary · `# ⚡ CURRENT STATE` with `## 📌 STANDING STATE` (8 standing rows) · archive index · generated catalyst calendar · SUMMARY FOR WILL pointer | 32,279 = 99.2% of the 32,550 B read cap |
| `TRADE.md` (156 ln) | authority line · CURRENT STANCE · FRAME-BREAKER STATE · POSITIONS (FROZEN) · unresolved broker facts · **Decision read paths** · EXECUTION LOG · BINDING WILL RULINGS · gate pointers | 22,599 |
| `setups/SPECS_{GATES,OFFRAMP_ENTRY,TRADE_RULES}.md` | the binding gate letters (BG-01…BG-09), Stage-A / off-ramp entry, harvest and holding rules | 21,697 · 17,063 · 17,286 |
| `SCRATCH.md` (53 ln) | handoff; `## NEXT SESSION` is the desk's one ordered next-steps list | 10,654 |
| `NEXUS_BRIEF.md` (90 ln) | Status / As of / Scope lines · CROSS-DOMAIN · VIEW · CALIBRATION · NEXT DECISION POINT · FORWARD CATALYSTS; NEXUS reads it instead of STATUS | 27,816 = 85.5% of cap |
| `thesis/THESIS.md` (120 ln) | dated update and assessment blocks · CORE THESIS · TWO PHASES · TRANSMISSION CHANNELS · EXIT PROTOCOL · POSITION VIEW · KEY THRESHOLDS (meaning only) · RISK FACTORS | 28,615 |
| `thesis/PREDICTIONS.tsv` | 12-line comment preamble (pre-flight, scoring conventions) + 10-column ledger, BRT-01…BRT-35; 3 OPEN | 87,817 |
| `thesis/CHANGELOG.md` | version and assessment trail, newest first | 199,863 |
| `workbook/REGISTRY.tsv` | machine state for every registered test: 22 columns incl. `window_req`, `last_verified`, `supersedes`, `consumer_scripts`; 49 rows (27 threshold, 2 falsifier, 1 gate live; 19 retired) | 108,104 |
| `workbook/LEDGER_GLOB` | declared ledger set for staleness checks: `workbook/*.tsv`, `board_log.tsv`, `docket/*.tsv`, `refinery_damage/*.tsv`, `TRADE.md`, `USO/observations.tsv` | 6,180 |
| `docket/CATALYSTS.tsv` | canonical forward state, 8 columns with `date_class`; STATUS calendar generated from it | 79,627 |
| `demand_destruction/TRACKER.md` | dated routine banners · 📟 REGISTERED ALERT LINES block (routine contract, 11 lines) · weekly data log | 128,899 |
| `refinery_damage/INCIDENTS.tsv` | facility-damage ledger, 60 RF rows | 104,743 |
| `LESSONS.md` + `workbook/LESSONS_INDEX.tsv` | prose lessons + machine index checked at boot by `lessons_check.py` | 15,694 · 9,231 |
| `RULINGS.md` | dated WHY record for received rulings; not a boot read; written at closeout step 13 | 78,278 |
| `board_log.tsv` | WALTER and inbox consumption ledger | 535,014 |
| `scripts/` | `boot.py` runs 10 entries: thresholds, EIA weekly, catalyst countdown, predictions due, lessons check, pending receipts, instrument check (77,083 B), ledger staleness, ledger nudge, derived views; plus `cot_grade.py`, 5 tests | read-only checks |
| `workbook/{KB,VX,FLOW}.tsv`, `GROUP_MAP.tsv`, `thesis/TIMELINE.md` | FROZEN history (bannered) | frozen |

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Thesis structure | THESIS v5.13 + CHANGELOG | dated assessment blocks over CORE THESIS, TWO PHASES, 6-row TRANSMISSION CHANNELS table | yes |
| Convergence / scoring | REGISTRY.tsv graded every boot by `thresholds.py`; coverage by `instrument_check.py` | per-test machine state; the 7/21 composite matrix is a point-in-time record, no successor (STATUS:53) | registry yes, composite no |
| Invalidation / exit | THESIS § EXIT PROTOCOL + F-a/F-b falsifiers; BG-02 in SPECS_GATES; TRADE § FRAME-BREAKER STATE; REGISTRY falsifier rows | letters cited by section name; read paths in TRADE § Decision read paths | yes |
| Thresholds | REGISTRY.tsv (levels); THESIS § KEY THRESHOLDS (meaning only, no live numbers); charter pointer only | one home | yes |
| Predictions | PREDICTIONS.tsv + `prediction_notes/` + CALIBRATION.md | BRT-xx; pre-flight preamble; registered scoring conventions | yes |
| Cross-agent routing | NEXUS_BRIEF CROSS-DOMAIN SENDING/WAITING; outbox for acute and PROME-action only; WALTER lane; MSG-v1 | schema `AGENTS/NEXUS/templates/NEXUS_BRIEF_SCHEMA.md` | yes |

*Changed since the prior body:* exit letters moved from TRADE.md to `setups/SPECS_*.md`.

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `thesis/THESIS.md` § CORE THESIS falsifiers (:39–43) | F-a `M1−M3 back under +$3.50` or F-b Cushing building flip the v5.8 timed-race read | THESIS:3 `**Update — December 2 (10:3x EST, WPSR week 11/27):**` | "F-b (Cushing) FIRED on its letter at wk-9/25"; F-a "NOT MEASURABLE" on a missing bar (STATUS:14) |
| `setups/SPECS_GATES.md` § BG-02 | opens a new energy position only on a confirmed destroyed-capacity event | SPECS_GATES:3 `Reconciled 2026-09-08 under Will’s approved BRENT cleanup.` | per instance in TRADE § FRAME-BREAKER STATE: "LAPSED … ⇒ NOT MET" (TRADE:28) |
| `TRADE.md` § CURRENT STANCE / FRAME-BREAKER STATE | WAIT, WQ-192 stand-down; re-arm needs BG-02 + WQ-192 lifted + [Approve] | TRADE:7 `**Authority (current 2026-12-01):**` | stance word in the section; instance verdicts as above |
| `workbook/REGISTRY.tsv` falsifier and gate rows | `KILL-LEG2-JWC-LISTING`, `DIESEL-CRACK` (falsifiers), `TANKER-LIVENESS` (gate) | per-row `last_verified` column (2026-11-30, 2026-08-04, 2026-08-05) | `status` column live/retired; fired state written in STATUS standing rows ("NOT FIRED", STATUS:43) |
| `demand_destruction/TRACKER.md` REGISTERED ALERT LINES | 11 operational lines the routines watch | TRACKER:44 `December 2 afternoon checkpoint` | State column: "NOT breached" / "STAYS CROSSED" (TRACKER:133–135) |
| `thesis/PREDICTIONS.tsv` | each BRT-xx row | `Date_Resolved` column per row | `Status` column: CONFIRMED, FAILED, NO-VERDICT, VOID, OPEN … |
| `thesis/CHANGELOG.md` | version history of the thesis | newest heading CHANGELOG:1 | "vX.Y unchanged" or old→new version in the heading |

## 4. Deviations from standard (+ why)

| Deviation | Verdict | Evidence |
|---|---|---|
| Thresholds and falsifier levels live in a machine REGISTRY read by scripts, not in a STATUS table | better | REGISTRY:2–7; CLAUDE:195 |
| Convergence is per-test registry grading; no current composite matrix | debt or equivalent (ladder question) | STATUS:53 |
| Trade letters split out of TRADE into three `setups/SPECS_*` files with a read-path table | better | TRADE:88–99 |
| STATUS held at the read-cap edge by rotation: 32,279 B, 99.2%; never under 70% | debt | measured size; reader D1 (b)1 |
| NEXUS_BRIEF at 85.5% of cap, read whole by NEXUS | debt | measured size; CLAUDE:69 |
| `boot.py` has no version-consistency stage (no "version" string in it) | debt | boot.py:32–186 |
| December 1 three-reader audit: 10 wrong and 32 stale items in key files, incl. TRACKER Current values a week stale under a fresh stamp and a COT grade missing from NEXUS_BRIEF; fix pass needed a second repair by PROME (`fa3b83f16e`) | debt, partly closed (at cutoff TRACKER lines 1–6 carry week 11/27) | audit_A:5, :8; TRACKER:133 |
| No boot-read declaration in `PROME/registry/READS.tsv` (0 BRENT rows) | debt | grep at cutoff |
| Two STATUS archive homes; charter forbids new ones under `workbook/` | equivalent, contained | CLAUDE:154 |
| `docket/FASTOW*.md` dormant since 2026-09-08 with no banner; FASTOW still named in step 10 | debt | CLAUDE:62 |
| Every session stamps SCOPED-PARTIAL; CME IP block and unmeasured Gulf throughput carried as boundaries | equivalent (honest) | STATUS:16, :18, :22, :24 |

## 5. Load-bearing context / DO NOT TOUCH

- **Closeout step numbers 7–14 are an API** — cited elsewhere; do not renumber (CLAUDE:56).
- **TRACKER's REGISTERED ALERT LINES block is read at run time by four cloud routines** (TRACKER:43); every closeout refreshes it or stamps SCOPED-PARTIAL (CLAUDE:62). Editing its shape breaks unattended runs.
- **NEXUS_BRIEF is read by NEXUS instead of STATUS** (CLAUDE:69); rewrite only on a changed figure, threshold, send or wait (CLAUDE:64).
- **STATUS catalyst calendar is GENERATED** from `docket/CATALYSTS.tsv` by `render_calendar.py`; never hand-edit between the CALENDAR markers (STATUS:67; CLAUDE:62).
- **KB.tsv, VX.tsv, FLOW.tsv and TIMELINE.md are FROZEN** — never write them (CLAUDE:60–61).
- **TRADE POSITIONS table is FROZEN history**; positions are `FORGE/STATUS.md` (TRADE:49; CLAUDE:174).
- **COT-FUEL-35B band:** base `122,904.5` (carry the .5); re-basing is a new build plus a Will ruling, never maintenance (STATUS:42).
- **The 17 corrected-claim sentinels and the standing rows move, never delete** (STATUS:44).
- **F3/F4 retired lines stay retired**; reinstatement is new registration (CLAUDE:197).
- **Rulings cited by section name**; RULINGS.md records WHY, the binding letter stays in its operational surface (CLAUDE:70).
- **MSG-v1 lane** is narrower than inbox triage; never convert WALTER signals through it (CLAUDE:203, :216).
- **Retirement ratchet:** every new check, row or step names what it supersedes (CLAUDE:96).

*Dead items from the old profile:* TRADE as a 181 KB live surface with USO/XLE legs; RULINGS a "dead sink" (78,278 B, 4 commits since 11/18); LESSONS at 90% of cap (15,694 B); three routines (now four); charter NETWORK mirror diverged (now a pointer); STATUS 137% of cap; "retained set rows 78–84"; THESIS v5.8 as current.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (BRENT row). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 charter | `CLAUDE.md` whole (23,335 B) |
| L1 live state | STATUS:3–14 (NOW box) |
| L2 records | `board_log.tsv`; `docket/CATALYSTS.tsv`; `workbook/REGISTRY.tsv` commit history |
| L3 convergence | REGISTRY.tsv + `thresholds.py` output; STATUS:53 for the composite question |
| L3 exit rules | THESIS:39–43; SPECS_GATES § BG-02; TRADE:14–30 |
| L3 predictions | PREDICTIONS.tsv `Status` and `Date_Resolved`; `prediction_notes/` |
| L3 dated falsification | THESIS:3 stamp; TRACKER:44 stamp; REGISTRY `last_verified` |
| L4 trade leg | TRADE:14–16, :88–99; STATUS:8 |
| L4 signals | NEXUS_BRIEF:3–8 and CROSS-DOMAIN; `outbox/` |
| L5 clean closeouts | STATUS dated blocks (:16, :18), TRACKER stamps, `research/2026-12-01_key-file-audit/` and the follow-up commits |

## 7. Open questions / comprehension gaps

- Did not read the 32 "stale" audit items or verify which of the 10 "wrong" items stand fixed at cutoff beyond TRACKER lines 1–6 and LESSONS L25 (L25 now asserts `identity_string=HONEST_NEVER_VARIED`).
- Did not read `SPECS_OFFRAMP_ENTRY.md`, `SPECS_TRADE_RULES.md`, `RULINGS.md` bodies, `domain/REFERENCE_TABLES.md`, `MEMORY.md`, `USO/`.
- Did not read the bodies of `thresholds.py`, `instrument_check.py`, `render_calendar.py`, `lessons_check.py`; only `boot.py`'s sequence.
- Whether the four routines' live deployment matches the saved prompts is unverified by the desk itself (STATUS:58).
- `INCIDENTS.tsv` active-row count and `last_verified` ages not measured.
