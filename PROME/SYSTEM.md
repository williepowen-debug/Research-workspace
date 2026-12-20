# Prome System Map
**Created:** 2026-05-08 21:28 ET · **Updated:** 2026-12-03 (spine audit 22: Architecture Note 1's 280 wording corrected to the WQ-363 letter; the 2026-08-03 note below, '[>280, <260×2closes]', is history). Prior: 2026-11-07 (design-doc row only). Prior: 2026-11-04 (Will-directed cleanup: mixed-runtime wording and the generated calendar's `state/CALENDAR.md` home corrected; no architecture or policy change). Prior: 2026-10-29 21:36 ET (spine audit #18: Telegram retirement, VIOLET packet path; body rows dated in place 10/16–10/23). Prior: 2026-10-02 (spine audit #15 — stamp reconcile: covers the un-stamped 9/11 STATUS/STATUS_HISTORY rows (WQ-233), 9/12 runner-row BLOCKING + SCRATCH cadence (WQ-240), 9/20–9/23 prome_gate row edits; plus tonight: HY-watch mirror row RE-HOMED, `AGENTS.md` boot-read row re-worded, Forward-catalyst row registers HEARTBEAT's row-cited near-dates line as a declared VIEW). Prior: 2026-09-09 (dashboard projection and management-source ownership registered). Prior: 2026-09-06 (spine-audit #12 declared residue CLEARED — stamp · the 8/9 census line now carries its dated-record note · Note-3 root `CLAUDE.md:30` line cite → section cite · fire-ledger `GATES.tsv` row added to the Mirror Map · runner/skills layer row added to the boot table · PROME tools row added to Tools/Data incl. `spawn_list.py` [WQ-184 L1]; this stamp also covers the 8/27 C8 Gate-C row and the 8/29 WQ-120/WQ-121 mirror edits that rode under the 8/22 stamp). Prior: 2026-08-22 (stamp reconcile, audit #10 — the 8/16 FORGE/timing row re-sync rode under the 8/09 stamp; covered). Prior: 2026-08-09 (architecture second wave + deletion pass, Will-approved batch — scope manifest: T1-a census-executed record added under the Mirror Map · filing-watch row TOMBSTONED + cron-scripts trash note [FORGE audit M2/M3] · nothing else touched; FORGE corpus banners + education/auction-data archive moves live in FORGE itself.) Prior: 2026-08-03 EVE (spine-audit #7: Note-3 hardcoded "reconcile 7/20" STRIPPED — 2 reconciles stale AND the PAT-068 restated-vintage class root canon killed 7/30, while line 167 had already been corrected; RESEARCH-INTAKE table row synced to Note 4 [consumer wiring DONE 7/2, row said "open follow-up" for a month]; HY band wording aligned to config.py/KILL_MEMO [>280, <260×2closes]. Stamp note: body edits 7/28 [FLEET_SCAN retirement, generate-at-n≥3] and 7/30 [WILL_QUEUE mirror row, FORGE caveat] rode under the 7/11 stamp — covered now.) Prior: 2026-07-11 (spine-audit minors: stamp caught up — mirror-map rows carried 7/6 edits under the 7/01 stamp; auto-memory link wording symlink→hardlink [`[[finding_automem_hardlink_inplace_edit]]`]; scrub-plan pointer PROME-prefixed). Prior: 2026-07-01 (hygiene trim: dead `dashboard/server.py` row cut; OpenClaw spawn-prohibition → teams-mode reality; serial-multi-machine phrasing; HY-watch → intake-lane primary; FSK example marked historical; FORGE/STATUS caveat re-based). Prior: 2026-06-26 surgical refresh.
**Owner:** Prome  
**Purpose:** Current architecture map for Prome’s operating system — what each file owns, what to trust, and where future Prome should look first.

---

## North Star

Prome’s system exists to turn public-data research into disciplined decisions without losing context, duplicating facts, or making ad hoc calls under pressure.

Core rule:

> Put facts in the owner file. Other files should point to it, not copy it.

---

## Boot Trust Stack

### Auto-loaded each session (Claude Code)

| File | Trust | Role |
|---|---|---|
| `CLAUDE.md` (root + `PROME/`) | High | Repo + PROME operating rules — the only docs Claude Code genuinely auto-injects. |
| `MEMORY.md` (auto-memory index — lives in-repo at `memory/auto/`; `~/.claude/.../memory/` is a **directory symlink** to it, so normal Write/Edit tools are safe — `[[finding_automem_hardlink_inplace_edit]]` [superseded-hardlink slug, current model inside]) | High for curated lessons; check freshness | Operating lessons / findings / feedback index — the genuinely-injected memory layer. |

*(`AGENTS.md` + `USER.md` are **explicit boot-reads**, not injected — see the next table. `SOUL.md` + `IDENTITY.md` were deleted root-level in the 2026-06-30 public-prep cleanup.)*

> ⚠️ **`HEARTBEAT.md` is NOT injected (OpenClaw vestige).** It was auto-loaded under the always-on VPS model; in Claude Code it is NOT in PROME's boot context — PROME must explicitly `Read` it. It is a **PROME-facing regime memo only**: PROME writes it, PROME reads it. Domain agents (incl. NEXUS) do **not** boot-read it (verified 2026-06-27: 19/20 agent CLAUDE.md had zero HEARTBEAT references — ⚠️ a ~20-agent-era census; the 2026-07 cohort [WATT/VULCAN/MIDAS/OSPREY/FALCON/HOMER/WAL] was never censused. The rule stands by design, but re-verify the count before citing it as evidence — flagged 8/9, audit #8). See `BOOT.md`'s market-data freshness gate.

### Read at boot / when resuming

| File | Cadence | Role |
|---|---|---|
| `docs/GIT_WORKTREE_PROCEDURES.md` | EXPLICIT read at the named Git action (NOT injected — moved out of the auto-loaded table 2026-10-23, harness audit #3 P03) | Canonical continuation of root Git Protocol: read its Before committing or Before pulling section before that action; the full home of the pathspec / amend / reset recipes (root states the `git add .` / `git add -A` ban itself); authority remains at root. |
| `USER.md` | Each fresh session (stable) | Will's operator model — communication/thinking style, edge, psychology. The operator manual for Will-facing work. |
| `AGENTS.md` | When roster/routing relevant | NAVIGATION surface: operating model, transmission-chain pointers, coordination/authority. Roster canon = `PROME/ROSTER.md`; topology canon = `AGENTS/_NETWORK.md` (root: it wins on disagreement). |
| `PROME/BOOT.md` | Maintained | Boot sequence + protocol reminders (trust/ownership map lives here). |
| `PROME/.claude/skills/*` (`/boot` `/closeout` `/reconcile` `/coldread` `/spineaudit`) + `.claude/agents/*` (`anvil` `argus` `coldreader` `desk`) — root copies identical, `prome_gate` parity check **BLOCKING since 2026-09-11** (external review; this row said "advisory" until spine audit #13, 2026-09-12) | Runners, invoked | The EXECUTION layer over the manuals: a skill owns sequence + commands and points back; `BOOT.md`/`CLOSEOUT.md` own rules + reasons (layering rule, `PROME/CLAUDE.md` Boot step 2 — a rule only in a skill is a defect, a manual step absent from its runner is a defect). `/reconcile` is its own home (no manual). *(Row added 9/6, audit #12: the layer existed since 8/29 with no row here.)* |
| `PROME/HANDOFF.md` | Never (retired stub, WQ-658 A, 2026-11-09) | Kept so old links resolve; continuity is the NOW page plus the daily note. |
| `PROME/SCRATCH.md` | Targeted update at every closeout tier (WQ-240, `CLOSEOUT.md`; explicit no-op when nothing changed — never a mandated full rewrite) | The NOW page (WQ-658 A, 2026-11-09): next actions, dependencies, open decisions (generated), this session's limits, all by reference to ledger rows. The operator card is retired; positions are FORGE's. |
| `PROME/state/CALENDAR.md` | Generated at BOOT step 2 and at every closeout (CLOSEOUT step 1), `scripts/docket_view.py --write`; never freshness-checked since WQ-578 batch 2 (rc=2 = a malformed DOCKET row) | The forward-catalyst calendar — a generated view of `DOCKET.tsv` (21-day window, OVERDUE and undated lines). Moved out of SCRATCH 2026-10-20 on Will's word; never hand-edited. |
| `PROME/STATUS.md` | Surgical at closeout | **Current state ONLY (WQ-233, Will 2026-09-11):** the scoped PROME queue, owner lanes, restrictions, live surfaces, the spine-audit date, completion-evidence notes. **Not session accounts.** |
| `PROME/archive/STATUS_HISTORY.md` | Appended when STATUS sheds superseded current-state material | The history deported from STATUS: session recaps, prior `Updated:` stamps, rotation inventories, spine-audit findings, ownership provenance, Rules-of-Engagement originals. **NOT a boot read** — opened only to reconstruct how a state was reached. |
| `PROME/ACTIVE_DECISIONS.md` | Surgical when a decision moves | Non-terminal decision safety index. |
| `PROME/FLEET_SCAN.md` | **Superseded snapshot — do not rebuild** | Historical only (its own banner). Fleet stale-state/maturity is **DAEDALUS territory**: `PROME/ROSTER.md` (classification) + `AGENTS/DAEDALUS/FLEET_MAP.tsv` (maturity/state). *(Rebuild advertisement retired 7/28 — DAEDALUS objection, PROME-ratified: a vestigial design doc is the re-entry path for a duplicate surface.)* |
| `KERNELS.md` | On-demand reference | Durable cross-domain market mechanisms + research principles — no live levels, positions, roster or tool config (re-shaped 8/29 WQ-129; topology lives at `AGENTS.md` / `AGENTS/_NETWORK.md`; renamed from root `MEMORY.md` 6/30; not injected). |
| `memory/YYYY-MM-DD.md` | On-demand (daily log) | Daily session activity detail; not root-memory insight. |

### Canonical → Mirrors map

*(Added 2026-07-01, seeded from the 24-file audit. When a **canonical** doc changes, walk its row and verify each mirror before commit — CLOSEOUT Chunk-3 trigger. Canonical wins on drift (`[[finding_doc_mirror_consistency_check]]`). The weekly spine audit (`PROME/tools/spine_audit.workflow.js`) checks the same rows as the catch-all.)*

> **Generate-at-n≥3 rule (adopted 2026-07-28, Will-approved — DAEDALUS T1-c):** any hand-maintained mirror row that has rotted **3×** gets **generated from its source or reduced to a countless pointer** — hand-mirroring has empirically failed for that row class; stop re-committing to it. First application: the STATUS.md HEARTBEAT base/amendment-count rows (rotted at 3 consecutive re-bases → countless pointers, 7/28).
> **Mechanized walk:** `python3 scripts/consumer_check.py --mirror-map --old <OLD-TOKEN>` scans existing files whose paths appear in backticks with supported suffixes (`.md`, `.tsv`, `.csv`, `.py`, `.txt`) in this table section, plus PROME surfaces selected by its suffix/exclusion filters and the root `CLAUDE.md`, `HEARTBEAT.md`, and `AGENTS.md` (parsed at runtime; the tool carries no copy of the mirror list). Run it on any canon/threshold change *(adopted 2026-07-28, Will-approved — DAEDALUS T1-b; born from the 7/28 PORTFOLIO miss, where the publisher checked its consumers and not itself).*
> **Census axis (for the 8/6-8/9 pass):** classify each mirror **declared-view-with-canonical-wins-rule** (SCRATCH operator card, HEARTBEAT Near-Gates — correct design, keep) vs **silent duplicate** (the debt class — every rot incident of 2026-07 was one). The census hunts the second class.
> **★ Census EXECUTED 2026-08-09 (T1-a, Will-approved batch).** Declared-view class, KEEP: SCRATCH operator card · HEARTBEAT §Thresholds/Near-Gates · WILL_QUEUE views in SCRATCH/HANDOFF · GIT_COORDINATION cookbook (owner of recipes, not a mirror) · root `CLAUDE.md:26` roster line (named Will-gated mirror, reconciled 8/5). Silent-duplicate class found → demoted same day: CLOSEOUT Chunk-4 git prose (pruned to command-block + root pointer — root canon is auto-injected, the restatement could only drift) · CLOSEOUT File-ownership table (merged into the Write-Back Contract — same table twice) · BOOT Non-Negotiables non-ff paragraph (demoted to pointer; its restated copy had rotted once already, re-based 8/3). Generate-class: none new (STATUS amendment count already converted 7/28). No other silent duplicates found in the Map's mirror lists. *(9/6, audit #12: this census is a DATED RECORD — its KEEP list has since moved on: HEARTBEAT Near-Gates RETIRED 8/29 [WQ-121]; the root roster line REMOVED 8/29 [WQ-120]; the SCRATCH calendar GENERATED since 9/3 [`docket_view.py`]; the SCRATCH Pending-Will copy generated by 9/11 [WQ-185 ②, DOCKET L296]; HANDOFF's 'Open for Will' = dated history, never a view. The class ruling stands; the list does not.)*

| Canonical fact | Canonical home | Known mirrors (verify on canon change) |
|---|---|---|
| Gate C Kernel custody / carve-out ④ (PROME sole acceptance custodian; additions-only paths; desk submission carve-out) | root `CLAUDE.md` Git Protocol ④ + custody ¶ (reconciled 8/27 C8) | `PROME/GIT_COORDINATION.md` (carve-out ④) · `PROME/AUTONOMY.md` · `PROME/CLOSEOUT.md` § The routine step 10 · `KERNEL/` runbooks |
| Root-canon provenance (incidents, dates, counts behind every root rule) | `docs/CANON_PROVENANCE.md` (keyed `key:` + `root-anchor:` per block; anchors must survive verbatim in root) | root `CLAUDE.md` header pointer · `PROME/CLOSEOUT.md` (canon-change trigger) |
| Git/push protocol (pathspec, auto-push, non-ff=routine, repo-root cwd) | root `CLAUDE.md` Git Protocol | `PROME/CLAUDE.md` (git-default ¶) · `PROME/BOOT.md` (non-negotiables) · `PROME/GIT_COORDINATION.md` (cookbook + Push Discipline) · `PROME/CLOSEOUT.md` (§ The routine step 10) · `PROME/AUTONOMY.md` (header note) · auto-memory `feedback_defer_push_coordinate` |
| Machine model (serial multi-machine, desktop ⇄ laptop) | root `CLAUDE.md` + `PROME/MACHINE_LOCAL.md` | `PROME/CLAUDE.md` (identity) · `SYSTEM.md` (Prome Runtime) · `ORCHESTRAL_LAYER_DESIGN.md` (open-questions bullet) · `PROME/public-prep/HISTORY_SCRUB_PLAN.md` (safety rail 5) |
| HY-watch mechanism (intake lane primary, desktop timer redundancy) | `ACTIVE_DECISIONS.md` RESEARCH-INTAKE row + the intake repo (`collect.yml`, `fetch_fred.py`) — **RE-HOMED 2026-10-02 (audit #15): HEARTBEAT §Thresholds is the GATES fire-ledger view and carries no mechanism text; STATUS's Core State row is gone since WQ-233** | `SYSTEM.md` (Architecture Note 1) · `PROME/MACHINE_LOCAL.md` (the liquid-hy-watch timer row) · `ACTIVE_DECISIONS.md` (Post-FOMC row) · bank-put proposal §F |
| Position truth (off-repo Will/broker; FORGE = stale mirror) | root `CLAUDE.md` + `FORGE/STATUS.md` banner | `SYSTEM.md` (Freshness Discipline + Note 3) · `ACTIVE_DECISIONS.md` (Current Mode) · `action-cards/TEMPLATE.md` (header) · bank-put proposal (inputs line) |
| Roster / classification | `PROME/ROSTER.md` | root `CLAUDE.md` (pointer only since 8/29 WQ-120 — the re-listed roster was removed) · `AGENTS.md` (navigation/topology and pointer to ROSTER, not a classification mirror) · `README.md` · `AGENTS/_INDEX.md` + `_NETWORK.md` *(skills/walter mirror retired — dir archived 7/6 → `archive/skills-openclaw/`)* |
| Forward catalyst dates | **`PROME/DOCKET.tsv`** | `state/CALENDAR.md` (generated calendar view, 2026-10-20) · ~~`HEARTBEAT.md` (Near Gates)~~ **mirror RETIRED 2026-08-29 (WQ-121 eighth re-base: the section is gone; HEARTBEAT is pointer-only for dates — RAV caught this row still listing it, 8/29 PM)** · `HEARTBEAT.md` §Thresholds near-dates line (Sat→Tue) **registered 2026-10-02 as a declared VIEW — every date row-cited (L###), DOCKET wins on drift (audit #15)** · ~~`STATUS.md` (Next Best Action docket line)~~ **mirror RETIRED 2026-08-08 — that section is frozen to a pointer banner (Will-ruled); it carries no catalyst dates and must not be re-added as a mirror** · fire-time artifacts (checked on demand by `scripts/firetime_check.py`; boot scan retired 2026-10-31, WQ-578) |
| Fire-ledger (action-gate states · review dates · consumers; rules in `GATES_README.md`) | **`PROME/GATES.tsv`** *(row added 9/6, audit #12 — the ledger had no Mirror-Map row while four surfaces cite its cells)* | `HEARTBEAT.md` §Thresholds (declared view — consequents never inlined, lead tokens only) · `ACTIVE_DECISIONS.md` (TERRY row's sibling-card states, pointered 9/1) · shared parser consumers (read the lead token); Fleet-Ops/Helm HTML mirrors are retired and not regenerated (WQ-452/461) · owners' STATUS/cards hold the LETTERS (`definition_surface`), never this ledger |
| Will's open items (operator queue) | **`PROME/WILL_QUEUE.md`** *(added 2026-07-30 at birth — DAEDALUS W6: register the mirror in the existing walk, never build a new grep)* | `SCRATCH.md` (the NOW page's `Pending Will` line — **GENERATED since 2026-09-06 by `PROME/tools/willq_view.py --write` between WILLQ-VIEW markers, regenerated after every queue write and at closeout (the gate's drift check retired 2026-10-31, WQ-578 batch 2); WQ-185 ②, the docket_view class — no hand copy remains**) · any agent packet restating a Pending-Will list (regrow class — repoint to the queue on sight) |
| Dashboard amendment and position-management projections | `HEARTBEAT.md` (projection companion RETIRED 10/16, WQ-452); `FORGE/STATUS.md` + `FORGE/position_management.tsv` (contract in `FORGE/DASHBOARD.md`) | `desk_attention.py` and shared source parsers remain available; Helm projection/rendering is RETIRED (WQ-461, 2026-10-19). Historical hashes establish source synchronization, not a market refresh or independent authority. |
| Trigger bands / levels | `FORGE/tools/market-data/config.py` + `AGENTS/LIQUID/workbook/KILL_MEMO_HY_OAS_260.md` + intake-lane alerts | `HEARTBEAT.md` §Thresholds · fire-time artifacts *(skills/walter trigger-table mirror retired — archived 7/6)* |

---

## Prome Runtime

Prome runs in the actual supported runtime on Will’s current box — **one identity, one machine *at a time* (serial multi-machine, desktop ⇄ laptop — `PROME/MACHINE_LOCAL.md`), shared files as source of truth.** Runtime, provider and available tools are established at boot rather than assumed from a launch label. (Historically Prome also ran an always-on OpenClaw/VPS surface; that platform was cut 2026-06-26 — see `AGENTS/WALTER/design/OPENCLAW_CUTOVER_PLAN.md`.)

Prome owns both halves of the work:

- **Will-facing:** conversational synthesis and check-ins (in the PROME window; Telegram RETIRED 2026-10-27, Will), trade/portfolio decision prompts and approval rails, agent routing, proposal ranking, the “what changed / why it matters / what to do” framing.
- **Repo-native:** operating docs and system maps, tools/dashboards/scripts and verification gates, agent-folder audits and inbox/task packets, action-card scaffolds, handoffs.

Constant constraints: does **not** execute trades or external sends without Will approval, and does **not** fork memory into a private truth layer.

### Shared state / handoff

Primary shared files:

- `PROME/BOOT.md` — boot sequence and ownership map.
- `PROME/SYSTEM.md` — architecture map and trust layer.
- `PROME/SCRATCH.md` (the NOW page) and `memory/YYYY-MM-DD.md` — current state and session continuity (`PROME/HANDOFF.md` is a retired stub).
- `PROME/STATUS.md`, `PROME/ACTIVE_DECISIONS.md`, `HEARTBEAT.md`, auto-memory `MEMORY.md` (index; the old root `MEMORY.md` is now `KERNELS.md`) — current-state and long-term context per their own rules.

Split-brain prevention: put facts in owner files and reference them elsewhere; keep `PROME/SCRATCH.md` (the NOW page) current for the next entry point and write the session account in `memory/YYYY-MM-DD.md`; `PROME/HANDOFF.md` is a retired stub.

Boot from `PROME/CLAUDE.md` (the bootstrap). Status: **operational** — persistent operating loop live since mid-May; original bootstrap PLAN/TASKS + the old `CLAUDE_CODE_PROME.md` manual archived to `PROME/archive/`.

---

## Decision-Support Layer (original design)

The original lightweight decision-artifact pattern. Live trade construction/risk now runs through **TERRY** (`AGENTS/TERRY/`, incl. the fire-card template + `grade_print.py`) and **FORGE**; the cards below (FSK_MAY11 etc.) are historical examples of the pattern.

```text
Event Pre-Build
→ Position Snapshot
→ Action Card
→ Live Event Read
→ Decision Log
→ HEARTBEAT update
```

| File / directory | Owner | Role |
|---|---|---|
| `PROME/archive/DECISION_FLOW.md` | Prome | Architecture/spec for the decision workflow *(archived 2026-06-30)*. |
| `PROME/action-cards/` | Prome | Event-specific branch-to-action cards. Temporary/current decision artifacts. |
| `PROME/archive/action-cards/FSK_MAY11_ACTION_CARD.md` | Prome | First concrete action card; maps FSK branches to allowed/forbidden actions. |
| `PROME/archive/TRADE_DECISIONS.md` | Prome | Historical log of Will’s trade/portfolio decisions *(archived 2026-06-30; live truth = FORGE/TERRY + broker)*. |
| `HEARTBEAT.md` | Prome/root | Current-state pointer layer. Should reference action cards, not contain full action logic. |

Design principle:

- Domain files classify events.
- Position files describe exposure.
- Action cards map event branches to allowed actions.
- Decision logs record what Will actually decided.
- HEARTBEAT orients future Prome.

---

## Domain / Research Layer

| Area | Owner | Role |
|---|---|---|
| `AGENTS/<NAME>/STATUS.md` | Domain agent | Agent current state, domain facts, pending work. |
| `AGENTS/<NAME>/domain/` | Domain agent | Durable domain research and frameworks. |
| `AGENTS/<NAME>/domain/sources/*_PREBUILD_*.md` | Domain agent / Prome when preparing catalyst | Event pre-builds with thresholds and read order. |
| `AGENTS/<NAME>/inbox/` | Domain signal routing | Incoming signals, should be triaged/processed. |
| `FORGE/research/` | Prome / domain-dependent | Thesis research outside a single agent. |
| `FORGE/timing/` | Prome / timing thesis | **FROZEN 2026-08-09** (banner in `FORGE/timing/README.md`; root `CLAUDE.md` Key Directories row concurs) — historical timing/convergence corpus; cite as history, never current. *(Row re-synced 8/16 audit #9 — it had described the corpus as live.)* |

Historical example of the ownership split (FSK May-11 event; card archived):

- `AGENTS/BROCK/domain/sources/FSK_PREBUILD_MAY11.md` owned the event framework.
- `PROME/archive/action-cards/FSK_MAY11_ACTION_CARD.md` owned the portfolio/action mapping.

---

## Operational / Orchestration Layer

| File / directory | Role | Trust note |
|---|---|---|
| `PROME/AUTONOMY.md` | What Prome can do freely vs must propose/ask. | Use before ambiguous autonomy calls. |
| `PROME/COMPLETION_SPEC.md` | Required sub-agent completion format. | Use for spawns. |
| `PROME/ORCHESTRAL_LAYER_DESIGN.md` | Design history; its § Revival-proxy v3 brief spec stays live. | Use when reviving a stale desk. Choosing work → `PROME/BOOT.md` steps 8 and 9. |
| `PROME/ACTIVE_DECISIONS.md` | Open non-terminal decisions / Will blockers. | Check before proposing new decisions. |
| `PROME/FLEET_SCAN.md` | Superseded historical snapshot — never rebuild. | Fleet/agent audit → `PROME/ROSTER.md` + `AGENTS/DAEDALUS/FLEET_MAP.tsv` (DAEDALUS-owned). |
| `PROME/archive/TOSCANINI_2026-03/` | Retired Toscanini queue/protocol archive. | Historical only; do not treat as live ops. |

---

## Tools / Data Layer

Boot runner update (2026-09-09): `PROME/tools/boot_session.py` guards the advancing gate attempt; `boot_read.py` pages documents; `session_presence.py` stays for on-demand use (its gate line retired 2026-10-31, WQ-578 batch 2). Procedure owner: `PROME/BOOT.md` step 5 and its bounded-read paragraph. These are execution tools, not additional sources of fleet truth.

| Tool / path | Role | Rule |
|---|---|---|
| **`RESEARCH-INTAKE` repo** (clone `/home/willi/Research-Intake`) | **Always-on data-collection lane** — 6 feeds via GitHub Actions (EIA · EDGAR-8K · Treasury · CFTC-VIX · FRED · news-sweep), daily, seven days a week since 2026-09-18 (WQ-245; `collect.yml`), agents read-only. **CI posture of THIS repo (stated 8/29 on RAV's review): ZERO GitHub workflows — `.github/workflows/` was removed with the SENTRY retirement (WQ-127); there is NO repository-wide automated verification; every check runs at boot/closeout gates on the operator's box. The August audit's finding moved from 'only a non-validator workflow exists' to 'no workflow exists' — a posture, not a cleanup.** | The autonomous collection surface: `liveness.json` + `SUMMARY.md` at root, `data/<UTC-date>/*.json`. **Consumer wiring DONE** (WALTER 7/2, proven live 7/4 — matches Note 4 below; this row had carried "open follow-up" for a month after completion). [[project_research_intake_collection_lane]] |
| `FORGE/tools/market-data/dashboard.py` | Live stress dashboard. | Run before citing current market levels. |
| `FORGE/tools/market-data/fetch.py` | Live prices / FRED series. | Use for individual live data pulls. |
| `PROME/tools/prome_gate.py` (boot/closeout ONE-SHOT gate: `board_scan.py --advance` · `spawn_list.py` [WQ-184 L1, the L0 due-row list] · `corrections_boot_check` · `position_agreement_check` · GATES/DOCKET/WILL_QUEUE checks · byte budgets · runner parity) · `measure.py` (the SOLE approved byte/crc source, WQ-140) · `inbox_census.py` (files only, lanes separate) · `scripts/docket_view.py` (`PROME/state/CALENDAR.md` generator + drift check) · `will_brief.py` · `scripts/orch_log.py` (ORCH_LOG strict helper: append/check/view/rotate) | PROME's mechanical stack. | Boot via `boot_session.py` per `BOOT.md` step 5; closeout: `CLOSEOUT.md` step 9 — `python3 PROME/tools/prome_gate.py closeout --tier {bounce,light,standard,heavy}`; the tier is REQUIRED (standard/heavy enforce the recorded ARGUS review; a tierless run leaves that leg UNKNOWN/advisory). Its verdict block owns the check list. New fleet-wide checks go in the script, never in prose. *(Row added 9/6, audit #12; `spawn_list.py` registered here per the WQ-184 record's owed item.)* |
| `FORGE/tools/news-sweep/sweep.py` | Thesis-tagged news sweep + routing (entity index / WATCH_FOR lists). | **Local cron is dead** (cut VPS); the fetch+classify logic is **revived in RESEARCH-INTAKE** (routing dropped). Use this copy mainly to edit the entity index. *(The 3 VPS-era cron scripts — `cron_sweep.sh`, `cron_dashboard.sh`, `morning_briefing.sh` — trashed 2026-08-09, FORGE audit M3: no crontab existed, one sourced a nonexistent `.env`.)* |
| `FORGE/tools/filing-watch/` | **Scheduled service DEAD — tombstoned 2026-08-09** (FORGE audit M2: data vintage 2026-05-07; superseded by RESEARCH-INTAKE's `edgar_8k` feed). Manual `poll_edgar.py` use remains available under WQ-565 (2026-10-31); no cron or feed revival. | Use the lane's EDGAR feed for autonomous collection; manual filing retrieval may use `poll_edgar.py` within its registered limits. |

Known current caveat:

- `FORGE/STATUS.md` **alone** is the broker-export-refreshed structured position mirror — **the reconcile vintage lives in ITS OWN header, deliberately not restated here** *(hardcoded-date mirror removed 2026-07-30, DAEDALUS FORGE-audit H2 — this line carried "7/20" for hours after the 7/30 reconcile; a date in an always-loaded doc that mirrors a file header is a PAT-068 machine)*; it **stales between exports** (its own banner governs); position truth is off-repo (Will/broker direct). **FORGE owner = PROME (Will-ruled 2026-07-30, DAEDALUS audit S1)** — reconciles run as PROME-directed spawns (ANVIL model). Never cite its marks as current. *(`FORGE/PORTFOLIO.md` = **FROZEN Feb-2026 snapshot, historical only, never half the live mirror** — pairing retired here 2026-07-28 per the Will-approved root `CLAUDE.md` correction; the stale pairing was the cause of VIOLET's position-missing symptom.)*

---

## Operating Defaults

Default to compact tool output so long sessions don't bloat the transcript. *(Relocated from `BOOT.md` 2026-07-01 — reference default, not a boot step.)*

- Inspect size/structure first: `wc`, `grep`, `find`, `git diff --stat`, `git diff --name-only`.
- Read targeted excerpts before whole files: prefer bounded `read`, `sed -n '1,120p'`, or focused greps.
- For large diffs, show stat/name-only first; print hunks only for files being actively reviewed.
- For generated reports/artifacts, write to file and summarize rather than pasting full content into chat.
- For agent freshness checks, read **content vintage first** — the file's own `Updated:`/two-clock header — never mtime-first (git sync restamps mtimes toward false-fresh, `[[finding_mtime_is_corrupted_by_git_sync]]`; bullet re-based 8/9, audit #8); deep-read only when decision-relevant.
- Escalate freely to full reads/diffs when correctness, safety, or editing requires it. This is a default, not a blind constraint.
- Desk decision-surface alert receipt: `PROME/BOOT_MODULES.md` § Desk decision-surface alerts owns the instruction (pointer at `PROME/BOOT.md` step 6).

---

## Freshness Discipline

Trust each file's own `Updated:` stamp over any table here (behavior-language beats date-pinning — stamps decay). Boot-refresh order is owned by `PROME/BOOT.md` — follow its sequence; don't maintain a competing order here (spine-audit 7/1: this paragraph had drifted from the owner doc).

- **Live market levels:** always re-run `FORGE/tools/market-data/dashboard.py` / `fetch.py` before citing — never quote levels from state files.
- **Position / execution truth:** Will/broker direct (**off-repo**), not these docs — FORGE is only the stale structured mirror. The legacy `POSITIONS.md`/`TRADE_DECISIONS.md` decision-support docs were retired 2026-06-30 (POSITIONS deleted — held a broker balance; TRADE_DECISIONS → `PROME/archive/`), superseded by FORGE + **TERRY** (trade construction / risk). `FORGE/STATUS.md` refresh before use.
- **Fleet state:** `PROME/ROSTER.md` (classification) + `AGENTS/DAEDALUS/FLEET_MAP.tsv` (maturity, DAEDALUS-owned) — `FLEET_SCAN.md` is a superseded snapshot, never rebuild it.

---

## Current Architecture Notes

1. **Detection/action layer is now automated (2026-06-26; re-based 2026-07-01).** Trigger detection runs unattended — the **RESEARCH-INTAKE lane is the machine-independent PRIMARY** for the HY OAS watch (GH Actions, daily, seven days a week since 2026-09-18 (WQ-245; `collect.yml`), bands + two named alerts: a reading strictly above 280.0 bp, which is ONE qualifying reading toward the re-arm and never an X1 breach by itself (three consecutive published readings are needed and a reading at or below 280.0 resets the count; WQ-363), and the re-kill, strictly below 260.0 bp on two consecutive published observations (`GATE-HY-REKILL` in `PROME/GATES.tsv`) — definitions per `config.py`/KILL_MEMO canon and the GATES row, never this note); LIQUID's desktop `liquid-hy-watch` systemd timer is machine-local **redundancy** (dark when that box is off). The trigger→card path is tooled: `AGENTS/TERRY/scripts/{chain_fetch,grade_print}.py` + `TRADE_CARD_TEMPLATE_FIRE.md`. Standing rule: deploy fresh capital only on a fired trigger ([[feedback_deploy_on_trigger_not_calendar]]).

2. **File-based messaging is in use but being replaced.** Don't patch inbox/outbox hygiene gaps — flag and let them ride ([[project_messaging_overhaul]]). *(7/14 delta: Direct Messaging v1 first cohort is LIVE — PROME→BRENT + PROME→SAM `MSG-*` routes under `MESSAGING/`, both proven 7/16; HERMES's folder was removed entirely in the 6/30 prune. All other routes: still let-ride.)* *(8/22 audit-#10 add: cross-session harness messaging — `SendMessage`/`ListAgents`, live 8/16, Will-ruled — is a third live lane; rules = `MESSAGING/CROSS_SESSION_MESSAGING.md`, root-canon pointer auto-injected.)*

3. **Execution truth lives outside these docs.** Position truth is **off-repo** (Will/broker direct); `FORGE/STATUS.md` alone is the broker-export structured mirror (**reconcile vintage lives in its own header, deliberately not restated here** — PAT-068 class-kill, root `CLAUDE.md` § How The System Works, the position-truth paragraph — a section cite, the line moved with the 8/29 restructure; stales between exports) — never cite its marks as current. *(`PORTFOLIO.md` = frozen Feb-2026 snapshot, historical only — pairing retired 7/28.)* Retired Toscanini refs → `PROME/archive/TOSCANINI_2026-03/` (historical only).

4. **Always-on collection now lives in the RESEARCH-INTAKE repo (2026-06-29).** Built as **GitHub Actions in a dedicated private repo, NOT a VPS** — collectors write only there, agents read read-only (no working-branch divergence by construction). 6 feeds daily, seven days a week since 2026-09-18 (WQ-245; `collect.yml`); replaces the dead `/home/moltbot` VPS crons (news-sweep / dashboard). Consumer wiring DONE (WALTER 7/2, proven live 7/4); lane-side coverage doctor added 7/17 (`scripts/lane_coverage_check.py`, INFO-severity). [[project_research_intake_collection_lane]].

---

## Maintenance Notes

- This is an **architecture map**, not a task list — the live work queue lives in `PROME/ACTIVE_DECISIONS.md` + `PROME/SCRATCH.md`.
- Keep `PROME/BOOT.md` aligned with the current decision-support layer.
- Run closeout per `PROME/CLOSEOUT.md` (boot↔closeout write-back symmetry).

---

## Safety / Autonomy Reminders

- Internal reads/organization/editing are generally okay when Will asks.
- External sends/posts/public actions require asking first.
- Trade proposals require Will’s explicit approval. Never execute.
- Use `trash` over `rm` for deletion.
- Agent runtime is not inferred from provider or model: Claude Code and Codex lanes follow root `CLAUDE.md`, `PROME/COMPLETION_SPEC.md` and `PROME/ORCHESTRATION_PLAYBOOK.md` § Runtime mechanics. Apply the mode-split rule before spawning >1; use verified lifecycle channels and explicit closeout rather than assuming persistent agents.
- Before citing live prices, run the market-data dashboard or fetch tool.
