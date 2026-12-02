# Agent Profile — SAM

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `thesis/THESIS.md` (§ CURRENT STATE, section map, § KEY THRESHOLDS, § PREDICTIONS), `thesis/PREDICTIONS.tsv` (preamble head, header, Status column of all 35 rows), `MEMORY.md` (section map), `STATUS_REFERENCE.md` (section map), `red/{CHALLENGES,COUNTER_THESIS,LOG}.md`, `MOF_INTERVENTION_PLAYBOOK.md`, `RECONCILIATION.md`, `TRADE.md`, `STRATEGY.md`, `NEXUS_BRIEF.md`, `docket/{CALENDAR.md,CATALYSTS.tsv,PREDICTION_SCHEDULE.json}`, `workbook/LEDGER_CADENCE.md`, `CLAUDE_PROVENANCE.md`, `MAINTENANCE.md`, `SIGNAL_INTAKE.md`, `LAST_COMPLETION.md`, `INFRA_AGENDA.md`, `scripts/boot.py` and `scripts/closeout_check.py` (docstrings, modes, step table) · listed only: `research/`, `inbox/`, `archive/`, `evals/`, `reports/`, `workbook/` ledgers, sub-agent memory files, `thesis/CHANGELOG.md`, `thesis/timeline/`
**Staleness:** refresh when ANY fires — (a) `thesis/THESIS.md` line 1 stops reading `# SAM THESIS — v1.7` (a successor frame promoted); (b) the charter's `## ` section list changes from {GLOSSARY, IDENTITY, SPAWN PROTOCOL, MESSAGING, OUTPUT RULES, DOMAIN SCOPE, CROSS-AGENT SIGNALS, KEY THRESHOLDS, FILES}; (c) the set of boot reads in `CLAUDE.md` § Boot steps 1-6 changes from {THESIS § CURRENT STATE, STATUS whole, CALENDAR forward rows, TIMELINE last two blocks, MEMORY whole, `boot.py --predictions`}; (d) the `HISTORICAL AS OF 2026-08-07` banner leaves `TRADE.md` or `STRATEGY.md`, or SAM's FLEET_MAP Class leaves `Market` · day clock: 60 days.
*Machine-evaluable:* `cd /home/willi/Research-workspace && head -1 AGENTS/SAM/thesis/THESIS.md; grep '^## ' AGENTS/SAM/CLAUDE.md | tr '\n' '|'; echo; sed -n '/^### Boot/,/^### Inbox/p' AGENTS/SAM/CLAUDE.md | grep -oE '^[0-9]+a?\. \*\*[^*]+' | tr '\n' '|'; echo; grep -c 'HISTORICAL AS OF 2026-08-07' AGENTS/SAM/TRADE.md AGENTS/SAM/STRATEGY.md; grep -P '^SAM\t' AGENTS/DAEDALUS/FLEET_MAP.tsv | cut -f2`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Japan macro: JGBs, BOJ policy, the yen, the carry trade, Japanese institutional flows | `CLAUDE.md:3` |
| Role | Parallel risk vector: Japan can transmit stress to US markets on its own; links LIQUID (insurer repatriation → Treasuries) and HENRY (carry unwind → VIX) | `CLAUDE.md:4`, `:31` |
| Class | Market (FLEET_MAP Class column); ROSTER lists SAM under DOMAIN ACTIVE (descriptive axis) | FLEET_MAP SAM row; `PROME/ROSTER.md:63` |
| Current answer | No Japan-led carry unwind; the live risk is USD/JPY 160 and a MOF operation; first completed close above 160 since 9/1 on 12/1, so the intervention leg is LIVE as a risk state, not a forecast | `STATUS.md:9`, `:11` |
| Frame | Thesis v1.7: v1.6 carry-convexity tail retired to LOW 2026-08-07; no successor frame; book FLAT | `thesis/THESIS.md:1`, `:6`; `STATUS.md:86` |
| Staff | Three own sub-agents, spawned on command, not roster desks: KOYOMI (docket), KURA (workbook), METSUKE (trade-doc staleness) | `CLAUDE.md:19`; `RECONCILIATION.md:45` |

Changed since the prior body: the "no live frame" answer now carries a live risk state (USD/JPY 160), and the charter was rewritten rules-only on 2026-11-30.

## 2. File anatomy

Tracked at cutoff: **1,420 files, 54,768,270 B** (`git ls-tree -r -l 46bee4f26c AGENTS/SAM/`).

| Folder | Files | Bytes | Holds |
|---|---:|---:|---|
| `research/` | 513 | 45,344,914 | `outputs/` (509) dated research packages and grades; 83% of desk bytes |
| `inbox/` | 559 | 1,664,880 | WALTER cards and packets; 10 unprocessed at cutoff, rest in `processed/` |
| root | 23 | 1,540,189 | charter, STATUS tiers, MEMORY, TRADE/STRATEGY, playbook, logs |
| `workbook/` | 48 | 1,298,637 | `KB.tsv` 269,364 B, script-written TSVs, KURA files, `boj_ois_reviews/` |
| `reports/` | 58 | 1,178,156 | per-session reports |
| `evals/` | 47 | 899,700 | frozen-scenario evals; Will runs them (`CLAUDE.md:220`) |
| `thesis/` | 19 | 860,684 | THESIS, PREDICTIONS, CHANGELOG 247,001 B, pre-registrations, candidates, `timeline/` |
| `archive/` | 74 | 804,644 | retired material (listed only) |
| `scripts/` | 34 | 477,880 | `boot.py`, `closeout_check.py`, fetchers, `lib/`, `tests/` |
| `docket/` | 12 | 350,762 | CALENDAR, CATALYSTS, RELEASES, KOYOMI files, review and ruling packets |
| `red/` | 5 | 127,354 | RED's rail; SAM reads, never edits |
| `outbox/` 14 · `insurers/` 8 · `proposals/` 2 · `messages/` 2 · `registry/` 1 · `audits/` 1 | | 92,788 · 79,869 · 23,938 · 6,201 · 10,349 · 7,325 | |

| Key file | Bytes | Role |
|---|---:|---|
| `CLAUDE.md` | 20,129 | Rules-only charter; reasons moved to `CLAUDE_PROVENANCE.md` (43,202 B, cold) (`CLAUDE.md:6`) |
| `STATUS.md` | 22,774 (70.0% of 32,550) | HOT: VIEW table `:5-13`, LIVE MARKET DATA `:19-36`, KEY THRESHOLDS `:56-66`, PREDICTIONS `:90-98` |
| `STATUS_REFERENCE.md` | 26,725 (82%) | WARM, on demand, citable (`:8`); holds the WQ-162 USD/JPY basis `:69` |
| `STATUS_ARCHIVE.md` | 151,141 | cold |
| `MEMORY.md` | 23,465 (72.1%) | 80 lines; Feedback / Findings / References / Session Notes; ends on NEXT SESSION `:43` |
| `thesis/THESIS.md` | 38,556 | over cap; boot reads § CURRENT STATE only (`CLAUDE.md:41`); history → `THESIS_HISTORY_v1.6.md` |
| `thesis/PREDICTIONS.tsv` | 118,865 | 43-line `#` preamble, header `:44`, 35 data rows `:45-79` |
| `thesis/timeline/TIMELINE.md` | 152,812 | last two dated blocks only (`CLAUDE.md:44`) |
| `docket/CALENDAR.md` / `CATALYSTS.tsv` | 27,386 / 4,058 | human / machine twins, kept identical (`CLAUDE.md:81`) |
| `TRADE.md` / `STRATEGY.md` | 55,005 / 74,473 | bannered HISTORICAL since 2026-08-07 (`:3` each) |
| `board_log.tsv` | 155,586 | WALTER card disposition log (`CLAUDE.md:59-60`) |

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Thesis structure | `thesis/THESIS.md` § CURRENT STATE `:3`, PILLAR AUDIT `:13`, US TRANSMISSION `:46`, OIL-IN-YEN `:90` | Four pillars with per-pillar verdicts (Pillar 4 BROKEN `:39`); "the question a successor must answer" left open | Rich; successor deliberately blank |
| Convergence / scoring | `STATUS.md` VIEW table `:9-12`; CARRY UNWIND PROBABILITY `:70-72` | No matrix. Live view as table rows; BOJ December "about 80% hike" marked unscored (`:12`); Aug-7 7d/30d/60d decomposition declared historical, "no fresh probability system declared" (`:72`) | Absent as a handle |
| Invalidation / exit | `STATUS.md:11` "What would change the view"; `thesis/THESIS.md:124-125` fired CFTC gates; `red/CHALLENGES.md` | Dated fired/open legs in the VIEW table; fired gates kept in place | Rich |
| Thresholds | durable `CLAUDE.md:179-190`; live `STATUS.md:56-66`; structural `thesis/THESIS.md:108` | Charter says current values live in STATUS; STATUS rows carry observation dates | Rich |
| Predictions | `thesis/PREDICTIONS.tsv`; `boot.py --predictions` (`CLAUDE.md:46`); sidecar `docket/PREDICTION_SCHEDULE.json` | 9-column TSV; scoreboard `STATUS.md:92` "16 CONFIRMED / 16 FAILED / 1 special / 1 qualified / 1 OPEN [SAM-33]" | Rich record, idle pipeline |
| Cross-agent routing | `CLAUDE.md:98-113`, send table `:160-171`, receive `:175`; `NEXUS_BRIEF.md` | Signals via WALTER; analysis and packets direct into recipient inbox (`:100`) | Rich |
| Session handle | MEMORY NEXT SESSION `MEMORY.md:43`; STATUS `:3` header | Top-of-file write stamp, no trailing BOTTOM LINE | Equivalent |

**Open predictions at cutoff (Status column, all 35 rows):** exactly one OPEN row, **SAM-33** (`PREDICTIONS.tsv:50`): no BOJ emergency or unscheduled long-end capping of a gradual super-long rise through 2026-12-31, 72%. Status tokens: CONFIRMED 12, FAILED 16, OPEN 1, RESOLVED 2, RESOLVED CONFIRMED 1, and one each of the three qualified tokens on SAM-25, SAM-28, SAM-39. Last registration SAM-42 (FAILED 10/31, `PREDICTIONS.tsv:79`).

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md:11` "What would change the view" | the working view (intervention leg live / dormant; unwind check) | `:3` "**Last written: 2026-12-01 19:02 ET" | inline "**FIRED 12/1: a completed close above 160 (leg live).**" then an Open list |
| `STATUS.md:56-66` KEY THRESHOLDS | live threshold states | `:3` write stamp; per-row dates | 🔴 row text ("COMPLETED CLOSE above 160"); retired gates kept as "Moot" (`:66`) |
| `thesis/THESIS.md:108-125` KEY THRESHOLDS | structural gate set, incl. fired CFTC −108K/60% and −153K/85% | `:3` "## CURRENT STATE (rewritten 2026-11-30" | "🔴 **FIRED 2026-08-07 — leg-1 invalidation MET" written in the row (`:124`) |
| `thesis/PREDICTIONS.tsv` (SAM-33) | BOJ let-run call | preamble `:3` "# As of 2026-10-31 / 2026-11-01 JST" | Status / Date_Resolved / Outcome columns; due 2026-12-31 in `docket/PREDICTION_SCHEDULE.json` |
| `red/CHALLENGES.md` | thesis, adversarially; 1 OPEN key, CH-012, final at the 2026-12-30 MOF close (`:7`) | `:4` "**Last RED sweep:** 2026-10-01" | per-key status; closed in place with resolution named (`:12`) |
| `red/COUNTER_THESIS.md` | v1.6.1, historical | `:1` "FROZEN 2026-08-17" | frozen record; not a live surface |
| `MOF_INTERVENTION_PLAYBOOK.md` S1 `:12` | intervention attribution method | `:7` "**September 8 integration:**" | method only; live marks in STATUS (`:5`) |

## 4. Deviations from standard (+ why)

| Deviation | Verdict | Evidence |
|---|---|---|
| Rules-only charter with verbatim provenance companion | Better: 42 → 20 KB with zero lines lost (commit message) | `CLAUDE.md:6`; `ef33056bf3` |
| THESIS over the read cap, read by section | Equivalent: charter forbids a whole read | `CLAUDE.md:41` |
| Three-tier STATUS (hot / warm / cold) | Better: separates "current but not boot-read" from superseded | `STATUS_REFERENCE.md:8` |
| No convergence matrix; view carried as probability rows marked unscored | Debt in handle; honest because no frame is live | `STATUS.md:12`, `:72` |
| Live BOJ December view (~80%) unscored while only SAM-33 is OPEN | Debt: calibration pipeline idle since SAM-42 (9/29) | `STATUS.md:12`, `:92` |
| Sub-agents have no boot-time staleness check | Debt: dark 10/20 → 11/30 with nothing to detect it; caught only on Will's ask | `ef33056bf3`; charter mentions sub-agents only at `:19`, `:81`, `:84`, `:90` |
| `RECONCILIATION.md` still the June 16 text, listed live in FILES | Debt (age); routing to sub-agents is by design, not a defect | `CLAUDE.md:216`; `40c839d17a` |
| `workbook/LEDGER_CADENCE.md` frozen at the 9/14 audit and no longer named by the charter | Debt: its BIS_GLI row reads 2026-Q1; ledger holds 2026-Q2 | `LEDGER_CADENCE.md:7`; `BIS_GLI.tsv` tail |
| Charter boot reads not declared in `PROME/registry/READS.tsv` | Fleet-level gap (no SAM row) | READS.tsv at cutoff |
| Own closeout checker, labelled PROVISIONAL | Equivalent: "a PASS is a structural pre-filter only" | `CLAUDE.md:88`; `closeout_check.py:29` |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Evidence | Old-profile item |
|---|---|---|---|
| 1 | Money fields in TRADE/STRATEGY are Will's; METSUKE forbidden to edit them | `METSUKE.md:74`; `TRADE.md:61` | kept (line numbers moved) |
| 2 | PREDICTIONS preamble (`:1-43`): count-correction guard `:2`, HIGH-CONFIDENCE FAILURES `:24`, CLOSED-AS-RESOLVED-SPECIAL `:35`. Never compact | `PREDICTIONS.tsv:24`, `:35` | kept (now 43 lines, was 39) |
| 3 | Fired gates written in place, never deleted | `thesis/THESIS.md:124`; `STATUS.md:66` | kept; the STATUS "USD/JPY 160 VOID" row is gone |
| 4 | R = −188,077, not −180,000; percentage labels moved, contract gates did not | `TRADE.md:6`, `:11-12` | kept |
| 5 | USD/JPY basis is WQ-162: own hourly bars, completed London-labelled sessions; never `fetch.py` daily | `CLAUDE.md:54`; `STATUS_REFERENCE.md:69`; `STATUS.md:68` | kept; moved from STATUS to STATUS_REFERENCE |
| 6 | CALENDAR and CATALYSTS identical in content; scripts read CATALYSTS; closeout checks A/B/C enforce it | `CLAUDE.md:81`; `closeout_check.py:62` | new |
| 7 | NEXUS_BRIEF rewritten only on change, and then as the last write | `CLAUDE.md:86` | new |
| 8 | Totan chart changes fail closed until reviewed; OIS 25bp equivalents are not probabilities | `CLAUDE.md:52` | new |
| 9 | `red/` read, never edit | `CLAUDE.md:17`, `:219` | kept |
| 10 | Sub-agents propose, SAM applies; both rollers run after a sub-agent run, never `--all` while one is live | `CLAUDE.md:90` | kept; the "do not merge the rollers" reason now lives in `CLAUDE_PROVENANCE.md` |
| 11 | Script-owned TSVs: verify with `boot.py --tools`; MANUAL-ONLY list keeps the drift flag signal | `CLAUDE.md:209`, `:223` | kept |
| 12 | PROME inbox is `PROME/inbox/` | `CLAUDE.md:14`, `:101` | kept |
| 13 | Two RED CH-0NN namespaces collide at CH-004/005/009/010/011; say which | `red/CHALLENGES.md:15` | kept (line moved from `:12`) |
| — | **Dead:** the two named STATUS redirects (old `STATUS.md:108-114`); STATUS is now 100 lines and carries no such section. Consumer re-check not done | STATUS at cutoff | dead |

## 6. Maturity snapshot

Grade lives in `AGENTS/DAEDALUS/FLEET_MAP.tsv` (SAM row). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 charter | `CLAUDE.md` whole; `CLAUDE_PROVENANCE.md` only for a reason |
| L1 current state | `STATUS.md:3-13` (write stamp, VIEW table) |
| L2 record | `workbook/KB.tsv`, `board_log.tsv`, `thesis/CHANGELOG.md` (by commit) |
| L3 convergence | `STATUS.md:9-12`, `:70-72` (no matrix; see section 4) |
| L3 exit rules / falsification | `STATUS.md:11`, `:56-66`; `thesis/THESIS.md:108-125` |
| L3 predictions | `thesis/PREDICTIONS.tsv:44-79`; `STATUS.md:90-98` |
| L4 trade leg | `STATUS.md:86-88` (FLAT; re-entry needs a separately argued thesis, review and Will approval); TRADE/STRATEGY banners |
| L4 signals | `CLAUDE.md:160-171`; WALTER packets in `outbox/` and recipients' inboxes; `NEXUS_BRIEF.md:3` |
| L5 | new registration on the live BOJ / USD/JPY question; STATUS and MEMORY under 70% at a closeout; independent read of CALENDAR vs CATALYSTS (FLEET_MAP Next_upgrade) |

## 7. Open questions / comprehension gaps

1. Did TERRY decide NO TRADE on the 12/1 USD/JPY 160 packet? Not visible from SAM's tree.
2. CALENDAR vs CATALYSTS lockstep not read line by line; only heads and counts (CATALYSTS 18 data rows).
3. Sub-agent specs and memories (KOYOMI 142,900 B, KURA 238,908 B, METSUKE 366,647 B) listed, not read; run numbers taken from `ef33056bf3`'s message.
4. `research/outputs/` (509 files, 83% of bytes) has no stated retirement scope; not adjudicated.
5. Whether `RECONCILIATION.md` was run after the 12/1 close (two-direction receipt) not checked.
6. `SIGNAL_INTAKE.md` is "not in use" (`CLAUDE.md:221`) yet WALTER is named as its consumer (`SIGNAL_INTAKE.md:5`); whether WALTER still reads it not checked.
7. Not read: `thesis/timeline/`, `CHANGELOG.md` bodies, `insurers/`, `evals/`, `reports/`, the pre-registration documents, `scripts/` other than boot and closeout, tests.
