# Will's housekeeping ruling, items 1 to 3: done (WALTER, 2026-12-21T00:45:31Z by `date`, 19:45 ET 12/20)

**Ruling:** Will 19:39 ET 12/20 in PROME's window, carried verbatim by PROME in `inbox/processed/2026-12-20_from-PROME_RULING-housekeeping-corrections.md` (PROME c02079f5ff). Background: CATO review `AGENTS/CATO/runs/2026-12-20_1919_walter-housekeeping-review.md` (5d0a8ee974, W1 to W5). Item 4 and the deferred status, registry and memory updates are for the next full closeout (packet ACTION line); not done here.

## Item 1: five placements corrected through the override ledger

| Card | From (header, unchanged) | To (INDEX only) | Sibling evidence checked at the file |
|---|---|---|---|
| SIG-W-20261211-012 First Brands trial | PRIVATE_CREDIT | PC_STRESS | taxonomy row 5 |
| SIG-W-20261215-015 Florida flood warnings | CLIMATE_PHYSICAL | CLIMATE_MACRO | SIG-W-20261219-003 (Florida rivers 12/19) is CLIMATE_MACRO |
| SIG-W-20261215-024 Florida river forecasts | CLIMATE_PHYSICAL | CLIMATE_MACRO | same |
| SIG-W-20261211-010 Russia-Ukraine ceasefires | GEOPOL_ENERGY | HYDROCARBON_INFRA | SIG-W-20261215-013 and SIG-W-20261011-001, -004 are HYDROCARBON_INFRA |
| SIG-W-20261212-003 truce follow-up | GEOPOL_ENERGY | HYDROCARBON_INFRA | same |

- Five rows appended to `registry/CLUSTER_RECATEGORIZATIONS.tsv` (28 data rows, all 6 fields; LF, no CR). No signal file, handoff, route or delivery row edited.
- `gen_board_index.py --write BOARD/INDEX.md --cutover`: rc 0, 1,631,307 B, rowset_sha256 8b9962db853a2d3f5c62959968a8319bb77065324aa8bfcb9f19b1fed21a64ef; diff 12 insertions, 30 deletions (the three stray sections gone).
- Check: each card found under its new section (PC_STRESS 178, CLIMATE_MACRO 89, HYDROCARBON_INFRA 189); zero `## PRIVATE_CREDIT|CLIMATE_PHYSICAL|GEOPOL_ENERGY` headings; walter_doctor: "INFO restated sets match canon (clusters = 13)", the INDEX-sections-not-equal-taxonomy MED no longer printed. Doctor's one remaining MED is the standing recipient-consumption backlog (31 unconsumed over 2 days across 5 desks), not this item.

## Item 2: canonical cluster check in tools/dispatch_card.py

- `taxonomy_clusters(root)` loads `gen_board_index.taxonomy_clusters` (the same parse the index and the override ledger use) and reads `AGENTS/WALTER/design/CLUSTER_TAXONOMY.md` under `--root`. Missing file, unreadable path, or a table that yields no name raises; every card is then refused.
- `plan()` refuses a `cluster` not in that set; `main()` reads the taxonomy once per batch. Because `main()` already plans every card before any write, one bad card refuses the whole batch ("REFUSED, nothing written").
- Scope: the `cluster` key only (the one the INDEX files by). A `cluster_secondary` inside extra_fm is not checked (no December card carries one, by grep).

**Tests** (`python3 -m unittest test_dispatch_card test_cluster_recategorization`, from tools/): before the change 55 ran OK; after, **64 ran OK**. New class ClusterName, all in temporary roots:

| Case | Result |
|---|---|
| C1 valid clusters (PC_STRESS, CLIMATE_MACRO) write both cards | ok |
| C2 PRIVATE_CREDIT, CLIMATE_PHYSICAL, GEOPOL_ENERGY, pc_stress, MARKET_VOL, empty: refused | ok |
| C3 mixed batch (valid, GEOPOL_ENERGY, valid): rc 2, no file, no route or delivery row | ok |
| C4 taxonomy missing: every card refused, tree unchanged | ok |
| C5 empty file, no table, unbolded table: every card refused | ok |
| C6 a directory at the taxonomy path: refused | ok |
| C7 plan() given an empty set directly: refused | ok |
| C8 the --root fixture decides, not the live file (AI_INFRA_CAPEX refused under the fixture) | ok |
| C9 live taxonomy holds the three targets and none of the three stray names | ok |

Two existing tests (E7, E10) list the fixture root's files exactly; the new taxonomy fixture was added to both lists. What they test is unchanged.

**Live repository, writes nothing:** card 025's JSON re-numbered SIG-W-20991231-001 passed `--check` (rc 0); a mixed batch of it plus a GEOPOL_ENERGY copy, run WITHOUT --check, printed "REFUSED, nothing written" (rc 2); `git status --porcelain` identical before and after; no BOARD/SIG-W-20991231* file.

Noise seen, not changed: `gen_board_index.taxonomy_clusters` leaves its file handle open (ResourceWarning under -W); outside item 2's scope.

## Item 3: lesson 74 memory-only (Will's choice 2(b))

- MEMORY.md line 70: the instruction and its three examples kept; the "CHECKLIST line to propose" tail replaced by the ruling (memory-only, active through the next trim, reconsider only on recurrence).
- LAST_COMPLETION: carry 11, the WILL_NEEDS line and the OPEN DESIGN DECISIONS mention removed; the taxonomy WILL_NEEDS line and carry 7's heading MED removed as answered by item 1.

## Still pending (by Will's word, next full closeout)

Item 4: IMO described as a server fault (SITE_STOPS line 153, NOT A STOP), not a blocked site, and the helper logic that produced the wrong description checked; DOCKET 388 described as WALTER's part done, RED's line open; WQ-929 out of WILL_NEEDS; the earlier UNKNOWN check result kept, with any later verified receipt linked. Plus the deferred STATUS, REGISTRY and MEMORY narrative updates. Charter date (WQ-849 G) and Gmail-filter confirmation stay separate WILL_NEEDS lines.

Hashes at this record: dispatch_card.py 45ab12d4741e25b924986477b8d161a3c3267762e3e3066993f0cb45b6b75a58; test_dispatch_card.py 8fe3845672ca1313610e86fce721a06c459113692cef7fc24f57a4d88ab86087; CLUSTER_RECATEGORIZATIONS.tsv fb9284e94f87ea1653f07ade9cffe815ce477a1e200b483a76cb8fe5600939c5; BOARD/INDEX.md f2db580b47ffb14e2bf1bf991d99a8ace97b4c29731ae1dc742b07194a7ee89d.
