# Agent Profile — HANS

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `CLOSEOUT.md`, `LAST_COMPLETION.md`, `DISPATCH_LOG.md`, `SESSION_LOG.md`, `CHARTER_PROVENANCE.md`, `thesis/KILL_TREE.md` (head, summary tables, section list), `thesis/ECB_2026-09-10_{PREREGISTRATION,GRADE}.md` and `KILL_TREE_ROTATED_2026-10-21.md` (banners), `registry/THRESHOLDS.tsv` (header, all 17 IDs, T-07 and T-16 state cells), `registry/HANS_T_FIRED_LOG.tsv` (all 8 rows: state and dispatch), `registry/README.md` (head), `workbook/PREDICTIONS.tsv` (header, state per row), headers and status counts of `VX`, `FLOW`, `KB`, `ML`, `PUBLISHED`, `HNS09_Q3_RESULTS`, `THRESHOLDS_HISTORY`, `board_log.tsv`; docstrings of all 8 `scripts/` files plus the `doc_audit` check list and the `closeout_check` STEPS table; `PROME/ROSTER.md` and `PROME/registry/READS.tsv` HANS rows · listed only: `inbox/` (312 files, 5 unprocessed), `outbox/`, `archive/`, `sources/`, `domain/sources/`, `research/`, `reports/`, `prompts/`, older `workbook/*.md` blocks.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the SPAWN PROTOCOL step set changes (today: 0 boot.py, 1 STATUS, 1a R1 corrections check, 2 execute, 3 write back) · (T3) any of `CLOSEOUT.md`, `thesis/KILL_TREE.md`, `registry/THRESHOLDS.tsv`, `registry/HANS_T_FIRED_LOG.tsv`, `SESSION_LOG.md`, `DISPATCH_LOG.md` disappears, a root-level TRADE file appears, or the pre-registration loses its HISTORICAL banner · (T4) the header of `registry/THRESHOLDS.tsv` or `workbook/PREDICTIONS.tsv` changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} H=AGENTS/HANS && echo "T1 $(git show $R:$H/CLAUDE.md | grep '^## ' | sed 's/^## //' | cut -d' ' -f1-2 | tr '\n' '|')" && echo "T2 $(git show $R:$H/CLAUDE.md | sed -n '/^## SPAWN PROTOCOL/,/^## CLOSEOUT/p' | grep -oE '^[0-9]+[a-z]?\.' | tr '\n' '|')" && echo "T3 $(for f in CLOSEOUT.md thesis/KILL_TREE.md registry/THRESHOLDS.tsv registry/HANS_T_FIRED_LOG.tsv SESSION_LOG.md DISPATCH_LOG.md; do git cat-file -e $R:$H/$f 2>/dev/null && printf 1 || printf 0; done) trade=$(git ls-tree --name-only $R $H/ | grep -ci trade) prereg_banner=$(git show $R:$H/thesis/ECB_2026-09-10_PREREGISTRATION.md | head -5 | grep -c HISTORICAL)" && echo "T4 reg=$(git show $R:$H/registry/THRESHOLDS.tsv | head -1 | tr '\t' ',') pred=$(git show $R:$H/workbook/PREDICTIONS.tsv | head -1 | tr '\t' ',')"`
*Values at cutoff:* T1 = IDENTITY, SPAWN PROTOCOL, CLOSEOUT PROTOCOL, `YYYY-MM-DD —` (a packet template inside a code block, CLAUDE:72), OUTPUT RULES, DOMAIN SCOPE, CROSS-AGENT SIGNALS, KEY THRESHOLDS, PMI →, ENERGY TRANSMISSION, FILES · T2 = 0, 1, 1a, 2, 3 · T3 = 111111, trade=0, prereg_banner=2 · T4 = `threshold_id,metric,band,sustain,cadence,scannable,value_basis,current_value,as_of,state,recipient_chain,notes` and `Pred_ID,Date_Made,Prediction,Confidence,Timeframe,Resolve_By,Anchor_Type,Status,Date_Resolved,Outcome,Notes`.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | European macro through the U.S.-market lens: PMIs, ECB, flows, energy, sovereign spreads, EU bank/private credit, political risk | CLAUDE:3 |
| Class / tier | Market (FLEET_MAP); Tier-2, spawned as needed (ROSTER) | ROSTER:120, :130 |
| UK | In: gilts, BoE, UK sovereign/LDI. BOND takes anything time-critical | CLAUDE:4 |
| EU bank / private credit | Will-ruled full depth 2026-08-28; `HANS-T-14` is the fire trigger | CLAUDE:102-103 |
| Not owned | Japan → SAM, China → ZHAO, U.S. macro → HENRY, military → HAWK | CLAUDE:117-120 |
| Energy | TTF, storage, LNG only as a cost/inflation input; oil is BRENT's | CLAUDE:187 |
| Position surface | none; views reach TERRY by packet (four TERRY packets 11/23 to 12/02 in `outbox/delivered/`) | tree listing |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 10 | 237,858 | charter, STATUS, CLOSEOUT, LAST_COMPLETION, DISPATCH_LOG, SESSION_LOG, CHARTER_PROVENANCE, board_log.tsv, two 2026-06 revival relics |
| registry/ | 6 | 107,098 | THRESHOLDS (17 rows), FIRED_LOG (8 fires), THRESHOLDS_HISTORY (cold), corrections receipts, README, ML dup-ID list |
| thesis/ | 4 | 98,528 | KILL_TREE (live), rotated kill tree, ECB 9/10 pre-registration and grade (both HISTORICAL) |
| workbook/ | 36 | 837,936 | VX, FLOW, KB, ML, PREDICTIONS, PUBLISHED, HNS09 results, dated rotated blocks |
| scripts/ | 8 | 219,960 | boot, fetch_eu, doc_audit, closeout_check, finding_check, hns09_grade, pmi_ism_lead_test, test_hans |
| research/ · reports/ | 15 · 2 | 148,702 · 19,980 | analytical memos; two 2026-08-28 reports |
| inbox/ | 312 | 825,089 | 5 unprocessed at cutoff (WQ-806 ruling + 4 WALTER SIGs of 12/02) |
| outbox/ | 56 | 139,895 | `delivered/` packet copies; `closed_undelivered/` |
| archive/ · sources/ · domain/ · prompts/ | 6 · 10 · 5 · 1 | 48,714 · 247,105 · 144,221 · 4,411 | listed only |

Key sizes: `CLAUDE.md` 24,293 B · `STATUS.md` 22,391 B (137 lines) · `registry/THRESHOLDS.tsv` 29,645 B · `thesis/KILL_TREE.md` 35,240 B · `scripts/test_hans.py` 88,518 B.

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | `thesis/KILL_TREE.md` claims C-1 to C-4 + STATUS CARRY FORWARD | four claims, each with a kill table; dated re-grade summary tables on top | rich |
| Convergence / scoring | `workbook/VX.tsv` (71 rows; 29 RETIRED or FROZEN) + `FLOW.tsv` (10 chains) | banded Yellow/Orange/Red per vector, `Status` cell; no composite row | rich, no composite |
| Invalidation / exit | KILL_TREE verdicts; registry exit rules (e.g. T-07 L3 exit WQ-636 A) | per-claim verdict token + one-line why | rich; T-16 has no exit rule (STATUS owed #47) |
| Thresholds | `registry/THRESHOLDS.tsv` canonical; charter table is bands-only mirror | `scannable` class per row; 6 of 17 daily-scannable; T-12 uninstrumented | rich |
| Predictions | `workbook/PREDICTIONS.tsv` (HNS-01 to 16) + STATUS § PREDICTIONS | `Resolve_By` + `Anchor_Type`; Brier in STATUS | rich |
| Cross-agent routing | fired log `dispatched_to`/`dispatch_artifact` (recipient-tree paths); `DISPATCH_LOG.md`; `board_log.tsv` for inbound | fire → packet in recipient's `inbox/` | good |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `thesis/KILL_TREE.md` | C-1 long-end term premium · C-2 PMI→ISM lead · C-3 storage/energy (KILLED) · C-4 bank channel quiet | line 2: `**Last re-graded:** 2026-12-02 (hans-1202 …` | verdict cell in the top `RE-GRADE <date> — SUMMARY` table: ✅ HOLDS / 🟠 WEAKENED / 🔴 KILLED |
| `registry/THRESHOLDS.tsv` (T-16, T-17 are declared falsifiers of the energy-only inflation read) | the "overshoot is entirely energy" read (CLAUDE:155) | `as_of` column per row | `state` cell, e.g. `WATCH FIRED 2026-11-18 … HANS-F-008, OPEN` |
| `registry/HANS_T_FIRED_LOG.tsv` | whether a band fired | `fired_date` + `as_of` columns | `state` OPEN / CLOSED <date> / SUPERSEDED-BY-<id> |
| `workbook/PREDICTIONS.tsv` | individual calls | `Date_Made`, `Resolve_By`, `Date_Resolved` | `Status` OPEN / RESOLVED / HIT / MISS + `Outcome` |

Not scanner surfaces: `thesis/ECB_2026-09-10_PREREGISTRATION.md` and `_GRADE.md` are bannered HISTORICAL (event resolved 9/10); `thesis/KILL_TREE_ROTATED_2026-10-21.md` is a cold verbatim snapshot.

## 4. Deviations from standard (+ why)

| # | Deviation | Verdict |
|---|---|---|
| 1 | No composite convergence score; banded vectors only | equivalent; opposite-signed channels would net out |
| 2 | No TRADE file; TERRY receives level statements by packet | equivalent (N/A for desk) |
| 3 | Charter carries a bands-only threshold mirror; registry wins on disagreement, `doc_audit` C1 enforces | better than a value mirror |
| 4 | Every sovereign threshold is a spread AND a level leg; T-09/T-10 are compound | better (fleet-transferable) |
| 5 | Desk-local closeout (`CLOSEOUT.md` + `closeout_check.py`) naming root 1b–1e; runner prints RAN/FAILED and says it does not certify | better |
| 6 | Session narrative split to `SESSION_LOG.md` (not boot-read); `doc_audit` C14 forbids per-session headings in STATUS | better |
| 7 | `PREDICTIONS.tsv` `Status` mixes RESOLVED (HNS-01 to 05) with HIT/MISS (HNS-06 onward) | debt: a reader keyed on RESOLVED undercounts graded rows |
| 8 | `registry/README.md` still says "14 rows" and "6 of the 14"; the registry has 17 | debt: stale count on a registry companion (the charter's 17 is right) |
| 9 | `THRESHOLDS.tsv` is 29,645 B, about 91% of the 32,550 B cap, and WALTER reads it whole | debt, owner-tracked (STATUS owed #49) |

## 5. Load-bearing context / DO NOT TOUCH

1. **Registry is authoritative; the charter table carries bands, never levels** (CLAUDE:147-149). A level written into the charter table fails `doc_audit` C1.
2. **ID sequences** `HANS-T-`, `HANS-F-`, `HNS-`, `VX-HANS-`, `KB-HANS-`, `ML-HANS-` are cited across desks. `ML.tsv` has legacy duplicate IDs (max 486, list in `registry/ML_LEGACY_DUP_IDS.txt`); C12 guards new ones; do not renumber (STATUS owed #23).
3. **FROZEN/RETIRED VX rows (29 of 71)** are excluded by design; append to `Notes`, never assign (CLAUDE:209).
4. **`T-12` is uninstrumented and never counts toward a clean board; `T-14` is qualitative but fed.** Do not merge their classes (registry/README:30).
5. **PMI and core-inflation rows take the FINAL, never the flash** (CLAUDE:182, :205).
6. **The PMI capex-vs-demand regime caveat is retracted;** `pmi_ism_lead_test.py` keeps it refuted (CLAUDE:177). Do not revive it.
7. **Backdated fire rows keep their caveats** (`HANS-F-002` note "BACKDATED AT REGISTRY CREATION").
8. **`PUBLISHED.tsv` is append-only; superseded values are the instrument** (CLAUDE:207).
9. **Inbox: one file at a time, never bulk-move; no inbox processing on normal spawns** (CLAUDE:48, :63).
10. **`test_hans.py` runs on a temp copy of the desk** since 11/30 (CLAUDE:200; commit `a4dc431306`); a test that writes the live tree is a regression.
11. **Pre-registration and grade are frozen history;** never re-date their levels.

Old items now dead: the LIQUID "no onward routing until the FSR is read at primary" constraint (FSR read 9/5, ESRB 9/19, CLAUDE:103); the edit-lock as a live obligation (event resolved, file bannered HISTORICAL); the "27 FROZEN/RETIRED rows" count (29 now). The old F-4 (BRENT never received the energy fires) is closed: F-003/F-004 now cite a BRENT-tree packet.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (`HANS` row). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L1 live state + judgment | STATUS:2 (Updated line), :7 CARRY FORWARD, :130 TWO-SENTENCE SUMMARY |
| L2 structured record | `workbook/PREDICTIONS.tsv`, `KB.tsv`, `VX.tsv`, `board_log.tsv` (last rows) |
| L3 convergence | `workbook/VX.tsv` `Status` column; FLOW.tsv |
| L3 exit rules | `registry/THRESHOLDS.tsv` notes per row (T-07 exit; T-16 none, STATUS:119) |
| L3 predictions resolving | STATUS:78-91; PREDICTIONS `Status`/`Outcome` |
| L3 dated falsification | KILL_TREE:2-12 |
| L4 trade leg / signals | fired log `dispatch_artifact`; recipient trees (TERRY, BOND, BRENT, LIQUID inboxes) |
| L5 clean closeouts, current | `LAST_COMPLETION.md` line 3; `CLOSEOUT.md` step list; commit cadence |

## 7. Open questions / comprehension gaps

- Not run (by brief): `boot.py`, `doc_audit.py`, `test_hans.py`, `closeout_check.py`. The 150-test count is a `def test_` count, not a passing run.
- `doc_audit.py`: the charter says 14 checks; the docstring lists C1 to C14 but I did not confirm each is wired into the run.
- VX matrix not read row by row; status counts only. Some `Status` cells are non-canonical (`PARTIAL-SUPERVISOR-BLIND`, `NA-WRONG-UNIT`); not checked against STATE_VOCABULARY.
- `REVIVAL_PLAN_2026-06-22.md`, `COMPLETED_RP-HANS-1.txt`, `prompts/HANS_BATCH_1.md` sit at root/live paths; not checked for retirement eligibility.
- WQ-806 A (T-16 exit rule, T-15 leg (b) on CP0722) is in `inbox/` undrained at cutoff; encoding is expected at the 12/17 wake. Not verified beyond the file's presence.
- `KILL_TREE.md` is 35,240 B; whether any boot step reads it whole was not checked (READS.tsv lists no KILL_TREE row).
