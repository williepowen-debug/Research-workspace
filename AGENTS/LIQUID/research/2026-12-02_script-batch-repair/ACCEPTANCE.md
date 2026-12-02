# Acceptance conditions: script batch repair (WQ-817 item 2): sweep items 9 and 11 to 20

**Written before any edit:** 2026-12-02 14:4x ET, LIQUID (Will's own window, desktop, Claude Code / Opus 5.5).
**Authority:** WILL_QUEUE 817 Decision 1 item 2, Will 2026-12-02 14:30 ET verbatim *"give me drafted responses to each agent with our decisions.  I agree with the recs"*; ruling packet `inbox/processed/2026-12-02_from-PROME_wq817-RULED-sweep-decisions-1-and-2.md`. One acceptance file, one independent read; LIQUID proceeds through the read without returning to Will.
**Limit (from the ruling):** no gate letter, level, threshold or kill rule changes. A repair that would change one returns to Will before it is made. Every numeric line below keeps its value and its operator; only what the label SAYS about it changes.
**Sequencing:** `boot.py` stayed byte-stable until the item 1 read (diff `c35b6d054d..43edc4143d`) returned (14:37 ET, 0 blocking); `dtcc_cds_probe.py` and `cftc_tff_rates.py` may be edited first.
**Defects:** `audits/2026-12-02_file-sweep/LEDGER_C_scripts.md` C2, C3 (item 9), C4 to C7, C8, C11, C16 (items 11 to 17), C17 (18), C9 (19), C10 (20).

## Part A: the label class (items 11 to 17), defined by search, not by memory

**The class:** every `boot.py` row whose note states a typed-in historical extreme or a judgment the code does not compute. Found by grepping every marker assignment (14:4x ET): IG OAS (`:338-340`), HY−IG basis (`:347-349`), CCC−BB gap (`:326-328`), SOFR−IORB (`:457-458`), 10Y (`:545`), 30Y (`:553-555`), Reserves (`:565-567`), RRP (`:575`), APO (`:590`), BIZD (`:591`), VIX (`:592`), USD/JPY (`:595`). **Out of the class:** the HY ladder rows (`:250-290`), the CCC row (`:308-310`), the 079 row (`:514-516`), the Euro−US row and the 076 rows: they already print computed counts or distances tied to their letters.

| # | Condition |
|---|---|
| A1 | Every class row prints: the value, the observation date of that value, and the signed distance to each registered line it is graded against, in the line's unit (bp, %, $). |
| A2 | No class row prints a typed-in high, low or range. Where a row cites a 2026 extreme, the high and low and their dates are computed from the fetched series at run time; if that pull fails the row says "range unavailable", never a stale number. |
| A3 | No class row prints a judgment word the code does not compute (examples to remove: "DEEPENING", "alts-crack", "PC→public transmission", "leading-indicator inflection candidate", "junk-specific DECOMPRESSION", "complacency extreme", "duration regime re-establishing", "UNWIND test firing", "buffer re-activating?", "structural zero", "calm", "awaiting flow confirm", "re-open KB-LIQ-051"). A line's registered NAME may stay ("072 leg 2 line", "NEXUS R3 falsifier", "X1 co-trigger", "079 ARM"), with its owner where another desk owns it. |
| A4 | Every threshold value, operator and marker colour per band is unchanged, with one exception that needs evidence: BIZD (A5). Tested by a selftest table that feeds each class classifier values on both sides of every line and compares markers to the pre-repair code. |
| A5 | **BIZD $12.50:** the marker direction is changed only if BROCK (owner of the BDC wrapper read) confirms below $12.50 is the stress side; otherwise the marker stays as is and the note says "direction unregistered". The question goes to BROCK by packet. |
| A6 | **30Y:** the "≥5 closes" phrase is replaced by a count computed from the fetched trend ("N of the last M closes above 5.00"). |
| A7 | **Reserves:** the series stays WRESBAL (the registered basis, STATUS §6); the row is labelled "week average, week ending Wed <date>", not "as-of Wed". STATUS §1 is corrected to quote the same basis next to the Wednesday level. |
| A8 | **SOFR−IORB:** the >0 band and its marker stay (a threshold change would return to Will); the note adds the computed base rate ("above 0 on N of the last M sessions") and the registered funding lines instead of the KB-LIQ-051 instruction. Whether to retire the band is a proposal to Will, not part of this repair. |

## Part B: other items

| # | Item | Condition |
|---|---|---|
| B1 | 9 (`dtcc_cds_probe.py`, cancels) | Every row of every file read is loaded as one list; NEWT trades for the name are matched in the name OR the reference fields used by `crwv_cds_grade` where present; corrections (the FIX action types) replace their root trade and cancels or errors (the KILL types) remove it, matched by Original Dissemination Identifier across ALL rows (name-less cancels included), built to a fixpoint as in `crwv_cds_grade.crwv_rows`. `crwv_cds_grade.py` is NOT edited (it is a gate input; an edit opens its own episode): the logic is copied with a pointer. |
| B2 | 9 (short-dated crash) | A contract with less than 0.125 years to maturity, or already matured, prints "SHORT-DATED, not converted" (or "MATURED") instead of a spread; a conversion error on one row is caught and labelled, and the rest of the list still prints. Live: `dtcc_cds_probe.py ORACLE 2026-11-06` exits rc 0. |
| B3 | 9 (selftest) | New selftest cases: a name-less cancel kills a named trade; a correction replaces it; a cancel in a later file kills an earlier trade; T < 0.125 and a matured contract print the label, not a number. Falsification: disable the cancel step and a case fails. |
| B4 | 18 (facility total) | The facility total is read from RPONTTLD (all legs); the Treasury and MBS legs, and the agency leg, are shown as components; the same-date guard covers every leg shown. The >$50B line is unchanged. `test_alert_srf_repair.py` still passes, or a test is changed only where it asserted the two-leg sum, with the reason written. |
| B5 | 19 (CFTC year) | The history file URL is built from the year(s) the requested window spans (current year and the prior year at minimum), so the as-of 1/5/2027 row is found after mid-January 2027. Selftest or a dated dry check proves the 2027 URL is formed and the 2026 file is still read. |
| B6 | 20 (CFTC default) | `DEFAULT_CONTRACTS` and the usage example carry the full CME name for SOFR-3M; a default run prints the CME row, not FMX. |
| B7 | All | Every existing selftest still passes (`boot.py`, `dtcc_cds_probe.py`, `test_alert_srf_repair.py`, `cftc_tff_rates.py` where it has one); a live `boot.py` run shows 0 fetch errors and no class row carrying a phrase from the A3 list. |

## Part C: carried from the item 1 read (added 2026-12-02 14:38 EST, before any `boot.py` edit)

| # | Condition |
|---|---|
| C1 | `_today_ny()` fails closed: if the America/New_York date cannot be established, no machine-date fallback; the W3 leg records the fault "cannot establish today's America/New_York date (<reason>)" and the gate is UNGRADEABLE. Selftest: a forced zoneinfo failure yields the fault, not a date. |
| C2 | The yfinance frame-to-pairs step and the completed-session filter become one pure function called by `build_gate076`; a selftest feeds it a small frame with a today-dated MET-shaped bar and asserts that bar is absent from the kept pairs. Falsification: remove the filter from that function and the check fails. |

## Out of scope

Gate letters and thresholds (Will's); the item 1 W3 lines (under their own read); the facility and EFFR 99th addition (item 3, its own change after this batch); `crwv_cds_grade.py` (C22, a gate input); the relative-path crash in `gate069_legs.py` and `t3_decoupling.py` (C13) and the other LOW script items, which ride later closeouts.

## Result (written after the edits, 2026-12-02 14:44 EST)

**Diff:** `scripts/boot.py`, `scripts/dtcc_cds_probe.py`, `scripts/cftc_tff_rates.py`; plus STATUS §1 (reserves basis, A7) and one packet to BROCK (A5). Base for the read: `git diff 536fd7b98c -- AGENTS/LIQUID/scripts/`. Pre-batch copy of `boot.py` used for the A4 cross-check: `536fd7b98c:AGENTS/LIQUID/scripts/boot.py`.

| # | Result | Evidence |
|---|---|---|
| A1 | MET | selftest: distances in the line's unit (+1bp, +$164B, −0.42pp). Live 14:43 ET: all 12 class rows print value, observation date (asof column) and signed distance to every line |
| A2 | MET | `ytd_range` computes high/low from the fetched series (400-obs pull; 241 2026 obs) and names the date FIRST reached on a tie; the basis range pairs same-date legs only. Live: IG 2026 high 99 [11/25] / low 73 [1/22]; basis high 278 [11/20] / low 181 [8/28]. Pull failure prints "range unavailable" |
| A3 | MET | selftest scan over every class note at every tested value: 0 of 20 banned phrases; live: 0 class rows carry one |
| A4 | MET | selftest table: 37 values on both sides of every line, markers equal to the pre-repair bands. **Cross-checked against the pre-batch file's own code** (its price lambdas and `_gap_band`/`_basis_band` exec'd from its text): 0 mismatches. IG, 10Y, 30Y, reserves, RRP and SOFR−IORB were inline in the old code: checked by read against the diff |
| A5 | MET (as written) | BIZD marker unchanged; row says "marker DIRECTION UNREGISTERED (asked of BROCK 12/02)"; packet `AGENTS/BROCK/inbox/2026-12-02_from-LIQUID_bizd-1250-direction.md` |
| A6 | MET | 30Y prints "N of the last M closes above 5.00" computed from the trend; live "5 of the last 5" |
| A7 | MET | row asof reads "week ending Wed 2026-11-25", note names WRESBAL = WEEK AVERAGE (not WRBWFRBL); STATUS §1 quotes both, graded on WRESBAL (STATUS line 89 registers it) |
| A8 | MET | >0 band and 🟠 kept; note adds the computed base rate, live "above 0 on 20 of the last 28 date-matched sessions"; KB-LIQ-051 instruction removed. Retiring the band is not proposed here |
| B1 | MET | probe loads every row of every file as one list; corrections replace, cancels kill, by Original Dissemination Identifier to a fixpoint (logic copied from `crwv_cds_grade.crwv_rows`, that file untouched). Live Oracle 11/06: a MODI shown as such |
| B2 | MET | live `dtcc_cds_probe.py ORACLE 2026-11-06` rc 0 (was ZeroDivisionError): the 0.118y contract prints "SHORT-DATED (0.118y), not converted", the other 17 trades print |
| B3 | MET | 8 new selftest cases pass; **falsification:** with the cancel set emptied in memory, 3 fail (rc 1) |
| B4 | MET | total from RPONTTLD, T/MBS/agency legs as components, every shown leg must share the total's date; >$50B unchanged. Live "$2.60B … T $2.501B; MBS $0.102B; agency $0.001B [all 12/02]". `test_alert_srf_repair.py` 20/20 OK, unchanged (legacy six-argument path kept). **Falsification:** total ignored → B4 check fails |
| B5 | MET | `history_years` reads prior + current year (and back to `--since`); selftest proves 2027 URL and [2026, 2027] in January 2027; live "history 2025 OK; 2026 OK". `load_rows()` keeps a no-argument default for boot.py's W1 call |
| B6 | MET | default carries "SOFR-3M - CHICAGO MERCANTILE EXCHANGE"; default run prints the CME row (LevF net −2,387,281 [11/24]), no collision fault |
| B7 | MET | selftests PASS: boot.py, dtcc_cds_probe.py, cftc_tff_rates.py (new); test_alert_srf_repair 20/20; live boot rc 0, 0 fetch errors |
| C1 | MET | `_today_ny` returns (None, reason) on failure, W3 faults "cannot establish today's America/New_York date" → UNGRADEABLE; selftest with an unknown zone. **Falsification:** machine-date fallback restored → C1 fails |
| C2 | MET | `w3_from_frame` (frame→pairs→filter) is what `build_gate076` calls; selftest feeds a 3-bar frame. **Falsification:** filter disabled → C2 fails |

**Also changed (display only, same rows):** VIX no longer prints with a "$".
**Not done, declared:** IG/10Y/30Y/reserves/RRP/SOFR−IORB old-marker equality is by read, not by executing the old inline code. The BIZD direction waits on BROCK.

**State: IMPLEMENTED · TESTED (author's tests) · NOT INDEPENDENTLY VERIFIED.** One read, bounded to this batch diff (WQ-817 item 2); LIQUID proceeds through it without returning to Will.

## Independent read 1 of 1 (PROME-supplied Sonnet cold reader, returned 14:49 ET; recorded 2026-12-02 14:51 EST)

Packet `inbox/processed/2026-12-02_from-PROME_script-batch-independent-read.md`; ledger `PROME/reports/2026-12-02_liquid-script-batch-read.md`. **0 blocking, 6 advisory.** Old-vs-new: 13 rows, 12 SAME on boundary grids and against the code at 536fd7b98c (this closes my declared by-read gap on the six formerly inline classifiers), 1 DIFFERENT = the facility figure moving to RPONTTLD (authorized item 18). Three selftests and the unittest module re-run by the reader; one live `boot.py` run rc 0, 0 fetch errors. Part C (item 1 read advisories) confirmed closed by the reader's counterexamples.

| Advisory | Disposition | Evidence (author's, after the read) |
|---|---|---|
| 1 Facility total not cross-checked against its legs | **FIXED, unreviewed** | when all three legs are present and their sum differs from RPONTTLD by >$0.01B the grade is withheld (⚪ UNGRADEABLE); with a leg missing the note says "total NOT cross-checked". Selftest (50 + 10 vs 40 → ⚪); the earlier B4 fixture's legs did not add to its totals and were corrected so they do. Falsified: branch removed → check fails. Live: "legs add to the total" |
| 2 A NaN price prints green (pre-existing) | **FIXED, unreviewed** | non-finite vendor price → ⚪ UNGRADEABLE and counted as a fetch error. Selftest with every price NaN: all 7 rows ⚪, 7 errors. Falsified → check fails. FRED levels: a missing value arrives as "." and is skipped by `fred_series`; not changed |
| 3 SOFR base rate "0 of the last 0" | **FIXED, unreviewed, by read only** | cnt 0 prints "base rate unavailable" and counts an error; no selftest (the path is inline in `build_domestic`) |
| 4 CDS short-dated test measured from the effective date | **FIXED, unreviewed** | term is measured from the later of the effective and execution dates. Selftest (effective 1/1, executed 11/06, expiry 11/20 → SHORT-DATED). Falsified → check fails. Live Oracle 11/06 rc 0 |
| 5 W1 fetches two history files; either failing faults W1 | **DECLARED RESIDUE** | fails closed and loud (INSTRUMENT-FAULT, UNGRADEABLE), never quiet; the prior-year file is needed for January windows, so dropping it would trade a loud fault for a silent gap |
| 6 Failed range or base-rate pull does not raise the fetch-error count | **FIXED, unreviewed** | `_range_tail` and the base-rate path increment ERRORS. Selftest; falsified → check fails |

Also still open from the reader's not-checked list: `cftc_tff_rates.py` was run live by the author only (B5, B6 above); the BIZD direction waits on BROCK.

**State: IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED for the batch diff (536fd7b98c..fada8e60c2) · the post-read fixes for advisories 1, 2, 3, 4 and 6 are UNREVIEWED (author's tests and falsifications only) · STILL UNRESOLVED: advisory 5 (declared), BIZD direction (BROCK).** Episode closed under Will's one-read ruling; no further read requested.

