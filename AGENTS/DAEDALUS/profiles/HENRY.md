# Agent Profile — HENRY

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `LESSONS.md`, `MEMORY.md`, `NEXUS_BRIEF.md`, `LAST_COMPLETION.md`, `MAINTENANCE.md`, `workbook/PREDICTIONS.tsv` (header, state counts, open rows), `workbook/{VX,FLOW}.tsv`, `workbook/THESIS_VALIDATION.md`, `workbook/{PUBLISHED,MARKET_DATA,KB}.tsv`, `domain/ECON_CALENDAR.md`, `scripts/boot.py` (docstring, legs, ledger list, banner guard), `evals/results.tsv`, `archive/README.md`, `STATUS_COLD.md` head · listed only: `inbox/`, `research/`, `archive/`, `status_archive/`, `outbox/`, `reports/`, `dashboard/`; `gamma_flip.py` and `credit_monitor.py` were not opened (described from the charter).
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the boot step set 1 to 3e changes (today: STATUS, LESSONS, MEMORY, WALTER lane, WATT notice, boot.py, inbox triage, corrections check) · (T3) `THESIS_VALIDATION.md`, `VX.tsv` or `FLOW.tsv` loses its SUPERSEDED/FROZEN first line, or a root-level TRADE file appears · (T4) STATUS loses `## THESIS / INVALIDATION TRIAD` or `## ACTIVE THRESHOLDS`, or the PREDICTIONS.tsv header changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} H=AGENTS/HENRY && echo "T1 $(git show $R:$H/CLAUDE.md | grep '^## ' | cut -c4-24 | tr '\n' '|')" && echo "T2 $(git show $R:$H/CLAUDE.md | sed -n '/^### Boot/,/^### Execute/p' | grep -oE '^[0-9]+[a-e]?\. \*\*[^*]{0,30}' | tr '\n' '|')" && echo "T3 $(for f in workbook/THESIS_VALIDATION.md workbook/VX.tsv workbook/FLOW.tsv; do git show $R:$H/$f | head -1 | cut -c1-12; done | tr '\n' '|') trade=$(git ls-tree -r --name-only $R $H | grep -c '^AGENTS/HENRY/[^/]*TRADE')" && echo "T4 kill_sections=$(git show $R:$H/STATUS.md | grep -cE '^## (THESIS / INVALIDATION TRIAD|ACTIVE THRESHOLDS)') pred=$(git show $R:$H/workbook/PREDICTIONS.tsv | head -1 | tr '\t' ',')"`
*Values at cutoff:* T1 = 11 headings (the `YYYY-MM-DD — To:` one is a packet template inside a code block, CLAUDE:88) · T2 = 1, 2, 3, 3a, 3b, 3c, 3d, 3e · T3 = SUPERSEDED, FROZEN, FROZEN, trade=0 · T4 = 2, `ID,Prediction,Date_Made,Confidence,Status,Resolution_Date,Outcome_Notes`.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | U.S. market structure, macro releases (PPI, PCE, CPI read; ISM market read), vol as input, equity positioning | CLAUDE:3-4, :121-127 |
| Class | Market (FLEET_MAP row; ROSTER active) | FLEET_MAP `HENRY` row |
| Role in chain | "velocity" layer: how stress from LABOR, LIQUID and the war chain transmits through equity and vol; feeds LIQUID | CLAUDE:4, :12 |
| Not owned | vol broadcast (VIOLET), ISM <47 trigger (ISHM, WQ-507 A), credit spreads (LIQUID), carry call (SAM), trade construction (TERRY) | CLAUDE:19, :148, :132, :171, :265 |
| Output to Will | STATUS judgment, LAST_COMPLETION closeout, a living Operating Dashboard artifact (same URL) | CLAUDE:20, :53 |
| Position surface | none: TRADE.md retired as an output class; views reach TERRY by packet | CLAUDE:265; STATUS:142 |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 11 | 945,212 | charter, STATUS, LESSONS, MEMORY, NEXUS_BRIEF, LAST_COMPLETION, MAINTENANCE, cold companions, `board_log.tsv` |
| `workbook/` | 9 | 584,716 | PREDICTIONS (canonical), KB, PUBLISHED, MARKET_DATA, KB_ARCHIVE, VX_HISTORY; VX and FLOW FROZEN; THESIS_VALIDATION SUPERSEDED |
| `scripts/` | 3 | 75,936 | `boot.py`, `gamma_flip.py`, `credit_monitor.py` |
| `evals/` | 11 | 45,635 | 3-case regression harness, 8 PASS rows (6/15, 7/10, 10/21) |
| `dashboard/` | 3 | 84,568 | dashboard builder, template, rendered page |
| `domain/` | 3 | 37,875 | `ECON_CALENDAR.md` (window to 2026-12-23), `REFERENCE_TABLES.md`, `archive/` |
| `registry/` | 1 | 26,404 | `corrections_receipts.tsv` |
| `reports/` | 11 | 102,129 | frozen letters, grade cards, desk sweeps (latest 11/05) |
| `outbox/` | 17 | 104,715 | `delivered/` and `processed/` only; nothing pending |
| `inbox/` | 1,234 | 3,098,018 | 1 unprocessed top-level packet; 947 in `WALTER/processed/`, 285 in `processed/` |
| `research/` | 433 | 56,114,539 | dated research folders; not boot material |
| `archive/` | 67 | 1,175,515 | recreated 2026-10-21, README-indexed |
| `status_archive/` | 12 | 487,360 | rotated STATUS and NEXUS_BRIEF by month |

Key sizes: `CLAUDE.md` 38,341 B (265 lines) · `STATUS.md` 31,947 B (145 lines; 98.1% of the 32,550 B read cap) · `LESSONS.md` 22,525 B · `MEMORY.md` 18,773 B (72 lines) · `boot.py` 37,720 B.

| Question | Read |
|---|---|
| Current judgment | STATUS:7 (top session block), header STATUS:3 |
| Kill / falsification | STATUS:96-104 and :124-125; PREDICTIONS.tsv open rows |
| Thresholds | STATUS:106-125 (live); CLAUDE:159-171 (static reference) |
| Rules learned | LESSONS (46 headings; narrative in LESSONS_ARCHIVE) |
| Structural history | MAINTENANCE.md |
| Handoff | MEMORY.md § CHANGES SINCE / NEXT SESSION (MEMORY:58, :67) |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | STATUS:96-102 | 3-axis table: Cyclical · AI-capex · Structural credit | yes |
| Current judgment and odds | STATUS:5-15 | named buckets with unscored odds (55/5/10/30 to the 12/9 close) and a mutually exclusive grading order | yes |
| Convergence / scoring | STATUS:96-127, LESSONS:32 | prose; count by evidence type, not headcount; no 5-point / composite / Independence table | not adjudicated by DAEDALUS |
| Invalidation / exit | STATUS:104, :124-125; grading order STATUS:11-14 | Will's joint rule (VIX <15 and HY <260, five sessions) with a joint count; VIX and HY kill rows | yes |
| Thresholds | STATUS:106-125 | Yellow / Orange / Red per metric with `[source date]` per cell; CLAUDE:161 marks the charter table static | yes |
| Predictions | `workbook/PREDICTIONS.tsv` | 68 rows, HEN-01 to HEN-65; 3 OPEN (HEN-61 due 12-31, HEN-63 12-09, HEN-65 12-04); probabilities in Confidence from HEN-64 | yes |
| Cross-agent routing | CLAUDE:51, :84, :142-155 | signals via WALTER; analysis packets direct to recipient inbox; `outbox/` for PROME asks only | yes |
| Data-source discipline | CLAUDE:189-195, STATUS:57, :145 | gamma live from `gamma_flip.py`; `--publish` requires a Cboe chain, Cboe disabled since 11/30, so no publishable map | yes |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md` § THESIS / INVALIDATION TRIAD (:96-104) | the whole bear read: Will's standing rule VIX <15 AND HY <260 same session, five consecutive, non-latching | STATUS:3 `**Last owner update:** 2026-12-02 12:07 ET`; per-cell `[FRED 12/01]` | `**Joint count N**` at STATUS:104; five = fired |
| `STATUS.md` § ACTIVE THRESHOLDS kill rows (:124-125) | VIX kill leg (<17/<16/<15 one session) and HY kill observable (<290/<270/<260 ×5) | per-cell source date, e.g. `19.26 [Cboe and VIXCLS 12/01]` | State cell `NOT FIRED` / band name |
| `STATUS.md` § MIDDAY grading order (:11-14) | the 55/5/10/30 bucket view; any close under 7,000 by 12/9 is a break and wins | `**Grading order (written 12:07 ET 12/02; …` | bucket name recorded at grade; time-boxed to 12/9 (graded by 12/11) |
| `workbook/PREDICTIONS.tsv` open rows | per-call falsifier, written inside the Prediction cell after `Letter:` | `Date_Made` ISO timestamp + `Resolution_Date` | Status token (`RESOLVED-HIT`, `RESOLVED-MISS`, others) |
| `workbook/THESIS_VALIDATION.md` | nothing: SUPERSEDED 2026-08-06; `boot.py` prints red if the banner is lost | line 1 `# SUPERSEDED 2026-08-06` | do not scan as live |
| `workbook/VX.tsv`, `workbook/FLOW.tsv` | nothing: FROZEN 2026-08-27 | line 1 `# FROZEN 2026-08-27` | do not scan as live |

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| No universal convergence table; prose evidence-type rule instead | STATUS:96-127; LESSONS:32 | open: DAEDALUS has not ruled whether the prose is the local matrix (FLEET_MAP Next_upgrade) |
| PREDICTIONS.tsv has no Invalidation column, while the charter FILES table names one; falsifiers sit inside the Prediction text after `Letter:` | PREDICTIONS:1; CLAUDE:248 | debt: the charter describes a column that does not exist; substance present per row |
| Status column uses about 23 distinct tokens, not the canonical vocabulary | PREDICTIONS.tsv state counts | debt (legacy, grandfathered) |
| STATUS line cap 250 in charter; the binding limit is the 32,550 B read cap, now at 98.1% | CLAUDE:113, :231; `STATUS.md` 31,947 B | debt: the stated cap is the non-binding one; rotation owed (STATUS:144) |
| `boot.py` ledger staleness keys on file mtime; MARKET_DATA carries a `Last real data refresh` header boot does not read | boot.py:397; MARKET_DATA:1 | debt (legacy mechanism; root Data Hygiene forbids new mtime keys) |
| `LAST_COMPLETION.md` kept beside MEMORY handoff | CLAUDE:57 | documented divergence; protected |
| MAINTENANCE.md holds two orders: newest-first `###` entries at the top, oldest-first `##` entries from :180 with the newest (11-30) at :291 | MAINTENANCE:7, :291 | debt: a top reader misses the 11-30 entry |
| No trade file; trade-shaped output routes to TERRY | CLAUDE:265 | by design |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why it matters | Evidence |
|---|---|---|---|
| 1 | `THESIS_VALIDATION.md` SUPERSEDED banner | `boot.py` checks the first 400 bytes for "SUPERSEDED" and prints red if missing | boot.py:433-438 |
| 2 | FROZEN first line of `VX.tsv` and `FLOW.tsv` | `boot.py` skips a ledger whose first line starts `# FROZEN`; remove it and the ledger nags as stale | boot.py:407-410 |
| 3 | PREDICTIONS.tsv status and date columns | boot due-scan reads OPEN/ACTIVE rows due on or before today; a positional reader went blind once on a schema change | boot.py:13; MAINTENANCE:214 |
| 4 | `LAST_COMPLETION.md` | Will-facing closeout; "Do not retire it on a protocol audit"; honest-scope block is a fleet pattern | CLAUDE:53, :57 |
| 5 | NEXUS_BRIEF pin rule | rewrite only when content changes; As-of carries `STATUS commit: <hash>`; last write-back of the session | CLAUDE:54; NEXUS_BRIEF:3 |
| 6 | `gamma_flip.py --publish` gate | only a Cboe chain may publish; PUBLISHED.tsv is the consumer-check ledger; Cboe disabled since 11/30 | CLAUDE:190; STATUS:57 |
| 7 | Static vs live thresholds | charter table is static reference; live levels in STATUS | CLAUDE:161 |
| 8 | MAIL triage vs processing split | filename-only triage at boot; do not over-tune the keyword list | CLAUDE:66, :68 |
| 9 | Cascade dollar figures are unsourced illustrations | conditions live, magnitudes never cited as measurements | CLAUDE:181 |
| 10 | KB 15-column schema, ML-HEN IDs | append must match 15 fields | CLAUDE:243 |
| 11 | MEMORY 100-line cap; LESSONS under the read cap | boot reads both whole | CLAUDE:232, :235 |
| 12 | `archive/` README test | retirement rule applied with `git mv`; pre-June archive only in git at `1cb18fbc3^` | archive/README:1; CLAUDE:263 |
| 13 | evals baselines | session-pinned artifacts; 8 PASS rows | evals/results.tsv:2-9 |

Old-profile items that are **dead**: boot leg (g) consumer_check and its two expected false positives (removed 11-18, `814567042f`); "Amendment 10" wording (now WQ-719 A rule, CLAUDE:54); `archive/` missing and six dangling refs (archive recreated 10-21); `refresh_status.py` anchor (survives only as a docstring note, boot.py:6-8); ECON_CALENDAR EXPIRED banner (rebuilt 11-19, window to 12-23); VX.tsv silent-middle (FROZEN 08-27); `update_data.py` (not in `scripts/`); all line anchors in the old body.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (L4 / H at this cutoff). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | CLAUDE.md sections (T1 list above) |
| L1 current judgment | STATUS:5-7 |
| L2 logging | PREDICTIONS.tsv `Date_Made`; KB.tsv (256 rows, last ML-HEN-284) |
| L3 convergence | STATUS:96-127 + LESSONS:32 (not adjudicated) |
| L3 exit rules | STATUS:11-14, :104, :124-125 |
| L3 predictions resolving | PREDICTIONS.tsv Status column; HEN-64 RESOLVED-HIT |
| L3 dated falsification | § 3b rows |
| L4 trade leg | no book by charter (CLAUDE:265); TERRY packets (STATUS:142) |
| L4 signals flowing | NEXUS_BRIEF.md; CLAUDE:142-150 signal table |
| L5 clean closeouts | STATUS bytes against 32,550 B; LAST_COMPLETION header status |
| L5 mechanical QC | N/A (WQ-181 ②) |

`upgrades/HENRY_CARD.md` was not re-read; the prior body called it CLOSED 7/22.

## 7. Open questions / comprehension gaps

1. **Convergence interface**: DAEDALUS has not ruled whether STATUS:96-127 plus LESSONS:32 is the local convergence matrix. This is the stated L5 read.
2. **Invalidation column**: decide whether the per-row `Letter:` falsifier satisfies the dimension, and whether CLAUDE:248 should stop naming a column that does not exist (owner lane).
3. **Not opened**: `gamma_flip.py`, `credit_monitor.py` (charter description only), `dashboard/`, `reports/`, `STATUS_COLD.md` beyond its head, LESSONS_ARCHIVE, the single inbox packet. The `credit_monitor.py` fund-flow proxy is price-only across ex-dates per HENRY (STATUS:144); not verified in code.
4. **After the cutoff**: the 12/02 close grade (wake 16:37 ET) and any STATUS rotation post-date `46bee4f26c`; FLEET_MAP clean-closeout leg depends on them.
5. `upgrades/HENRY_CARD.md` current state not checked.
