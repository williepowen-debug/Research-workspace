# Agent Profile — CARL

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `thesis/THESIS.md` (headings, :358-372, :399-446), `thesis/PREDICTIONS.tsv` (header, state counts, open rows), `TEAM.md` :1-70, heads of `TRADE.md`, `MEMORY.md`, `SCRATCH.md`, `NEXUS_BRIEF.md`, `ROADMAP.md`, `PREDICTIONS_MIRROR.md`, `LAST_COMPLETION.md`, both BOARD ledgers, `docket/CATALYSTS.tsv`, every `workbook/` line 1, four `thesis/` cards, `scripts/{boot,consistency_check,board_gap}.py` (docstrings, wiring), each child's STATUS head, `PROME/registry/READS.tsv` CARL-path rows · listed only: `archive/`, `status_archive/`, `research/`, `domain/`, `inbox/`, `outbox/`, `handoff_*/`, child interiors.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the boot step set changes (today: pull, SCRATCH, MEMORY, STATUS, SCHEMA, TEAM, BOARD diff, WALTER lane, ROADMAP, boot scans, corrections check) · (T3) a directory appears in or leaves `sub_agents/`, or a child STATUS gains or loses a FROZEN/DEMOTED banner in its first four lines · (T4) `TRADE.md` loses its RETIRED first line, a `workbook/` FROZEN banner is lost, or THESIS loses `## Exit / Invalidation Rules` · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} C=AGENTS/CARL && echo "T1 $(git show $R:$C/CLAUDE.md | grep '^## ' | cut -c4-22 | tr '\n' '|')" && echo "T2 $(git show $R:$C/CLAUDE.md | sed -n '/^### BOOT/,/^### EXECUTE/p' | grep -oE '^[0-9]+[a-e]?\. \*\*[^*]{0,22}' | tr '\n' '|')" && echo "T3 $(git ls-tree --name-only $R $C/sub_agents/ | xargs -n1 basename | tr '\n' ' ')banner=$(for s in DOC GIG PHAN POLLY POP STUE; do git show $R:$C/sub_agents/$s/STATUS.md | head -4 | grep -qE 'FROZEN|DEMOTED' && printf "$s "; done)" && echo "T4 trade=$(git show $R:$C/TRADE.md | head -1 | cut -c1-14) frozen=$(for f in VX FLOW BNPL_STRESS STATE_DIFFUSION TRENDS ABS_BASELINE; do git show $R:$C/workbook/$f.tsv | head -1; done | grep -c '^# FROZEN') exit=$(git show $R:$C/thesis/THESIS.md | grep -c '^## Exit / Invalidation Rules')"`
*Values at cutoff:* T1 = 12 headings, IDENTITY to FILES · T2 = 0, 1, 1b, 2, 3, 4, 5, 5b, 6, 7, 7e · T3 = DOC GIG META PHAN POLLY POP STUE, banner = PHAN POP (META has no STATUS; its charter line 1 is FROZEN) · T4 = `# ⛔ RETIRED`, frozen = 6, exit = 1.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | U.S. consumer stress: card, auto, student, mortgage delinquency; spending and K-shape; gas pass-through; ABS; insurance, health and small-business cost (via children) | CLAUDE:3, :20-32 |
| Class | Market (FLEET_MAP row; ROSTER active, "Consumer & credit-transmission macro") | ROSTER:68 |
| Role in chain | middle of LABOR → CARL → REGINALD: converts employment and cost stress into credit deterioration | CLAUDE:4 |
| Thesis | "Beneath the Ice" v2.6.7, 52/70 under registered rules; "60% fragile" is an assumption, broad spending collapse not established | THESIS:2; CLAUDE:12; STATUS:5 |
| Not owned | employment (LABOR), bank impact (REGINALD), migration (MARCO), oil spot (HAWK/BRENT), counter-thesis (RED), housing assets (HOMER since 7/12) | CLAUDE:23, :34-39 |
| Position surface | none: `TRADE.md` is a RETIRED stub; tradeability reads go to TERRY by packet | TRADE:1; CLAUDE:261 |
| Unusual feature | seven named sub-agents, each with charter, inbox and ledgers; parent is system of record | CLAUDE:287; TEAM:35 |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 20 | 311,588 | charter, STATUS, TEAM, MEMORY, SCRATCH, NEXUS_BRIEF, ROADMAP (+THREADS, BACKLOG), PREDICTIONS_MIRROR, SPAWN_PROTOCOL, SIGNAL_INTAKE, retired TRADE, `board_log.tsv` |
| `thesis/` | 13 | 710,675 | THESIS (canonical), PREDICTIONS.tsv, CHANGELOG, kill re-spec, HHDC cards, TRADEDOWN_INSTRUMENTS, REVISION_LEDGER |
| `workbook/` | 10 | 904,541 | KB.tsv (live, last KB-CARL-663, 12/01); VX, FLOW, BNPL_STRESS, STATE_DIFFUSION, TRENDS, ABS_BASELINE all FROZEN; SCHEMA; LEDGER_GLOB |
| `scripts/` | 23 | 460,592 | `boot.py`, `consistency_check.py` + spec, `board_gap.py`, `roadmap_index.py`, `revision_ledger.py`, `brier_audit.py`, domain pulls, `data/` |
| `sub_agents/` | 203 | 5,601,041 | seven children (table below) |
| `docket/`, `board/` | 2, 2 | 60,763, 307,843 | CATALYSTS.tsv (38 rows, none past-dated) + CALENDAR twin; `BOARD_LOG.tsv` v0.1 disposition ledger |
| `handoff_RED/`, `handoff_WALTER/` | 6, 2 | 65,785, 48,016 | staged counter-evidence (RED owns); WALTER liaison |
| `registry/`, `templates/`, `book/`, `outbox/` | 1, 1, 2, 15 | 44,238 + 95,323 | receipts; SCRATCH template; paper sleeve; PROME asks (newest 9/30) |
| `inbox/` | 459 | 1,209,101 | 1 unprocessed (`WALTER/SIG-W-20261202-010.md`) |
| `domain/`, `research/`, `archive/`, `status_archive/` | 121, 174, 35, 7 | 9,350,369, 32,910,773, 957,010, 440,516 | sources, deep dives, rotations; `archive/CHARTER_HISTORY.md` holds the charter's H-notes |

Key sizes: `CLAUDE.md` 45,180 B (289 lines; 90% of the 50,000 B charter ceiling) · `STATUS.md` 24,055 B (115 lines; 73.9% of 32,550 B) · `MEMORY.md` 13,726 B (67 lines) · `TEAM.md` 16,942 B · `thesis/THESIS.md` 100,784 B · `thesis/PREDICTIONS.tsv` 151,966 B · `thesis/CHANGELOG.md` 277,438 B · `scripts/consistency_check.py` 60,338 B.

**Sub-agents** (charter / STATUS bytes; ledgers under `workbook/`; state from each child's own header):

| Child | Charter | STATUS | Ledgers | State at cutoff |
|---|---:|---:|---|---|
| STUE (student loans) | 47,588 | 69,632 | CASCADE, SERVICER, STATE_DQ, TIMELINE, EXPECTED_SIGNALS_TRACKER | standing; last updated 11/14 (ES-02 graded); STATUS read as declared bounded head |
| DOC (health cost) | 18,249 | 19,993 | COST_DRIVER, COVERAGE, ML, PREDICTIONS, VX, FLOW | standing; last real data 10/28, parent read 11/10 |
| GIG (gig economy) | 12,920 | 24,194 | AV_TRACKER, DRIVER_ECONOMICS, PLATFORM, ML, PREDICTIONS, VX, FLOW | standing; last updated 10/29 |
| POLLY (insurance) | 13,132 | 7,073 | CARRIER, HOTSPOTS, STATE_MARKET, ML, PREDICTIONS, VX, FLOW | dossier-mode; last real data 10/28 |
| POP (small business) | 13,364 | 22,784 | SECTOR, TARIFF, ML, PREDICTIONS, VX, FLOW | DEMOTED to dossier 7/24; data 4/17 |
| PHAN (phantom debt) | 3,982 | 14,751 | COCKROACH, PROVIDER, REGULATORY, ML, PREDICTIONS, VX, FLOW | dossier; STATUS FROZEN, entry `DOSSIER.md` (23,290 B); charter unfrozen 10/28 |
| META (methodology) | 5,005 | none | none | FROZEN 7/10, do not spawn |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | THESIS (canonical) | five load-bearing vectors, masking framework, K-shape Selection and Tariff siblings, Path C, Path PC | yes |
| Convergence / scoring | THESIS:280, :322; STATUS:65-97 | 14 vectors on a 5-point scale, 52/70; independence map: about 10 roots | yes |
| Invalidation / exit | THESIS:399-446, :358-369 | two-leg full kill (re-specced v2.6.6), per-vector downgrade triggers, fast one-month table, CRL-20/21 masking windows | yes |
| Thresholds | CLAUDE:226-235, STATUS dashboard, PREDICTIONS `Instrument` | 13.74% bar retired; CRL-30 flow ≥7.50% | yes |
| Predictions | `thesis/PREDICTIONS.tsv`, 11 columns incl. Invalidation and Instrument | 36 rows CRL-01 to CRL-36: 12 OPEN, 11 MISSED, 5 NO-VERDICT, 4 RETIRED, 3 CONFIRMED, 1 MIXED; event-driven cadence declared on line 2 | yes |
| Cross-agent routing | CLAUDE:102, :201-222 | signals to WALTER; analysis and packets direct to recipient inbox; `outbox/` for PROME asks | yes |
| Sub-agent governance | TEAM.md, SPAWN_PROTOCOL.md, child inboxes | catalyst-driven spawns; standing / dossier / frozen | fleet-unique |
| Agent-local checks | `consistency_check.py` (A, B, D, E, F, G), `board_gap.py`, `roadmap_index.py --check` | closeout gates, exit 1 blocks commit | yes |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `thesis/THESIS.md` § Exit / Invalidation Rules (:399-426) | full thesis: claims <220K for 8+ weeks AND card flow into 90+ (HHDC `Page 14 Data`) falls two consecutive quarters by ≥100bp total; shadow grade mandatory | THESIS:2 `**Version:** 2.6.7 \| **Updated:** 2026-11-25` | standing count `CURRENT STANDING: 0 OF 2` (:414); current grade on STATUS:3 ("NOT FIRED") |
| THESIS § Fast Early-Warning Kill (:358-369) | one-month vector moves (V5, V12, V10, V16, convergence) | inherits THESIS:2 | score change + CHANGELOG entry + STATUS mirror (V5 4→3 executed 11/25) |
| THESIS § Convergence Score per-vector triggers (:280-) | single-vector partial invalidation (e.g. V1 <12% two quarters) | inherits THESIS:2 | vector score cell, STATUS:65-97 |
| THESIS masking windows (:431-432) | CRL-21 intermediate (MISSED 11/06), CRL-20 outer Q1 2027 (OPEN, 1%) | dated in-row | prediction Status + THESIS version bump |
| `thesis/PREDICTIONS.tsv` col 9 Invalidation | per-prediction kill | line 1 `# Last real data refresh: 2026-11-25` | Status token CONFIRMED / MISSED / MIXED / RETIRED / NO-VERDICT |
| `thesis/TRADEDOWN_INSTRUMENTS.md` | V8 trade-down hypothesis (Tier 1 can only disconfirm) | `**Created 2026-09-05, Will-directed re-base.**` (:3) | STATUS:58 row tally (October 2/3 AGAINST) |
| `sub_agents/{DOC,GIG,PHAN,POLLY,POP}/workbook/PREDICTIONS.tsv` | child predictions; in boot step 7b's due-scan | each child header | child Status cell; resolved by the child's next spawn, not a CARL edit (CLAUDE:81) |

Do not scan as live rails: `thesis/CHANGELOG.md` (audit log), `KILL_RULE_RESPEC_2026-08-15.md` (ratified derivation), `HHDC_Q3_2026_GRADING_CARD_TEMPLATE.md` (still titled TEMPLATE), `handoff_RED/` (RED grades).

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| Two-tier desk: seven sub-agents with own charters and ledgers; LEDGER_GLOB extends staleness scans into `sub_agents/*/workbook/` | CLAUDE:287; LEDGER_GLOB:5-6 | better (layer governed by TEAM.md and Check E across tiers) |
| No position file; L4 trade leg met by routing | TRADE:1; CLAUDE:261 | by design |
| Charter states the thesis as "v2.6.6 at 2026-10-28"; THESIS is v2.6.7 since 11/25 | CLAUDE:271; THESIS:2 | debt (minor, owner lane) |
| Charter caps STATUS at 250 lines; binding limit is the 32,550 B read cap | CLAUDE:158, :257 | debt: stated cap is the non-binding one |
| `consistency_check.py` docstring says Check B is unbuilt; `check_b` exists and the charter lists six checks | consistency_check:12, :794; CLAUDE:112 | debt (docstring only) |
| TEAM roster rows date DOC and GIG to Aug 10; child headers say 10/28 and 10/29 | TEAM:49-50; TEAM:17 declares rows hand-written snapshots | debt |
| Three CARL packets in child inboxes are 34 days old (GIG, PHAN, POP); TEAM calls age over 30 days a finding | TEAM:33; STATUS:107 | debt |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why it matters | Evidence |
|---|---|---|---|
| 1 | Kill leg 2 reads HHDC `Page 14 Data` only; never Page 28; one vintage per grade | the kill rule was ratified on this instrument | THESIS:404, :406 |
| 2 | Shadow grade (as-written vs re-spec) on every card | the two counts start one apart; divergence must stay visible | THESIS:424 |
| 3 | Leg 1 filters nothing now; leg 2 is the whole kill | do not cite the conjunction as screening | THESIS:416 |
| 4 | 13.74% card bar is dead; CRL-30 is the successor | never re-arm on 13.74% | CLAUDE:207, :232 |
| 5 | Six FROZEN `workbook/` ledgers; KB.tsv is the only live parent ledger | appending to a frozen ledger reintroduces rot | CLAUDE:100; VX:1 |
| 6 | Mirror pairs: THESIS → STATUS matrix (Check B), PREDICTIONS.tsv → PREDICTIONS_MIRROR (Check A); CATALYSTS → CALENDAR hand-verify only | canonical wins; Check B still reads STATUS | CLAUDE:176-179 |
| 7 | `ROADMAP.md` index is generated; edit `ROADMAP_THREADS.md` and rebuild | hand edits are overwritten; `--check` gates closeout | CLAUDE:77, :105 |
| 8 | `board_log.tsv` stays at `AGENTS/CARL/board_log.tsv` | `walter_doctor.py` reads that path with no fallback | CLAUDE:74; board_log:2 |
| 9 | Before a non-acting BOARD/WALTER disposition, grep OPEN-prediction instruments; a match allows only `acted` or dated `deferred` | prior miss | CLAUDE:68, :71 |
| 10 | Never pipe `boot.py` to `tail`/`head` | a slow run looks dead | CLAUDE:79 |
| 11 | `board_gap.py --closeout` runs unconditionally; a clean result proves logging, not review | fail-closed BOARD control | CLAUDE:109 |
| 12 | Child predictions resolve at the child's spawn, never by a CARL edit; CARL holds the pen on child cards | two-tier ownership | CLAUDE:81; TEAM:35 |
| 13 | META FROZEN, do-not-spawn; PHAN and POP dossier-mode | a packet to META has no reader | TEAM:37 |
| 14 | `handoff_RED/`: CARL stages, RED owns | never maintain | CLAUDE:269 |
| 15 | NEXUS_BRIEF rewritten only when a figure, threshold or send/wait changed; last write-back; pin equals STATUS HEAD | WQ-719 A / WQ-721 A | CLAUDE:111 |
| 16 | A skipped mandatory check makes the closeout partial; record NOT RUN, never PASS | honesty contract | CLAUDE:91, :93 |

Old-profile items that are **dead**: charter 48,543 B (now 45,180 B); "CRL-01..CRL-30, 15 OPEN" (now 36 rows, 12 OPEN); STUE STATUS 124,067 B (now 69,632 B, scoped read at READS:679); `boot.py` mtime staleness (now root `ledger_staleness.py`, boot:144); seven past-dated docket rows (none); "WALTER does not deliver to `inbox/WALTER/`" (lane live since 9/11, CLAUDE:68); NEXUS_BRIEF every session (now on change only); charter "v2.5.1"; PHAN charter FROZEN (unfrozen 10/28); every old line anchor.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (row dated 2026-12-02 after this cutoff). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | CLAUDE.md sections (T1) |
| L1 current judgment | STATUS:2-3, :109-112 |
| L2 logging | `workbook/KB.tsv` (last KB-CARL-663, 12/01); PREDICTIONS.tsv `Date_Made` |
| L3 convergence | THESIS:280-335; STATUS:65-97 |
| L3 exit rules | THESIS:399-446, :358-369 |
| L3 predictions resolving | PREDICTIONS.tsv Status and `Date_Resolved` (CRL-32 MISSED 11/25, CRL-34 CONFIRMED 11/17) |
| L3 dated falsification | § 3b rows; `docket/CATALYSTS.tsv` |
| L4 trade leg | no book (TRADE:1, CLAUDE:261); TERRY packets (not read here) |
| L4 signals flowing | NEXUS_BRIEF.md; CLAUDE:201-215 send table |
| L5 clean closeouts | SCRATCH.md checks list; STATUS bytes against 32,550 B; consistency_check exit |
| L5 sub-agent layer | child STATUS headers (§ 2 table); TEAM roster |
| L5 mechanical QC | N/A (WQ-181 ②) |

`upgrades/CARL_CARD.md` was not re-read.

## 7. Open questions / comprehension gaps

1. **FLEET_MAP open list**: the row names CRL-23, 28, 29, 30, 31, 35, 36; the ledger also has CRL-10, 12, 13, 20 and 22 OPEN (several at 1%).
2. **Q3 HHDC card**: the Q3 kill grade (NOT FIRED) is on STATUS:3; the `thesis/` card is still titled TEMPLATE. Where the graded card lives, and whether it was frozen before the 11/10 print, is unverified.
3. **READS.tsv**: I found READS rows for STUE and PHAN under CARL's tree but none with CARL as reader. Whether CARL's own boot reads are declared elsewhere was not checked.
4. **Not read**: `ROADMAP_THREADS.md`, `ROADMAP_BACKLOG.md`, `SPAWN_PROTOCOL.md`, `SIGNAL_INTAKE.md` past their heads; the domain pull scripts; child charter interiors; `upgrades/CARL_CARD.md`.
5. **Root clutter**: `ARCH_REPORT_2026-06-26.md`, `STARTUP_2026-09-16.md`, `2026-07-16_gas-4dollar-crossing-card.md` at the desk root; retirement test not run.
6. **After the cutoff**: the FLEET_MAP L5 / M raise and any 12/02 CARL session.
