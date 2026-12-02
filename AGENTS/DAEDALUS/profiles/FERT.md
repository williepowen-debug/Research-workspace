# Agent Profile — FERT

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `TRADE.md`, `boot.py` (docstring, legs), `closeout_check.py` (docstring, step list), `test_boot.py` (docstring, test names), `workbook/EXIT_PROTOCOL.md` (stamps, headings, channels B and C, flip table), `workbook/PREDICTIONS.tsv` (header, every row's ID, Resolve_By, Status, Confidence), `workbook/TRIGGERS.tsv` (header, row IDs, Next_Check), `workbook/{VX,FLOW,KB,SUPPLY_EVENTS,SCHEMA}.tsv` heads, `workbook/{GATE_GRADES,INSTRUMENT_GAPS,PREDICTIONS_SCOREBOARD}.md` heads, `workbook/GRADING_CARD_2026-11-10_NASS-CPI.md` head, `workbook/board_log.tsv` and root `board_log.tsv` heads, `workbook/LEDGER_GLOB`, `registry/READS_DECLARATION.tsv`, `README.md`, `DATA_ROUTES.md` and `inbox/PROTOCOL.md` heads, `archive/CLAUDE_2026-03_SUPERSEDED.md` banner, `PROME/GATES.tsv` FERT rows · listed only: `archive/`, `reports/`, `outbox/`, `data/`, `companies/CF/`, `inbox/` (incl. `processed/`, `WALTER/`), `research/`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes (today 13 headings, SPAWNED-MODE BOOT CARD first) · (T2) the boot step set (1, 2, 2b, 3, 3b, 4, 5, 5b, 6) or the boot card's read set (CLAUDE.md, STATUS.md, workbook/TRIGGERS.tsv) changes · (T3) `TRADE.md` or `workbook/board_log.tsv` loses its FROZEN first line, or `workbook/EXIT_PROTOCOL.md` disappears or is bannered · (T4) the set of `GATE-FERT-*` rows in `PROME/GATES.tsv` changes, or the PREDICTIONS.tsv column header changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} F=AGENTS/FERT && echo "T1 $(git show $R:$F/CLAUDE.md | grep '^## ' | cut -c4-22 | tr '\n' '|')" && echo "T2 steps=$(git show $R:$F/CLAUDE.md | sed -n '/^## BOOT SEQUENCE/,/^## IDENTITY/p' | grep -oE '^[0-9]+[a-z]?\.' | tr '\n' ' ')card=$(git show $R:$F/CLAUDE.md | grep -m1 '^1\. \*\*Read:' | grep -oE 'AGENTS/FERT/[A-Za-z_/.]+' | tr '\n' ',')" && echo "T3 $(for f in TRADE.md workbook/board_log.tsv workbook/EXIT_PROTOCOL.md; do echo "$f=$(git show $R:$F/$f 2>/dev/null | head -1 | cut -c1-14)"; done | tr '\n' '|')" && echo "T4 gates=$(git show $R:PROME/GATES.tsv | grep -oE '^GATE-FERT-[A-Z0-9]+' | tr '\n' ',') pred=$(git show $R:$F/workbook/PREDICTIONS.tsv | grep -m1 '^ID' | tr '\t' ',')"`
*Values at cutoff:* T1 = 13 headings from `⚡ SPAWNED-MODE BOOT CARD` to `BOTTOM LINE (required)` · T2 = steps 1 2 2b 3 3b 4 5 5b 6, card = CLAUDE.md, STATUS.md, workbook/TRIGGERS.tsv · T3 = TRADE.md `> **🧊 FROZEN`, workbook/board_log.tsv `# 🧊 FROZEN`, EXIT_PROTOCOL.md `# FERT — Falsification` · T4 = GATE-FERT-G5, GATE-FERT-G3; header `ID,Date,Prediction,Confidence,Timeframe,Resolve_By,Status,Date_Resolved,Outcome,If_Falsified_Action,Notes`.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | fertilizer supply, price and policy → food-CPI transmission → CF Industries as the single-name expression | CLAUDE:7, :42 |
| Class | Market domain, EVENT-DRIVEN SPECIALIST: wakes on named triggers, no standing daily desk | CLAUDE:3; STATUS:4 |
| Charter | re-chartered 2026-08-16 (Will-ruled); March-2026 charter SUPERSEDED in `archive/` with its defects banner | CLAUDE:4-5; archive/CLAUDE_2026-03_SUPERSEDED.md:1 |
| Lanes owned | nitrogen, phosphate, China export policy (live vector), transmission watch, CF single name; potash at triage depth only | CLAUDE:47-51, :58 |
| Not owned | gas/LNG (BRENT), consumer food (CARL), macro CPI (HENRY), war theater (OSPREY/FALCON, HAWK), trade execution (TERRY/Will) | CLAUDE:53 |
| Position surface | `TRADE.md` FROZEN, zero capital, next re-look 2026-12-16; trade construction is TERRY's | TRADE:1, :5, :15 |
| Gates | GATE-FERT-G5 (DTN retail DAP or MAP > $1,000/ton) FIRED 2026-11-25, HELD 12/02; GATE-FERT-G3 (China quota/floor event gate) NOT FIRED; both watch-only | STATUS:41, :43; PROME/GATES.tsv:13-14 |

## 2. File anatomy (tracked at `46bee4f26c`: 216 files)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 9 | 110,873 | charter, STATUS, TRADE, README, DATA_ROUTES, canonical `board_log.tsv`, `boot.py`, `closeout_check.py`, `test_boot.py` |
| `workbook/` | 15 | 383,193 | PREDICTIONS, TRIGGERS, KB, VX, FLOW, SUPPLY_EVENTS, SCHEMA, LEDGER_GLOB, EXIT_PROTOCOL, GATE_GRADES, INSTRUMENT_GAPS, PREDICTIONS_SCOREBOARD, two GRADING_CARDs, FROZEN `board_log.tsv` |
| `data/` | 5 | 273,260 | dated research baselines (China exports, US imports, farm economics, intermediate prices, relative nutrients); not live feeds |
| `companies/` | 3 | 66,486 | `CF/` operating history, Q3 prep, README |
| `registry/` | 2 | 5,429 | `READS_DECLARATION.tsv`, `corrections_receipts.tsv` |
| `reports/` | 9 | 75,351 | session reports 10-21 to 11-16 (latest the L579 trade/exit re-look) |
| `outbox/` | 5 | 65,141 | five packets 09-02 to 09-22; packets now go direct to recipient inboxes |
| `inbox/` | 79 | 172,298 | `PROTOCOL.md`, `RECEIPT.md`, `processed/`, `WALTER/`; no unprocessed top-level packet |
| `archive/` | 21 | 149,867 | superseded March charter, rotated STATUS snapshots, rotated TRIGGERS notes |
| `research/` | 68 | 11,366,241 | source snapshots and worklogs; never boot-read whole |

Key sizes: `CLAUDE.md` 23,017 B (199 lines) · `STATUS.md` 20,385 B (113 lines; 62.6% of the 32,550 B read cap) · `TRADE.md` 6,624 B · `boot.py` 6,904 B · `KB.tsv` 220,774 B (165 KB-FERT rows, last KB-FERT-165) · `PREDICTIONS.tsv` 30,388 B (17 rows) · `TRIGGERS.tsv` 22,541 B (T1 to T13).

| Question | Read |
|---|---|
| Current judgment | STATUS:7 (situation), :111-113 (BOTTOM LINE) |
| Kill / falsification | STATUS:77-84; EXIT_PROTOCOL §1-§2 |
| Gate state | STATUS:39-43; GATE_GRADES.md; PROME/GATES.tsv:13-14 |
| What wakes the desk next | STATUS:67; TRIGGERS.tsv `Next_Check` |
| Prices (benchmark-split) | STATUS:11-35 |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | EXIT_PROTOCOL §1 | three channels: A nitrogen DEAD, B phosphate LIVE, C transmission an OPEN question | yes |
| Convergence / scoring | STATUS:47-60; `workbook/VX.tsv` | eight vectors with State, Score /5, Independence, next re-read; total 16/40; VX has nine rows (VX-FERT-09 sulfur is watch-only) | yes |
| Invalidation / exit | STATUS:77-84; EXIT_PROTOCOL §0-§2 | per-channel kill with both legs and counts; bidirectional flip table; standing definitions ("sustained", "print", missing print) | yes |
| Thresholds | VX.tsv bands per row; gates G5/G3 in PROME/GATES.tsv | benchmark and unit in every vector name; durable rules carry no live values | yes |
| Predictions | `workbook/PREDICTIONS.tsv` | 17 rows: 4 OPEN (FERT-14 to 17, 58/42/40/40%), 13 resolved; Status enum declared in line 1; scoreboard with Brier | yes |
| Cross-agent routing | CLAUDE:138-152 | send table by condition and priority; packets committed into recipient inboxes (carve-out ①); WALTER routes inbound | yes |
| Benchmark discipline | CLAUDE:64-98; STATUS:11-35 | benchmark + unit + date + source authority on every price cell | yes, the spine |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/EXIT_PROTOCOL.md` §1-§2 | channel kills A, B, C and the bullish/bearish flip; durable rules only | line 3 `**Kill rail re-derived: 2026-08-17**` (first form, not updated) and line 7 `**Re-derived 2026-11-16 (D:L579, one day late; rules UNCHANGED)`; line 8 next mandatory 2026-12-16 | per-channel `**STATUS: DEAD as of <date>.**` / `LIVE` / `OPEN INSTRUMENTED QUESTION` (EXIT:30, :39, :49) |
| `STATUS.md` § Exit Rules / Kill Rail (:77-84) | live distance to each channel kill leg | STATUS:79 `**Kill rail re-derived: 2026-11-16**` | bullet lead `— DEAD` / `— LIVE` / `— OPEN` per channel |
| `STATUS.md` § Registered Gates (:39-43) with `workbook/GATE_GRADES.md` | G5 and G3 state (watch-only, no capital path) | STATUS:5 `**Last real data refresh:** 2026-12-02 10:03 ET`; GATE_GRADES:3 | `🔴 FIRED <date>, HELD …` / `NOT FIRED`; GATES.tsv state cell `LIVE — FIRED 2026-11-25` |
| `workbook/PREDICTIONS.tsv` open rows | per-call falsifier and `If_Falsified_Action` | `Date` + `Resolve_By` per row; header line 2 `Last real data refresh: 2026-11-05` (lags the 11-25 FERT-13 grade) | Status token `HIT` / `MISS` / `VOID` (parentheticals allowed) |
| `TRADE.md` banner | the freeze: re-look forced early by the §2 bullish flip, an India award > $600/mt CFR, or the phosphate channel kill | TRADE:3 `Re-looked 2026-11-16`; TRADE:5 `Next mandatory re-look: 2026-12-16` | freeze extended or a row revived, recorded in the banner |
| `workbook/GRADING_CARD_*.md` | pre-registered grading of named prints (11-03, 11-10) | `**Frozen:** <date>` line 3 | RESULT cells below § RESULTS; both cards are past prints, history only |

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| EXIT_PROTOCOL's `Kill rail re-derived:` line still reads 2026-08-17; the 11-16 re-derivation is written on line 7 in a different form. A scanner keyed on the stamp string reads it as 107 days old | EXIT:3, :7; STATUS:79 carries the current stamp | debt: stamp form, not substance |
| PREDICTIONS.tsv freshness header says 2026-11-05 while FERT-13 was graded HIT 2026-11-25 | PREDICTIONS:2, :16 | debt: two-clock header lagging its rows |
| FERT-05 Status `MISS (so far — Q4 still open)` with Resolve_By 2026-12-31: the boot scan reads only `OPEN`, so it cannot see this row | PREDICTIONS:8; boot.py:135-136; STATUS:73 | debt, owner-acknowledged |
| Charter states STATUS ≤250 lines; the binding limit is the 32,550 B read cap (STATUS at 62.6%) | CLAUDE:159 | debt (documentation only, no breach) |
| Scripts sit at the desk root, no `scripts/` folder | CLAUDE:178 | equivalent |
| Consumption log covers every sender, not only the WALTER lane | CLAUDE:32 | better |
| No standing fetch scripts by design; a TRIGGERS Instrument cell names a source, and gates are JUDGEMENT-graded by FERT | TRIGGERS:3 | by design (DAEDALUS ⑰, accepted 9/2) |
| No trade book; TRADE.md is a frozen view surface with a dated re-look; `Last Updated: 2026-03-20` sits under the banner | TRADE:1, :9 | by design |
| Potash owned at triage depth in the exclusions register | CLAUDE:58 | by design (Will 2026-08-18) |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why it matters | Evidence |
|---|---|---|---|
| 1 | Benchmark + unit + date + source on every price cell | the control the desk was re-chartered to install; benchmarks differ by hundreds of dollars | CLAUDE:7, :14, :66; STATUS:35 |
| 2 | Potash at triage depth: one KB row + PROME flag, no comparison, trend adjective or transmission claim | Will ruling; four potash benchmarks that do not compare | CLAUDE:58, :90 |
| 3 | SPAWNED-MODE BOOT CARD stays first in the charter | a spawned session does not auto-load the charter | CLAUDE:11-13 |
| 4 | VOID rows FERT-02 and FERT-06 are verdicts, not gaps | graded inherited predictions | PREDICTIONS:5, :9 |
| 5 | EXIT_PROTOCOL carries no live values; live reads stay in STATUS | anti-drift split | EXIT:10 |
| 6 | boot.py keys on column names `Resolve_By`, `Status`, `Next_Check` and the live token `OPEN` | renaming a column or the token blinds the due scans | boot.py:135-141 |
| 7 | Root `board_log.tsv` is canonical; `workbook/board_log.tsv` is a FROZEN orphan, never append | two logs once diverged | CLAUDE:188; workbook/board_log.tsv:1 |
| 8 | `workbook/LEDGER_GLOB` declares `workbook/*.tsv` and `data/*.tsv` for staleness | removes ledgers from the staleness perimeter if edited | LEDGER_GLOB:2-3 |
| 9 | Gate letters live in PROME/GATES.tsv; FERT does not edit gate text, and the G5 post-fire wording is with Will | a print at or under $1,000 does not un-fire G5 under the current letter | CLAUDE:114; STATUS:41 |
| 10 | `closeout_check.py` grades a step by the tool's own verdict marker, not its exit code, and does not certify a closeout | a traceback exits 1 like a real finding | closeout_check.py:13, :17 |
| 11 | Do-not-re-register `urea NOLA >$800` | unsatisfiable on its named benchmark | CLAUDE:116 |
| 12 | GRADING_CARDs are frozen above § RESULTS | pre-registration is the point | CLAUDE:187 |
| 13 | The March charter's banner lists the re-charter's three defects | the re-charter's evidence base | archive/CLAUDE_2026-03_SUPERSEDED.md:1 |

Old-profile items that are **dead**: EXIT_PROTOCOL next mandatory 2026-11-15 (now 2026-12-16, EXIT:8); "12 rows: 10 resolved + FERT-11/12 OPEN" (now 17 rows, 4 OPEN); "G3/G5 graded NOT FIRED 9/2" and "the desk grades its own gates NOT FIRED" (G5 FIRED 11-25, HELD 12-02); `boot.py` as a trigger-only scan (three legs: ledger staleness, predictions due, triggers due); CLAUDE 189 lines and STATUS 126 lines; "L3 (H)"; the 21-day staleness clock.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (L4 / M at this cutoff). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | CLAUDE.md sections (T1 list above) |
| L1 current judgment | STATUS:111-113 BOTTOM LINE; STATUS:7 |
| L2 logging | PREDICTIONS.tsv `Date`; KB.tsv (KB-FERT-165 last); GATE_GRADES.md |
| L3 convergence | STATUS:47-60 (Score /5 and Independence columns) |
| L3 exit rules | STATUS:77-84; EXIT_PROTOCOL §1-§2 |
| L3 predictions resolving | PREDICTIONS.tsv Status; FERT-13 HIT 11-25 (PREDICTIONS:16) |
| L3 dated falsification | § 3b rows; STATUS:79 stamp |
| L4 trade leg | TRADE:1-5 frozen with dated re-look; TERRY packets per session (STATUS:66) |
| L4 signals flowing | CLAUDE:142-152 send table; PROME memos each wake |
| L5 clean closeouts | `closeout_check.py` output in the closeout record; STATUS bytes against the cap |
| L5 mechanical QC | N/A (WQ-181 ②) |

`upgrades/FERT_CARD.md` was not re-read.

## 7. Open questions / comprehension gaps

1. **Not opened**: `research/`, `inbox/processed/` and `inbox/WALTER/processed/`, `archive/` bodies, `reports/` bodies, `outbox/` packets, `data/*.tsv` and `companies/CF/` contents, GATE_GRADES body, INSTRUMENT_GAPS body, DATA_ROUTES body, the GRADING_CARD bodies, `FLOW.tsv` rows.
2. **Not run**: `boot.py`, `test_boot.py`, `closeout_check.py` (brief forbids running scripts). Whether the PREDICTIONS header lag trips the boot ledger-staleness leg is unverified.
3. **Stamp choice for the scanner**: DAEDALUS should decide whether `falsification_scan` reads EXIT:3 or STATUS:79 for this desk; the two disagree by three months.
4. **G5 post-fire semantics** (re-cross, vintage, date) are with Will via PROME; the desk's interim practice is one fire, state reported weekly (STATUS:41). Not verified in PROME's record.
5. **After the cutoff**: nothing after `46bee4f26c` read; the December Pink Sheet (T11, FERT-14) was not posted at the cutoff.
6. `upgrades/FERT_CARD.md` current state not checked.
