# Agent Profile — MARCO

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `TRADE.md`, `thesis/THESIS.md`, `thesis/CHANGELOG.md`, `thesis/TIMELINE.md`, `thesis/PREDICTIONS.tsv` (header, state counts, every row's ID/state/timeframe), `thesis/PREREG_2026-07-31_floor_controlled_channel1.md`, `workbook/VX.tsv` (banner, SDL-01 row), `workbook/KB.tsv`, `workbook/FLOW.tsv`, `workbook/ML.tsv`, `workbook/MIGRATION_PROXIES.tsv`, `EXPECTED_SIGNALS.md`, `FIGURES.md` (head, lines 137–141, 258–262), `MAINTENANCE.md`, `NEXUS_BRIEF.md`, `SCRATCH.md`, `MEMORY.md`, `FINDINGS.md`, `COUPLINGS.md`, `DEFERRED.md`, `RESEARCH_STATUS.md`, `MARCO_SKELETON.md`, `docket/CATALYSTS.tsv`, docstrings of 8 `scripts/` files · only listed: `archive/`, `inbox/` (processed), `research/`, `domain/`, `baselines/`, `sub_agents/`, `handoffs/`, `outbox/`, `tools/`
**Staleness:** refresh when ANY fires — (1) the charter's `## ` section list changes; (2) the boot read set (STATUS, SCRATCH, MEMORY, plus the `boot.py` sweep) changes; (3) `TRADE.md` loses or replaces its `DECLARED FLAT` banner; (4) a file appears in or leaves `thesis/` (for example a `PREDICTIONS_ARCHIVE.md`) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && grep -n '^## ' AGENTS/MARCO/CLAUDE.md; grep -o -E '^[0-9]+\. \*\*(Read|Run) [^*]+' AGENTS/MARCO/CLAUDE.md; grep -m1 -o 'DECLARED FLAT[^.]*' AGENTS/MARCO/TRADE.md; ls AGENTS/MARCO/thesis/`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Population movement: international visitor flows, workforce displacement, internal migration; also remittances, border-city economics, citizen emigration | `CLAUDE.md:3`, `:166-175` |
| Class / status | Market, ROSTER active | `FLEET_MAP.tsv` MARCO row |
| Role in chain | Upstream population-movement evidence feeding REGINALD (FL CRE/bank), CARL (consumer), LABOR (workforce) | `CLAUDE.md:4` |
| Florida overlap | Overlaps CORAL by design; CORAL owns the whole-Florida frame, condo and Citizens cells; one reconciled number per shared metric | `CLAUDE.md:179`, `:229-230` |
| Thesis | v3.2, NARROWED; Canadian travel (Channel 2) is the highest-conviction channel; Channel 1 transmission undemonstrated | `thesis/THESIS.md:1`, `:5`, `:13` |
| Trade surface | DECLARED FLAT since 2026-10-10 with three registered re-arm conditions; TERRY builds any trade | `TRADE.md:3`, `:9-16` |
| Current session | s46, 2026-12-01; status 🟠 ELEVATED | `STATUS.md:2` |

## 2. File anatomy (cutoff `46bee4f26c`: 496 tracked files)

| Folder / file | Files | Bytes | Holds | Read when |
|---|---|---|---|---|
| `CLAUDE.md` | 1 | 32,531 | Charter: 8 sections (IDENTITY, SPAWN PROTOCOL, ROOMS, OUTPUT RULES, DOMAIN SCOPE, CROSS-AGENT SIGNALS, KEY THRESHOLDS, FILES) | every spawn |
| `STATUS.md` | 1 | 22,722 | Live state, 112 lines: BOTTOM LINE `:6-15`, SIGNAL DASHBOARD `:20`, PREDICTIONS `:53`, KEY DATES `:67`, UNRESOLVED `:91` | boot 1 |
| `SCRATCH.md` | 1 | 3,328 | Session handoff, overwritten each session | boot 2 |
| `MEMORY.md` | 1 | 24,160 | Desk-local durable learnings | boot 3 |
| `NEXUS_BRIEF.md` | 1 | 22,095 | Cross-agent brief for NEXUS; write-only | closeout 11 |
| `TRADE.md` | 1 | 6,470 | FLAT declaration, re-arm table, FROZEN Feb history | grading L4 |
| `FIGURES.md` | 1 | 52,302 | Load-bearing figure verification log incl. RETRACTED table | before research |
| `MAINTENANCE.md` | 1 | 30,870 | Stale-item punchlist | boot when idle |
| `EXPECTED_SIGNALS.md` | 1 | 12,680 | Absence-is-information tracker (1 active, ES-MARCO-06) | predictions-due |
| `COUPLINGS.md` / `DEFERRED.md` / `FINDINGS.md` / `RESEARCH_STATUS.md` | 4 | 26,162 | Edges, room deferrals, findings index, research index | closeout 9 / before research |
| `MARCO_SKELETON.md` | 1 | 16,506 | v1.0 thesis, superseded, historical | never |
| `board_log.tsv` | 1 | 33,178 | WALTER intake ledger (searched, not read whole) | boot intake |
| `thesis/` | 5 | 137,115 | THESIS, CHANGELOG, TIMELINE, PREDICTIONS.tsv, PREREG (floor-controlled test) | closeout 7, 12 |
| `workbook/` | 6 | 472,583 | VX (57 vectors, LIVE), KB (living), FLOW (LIVE), ML (FROZEN), MIGRATION_PROXIES, refresh log | closeout 8 |
| `docket/` | 2 | 36,956 | CATALYSTS.tsv (machine feed) + CALENDAR.md | closeout 9 |
| `scripts/` | 11 | 107,917 | Boot sweep and guards (below) | boot 4 |
| `tools/` | 8 | 74,841 | Fetchers: Banxico, BTS, H-2A, slaughter, StatCan, FL proxies, Google Trends | as needed |
| `baselines/` | 34 | 173,101 | Fetcher outputs, airport baselines | — |
| `domain/` | 59 | 806,019 | `sources/` research detail and `_archive/` (32 files: rotated STATUS blocks) | listed only |
| `research/` | 88 | 14,591,558 | Study outputs (largest: 10/25 stale-file sweep phase 2, capacity study) | listed only |
| `sub_agents/` | 26 | 149,888 | Five rooms: BORDER, HOUSING, MIGRATION, TOURISM, WORKFORCE | ROOMS protocol |
| `inbox/` | 225 | 721,001 | 4 live at cutoff (1 PROME WQ-800 ruling, 3 WALTER cards 12/02); rest processed | boot intake |
| `handoffs/`, `outbox/`, `archive/`, `user_input/`, `registry/` | 17 | 210,277 | Legacy handoffs 005–008, old outbox packets (latest 09-02), backups, corrections receipts | listed only |

Scripts: `boot.py` orchestrates `catalyst_countdown.py`, `predictions_due.py`, `staleness.py`, root `ledger_staleness.py`, `version_drift_check.py`, `tsvutil_selftest.py` (`scripts/boot.py:54`, `:60`, `:68`). `fl_diagnostic_score.py` and `floor_controlled_test.py` serve the completed July 31 pre-registered test and are not in the charter FILES table.

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Current judgment | `STATUS.md:6-15` | `## BOTTOM LINE (the desk's judgment now …)`, 9 bullets | Yes; heading date stale (see §4) |
| Thesis structure | `thesis/THESIS.md` | Five channel sections with conviction in the heading (`:13`, `:23`, `:33`, `:41`, `:49`); versions in `thesis/CHANGELOG.md` | Yes |
| Convergence / scoring | `workbook/VX.tsv` | 57 vectors with per-row ▶ dated status prefixes and bands; no §2 "Independence" handle (0 hits in VX and STATUS) | Yes, local form |
| Invalidation / exit | `thesis/THESIS.md:59-76` (bannered historical) plus per-vector pre-registrations in VX (e.g. SDL-01 `:130`) | Live kill tests sit in VX rows and the predictions ledger, not in a current exit section | Partly; see §4 |
| Thresholds | `CLAUDE.md:223-230` KEY THRESHOLDS; send table `:187-195`; airport trigger block `:197-214` | Thresholds table points to STATUS/CORAL for current values | Yes |
| Predictions | `thesis/PREDICTIONS.tsv` (20 rows: CONFIRMED 7, RESOLVED 6, MISS 2, OPEN 5); STATUS active table `:53-63` | Pred_ID MAR-nn; as-made vs walked confidence noted in Confidence cell | Yes |
| Cross-agent routing | `CLAUDE.md:81` (signals via WALTER, packets direct); `STATUS.md:87` points to `NEXUS_BRIEF.md` SENDING table | Packets to TERRY and CORAL in period | Yes |
| Trade | `TRADE.md:3-16` | DECLARED FLAT + re-arm table + "not triggers on their own" list | Yes (flat branch) |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/VX.tsv:130` (VX-MARCO-SDL-01) | Nov CPS foreign-born LF: decline <250K or increase ⇒ THESIS review of Channel 1 "ongoing outflow" → "completed level shift"; decline ≥250K ⇒ no change | "PRE-REGISTERED 2026-10-14, before November exists" | Row gets a new ▶ dated prefix; thesis change logged in `thesis/CHANGELOG.md` |
| `thesis/PREDICTIONS.tsv` | Each MAR row resolves its own claim; 5 OPEN (MAR-12, -14, -24, -29, -31) | No banner; per-row `Date_Made` and Timeframe "resolver = …" | `Status` = CONFIRMED / MISS / RESOLVED, `Date_Resolved`, `Outcome` cells |
| `TRADE.md:9-16` | Three re-arm conditions flip FLAT → packet TERRY (and REGINALD/CORAL/PROME) | "DECLARED FLAT — 2026-10-10" (`:3`) | Packet to TERRY; TRADE banner would change |
| `CLAUDE.md:197-214` airport triggers | All-three-FL-airports and MIA-2-consecutive send rules; carrier adjustment retires at the June-2027 print | "re-specified 2026-09-19" (`:197`) | Packet per send table `:191-195`; STATUS dashboard row says MET |
| `EXPECTED_SIGNALS.md:13` (ES-MARCO-06) | FL domestic migration turns negative by Dec 2026 | "**Last refreshed:** 2026-10-25" (`:5`) | Row moves to Resolved table with APPEARED / DID_NOT_APPEAR |
| `thesis/THESIS.md:63-76` | v1.0 invalidation conditions and Channel-1 kill conditions | Bannered historical at `:59`; table dated "Status 2026-05-31" | Historical only; the scanner should treat it as not current |

`thesis/PREREG_2026-07-31_floor_controlled_channel1.md` is a completed test (one of three nulls behind v3.0, `thesis/THESIS.md:19`); not a live surface.

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| Charter says NEXUS_BRIEF write-back is mandatory every session, even no-change; the desk practises "rewrite only on change" while it holds the WQ-678 / WQ-712 charter lines, waiting on Will's own word | `CLAUDE.md:57` vs `STATUS.md:96` | Debt: two live instructions disagree |
| BOTTOM LINE heading says "reviewed10/25" while bullets carry 12/01 content; the 12/01 Channel-1 bullet ("both … lean outflow stopped") sits above the older "SPLIT" bullet and the UNRESOLVED row still says SPLIT | `STATUS.md:6`, `:8`, `:9`, `:99` | Debt |
| Glued words and numbers across THESIS prose (not only line 17) and in STATUS | `thesis/THESIS.md:15`, `:17`, `:25`; `STATUS.md:6`, `:15` | Debt against root Output Canon |
| Thesis exit section is bannered historical; live falsification lives in VX pre-registrations and the predictions ledger | `thesis/THESIS.md:59-61` | Equivalent, but a reader of THESIS alone finds no current exit rule |
| Charter calls `thesis/PREDICTIONS_ARCHIVE.md` a remaining maturity gap; it is not a ladder leg | `CLAUDE.md:64` | Stale self-description |
| Charter identity and thresholds carry dated figures (Canadian −28%, FL 93% collapse, 22,517) | `CLAUDE.md:12`, `:227` | Minor debt; STATUS is canonical |
| Charter caps STATUS at 250 lines; the binding limit is the root 32,550 B read cap (STATUS 22,722 B, 112 lines) | `CLAUDE.md:159` | Equivalent while under both |
| Desk-local `MEMORY.md` boot tier and five ROOMS sub-agents | `CLAUDE.md:25`, `:104-151` | Better (rich local form) |

## 5. Load-bearing context / DO NOT TOUCH

| Item | Why | Evidence |
|---|---|---|
| `workbook/ML.tsv` is FROZEN; never run a full `scripts/ml_to_kb.py` regen | It writes KB in mode `'w'` and would wipe hand-added KB rows | `CLAUDE.md:266`; `workbook/ML.tsv:1` |
| Parse workbook TSVs only with `scripts/tsvutil.py`; VX and FLOW carry two-clock banners | `readline()` / `next(f)` fail silently on bannered files | `CLAUDE.md:258`, `:264`; `workbook/VX.tsv:3`; `workbook/FLOW.tsv:2` |
| VX banner date is the oldest live row's date, not the last edit | Moving it on a single refresh would certify 56 unrefreshed rows | `CLAUDE.md:264`; `workbook/VX.tsv:5` |
| `tools/bts_airport_pull.py --out` is mandatory for carrier-filtered pulls | Without it the tool overwrote the all-carrier baseline (exit 0) | `CLAUDE.md:203` |
| MIA trigger grades on Miami-Dade's own report; Spirit adjustment retires at the June-2027 print | Will-ruled basis; an adjustment kept past its cause biases the trigger | `CLAUDE.md:206`, `:208` |
| `floor_controlled_test.py` strata and thresholds are pre-registered | Script only measures; editing breaks the record | `scripts/floor_controlled_test.py:4-5` |
| `FIGURES.md` is a log; owner wins; RETRACTED rows stay beside replacements | One source of truth per metric | `CLAUDE.md:251`; `FIGURES.md:260` |
| CORAL owns FL condo and Citizens cells; MARCO cites CORAL's dated figure | Shared-metric rule | `CLAUDE.md:229-230`; `STATUS.md:27` |
| MIGRATION_PROXIES never restate the canonical migration level | Different bases | `CLAUDE.md:268` |
| Do not edit MARCO's charter for WQ-678 / WQ-712 on an agent message | Desk holds them for Will's own word | `STATUS.md:96` |

Old-profile items: **still true** — `ledger_staleness` wired in `boot.py:54`; ML.tsv FROZEN banner at `:1`; VX declares `STATE: LIVE` at `:1`; predictions archive is not a ladder leg; §2 Independence handles absent (0 hits). **Dead** — "no labelled BOTTOM LINE" (now `STATUS.md:6`); "FIGURES.md:77 presents +411K as the figure" (now same-vintage −37.0% at `FIGURES.md:139`); "L5 zero YEYOU flags WAIVED" (N/A under WQ-181 ②); "L4 (H)" (map now L4 / M).

## 6. Maturity snapshot (where a grader reads; grade lives in `FLEET_MAP.tsv`)

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` sections; directory tree §2 |
| L1 current judgment | `STATUS.md:2`, `:6-15` |
| L2 structured record accruing | `workbook/VX.tsv`, `workbook/KB.tsv` new row IDs, `FIGURES.md:5` last pass |
| L3 convergence matrix | `workbook/VX.tsv` rows and ▶ prefixes |
| L3 exit rules | `thesis/THESIS.md:59-76` (historical) plus VX pre-registrations (`:130`) |
| L3 predictions resolving | `thesis/PREDICTIONS.tsv` Status / Date_Resolved; `STATUS.md:57` |
| L3 dated falsification | §3b surfaces |
| L4 trade surface | `TRADE.md:3-16` |
| L4 signals flowing | `STATUS.md:87`, `NEXUS_BRIEF.md`, recipients' `inbox/processed/` |
| L5 clean closeouts, current | `STATUS.md:2-4`, `SCRATCH.md:1-2`, git log of `AGENTS/MARCO/` |
| L5 mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

- Will's item for the two charter lines is row 773 at `PROME/WILL_QUEUE.md:56` at the cutoff (the row is written `| 773 |`, so a grep for `WQ-773` misses it). Verified by DAEDALUS at install.
- Whether the four WILL_NEEDS questions (`STATUS.md:95`) are registered at PROME: not checked.
- `MEMORY.md`, `NEXUS_BRIEF.md`, `MAINTENANCE.md`, `docket/CALENDAR.md` and `COUPLINGS.md` read by head only; their internal currency is not verified.
- VX rows not read one by one beyond SDL-01 and the banner; KB not read beyond header and counts.
- The Citizens STATUS-vs-VX vintage split from the old profile: not re-checked.
- Root scripts named by the charter (`brief_pin_check.py`, `read_cap_check.py`, `corrections_boot_check.py`) not read.
