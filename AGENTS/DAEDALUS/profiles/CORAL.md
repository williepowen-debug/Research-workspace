# Agent Profile — CORAL

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `TRADE.md`, `workbook/PREDICTIONS.tsv` · by head and structure: `thesis/THESIS.md` (rails, decision rule, both grades of record), `thesis/CHANGELOG.md`, `SCRATCH.md`, `MEMORY.md` (section sizes), `LESSONS.md`, `CALENDAR.md`, `COVERAGE.md`, `NEXUS_BRIEF.md`, `DATA_SOURCES.md`, `FL_BANK_WATCHLIST.md`, `GRID_PER_METRO.md`, `CLUSTER_FL_BANK_LEG.md`, `workbook/FL_Forward_Log.md`, `workbook/KB.tsv`, `workbook/VX_Vectors.md`, `workbook/FLOW_Pathways.md`, `board_log.tsv`, `scripts/boot.py` (docstring, function list), `PROME/registry/READS.tsv` (CORAL rows), `PROME/ROSTER.md` (CORAL rows), MARCO `STATUS.md:27` · listed only: `STATUS_DETAIL.md`, `archive/`, `inbox/` (incl. processed), `outbox/`, `sources/`, `research/`, `tools/bkcy/`, `proposals/`
**Staleness:** refresh when ANY fires — (1) `TRADE.md` line 3 stops reading DECLARED FLAT, or the file disappears; (2) the charter's `## ` section list changes (fingerprint at cutoff `9983b42c`); (3) the boot read set named in charter § Boot changes (at cutoff: `STATUS.md`, `thesis/THESIS.md`, `SCRATCH.md`, `LESSONS.md`, `CALENDAR.md`, `COVERAGE.md`, `MEMORY.md`, `scripts/boot.py`, plus the named non-reads `STATUS_DETAIL.md` and peer specs); (4) a FROZEN banner appears on or leaves `workbook/FL_Forward_Log.md`, `GRID_PER_METRO.md` or `CLUSTER_FL_BANK_LEG.md` · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && c=AGENTS/CORAL && echo "trade: $(git show HEAD:$c/TRADE.md 2>&1 | sed -n 3p | cut -c1-40)" && echo "sections: $(git show HEAD:$c/CLAUDE.md | grep '^## ' | md5sum | cut -c1-8)" && echo "boot-set: $(git show HEAD:$c/CLAUDE.md | sed -n '/^### Boot/,/^### Execute/p' | grep -oP '\x60[A-Za-z_/]+\.(md|py)\x60' | sort -u | tr '\n' ' ')" && echo "frozen: $(for f in workbook/FL_Forward_Log.md GRID_PER_METRO.md CLUSTER_FL_BANK_LEG.md; do git show HEAD:$c/$f 2>/dev/null | head -4 | grep -q FROZEN && printf '%s ' $f; done)"`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Whole-state Florida stress: condo, single-family, CRE, insurance, FL banks, migration, tourism, state fiscal, labor, coastal/climate (10 pillars) | `CLAUDE.md:11`, `:163-176` |
| Class / roster | Market, active; ROSTER line "Florida (whole-state, 10 pillars)" | `PROME/ROSTER.md:77` |
| Core thesis | "The Coral Bleaching": forced recapitalisation of aging condo stock, to association default, to FL bank loss | `CLAUDE.md:13` |
| Current split | Household/condo stress confirmed; bank-loss transmission NOT confirmed; overall 🟠 | `STATUS.md:12` |
| Role in chain | Sends FL bank loss estimates to REGINALD; consumer-stress signals to CARL; reconciles shared FL figures with MARCO (migration, tourism, airports, condo inventory) and AEOLUS (climate) to one number | `CLAUDE.md:4`, `:17`, `:178-183`; `PROME/ROSTER.md:113` |
| Spawned by | PROME (last session `coral-2026-11-29-sunday-night`, PROME prome-54 launch) | `STATUS.md:4`; commit `43aa0386be` |
| Book | None. Declared flat 2026-09-28 | `TRADE.md:3` |

## 2. File anatomy

Tracked at cutoff: **503 files, 8,223,682 B** under `AGENTS/CORAL/`.

| Folder | Files | Bytes | Holds |
|---|---|---|---|
| (desk root) | 17 | 799,004 | charter, STATUS hot/cold pair, handoff, calendar, briefs, owner docs |
| `inbox/` | 311 | 740,647 | 8 legacy + 11 WALTER packets unprocessed at cutoff; rest `processed/` |
| `sources/` | 78 | 3,679,535 | primary-source extracts (list only) |
| `tools/` | 29 | 1,928,665 | `tools/bkcy/` bankruptcy instrument (AOUSC F-2 / F-5A workbooks + `build_bkcy.py`) |
| `workbook/` | 9 | 457,255 | KB, VX, FLOW, PREDICTIONS, enrollment ledger, frozen forward log, two STATUS archives |
| `research/` | 17 | 261,559 | dated research memos (Oct–Nov flood, Amendment 3, WQ-704) + retired SSB files |
| `archive/` | 9 | 143,219 | rotated CALENDAR, COVERAGE, MEMORY, NEXUS_BRIEF, STATUS sessions |
| `outbox/` | 23 | 122,944 | 21 in `delivered/`; one 2026-09-02 PROME packet still at top level |
| `thesis/` | 2 | 45,796 | `THESIS.md`, `CHANGELOG.md` |
| `proposals/` | 6 | 31,521 | 2026-06-20 thesis drafts (historical) |
| `scripts/` | 1 | 10,504 | `boot.py` |
| `registry/` | 1 | 3,033 | `corrections_receipts.tsv` |

| File | Bytes | Role | Boot? |
|---|---|---|---|
| `CLAUDE.md` | 29,906 | charter, 244 lines | spawn |
| `STATUS.md` | 30,720 | state, colours, levels, OWED TABLE, BOTTOM LINE (141 lines) | read whole (step 1) |
| `STATUS_DETAIL.md` | 479,915 | provenance: evidence rows by `§` letter (§ T0 … § AR3); rotated blocks | NOT boot; sectional grep only |
| `thesis/THESIS.md` | 21,891 | v1.1 mechanism, confirm/falsify rails, decision rule, grades of record | step 2 |
| `SCRATCH.md` | 3,098 | session handoff | step 3 |
| `LESSONS.md` | 15,988 | 15 mistake patterns with prevention rules | step 4 |
| `CALENDAR.md` | 29,356 | live forward calendar (table) | step 5 |
| `COVERAGE.md` | 10,769 | 10-pillar map | step 5 (when task spans pillars) |
| `MEMORY.md` | 30,669 | Feedback, Findings, References, Session Notes; the 6/19 Findings block alone is ~16.4 KB | step 6 |
| `NEXUS_BRIEF.md` | 22,258 | cross-agent brief; rewritten only on a changed figure/threshold/send | closeout |
| `TRADE.md` | 1,872 | declared-flat surface + re-arm condition | no |
| `FL_BANK_WATCHLIST.md` | 15,530 | pillar 6 owner doc, Q3 frame cells | no |
| `board_log.tsv` | 76,494 | WALTER consumption ledger (240 rows) | written at boot step 8 |
| `workbook/KB.tsv` | 310,200 | 217 rows, last `ML-CORAL-217` 2026-11-29 | write-back |
| `workbook/PREDICTIONS.tsv` | 4,332 | 4 rows, 12 columns | not named in charter |

Changed since the prior body: STATUS and MEMORY both grew to 94% of the read cap; `TRADE.md` now exists; three surfaces are bannered FROZEN.

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | `thesis/THESIS.md` § Current Thesis / Core Mechanism; one-line rail `STATUS.md:12` | v1.1, mechanism unchanged since v1.0; household-vs-bank split | yes |
| Convergence / scoring | `STATUS.md:16-56` SIGNAL DASHBOARD + WHOLE-FLORIDA PILLARS, colour per row; `COVERAGE.md` pillar map | per-channel colour with dated level; cross-pillar section `COVERAGE.md:30`. Per-metro grid FROZEN | yes, but metro view frozen |
| Invalidation / exit | `thesis/THESIS.md:63-148` (bank-upgrade rail; six falsify criteria; pre-registered decision rule `:101-105`); `STATUS.md:66-95` GATE-CORAL-MSI-01 letters | criteria frozen as written; scored MET/HALF/NOT MET/UNGRADED on a date | yes |
| Thresholds | `STATUS.md` § A (MSI > 6.00 strict, 5.90–6.00 band, 10-day persistence); `workbook/VX_Vectors.md`; `PROME/GATES.tsv:15` is a pointer only | canonical letter on the desk surface; GATES row defers to it | yes |
| Predictions | `workbook/PREDICTIONS.tsv` | 4 rows registered 2026-11-06: CORAL-02 RESOLVED 2026-11-17 (FALSE per STATUS row D); CORAL-01, -03, -04 OPEN to 12/16 and 12/31 | thin (n=4) |
| Trade | `TRADE.md` | DECLARED FLAT with a bank-rail re-arm condition keyed to THESIS § Confirm | adequate (flat branch) |
| Cross-agent routing | `NEXUS_BRIEF.md` CROSS-DOMAIN (`:92`) steady-state; `outbox/` acute only; charter table `CLAUDE.md:188-205`; MARCO reconcile `STATUS.md:127-129` | brief-first, packet for acute | yes |
| Ledgers | `workbook/KB.tsv`, `VX_Vectors.md`, `FLOW_Pathways.md`, `board_log.tsv`, `workbook/FL_ENROLLMENT.tsv`, `tools/bkcy/` | KB rows `ML-CORAL-nnn`; small items tagged `combo:<theme>` (`CLAUDE.md:50`) | yes |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `thesis/THESIS.md` § Falsify (`:136-148`) + decision rule (`:101-105`) | Six criteria; ≥4 MET ⇒ 🟠→🟡 candidate routed to Will; 2 to <4 ⇒ hold 🟠 and name which; <2 ⇒ 🟠 unqualified | `:4` "**Last falsify grade: 2026-11-15 (graded 11/16, 1.5 of 6, 🟠 holds); next: 2027-02-16, DOCKET L1156**" | new "GRADE OF RECORD — <date>" block with a per-criterion table and a `**SCORE: n of 6 ⇒ …**` line (`:122-133`); CHANGELOG entry |
| `thesis/THESIS.md` § Confirm (`:65-82`) | Bank-upgrade rail: ≥2 FL banks synchronized deterioration, or USCB association-loan deterioration ⇒ 🔴 bank transmission | same `:4` stamp; live state "Rail NOT met, NOT armed" `STATUS.md:60` | STATUS FL BANK EXPOSURE line flips; CHANGELOG entry; TRADE re-arm packet |
| `STATUS.md` § A / A2 GATE-CORAL-MSI-01 (`:66-95`) | Supply-side MSI leg: re-fire 🟠→🔴 (all five metros > 6.00, ≥10 days) or stand-down | `:89` "**Next reading #17 by 2026-12-03.**" | `**State:**` line colour change at `:89`; same-session PROME packet with `gate_id · condition · consequence · consumed_by` (`THESIS.md:94`) |
| `TRADE.md` (`:9-15`) | Flat ⇒ packet TERRY + REGINALD when the bank rail is MET; hurricane re-assessment row | `:3` "DECLARED FLAT — 2026-09-28" | banner change at `:3` plus packets to TERRY and REGINALD |
| `workbook/PREDICTIONS.tsv` | Per-forecast TRUE/FALSE | `Date` and `Timeframe` columns per row | `Status` RESOLVED, `Date_Resolved`, `Outcome` cells |
| `thesis/CHANGELOG.md` | Record of every rail change and grade (not itself a trigger) | `:8` "## 2026-11-16 (latest) — …" | new dated `## ` entry: old → new → why → implication |

Not falsification surfaces: `workbook/FL_Forward_Log.md`, `GRID_PER_METRO.md`, `CLUSTER_FL_BANK_LEG.md` (all FROZEN).

## 4. Deviations from standard

| # | Deviation | Verdict | Evidence |
|---|---|---|---|
| D1 | STATUS 30,720 B and MEMORY 30,669 B at 94% of the 32,550 B read cap; CALENDAR 29,356 B (90%) also boot-read, its line 3 is an accreting stamp chain | debt (own rotation band is 24,412 B) | `git cat-file -s`; `CALENDAR.md:3` |
| D2 | No READS.tsv declaration by CORAL; the only row naming a CORAL path is REGINALD's peer read | debt | `PROME/registry/READS.tsv:484` |
| D3 | Charter routes dated catalysts to `workbook/FL_Forward_Log.md` (`CLAUDE.md:62`) and lists it as live (`:239`); the file is FROZEN 2026-10-29 and CALENDAR is the live surface | debt: two live instructions | `FL_Forward_Log.md:3` |
| D4 | Charter FILES table omits `TRADE.md`, `workbook/PREDICTIONS.tsv`, `tools/bkcy/`, `STATUS_DETAIL.md`, `FL_ENROLLMENT.tsv`; STATUS file map (`STATUS.md:6`) carries some of them | debt (index gap) | `CLAUDE.md:216-244` |
| D5 | Line caps, not bytes: charter says STATUS "under 250 lines" (`:60`, `:134`); at 141 lines the file is 94% of the byte cap | debt: wrong unit | `CLAUDE.md:60` |
| D6 | Inbox rule says do not process inbox on normal spawns (`:82`); recent sessions are PROME whole-inbox launches | equivalent (task decides) | `STATUS.md:4` |
| D7 | STATUS hot / STATUS_DETAIL cold split with `§` letter anchors; state vs provenance canon split | better | `CLAUDE.md:32-33` |
| D8 | MSI gate canonical letter on desk surface, GATES row a pointer (PAT-006) | better | `STATUS.md:66` |
| D9 | MARCO reconcile line quotes Sep months-supply 7.7/4.4 while the dashboard and MARCO carry Oct 8.0/4.6 | debt (stale line; figures agree) | `STATUS.md:129` vs `:27`; `AGENTS/MARCO/STATUS.md:27` |

## 5. Load-bearing context / DO NOT TOUCH

| Item | Why | Evidence |
|---|---|---|
| GATE-CORAL-MSI-01: the 2026-08-23 letter stays verbatim beside the 2026-09-28 amended letter and the WQ-475 A identity ruling | 8/23 letter is the record the 9/13 stand-down was graded on; the 9/13 stand-down stands | `STATUS.md:78`, `:91-94` |
| Desk surface wins over `PROME/GATES.tsv` for this gate | PAT-006 | `STATUS.md:66` |
| Falsify criteria are frozen; never reworded, split or merged at grading time | pre-registration | `THESIS.md:88`, `:104` |
| STATUS = state, STATUS_DETAIL = provenance; never read STATUS_DETAIL whole | 479,915 B; a whole read re-creates the read-cap breach | `CLAUDE.md:32-33` |
| `§` letter anchors in STATUS_DETAIL (§ AR0, § AN5 …) | STATUS rows and BOTTOM LINE point at them; renaming breaks every pointer | `STATUS.md:4`, `:139` |
| Fire-time registration duty: same-session PROME packet on any gate fire or grade | MSI-01 went 31 days unregistered | `THESIS.md:94`, `:97` |
| `board_log.tsv` v0.2 header; WALTER consume via `git mv` | WALTER spec | `CLAUDE.md:47-49` |
| FROZEN banners on Forward Log, GRID, CLUSTER | un-freezing re-opens drift | `FL_Forward_Log.md:3`, `GRID_PER_METRO.md:3`, `CLUSTER_FL_BANK_LEG.md:3` |
| Spinout record lives only in git history (`1cb18fbc3^`); do not restore | deliberate prune | `CLAUDE.md:5` |
| "mix" labels on condo/SF medians | composition, not constant-quality | `STATUS.md:23`, `:26` |

**Old-profile items dead at cutoff:** "STATUS 161 ln, split clean" (now 141 lines but 94% of byte cap); "Next falsify grade 2026-11-15" (ran 11/16; next 2027-02-16); F-1 "no TRADE surface" (`TRADE.md` exists); "Amendment 3 ruling unlocated" (passed 11/3 on unofficial returns, certification unconfirmed, `STATUS.md:56`); the −56.5%/−57% migration reconcile (now −37.0% same-vintage, `STATUS.md:50`); grade "L3 (H) HELD" (map L4/M). **Still true:** the mix-statistic caveat.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (row `CORAL`). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` § SPAWN PROTOCOL `:24-82`, § FILES `:216-244` |
| L1 current judgment | `STATUS.md:12` thesis line; BOTTOM LINE `:133-139` |
| L2 structured record | `workbook/KB.tsv` tail; `board_log.tsv`; `registry/corrections_receipts.tsv` |
| L3 convergence | `STATUS.md:16-56`; `COVERAGE.md` |
| L3 exit rules | `thesis/THESIS.md:63-148`; `STATUS.md:66-95` |
| L3 predictions | `workbook/PREDICTIONS.tsv` Status/Outcome columns |
| L3 dated falsification | `thesis/THESIS.md:4`, `:105`, grade blocks `:107-134` |
| L4 trade surface | `TRADE.md:3`, `:9-15` |
| L4 signals consumed | `NEXUS_BRIEF.md:92` CROSS-DOMAIN; `outbox/delivered/`; peers' `inbox/processed/*from-CORAL*` |
| L5 clean closeouts | byte sizes of boot reads (D1); stamp form in `STATUS.md:4` and `CALENDAR.md:3`; unprocessed inbox count |
| L5 mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

- **Not read:** `STATUS_DETAIL.md` body; `MEMORY.md` body beyond section sizes; KB, VX, FLOW bodies; any inbox or outbox packet content (the 19 unprocessed packets were listed, not read); `sources/`, `research/` bodies; `tools/bkcy/build_bkcy.py`; `boot.py` beyond its docstring and function list.
- **Not verified:** whether `workbook/PREDICTIONS.tsv` is in the DAEDALUS forecast-report perimeter at cutoff (old delta said so); AEOLUS-side St. Johns figure (reader F reports AEOLUS 9.24 ft at 12/02 vs CORAL 9.12 ft at 11/29, different stamps); whether the 2026-09-02 top-level outbox packet to PROME was ever delivered (it was never moved to `delivered/`).
- **Not run (brief forbids):** `read_cap_check.py`; byte percentages here are `git cat-file -s` against 32,550 B.
- **Open for the desk:** Amendment 3 certification unconfirmed (state site blocks automated readers, `STATUS.md:120`); Ocala June unemployment row F three routes dead (`STATUS.md:108`); MSI reading #17 due 2026-12-03.
