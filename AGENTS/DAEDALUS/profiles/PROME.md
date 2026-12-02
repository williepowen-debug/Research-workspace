# Agent Profile — PROME

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `PROME/CLAUDE.md`, `PROME/BOOT.md`, `PROME/CLOSEOUT.md`, `PROME/STATUS.md` · by head and structure: `SCRATCH.md` (header, section list), `DOCKET.tsv` (header, L247, L1345, line count), `GATES.tsv` (header, every row's id, state lead and last_checked), `GATES_README.md`, `WILL_QUEUE.md` (header, section list, :44, :67), `AUTONOMY.md` (sections, change-log tail), `ROSTER.md` (sections, PROME row), `COMPLETION_SPEC.md`, `ORCHESTRATION_PLAYBOOK.md`, `SYSTEM.md`, `BOOT_MODULES.md`, `CLOSEOUT_PROCEDURES.md`, `ACTIVE_DECISIONS.md` (index head), `MACHINE_LOCAL.md`, `HANDOFF.md`, `HANDBOOK.md`, root `HEARTBEAT.md` (header, sections), `state/CALENDAR.md` head, `registry/READS.tsv` (header and every PROME row), `tools/prome_gate.py` (docstring, check functions), `tools/spine_audit.workflow.js` (pair set), `tools/hooks/git_guard.py` head · listed only: `tools/` (262 files), `state/`, `registry/`, `.claude/`, `inbox/`, `archive/`, `reports/`, `proposals/`, `plans/`, `experiments/`, `themes/`, `codex/`, `KERNEL/` not opened.
**Staleness:** refresh when ANY fires — (T1) the `PROME/CLAUDE.md` `## ` section list changes (today: Identity · Boot Sequence · What You Own · Ask First / Do Not Do Autonomously · Session Process Controls · Handoff Requirement) · (T2) the set of PROME `whole` boot reads in `registry/READS.tsv` changes (today: `USER.md`, `PROME/BOOT.md`, `PROME/SCRATCH.md`, `PROME/state/CALENDAR.md`, `PROME/STATUS.md`, `HEARTBEAT.md`, `PROME/inbox/*.md`) · (T3) the `BOOT.md` numbered step list 0 to 9 changes in title · (T4) the spine-audit pair set changes, `HANDOFF.md` or `HANDBOOK.md` loses its RETIRED head, or `AGENTS/PROME/` appears · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} && echo "T1 $(git show $R:PROME/CLAUDE.md | grep '^## ' | cut -c4-30 | tr '\n' '|')" && echo "T2 $(git show $R:PROME/registry/READS.tsv | awk -F'\t' '$1=="READ" && $2=="PROME" && $4=="whole"{print $3}' | tr '\n' '|')" && echo "T3 $(git show $R:PROME/BOOT.md | grep -oE '^[0-9]+\. \*\*[^*]{0,24}' | tr '\n' '|')" && echo "T4 $(git show $R:PROME/tools/spine_audit.workflow.js | grep -E "^  \['" | tr -d " []'" | tr '\n' '|') retired=$(for f in HANDOFF.md HANDBOOK.md; do git show $R:PROME/$f | sed -n '1,3p' | grep -oiE 'retired' | head -1; done | tr '\n' ',') agents_prome=$(git ls-tree $R AGENTS/PROME | wc -l)"`
*Values at cutoff:* T1 = the six headings above · T2 = the seven paths above (HANDOFF's row reads `RETIRED-2026-11-09`) · T3 = 0 repo state · 1 Retired (WQ-658 A) · 2 SCRATCH · 3 ACTIVE_DECISIONS · 4 STATUS · 5 market-data gate · 6 conditional reads · 7 declare · 8 report · 9 proposals · T4 = nine pairs (root+PROME CLAUDE · BOOT+CLOSEOUT · STATUS+SCRATCH · ACTIVE_DECISIONS+HEARTBEAT · GIT_COORDINATION+SYSTEM · HANDOFF+AUTONOMY · MACHINE_LOCAL+COMPLETION_SPEC · boot+closeout skills · CLOSEOUT_PROCEDURES+BOOT_MODULES), retired=retired,RETIRED, agents_prome=0.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Role | chief of staff: coordination, decision rails, Will-facing synthesis, repo implementation; not a market-domain analyst | CLAUDE:10 |
| Class | Meta (FLEET_MAP); ROSTER "Coordinator / chief of staff" | ROSTER:47 |
| Home | repo-root `PROME/`; `AGENTS/PROME/` absent at cutoff and migrated away if it reappears | CLOSEOUT:35; `git ls-tree` empty |
| Not owned | signal routing (WALTER), trade construction (TERRY), domain judgment (desks) | root CLAUDE.md § How The System Works |
| Will-facing surface | chat brief (BOOT step 8) and the NOW page; Helm RETIRED (WQ-461), Decision Deck RETIRED (WQ-693) | BOOT:72; STATUS:3; BOOT:53 |
| Other duties | Gate C Kernel custodian (root CLAUDE.md); FORGE mirror owner; librarian of two theme homes (ELLISON, ASCL) | STATUS:70-71 |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 26 | 4,496,339 | charter, BOOT/CLOSEOUT + companions, STATUS, SCRATCH, rails, governance docs |
| `tools/` | 262 | 3,525,406 | gate, generators, checkers, `hooks/` (6), `tests/` (203) |
| `state/` | 16 | 4,408,245 | ORCH_LOG 3,388,832 B, CALENDAR (generated), argus baseline/review, board cursor |
| `registry/` | 6 | 3,428,318 | READS.tsv 199,184 B, WQ_LEDGER (sealed, crc), corrections receipts |
| `.claude/` | 10 | 70,349 | 4 agents (anvil, argus, coldreader, desk), 5 skills, settings |
| `inbox/` | 3,084 | 15,271,593 | 4 unprocessed top-level packets (12/02), 3,080 in `processed/` |
| `reports/` | 953 | 31,064,187 | spine audits, reviews |
| `proposals/` | 448 | 3,592,531 | ruling records (`…-RULED.md`) |
| `archive/` | 613 | 14,099,184 | rotations, NOW-migration snapshots |
| `plans/` 108 · `experiments/` 88 · `research/` 64 · `tasks/` 37 · `data/` 36 · `themes/` 34 · `codex/` 14 · `decisions/` 12 · 13 other folders of 1 to 9 files | | | listed only |

Key sizes: `CLAUDE.md` 28,021 B (80 lines) · `BOOT.md` 23,025 B (98) · `CLOSEOUT.md` 23,154 B (139) · `STATUS.md` 13,642 B (77) · `SCRATCH.md` 32,502 B (66; 48 B under the 32,550 B read cap) · root `HEARTBEAT.md` 23,996 B · `DOCKET.tsv` 2,942,517 B (1,393 lines) · `GATES.tsv` 136,384 B (33 lines, 31 gate rows) · `WILL_QUEUE.md` 348,367 B · `ROSTER.md` 73,258 B · `AUTONOMY.md` 34,623 B · `prome_gate.py` 119,293 B.

| Question | Read |
|---|---|
| What PROME is doing now | `SCRATCH.md` (NOW page): § Next, in order :12 · Waiting on :31 · Open with Will :39 (generated) · This session :48 |
| Standing rules, restrictions, ownership | `STATUS.md` :17-71 |
| Dated obligations | `DOCKET.tsv` by physical line; view = `state/CALENDAR.md` |
| Gate state | `GATES.tsv` (rules in `GATES_README.md`) |
| Decisions owed by Will | `WILL_QUEUE.md` § OPEN :51 |
| Session account | `memory/YYYY-MM-DD.md` (not in `PROME/`) |
| Authority | `CLAUDE.md` § Ask First :32-55; `AUTONOMY.md` |

## 3. Per-dimension local representation (Meta form)

| Dimension | Where it lives | Local form |
|---|---|---|
| Conformance checking | `tools/prome_gate.py` boot and closeout; own weekly spine audit (`spine_audit.workflow.js`, 9 pairs + DOCKET sampler); ARGUS once per day | rc 0 / 1 BLOCKING / 2 INCOMPLETE (prome_gate:33-35); stamp STATUS:5 |
| Boot perimeter | `registry/READS.tsv` PROME rows :105-120, :217-232, :328, :428-431, :715-716 | modes `whole` · `scoped` · `summary` · `grep` · `RETIRED-<date>`; ATTESTATION row :105 |
| Records | DOCKET (append-only), GATES, WILL_QUEUE + sealed WQ_LEDGER, ORCH_LOG, `proposals/*-RULED.md` | one home per fact (CLOSEOUT:54-74) |
| Delivery | CLOSEOUT step 10: commit → verify-review → push; three states COMMITTED · PUSHED · PUBLISHED | CLOSEOUT:103-127 |
| Review discipline | WQ-178 read budget, pre-edit cold read, confidence tokens, `measure.py` sole byte source | CLAUDE:63-67 |
| Spawn authority | three tiers + C1-C13 done-without-asking, WQ-184 due-row wakes, no count cap | CLAUDE:42-53 |

## 3b. Invalidation-surface inventory

PROME has **no market falsification surface**: no thesis, kill tree or predictions ledger of its own (theme homes aside, § 7). A staleness check reads these dated control surfaces instead:

| Surface (file) | What goes stale | Stamp (in-content) | Fired / stale form |
|---|---|---|---|
| `PROME/STATUS.md` :5 | weekly spine audit | `**Last spine audit:** 2026-11-25 (21st run` | BOOT step 8 flags it when >7 d (BOOT:74) |
| `PROME/DOCKET.tsv` | dated obligations | column 1 ISO date per row; state in column 4 | non-terminal state past its date |
| `PROME/GATES.tsv` | gate mirrors of owner grades | column 7 `last_checked`, column 12 `review_by` | state lead `FIRED-UNEXECUTED` must never leave a session unescalated (CLOSEOUT:66) |
| `PROME/SCRATCH.md` :9 | NOW page | `**Page last edited:** 2026-12-02 15:48 ET` | disposition line OPEN / RESTART CHECKPOINT / CLOSED OUT (:3) |
| `HEARTBEAT.md` :2 | regime read | `**Base:** Monday 2026-11-30 … FORTY-SEVENTH base` | >48 h stale in a market week (CLOSEOUT:71) |
| `PROME/WILL_QUEUE.md` | RECENTLY DONE roll-off | `## RECENTLY DONE (rolls off ~7d)` :67 | rows older than 7 d still listed |
| DAEDALUS `sweeps/REGISTRY.tsv` PROME Spine row | external judgment sweep | last_run 2026-11-30, cadence 21 d | owned by DAEDALUS, not PROME |

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| Directory at repo root, not `AGENTS/` | CLOSEOUT:35; root CLAUDE.md | by design |
| STATUS holds standing material only; current state on the NOW page | STATUS:9 | by design (WQ-658 A); a STATUS-only grader misses current state |
| Session account in `memory/`, not a desk handoff file; `HANDOFF.md` a stub | CLAUDE:78-80; HANDOFF:3 | by design |
| GATES, DOCKET, WILL_QUEUE are over the read cap and read by `summary`/`scoped` mode or by gate | BOOT:52; READS:113, :117-118 | by design; DOCKET 2.9 MB and ORCH_LOG 3.4 MB have no rotation rule found in the files read (§ 7) |
| `prome_gate.py` no longer checks DOCKET overdue rows or boot↔closeout symmetry (retired WQ-578) | prome_gate:20, :1649 | ruled; overdue rows rely on CALENDAR and the spawn slate |
| WILL_QUEUE says "the gate flags overdue roll-offs" while RECENTLY DONE holds rows back to October | WILL_QUEUE:44, :67; reader A G8 | debt (sweep #5 item, D:L1345) |
| GATE-ORC-12 mirror cell still at the 10/28 read | GATES:29 | debt (sweep #5 item) |
| DOCKET L247 dated 2026-09-09, non-terminal | DOCKET:247 | debt (sweep #5 item) |
| AUTONOMY change-log ends 2026-11-17 (WQ-709); the 11/27 dark-desk grant not logged | AUTONOMY:116 | debt per reader A G6; the grant itself not re-read |
| SCRATCH at 32,502 B, rotation "owed at the end-of-day closeout" | SCRATCH:9 | live risk, owner-acknowledged |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why | Evidence |
|---|---|---|---|
| 1 | `AGENTS/PROME/` must not exist | the regrowth regression; packets go to `PROME/inbox/` | CLOSEOUT:35 |
| 2 | DOCKET append-only, cited by physical line | every `L<n>` / `D:L<n>` citation breaks on insert or reorder | DOCKET:1; CLOSEOUT:65 |
| 3 | GATES state cell contract: lead token + one line + `hist→` pointer, ≤220 chars | consumers parse the lead token | GATES_README:23 |
| 4 | Generated blocks: `state/CALENDAR.md` and SCRATCH's `WILLQ-VIEW` block | written by `docket_view.py` / `willq_view.py`, never by hand | CLOSEOUT:76; SCRATCH:40-42; CALENDAR:3 |
| 5 | `board_scan --advance` runs inside `prome_gate boot` via `boot_session.py`; never also standalone | double advance consumes BOARD items | BOOT:60 |
| 6 | BOOT step numbers are stable citations, not running order | the execution-order line and READS `source_boot_step` cite them | BOOT:36; READS header :104 |
| 7 | READS.tsv has no byte column | sizes come from the instrument, never a declared figure | READS:104; CLAUDE:63 |
| 8 | `PROME/.claude/` copies mirror root `.claude/`; parity is a gate check | launches from `PROME/` read the local copy | CLAUDE:19; prome_gate:1148 |
| 9 | `git_guard.py` is lint, not a boundary | never cite it as enforcement | hooks/git_guard:10 |
| 10 | Freeze ≠ review; push only after `--verify-review` rc 0; `--push` forbidden at step 10 | the delivery control | CLOSEOUT:99, :103-111 |
| 11 | WQ_LEDGER sealed, append-only, generated | hand edits break its crc | CLOSEOUT:73 |
| 12 | Kernel events and receipts additions-only | Gate C integrity | root CLAUDE.md § Gate C custody |
| 13 | STATUS Next Best Action is gone; re-enabling is a Will ruling | | STATUS:49 |
| 14 | HEARTBEAT base date and amendment count are never mirrored elsewhere | | STATUS:48 |

Old-profile items that are **dead**: `check_heartbeat_chain` (no such check in `prome_gate.py` at cutoff); `check_symmetry` and the "BOOT `Read`-directive lines are the symmetry contract" item (retired WQ-578, prome_gate:20); SCRATCH `Pending Will:` label parsed by the dashboard (now the generated `WILLQ-VIEW` block; dashboard retired); `will_handbook.py` string-search of GATES cells (Helm retired); `HANDOFF.md` archive-line rule (stub); THE HELM as delivery; HANDOFF as a boot read; "22 check families"; every byte figure and line anchor in the old body. Still true and kept: items 1, 2, 3, 5, 8, 9, 12, 13 above. Not re-verified: "codex = live RAV lane" (`codex/` last commit 2026-09-06).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (L4 / M at this cutoff). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `PROME/CLAUDE.md` sections (T1) |
| L1 current judgment | `SCRATCH.md` NOW page :1-48; STATUS:7-13 |
| L2 logging | DOCKET (append-only), ORCH_LOG, `registry/WQ_LEDGER.tsv`, `proposals/*-RULED.md` |
| L3 conformance checks run, map current | STATUS:5 spine stamp + `reports/2026-11-25_spine-audit-21.md`; ARGUS receipts in `state/argus_review.json`; READS rows current |
| L4 builds / retirements executed clean | HANDOFF READS row :108; HANDBOOK:3; STATUS:67 |
| L5 zero own-rule-unexecuted | D:L1345 items and DAEDALUS sweep #6 (registry row, due by 21-day cadence) |
| L5 clean closeouts, current | SCRATCH:3-6 disposition lines; closeout and ARGUS commits in `git log -- PROME/` |
| L5 mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

1. **Rotation of the big rails:** no rotation rule for `DOCKET.tsv` (2.9 MB) or `state/ORCH_LOG.tsv` (3.4 MB) was found in the files read; `CLOSEOUT_PROCEDURES.md` § Byte-flow was not read whole and may hold one.
2. **Theme homes:** `themes/ellison/` carries "one thesis with falsifiers" and a `catalysts.tsv` (STATUS:70). Not opened. Decide whether the falsification scanner should read them or treat them as out of fleet scope.
3. **Not read:** `prome_gate.py` beyond docstring and function list; the 262 `tools/` files; `.claude/` skills and agents; `SYSTEM.md` and `ORCHESTRATION_PLAYBOOK.md` bodies; `KERNEL/`; `codex/` current role; `BOOT_MODULES.md` and `CLOSEOUT_PROCEDURES.md` bodies.
4. **Reader A claims taken at its word:** the 11/27 dark-desk grant's text (USER.md:62); the 40 PROME-owner rows dated 12/04; ACTIVE_DECISIONS lacking the two TERRY card rows. I verified only AUTONOMY:116 as the last change-log row.
5. **After the cutoff:** the 12/02 end-of-day closeout, its ARGUS audit and the owed SCRATCH rotation post-date `46bee4f26c`.
6. `upgrades/PROME_CARD.md` and the 2026-11-30 sweep #5 reader record were not read.
