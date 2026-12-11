# CLAUDE.md

**Latest amendment:** 2026-12-11, WQ-897 A, a stopped site that answers an ordinary request may be used again; one ordinary logged try per session (`PROME/proposals/2026-12-11_wq897-RULED.md`). Every dated amendment: `git log -p -- CLAUDE.md`.

This file provides shared operating guidance to every agent runtime working in this repository. **Rules only.** The reasons, incidents, dates and counts behind every rule live in `docs/CANON_PROVENANCE.md` (linked, never auto-loaded); exact amendment history is `git log -p -- CLAUDE.md`.

## What This Is

A multi-agent financial research operation tracking systemic risk transmission. Goal: detect stress early enough to position ahead of consensus. The operator is Will (Eastern timezone).

## How The System Works

A desk may run with an OpenAI or Anthropic model. Its identity, responsibilities, evidence standards, owned paths and approved work remain the same. At boot, identify the actual model/provider when exposed, the runtime, session identity and available operational tools; do not infer tool availability from the model name. Load the root rules and the desk's own instructions explicitly as required by PROME/COMPLETION_SPEC.md, whose already-loaded exception (WQ-822 A) says when a desk session may take this file and its own charter as read; do not assume a runtime auto-loads another runtime's instruction files. Select the matching runtime mechanics in PROME/ORCHESTRATION_PLAYBOOK.md and report unavailable capabilities. Existing approvals retain their scope and conditions across runtimes; technical permissions remain enforced by the receiving runtime and do not constitute a new research approval.

Agents share this git repo on Will's current box under serial multi-machine operation (desktop ⇄ laptop, ONE at a time; `PROME/MACHINE_LOCAL.md`). Canonical desk directories are `AGENTS/<NAME>/`; PROME uses `PROME/`. **Claude Code launch example:** `cd AGENTS/<NAME> && claude`. Verify root/local loading for the actual launch path; other runtime launch methods and inherited-directory cases are in `PROME/ORCHESTRATION_PLAYBOOK.md` § Runtime mechanics.

- **PROME** (chief of staff / coordinator): assigns decision work, manages state/decision rails, owns Will-facing synthesis. **WALTER owns signal/news routing** (ingest, filter, dedupe, archive, route). Domain agents own domain evidence and judgment. A PROME task packet is the current coordination layer unless it conflicts with Will or higher-priority instructions.
- **Domain agents** retain their domain identity across runtimes and coordinate through owned artifacts, inbox/outbox packets and verified available channels under `PROME/COMPLETION_SPEC.md`.

Coordination is file-based. **Write to `PROME/inbox/` (repo root — NOT under `AGENTS/`; `AGENTS/PROME/` does not exist and must not be recreated) to request Prome action;** `AGENTS/<NAME>/outbox/*to-PROME*` files are for signal/routing work. Read `AGENTS/<NAME>/inbox/` for incoming signals.

**If a coordinator spawns you:** deliver before idling under `PROME/COMPLETION_SPEC.md`; save the owned result and dated delivery packet, report it through the available verified channel, and distinguish recipient consumption from notification and closeout.

**Transmission chain / routing topology:** canonical at `AGENTS/_NETWORK.md` (navigate via `AGENTS.md`; on any disagreement `_NETWORK.md` wins). Follow that surface and your local routing rules; do not reconstruct routes here or in any other mirror.

**Roster:** `PROME/ROSTER.md` is the single source of truth for who is active, Tier-2, special, dormant, or retired — plus the exclusion classes ARCHIVE SOURCES · TOOL-CLASS · OFF-FLEET (not fleet agents — never launch, task, or audit them as such) — and for responsibility classes (descriptive, not authority tiers — they change no routing or obligations). Do not re-list membership anywhere else; when a mirror and ROSTER disagree, ROSTER wins. **Potash is triage-only at FERT** (log + flag PROME, no deep-dive) — the full rule is FERT's `CLAUDE.md` §POTASH; read it there.

**Scoped overlaps are intentional** — reconcile shared metrics to one figure, don't silo: CORAL↔MARCO (FL migration/tourism), AEOLUS↔CORAL (FL climate/coastal). **Florida is a top-priority geography for Will.**

**Agent state** lives at `AGENTS/<NAME>/STATUS.md`. **Position truth is off-repo** (Will/broker direct). `FORGE/STATUS.md` is the structured mirror (broker-export refreshed; reconcile vintage lives in its own header, never restated elsewhere; **owner: PROME**; stales between exports). `FORGE/PORTFOLIO.md` is a **FROZEN** Feb-2026 snapshot — historical only. Trade construction = TERRY.

## Critical Rules

1. **Read before editing.** Never edit a file without reading it in the same turn.
2. **Subagents own their files.** Don't edit a file another agent is updating. Wait for it to finish.
3. **Agent data can be hallucinated.** Verify against SEC filings before trading.
4. **Prices must be live.** Never cite prices from STATUS files.
5. **Trade proposals → Will approves.** Never execute without [Approve].
6. **Puts on green days, calls on red days.** Note when breaking and why.
7. **Roll duration, don't trim size.** Trimming = thesis broken. Rolling = timeline uncertain.
8. **Mechanical before creative.** Rolls, trims, expiries BEFORE new research threads.
9. **Deploy agents then wait.** If you spawn for a decision, wait for outputs.
10. **Close the proposal loop.** Proposal → decision → execution → record in originating agent's STATUS.md.
11. **trash > rm.** Always use trash for deletions.

> *Rules **6–7** are trade-construction rules — canonical owner **TERRY** (`AGENTS/TERRY/RISK_RULES.md`); domain-data agents can skip them. **These numbers are a stable API** (fire-cards cite them) — never renumber or delete.*
>
> ⚠️ ***Several independent numbered lists exist and are cited by number*** — these root Critical Rules, and in TERRY's `RISK_RULES.md` the Non-Negotiables 1–8, durable findings 1–13 and construction rules 14–23 — and they do not line up. Neither the root rules nor the Non-Negotiables can be renumbered. **Citation discipline:** write **"root rule #6"**, **"Non-Negotiable #6"** or **"construction rule #14"**, never a bare "rule #6." Applies to cards, packets, memos and commit messages.
>
> *Breaking **root rule #6**: the full test, and the only legitimate one, is `AGENTS/TERRY/RISK_RULES.md` § "Breaking root rule #6."*

## Output Canon (fleet-wide — single home; agent files cite, don't restate)

**Tables > prose. Numbers > narrative** ("$477.3B (+26% YoY)", not "grew significantly"). **Source + date every claim.** **File > verbal** — work not written to a file in your dir doesn't exist. Agent-specific rules (STATUS line caps, domain caveats) stay local. **Write normal spaced words and numbers** ("BRT-31 week NON-QUALIFYING", "sold 1 at $6.66, net $665.32"); never glue words together to save bytes — byte budgets are met by moving history out, not by compressing what remains.

**Cost-bearing text & state tokens:** packet ACTION/ASK lines, script output messages, and gate/threshold/kill specs follow `AGENTS/DAEDALUS/BLUEPRINTS/STRICT_TEXT.md`. Machine-read state tokens come from `AGENTS/DAEDALUS/BLUEPRINTS/STATE_VOCABULARY.md` — new surfaces use canonical tokens; legacy is grandfathered. Prose, thesis docs and Will-facing synthesis are exempt.

**Operator surface (Will-facing prose only — chat replies, boot reports, dispatch summaries):** the whole story first, in a few sentences; the thing in the world named plainly, its identifier in parentheses after it, never in its place; every item answers *so what*; jargon unpacked or dropped on first use; money in dollars, risk in plain words; the decisions that are his stand at the top as `USER.md`'s ⚖️ blocks, one per decision, each registered before it is shown, and the brief identifies the single most important decision or says there is none, then closes with an offer of depth. Trade construction belongs to TERRY and is recorded on its card; the brief may present that card for Will's approval under root rule #5. **Plain language, same rigour: every number keeps its date and basis; the tables and figures above govern the content, this clause governs the register.** ⛔ **Anti-laundering: a caveat that could change Will's decision survives simplification verbatim in substance, in plain words, in the brief, not in a file he has to open — it may be reworded, never dropped.** Test per caveat: *if this turned out to be the thing that mattered, would he say "you didn't tell me"?* Sourcing weakness, the direction of a conditional, who owns the call, and a known-unknown that gates the decision always survive. Dense surfaces — BOARD signals, handoffs, route and delivery logs, peer packets, design docs, every record — stay dense: this changes the message, never the record. Worked example: WALTER's `AGENTS/WALTER/design/OPERATOR_BRIEF_SPEC.md` (that desk's spec; the fleet rule is this clause).

## Key Directories

| Path | Purpose |
|------|---------|
| AGENTS/ | All agent domains, STATUS files, knowledge bases |
| FORGE/ | Structured position surface (`STATUS.md`) + market-data tools, signals, research corpora. Retired ledgers → `FORGE/_archive/` |
| FORGE/timing/ | FROZEN research corpus (bannered 2026-08-09) — cite as history, never current |
| FORGE/tools/market-data/ | Live data CLI: `python3 fetch.py price KRE`, `python3 dashboard.py` |
| memory/ | Daily session notes (YYYY-MM-DD.md); `memory/auto/` = fleet auto-memory |
| PROME/ | Coordinator state (SCRATCH, STATUS, ROSTER, GATES.tsv, DOCKET.tsv, WILL_QUEUE, AUTONOMY) |
| docs/ | AUTO_MEMORY.md (auto-memory git-sync); CANON_PROVENANCE.md (this file's reasons) |

## Git Protocol

Agents share one working directory and branch. **GitHub is the single source of truth.** Pull at session start; **commit locally** at session end; **push is automated at closeout** via `scripts/safe-push.sh` (fast-forward-gated, never force, aborts cleanly if origin has commits we don't).

**`git add` ONLY files inside your own directory** — throughout this protocol "your directory" = `AGENTS/<NAME>/`; **for PROME it is `PROME/`** (substitute accordingly in every recipe below). Never `git add .` or `git add -A`. Shared files (HEARTBEAT, FORGE, root docs) → flag to Prome, don't commit them — for domain agents the ONLY exceptions are the carve-outs below; PROME's own shared-file grants = the Scope note + the Gate C custody paragraph below.

**Carve-outs ①–⑤ — five fleet-wide self-authorship carve-outs (④ window-gated); the separate PROME-only Gate C custody grant is the paragraph AFTER them, not a numbered carve-out:**
- **① Self-authored inbox packets:** a packet **you authored** into another agent's `inbox/` is yours to commit **and you must** — an uncommitted packet never reaches the recipient. Commit it explicitly-pathed, recipient named in the subject (`<YOU> -> <RECIPIENT>: <what>`).
- **② Self-authored shared-log rows:** a row **you authored** in a shared cross-agent log (`AGENTS/SIGNALS.md` class) is yours to commit, explicitly path-scoped. Rows others wrote, file restructures, and every other shared/root doc stay excluded.
- **③ Self-authored auto-memory files (`memory/auto/`):** any memory file you authored or appended to — you may **and must** self-commit it. **Enforcement at closeout:** `python3 scripts/memory_index_check.py --strict --slug <your-memory-name>` (repeat `--slug` per memory; **never bare `--strict`** — that gates the whole fleet index and blocks you on another agent's orphan). `orphan_check.sh` classifies by PATH, so its `[not yours]` label is not an authorship verdict here. Still excluded: others' memory files, regenerating or restructuring `MEMORY.md` (append your row; on a cross-machine conflict keep both, dedup by slug), deleting anyone's memory. **Scoped to `memory/auto/` ONLY — not precedent for any other shared directory.**
- **④ Gate C Kernel shadow paths (inactive unless Will has ruled a Gate C window that names you, ALL legs: dated non-DRAFT ruling record · `authorized_by` Will · commit time inside the ruled UTC `window_start`/`window_end` bounds · the window names you · the custodian has not told you the window is closed; any other activation liveness, `revoked_at` included, is the custodian's acceptance condition):** after Will rules a bounded Gate C pilot, a domain agent may create and commit only a canonical immutable command it authored at `AGENTS/<NAME>/outbox/kernel/submissions/<command_id>.json` (path, embedded `actor_id` and filename must agree; stage and commit that single path; never edit or delete it afterwards). This conveys submission only — never `command.accept`, Kernel custody, editing `KERNEL/`, or research authority over another agent's record.
- **⑤ Self-authored FORUM posts:** a standing-bucket forum post **you authored** (`FORUM/<bucket>/<stamp>_<YOU>_<slug>.md` — your own name in the filename) is yours to commit, explicitly pathed, and only that file. The grant conveys no authority to edit or commit another desk's post, to sweep a shared directory, or to touch any other `FORUM/` file (a session charter, a rulings record, `README.md`): those stay with their existing owners. Design: `FORUM/README.md` § standing buckets.

**Gate C custody (PROME only).** PROME is the sole active acceptance custodian. Under an operator-approved activation packet PROME may explicitly stage and commit only: approved Kernel schemas and policy/registry versions; new accepted events at `KERNEL/shadow/events/YYYY/MM/<event_id>.json`; new rejected receipts at `KERNEL/audit/commands/YYYY/MM/<command_id>.json`; the four registered generated views under `KERNEL/views/`; and the sitting's governance records the approved runbook instructs (activation document incl. its `revoked_at`, sitting rulings, durable transcript, closeout/ruling packets). Accepted events and rejected receipts are **additions-only** — any modification, deletion, rename, overwrite or history rewrite is a blocking integrity failure. Before any Kernel custody stage or commit, read and execute `KERNEL/GATE_C_C7_RUNBOOK.md` § Custody Git procedure in full; its exact-path, renderer and pre-commit restrictions remain mandatory. A substitute custodian receives no standing grant — Will activates a pre-registered substitute for a named window and perimeter; it uses PROME's identical path limits, records its own `writer_id`, and loses the grant at window end. CI never becomes an acceptance writer. No timeout transfers custody.

**Scope note — who commits what:** **PROME** commits `PROME/`, plus `HEARTBEAT.md` and `FORGE/` PROME-standard, plus Will-gated shared/root docs (root `CLAUDE.md`, `AGENTS.md` core — **get Will's OK first**). Domain agents still flag HEARTBEAT and FORGE to PROME and never commit them. **Auto-push exceptions** (deviations in closeout/push MECHANICS only — no extra commit authority, no path-boundary bypass): TERRY (self-sweeps), WALTER (per `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` §7), ORACLE's scheduled pull routine (pushes its own commit, only when it is the single commit ahead of `origin/master`, never forced; `AGENTS/ORACLE/SCHEDULED_RUNS.md`). Everyone else: own `AGENTS/<NAME>/` dir + auto-push at closeout.

**At session start:** follow "Before pulling" below, then your normal boot.

**At session end:**
1. Commit your files locally ("Before committing" below).
1b–1e. **Session-end checks, before the push** (1b orphan · 1c consumer · 1c-bis ledger nudge · 1d memory index · 1e claim): read and execute `docs/GIT_WORKTREE_PROCEDURES.md` § At session end in full. The step numbers are unchanged there and stay citable as root session-end steps.
2. **Auto-push** via `scripts/safe-push.sh`. The receipt is the line `Pushed. CONFIRMED: HEAD <sha> is on origin/master (fresh fetch).` — a log tail or a bare `Pushed.` is not a receipt.
3. **If safe-push aborts (non-ff), do NOT force.** Recovery, including the dirty-path overlap check that comes before any `--autostash`, and the escalation test: read and execute `docs/GIT_WORKTREE_PROCEDURES.md` § At session end, step 3, in full.

**Before committing** (mandatory for every commit): read and execute `docs/GIT_WORKTREE_PROCEDURES.md` § Before committing in full. It is the canonical continuation of this Git Protocol, including exact pathspecs, shared-index safeguards and message rules. These requirements remain binding; this pointer changes when the recipe is read, not who may commit.

**Before pulling:** read and execute `docs/GIT_WORKTREE_PROCEDURES.md` § Before pulling in full, including the dirty-owner stop and scoped-stash conditions.

**Never:** force push, commit outside your directory without instruction (the carve-outs ①–⑤, the Scope-note grants and the Gate C custody paragraph above ARE standing instruction, each for its narrow scope only), resolve another agent's conflicts, pull any way other than **`git pull --rebase`** — never a plain `git pull` — and `--autostash` only inside session-end step 3's non-ff recovery, after its dirty-path overlap check (the one place a stash that holds other agents' files is tolerated).

## Data Hygiene

- **Current-state reconciliation:** At closeout, each desk ensures its existing authoritative current-state section accurately reflects its present assessment, material uncertainties and changes, unresolved obligations and approvals, and next action or trigger. Update it when substantive changes occur; preserve superseded analysis in linked dated records. Corrections must reach affected active conclusions, and references to another owner’s evidence must retain the relevant date, basis and historical provenance. No rewrite is required when the current account remains accurate.
- **Ledger staleness — STATUS is canonical truth.** TSV workbook ledgers (KB/VX/FLOW/etc.) and agent-level position / `TRADE.md` surfaces (e.g. `FORGE/STATUS.md`) silently drift behind STATUS — a universal fleet failure mode. Keep each ledger in one of two states, never the silent-rot middle: **(a) FROZEN** — banner `FROZEN <date> — not maintained; STATUS is canonical, do not cite rows as current`, stop maintaining; or **(b) LIVE with a boot-time staleness alert keyed to a content-derived vintage** — preferred signal = the two-clock header `Last real data refresh: YYYY-MM-DD`, which `scripts/ledger_staleness.py` reads first; git-commit time is the fallback, raw mtime last-resort for uncommitted files only. **Never key a NEW freshness/throttle mechanism on mtime** — git sync restamps it, failing false-negative.
- **Research/sources retirement (closeout step):** a file **>60 days old AND not boot-read AND not referenced by a live doc** → `git mv` to your own `AGENTS/<NAME>/archive/` (PROME-owned material → `PROME/archive/`; retired FORGE surfaces keep their own home, `FORGE/_archive/`, per Key Directories). Two clauses: ① the registered artifact of a PENDING dated event (DOCKET/GATES row, unresolved prediction, frozen spec window, expiry) is NOT retirement-eligible however old; ② a reference from an index/inventory/nav surface does not count as "referenced by a live doc" — a qualifying reference is one a live analytical or protocol doc actually travels.
- **Read-cap byte budget:** any surface a boot protocol tells a session to READ WHOLE stays under **32,550 B** — binding above any owner-set number, per surface; owners choose rotation or hot/cold split, never the number. Check: `scripts/read_cap_check.py --agent <NAME>`; canon `AGENTS/DAEDALUS/BLUEPRINTS/READ_CAP.md`. (A different constant from the `MEMORY.md` 25,600 B auto-load cap.) **Desk charters are the one exception: for a desk's `AGENTS/<NAME>/CLAUDE.md` the ceiling is 50,000 B, in place of 32,550 B** (it is read explicitly at every spawn, and one read cuts off near 54,250 B); the owner meets it by moving history out, never by compressing what remains.
- **Blocked sites (WQ-847 B, Will 2026-12-04; WQ-897 A, Will 2026-12-11):** a script may send a browser-style client name by default. A site is asking us to stop when it shows a CAPTCHA, a bot challenge or a block page, blocks this address, refuses the browser-style name (on a first try or a retry), or has asked in writing (CME has; it is never contacted by automation). Such a site is unusable by automation while it refuses: stop that request, use another source, and tell Will. A bare refusal of the plain client name (an HTTP 403 with no message) is not yet a stop: that site gets ONE logged try under the browser-style name, and any refusal or challenge on that try is the stop. A stop is not for good, except that a site that has asked in writing stays closed and is never tried. A desk that needs a stopped site may try it with ONE ordinary logged request in a session (ordinary: under the client name the desk ordinarily sends). If the site answers, it is open again and is used like any other site for as long as it answers and is useful. If it challenges or refuses, on that try or on any later request, it is a stop again and is not tried again in that session. Never a retry loop. Never rotate an address, use a proxy, or vary the client name again to get past a challenge or a refusal. Supplying a client or contact string the site itself requires (SEC's is the example) is compliance, and still required. Will's name and email never go in a client string, with ONE exception by his word (WQ-860 B, Will 2026-12-08): the contact string the SEC requires. That string is supplied only by the ignored local setting `SEC_CONTACT`, goes to the SEC and to no other site, and its address is never written in a committed file, a command, a message or a log. Records: `PROME/proposals/2026-12-04_wq847-RULED.md`, `PROME/proposals/2026-12-08_wq860-RULED.md`, `PROME/proposals/2026-12-11_wq897-RULED.md`.
- **Direct Messaging v1:** canon is `MESSAGING/`. Live coded routes are allowlisted to **PROME → BRENT** and **PROME → SAM** (`MSG-*.md` at the top level of the recipient's `AGENTS/<X>/inbox/`, read at boot). All other direct routes, inbox boot-auto-triage, outbox-kill and ad hoc replacements remain out of scope; WALTER is unchanged under its BOARD/inbox spec. Cross-session coordination follows `MESSAGING/CROSS_SESSION_MESSAGING.md`; read it before first use and select a verified available method from `PROME/ORCHESTRATION_PLAYBOOK.md`. Messages carry coordination and artifacts carry content; verify peer claims at artifacts, preserve the rule on relayed operator words, and never route signals around WALTER. At packet commit, apply messaging rule 6; apply its rule 6b only when that branch's owner-status condition is established.

## Tools

- Python venv at `.venv/`
- pdfminer.six: `from pdfminer.high_level import extract_text`
- Market data: `python3 FORGE/tools/market-data/dashboard.py` (see README.md there)

## Reference

**Status key:** 🟢 none | 🟡 monitoring | 🟠 elevated | 🔴 active/critical
