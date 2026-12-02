# Agent Profile — VIOLET

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `README.md`, `workbook/README.md`, `workbook/PREDICTIONS.tsv`, `workbook/LEDGER_GLOB` · by head and structure: `thesis/VIX_THESIS.md` (headings, predictions table, tail), `thesis/CHANGELOG.md`, `TRADE.md`, `CANARY_MAP.md`, `SIGNAL_INTAKE.md`, `CALENDAR.md`, `SCRATCH.md`, `MEMORY.md`, `MAINTENANCE.md`, `NEXUS_BRIEF.md`, `LAST_COMPLETION.md`, `workbook/KB.tsv` (header, row count), scripts `boot.py`, `closeout_guard.py`, `run_tests.py`, `canary_staleness.py`, `convergence_score.py` (docstrings and check lists), VIOLET rows in `PROME/registry/READS.tsv`, `PROME/DOCKET.tsv`, `PROME/GATES.tsv` · listed only: `archive/`, `inbox/`, `outbox/`, `research/`, `reports/`, other scripts and workbook ledgers
**Staleness:** refresh when ANY fires — (1) `workbook/PREDICTIONS.tsv` disappears, or `workbook/KB.tsv` line 1 stops being the column header (a two-clock vintage line lands); (2) the set of files the charter's boot steps tell the desk to Read changes (today STATUS, SCRATCH, MEMORY, CALENDAR); (3) the charter's `## ` section list changes; (4) the script set in `closeout_guard.py` BLOCKING changes · day clock: 60 days.
*Machine-evaluable:* `cd /home/willi/Research-workspace && git show HEAD:AGENTS/VIOLET/workbook/KB.tsv | head -1 | cut -c1-10; git cat-file -e HEAD:AGENTS/VIOLET/workbook/PREDICTIONS.tsv && echo PRED=present; git show HEAD:AGENTS/VIOLET/CLAUDE.md | grep -o '^[0-9]*[a-z]*\. \*\*Read `[^`]*`' | tr '\n' ' '; echo; git show HEAD:AGENTS/VIOLET/CLAUDE.md | grep '^## ' | tr '\n' '|'; echo; git show HEAD:AGENTS/VIOLET/scripts/closeout_guard.py | sed -n '/^BLOCKING/,/^]/p' | grep -o '"[a-z_]*\.py"' | tr '\n' ' '`

> Durable understanding: section tasks read this, not the raw desk. Re-read the actual file before applying any change. VIOLET is a live desk: every change to its files is a task packet, never a direct edit (DAEDALUS AUTHORITY, both guards).

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | VIX, volatility term structure, implied vol, vol-of-vol | `CLAUDE.md:3` |
| Class / roster | Market; ROSTER active | `FLEET_MAP.tsv` VIOLET row; `PROME/ROSTER.md:65` |
| Role | Early-warning layer for regime shifts; broadcasts the vol regime to HENRY, LIQUID, RED through `NEXUS_BRIEF.md`; inbound routed by WALTER per `SIGNAL_INTAKE.md` | `CLAUDE.md:4` |
| Owns / does not own | Owns VIX curve, VIX9D/3M/6M ratios, VVIX, SKEW, VIX options and CFTC VIX positioning, credit-to-vol timing. Does not own credit spreads (LIQUID), equity and gamma (HENRY), sizing (TERRY) | `CLAUDE.md:83-100` |
| Posture at cutoff | LOW_VOL confirmed on Cboe History 12/01 (VIX 19.26); thesis v4.1.13; no position, $0 moved | `STATUS.md:7,11,21` |

## 2. File anatomy

Tracked at the cutoff, per top-level folder (files / bytes): root 13 / 359,709 · `archive/` 43 / 676,364 · `artifacts/` 2 / 50,294 · `inbox/` 412 / 1,149,938 (no packet outside `processed/`) · `outbox/` 31 / 169,066 · `registry/` 2 / 8,002 · `reports/` 33 / 122,497 · `research/` 476 / 16,585,596 · `scripts/` 52 / 532,175 · `thesis/` 2 / 156,819 · `workbook/` 35 / 3,187,672.

| File | Bytes | Holds | Role |
|---|---:|---|---|
| `CLAUDE.md` | 22,142 | Charter: boot 0 to 5c, write-back 7 to 14, domain, outbound triggers, files table | charter |
| `STATUS.md` | 10,129 | As-of block, BOTTOM LINE, dashboard, GATE STATUS, convergence matrix, regime, queue | live state, boot read 1 |
| `SCRATCH.md` | 3,594 | Own next-boot handoff | boot read 2 |
| `MEMORY.md` | 22,584 | Regime definitions, divergence framework, metric semantics | boot read 3 |
| `CALENDAR.md` + `workbook/CATALYSTS.tsv` | 13,451 + 1,885 | Human and machine twins of dated catalysts | boot read 4 |
| `thesis/VIX_THESIS.md` | 75,111 | Framework, L1 base-rate table, Path A / Path B, predictions table | durable thesis |
| `thesis/CHANGELOG.md` | 81,708 | Old view to new view per version | history |
| `workbook/KB.tsv` | 844,259 | 418 evidence rows (KB-VIO-001 to -418), 13 columns | permanent record |
| `workbook/PREDICTIONS.tsv` | 3,583 | 11 registered predictions, 10 resolved, 1 OPEN | prediction index |
| `TRADE.md` | 34,347 | Construction boundary, closed trades, historical frameworks, trade log | trade surface |
| `CANARY_MAP.md` | 17,393 | v1.3 instrument map, tiers 1 to 3, staleness contract | early-warning map |
| `SIGNAL_INTAKE.md` | 16,907 | WALTER subscription, ACTIVE THRESHOLDS lines | thresholds |
| `NEXUS_BRIEF.md` | 2,654 | Cross-agent brief | outbound |
| `MAINTENANCE.md` | 41,043 | Reverse-chronological structural log | structure history |
| `LAST_COMPLETION.md` | 10,031 | FROZEN 2026-09-06, not maintained | historical |
| `board_log.tsv` | 162,257 | WALTER intake log, exact-ID lookup only | event log |
| `scripts/` | 52 files | 43 top-level scripts, 8 suites in `scripts/tests/`, 1 fixture | quant engine |

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling |
|---|---|---|
| Thesis structure | `thesis/VIX_THESIS.md` | Version in line 1; sections OPERATIONAL LAYER STACK, CENTRAL CLAIM, REGIME-DEPENDENT BEHAVIOR, TRANSMISSION CHAIN (Path A `:290`, Path B `:306`), TRADE IMPLICATIONS, RISK FACTORS, PREDICTIONS `:477`. Canonical base rates at `:159`. The thesis holds no live state; `:536` points to STATUS |
| Convergence / scoring | `STATUS.md:59-74` | 10 vectors × 5 = 50; 28/50 at the cutoff with a dated basis per cell (cells sum to 28). `scripts/convergence_score.py` recomputes the sum and is a BLOCKING closeout contract (`closeout_guard.py:84`) |
| Invalidation / exit | `STATUS.md:19` and `STATUS.md:40-57` | "What would change my mind" with dated levels; GATE STATUS table per instrument. No VIOLET-owned row in `PROME/GATES.tsv` (0 rows with owner VIOLET) |
| Thresholds | `SIGNAL_INTAKE.md:115-130` | ACTIVE THRESHOLDS: LEVEL + INSTRUMENT + WINDOW per line (VVIX 120, VIX3M/VIX 1.000, 20d SKEW 140, VIX 30/40, JPY RV and OVX/VIX percentiles); live margins in STATUS; outbound trigger table `CLAUDE.md:110-116` |
| Predictions | `workbook/PREDICTIONS.tsv` + thesis table `:477-498` + frozen letters in `research/` | TSV is a navigation index (`workbook/README.md:12`); the frozen letter and dated grade govern. States: CONFIRMED 4, KILLED 2, VOID 1, RESOLVED_MISS 1, HELD 1, HELD_WITH_DEFECT 1, OPEN 1 (VIO-PRED-11, resolves 12/16, DOCKET L1228) |
| Cross-agent routing | `NEXUS_BRIEF.md` (primary), `outbox/` for 🔴-acute only, dated memo to `PROME/inbox/` at every closeout | `CLAUDE.md:52-53,118`; inbound via `inbox/WALTER/` and `board_log.tsv` (`CLAUDE.md:31-34`) |
| Trade | `TRADE.md` | FLAT; `## CURRENT CONSTRUCTION BOUNDARY` `:54` says TERRY owns structure, Will approves; frameworks below are headed HISTORICAL |
| Boot / closeout mechanics | `scripts/boot.py` (17 stages in `BOOT_SEQUENCE`, `:31`); `scripts/closeout_guard.py` (11 BLOCKING contracts `:78-116`, 1 ADVISORY `:117-119`) | A missing guard script returns rc 2 "CANNOT CERTIFY" (`closeout_guard.py:129`); a boot stage that fails prints STAGE FAILED (`boot.py:189`) |

**Changed since the prior body (2026-09-04):** a PREDICTIONS.tsv exists, the matrix is 10 × 5 = 50, the closeout guard has 11 blocking contracts and fails closed on a missing script, and STATUS is 10,129 B, not near the cap.

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md` § BOTTOM LINE "What would change my mind" (`:19`) | The LOW_VOL read and the faded-stress view | `**As of:** December 2, 2026 (Wednesday), 15:49 ET` (`:3`); `**Last real data refresh:** 2026-12-02` (`:7`) | BOTTOM LINE rewritten with the regime change; regime line in REGIME STATUS (`:78`) |
| `STATUS.md` § GATE STATUS (`:40-57`) | Per-instrument lines: VIX 30/40, +30% in 5 days, VIX3M/VIX inversion, VVIX 120, cheap-tail, coiled spring | same As-of stamp (`:3`) | State cell word: **FIRED** with date and value, **NOT MET**, **FAILED**, **ARMING n/4**, **CLOSED** |
| `thesis/VIX_THESIS.md` § PREDICTIONS (`:477-498`) | Thesis predictions 1 to 7 (2' FAILED 11/29) | Version and date in line 1: `# VIX THESIS (v4.1.13 — ... 2026-12-02` | Outcome column per the scoring rules `:492-498` (PASSED, FAILED, PARTIAL HIT, INCONCLUSIVE / CLOSED, FALSIFIED) |
| `workbook/PREDICTIONS.tsv` | Registered letters VIO-FOMC-0916 legs, F-B, VIO-PRED-07 to -11 | per-row `resolve_date` and `Date_Made` columns; no file-level stamp | `status` column: CONFIRMED, KILLED, VOID, RESOLVED_MISS, HELD, HELD_WITH_DEFECT; OPEN while live |
| `research/*/LETTERS.md`, `research/*PREREG*` (frozen letters) | The registered call itself; governs over the TSV | the letter's own frozen date | Dated GRADE file beside it, never a rewrite (`README.md:25`) |
| `thesis/CHANGELOG.md` | Records each thesis-level flip | `## December 2, 2026 — v4.1.13: ...` (`:9`) | New dated entry, old view to new view |

RED owns RED-FT-10 / FT-06 / RED-29 (the SKEW falsifiers); VIOLET supplies the bars only (`STATUS.md:50`). The scanner should not read them as VIOLET surfaces.

## 4. Deviations from standard

| Deviation | Verdict | Evidence |
|---|---|---|
| `workbook/KB.tsv` opens on its column header with no `Last real data refresh` line; the workbook register forbids prepending banners that break readers, so the staleness tool reads it on git time | debt (declared; the L5 leg names it) | `workbook/README.md:3`; KB row 1 at line 2 |
| `README.md:14` and `workbook/README.md:12` say PREDICTIONS.tsv holds "six resolved" entries; the file holds 11 rows, 10 resolved and 1 OPEN | debt (stale navigation) | `workbook/PREDICTIONS.tsv:2-12` |
| The thesis tail says open predictions live in "`workbook/KB.tsv` + this file's prediction table" and never names PREDICTIONS.tsv | debt (three-way registry pointer) | `thesis/VIX_THESIS.md:539` |
| The charter FILES table still says MOVE is "investing.com PRIMARY, yfinance cross-check only"; STATUS and boot.py say investing.com is DISABLED and MOVE reads on yfinance only | debt (charter behind a 12/01 change) | `CLAUDE.md:173`; `STATUS.md:6`; `scripts/boot.py:48` |
| The thesis carries its own `## CHANGELOG` section (`:19-145`) beside `thesis/CHANGELOG.md` | equivalent (short pointers to the full entries) | `thesis/VIX_THESIS.md:21` |
| Three root-level `scripts/test_*.py` files sit outside `scripts/tests/`, which `run_tests.py` globs; they are in neither BLOCKING nor BOOT_SEQUENCE | debt or deliberate, unverified | `scripts/run_tests.py:39,57` |
| `TRADE.md` review stamp: only the header and Credit-Vol Lag section were re-read on 11/5; other historical frameworks not re-read | equivalent (bannered HISTORICAL) | `TRADE.md:221` |
| Open tool defect: `implied_corr.py` and `vix_options.py` stamp wall-clock dates on weekend boots; `implied_corr.py` stamps SETTLE by the clock | debt (desk-owned, queued) | `STATUS.md:96` |

Rich local forms that are not defects: the ACTIVE THRESHOLDS LEVEL + INSTRUMENT + WINDOW format, the frozen-letter plus dated-grade prediction method, and per-cell dated convergence bases.

## 5. Load-bearing context / DO NOT TOUCH

Verified at the cutoff:
- **Frozen letters and research are immutable record.** Grades go in a dated file beside the letter; never rewrite a letter (`README.md:25`). The TSV defers to the letter (`workbook/README.md:12`).
- **Do not prepend a banner to any raw workbook TSV** (`workbook/README.md:3`): readers parse line 1 as the schema. A KB two-clock fix must be designed around this, not pasted in.
- **`thesis_bump_check.py` is ADVISORY by design**; do not move it into BLOCKING (`closeout_guard.py:117-119`; charter `CLAUDE.md:60`).
- **Boot warns, closeout blocks**: the asymmetry is deliberate (`closeout_guard.py:29`).
- **`run_tests.py` fails closed below MIN_SUITES = 4**; renaming or moving a suite out of `scripts/tests/` blocks closeout (`run_tests.py:45`).
- **NEXUS_BRIEF is rewritten only when a figure, threshold or cross-desk send changed, and then as the last write-back** (`CLAUDE.md:53`); a `writeback_order_check.py` BLOCKING contract enforces the order (`closeout_guard.py:82`).
- **`board_log.tsv` is lookup-only**: exact field-2 search, never a whole read, never rotated (`CLAUDE.md:32`).
- **`^SKEW` values are integrity-checked at the moment of use, not at boot** (`CANARY_MAP.md:41-43`): do not "fix" this into a boot check.
- **Refused sources (Cboe delayed-quote endpoint, investing.com) stay disabled** until Will's 12/07 list (`STATUS.md:6`, `STATUS.md:97`).
- **`LAST_COMPLETION.md` is FROZEN**; the PROME delivery is the dated memo in `PROME/inbox/` (`CLAUDE.md:52,161`).

Dead items from the old profile: "STATUS at 99.99% of the cap" (now 10,129 B); "no PREDICTIONS.tsv"; "11-vector / 55-point matrix"; "closeout guard fails OPEN on a missing script" (now rc 2, `closeout_guard.py:129`); "boot prints clean over a crashed stage" (now STAGE FAILED, `boot.py:189`); "TRADE.md log shows the closed spread OPEN" (log now shows CLOSED, `TRADE.md` trade log); "thesis tail 86 days stale" (rotated out, `thesis/VIX_THESIS.md:532`). The old findings register (rows 1 to 18) is history, not current state.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (VIOLET row). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` whole |
| L1 live + current judgment | `STATUS.md:3-21` (As-of, BOTTOM LINE) |
| L2 logging | `workbook/KB.tsv` tail; `workbook/SCHEMA.tsv`; `validate_workbook.py` verdict |
| L3 convergence matrix | `STATUS.md:59-74`; `convergence_score.py` |
| L3 exit rules | `STATUS.md:40-57`; `SIGNAL_INTAKE.md:115-130` |
| L3 predictions resolving | `workbook/PREDICTIONS.tsv`; dated GRADE files named in its `source` column |
| L3 dated falsification surface | `STATUS.md:19`; `thesis/VIX_THESIS.md:477-498` |
| L4 trade leg | `TRADE.md:54-58`; TERRY's STATUS card and VIOLET packets to TERRY |
| L4 signals flowing | `NEXUS_BRIEF.md`; `outbox/` top level; `workbook/FLOW.tsv` |
| L5 clean closeouts, current | latest closeout commit and its STATUS "Done this session" (`STATUS.md:100`); KB.tsv line 1; same-session stamp corrections in `git log` |

## 7. Open questions / comprehension gaps

- No script was run: whether the 11 closeout contracts pass at the cutoff, and whether `canary_staleness.py` sees every CURRENT cell, are unverified.
- `MEMORY.md`, `SCRATCH.md`, `CALENDAR.md`, `MAINTENANCE.md` and `NEXUS_BRIEF.md` were read by head only; their bodies were not checked for contradictions with STATUS.
- Whether the three root-level `scripts/test_*.py` files are run by anything (another caller, a manual step) was not traced beyond the guard, boot and `run_tests.py` lists.
- `check_wq719_exemption.py` lives in `research/2026-11-21_late-wake/`, a folder the desk treats as immutable record; who invokes it was not traced.
- `outbox/` holds 7 top-level packets (8/27 to 11/21) outside `delivered/`; whether that is the desk's sender's-record convention or an unfinished move was not checked.
- `PROME/registry/READS.tsv` VIOLET rows (`:766-780`) carry declaration-time sizes (MEMORY 25,741 B); that is their vintage, not an error.
- The 43 archive files, 476 research files and 33 reports were listed, not read.
