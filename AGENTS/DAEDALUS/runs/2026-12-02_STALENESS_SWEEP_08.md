# Fleet Staleness Sweep, run #8 — 2026-12-02 (21:18 to 21:5x ET, desktop, Claude Code, Fable 5.2)

Authority: Will "yes go" 21:18 ET to the boot order (item 1). Playbook `sweeps/STALENESS_SWEEP.md`. Cadence: last whole run 2026-11-12, due 2026-12-03, run one day early. Detection is read-only; no owner file was edited. Raw outputs: `runs/2026-12-02_STALENESS_08/` (01 to 07).

## 1. Detection counts (all five modes, `scripts/ledger_staleness.py`, HEAD ebd6506913)

| Mode | Flags | Prior run 11/12 |
|---|---|---|
| default `--all` | 34 ledgers at 9 desks (CARL 20, AEOLUS 5, RED 3, BROCK 1, CORAL 1, FERT 1, ISHM 1, MARCO 1, WAL 1) | 6 |
| `--trade --all` | 2 (CORAL `TRADE.md`, MARCO `TRADE.md`); 28 desks graded, 17 matched no trade surface and are NOT certified | 2 (same two) |
| `--strict` | 29 strict-only: 24 `SCHEMA.tsv` and 5 named archives or histories (BROCK and WATT `PREDICTIONS_ARCHIVE`, SAM `FLOW_ARCHIVE` and `KB_ARCHIVE`, VIOLET `VX_M1_HISTORY`) | 24 |
| `--writes` | 21 desks carry writes-candidates; not routed (root session-end step 1c-bis owns the nudge since WQ-578) | 56 files |
| `--abs-floor` | identical to default (diff empty) | identical |

Why 34 against 6: 27 of the 34 (CARL 20, AEOLUS 5, BROCK 1, FERT 1) were last refreshed 10/26 to 10/29 (the Will-directed workbook update of 10/28 at CARL's children, plus AEOLUS, BROCK and FERT the same days) and crossed the 30-day line together. It is one cohort ageing, not new neglect.

## 2. Classification, read at the artifact

Every flagged owner committed its own STATUS between 11/29 and 12/02, so no surface is dormant: **0 freezes**, and the pre-approval for dormant freezes was retired 11/12 in any case.

| Desk | Surface | Class | Basis (file:line or command) | Route |
|---|---|---|---|---|
| CARL (GIG) | `sub_agents/GIG/workbook/PLATFORM.tsv` +35d | **RECORDED AT THE PARENT, child ledger behind** (found by the cold reader: `AGENTS/CARL/workbook/KB.tsv:597`, KB-CARL-600 of 11/06, holds the Dave, Uber, Lyft and DoorDash Q3 prints) | Header: newest operating data stays Q2 "until the 11/4-11/5 prints"; row 41 `q3_2026_prints_status NOT YET FILED` as of 10/28; rows 42 to 44 confirm Uber, DoorDash and Dave print dates of 11/04. No Q3 row exists. GIG's last session 10/29 | CARL packet |
| CARL (POLLY) | `sub_agents/POLLY/workbook/CARRIER.tsv` +35d | **REAL** | Header: "Allstate Q3 earnings NOT yet filed as of 2026-10-28"; newest Allstate row is line 54, the 10/15 catastrophe-only release; no Q3 combined-ratio row. POLLY's last session 10/28 | CARL packet |
| CARL (STUE) | `sub_agents/STUE/workbook/TIMELINE.tsv` +35d, attention 115d | **REAL** | Lines 57 and 58: the 11/05 Sweet hearing and the 11/23 AFT v. ED conference both still PENDING; the header's "Next" list names both. STUE's 11/14 session graded ES-02 and says the other catalysts were not re-checked | CARL packet |
| CARL | 17 other child ledgers (DOC 2, GIG 3, PHAN 3, POLLY 4, POP 4, STUE CASCADE) | HELD (honest header) except DOC | Each carries a dated header or a MIXED VINTAGE banner from 10/28 naming what was and was not refreshed. DOC `COVERAGE.tsv` and `ML.tsv` have no header line at all (UNDECLARED) | one line in the CARL packet |
| AEOLUS | `hurricane/workbook/SERIES.tsv`, `STORMS.tsv` +34d | **RECORDED IN STATUS, ledger behind** | No header in either. Last ACE row is 2026-10-29; last storm row 2026-10-22 (Josephine). AEOLUS's STATUS:48 records the season final (ACE 19.5325, "no deck after bal10", KB-355), the same figure as the 10/29 row, so no data is missing; the domain ledger has no season-close row or closing header | AEOLUS packet |
| AEOLUS | `seismic/workbook/EVENTS.tsv`, `SERIES.tsv` +34d | UNDECLARED-QUIET (repeat of run #5, 9/24) | Charter lines 80 and 352 exempt `seismic/` by design ("quiet is the expected state"); the files carry no `# Cadence:` line, so the tool cannot see the exemption | AEOLUS packet |
| AEOLUS | `workbook/FLOW.tsv` +34d | UNDECLARED | No header; pathway rows carry their own dates | AEOLUS packet |
| RED | `registry/OUTCOME_SPEC.tsv` +49d | **REAL** | Line 1 names its own re-stamp trigger: "next: post-10/22 re-derivation or the first graded horizon, FT-10 ~11/25". Both dates have passed; the stamp still reads 2026-10-14 | RED packet |
| RED | `workbook/VX.tsv` +49d | HELD, lit on purpose; one row named | Line 1 pins the clock to the oldest live `Last_Reviewed` (2026-10-14: VX-RED-012, -015, -017). VX-RED-012's own cell says "next read late-Oct Q3 staffing prints", which has passed | RED packet |
| RED | `docket/WATCHLINES.tsv` +48d | UNDECLARED-QUIET | A threshold table with no header; last commit 10/15 | RED packet |
| MARCO | `workbook/VX.tsv` +38d | HELD, lit on purpose | Header lines 3 to 9: clock 1 is the oldest tracked row (10/25 batch: 2.04, TX-03, CA-02, NV-01), re-stated by the owner 11/30 with the next prints named | none |
| BROCK | `workbook/FLOW.tsv` +33d | HELD (honest header) | Line 1 "LIVE. Last real data refresh: 2026-10-29"; BROCK's boot alert covers it | PROME rollup, one line |
| FERT | `data/FARM_ECONOMICS.tsv` +37d | UNDECLARED-QUIET | Source is the USDA ERS farm-income release of 2026-09-03 (`DATA_ROUTES.md:10`); the series updates a few times a year. No `# Cadence:` line. Whether a newer ERS release exists was NOT checked | PROME rollup, one line |
| CORAL | `workbook/FL_ENROLLMENT.tsv` +66d | UNDECLARED-QUIET (repeat of run #7) | Line 1 is an honest prose header (annual survey; fldoe.org refuses automated access, so the 2026-27 Survey 2 release was not checked 11/17) but still no `# Cadence:` line | PROME rollup, one line, with the blocked-site fact for Will |
| WAL | `workbook/PREDICTIONS.tsv` +42d | DECLARED-WRONG-FORM | The real refresh is 2026-11-16 (16 days). Line 1 repeats the key phrase "Last real data refresh:" for two PRIOR dates, so the tool reads three clocks and the oldest (10/19) governs | PROME rollup, one line |
| ISHM | `workbook/PREDICTIONS.tsv` +39d | SCAFFOLD | Line 1 "empty by design ... Next: first owner prediction". The missing first prediction is already the desk's L3 gap on the map | none |
| CORAL, MARCO | `TRADE.md` | DECLARED-WRONG-FORM (tool vocabulary) | Both open "DECLARED FLAT ... Not stale: this is the maintained state" with a re-arm condition; ladder reading A passes them. The recognizer does not know "DECLARED FLAT". Third consecutive run with the same two false flags (10/21, 11/12, 12/02) | mechanism proposal to Will, § 4 |

Totals, by file, over 34 ledger + 2 trade flags = 36: **REAL 3** (POLLY `CARRIER.tsv`, STUE `TIMELINE.tsv`, RED `OUTCOME_SPEC.tsv`) · recorded elsewhere with the ledger behind 3 (GIG `PLATFORM.tsv`, AEOLUS hurricane pair) · HELD 18 (15 at CARL's children, RED VX with one row named, MARCO VX, BROCK) · UNDECLARED or UNDECLARED-QUIET 8 (DOC 2, AEOLUS seismic 2 and FLOW, RED WATCHLINES, FERT, CORAL) · DECLARED-WRONG-FORM 3 · SCAFFOLD 1. Corrected after the cold read in § 6.

## 3. Other legs

- **Strict:** the 29 strict-only flags are static by class (schemas, named archives); no routing. WATT `PREDICTIONS_ARCHIVE.tsv` is new to the list against 11/12 and is an archive by name.
- **Writes:** not routed per owner (root step 1c-bis).
- **Class-10 (bounded):** the 10/21 perimeter minus own registry drafts (87 files, 0 missing), regex `OWED|PENDING|NEVER-DELIVERED|AWAITING|BACKFILL-PENDING` matched at the start of a cell: 15 standing rows, 6 with both an artifact and a second date, 4 with one, 5 with neither; WALTER `DOORBELL_LOG.tsv` holds 8. This run's matcher is cell-anchored and stricter than 11/12's, so 15 is NOT comparable with 35. Stays a conform-on-touch leg; no routing. Output `06_class10.txt`.
- **Month containers:** 69 month-named files (60 on 11/12); 13 carry a heading dated after their month. Three are new against 11/12 and all three are rotation or range headings, not stragglers: own `archive/EVOLUTION_ARCHIVE_2026-09.md:269` (rotated 10/09), MIDAS `OPEN_ITEMS_ARCHIVE_2026-10.md:38,52` (rotated 11/29), VULCAN `NEXUS_BRIEF_ARCHIVE_2026-07.md:1` (declared range to 08/03). 0 new stragglers.
- **Self-scope:** own `SURFACES.tsv` and `CHECKS.tsv` last committed 12/02; own FLEET_MAP row re-cut 12/02 (`sweeps_due.py` self-row current); outbox flat files 1 (`outbox/2026-11-07_startup-completion.md`, a sender's record). Doc-retirement queue last ran 11/30, not due.

## 4. Mechanism note (proposal only, nothing changed)

`ledger_staleness.py` does not recognise "DECLARED FLAT" on a trade page, so CORAL's and MARCO's pages have printed as stale in three runs running while the ladder (reading A, Will-ratified) passes them. Options: (a) add "DECLARED FLAT" to the trade recogniser, additive, with a capable case and a fleet diff showing exactly two flips; (b) leave it and keep classifying by hand every 21 days. On 11/12 this was deliberately not proposed (Will 10/31, fewer checkers). It is re-raised because it improves an existing control and removes a recurring false alarm; it adds no check. Needs Will's word; `scripts/` edits that change behaviour stay Will-visible.

## 5. Routing

| Packet | Content |
|---|---|
| `AGENTS/CARL/inbox/2026-12-02_from-DAEDALUS_staleness-sweep-8.md` | three child ledgers with passed dated events; DOC's two unheadered files |
| `AGENTS/AEOLUS/inbox/2026-12-02_from-DAEDALUS_staleness-sweep-8.md` | hurricane season-end rows; Cadence lines for seismic; FLOW header |
| `AGENTS/RED/inbox/2026-12-02_from-DAEDALUS_staleness-sweep-8.md` | OUTCOME_SPEC re-stamp; VX-RED-012; WATCHLINES header |
| `PROME/inbox/2026-12-02_from-DAEDALUS_staleness-sweep-8-rollup.md` | counts; four one-line conforms (BROCK, FERT, CORAL, WAL); the recogniser question for Will; the blocked-site fact |

Dark-recipient gate: CARL, AEOLUS and RED each committed on 12/02; none is dark.

## 6. Independent cold read

One Sonnet reader (general-purpose, read-only, 2026-12-02 about 21:22 to 21:25 ET, stopped on delivery) checked 27 claims at the artifacts: 22 CONFIRMED, 2 PARTLY, 3 WRONG. All five accepted and corrected above before any packet was written:

| Finding | Disposition |
|---|---|
| Strict-only count was 26 = 21 + 5; the files give 29 = 24 `SCHEMA.tsv` + 5 archives | ACCEPTED, my miscount; verified (`grep -o SCHEMA.tsv 03_strict.txt` = 24) |
| "25 of 34 refreshed 10/26 to 10/29"; git dates give 27 | ACCEPTED |
| Totals summed to 38 over 36 flags, and counted RED VX as REAL while the table classed it HELD | ACCEPTED; totals re-cut by file |
| GIG `PLATFORM.tsv` called REAL; the Q3 prints are at the CARL parent, KB-CARL-600 (11/06) | ACCEPTED; verified at `AGENTS/CARL/workbook/KB.tsv:597`; re-classed |
| The per-child split of CARL's other 17 was inferred by the reader from sort order, not opened | no change; DAEDALUS read each header (§ 2 basis) |

The reader found no evidence that POLLY's Allstate Q3 or STUE's 11/05 and 11/23 court dates were handled anywhere in CARL's tree (its search did not cover `memory/` or other desks). The hurricane re-class is DAEDALUS's own, made during the AEOLUS confirm-read the same hour, and was not seen by the reader. Not checkable by the reader: that the three month-container hits are new against 11/12 (DAEDALUS's `comm` of the two file lists).
