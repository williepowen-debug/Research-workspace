# Agent Profile — LABOR

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `CHARTER_DETAIL.md`, `TRADE.md`, `LESSONS.md`, `BUILD_DEBT.md`, `NEXUS_BRIEF.md`, `workbook/PREDICTIONS.tsv` (all rows' ID, confidence, status), `workbook/PREDICTIONS_SCOREBOARD.md`, `workbook/KB.tsv`, `workbook/PUBLISHED.tsv`, `workbook/PAYROLL_VINTAGES.tsv`, `docket/CATALYSTS.tsv`, the three live cards, `scripts/boot.py`, docstrings of `spine_check.py`, `card_required_check.py`, `card_partition_check.py`, `predictions_due.py`, `labor_data.py` · listed only: `archive/`, `domain/`, `sources/`, `inbox/` (incl. processed), `outbox/delivered/`, `docket/graded/`, `STATUS_DETAIL.md`, `BUILD_DEBT_CLOSED.md`
**Staleness:** refresh when ANY fires — the charter's `## ` section list changes (fingerprint `893edb75` at cutoff) · the set of files named on boot steps B1, B3 and B4 changes (at cutoff: `CHARTER_DETAIL.md` `LESSONS.md` `STATUS.md` `STATUS_DETAIL.md` `workbook/PREDICTIONS.tsv` `workbook/PREDICTIONS_SCOREBOARD.md`) · a top-level file of `AGENTS/LABOR/` appears or disappears (at cutoff: BUILD_DEBT.md BUILD_DEBT_CLOSED.md CHARTER_DETAIL.md CLAUDE.md LESSONS.md NEXUS_BRIEF.md STATUS.md STATUS_DETAIL.md TRADE.md board_log.tsv) · LABOR's FLEET_MAP class or level changes (Market L5) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && echo "sections=$(grep '^## ' AGENTS/LABOR/CLAUDE.md | md5sum | cut -c1-8)"; echo "boot_named=$(grep -E '^B(1|3|4)\.' AGENTS/LABOR/CLAUDE.md | grep -oP '\x60[A-Za-z_/]+\.(md|tsv)\x60' | sort -u | tr '\n' ' ')"; echo "root_files=$(git ls-tree --name-only HEAD AGENTS/LABOR/ | grep -F . | sed 's#AGENTS/LABOR/##' | tr '\n' ' ')"; echo "map=$(grep -P '^LABOR\t' AGENTS/DAEDALUS/FLEET_MAP.tsv | cut -f2,3)"`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | U.S. employment: claims, payrolls, JOLTS, WARN, Challenger, staffing, federal workforce, geographic | `CLAUDE.md:3`, `:167-174` |
| Class | Market (FLEET_MAP) | `FLEET_MAP.tsv` LABOR row |
| Role | Early warning; head of the chain LABOR → CARL / REGINALD / LIQUID | `CLAUDE.md:4`; `NEXUS_BRIEF.md:4` |
| Spawned by | PROME (spawned-mode boot card); also launched in its own dir | `CLAUDE.md:18-20` |
| Thesis state at cutoff | Freeze ("low-fire, low-hire") thesis **stood down** 2026-11-06 when its own bull-side kill (freeze-thaw v2) fired; low-fire half holds. Composite 22/80 | `STATUS.md:3`, `:33`, `:87` |
| Position | None; KELYA put expired 2026-08-21 | `TRADE.md:2`, `STATUS.md:91` |

## 2. File anatomy

Tracked at cutoff: 410 files, 4,089,836 B.

| Folder | Files | Bytes |
|---|---|---|
| (root) | 10 | 631,941 |
| archive/ | 19 | 434,205 |
| docket/ | 35 | 518,605 |
| domain/ | 41 | 898,425 |
| inbox/ | 245 | 672,947 |
| outbox/ | 15 | 101,720 |
| registry/ | 1 | 2,778 |
| reports/ | 2 | 18,373 |
| scripts/ | 15 | 176,296 |
| sources/ | 14 | 93,258 |
| tools/ | 5 | 47,679 |
| workbook/ | 8 | 493,609 |

| File | Holds | Bytes | Read when |
|---|---|---|---|
| `CLAUDE.md` | Charter, 310 lines, 13 `## ` lines (one is the outbox template at `:129`); spawned-mode card + B0–B6 / C1–C6 | 47,819 (ceiling 50,000) | every spawn |
| `CHARTER_DETAIL.md` | Cold half of charter: origins, `h1119-*` blocks moved 11/19 | 25,120 | grep only, never boot |
| `STATUS.md` | HOT half: matrix, KEY THRESHOLDS, predictions, EXIT RULES, calendar, pickup, bottom line | 24,391 (rotate ≥24,412) | B1 |
| `STATUS_DETAIL.md` | COLD half: graded history, per-release evidence, rotated blocks | 335,872 | grep only |
| `LESSONS.md` | 3 newest lessons full (L-35 to L-37) + cold rule index | 13,841 | B3 |
| `NEXUS_BRIEF.md` | Tier-1 brief; CROSS-DOMAIN first, then VIEW, CALIBRATION, NEXT, FORWARD | 16,761 | NEXUS reads whole |
| `TRADE.md` | §1 Transmission Signal Index (T-numbers), §2 KELYA, no marks | 7,325 | on demand |
| `BUILD_DEBT.md` / `_CLOSED.md` | Live owed-code register (13 rows) / closed rows moved verbatim | 19,360 / 74,168 | C5 |
| `board_log.tsv` | WALTER-card dispositions, v0.2 header | 67,284 | B5a |
| `workbook/PREDICTIONS.tsv` | LAB-01..24, 9 columns | 47,534 | B4 / C2 |
| `workbook/PREDICTIONS_SCOREBOARD.md` | §A as-made Brier book, Stats, §C 15 pre-write gates, §D | 38,649 | B4 |
| `workbook/KB.tsv` | Append-only evidence, 13-col, through KB-LAB-289 | 304,101 | C3 |
| `workbook/PUBLISHED.tsv` | Publisher ledger with `suppress_until` and `status` | 72,303 | C2, consumer_check |
| `workbook/PAYROLL_VINTAGES.tsv` | ALFRED payroll vintage table, two-clock header | 5,722 | on demand |
| `workbook/VX.tsv`, `FLOW.tsv` | FROZEN 2026-06-26 | 17,513 / 5,958 | never write |
| `docket/CATALYSTS.tsv` | Catalyst source of truth, 8 columns, 14 rows | 11,503 | B2 / B5 |
| `docket/GRADING_CARD_*.md` (3 live) | Frozen cards for 12/3 claims, 12/3 Challenger, 12/4 NFP | 37,293 | B5b |
| `docket/graded/` | 28 consumed cards | in docket/ total | never re-enumerated |
| `scripts/boot.py` + 5 sub-scripts | B2 orchestrator; also runs root `ledger_staleness.py` over `**/*.tsv` | 10,466 | B2 |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | `CLAUDE.md:10-12` key tension; `STATUS.md:3` status line; `STATUS.md:63-64` FED TRAP (pointer) | "Headline hiring recovery vs thin quality underneath" since 11/6; core tension text cold in DETAIL | yes, mostly cold |
| Convergence / scoring | `STATUS.md:12-33` | 16 live vectors (v1–v17, v9 merged into v6), 5-point scale, total 22/80; every row carries its own drop/return letter | yes |
| Invalidation / exit | `STATUS.md:83-91` § EXIT RULES | Kill A, Kill B, FREEZE-THAW v2 (FIRED), break-confirm; heading carries the C1 vintage-sweep stamp | yes |
| Thresholds | `STATUS.md:37-57` § KEY THRESHOLDS; T-numbers in `TRADE.md` §1 | Metric · current with `obs` date · bands · state with computed distance | yes |
| Predictions | `workbook/PREDICTIONS.tsv`; `STATUS.md:68-79`; scoreboard | 24 rows: 6 OPEN (LAB-08, 12, 18, 20, 22, 24), 17 RESOLVED (LAB-11 VOID inside), 1 REHOMED; as-made mean Brier 0.310, n=16 | yes |
| Cross-agent routing | `CLAUDE.md:105-142` outbox + RECIPIENT PATHS; `:184-199` critical sends; `TRADE.md` §1 full table | SIGNALS → WALTER; analysis → recipient inbox; `outbox/` for PROME asks only | yes |
| Data freshness | `CLAUDE.md:43-49` B2 / B2a; `spine_check.py` | parses STATUS `obs YYYY-MM-DD` tokens vs FRED | yes, automated |
| Calibration discipline | scoreboard §C (15 gates), charter C2-0 and C2 two books | latest-mark forward-only vs first-call as-made | yes |

*Changed since the prior body:* thesis stood down 11/6; matrix now /80 with 16 vectors; dated stamp on EXIT RULES exists.

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md` § EXIT RULES (`:83-91`) | Kill A (NFP ≥+200K ×3 revised) and Kill B (claims ≤185K ×5) kill the bear read; FREEZE-THAW v2 killed the freeze thesis; break-confirm (claims >250K 4+ wk or LT share >30%) confirms the bear | `:83` "## EXIT RULES · vintage sweep (C1) run 2026-12-01 10:16 ET" | `:87` "🔴 **FREEZE-THAW v2 (bull-side kill): FIRED 2026-11-06 …"; counters "0 of 3", "0 of 5" |
| `docket/GRADING_CARD_*.md`, top level only (3 live) | Pre-committed bands for vectors, LAB rows and T-triggers on one print | claims card `:4` "**Frozen:** 2026-11-25 (stamp on the commit)"; Challenger and NFP cards `:3` "**Written:** 2026-11-26 …" | grade written into STATUS + card, then `git mv` to `docket/graded/` (`CLAUDE.md:65`) |
| `STATUS.md` § KEY THRESHOLDS (`:37-57`) | T-01..T-13 cross-desk triggers, Kill B bull leg | per-row `obs YYYY-MM-DD` tokens, e.g. `:41` "[w/e Nov 21 · obs 2026-11-21 · DOL 2026-11-25]" | State cell "Not fired" / fired, with computed distance |
| `STATUS.md` CONVERGENCE MATRIX letters (`:16-31`) | Each vector's drop and return letter | per-row "Graded MM/DD"; no section stamp | "🛑 STOOD DOWN 11/6" in the row |
| `workbook/PREDICTIONS.tsv` | OPEN rows resolve TRUE/FALSE | `Date_Made` column; dated marks in `Confidence` ("27% [2026-11-25]") | `Status` RESOLVED + `Date_Resolved` + `Outcome` |
| `TRADE.md` §1 state notes (`:38`) | T-05 = Kill A mirror | `:38` "re-stamped 2026-11-26 on the 11/6 vintage" | "DORMANT" |

## 4. Deviations from standard

| Deviation | Verdict | Evidence |
|---|---|---|
| Thresholds homed in STATUS, charter holds a pointer only | equivalent (one source per metric) | `CLAUDE.md:248` |
| Matrix denominator 80 (16 vectors), numbering skips v9 | equivalent; graders must not assume /75 | `STATUS.md:33` |
| Two cold halves (STATUS_DETAIL 335,872 B, CHARTER_DETAIL 25,120 B), both "never a boot read" | better: hot files meet caps; but verbatim-move claims are self-asserted, not crc-checked by DAEDALUS | `CLAUDE.md:276`, `:294` |
| Bear thesis stood down with no re-arm letter; re-arming needs Will | equivalent; the desk now runs on low-fire monitoring plus per-vector letters | `STATUS.md:19`, `:89` |
| `KB.tsv` banner still says "mtime staleness alert" while `boot.py` replaced the mtime leg with root `ledger_staleness.py` (BD-22); KB has no two-clock header, so its vintage falls back to commit time | debt, minor (stale banner) | `KB.tsv:1`; `scripts/boot.py:118` |
| STATUS records "inbox 2 + WALTER 6 → 0" at 10:16 on 12/1, but ISHM's packet committed at 10:11 sits unconsumed in `inbox/` at cutoff | debt, n=1 closeout defect | `STATUS.md:2`; commit `133038bbe9` |
| STATUS at 24,391 B is 21 B under its own 24,412 B rotate line | watch | `STATUS.md:6` |
| LAB-11 recorded `RESOLVED` / `VOID` in the ledger; scoreboard excludes it as VOID | equivalent, but a status grep counts it as resolved | `PREDICTIONS.tsv:12`; scoreboard `:51` |

## 5. Load-bearing context / DO NOT TOUCH

| # | Rule | Evidence (cutoff) |
|---|---|---|
| 1 | `STATUS_DETAIL.md` and `CHARTER_DETAIL.md` are cold; making either a boot read gives it a budget it cannot meet | `CLAUDE.md:22`, `CHARTER_DETAIL.md:5` |
| 2 | Charter `🔒 CHARTER_DETAIL.md § h1119-*` pointers resolve to anchors by name; renaming an anchor orphans a rule's history | `CLAUDE.md:23`; `CHARTER_DETAIL.md:91` |
| 3 | `docket/` top level = live cards only; B5b's `ls` does not recurse into `docket/graded/`. Never delete a card; repoint citers before moving | `CLAUDE.md:64-65` |
| 4 | A card's commit is its freeze receipt; graded cards stay frozen | claims card `:4` |
| 5 | `spine_check.py` parses STATUS `obs YYYY-MM-DD` tokens; changing that token form blinds the B2a gate | `CLAUDE.md:47`, `:297` |
| 6 | `boot.py --verbose` is mandatory; the default view hides the claims line B2a needs | `CLAUDE.md:48` |
| 7 | Kill A is on the REVISED series (L-02); U-3 is a reported gauge, never a trigger (L-06); EPOP carries T-03/T-04 | `STATUS.md:85`, `:44-45`; `CLAUDE.md:192` |
| 8 | Scoring is as-made; latest-mark only with a contemporaneous dated `Confidence` cell, forward-only. LAB-06's 0.64 stays in the mean | scoreboard `:20`, `:53`; `CLAUDE.md:88` |
| 9 | `PREDICTIONS.tsv` status vocabulary is terminal; `predictions_due.py` reads it | scoreboard `:7` |
| 10 | VX.tsv and FLOW.tsv are FROZEN; never write | `VX.tsv:1`, `FLOW.tsv:1` |
| 11 | `docket/CATALYSTS.tsv` is the catalyst source of truth; STATUS calendar is its twin | `CLAUDE.md:52`, `:302` |
| 12 | TSV rows go through root `scripts/tsv_append.py`, never `printf`/`echo` | `CLAUDE.md:62` |
| 13 | `boot.py`'s `**/*.tsv` glob for `ledger_staleness.py` is deliberate; the default drops two live docket ledgers | `scripts/boot.py:124-128` |
| 14 | `PAYROLL_VINTAGES.tsv` regimes are computed from first prints only | `PAYROLL_VINTAGES.tsv:4` |
| 15 | `INDEPENDENCE_MAP_20260904_NFP.md` (witness-type fence) is still cited by the live 12/4 NFP card | NFP card `:6` |
| 16 | `scripts/tests/*.py` run directly, not via pytest | `CLAUDE.md:293` |

**Old items now dead:** "CLAUDE.md at the 54,250 B single-read cap" (47,819 B after `d56b476ddf`); "STATUS 31,630 B" (24,391 B); "no section date stamp on EXIT RULES" (`STATUS.md:83` carries one); "NEXUS_BRIEF 83,994 B, VIEW-first" (16,761 B, CROSS-DOMAIN first at `:14`); "the Prior-stamp chain is the cuttable mass" (prior headers now rotated to DETAIL, `STATUS.md:2`); "OPEN_ITEMS inventory, do not maintain" (file archived, `archive/OPEN_ITEMS_2026-09-03.md`); card counts "9; 5 since 8/13" (28 graded + 3 live). Not re-verified at cutoff: "superseded band blocks stay", "suppress_until rows expire, never cleared early", "struck-not-deleted text is history".

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (LABOR row). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` size and `## ` sections; `STATUS.md` size vs 32,550 B |
| L1 current judgment | `STATUS.md:3`, `:113-121` BOTTOM LINE |
| L2 logging | `workbook/KB.tsv` tail, `workbook/PUBLISHED.tsv`, `board_log.tsv` |
| L3 convergence matrix | `STATUS.md:12-33` |
| L3 exit rules | `STATUS.md:83-91` |
| L3 predictions resolving | `workbook/PREDICTIONS.tsv`; scoreboard §A `:12` and Stats `:47-53` |
| L3 dated falsification | live cards' freeze lines + first commit; `STATUS.md:83` stamp |
| L4 trade leg | `TRADE.md:2`; TERRY NO CARD answers naming LABOR |
| L4 signals flowing | `NEXUS_BRIEF.md`; `STATUS.md:52` same-day route; `PUBLISHED.tsv` consumers |
| L5 clean closeouts | `STATUS.md:2` header vs inbox at the closeout commit; `git log -- AGENTS/LABOR/` |
| L5 mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

1. Not read: `STATUS_DETAIL.md` (335,872 B), `domain/`, `sources/`, `archive/`, processed inboxes, the 28 graded cards, `BUILD_DEBT_CLOSED.md`, `alfred_vintages.py`, `tools/*`. The "verbatim and contiguous" move claims for both cold halves are LABOR's own and unchecked here.
2. The ladder definition (`AGENTS/DAEDALUS/OPERATIONS.md`) was not read; section 6's leg names follow the PR11 reader's table.
3. FLEET_MAP's gap cell lists open predictions as LAB-18, 20, 22, 24; the ledger also holds LAB-08 and LAB-12 OPEN (`PREDICTIONS.tsv:9`, `:13`). DAEDALUS's cell, not the desk's, is incomplete.
4. Whether `ledger_staleness.py` reads KB.tsv by commit time (no two-clock header) was inferred from root Data Hygiene, not run.
5. Long charter lines (`:12`, `:51`, `:65`, `:83`, `:88`) were read to about 900 characters each; their tails were not read.
6. Five WALTER cards (12/1 16:58 and 12/2) arrived after LABOR's last session; they are normal pending work, not a defect.
