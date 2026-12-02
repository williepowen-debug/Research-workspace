# Agent Profile — AEOLUS

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `TRADE.md` · by head and structure: `THESIS.md` (sections, flip lines), `SCRATCH.md`, `CALENDAR.md`, `LESSONS.md`, `NEXUS_BRIEF.md`, `workbook/PREDICTIONS.tsv` (ID and Status, all rows), `workbook/KB.tsv` (header, count, last row), `LEDGER_GLOB`, `scripts/*.py` (docstrings), `seismic/README.md` triggers, five `DOSSIER.md` heads, `water/workbook/SERIES.tsv` widths, AEOLUS rows of `PROME/registry/READS.tsv` and `PROME/ROSTER.md`, TERRY WQ409 receipt line 21 · listed only: `archive/`, `inbox/`, `outbox/`, `sources/`, `research/`, `design/`, domain `AGENT.md`, `SOURCES.md`, `RUN_REPORT*.md`
**Staleness:** refresh when ANY fires — (1) the charter's `## ` section list changes (fingerprint at cutoff `ee290107`); (2) the backticked file set named in charter § BOOT SEQUENCE changes (at cutoff: `CALENDAR.md`, `PROME/COMBINATION_WATCH.md`, `SCRATCH.md`, `STATUS.md`, `registry/corrections_receipts.tsv`, `water/SOURCES.md`, `workbook/KB.tsv`, `workbook/PREDICTIONS.tsv`); (3) the set of domain folders carrying a `workbook/` changes (at cutoff: `crops hurricane regime seismic water wildfire`); (4) the charter `**Class:**` line changes (fingerprint `6f8eb81f`) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && a=AGENTS/AEOLUS && echo "sections: $(git show HEAD:$a/CLAUDE.md | grep '^## ' | md5sum | cut -c1-8)" && echo "boot-set: $(git show HEAD:$a/CLAUDE.md | sed -n '/^## BOOT SEQUENCE/,/^## CLOSEOUT/p' | grep -oP '\x60[A-Za-z_/]+\.(md|py|tsv)\x60' | sort -u | tr '\n' ' ')" && echo "workspaces: $(git ls-tree -r --name-only HEAD $a | grep -oP "^$a/\K[a-z]+(?=/workbook/)" | sort -u | tr '\n' ' ')" && echo "class: $(git show HEAD:$a/CLAUDE.md | grep -m1 '^\*\*Class:\*\*' | md5sum | cut -c1-8)"`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Climate → economy at the macro level through six fixed channels, not general weather watching | `CLAUDE.md:5`, `:15` |
| Channels | C1 insurance/reinsurance · C2 agriculture/food · C3 energy demand · C4 property · C5 supply chain/logistics · C6 water scarcity/allocation | `CLAUDE.md:112-119` |
| Class / roster | Market (charter and `FLEET_MAP.tsv`); ROSTER row is active, "Climate → economy" | `CLAUDE.md:4`; `PROME/ROSTER.md:90` |
| Florida split | AEOLUS owns El Niño and hurricane-season outlooks as the larger picture; CORAL keeps their Florida effects (Will 2026-11-23, KB-AEO-322) | `CLAUDE.md:94`, `:99` |
| Role in chain | Routes C2/C5 to CARL, C3 to WATT/BRENT, C1/C4 to CORAL (FL) and REGINALD/CREED, C6 to WATT/CARL/MARCO/VULCAN | `CLAUDE.md:230-237` |
| Spawned by | PROME (12/02 session on Will's word, then a short wake) | `STATUS.md:3`; commits `22a2203adb`, `41446f6c0a` |
| Current state | Composite 14/30; C1 dropped to 1 after season end; C6 at 4 is the live channel | `STATUS.md:22`, `:110` |
| Book | Zero capital; five watch rows, none a position idea | `TRADE.md:16`, `:22-26` |

## 2. File anatomy

Tracked at cutoff: **510 files, 11,724,713 B** under `AGENTS/AEOLUS/`.

| Folder | Files | Bytes | Holds |
|---|---|---|---|
| (desk root) | 9 | 259,661 | charter, STATUS, THESIS, TRADE, SCRATCH, CALENDAR, LESSONS, NEXUS_BRIEF, `board_log.tsv` |
| `sources/` | 164 | 8,579,884 | research corpus (list only) |
| `workbook/` | 6 | 660,229 | KB, VX, FLOW, PREDICTIONS, SCHEMA, `LEDGER_GLOB` |
| `water/` | 10 | 592,933 | C5/C6 hydrology workspace incl. `PANAMA_SERIES.md`, `SOURCES_ARCHIVE.md` |
| `archive/` | 52 | 537,725 | rotated STATUS/SCRATCH/dossier/NEXUS blocks, `CHARTER_HISTORY_2026-11-19.md` |
| `inbox/` | 216 | 533,138 | 214 in `processed/`; one WALTER card `SIG-W-20261202-034.md` unprocessed |
| `hurricane/` · `regime/` · `wildfire/` · `seismic/` | 9 · 7 · 7 · 8 | 170,818 · 134,525 · 119,244 · 53,513 | domain workspaces (README, AGENT, DOSSIER, SOURCES, RUN_REPORT, `workbook/`) |
| `research/` | 1 | 27,354 | 2026-11-19 Lake Mead memo |
| `outbox/` | 14 | 23,150 | 12 top-level packets from 7/22 and 8/03, one in `delivered/` |
| `scripts/` | 3 | 17,231 | `domain_log_check.py`, `c3_winter_grade.py`, `aus_wheat_oni_baserate.py` |
| `design/` · `registry/` · `crops/` | 1 · 1 · 2 | 12,045 · 1,693 · 1,570 | layer-contract design; corrections receipts; C2 ledger (`SERIES.tsv`, `LOG.tsv`) |

| File | Bytes | Role | Boot? |
|---|---|---|---|
| `CLAUDE.md` | 48,622 | charter, 359 lines (97% of the 50,000 B desk-charter ceiling) | spawn |
| `SCRATCH.md` | 13,772 | "pick up here", newest block first | step 2 |
| `STATUS.md` | 20,492 | matrix, upgrade triggers, live reads, exit table, predictions, owed register, BOTTOM LINE (112 lines) | step 3 |
| `workbook/PREDICTIONS.tsv` | 62,691 | 19 rows, 12 columns | step 4, column-scoped awk only |
| `CALENDAR.md` | 15,866 | Colorado clock, seasonal clocks, dated upcoming | step 6 |
| `THESIS.md` | 22,743 | per-channel stage tables and flip lines | no |
| `TRADE.md` | 11,737 | five watch rows, stand-down banner, rejected log | no |
| `LESSONS.md` | 74,718 | L-01 to L-53, newest first | no |
| `NEXUS_BRIEF.md` | 8,025 | curated cross-agent brief | closeout step 3 |
| `workbook/KB.tsv` | 553,895 | 361 rows, 13 columns, last `KB-AEO-361` 2026-12-02 | grep and append |
| `board_log.tsv` | 43,686 | WALTER consumption ledger | grep at intake |

Changed since the prior body: sixth workspace `crops/` (ledger only); third script `c3_winter_grade.py`.

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | `THESIS.md` § C1 to C6, § TIER-2 BACKDROP | `stage → mechanism → state` table plus a "Bidirectional flip" line per channel | yes |
| Convergence / scoring | `STATUS.md:11-22` | 1–5 per channel with Independence column and conservation line, "1+2+2+2+3+4 = 14" | yes |
| Invalidation / exit | `STATUS.md:61-78` (state); `THESIS.md` flip lines (rule text) | KILL and CONFIRM rows per channel, verdict cell, separate fired counts | yes, three rows ungradeable (D1) |
| Thresholds | `CLAUDE.md:150-210` bands; `STATUS.md:41-58` Band column | Yellow/Orange/Red per metric with routing; guard rows beside the slot, Powell and 24MS bands | yes |
| Predictions | `workbook/PREDICTIONS.tsv` | `AEO-NN`, confidence, tier, if-falsified action | yes (19 rows) |
| Trade | `TRADE.md` | five dated watch rows, per-row `Last Updated` cell | adequate, row 1 stale (D2) |
| Cross-agent routing | `CLAUDE.md:228-240`; `NEXUS_BRIEF.md`; direct packets to peer inboxes | brief-first, packet for acute; `outbox/` crisis only | yes |
| Ledgers | central `workbook/`; domain `*/workbook/` declared in `LEDGER_GLOB` | one-way layer contract: observations → KB findings → STATUS | yes |

Predictions at cutoff (Status column, all rows): **OPEN 11** — AEO-02, -03, -07, -08, -10, -12, -13, -14, -17, -18, -19. **HIT 7** — AEO-01, -04, -05, -06, -09, -11, -15. **MISS 1** — AEO-16. Nearest resolvers: AEO-18 MWD vote 12/08, AEO-14 12/10, AEO-02 and AEO-10 12/31 (`STATUS.md:82`).

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md` § EXIT / INVALIDATION (`:61-78`) | Per-channel KILL and CONFIRM rows (10 rows) | `:61` "re-derived 2026-12-02 from the THESIS.md flip lines, on DAEDALUS sweep #6" | Verdict cell "**FIRED 11/30**"; line `:78` "Fired: kill rules 1 (C1) · confirm rules 0" |
| `THESIS.md` flip lines (`:25`, `:40`, `:54`, `:69`, `:89-93`, `:111-116`) | Rule text for each kill and confirm | `:5` "Sync note (2026-11-23)" | Rule text only; state is written in STATUS |
| `CLAUDE.md` § C5 → 5 (`:187-210`) + `STATUS.md:29` | C5 upgrade: Kaub ≤40 AND Duisburg-Ruhrort ≤180, 3 complete days; "European low water ended" record | `:187` "Levels RE-KEYED 2026-10-31"; `:210` WQ-741 A 2026-11-23 | STATUS line "NOT FIRED since the window ending 11/13"; a gap fire is a "REGISTERED HISTORICAL FIRE" (`:42`) |
| `STATUS.md` § C6 → 5 (`:31-38`) | Three entry legs (Mead realised, 24MS, Powell realised) plus the milestone band | per-row `[12/01]` reads; `:38` "ORANGE since 12/02" | State column per leg; band colour line |
| `CLAUDE.md` § THRESHOLDS (`:150-180`) | Banded metrics feeding scores | dated rulings in each row | `STATUS.md` Band column |
| `workbook/PREDICTIONS.tsv` | Per-forecast HIT / MISS / FALSIFIED | `Date`, `Timeframe` columns | `Status`, `Date_Resolved`, `Outcome` cells |
| `TRADE.md` row 1 (`:22`) + banner (`:5-12`) | Successor long RNR arming, season-end kill | `:14` "all five rows reconciled 2026-11-23" | STAND-DOWN banner; row conviction cell |
| `seismic/README.md` § ARMED TRIGGERS (`:41-59`) | S-1 to S-4 fire; S-5 log-only (WQ-731) | `:58` "WQ-731, Will 2026-11-23" | `seismic/DOSSIER.md:3` status line |

Not falsification surfaces: `regime/` (root, no score), `CALENDAR.md` (clock), `water/DOSSIER.md:85` (a no-grade restriction, not a kill).

## 4. Deviations from standard

| # | Deviation | Verdict | Evidence |
|---|---|---|---|
| D1 | Three of ten exit rows cannot reach a verdict: C4 kill CANNOT-FIRE (no non-renewal instrument), C5 European kill NOT GRADEABLE (no €/t freight source), C5 pass-through UNKNOWN (CARL's instrument) | debt | `STATUS.md:70`, `:71`, `:73`; `THESIS.md:91` |
| D2 | C1 kill fired 11/30 but `TRADE.md` row 1 still reads "NOT ARMED [11/23]", last changed 11/23; `STATUS.md:27` still says "Exit leg 2 live to 11/30" | debt: fired falsifier unapplied | `TRADE.md:22`; `STATUS.md:27`, `:67`; commit `e6f3e66504` |
| D3 | STATUS self-level line reads L2; ROSTER row reads "DAEDALUS `L2` … missing falsification surface"; map is L4 | debt (stale labels; ROSTER is PROME's) | `STATUS.md:5`; `PROME/ROSTER.md:90` |
| D4 | Charter FILES table omits `crops/`, `scripts/`, `research/`, `design/`, `registry/`, `board_log.tsv`; workspace table lists `crops/` | debt (index gap) | `CLAUDE.md:272-288`, `:345` |
| D5 | `domain_log_check.py` `DOMAINS` covers five folders, not `crops/`, although `crops/workbook/LOG.tsv` exists | debt (guard perimeter) | `scripts/domain_log_check.py:36-42` |
| D6 | Charter at 48,622 B leaves 1,378 B under the desk-charter ceiling; READS row still cites 48,034 B; boot step 4 still says PREDICTIONS "~45 KB" (62,691 B) | debt (thin headroom; stale figures) | `PROME/registry/READS.tsv:522`; `CLAUDE.md:29` |
| D7 | 12 top-level `outbox/` packets from 7/22 and 8/03; charter routes packets direct to recipient inboxes, outbox crisis only | debt (legacy residue) | `CLAUDE.md:253` |
| D8 | Dossiers read "Last real data refresh: 2026-11-05" under a banner that current state moved to SERIES and STATUS | equivalent (dated history) | `water/DOSSIER.md:5`, `:7` |
| D9 | Three-layer contract, no `insurance/` folder, roots unscored, seismic exempt from the liveness guard | better | `CLAUDE.md:292-306`, `:347`, `:352` |

## 5. Load-bearing context / DO NOT TOUCH

| Item | Why | Evidence |
|---|---|---|
| Rhine trigger: grade on unrounded daily means; a day under 90 of 96 readings is skipped, not a miss | SERIES rounds to whole cm; rounding can fake a fire | `CLAUDE.md:188`, `:198` |
| AEO-11 HIT under the old 10-day clause stands; never re-derive it from the current rule | historical resolution | `CLAUDE.md:206` |
| Dark-window scan: record a gap fire as historical, never back-fill a score from it, never let it expire | step 6c | `CLAUDE.md:42-43` |
| No Mississippi threshold is graded until the basis is a structural column; levels only | 9/18 standing rule | `CLAUDE.md:167`; `water/DOSSIER.md:85` |
| Never grade Powell band or C6 leg 3 off a published 24-Month Study table | published runs hold 3,510 by construction | `CLAUDE.md:170` |
| Powell is not a C6 flip instrument; Powell leads, Mead binds | one coupled system, count once | `THESIS.md:115` |
| SLOTS ≠ TRANSITS; label the quantity on every Panama figure | they collide at 32 | `CLAUDE.md:166`; `STATUS.md:8` |
| Layer contract is one-way; KB stays central and unsplit; `KB-AEO-NN` and `AEO-NN` IDs only in `workbook/` | cross-domain rows; ID scheme | `CLAUDE.md:292`, `:306`, `:354` |
| `LEDGER_GLOB` line `*/workbook/*.tsv`; a new domain folder needs its glob | else staleness checks skip it | `CLAUDE.md:307`; `workbook/LEDGER_GLOB:11` |
| Shared-input rule: an observation lives in the folder that owns the instrument | 8/13 drought misfiling | `CLAUDE.md:311`, `:315-321` |
| Worker hard limits: no writes outside folder, no scoring, firing, resolving or routing | a worker error costs a rejected proposal, never a ledger | `CLAUDE.md:331-332` |
| `regime/` and `water/` are roots, no matrix row; `hurricane/` and `wildfire/` peril legs, no own score | double-count guard (Independence column) | `CLAUDE.md:347`, `:350` |
| `seismic/` quiet is correct; audit triggers and sources, never entry count; exempt in the log guard | event-triggered watch | `CLAUDE.md:352`; `scripts/domain_log_check.py:41` |
| C3 summer cooling has no registered band; re-spec owed before 2027-05-01 | old symmetric row was unreachable | `CLAUDE.md:162` |
| NEXUS brief fold is the session's last write-back | stale-brief mechanism | `CLAUDE.md:82` |

**Old-profile items dead at cutoff:** composite "17/30" (now 14/30, `STATUS.md:22`); "AEO-04/05/06/11 HIT; remaining nine OPEN" (now 7 HIT, 1 MISS, 11 OPEN); "five workspaces" (six, with `crops/`); charter "48,034 B" (48,622 B); O4 split Rosario row (all 1,335 data rows of `water/workbook/SERIES.tsv` have 7 fields); O6 S-2 AND versus OR (`seismic/README.md:48` reads "or"); O6 Mississippi rule absent from active navigation (now `CLAUDE.md:167` and `water/DOSSIER.md:83`); O2 CARL versus MARCO routing residue (`CLAUDE.md:118`, `:237`); TRADE's WATT dependency (closed, `TRADE.md:48`). **Still true:** three-layer design, no insurance folder, Powell/Mead coupling, peril is not loss, TERRY's RNR NO-BUILD receipt (`AGENTS/TERRY/research/2026-10-11_WQ409-source-and-intake-receipt.md:21`).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (row `AEOLUS`). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` § BOOT SEQUENCE `:24-62`, § CLOSEOUT `:63-86`, § FILES `:270-354` |
| L1 current judgment | `STATUS.md:4` Status line; BOTTOM LINE `:108-110` |
| L2 structured record | `workbook/KB.tsv` tail; domain `*/workbook/LOG.tsv`; `board_log.tsv`; `registry/corrections_receipts.tsv` |
| L3 convergence | `STATUS.md:11-22` |
| L3 exit rules | `STATUS.md:61-78`; `THESIS.md` flip lines |
| L3 predictions | `workbook/PREDICTIONS.tsv` Status / Date_Resolved / Outcome; `STATUS.md:82` |
| L3 dated falsification | `STATUS.md:61` re-derivation stamp; per-row windows `:68-69` |
| L4 trade surface | `TRADE.md:14-26`; TERRY receipt above |
| L4 signals consumed | `NEXUS_BRIEF.md`; peers' `inbox/processed/*from-AEOLUS*` (CARL 14 at cutoff) |
| L5 clean closeouts | stamp-fix commits (`c8cf668168` 12/02); TRADE versus STATUS agreement (D2); inbox state |
| L5 mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

- **Not read:** `LESSONS.md`, KB, VX, FLOW bodies; domain `AGENT.md`, `SOURCES.md`, `RUN_REPORT*.md`; `PANAMA_SERIES.md`; the WALTER card; `research/`, `design/`, `archive/`, `sources/`; scripts past docstrings.
- **Not run (brief forbids):** `read_cap_check.py`, `domain_log_check.py`, `c3_winter_grade.py`; byte figures are `git cat-file -s`.
- **Not verified:** TERRY consumption after 10/11; whether `c3_winter_grade.py` (named only in `SCRATCH.md:71`) belongs in the charter FILES table or READS; whether the 12 old outbox packets reached their recipients.
- **Open for the desk:** D1, D2, D3.
