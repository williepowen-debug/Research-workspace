# Agent Profile — WALTER

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `MEMORY.md`, `LAST_COMPLETION.md`, `REGISTRY.tsv` (header, agent column), `anchors/IRAN_WAR.md` (head), `SESSION_LOG.md` (head), `design/BOARD_CONSUMPTION_SPEC.md` (section list, §7, §3.5.5 clocks), `design/FILTER_SPEC.md` (head, review cadence), `design/EVENT_WINDOW_STATE.md`, `design/BOOT_PROTOCOL.md` (head), `registry/FALSIFICATION_FIRED_LOG.tsv` and `registry/REG_THRESHOLDS_FIRED_LOG.tsv` (whole, small), `registry/FLOOD_LINES.tsv` (header), docstrings of eight tools (doctor with its CHECKS lists, closeout_run, closeout_check, flood_alerts, boot_basis_check, version_drift_check, signal_read_check, reconcile_delivery_log); WALTER rows of `PROME/registry/READS.tsv`; `PROME/DOCKET.tsv` line 1386 · listed only: every other `design/` spec (title line), `research/`, `inbox/`, `archive/`, `outbox/`, `sources/`, `routed/`, `filtered/`, the other `registry/` files, `handoff_*`, `proposals/`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the charter's boot-order line changes (today: 0, 0.5, 1–6c, 7–7d, 7g, 7i, 7e, 7f, 7h, 7j, 8–9b) · (T3) either fire log loses its FIRE-ONLY first line, `EVENT_WINDOW_STATE.md` stops being the retired-procedure file, or `anchors/IRAN_WAR.md` disappears (an empty slot means the file is missing) · (T4) the WALTER class in `FLEET_MAP.tsv` changes or BOARD_CONSUMPTION_SPEC loses its `## 7. Sync & push authority` heading · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} W=AGENTS/WALTER && echo "T1 $(git show $R:$W/CLAUDE.md | grep '^## ' | cut -c4-30 | tr '\n' '|')" && echo "T2 $(git show $R:$W/CLAUDE.md | grep -m1 '^Boot order:' | grep -oE '\*\*[^*]+\*\*')" && echo "T3 $(for f in registry/FALSIFICATION_FIRED_LOG.tsv registry/REG_THRESHOLDS_FIRED_LOG.tsv design/EVENT_WINDOW_STATE.md anchors/IRAN_WAR.md; do git show $R:$W/$f 2>/dev/null | head -1 | cut -c1-16; done | tr '\n' '|')" && echo "T4 class=$(grep -P '^WALTER\t' AGENTS/DAEDALUS/FLEET_MAP.tsv | cut -f2) bcs7=$(git show $R:$W/design/BOARD_CONSUMPTION_SPEC.md | grep -c '^## 7. Sync & push authority')"`
*Values at cutoff:* T1 = Runtime and boot receipt, IDENTITY, RUN MODE, SPAWN PROTOCOL, SPEC OWNERSHIP, EMBEDDED AUTO-MEMORY, RULES (7) · T2 = the order above · T3 = `# ⚠️ FIRE-ON`, `# ⚠️ FIRE-ON`, `# EVENT_WINDOW_S`, `# IRAN-WAR ANCHO` · T4 = Utility, 1.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | signal routing and receiving-layer readiness | CLAUDE:3 |
| Class | Utility (FLEET_MAP row; ROSTER active); not a market desk | FLEET_MAP `WALTER` row |
| Role | router, not thesis adjudicator: domain owners judge evidence and grades; WALTER recommends wakes, PROME triages and spawns | CLAUDE:19, :124 |
| Run mode | Full WALTER only, Will-launched; Quick and route-only retired; Telegram retired 2026-10-27 | CLAUDE:5, :27 |
| Owns | BOARD dispatch cards and `BOARD/INDEX.md` (generated), create-only recipient `inbox/WALTER/` lanes, route, delivery and kill logs, REGISTRY.tsv mirror, `registry/CORRECTIONS.tsv` (R1), the Iran anchor | CLAUDE:85, :106, :126 |
| Not owned | membership and class (ROSTER), topology (`_NETWORK.md`), threshold registries (read at 6b), domain launches (Rule 9 helpers only) | CLAUDE:21, :47, :132 |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 8 | 1,752,214 | charter, STATUS, MEMORY, MEMORY_PROMOTED, LAST_COMPLETION, REGISTRY.tsv, SESSION_LOG, `.gitignore` |
| `design/` | 79 | 1,832,811 | 36 top-level specs plus `CROSS_REFS/` (2), `history/` (32), `pilot_runs/` (9) |
| `tools/` | 44 | 589,745 | 21 tools, 23 `test_*.py` |
| `registry/` | 40 | 1,949,114 | BATCH_MANIFEST, CORRECTIONS, DOORBELL_LOG, fire logs, FLOOD_LINES, staleness sweeps, tool state JSON |
| `routed/` | 2 | 3,616,937 | `route_log.tsv`, `delivery_log.tsv` |
| `filtered/` | 1 | 645,206 | `kill_log.tsv` |
| `anchors/` | 3 | 568,973 | `IRAN_WAR.md` (boot), `_GUARDS.md` (dispatch), `_HISTORY.md` (grep) |
| `inbox/` | 795 | 2,338,381 | `processed/` 666, `DEWEY/` 126, `WILL/` 3; no top-level packet |
| `outbox/` | 66 | 331,116 | 62 top-level (REQ packets and others), `processed/` 3 |
| `research/` | 4,755 | 125,745,934 | 267 subfolders, mostly dated session evidence (boot receipts, scans, closeouts) |
| `archive/` | 113 | 46,510,394 | dated retirements; `archive/sources/` 3 files, 36,917,046 B |
| `sources/` | 4 | 27,128,567 | three Trepp PDFs and one CBOE SKEW csv, committed |
| other | 11 | 121,207 | `handoff_BRENT/` 3, `handoff_RED/` 2, `proposals/` 3, `reading/` 1, `workbook/LEDGER_GLOB`, `.claude/settings.json` |

Key sizes: `CLAUDE.md` 26,730 B (138 lines) · `STATUS.md` 22,175 B (134 lines) · `MEMORY.md` 23,435 B (81 lines) · `LAST_COMPLETION.md` 14,123 B (97 lines) · `SESSION_LOG.md` 1,493,373 B · `MEMORY_PROMOTED.md` 149,550 B · `REGISTRY.tsv` 22,751 B (49 agent rows, 11 columns) · BCS 144,421 B (v0.37) · CHECKLIST 120,336 B (v0.58) · `walter_doctor.py` 154,456 B.

Design specs (one line each; title line read only): BOARD_CONSUMPTION_SPEC v0.37 (delivery and consumption, push §7) · SIGNAL_PROCESSING_CHECKLIST v0.58 (actions; not a whole boot read) · ROUTING_TABLE v0.53 and ROUTING_OVERLAYS v0.53 (boot step 6) · ROUTING_CARVEOUTS v0.53 (step 10.7) · THRESHOLD_SCAN v0.58 (step 6b) · FILTER_SPEC v0.11 · SIGNAL_FORMAT_SPEC v0.30 · OPERATOR_BRIEF_SPEC v0.4 · CLUSTER_TAXONOMY · BOOT_PROTOCOL (rationale companion) · STATE (version index) · SPEC_OWNERSHIP · EVENT_WINDOW_STATE (retired) · LIAISON_PLAYBOOK · X_BOOKMARKS_{ACCEPTANCE, SETUP_CARD, WORKFLOW} · NEWS_SWEEP_TARGETS · BOARD_INDEX_GENERATION_DESIGN (DRAFT v0.1) · FILTER_V3_REVIEW · DEEP_RESEARCH_FLAG_PROPOSAL · ROUTING_COVERAGE_PROPOSAL_2026-08-19 · OPENCLAW_CUTOVER_{PLAN, ROOT_PROME_SIGNOFF} · PHONE_{PART_A_CARD, SIGNAL_INGESTION} · PILOT_STEP_FORM_2026-09-06 · SCOUT_BUILD_PLAN · SIGNAL_INTAKE_TEMPLATE · V0_9_STACK · five AI_CAPEX_AXIS_CHECK files (7/16 to 11/11).

| Question | Read |
|---|---|
| Current state | STATUS:2 (Updated), STATUS:4-8 (BOTTOM LINE, two newest closeout paragraphs) |
| Duties, approvals, carries | LAST_COMPLETION (sole duty list, CLAUDE:23): RESUME, WILL_NEEDS, FOLLOW-UP, CLOSEOUT RECEIPT |
| Boot and closeout procedure | CLAUDE:37-109; rationale in BOOT_PROTOCOL by `[→ BP §n]` |
| Filter posture and kill strings | STATUS:102-128 |
| Routing rules | ROUTING_TABLE + ROUTING_OVERLAYS (whole at boot), CARVEOUTS on demand |
| Delivery truth | `routed/delivery_log.tsv` `written_state`, swept by `reconcile_delivery_log.py` |
| Durable rules learned | MEMORY § Findings (trigger index, one line each) |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | none | N/A for class: WALTER holds no thesis (Rule 1) | N/A |
| Convergence / scoring | ROUTING_OVERLAYS convergence and safety-net rows; CHECKLIST precedence | per-signal precedence FLASH / IMMEDIATE / PRIORITY / ROUTINE / INFO, `cluster_mediating` count (CLAUDE:96) | yes |
| Invalidation / exit | §3b below; Iran anchor re-verify trigger | dated re-verify clock plus event list | yes |
| Thresholds | reads owners' registries at 6b, scans at 6c; owns none except FLOOD_LINES rows written by owners; FILTER_SPEC pre-gate | THRESHOLD_SCAN v0.58, header-name reads (CLAUDE:47-48) | yes |
| Predictions | none | N/A: no PREDICTIONS file in the tree | N/A |
| Cross-agent routing | core product: BOARD card, route_log, per-recipient handoff and delivery row, doorbell for DARK ACTION owners | CLAUDE:85, :133-138; BCS §3.5 | yes |
| Telemetry / self-check | `walter_doctor.py` (31 CHECKS, 4 STATIC_CHECKS), `closeout_run.py`, `closeout_check.py`, `boot_basis_check.py`, `version_drift_check.py` | exit-code graded, scoped PASS | yes |

## 3b. Invalidation-surface inventory

WALTER is a Utility desk: it owns no thesis and no falsification trigger of its own. The surfaces below are routing guards and fire records the scanner may read; none kills a WALTER view.

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `anchors/IRAN_WAR.md` | forces re-verify before any Iran-cluster dispatch; stale anchor means route with `anchor_unverified_as_of` (CLAUDE:29) | IRAN_WAR:13 "NEXT FULL RE-VERIFY ~2026-12-07 (stamp fixed 11/30)"; last sweep IRAN_WAR:3 "FULL SWEEP 2026-11-30T00:45Z" | new dated `> **FULL SWEEP …**` or `> **ADDENDUM …**` block at the top |
| `registry/FALSIFICATION_FIRED_LOG.tsv` | record of RED-FT fires dispatched by WALTER; not current state (RED's registry is) | header line 3 "Last re-pull ATTEMPTED: 2026-11-06" | one TSV row per fire (6 rows; newest RED-FT-02 2026-10-19) |
| `registry/REG_THRESHOLDS_FIRED_LOG.tsv` | record of REG-T fires; not current state | header line 3 "Last re-pull ATTEMPTED: 2026-11-05" | one TSV row per fire (4 rows; newest REG-T-04 2026-11-24) |
| `design/FILTER_SPEC.md` review clock | v3 to v4 filter review | FILTER_SPEC:254 "a quarterly pulse (~Oct 4 2026)" | a new review doc; none found by my file-name search (section 7) |
| `design/EVENT_WINDOW_STATE.md` | none: retired 2026-10-31, final state CLOSED | EVENT_WINDOW_STATE:3 | N/A |

## 4. Deviations from standard

| Deviation | Verdict | Evidence |
|---|---|---|
| Charter commands are repository-root relative, but the root launch example starts a session in the desk directory | debt (declared, so a careful reader is safe; a bare run from the desk dir misses) | CLAUDE:11; root CLAUDE:15 |
| `SESSION_LOG.md` is the rotation sink for STATUS and has no cap; 1,493,373 B | equivalent (not a boot read), but nothing measures it | CLAUDE:99, :101 |
| LAST_COMPLETION, not STATUS, is the sole current duty and approval list | better: one duty home, STATUS links | CLAUDE:23; STATUS:37 |
| Fire logs are fire-only and say so in the first line | equivalent: limits declared above the data | FALSIFICATION_FIRED_LOG:1, :9 |
| Boot step IDs are stable, not execution order; retired steps keep their numbers | better: external citations survive | CLAUDE:11, :45, :50, :82 |
| READS attestation dated 2026-12-01 sits one boot change behind (step 7j changed 12/02) | debt, owed: PROME DOCKET line 1386 due 2026-12-03 | READS.tsv:177; DOCKET:1386 |
| About 64 MB of Trepp PDFs committed in `sources/` and `archive/sources/`; `.gitignore` has no `sources/` rule | debt (repository weight) | `.gitignore` lines 1-4; section 2 sizes |
| Boot often PARTIAL at first pass and completed later in session (latest 12/02 13:38 boot PARTIAL) | equivalent: PARTIAL stated with exact gaps as the charter requires | STATUS:6; CLAUDE:13 |
| Step 7e(h) title skim carries its own sunset: PROME drops it after December 14 if no card came from it | better: self-expiring rule | CLAUDE:64 |

Changed since the prior body: the charter cut (66,691 B to 26,730 B) moved rationale into BOOT_PROTOCOL; the push-authority conflict is closed (one rule, BCS §7).

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Evidence |
|---|---|---|
| 1 | Step IDs and qualified sub-labels (`12(e)`, `7e(a)`) are cited from outside; retired steps 5, 7b, 7c, 7e(f), 10 keep their lines ("never revive by deleting this line") | CLAUDE:11, :51, :65, :93, :95 |
| 2 | Closeout order is 13 before 12(b): REGISTRY refresh first, then NETWORK AWARENESS regenerates from it | CLAUDE:93, :97, :102 |
| 3 | STATUS keeps exactly one `## BOTTOM LINE`; the doctor's `status_bottom_line` check reads that anchor | CLAUDE:100; doctor CHECKS list |
| 4 | Rotation is verbatim to SESSION_LOG in the same commit; never summarize, never raise the cap | CLAUDE:101; STATUS:10-34 |
| 5 | `BOARD/INDEX.md` is generated by `gen_board_index.py`; never hand-edit | CLAUDE:85 |
| 6 | Recipient lanes are create-only; WALTER never touches a recipient's `processed/`; delivered is not consumed | CLAUDE:106, :109, :133 |
| 7 | `reconcile_delivery_log.py --apply` runs only after publication (delivered is defined against origin) | CLAUDE:109 |
| 8 | Research-Intake lane is read-only to WALTER; nothing pulls or writes it between scan start and mark | CLAUDE:56, :61 |
| 9 | Threshold registries are read by HEADER NAME, never by position | CLAUDE:47 |
| 10 | FLOOD_LINES rows are the owning desk's words; WALTER inserts unchanged | FLOOD_LINES:2 |
| 11 | BCS §3.5.5 "TWO CLOCKS, DELIBERATELY UNHARMONISED — do not fix" (override 90d vs revert 30d) | BCS:227 |
| 12 | BCS's fenced card template uses real `## ` headings (`## Kernel` at line 60): any `^## ` section map of BCS mis-parses | BCS:60-69 |
| 13 | Rule 13 doorbell: IN-FLIGHT never doorbells, UNKNOWN is not DARK; MESSAGING rule 6b is read, never restated | CLAUDE:15, :138 |

Old-profile items now dead: the EVENT_WINDOW_STATE shared-write item (file retired, CLAUDE:50); the `phone_seen.json` deviation (phone sweep retired, CLAUDE:65; no such file in `registry/`); "embedded auto-memory block is the canonical home of 7 slugs" (block now 4 bullets, no such claim, CLAUDE:115-120); the TERRY falsifier as a live armed gate (fired, revert executed 2026-08-26, BCS:199). Not re-verified: SIGNAL_INTAKE_TEMPLATE must not be archived (VIOLET and ORACLE still cite it, `git grep` at cutoff; the "must not" wording was not found in WALTER's files).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (`grep -P '^WALTER\t'`); Utility ladder in DAEDALUS `OPERATIONS.md`.

| Leg | What a grader reads |
|---|---|
| L0 charter | `CLAUDE.md` whole (138 lines) |
| L1 current state | STATUS:2 Updated line and STATUS:4-8 BOTTOM LINE |
| L2 records | `routed/route_log.tsv`, `routed/delivery_log.tsv`, `filtered/kill_log.tsv`; latest closeout receipt commit (`4fd424ecb3`) |
| L3 rubric applied | BOARD card frontmatter (precedence, owners); `registry/CORRECTIONS.tsv` R1 rows; doctor `dispatch_frontmatter` and `action_line_rule` checks |
| L4 consumed | recipients' `board_log.tsv` rows and owners' replies; `delivery_log.tsv` `written_state` |
| L5 clean closeouts, current | LAST_COMPLETION:58 CLOSEOUT RECEIPT; `research/<dated>/BOOT-RECEIPT.md` (28 at cutoff); Tier 2 closeouts `1f4d992c03`, `d462abf6c1`; charter steps 7g to 7j and 12 to 16 |
| L5 mechanical QC | N/A for class (ladder not re-read here) |

## 7. Open questions / comprehension gaps

- Did not read whole: BCS, CHECKLIST, ROUTING_TABLE, ROUTING_OVERLAYS, THRESHOLD_SCAN, BOOT_PROTOCOL, SIGNAL_FORMAT_SPEC, CARVEOUTS. Their contents are described from charter citations only.
- FILTER v4 review: the clock at FILTER_SPEC:254 elapsed about 2026-10-04; I found no v4 review file by name, but did not search research folders by content. Unverified either way.
- READS attestation: DOCKET:1386 says `reads_check.py` reads UNKNOWN for WALTER; I did not run it (rule: no scripts).
- Did not verify the doctor's run state, delivery counts (reader A's 155/155 is from commit `4fd424ecb3` subject only), or doorbell row counts.
- SESSION_LOG growth rate and whether any tool measures it: not checked beyond the charter.
- `outbox/` 62 top-level files: not read; how many REQ packets are unresolved past 14 days (step 9 alarm) is unknown.
- `handoff_BRENT/`, `handoff_RED/` relics still tracked; disposition not read.
- STATUS lines over about 600 characters were read only that far.
- Root CLAUDE:87 still lists WALTER as an auto-push exception per BCS §7, while BCS §7 now says WALTER pushes at every closeout "as other desks do". Consistent in effect; the root clause may be redundant (Will-gated text).
