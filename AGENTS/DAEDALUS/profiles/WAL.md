# Agent Profile — WAL

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `AGENTS/WAL/CLAUDE.md`, `STATUS.md` · by head and structure: `MEMORY.md`, `THESIS.md` (header), `CHANGELOG.md` (top), `CHARTER_REFERENCE.md` (§ FILES), `INDEX.md`, `AGENTS.md`, `POSITIONS.md`, `NEXUS_BRIEF.md`, `REGINALD_CHANNEL.md` (top), the three Q3 frame/rule files and the Q2 frame (heads), `EARNINGS_PREP.md`, `SCENARIOS.md`, `WEAKNESSES.md`, `LEADERSHIP.md`, `MARKET/TRADE_LOG.md`, `FRAUD/STATUS.md`, `workbook/PREDICTIONS.tsv` (all rows' Status), `KB.tsv` (header, scripted counts), `MI3_SERIES.tsv`, `RETIRED_CLAIMS.tsv`, `DRIFT_HISTORY_2026-10-14.json` (review date), `board_log.tsv`, `registry/corrections_receipts.tsv`, five check scripts plus `market_tracker.py` and one test file (docstrings, exit logic), WAL's rows in `PROME/registry/READS.tsv`, `PROME/ROSTER.md`, DOCKET L1327, TERRY `SETUPS.tsv:24` · listed only: `research/`, `sources/`, `archive/`, `inbox/processed/`, `outbox/delivered/`, `FRAUD/` bodies, the one-shot research scripts
**Staleness:** refresh when ANY fires — a `TRADE.md` or a new `*GRADING_FRAME*`/`*RESCORE_RULE*` file appears at the desk root, or `POSITIONS.md` loses its FROZEN line 1 · the charter's `## ` section list changes (now IDENTITY · RUNTIME AND DELIVERY · OUTPUT RULES · DOC OWNERSHIP · DOMAIN SCOPE · CROSS-AGENT SIGNALS · GIT PROTOCOL · FILES) · the set of paths in WAL's `READ` rows of `PROME/registry/READS.tsv` changes · WAL's FLEET_MAP Class changes from Market · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && ls AGENTS/WAL/TRADE.md AGENTS/WAL/*FRAME*.md AGENTS/WAL/*RESCORE*.md 2>&1; head -1 AGENTS/WAL/POSITIONS.md | cut -c1-40; grep '^## ' AGENTS/WAL/CLAUDE.md | tr '\n' '|'; echo; grep -P '^READ\tWAL\t' PROME/registry/READS.tsv | cut -f3 | sort | tr '\n' ' '; echo; grep -P '^WAL\t' AGENTS/DAEDALUS/FLEET_MAP.tsv | cut -f2`

---

## 1. Identity

| Field | Value (evidence) |
|---|---|
| Domain | Western Alliance Bancorporation (NYSE: WAL), single-name bank specialist (`CLAUDE.md:3`); "You own one bank, deeply" (`:11`) |
| Class | FLEET_MAP Class **Market** (ladder); ROSTER responsibility class **EVENT-DRIVEN SPECIALIST**, cadence print-driven (`PROME/ROSTER.md:100,107`). Different axes, not a conflict |
| Role | Owns the WAL thesis and calibration record, pre-registered print grading, MI3, the FRAUD/ litigation arc and `workbook/` (`CLAUDE.md:120`). Signals REGINALD, TERRY, OTTO/BROCK, OZK (`:4`) |
| Not owned | cohort, KRE, FHLB, peers → REGINALD; First Brands → OTTO; private credit → BROCK; macro → HENRY/LABOR (`:122`) |
| Trade seam | WAL never sizes; a "trade idea, trigger NOT fired" packet goes to TERRY, Will decides (`:140`) |
| Current judgment home | `STATUS.md:7-20` (v2.5, composite 11/25 since the 2026-12-08 vector review; line refs re-found 2026-12-09); version owner is `THESIS.md:3` |
| Signature discipline | frozen pre-registered frames, graded verbatim, with the PREDICTIONS leg named in the delivery contract (`:20`) |

## 2. File anatomy (tracked at cutoff: 447 files, 17,914,696 B)

| Path | Files / bytes | Holds | Read how |
|---|---|---|---|
| `CLAUDE.md` | 21,156 B | boot 0–7c, execute 8, close checklist, signal table | whole every boot |
| `STATUS.md` | 26,140 B, 139 lines (80% of 32,550 B read cap) | CURRENT blocks, JUDGMENT, CONVERGENCE MATRIX `:98-109`, EXIT RULES `:111-122`, NEXT CARRIERS `:124-135` | whole |
| `MEMORY.md` | 9,296 B | one handoff block, open question first | whole |
| `THESIS.md` / `CHANGELOG.md` | 69,553 / 75,921 B | thesis v2.5; header line 3 is machine-read | header + top entry |
| `CHARTER_REFERENCE.md` | 7,453 B | § DOC OWNERSHIP and § FILES moved out of the charter | on demand |
| `INDEX.md` · `AGENTS.md` | 7,896 · 1,045 B | cold-start nav · Codex shim | on demand |
| `NEXUS_BRIEF.md` | 21,256 B | pinned to a STATUS commit, last write of a session | written at close |
| `REGINALD_CHANNEL.md` | 34,068 B | pair log, newest entry first | top-scan only |
| `POSITIONS.md` | 10,090 B | FROZEN 2026-11-29 history table (10/19 legs) | checked by script |
| Frames and rules (7 root files) | Q2 frame, PREPRINT_RECON, EARNINGS_PREP (frozen), Q3 print frame, Q3 10-Q frame, Q3 re-score rule, Q2 10-Q read | graded or spent; no Q4 frame at cutoff | task-scoped |
| `workbook/` | 7 files, 524,265 B | `KB.tsv` 369,452 B (302 rows: 125 ACTIVE, 177 SUPERSEDED), `PREDICTIONS.tsv` (8 rows), `RETIRED_CLAIMS.tsv`, `MI3_SERIES.tsv`, `MARKET_TRACKER.tsv`, `KB_INDEX.md`, `DRIFT_HISTORY_2026-10-14.json` | via scripts |
| `scripts/` | 13 files, 111,794 B | 5 boot checks + `market_tracker.py` + 2 tests + 5 dated one-shot research scripts | executed |
| `research/` | 77 files, 2,214,075 B | grade reports, read-across records | listed |
| `sources/` | 126 files, 12,952,418 B | primary extracts (binaries gitignored) | listed |
| `archive/` | 53 files, 967,777 B | verbatim crc/sha rotations | listed |
| `inbox/` | 104 files, 217,828 B | 1 loose packet (PROME 12/02, after the last session); 79 processed, 23 WALTER processed | boot step 6/7b |
| `outbox/` | 29 files, 109,469 B | `delivered/` copies | listed |
| `FRAUD/` | 7 files, 136,194 B | records with dated riders | listed |
| others | `STATUS_ARCHIVE.md` 72,450 · `MEMORY_ARCHIVE.md` 66,484 · `board_log.tsv` 10,921 · `MARKET/` 831 · `registry/` 166 · `reports/` 8,435 B | | |

No `TRADE.md`, `LESSONS.md`, `CALENDAR.md` or `SCRATCH.md`.

## 3. Per-dimension local representation

| Dimension | Where | Form |
|---|---|---|
| Thesis | `THESIS.md:3` header; `SCENARIOS.md`; `WEAKNESSES.md` (counter-case) | v2.5, EV $76.60, PT $52-77; CHANGELOG entry required for every THESIS edit (`CLAUDE.md:80`) |
| Convergence | `STATUS.md:83-94` | six vectors, V2 excluded, composite 11/25 (13/25 until 2026-12-08: V1b magnitude 4 to 3, V4 3 to 2, `research/2026-12-08_vector-review.md`, KB-WAL-307); weights, EV and PT unchanged; two cells refreshed 2026-12-09 on WAL's consumer-check packet, rest of the profile is the 12/02 read |
| Invalidation / exit | `STATUS.md:111-122` § EXIT RULES | six rows, State column; stamp `:113` |
| Thresholds | STATUS EXIT RULES + charter signal table `CLAUDE.md:130-140` | MI3 ≥25%, WAL-01/02 letters, $99M charge-down |
| Predictions | `workbook/PREDICTIONS.tsv` | 8 rows. **OPEN (5): WAL-03, WAL-04, WAL-05, WAL-06, WAL-07** (made 2026-11-16, Resolve_By 2027-01-31 or 2027-03-01, each with an anchor type). Resolved: WAL-01, WAL-02 RESOLVED-INVALIDATED; REG-15 RESOLVED-FAILED |
| Logging | `KB.tsv` (per-row `Stale_By`, two-clock header), `RETIRED_CLAIMS.tsv`, CHANGELOG, `board_log.tsv`, corrections receipts | combination watch rows `combo:<theme>` in KB (`CLAUDE.md:71`) |
| Trade surface | none live at the desk; NOT-FIRED packets to TERRY; `POSITIONS.md` frozen | TERRY `SETUPS.tsv:24` `MGMT-WAL65P-DEC18`, source "WAL / REGINALD" |
| Boot reads | 25 `READ WAL` rows, `PROME/registry/READS.tsv:548-572` | declared 2026-10-22 |

## 3b. Invalidation-surface inventory

| Surface | Kills / flips | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md` § EXIT RULES (`:111-122`) | Bear-medium kill, Bear-fast kill, Bear CONFIRM, Thesis RETIRE, GATE-REG-T02, Robinhood guard | `:113` "*Kill rail re-derived: 2026-10-22 ... Re-checked 10/28: no carrier has landed since, no state changed.*" (stale: rows below it record the 10-Q, the 11/04 Call Report and the 11/05 retirement) | State cell: `**FIRED 8/7**`, `**NOT FIRED**`, `**TERMINAL**`, `**RETIRED 2026-11-05**` |
| `workbook/PREDICTIONS.tsv` | each row's Invalidation column | line 1 `# Last real data refresh: 2026-11-16 ...` | Status `RESOLVED-INVALIDATED` / `RESOLVED-FAILED` + `Date_Resolved` + Outcome text |
| `workbook/MI3_SERIES.tsv` | Bear-fast (MI3 < 25%) | line 2 `# Last real data refresh: 2026-11-04 ...` | new quarter row; the kill is recorded in STATUS, not here |
| `CHANGELOG.md` | thesis version flips | top heading `## 2026-11-29 — pointer only; v2.5 unchanged (no re-mark)` | new dated entry with a version bump |

Spent, do not scan as live: `Q3_PRINT_GRADING_FRAME_2026-09-24.md`, `Q3_10Q_GRADING_FRAME_2026-09-24.md` (graded 10/19-10/30) and `Q3_10Q_RESCORE_RULE_2026-10-22.md` (applied 10/30; frozen once the 10-Q appeared, rule `:5`). No Q4 frame exists at cutoff; its appearance is a staleness trigger.

## 4. Deviations from standard (+ why)

| Deviation | Verdict |
|---|---|
| Kill rail in STATUS; outcome→weight mapping in a separate dated frozen file | better: per-carrier files cannot be edited after the event |
| Drift found by tree scan plus a reviewed identity baseline, not a fold list (`derived_drift_check.py`) | better; harvestable |
| No TRADE.md; positions in `FORGE/STATUS.md`; trade ideas as NOT-FIRED packets to TERRY | equivalent under root (position truth off-repo); L4 trade evidence thin |
| `kb_expiry_check` exits 0 always; `predictions_due_check --quiet` prints nothing when clean and exits 1 only with `--strict`; `derived_drift_check` prints a clean line but returns 0 in every path | **debt** against CHECK_STANDARD §3 (the first two have no clean line; none of the three signals by rc in boot mode) |
| EXIT RULES stamp `:113` older than its rows | **debt** (currency) |
| Charter `CLAUDE.md:132` names `GATE-TERRY-ROLL70-EXIT` as the live guard; STATUS `:122` records it RETIRED 2026-11-05 | **debt**, owner fix |
| `REGINALD_CHANNEL.md` 34,068 B, over 32,550 B | not a breach: declared scoped (top entries), `READS.tsv:569` |
| `STATUS.md` 26,140 B is 80% of the read cap (above the 75% rotation tier DAEDALUS uses for itself) | watch; WAL's own rule is ≤250 lines (`CLAUDE.md:107`) |

Changed since the prior body: the charter is 21,156 B (was 28,784 B); the glued-word debt row was not re-verified (section 7).

## 5. Load-bearing context / DO NOT TOUCH

1. **Frozen frames and graded records: path fixes only, content never** (`CLAUDE.md:114`). The Q3 re-score rule is now frozen too (`Q3_10Q_RESCORE_RULE_2026-10-22.md:5`).
2. **KB `Stale_By` is never bulk re-dated**; each expired row is judged (`CLAUDE.md:55`). `AWAITS:<carrier>@<date>` is the only sanctioned deferral and moves no date (`kb_expiry_check.py` docstring).
3. **RETIRED_CLAIMS rows are drift-check patterns**: add a row in the same edit that kills a claim (`CLAUDE.md:60`; `RETIRED_CLAIMS.tsv:1`).
4. **Machine-read text anchors.** `THESIS.md` header must keep `**Version:** **vX.Y**`, `EV $` and `PT $NN-NN` in its first 1,200 characters (`derived_drift_check.py:62-64`; `boot.py:92`). STATUS `Last Updated: YYYY-MM-DD` sets boot.py's filing window (`boot.py:88`). KB Fact text `FINRA settlement YYYY-MM-DD` is the short-interest key (`boot.py:130`). INDEX's `KB N rows / M groups` token is compared to KB (`maintenance_state_check.py:39-41`).
5. **`POSITIONS.md` wording "acquisition October 7 from earlier Activity" (`:16`) is a test fixture** (`test_maintenance_state_check.py:22`); the test fails if it is reworded. A charter line `Live book = N` would be compared to POSITIONS legs (`maintenance_state_check.py:58`).
6. **`POSITIONS.md` stays FROZEN**: never re-copy positions into it (`CLAUDE.md:83`).
7. **GATE-REG-T02 is TERMINAL**: never re-signal a sub-$78 close (`CLAUDE.md:132`; `STATUS.md:121`).
8. **NEXUS_BRIEF is the session's last write**, pinned to the STATUS commit (`CLAUDE.md:86`).
9. **`boot.py` rc 2 = UNCHECKED, never clean** (`CLAUDE.md:66`; `boot.py:78`).
10. **`DRIFT_HISTORY_2026-10-14.json` `review_by` is 2026-12-02** (line 3): from 2026-12-03 every step-4c run reports `history-review` (`derived_drift_check.py:211-212`). New identities need review, never bulk acceptance.

Old items dead: "WAL-01 stays OPEN until the 10-Q" (resolved 10/30); the 10-Q frame gap B′₀/B′ᵤ (the 10-Q was graded NO-VERDICT, `STATUS.md:59`); "review_by 11/9".

## 6. Maturity snapshot (grade lives in `FLEET_MAP.tsv`)

| Leg | Grader reads |
|---|---|
| L0 skeleton | `AGENTS/WAL/CLAUDE.md` present |
| L1 STATUS + judgment | `STATUS.md:30` Present assessment; `:73-77` JUDGMENT |
| L2 structured record | `workbook/KB.tsv` header line 1 and row count; `PREDICTIONS.tsv` |
| L3 convergence | `STATUS.md:98-109` |
| L3 exit rules / dated falsification | `STATUS.md:111-122` and stamp `:113` |
| L3 predictions resolving | `PREDICTIONS.tsv` Status/Date_Resolved columns (rows 7-14) |
| L4 trade leg | TERRY `SETUPS.tsv:24`; `CLAUDE.md:140`; TERRY inbox for WAL NOT-FIRED packets |
| L4 consumed | REGINALD_CHANNEL top (`:17`); TERRY `POSTMORTEMS.md`; NEXUS_BRIEF pin (`:3`) |
| L5 current closeouts | stamp `STATUS.md:113`, charter `:132`, KB expiry count |

## 7. Open questions / comprehension gaps

- 12 ACTIVE KB rows have `Stale_By` before 2026-12-02 (scripted count at cutoff); not judged, all expired after the last session (11/29).
- TERRY `SETUPS.tsv:24` still carries the October 21 checkpoint text; the setup ends at the December 18 expiry, after which WAL has no live trade evidence.
- ROSTER `:107` still calls the thesis-of-record v2.4; WAL is at v2.5 (`THESIS.md:3`). ROSTER's cell, not WAL's.
- Not re-verified: whether `falsification_scan.py --agent WAL` still reads only CHANGELOG (old profile's claim; DAEDALUS tool not read); the glued-word debt list; the test suites' pass state (no script was run).
- Not read: THESIS body, CHANGELOG below the top entries, frame bodies, KB rows beyond counts, research/sources/archive bodies, processed inbox packets, the loose PROME 12/02 packet's body.
