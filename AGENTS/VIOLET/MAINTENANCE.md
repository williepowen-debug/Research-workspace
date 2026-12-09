# VIOLET Maintenance Log

Reverse-chronological log of **structural** changes to VIOLET's docs, folders, scripts, and SPAWN/write-back protocol. Each entry: **Trigger / What changed / Files touched / Boot-impact / Lessons**. Answers *"why is VIOLET organized this way?"*

**Distinct from:**
- `thesis/CHANGELOG.md` — **analytical** changes (thesis version bumps, POV pivots, conviction shifts, prediction resolutions).
- `SCRATCH.md` — **ephemeral** per-session handoff (overwritten every write-back; structural changes noted there do NOT persist — they persist HERE).

Log material structural changes only — not routine content edits. Template adopted from OTTO (2026-06-10), incl. the cap: **archive to `archive/` if this grows past ~300 lines** (SAM cautionary tale: 636).


## December 1, 2026 — refused sources disabled (PROME binding packets 11/29, 11/30); vix_options NaN crash

**Trigger:** PROME packets `inbox/processed/2026-11-29_from-PROME_stop-cboe-delayed-quote-requests.md` and `2026-11-30_from-PROME_browser-name-on-a-refused-source.md` (root CLAUDE.md § Blocked sites). Found at boot, before `boot.py` ran.
**What changed:**
- **`thresholds.py`:** `CBOE_DELAYED_QUOTES_DISABLED = True`; `cboe_quote()` returns None without a request, so every column takes its labelled yfinance fallback. Graded closes still come from Cboe History via `backfill.py`.
- **`implied_corr.py`:** `cboe_quote()` returns None without a request (yfinance COR1M/COR30D fallback; History grades).
- **`move.py`:** `fetch_primary()` raises before any request to investing.com (which refused the honest name 11/20 and 11/23; the function sent a browser name). The labelled yfinance fallback prints and writes no ledger row.
- **`boot.py`:** MOVE stage relabelled; `--strict` dropped (the outage is known and printed, so it would fail every boot).
- **`vix_options.py`:** `_n()` formats a blank OI cell as "blank" in the skip message; before, `int(NaN)` crashed the script on the first day-over-day compare after a blank-OI row (a consequence of the 11/25 change).
- **`workbook/MOVE.tsv`:** source cell on rows 11/20 to 11/27 states they were fetched with a browser name after the refusal.
**Files touched:** `scripts/thresholds.py`, `scripts/implied_corr.py`, `scripts/move.py`, `scripts/boot.py`, `scripts/vix_options.py`, `scripts/tests/test_stale_column_witness.py` (disabled-flag check added; parser still tested offline), `workbook/MOVE.tsv`.
**Boot-impact:** no request reaches either refused host (checked with a socket guard). MOVE reads UNCORROBORATED until Will's 12/07 source list (D:L1237). Re-enabling either source needs that list, never a client-name change.
**Lessons:** my 11/23 WQ-735 pass switched eight scripts to the honest name and left `move.py` on a browser name; a "not switched" note in STATUS carried the breach for eight days.
**Closeout 18:42 ET:** this file reached 301 lines (thresholds.py cap warning); the 2026-09-11 14:5x entry moved verbatim to `archive/MAINTENANCE_ARCHIVE.md` (278 lines after).

## November 25, 2026 — housekeeping (Will 20:13 ET): OI-zero fix, MEMORY rotation, KB review, two files retired

**Trigger:** Will's "Can we do housekeeping now". The four items came from tonight's checks: the read cap had MEMORY.md at 79% of budget, `validate_workbook.py` showed 9 ACTIVE rows past Stale_By, and the 20:02 ET VIX_OPTIONS overwrite left an open defect.
**What changed:**
- **`vix_options.py`:** when `is_oi_artifact()` fires, the OI leg (OI, the OI ratio, the top call strikes) is written blank, so the null-preserving upsert keeps a good stored OI. A live after-hours run kept every 11/25 OI figure; the suite has 52 checks, all green.
- **MEMORY.md:** six DATA SOURCES bullets and the September 14 sweep section were moved verbatim to `archive/MEMORY_DATA_CAVEATS_COLD.md` § 2026-11-25 rotation, each leaving a one-line pointer with its operative rule. The file went from 25,741 B to 22,449 B, 69% of budget.
- **KB.tsv:** 9 overdue rows reviewed: 6 STALE and 1 CONFIRMED with a reason; KB-VIO-386 kept ACTIVE to 12/16 with a new member; KB-VIO-399 kept ACTIVE to 11/27 because the 11/26 catalyst row cites it (the closeout guard caught my first pass marking it STALE). The file's existing mix of CRLF and LF endings was kept line by line.
- **Retired to `archive/`:** `2026-09-06_wq188_2nd_pass_receipt.md` (no references) and `2026-07-21_vio116-reopen-adjudication.md` (cited only by a delivered packet); both events are closed. The other 34 research items over 60 days old are still cited by the thesis, scripts, KB or MEMORY, so they stay.
**Files touched:** `scripts/vix_options.py`, `MEMORY.md`, `archive/MEMORY_DATA_CAVEATS_COLD.md`, `workbook/KB.tsv`, `workbook/VIX_OPTIONS.tsv` (stamp only), the two moved files.
**Boot-impact:** MEMORY.md reads about 3.3 KB smaller.
**Lessons:** the after-hours OI caveat sat in MEMORY for months while the upsert built to protect good values did not treat 0 as missing; a documented artifact needs its guard at the write.

## November 25, 2026 — PREDICTIONS.tsv: Date_Made column, Confidence filled

**Trigger:** PROME on D:L1280 (its scorer skipped VIO-PRED-08, -09 and -10 and read the resolve date as the made date).
**What changed:** `Confidence` filled from each letter's own stated figure; rows whose letter states none read `UNSCORED`; new last column `Date_Made`. No forecast changed.
**Files touched:** `workbook/PREDICTIONS.tsv`.
**Boot-impact:** none. New rows carry both columns.
**Lessons:** a figure kept only in a summary cell is invisible to a machine reader.

## November 25, 2026 — writeback_order_check.py: the brief's pin is resolved without a 30-commit window

**Trigger:** WQ-712 RULED A; NEXUS's answer (PROME/inbox/processed/2026-11-25_from-NEXUS_L554-L850-L1189-weekly-rollup7-wq712.md) named this script (lines 223 to 229) as the one VIOLET check that breaks under WQ-719 A: an unchanged brief keeps its older pin, and once STATUS had 30 newer commits the pin fell out of the search and the check called it PIN-UNRESOLVED (rc 1). PROME's disposition (D:L1189, class C11): re-key it at this session.
**What changed:** new `names_status_revision()`: the cited hash must resolve to exactly one commit, on HEAD's history, whose diff touched `STATUS.md`. No count window. The rule is unchanged: a pin that names no STATUS revision still fails closed (WQ-721 A). Acceptance written before the edit and run 09:20 ET: A1 the 40th and the oldest STATUS commit pass; A5 the current pin passes; A2 two non-STATUS commits fail; A3 an unknown and an ambiguous hash fail; A4 a STATUS-touching commit off HEAD (made in a scratch clone) fails, its on-HEAD control passes. 9 of 9. Live run rc 0.
**Files touched:** `scripts/writeback_order_check.py`. **Boot-impact:** none; closeout no longer goes red merely because the brief went unchanged for a month. No authority, route or threshold moved.
**Lessons:** a search window chosen for speed became a time limit nobody had ruled; when a rule changes how long something may stay unchanged, look for windows as well as thresholds. Not independently read (author-tested only).

## November 23, 2026 — WQ-735: eight scripts send the honest client name `research-bot/1.0`

**Trigger:** PROME packet `inbox/2026-11-23_from-PROME_WQ-735-honest-client-name.md` (Will 13:57 ET, WQ-735 approved with a condition; record `PROME/proposals/2026-11-23_wq735-RULED.md`).
**What changed:** the browser ("Mozilla") client string is replaced by `research-bot/1.0` in `cftc_cot.py` (2), `vx_daily_gapcheck.py`, `implied_corr.py`, `thresholds.py` (History pass), `vx_history.py`, `feb2018_m1m2.py`, `backfill.py` (2) and `skew_integrity.py`. Each parsed once under it 16:11 to 16:12 ET (CFTC, Cboe History CSVs, VX contract history, VX settlement CSV, CFE archive: all 200). `move.py` is NOT switched (investing.com refused PROME's test; Will rules 12/07). No threshold, leg or parser changed.
**Refusal seen:** `cdn.cboe.com/api/global/delayed_quotes/quotes/*.json` returns 403 to `research-bot/1.0` (16:12 ET). `implied_corr.py`'s Cboe quote leg falls back to yfinance (TICK, no `prev_day_close`); `thresholds.py`'s `cboe_quote` (default urllib client, not switched) is the same endpoint. Not switched back, not worked around (packet rule 2); named to PROME. The dated History CSVs, which grade everything, still answer.
**Files touched:** the eight scripts above. **Boot-impact:** none expected; a later refusal is reported, not reverted.
**Lessons:** one test request does not exercise every endpoint a script calls: the same host served the History file and refused the quote file.

## November 11, 2026 — jpy_vol.py off-hours stamp starts at 09:30, not 09:00

**Trigger:** the 11/11 09:26 ET boot (PROME prome-2b catch-up) printed "🔴 RV THROUGH IV" on an FXY near-ATM call IV of 2.4% (IV/RV 0.35), read from the pre-open chain. The off-hours test was `9 <= hour < 16`, so 09:00 to 09:29 counted as regular hours and the stale-quote note was not stamped.
**What changed:** the test is now `(9, 30) <= (hour, minute) < (16, 0)`. No threshold, leg or state logic changed. The 11/11 JPY_VOL row is replaced by an intraday run (`upsert` supersedes by default).
**Files touched:** `scripts/jpy_vol.py`.
**Boot-impact:** a boot before 09:30 ET now stamps the IV leg STALE, as it already did before 09:00.
**Lessons:** an hour-granular clock test is wrong for a market that opens on the half hour.

## November 10, 2026 — D:L342: thresholds.py refuses an orphan-VIX row; cap trim

**Trigger:** PROME prome-07, D:L342 (Cboe publishes a VIX bar on NYSE closures; Thanksgiving 11/26). `append_daily_log()` skipped Sat/Sun only, so a boot on a weekday closure could write a phantom VX_DAILY row that every count read from this ledger would include.
**What changed:** the new status `skip-orphan-vix` (VIX present, VIX9D/VIX3M/VIX6M/VVIX all empty) is not written. This is the same discriminator backfill.py uses. Acceptance was written first and passed: Labor Day 9/07 (VIX 15.30) refused with the ledger byte-identical; 9/08 still appends; SPY has no 9/07 bar; 8 suites, 52 checks green. MAINTENANCE trimmed: the 2026-09-06 (PM) entry moved verbatim to `archive/MAINTENANCE_ARCHIVE.md`.
**Files touched:** `scripts/thresholds.py`, `research/2026-11-10_L342/` (ACCEPTANCE.md, REPORT.md), `MAINTENANCE.md`, `archive/MAINTENANCE_ARCHIVE.md`.
**Boot-impact:** a pre-open or holiday boot prints `skip (skip-orphan-vix)` and writes no row; the next in-session boot or backfill.py writes the real session.
**Lessons:** a refusal that backfill can repair beats a write that nothing removes.

## November 6, 2026 — combination watch charter line (WQ-622 A)
**Trigger:** root USER.md and `PROME/COMBINATION_WATCH.md`, Will 2026-11-05.
**What changed:** one sentence added to step 5a of `CLAUDE.md`. Class C4, moves no authority, route or threshold; PROME verifies. Four themes live as KB rows, KB-VIO-383 to 386.
**Files touched:** `CLAUDE.md`, `workbook/KB.tsv`.
**Boot-impact:** none.
**Lessons:** `PREDICTIONS.tsv` is a navigation index; letters live in a frozen research file, and the index row points to it.

## November 5, 2026 — charter conflicts fixed; MOVE pause/resume retired

**Trigger:** Will, about 16:41 ET, verbatim "yes to all", on three charter fixes, the MOVE line and the credit-flat number.
**What changed:** CLAUDE.md MAIL paragraph, which forbade the inbox work step 5a requires and cited HERMES, replaced with a pointer to 5a. Step 5a moved ahead of 5b, no renumbering. "Position sizing → FORGE" changed to TERRY, matching root. Outbound credit-flat row carries its number. SIGNAL_INTAKE row moved to a RETIRED section. CANARY_MAP row and the `move.py` comment no longer call the levels live.
**Files touched:** `CLAUDE.md` · `SIGNAL_INTAKE.md` · `CANARY_MAP.md` · `scripts/move.py` (comment only).
**Boot-impact:** order only. `move.py` output unchanged; its printed levels are reference levels.
**Lessons:** a rule outlives its parent when nothing grades the parent; retire the child in the same ruling.

## November 5, 2026 — MAINTENANCE cap trim and catch-up repair scripts

**Trigger:** boot cap breach at 303 lines; PROME catch-up packet 7dac94dc1 (Will 09:42 ET).
**What changed:** archived the 2026-09-06 CBOE-authority entry to `archive/MAINTENANCE_ARCHIVE.md`. Added one-off `research/2026-11-05_catchup/ledger_repair.py` and `ovx_asof_check.py`; no boot script, threshold or schema changed.
**Files touched:** `MAINTENANCE.md`, `archive/MAINTENANCE_ARCHIVE.md`, `research/2026-11-05_catchup/`.
**Boot-impact:** none.
**Lessons:** the OVX past-date rebuild must use the tool's own history window, because the Cboe-only window starts in 2009 and moves the WATCH line from 2.95 to 3.01 (KB-VIO-370).

## October 21, 2026 — L667 tooling rider: forward-calendar coverage check

**Trigger:** DOCKET L667 ride-along (PROME packet 2026-10-10: Will 10/10 13:45 ET, a warning only this desk can see is not enough; output must be a PROME/inbox packet). PROME catch-up spawn prome-56.
**What changed:** new `scripts/forward_calendar_check.py` — at least one HIGH/MEDIUM row in (today, today+14] of CATALYSTS.tsv, else rc 1 plus an idempotent `PROME/inbox/{date}_from-VIOLET_EMPTY-FORWARD-calendar.md`; unreadable calendar or unparseable date is rc 2 UNKNOWN. Wired as a boot stage (warns) and closeout_guard BLOCKING contract 11. CLAUDE.md step 10 gains the 14-day closeout clause (C4 own-charter edit). New suite `scripts/tests/test_forward_calendar_check.py` (4 cases). The cheap-tail past-row guard of 10/14 is unchanged and re-verified.
**Files touched:** scripts/forward_calendar_check.py; scripts/tests/test_forward_calendar_check.py; scripts/boot.py; scripts/closeout_guard.py; CLAUDE.md; workbook/CATALYSTS.tsv and CALENDAR.md (four forward rows).
**Boot-impact:** one extra offline stage (<0.1 s); a red stage writes one file into PROME/inbox, which the closeout must commit (carve-out 1).
**Lessons:** PROME's gate is an any-row check that one LOW row silences; the desk-side check counts only HIGH/MEDIUM. Run against the pre-session calendar as-of 10/28 it already read EMPTY-FORWARD — the same gap was one week from recurring.

---

## October19,2026 — WQ410 first-tell retirement

**Trigger:** Will's committed October15 WQ410 APPROVE, read October19.
**What changed:** removed COR1M>=8.43×2 from SIGNAL_INTAKE's active table; retained a retirement pointer and original history. Context series continues. No successor, tool or numerical replacement.
**Files touched:** SIGNAL_INTAKE.md; KB/STATUS/thesis and dated follow-through evidence. Ordinary market-data refreshes are not structural changes.
**Boot-impact:** no new stage; WALTER subscription no longer treats this retired line as an alert.
**Lessons:** an approved retirement needs an owner encode; a pending-approval phrase must expire on receipt of the ruling.

---

## October14,2026 — accuracy sweep and daily-basis source repair

**Trigger:** Will asked whether VIOLET files were current and accurate and requested a sweep.
**What changed:** exact-date publisher daily closes now certify SETTLE in thresholds.py; wall-clock time alone never does. All six daily values replace delayed values before ratios. Otherwise the row remains TICK, with quote last_trade_time retained per column in JSON; independently dated futures unchanged. Added9offline regressions through existing suite discovery. Thesis advisory parses patch versions and explicitly excludes same-day/older semantic review from its assurance. Navigation/state-register/source-description repairs remove September-live claims and false unresolved counts;49KB lifecycle reviews are dated without new numerical rules. The same-day memo-bound defect is also repaired: current STATUSphase anchors all delivery/addendum comparisons, original A/C birth is tracked through recipient Rmoves, and missing Git evidence fails closed;8isolated Git cases pass.
**Files touched:** scripts/thresholds.py, scripts/thesis_bump_check.py, scripts/tests/test_official_daily_basis.py, scripts/surface_agreement.py, scripts/tests/test_surface_agreement_bound.py and test_surface_agreement_sessions.py; README/workbook README/SIGNAL_INTAKE; owned evidence and write-back surfaces. Analytical grade correction lives in thesis/CHANGELOG.md.
**Boot-impact:** after16:15ET, up to6parallel daily-history requests, bounded12stimeout each. Earlier boots unchanged. No new boot stage or monitor; offline suite discovered by existing runner. Current live control remains TICK with a missing official October14SKEWbar, even though futures have an October14settlement.
**Lessons:** a green schema/staleness check is not semantic validation; a publication clock is not publication evidence; a counterfactual arithmetic success is not automatically the stronger registered forecast's success.

---

## 2026-10-14 — approved L667 alert repairs and post-CPI source archive

**Trigger:** L667 October14 ride-along authorizes the forward-catalyst emptiness warning and explicit past-row regrade; the post-CPI boot printed an OPEN vehicle menu from October13 data against an already-fired CPI row.
**What changed:** cheap_tail.py accepts paired --as-of / --catalysts-file for an exact-date CBOE-only historical evaluation; excludes later data from percentiles; refuses missing date/provisional/future regrades; preserves DISPOSITION notes. Default stale-date reads cannot insert or supersede rows or print a construction menu. Missing HIGH/MEDIUM forward calendar coverage prints a warning. Generic daily-log guard, four numerical lines and routing unchanged.
**Files touched:** scripts/cheap_tail.py; scripts/tests/test_cheap_tail_regrade.py; research/2026-10-14_post-CPI/; ordinary state/ledger write-back.
**Boot-impact:** same network pulls; one date/path check and warning. New regression suite discovered by existing closeout runner. Seven focused tests pass; full guard result in closeout receipt.
**Lessons:** a stale observation can issue a current-sounding menu even when its ledger write is refused. Display and write safeguards both need the observation date. Historical regrade uses an explicit calendar snapshot and never erases Will's disposition.

## 2026-10-10 — `convexity_read.py` rounds before comparing (L546); false COR1M-history caveat replaced in MEMORY and `implied_corr.py`; charter step 5c takes the WQ-399 receipt form

**Trigger:** Dark-window catch-up (violet-1010, Will's "Okay lets do A and C", item C) and its write-back tail (violet-1010b). DAEDALUS L546 packet (10/8, float-tie class, LATENT); the CBOE history CSV for COR1M found 10/10 (KB-VIO-321); WQ-399 (Will 10/8) changed the receipt writer's required fields.

**What changed:**
1. **`scripts/convexity_read.py` `pct_rank()`** returns `round(x, 6)` of the ×100 product before `verdict()` compares it to the 25 / 75 edges (commit `5470f1445`). Check run 10/10 (violet-1010b, ad hoc, not frozen): exact-edge 25.0 → CHEAP, 75.0 → RICH; the float case 29/100 reads 28.999999999999996 raw and 29.0 rounded. **No frozen test was added** — DAEDALUS's DONE WHEN ("one exact-on-edge case lands on the letter's side") is met by that run, not by a suite.
2. **`MEMORY.md` data caveat REPLACED** (not annotated): CBOE publishes full COR1M/COR3M/COR30D history from 2006 (and DSPX/VIXEQ from 2014) at `daily_prices/{SYMBOL}_History.csv`; grade from it. The same false paragraph in **`scripts/implied_corr.py`'s docstring** was replaced (comment only; behaviour unchanged).
3. **`CLAUDE.md` step 5c** now shows the WQ-399 field-bearing receipt forms (APPLIED `--artifact` + `--validation-ref` · NO-OP `--scope` · DEFERRED `--review` · CONTESTED). C4 own-charter edit: no authority, route or threshold moved; mirrors FALCON/BOND.
4. **`TRADE.md` coiled-spring status line** → pointer-only (it restated a STATUS date that went stale).

**Files touched:** `scripts/convexity_read.py` · `scripts/implied_corr.py` · `MEMORY.md` · `CLAUDE.md` · `TRADE.md` · `MAINTENANCE.md`.

**Boot-impact:** none in count or order. `convexity_read.py` is not a boot stage. Receipts written in the old field-less form were already refused by the writer (rc 2), so 5c only stops teaching a refused command.

**Lessons:**
- 🔑 **A source caveat written as settled fact stops anyone looking — third instance here** (VX settlement axis, KB-VIO-158; COR1M prev_day_close depth, KB-VIO-202; COR1M full history, KB-VIO-321). It produced two wrong first-fire dates (KB-VIO-201 "not fired", KB-VIO-314 "9/02"); the real first fire was 8/18. Before writing "cannot be reconstructed", ask the publisher for the same file it serves for VIX.
- ⚠️ **One false claim lived in two places** (MEMORY and a script docstring). Fixing only the file named in the ask would have left the second live.

## 2026-09-28 (post-close) — Charter line 194 goes pointer-form; KB staleness sweep (71 STALE); stale-intel sweep of live docs

**Trigger:** Dark-day catch-up session (Will: "catch up on any missed data"), then Will's in-session asks: WQ-333 ("Approve WQ-333 pointer form", confirmed in this session), "do a sweep for any dated/stale/broken intel", "yes mark the stale KB rows and fix the CLAUDE.md table".

**What changed:**
1. **`CLAUDE.md:194` no longer restates an artifact refresh date** — it points at the memory twins (`reference_violet_vol_cheatsheet` / `reference_violet_operating_picture`), which carry date, version and next trigger. The restated date went stale twice (9/14 edited-unpublished; 9/28 WQ-259 republish).
2. **`CLAUDE.md` FILES table:** MEMORY.md row no longer claims the session-note trajectory (moved 9/2 to `archive/MEMORY_SESSION_NOTES_COLD.md`).
3. **`workbook/KB.tsv` status sweep:** 112 ACTIVE rows past Stale_By → **71 STALE** (dated readings / episode states / event reads, closing-disposition note per the 8/4 convention), **KB-VIO-308 → CONFIRMED**, **40 kept ACTIVE** (instrument builds, registered rules, studies, defect classes, rows cited as anchors). Verified: only Status changed and Notes only appended; CRLF preserved.
4. **Live-doc sweep:** TRADE.md stale HY copy → pointer, DIET status → pointer, trade-log table rejoined; CALENDAR L411 "still owed" corrected; CANARY_MAP frozen "Today is 9/4" dated; SIGNAL_INTAKE MOVE pause/resume cell stripped of live levels its header forbids; MEMORY dead "SCRATCH 7f" pointer.
5. Both Will-facing artifacts republished to standing URLs (v7) under WQ-259.

**Files touched:** `CLAUDE.md` · `workbook/KB.tsv` · `TRADE.md` · `CALENDAR.md` · `CANARY_MAP.md` · `SIGNAL_INTAKE.md` · `MEMORY.md` · `artifacts/*.html`.

**Boot-impact:** `validate_workbook` past-Stale_By warning drops 112 → 40 (the 40 are durable rows whose Stale_By was a review reminder; not re-dated — carried to SCRATCH). No script changed.

**Lessons:** (a) a charter line that restates a date another surface owns is a second clock — point, don't copy. (b) A registered line (COR1M first-tell) fired 9/2 the same day a STATUS rewrite dropped its gate row; nothing re-surfaced it for 26 days (KB-VIO-314). Grading registered mechanical lines belongs in boot code — PROME DOCKET row keyed next-VIOLET-session.

## September 17, 2026 (post-close) — MEMORY.md hot/cold split; two research files retired; board_log repair

**Trigger.** Catch-up session (Will: *"a pass searching for stale data we need to update or owed tasks we need to do"*). Three structural items surfaced and were closed in the same session.

**What changed.**
1. **`MEMORY.md` hot/cold split — READ-CAP rotation finished, not just triggered.** `read_cap_check.py --agent VIOLET` read 🟡 **78% of the 32,550 B budget** (rotate-tier ≥75%; rule 5's STOP is <70%, and the rule explicitly warns that stopping at the 75% trigger re-breaches on the next append). New cold file **`archive/MEMORY_DATA_CAVEATS_COLD.md`** now holds the *resolved correction narratives* — how each data defect was found, what the entry used to claim, why the wrong version was wrong — for six DATA SOURCES bullets plus the crisis-analog citation rule and the SESSION NOTES pointer. **Every operative rule stayed HOT**, each with a pointer to its narrative. Result **25,089 → 22,757 B (70% STOP cleared by 28 B)**.
2. **Two research files retired** under the >60d rule (>60 days old · not boot-read · **zero inbound references** from any live analytical or protocol doc — checked by name against STATUS/SCRATCH/MEMORY/CALENDAR/CANARY_MAP/TRADE/README/MAINTENANCE/SIGNAL_INTAKE/NEXUS_BRIEF/thesis/workbook): `research/2026-06-11_march_episode_ccc_analog.md`, `research/2026-06-14_stale_data_audit.md` → `archive/`. A reference sweep over 10 candidate files found the other 8 all cited by a live doc — the analog table's 2026-08-04 citation discipline is doing its job.
3. **`board_log.tsv` repaired — my own defect, caught in-session.** A `printf` whose *format string* carried the note text broke on a literal `%` in "3.75-4.00%", writing one truncated **unterminated** row; the retry then concatenated its own row onto that fragment. Caught within the minute by a field-count audit over the whole file. Corrupt line removed (backup in scratchpad), both signals re-verified present exactly once. File now **155 rows, all 5 fields, zero duplicate signal IDs**.

**Files touched.** `MEMORY.md` · `archive/MEMORY_DATA_CAVEATS_COLD.md` (new) · `archive/2026-06-11_march_episode_ccc_analog.md`, `archive/2026-06-14_stale_data_audit.md` (moved, `git mv`) · `board_log.tsv` · `STATUS.md` · `thesis/CHANGELOG.md` · `workbook/KB.tsv` (KB-VIO-300–303) · `workbook/VX_DAILY.tsv`.

**Boot-impact.** Boot step 3 (`MEMORY.md`) is ~2.3 KB lighter and under the 70% STOP; nothing a boot needs moved. Boot step 5a lane empty. `closeout_guard.py` `^SKEW bar continuity` went 🔴 → ✅ after the VX_DAILY repair. No boot step added, removed or reordered.

**Lessons.**
- **Measure the cap in the instrument's unit.** Three trim passes came up short because `len(str)` counts *characters* and the checker counts *bytes* — this file is dense with em-dashes and emoji, so the two differ by ~200 B at this size. The gap is invisible while you are "almost there" and it is exactly the size of the last trim you think you need.
- **A format string is not a template.** Putting caller data in `printf`'s *first* argument makes every `%` in that data executable. The corruption it produced was not a bad row but an **unterminated** one, which is worse: the next append silently becomes part of it, so the damage lands on a record written later and correctly. Use `printf '%s\t%s\n' "$a" "$b"`.
- **A hot/cold split should cut narrative, never rules.** The test applied to every candidate: *would a session that has only the hot text still do the right thing?* Where the answer was yes, the story moved; where the story WAS the rule (the CFTC "usually is not a schedule" line, the SKEW "never schedule off an assumed hour" line), it stayed.

## September 14, 2026 — user-directed inbox consumption and boot lookup

**Trigger:** Will asked to resolve the Wednesday question, formally process the reviewed inbox, and reconcile docket descriptions.
**What changed:** explicit field-2 search/error handling in CLAUDE boot step; 24 byte-preserving consume moves and individual receipts; offline rule-specification examples; self-authored coordination replies; user-authorized L276 description-only correction.
**Boot-impact:** no truncating board-log membership reads; historical log stays cold and intact. Processed packets' open obligations persist in STATUS/SCRATCH and the docket.
**Lesson:** processing intake closes the intake record, not the underlying owner decision. A changed archive is not proof of coverage through a target session.

---

## September 14, 2026 — important-file and current-data sweep

**Trigger:** Will asked to bring VIOLET up to speed with current data/news and sweep its important files.
**What changed:** archived pre-sweep live documents with SHA-256 manifest; rebuilt current dashboard/calendar/handoff; created a navigation-only prediction index, workbook state register and explicit ledger coverage; corrected stale trade state, beta citation, futures roll date and source references; refreshed local artifact live bands. No script, frozen letter, threshold or charter changed.
**Files touched:** root desk surfaces, workbook ledgers/index/KB, thesis pointer/changelog, reports, separate frozen-letter erratum and local HTML.
**Boot-impact:** STATUS/README/CALENDAR now contain current owner-grounded state; README no longer claims nonexistent enforcement or an obsolete stage count. Exact-ID lookup prevents truncating board-log membership checks; CLAUDE remains unchanged.
**Lessons:** file age does not certify section currency; source-date windows must begin at the source's publication, not the day a relay arrived; recovering data is separate from fixing the writer that produced an empty row.

---

> 📄 *The **2026-08-18** and **2026-08-20** entries are archived verbatim → `archive/MAINTENANCE_ARCHIVE.md` (crc32 `dfd3e19c`), rotated 2026-09-06 PM2 on the ~300-line cap.*

> 📄 *The **2026-09-02** entry (READ-CAP hot/cold split of MEMORY.md; `^SKEW` basis ruled to CBOE; 31-item two-lane inbox drain) is archived verbatim → `archive/MAINTENANCE_ARCHIVE.md` (crc32 `d4ed7154`), rotated 2026-09-06 PM3 on the ~300-line cap.*

> 📄 *The six **2026-09-04** entries (Amendment-10 ordering check built; five queued tool defects; three review rounds; the DAEDALUS profile refresh) are archived verbatim → `archive/MAINTENANCE_ARCHIVE.md` (crc32 `610ede72`), rotated 2026-09-11 evening on the ~300-line cap.*

> 📄 *The three **2026-09-06** (PM, PM2, PM3) entries are archived verbatim → `archive/MAINTENANCE_ARCHIVE.md`, rotated 2026-11-23 on the ~300-line cap.*

> 📄 *The **2026-09-11 ~14:5x ET** entry (three closeout-guard contracts wrong; `scripts/tests/` created) is archived verbatim → `archive/MAINTENANCE_ARCHIVE.md`, rotated 2026-12-01 on the ~300-line cap.*

## 2026-09-11 (evening) — The stale-column guard's WITNESS could not see an EOD-only series; `run_tests.py` built and wired as the 9th blocking contract

**Trigger:** Taking the 9/11 settle that the 14:5x session left owed. `thresholds.py --supersede` wrote NULL for `skew` and printed *"the quote belonged to a PRIOR session"* — but the suppressed value **154.49** differed from the 9/10 close **147.02**, so the stated reason was false on its face.

**What changed:**
1. **`thresholds.py` — source and witness both re-pointed to the publisher.** New `cboe_quote()` fetches value **and** `last_trade_time` from CBOE's delayed-quotes API in ONE call; `fetch_spot()` tries it first and falls back to yfinance + `last_bar_et_date()` only when CBOE is unreachable or serves an unusable payload. Each column records `<key>_src`. The guard's stale message now names the **witnessed date** instead of asserting a fixed cause.
2. **`scripts/tests/test_stale_column_witness.py` created — 27 checks**, frozen and offline (clock, publisher and mirror are all fixtures).
3. **`scripts/run_tests.py` created** — discovers `tests/test_*.py`, aggregates, and **fails CLOSED** on a missing dir, an empty discovery, or a count below `MIN_SUITES=3`.
4. **`closeout_guard.py` — 9th BLOCKING contract added:** *Offline regression suites*.
5. **`MAINTENANCE.md` rotated** — the six 2026-09-04 entries archived (crc32 `610ede72`); 320 → 164 lines, clearing the ~300 cap `thresholds.py` had been flagging every run.

**Files touched:** `scripts/thresholds.py` · `scripts/run_tests.py` (new) · `scripts/tests/test_stale_column_witness.py` (new) · `scripts/closeout_guard.py` · `MAINTENANCE.md` + `archive/MAINTENANCE_ARCHIVE.md` · `workbook/{VX_DAILY,COT_VIX,KB}.tsv` · `STATUS.md` · `SCRATCH.md` · `NEXUS_BRIEF.md` · `AGENTS/RED/inbox/` (carve-out ①) · `PROME/inbox/` (carve-out ①).

**Boot-impact:** boot stage 1 (`thresholds.py`) now makes up to 6 CBOE HTTP calls before falling back; measured 2.2–3.1s, unchanged in practice. **Closeout is now 9 blocking contracts, and a new test suite requires no wiring** — dropping a `test_*.py` into `scripts/tests/` is enough.

**Lessons:**
- 🔑 **A witness must be able to SEE the thing it certifies.** `^SKEW` publishes EOD only, so a 5-minute intraday feed structurally cannot observe its same-day print — the guard was **guaranteed** to blank `^SKEW` on every post-close run, not occasionally. The arithmetic was right, the threshold was right, the **reference** was wrong: the same class as all three contracts fixed at 14:5x the same day. `[[finding_instrument_reports_clean_against_the_wrong_reference]]`
- 🔑 **A fixed reason string eventually prints for a case it does not fit, and the wrong reason is what the reader acts on.** The message asserted a cause ("do not publish pre-open") rather than reporting the observation. **State the witnessed fact.**
- 🔑 **Self-healing hid the defect.** `backfill.py` refills the cell from CBOE the next session, so exactly **one** blank existed across 420 rows and every completeness check passed green. **The ledger looked perfect; the closeout reading it did not have the bar** — and this is the OMISSION mode (KB-VIO-281 mode 1) arriving from my own instrument rather than the mirror. **A sustain counter that never receives a qualifying bar reads 0-of-4 forever, and nothing looks wrong.**
- ⚠️ **Validating source A's value with source B's timestamp is itself a wrong-reference pair** — fixing only the witness would have left it. Value and timestamp now come from one call.
- ⚠️ **Discovery-based wiring has a mirror-image failure**: an emptied or renamed directory makes a naive runner report success. `MIN_SUITES` is a floor that only a deliberate edit may lower — the DAEDALUS 🔴#5a defect (`return 0` for a missing script) re-appearing in a new place.
- ⚠️ **ORDERING ANOMALY, recorded not fixed:** this log is declared reverse-chronological, but the 2026-09-11 14:5x entry was appended at the BOTTOM and this entry follows it there. **The 9/06 → 9/04 block above is reverse-chron; the two 9/11 entries are not.** Left as-is rather than restructured mid-session; **flagged for a deliberate pass.**

## 2026-10-29 — cheap_tail.py route text corrected (PROME 10/23 packet, L413)

**Trigger:** PROME packet 2026-10-23: the printed route promised a TERRY step that is not part of the registered route.
**What changed:** `scripts/cheap_tail.py` docstring (:43) and the OPEN-alert printed line (:259) now read "packet PROME/inbox -> PROME registers the WQ row for Will -> disposition (TAKEN / PASSED) returns by packet; log it on the alert." No threshold, leg or logic change.
**Files touched:** `scripts/cheap_tail.py`.
**Boot-impact:** none (text only; regrade suite re-run at closeout).
**Lessons:** a printed route is an instruction its reader follows; it must name the route that is actually run.

## 2026-11-18 — WQ-678 applied to CLAUDE.md: A15 plus 9 of 12 optional trims (27,865 → 21,860 B)

**Trigger:** DAEDALUS packet 2026-11-12 (harness re-test), Will's ruling WQ-678 A (`PROME/proposals/2026-11-12_wq678-RULED.md`); applied at the D:L1182 wake as PROME's task letter asked.
**What changed:**
- **A15 (approved):** the Artifacts block now says "republish to the existing URL (needs the Claude Artifact tool; without it, edit the HTML and flag the republish as owed)"; the 7/31 embed provenance and the WQ-333 parenthetical dropped. URLs and refresh state stay in the two memory files.
- **Applied trims:** M67 ("sizing" dropped from the TRADE.md row; sizing is TERRY's) · M69 (auto-memory named as `memory/auto/` with carve-out ③; the harness auto-load claim dropped) · M70 (git step points at root session-end step 3 for non-ff, instead of a shorthand that skipped its overlap check) · M71 (11a provenance parenthetical struck) · M72 (NEXUS ordering rule kept, its 7/31-audit rationale struck) · M73 (step 7 and 8 provenance struck; 13b incident narrative shortened to the rule) · M75 (two duplicate "⚠️ Critical" lines struck) · M76 (step 0 shortened; it already said `git pull --rebase`) · M77 (dated provenance struck at steps 3, 5b, 5c, the discipline overlay, the VX.tsv retirement note and the template footer; footer now points here and to `git log -p`).
- **Declined:** M68 (routing to WALTER would change routing, not trim it; WQ-508 R0 A lets this desk send its own fires to named consumers, and there is no self-contradiction to remove) · M74 (WQ-578 retired PROME's handwritten-calendar check #21, not `forward_calendar_check.py`, which boot and the closeout guard still run) · M78 (the cited blueprint has no scoring table; citing it would lose the scale).
**Files touched:** `CLAUDE.md`.
**Boot-impact:** none; no step, check, threshold, route or authority added or removed. The struck history is in `git log -p -- AGENTS/VIOLET/CLAUDE.md` (before this commit).
**Lessons:** a trim that adds an exception is not a trim: a draft of M76 added "unless the task letter says no pull" and was reverted before commit.

## 2026-11-18 — `workbook/PREDICTIONS.tsv` gains a `Confidence` column (WQ-715)

**Trigger:** PROME packet 2026-11-17 (WQ-715, Will 20:50 ET "yes go with your recs approved"): a stated probability on every NEW call at first logging.
**What changed:** one trailing column `Confidence`, the first name `PROME/tools/forecast_report.py` reads. Existing rows left blank: no backfill and no re-marking, as the packet requires (PRED-07 to 10 carry their registered probabilities in their source files, not here).
**Files touched:** `workbook/PREDICTIONS.tsv`.
**Boot-impact:** none; the readers (`forecast_report.py`, `asmade_audit.py`, `ledger_staleness.py`, `consumer_check.py`) read by column name or path.
**Lessons:** —

## 2026-11-21 — CLAUDE.md NEXUS_BRIEF cadence set to WQ-719 A / WQ-721 A; READS declaration filed

**Trigger:** PROME prome-77 task letter, D:L1031 (Will's rulings WQ-719 A 11/18 12:10 ET and WQ-721 A 11/18 15:44 ET, NEXUS's wording), and DAEDALUS production review #10 item 8 (D:L1196: VIOLET had no READS declaration).
**What changed:**
- `CLAUDE.md` three lines: the read→write pairing line (was "write 12, mandatory every session"), step 12 (was "Mandatory every session, even no-change, minimum is refreshing the As of stamp + STATUS commit hash"; the ordering rule now applies only when the brief is rewritten) and the FILES table row (was "Every closeout (As-of+hash min; ...)"). All now carry the two WQ-719/721 sentences.
- New `registry/READS_DECLARATION.tsv`: 12 READ rows, 2 BASIS rows, 1 ATTESTATION row in `PROME/registry/READS.tsv` columns, for PROME to transcribe (PROME owns that file).
**Files touched:** `CLAUDE.md`, `registry/READS_DECLARATION.tsv`.
**Boot-impact:** none at boot. **Closeout conflict, FIXED the same session on PROME prome-77's word (18:18 ET):** `scripts/writeback_order_check.py` (BLOCKING in `closeout_guard.py`) failed when NEXUS_BRIEF lagged STATUS or pinned an older STATUS commit, which WQ-719 A now permits. One exemption added (`LAG_EXEMPT`): a lagging brief prints an EXEMPT advisory naming the judgement the script cannot see (did a brief figure change?) and no longer blocks; an older but resolvable pin is no longer red; a pin naming no STATUS revision (WQ-721 A) and every other surface still block. Test: `research/2026-11-21_late-wake/check_wq719_exemption.py` (named `test_…` until 2026-12-02), 5 of 5 pass; offline suites rc 0. Files touched adds `scripts/writeback_order_check.py`.
**Lessons:** a cadence rule lives in a charter line and in a guard; changing the line without the guard leaves the guard enforcing the old rule.

## 2026-12-02 — WQ-719 exemption check renamed off `test_`, T4/T5 re-keyed

**Trigger:** PROME packet `inbox/processed/2026-12-02_from-PROME_research-test-file-errors-at-import.md` (DOCKET L1294 item (c), WQ-717 test review): root `pytest.ini` collects `test_*.py`, and this file errored at import in PROME's 11/25 suite run.
**What changed:** `git mv` to `research/2026-11-21_late-wake/check_wq719_exemption.py` (one-time check, asserts at module level, patches `pathlib.Path.read_text` globally: not suite material). Cause found: T4 asserted the pre-11/25 red wording, and T5's stub hash never reaches the WQ-712 re-key (`1acf4452c4`), which resolves pins against real git. T4 now matches the current wording; T5 uses a real STATUS commit 40 revisions back. 5 of 5 pass run by hand; `pytest --collect-only AGENTS/VIOLET` 28 tests, this file not among them. Guard behaviour verified on real commits (10/30 pin passes; non-STATUS commit and unknown hash fail): no regression.
**Files touched:** that file, this file.
**Boot-impact:** none.
**Lessons:** the 11/25 re-key quoted "9 of 9 acceptance cases" with no committed test, and broke this check the same day unseen; a hand-run check goes stale silently when its subject changes.

## 2026-12-05 — `move.py` investing.com primary re-enabled with a stop-for-good guard (WQ-847 B)

**Trigger:** PROME packet `inbox/processed/2026-12-04_from-PROME_investing-move-usable-again.md` (Will's WQ-847 B, 12/04 20:58 ET, verified at `PROME/proposals/2026-12-04_wq847-RULED.md`; PROME's one logged try answered HTTP 200 at 21:05:05 ET 12/04).
**What changed:** `fetch_primary()` no longer raises at the top. It sends exactly the one try's headers (Chrome/131 name plus Accept), refuses to run if `workbook/MOVE_SOURCE_STOP.txt` exists, writes that file and raises `SourceStop` on HTTP 401/403/429 or on a 200 page with no data store that carries challenge words (a normal page carries background "captcha"/"challenge-platform" words, so the words count only when data is absent: fail closed), and logs every fetch in `workbook/MOVE_FETCH_LOG.tsv`. `write_ledger()` keeps a stored provenance note when a re-read returns the same value (the 11/20 to 11/27 rows). `boot.py` label updated. Tested on six fake responses (scratch harness, not committed): data page OK, challenge page STOP, 403 STOP, 503 FAIL, no-data page FAIL, stop persists; one live fetch 21:43:50 ET 12/05 OK (KB-VIO-425).
**Files touched:** `scripts/move.py`, `scripts/boot.py`, `workbook/MOVE.tsv`, `workbook/MOVE_FETCH_LOG.tsv` (new), `MEMORY.md`, `CALENDAR.md`, `CANARY_MAP.md`.
**Boot-impact:** boot's MOVE stage reads the primary again; a stop prints and falls back to yfinance labelled UNCORROBORATED (no `--strict`, so boot does not fail).
**Lessons:** a site's own background script can carry the very words a challenge detector looks for; key the stop on missing data plus the words, not on the words alone.

## 2026-12-09 — investing.com and cftc.gov stopped for good; charter line 118; cheap-tail regrade

**Trigger:** PROME packet `inbox/2026-12-09_from-PROME_owed-today-and-this-week.md` (items 3, 5; the fleet stop list `PROME/registry/SITE_STOPS.md`, compiled 12:05 ET 12/09) and Will's "yes" in VIOLET's window 15:53 ET to the line-118 fix.
**What changed:** (1) `workbook/MOVE_SOURCE_STOP.txt` written by hand: investing.com was a fleet stop from 12/08 (HOMER), and `move.py` contacted it at 12:38 and 12:41 ET 12/09 (200 with data) because the per-desk guard only knew its own refusals. MOVE is yfinance-only, UNCORROBORATED, from 12/09. (2) `scripts/cftc_cot.py`: new `STOP_FILE` check before any fetch mode (www.cftc.gov a fleet stop since a Cloudflare challenge to SAM 11/30); `workbook/CFTC_SOURCE_STOP.txt` written; default mode returns 2 and prints the stored summary; `--boot` still prints stored data while fresh. CFTC VIX positioning has no source until a replacement is named. (3) `CLAUDE.md` line 118: "every session" replaced by the WQ-719 A on-change wording. (4) `CHEAP_TAIL.tsv` 12/04, 12/07, 12/08 rows written by `cheap_tail.py --as-of` with the dated CATALYSTS snapshot of each session (the live path withholds a write when the source date differs from the run date, so daytime boots never write).
**Files touched:** `scripts/cftc_cot.py`, `workbook/MOVE_SOURCE_STOP.txt`, `workbook/CFTC_SOURCE_STOP.txt`, `workbook/MOVE.tsv`, `workbook/CHEAP_TAIL.tsv`, `CLAUDE.md`, this file.
**Boot-impact:** boot's CFTC stage fails (rc 2) from the first boot that finds the stored report stale (expected about Fri 12/11); MOVE stage prints the stop and falls back. Both are the intended state.
**Lessons:** a stop guard keyed on the desk's own refusals misses a stop another desk recorded; read the fleet list before a script's first fetch of the day, not after. The cheap-tail ledger went dark because the write guard is correct and the boot time is daytime; an evening History run, or an `--as-of` regrade, is the fill.
