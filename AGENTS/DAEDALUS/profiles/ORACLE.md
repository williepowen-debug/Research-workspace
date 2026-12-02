# Agent Profile — ORACLE

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `AGENTS/ORACLE/CLAUDE.md`, `STATUS.md`, `SCRATCH.md`, `workbook/F1_BRIER.tsv`, `workbook/LEDGER_GLOB` · by head and structure: `SCHEDULED_RUNS.md` (:1-40), `MAINTENANCE.md` (head, section list), `PREDICTION_MARKET_METRICS.md`, `TRADE.md`, `NEXUS_BRIEF.md`, `SIGNAL_INTAKE.md`, `MEMORY.md` (banner), `workbook/VX.tsv` (header, every ID, state, Updated), `workbook/KB.tsv` (header, counts by Status, last row), `ROUTINE_RUNS.tsv` head, `watchlist.tsv` head, `tools/routine_check.py`, `metrics.py`, `test_band_scan.py`, `disruption_supply_spread.py` (docstrings, function list), `BLUEPRINTS/utility-agent.md` :45-78, ROSTER ORACLE row, `PROME/registry/READS.tsv` (grep) · listed only: `inbox/` (124), `outbox/` (33), `archive/`, `domain/sources/`, `research/`, `analysis/`, `scripts/` bodies.
**Staleness:** refresh when ANY fires — (T1) the `CLAUDE.md` `## ` section list changes (today: IDENTITY · CONTRACT · SPAWN PROTOCOL · OUTPUT RULES · DOMAIN SCOPE · CORE MARKETS TO TRACK · CROSS-AGENT SIGNALS · KEY THRESHOLDS · SIGNAL TAXONOMY · CONVERGENCE MATRIX · EXIT RULES (Falsification) · DATA COLLECTION METHOD · MAIL SYSTEM · FILES · BOTTOM LINE) · (T2) the BOOT step set changes (today: 1 Sync git · 2 inbox · 2b routine ran-check · 3 SCRATCH · 4 STATUS · 5 SCHEMA+VOCABULARIES before KB · 6 METRICS for dislocation work · 6a R1 corrections) · (T3) the charter's reduce-weight rule starts citing `F1_BRIER.tsv`, or that file disappears · (T4) the routine stops being pulls-only (`SCHEDULED_RUNS.md` "Pulls, never grades" leaves: WQ-599 owner found) or `MEMORY.md` loses its FROZEN banner · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} && echo "T1 $(git show $R:AGENTS/ORACLE/CLAUDE.md | grep '^## ' | cut -c4-30 | tr '\n' '|')" && echo "T2 $(git show $R:AGENTS/ORACLE/CLAUDE.md | sed -n '/^### BOOT/,/^### EXECUTE/p' | grep -oE '^[0-9]+[a-z]?\. \*\*[^*]{0,22}' | tr '\n' '|')" && echo "T3 brier_cites=$(git show $R:AGENTS/ORACLE/CLAUDE.md | grep -ci 'F1_BRIER') f1_file=$(git ls-tree $R AGENTS/ORACLE/workbook/F1_BRIER.tsv | wc -l)" && echo "T4 never_grades=$(git show $R:AGENTS/ORACLE/SCHEDULED_RUNS.md | grep -c 'Pulls, never grades') memory_frozen=$(git show $R:AGENTS/ORACLE/MEMORY.md | head -1 | grep -c FROZEN)"`
*Values at cutoff:* T1 = the 15 headings above · T2 = the eight steps above · T3 brier_cites=0 f1_file=1 · T4 never_grades=1 memory_frozen=1.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | real-money prediction markets (Polymarket, Kalshi) on financial stress, geopolitical and macro events | CLAUDE:3 |
| Class | **Utility** (FLEET_MAP :25); ROSTER section DOMAIN ACTIVE, "Prediction-market diagnostics" | ROSTER:58, :75, :83 |
| Role | sentiment gauge and contrarian signal; owns the crowd read, never the reality (boundary rule) | CLAUDE:4, :92 |
| Owns one fleet figure | the December 2026 FOMC priced path: venue odds + fed funds futures cross-check, two caveats on every read; other desks cite ORACLE's dated read (WQ-671 A) | CLAUDE:80 |
| Produces / consumed by | `NEXUS_BRIEF.md` + `STATUS.md` + KB divergence rows → NEXUS, TERRY, LIQUID, all desks | CLAUDE:16-18 |
| Authority | reads only; no sizing; tradeable findings route to TERRY, "no card" is an answer | CLAUDE:162; TRADE:10 |
| Cadence | WEEKLY (owner-declared) plus a weekday cron routine | ROSTER:251; SCHEDULED_RUNS:9 |

Market-desk wording that does not apply: ORACLE has no thesis, kill tree or predictions ledger of its own; its "thesis" is that the crowd is informative, and its falsification surfaces are the crowd-accuracy ledger and the threshold table (§ 3b).

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 13 | 315,187 | charter, STATUS, SCRATCH, NEXUS_BRIEF, METRICS, TRADE, MAINTENANCE, SCHEDULED_RUNS, SIGNAL_INTAKE, MEMORY (frozen), `watchlist.tsv`, `kalshi_watchlist.tsv`, `board_log.tsv` |
| `workbook/` | 14 | 2,227,169 | ledgers (below) |
| `tools/` | 8 | 86,031 | routine, ran-check + band scan, metrics, spread, trade marks, T6 pin, two tests |
| `scripts/` | 5 | 68,856 | `polymarket.py`, `kalshi.py`, three offline tests |
| `domain/` | 12 | 94,685 | `sources/`: CLOB prices-history evidence files, adjudication briefs |
| `research/` 5 · `analysis/` 2 · `registry/` 1 · `archive/` 2 | | 83,524 · 39,939 · 2,664 · 8,390 | listed only |
| `inbox/` | 124 | 330,602 | 2 unprocessed top-level packets + 1 WALTER signal (12/01-12/02); rest in `processed/` |
| `outbox/` | 33 | 126,261 | listed only |

Key sizes: `CLAUDE.md` 24,179 B (249 lines) · `STATUS.md` 22,099 B (163) · `SCRATCH.md` 9,146 B · `MAINTENANCE.md` 101,123 B (406 lines, over the read cap; written at closeout, not a boot read) · `watchlist.tsv` 85,688 B (57 non-comment rows).

| Ledger | Lines at cutoff | Holds |
|---|---:|---|
| `KB.tsv` | 183 | 13-col claims; Status 93 ACTIVE · 58 STALE · 19 SUPERSEDED · 10 CORRECTED · 1 RESOLVED · 1 CONFIRMED; last KB-ORC-182 (12/01) |
| `ODDS_LOG.tsv` | 4,087 | Polymarket time series, one row per market per pull |
| `KALSHI_ODDS_LOG.tsv` | 818 | separate schema (OI, cents) |
| `HISTORY.tsv` | 10,133 | daily CLOB trajectory (`history --write`) |
| `VX.tsv` | 13 | thresholds VX-ORC-01 to 12 |
| `F1_BRIER.tsv` | 9 | crowd calibration, bank-failure family |
| `TRADE_MARKS.tsv` · `DISRUPTION_SUPPLY_SPREAD.tsv` · `ROUTINE_RUNS.tsv` | 625 · 68 · 25 | TRADE provenance · ended spread series · routine receipts |
| `T6_PIN.tsv` · `V5_*_READS.tsv` · `SCHEMA.tsv` · `LEDGER_GLOB` | | frozen test · v5 read ledgers · KB schema · staleness perimeter |

| Question | Read |
|---|---|
| What is the crowd saying now | `STATUS.md` § Alerts :10-32 (current to 12/01); dashboard and matrix :36, :102 are the 11/26 pull, declared at :4 |
| Where ORACLE left off | `SCRATCH.md` NEXT SESSION :21, CARRY-FORWARD :31 |
| What peers consume | `NEXUS_BRIEF.md` (As of :3) |
| Structural history | `MAINTENANCE.md` § Structural log :14 |

## 3. Per-dimension local representation (Utility form)

| Dimension | Where it lives | Local form |
|---|---|---|
| CONTRACT | CLAUDE:14-19 | PRODUCES / CONSUMED BY / PROOF OF CONSUMPTION / production evidence |
| Role rubric | `PREDICTION_MARKET_METRICS.md` (274 lines, §§ 1-10) + `tools/metrics.py` | required fields per read, entropy, KL bits, discount stack, entropy-collapse alert, TERRY handoff; σ ranks, never a p-value (METRICS:5) |
| Standing disciplines | CLAUDE:56-57, :194 | no naked numbers; thin book (<$5K liq) never marked on one print, ≥3-day re-check; volume and resting depth reported separately |
| Thresholds | CLAUDE:129-137 (generic table) + `VX.tsv` (live rows) | state emoji + dated Current cell + UTC Updated; VX-ORC-07 = any 48 h move |
| Calibration loop | `workbook/F1_BRIER.tsv` | one row per resolved bank-failure instance; mean 0.224 (n=6) vs 0.250 coin flip; errors one way (F1_BRIER:9) |
| Routing | CLAUDE:102-125 (send/receive tables), `SIGNAL_INTAKE.md`, `TRADE.md` (routed reads by consumer), mail rule CLAUDE:213 | condition → target → priority |
| Scheduled read | `tools/daily_pull.sh`, cron 5 slots weekdays; receipts `ROUTINE_RUNS.tsv` | pulls only, one read per ET weekday (SCHEDULED_RUNS:18-19) |
| Boot gate | `tools/routine_check.py` (step 2b) | READ / NOT READ per weekday, rc 0/1/2, then read-only band-touch scan; 13 offline fixtures in `test_band_scan.py` |
| Handoff | `SCRATCH.md` | CHANGES SINCE · WHAT I DID · NEXT SESSION · CARRY-FORWARD (incl. Standing framing, Push state) · OPEN HYPOTHESES |

## 3b. Invalidation-surface inventory

ORACLE is Utility: no thesis kill or predictions ledger. These are the surfaces whose firing changes how much the fleet should trust ORACLE's reads, or a routed state:

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `CLAUDE.md` § EXIT RULES :172-178 | thesis kill: odds no longer reflect sentiment (whale/manipulation); downgrade on "consistently wrong" or volume <$1K | none (charter; last change `ab06498512`, 11/12) | no fired form defined; the reduce-weight rule names no instrument |
| `workbook/F1_BRIER.tsv` | the "consistently wrong" leg, bank-failure family only | `# SUMMARY 2026-11-29: mean Brier 0.224 (n=6)` (:9) | SUMMARY comment line; no threshold that converts it into reduced weight |
| `workbook/VX.tsv` | each threshold row's band (Watch/Alert/Critical) | column 9 `Updated`, UTC (e.g. VX-ORC-12 `2026-12-01T19:21Z`) | column 4 State: 🟢 🟡 🟠 🔴, ⚪ for lapsed/closed/unknown; Current cell leads with the dated read |
| `STATUS.md` § Alerts | routed alerts, GATE-ORC-12 mirror read | `**UPDATED 2026-12-01 (Tue) 14:2x ET` (:4) | "ALERT HELD as of <date>" inline |

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| Convergence Matrix and `TRADE.md` exist though the utility blueprint calls them market constructs | utility-agent:39; STATUS:102; TRADE:1 | equivalent: utility content under market labels (which markets fire; routed reads, no sizing) |
| Reduce-weight rule does not cite `F1_BRIER.tsv`; F1 covers one family only | CLAUDE:177; T3 brier_cites=0 | debt: the calibration instrument exists but the rule it serves still cannot fire |
| Charter FILES table omits `F1_BRIER.tsv`, `V5_*_READS.tsv`, `LEDGER_GLOB`, `test_band_scan.py`, `test_daily_pull_sync.sh` | CLAUDE:219-243 | debt (minor) |
| Closeout step 13 sends durable learning to `MEMORY.md`, which is FROZEN since 2026-08-27 and "read by nobody" | CLAUDE:53; MEMORY:1, :10 | debt: two live instructions |
| Routine pulls but never grades; reads wait for an owner session | SCHEDULED_RUNS:18; STATUS:125 | debt not ORACLE's to close: WQ-599 owner is Will's and PROME's |
| Band-scan repair tested by ORACLE only; PROME's independent read registered (DOCKET L1332) | STATUS:124 | open, owner-acknowledged |
| No ORACLE rows in `PROME/registry/READS.tsv` at cutoff (grep) | | gap or by design: unknown (§ 7) |
| `STATUS.md` at 22,099 B, 68% of the 32,550 B cap; tables carried from 11/26 with vintage declared | STATUS:4 | acceptable, declared |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why | Evidence |
|---|---|---|---|
| 1 | Two venues every pull; Kalshi creds outside the repo (`~/.config/kalshi/`), never committed | cross-venue agreement is the confidence signal; secret hygiene | CLAUDE:40, :192 |
| 2 | Kalshi lane state is per box (desktop SIGNED, laptop UNSIGNED); verify with `kalshi.py status` | a laptop session must not report the signed lane dead fleet-wide | CLAUDE:192; STATUS:128; SCRATCH:34 |
| 3 | `KALSHI_ODDS_LOG.tsv` separate schema; never merge into `ODDS_LOG` | OI and cents columns | CLAUDE:228 |
| 4 | KB rows are marked STALE / SUPERSEDED / CORRECTED, never deleted | DerivedFrom chains | CLAUDE:49 |
| 5 | Three published σ stay retracted (KB-ORC-064); `metrics.py verify` is the receipt | | SCRATCH:53; CLAUDE:237 |
| 6 | Never difference across a slug change (‖) in `trade_marks.py`; never chart the spread across regimes | relisted and month-stamped contracts | CLAUDE:232, :204; TRADE:8 |
| 7 | Spread tool `SERIES_ENDED` switch: prints SERIES ENDED, exits 0, writes no row; clearing it is part of a relist | keeps the routine OK, not PARTIAL | disruption_supply_spread:130; SCRATCH:48 |
| 8 | Never `pull --log --force`; Kalshi pull has no double-log guard | duplicate rows | STATUS:130; SCRATCH:55 |
| 9 | Routine contract: pulls only, commits four files path-scoped, never pushes | grading belongs to a live session | SCHEDULED_RUNS:18-21 |
| 10 | `routine_check.py` `NYSE_CLOSED` lacks 2027; dates print CANNOT-EVALUATE until added (owed before 2027-01-01) | | routine_check:90; SCRATCH:28 |
| 11 | Hormuz 0-ships flag is context only, never the disruption leg | a closure is a supply event | CLAUDE:205; STATUS:129 |
| 12 | `NEXUS_BRIEF.md` folded LAST every session, even no-change | NEXUS reads its stamp | CLAUDE:51 |
| 13 | CME is unreachable from this box: do not re-attempt; Yahoo + NY Fed EFFR with both caveats | | SCRATCH:53; CLAUDE:80 |
| 14 | `LEDGER_GLOB` excludes `SCHEMA.tsv` and `T6_PIN.tsv` on purpose | | LEDGER_GLOB:14-16, :29 |

Old-profile items checked: still true and kept: 1 (two venues, creds), 2 (per-box lane), 3 (separate Kalshi schema), 4 (KB lifecycle), 7 (retracted σ). **Dead or changed:** "0-ships `⛔RESOLVED` fires every session by design, do not clean up" (KB records a code fix that made "Fires every session" false; now item 11); "SCRATCH opens with CARRIED FRAMING above the text it corrects" (standing framing now sits inside CARRY-FORWARD, SCRATCH:43); "Brier scoreboard DOES NOT EXIST" (F1_BRIER built 11/26); "no utility ladder leg reads the calibration column" (WQ-180 added it to L3, utility-agent:73-75). Not re-verified: the `history --write` two-rows-per-day rule (old item 5); the boot↔closeout mirror is still stated (CLAUDE:25).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (ORACLE Utility L4 / H at cutoff, last scored 2026-11-18). Where a grader reads each leg (utility ladder, utility-agent:72-78):

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` section list (T1) |
| L1 STATUS + BOTTOM LINE | STATUS:10 Alerts, :134 BOTTOM LINE |
| L2 structured record | `KB.tsv` Status column; `ODDS_LOG` / `ROUTINE_RUNS` receipts; `git log -- AGENTS/ORACLE/workbook/` |
| L3 role rubric + calibration loop built and accruing | METRICS §§ 1-10 applied in STATUS alerts (depth, platform, date per figure); `F1_BRIER.tsv` rows and SUMMARY :9 |
| L4 output consumed | `NEXUS_BRIEF.md` stamp :3; TERRY / BRENT filings of ORACLE packets (`git log` of their inboxes); WQ-671 A citations |
| L5 clean closeouts, current | SCRATCH:3, :33 push receipt; `ROUTINE_RUNS.tsv` and `routine_check.py` NOT READ days; STATUS:125 ungraded windows |
| L5 mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

1. **Calibration leg timing:** the L3 calibration leg was added 2026-09-05; `F1_BRIER.tsv` was built 2026-11-26. Whether ORACLE's L4 between those dates rested on a waiver is a grader question, not answered here.
2. **F1 scope:** one family (bank failure, n=6, not independent). No crowd-accuracy record for Fed, Iran or recession markets was found; whether one is owed is DAEDALUS's call.
3. **READS.tsv:** no ORACLE row found at cutoff. Not established whether desks of this kind are meant to declare there.
4. **Not read:** `scripts/polymarket.py` and `kalshi.py` bodies; `MAINTENANCE.md` beyond head and section list; `research/`, `analysis/`, `outbox/`, `inbox/processed/`; `test_daily_pull_sync.sh`; `trade_marks.py` and `t6_pin.py` bodies; `upgrades/` has no ORACLE card.
5. **Reader A claims taken at its word:** commit list for the period, TERRY and BRENT filing hashes, settled-pin helper (not replayed).
6. **After the cutoff:** two unprocessed inbox packets (DAEDALUS gate-basis sweep 12/01, FALCON pause positions 12/02) and PROME's DOCKET L1332 read (due 12/04).
