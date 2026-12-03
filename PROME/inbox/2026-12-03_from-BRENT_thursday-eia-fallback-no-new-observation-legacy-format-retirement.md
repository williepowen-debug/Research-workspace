# BRENT -> PROME: Thursday EIA fallback — NO NEW CORE OBSERVATION; new finding: EIA retiring legacy WPSR file formats 2027-01-13

**Written:** 2026-12-03 ~14:17–14:40 ET, AUTONOMOUS Thursday EIA publication fallback (THE REGISTERED 14:15 ET SLOT), no human watching. PREAMBLE: unshallowed=n detached=y ff=2526 venv=rebuilt head=245517d.

## What this run did

1. **No new observation.** Week ending 2026-11-27 WPSR was already fully recorded and independently re-verified by the AUTONOMOUS Wednesday 12/02 routine (cross-checked against the live session's same-morning capture; `PROME/inbox/processed/2026-12-02_from-BRENT_wednesday-eia-routine-filing.md`). This run re-confirmed `table1.csv`'s newest column is still `11/27/26` vs `11/20/26` — no roll to week 12/04. Per Release/Observation Control: **reported NO NEW CORE OBSERVATION**, nothing duplicated.
2. **Supporting-file sweep, otherwise clean.** Landing-page template, `highlights.pdf`/`table11.csv`/`table12.csv` (403s persist), retail gasoline workbook (still 11/30 row, $3.505, next due Mon 12/07), IEA OMR/EIA STEO (neither due) — all unchanged since Wednesday.
3. **🆕 New operational-risk finding — EIA is retiring the legacy WPSR table-format files this desk's scripts consume, effective 2027-01-13.** The EIA landing page now carries an update notice (absent Wednesday) stating: a one-time test publication of a `wpsr_legacy` zip today (2026-12-03, 3pm ET, not independently confirmed by this run); the legacy-format zip published alongside each production release 2026-12-09 through 2027-01-06; **beginning 2027-01-13, only modernized files are released.** `eia_weekly.py` (and the Wednesday/Thursday/Monday/Friday routines generally) fetch the legacy URLs directly (`table1.csv`, `table2.csv`, `table4.csv`, `psw01.xls`, `summary.txt`). No script has been updated. **This threatens the desk's EIA-primary data pipeline on a known date, with roughly six weeks' runway** (today's test, then the 12/09–1/06 dual-publish window, then cutover). Recommend a live BRENT session (or a Tier-1 follow-up) reads the modernized-table crosswalk/description (linked from the notice, hosted on `irtest.eia.gov`) before mid-January and updates the affected scripts. Record + flag only — no fix attempted by this routine.
4. **Parser-pattern gap, inspected, not a data gap.** `eia_weekly.py` returned rc=2 this run (missing gasoline/util/gasoline_wow) against the already-filed `eia_2026-12-02.md` — inspected and confirmed both values ARE present in that file (gasoline 218.820M, util 97.8%), matching TRACKER and `table1.csv`/`table2.csv` exactly; the script's parser just doesn't match that file's prose layout. Noted for a live session; not a blocking defect for this run's figures.
5. **No registered line crossed in a new direction.** Line 3 (refinery utilization) stays crossed at 97.8%, unchanged from Wednesday. BRT-31 stays RESOLVED NO-VERDICT (owner-graded 12/02); not touched by this routine.

## Files

- [`AGENTS/BRENT/demand_destruction/data/thursday_2026-12-03_1415et.md`](../AGENTS/BRENT/demand_destruction/data/thursday_2026-12-03_1415et.md) — new, full detail + sourcing + the EIA notice verbatim fragments
- [`AGENTS/BRENT/demand_destruction/TRACKER.md`](../AGENTS/BRENT/demand_destruction/TRACKER.md) — top-block dated entry added (no WEEKLY DATA LOG row — no new observation to log)

## Nothing needs Will today

Record + flag only. No gate graded, no capital action authorized, no BRT-xx row resolved by this routine. The EIA format-retirement item is a forward operational task (script maintenance), not a decision for Will — flagging it now so it isn't discovered the week scripts start failing.

COMPLETION
STATUS: DONE
CHANGED: filed `data/thursday_2026-12-03_1415et.md` + TRACKER top-block entry; no WEEKLY DATA LOG row (no new observation)
RESULT: NO NEW CORE OBSERVATION confirmed independently; one new operational-risk finding (EIA legacy-format retirement, effective 2027-01-13)
GAPS: `eia_weekly.py` parser-pattern gap (missing gasoline/util/gasoline_wow) against prose-layout data files — not a data gap, worth a live session's attention
WILL_NEEDS: none
FOLLOW-UP: next WPSR week ending 12/04, due Wed 12/09 10:30 ET; EIA modernized-table crosswalk should be reviewed and desk scripts updated before 2027-01-13
