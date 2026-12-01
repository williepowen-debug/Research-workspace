# Retired 2026-11-30 — DAEDALUS document-retirement queue, run #3 (+9d over the 30d cadence)

Root rule: >60 days old AND not boot-read AND not referenced by a live doc → `git mv` to own `archive/`. Own directory only. Old path `AGENTS/DAEDALUS/<p>` → new path `AGENTS/DAEDALUS/archive/retired_2026-11-30/<p>` (relative path preserved).

## Method (2026-11-30, HEAD c2bd95f91d)

| Step | Count | Rule |
|---|---|---|
| Tracked files outside `archive/` and `processed/`, last commit before 2026-10-01 | 288 | age leg, by git commit date (never mtime) |
| No qualifying reference | 137 | `git grep -F` by basename (by `dir/basename` where the basename is not unique in the repo), archives and processed inboxes excluded. A referrer qualifies if it is a protocol or boot doc, a script, a live register (DOCKET, GATES, WILL_QUEUE, PATTERNS, FLEET_MAP, CHECKS, SURFACES, REGISTRY), or any file committed since 2026-10-01 that is not itself a candidate. Inventories, evidence JSON/TXT, history ledgers and the 10/21 staleness evidence do not qualify (root Data Hygiene clause ②) |
| After structural exclusions | 89 | not moved by design: test fixtures (`tests/`, `scripts/tests/fixtures/`), `outbox/delivered/` (FROZEN in place), `upgrades/*_CARD.md`, `profiles/_prior/`, `scorecards/` (a dated series), `registry/` |
| Closed under links | 43 | a file referenced by any non-archived, non-inventory file that is not itself moving stays (a retained older record still links to it); a file inside a package sub-directory moves only if the whole directory moves |
| After sibling-set check | 23 | a file stays when siblings of the same record set stay: PRODUCTION_REVIEW_2026-09-17 readers, GATE_BASIS_SWEEP_01 strangers, 2026-09-08 CLOCK_SWEEP / INBOX / NEXT_STEPS sets, VIOLET_REFRESH readers, SAM and BRENT 2026-08-17 review sets, HOMER_REVIEW_PLAN, WAR_TRIAD_REVIEW |

No clause ① case found: none of the 23 is the registered artifact of a pending dated event (no OPEN DOCKET, GATES or WILL_QUEUE row cites any of them; that is the register grep above).

## Moved (23)

- `builds/YURI_INTENT_LEDGER_DRAFT.tsv`
- `design/2026-08-15_LEDGER_STALENESS_REGISTERED_SURFACES_SPEC.md`
- `design/2026-09-17_SPAWN_PROTOCOL_COMPACTION_PLAN.md`
- `design/2026-09-17_SPAWN_PROTOCOL_COMPACTION_READER.md`
- `runs/2026-09-03_OPEN_TASKS_SWEEP.md`
- `runs/2026-09-05_FLAG_DISPOSITION_ASSESSMENT.md`
- `runs/2026-09-08_BOOT_CATCHUP.md`
- `runs/2026-09-12_BOARD_LOG_UNBOUNDED_CLASS.md`
- `runs/2026-09-12_CODEX_FALSE_GREEN_REPAIR.md`
- `runs/2026-09-12_INBOX_DISPOSITIONS.md`
- `runs/2026-09-12_L247_F2_F5_RECHECK.md`
- `runs/2026-09-12_L258_OPERATOR_MISMATCH_SWEEP.md`
- `runs/2026-09-12_L294_ORIGIN_PROOF_SWEEP.md`
- `runs/2026-09-12_SL5e_REALISATION_PLAN.md`
- `runs/2026-09-14_INBOX_DISPOSITIONS.md`
- `runs/2026-09-14_L355_L354_L349_RC_SEVERITY_SPLIT.md`
- `runs/2026-09-14_RED_FT11_INDEPENDENT_VERIFICATION.md`
- `runs/2026-09-17_INBOX_DISPOSITIONS.md`
- `sweeps/DARK_CENSUS_2026-08-11.md`
- `upgrades/BRENT_AUDIT_2026-07-28.md`
- `upgrades/DAEDALUS_SELF_AUDIT_2026-08-17.md`
- `upgrades/DAEDALUS_SELF_AUDIT_2026-08-17_READER_REPORTS.md`
- `upgrades/WP1_TALOS_REPORT_2026-07-10.md`

## Not moved

265 of 288 stay in place: 151 with a qualifying reference, 48 structural exclusions, 46 link-held, 20 sibling-held. `upgrades/DAEDALUS_SELF_AUDIT_2026-08-17.md` and its `_READER_REPORTS.md`, held on 10/28 as a pair, moved together here; their only remaining inbound is OTTO's 10/25 `CONSUMERS_RAW.txt`, which is evidence. The two `scripts/ledger_staleness.py` docstring citations named in `archive/retired_2026-10-28/README.md` are unchanged and still hold their two files.

Limits: the reference test is textual (a file reached only by a glob or a directory listing is caught by the structural exclusions above, not by the grep); no file content was read for this pass; nothing outside `AGENTS/DAEDALUS/` was touched.
