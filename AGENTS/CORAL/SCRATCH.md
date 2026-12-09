# CORAL — SCRATCH (ephemeral session handoff)

**Session:** 2026-12-08 (Tue), boot 12:2x ET, sweep 15:04 → ~15:1x ET, CATO fixes 16:1x, audit 17:3x, CALENDAR prune 19:3x, correction 19:4x, STATUS trim + brief 20:1x, **closeout 20:3x ET on Will's word "lets close out here"** (stamps from `date`). **coral-1208**, Opus 5.5 in Claude Code, launched from `AGENTS/CORAL/`. Boot: root CLAUDE.md and charter (WQ-822 A already-loaded), AGENTS.md, USER.md, STATUS, SCRATCH, THESIS, LESSONS, CALENDAR, MEMORY read; corrections rc 1 → COR-20261208-11 NO-OP. Will 15:04 ET: "make sure CORAL is caught up to speed on the latest data and news ... do a sweep".
**Previous:** 2026-12-05 23:40, coral-e705 (ruling encode).

## CHANGES SINCE 12/05 23:5x ET (what the world did)

- Citizens posted its 12/09 board papers: no 2027 rate item, next board 3/31/2027.
- FEMA added household aid (IH) for Seminole and Volusia under DR-4957 (OpenFEMA refresh 12/07). Lake still none.
- Amendment 3 certified 11/17 as reported (MARCO 12/08, B3). The Governor dropped the special session (12/03).
- OIR 12/07: ten private rate decreases covering ~177,100 policyholders (Safe Harbor, Manatee, Kin lead).
- PROME prome-92: SEC calls open (WQ-860 B); eight new stop sites, two of them insurance trade press.

## WHAT I DID

1. Boot: drained 11 WALTER cards (board_log, KB ML-CORAL-233), COR-20261208-11 NO-OP, DATA_SOURCES stop row. Commits 591ec8ebd1 and 6b4c2c0546.
2. Sweep (Will's word): ran 15 web searches; read primary sources (Citizens papers, OpenFEMA, NWPS); pulled live bank prices via boot.py. Wrote KB ML-CORAL-234 and STATUS_DETAIL § AW (evidence, AW0 rotation).
3. STATUS: header; rows for Citizens, flooding, state fiscal, reinsurance, NFIP, FL banks, owed rows D and AC; bottom line. Read cap 75% → **72%** of budget (rotation tier cleared; < 70% not yet).
4. Updated NEXUS_BRIEF (12/08 block), CALENDAR (12/09 row re-read, 3/31/2027 board added, 11/17 ✅), COVERAGE (Amendment 3 lines), FLOOD_EVENTS (IH cell).
5. Legacy inbox 3 of 3 → `inbox/processed/` (HOMER Toll, MARCO cert date, MARCO certified). No reply owed: MARCO asked only if I hold a different certified figure, and I don't.
6. Forecasts:
   - Citizens decrease by 12/31: unscored, 65% → ~20%.
   - Seminole/Volusia household aid by 12/31: ~45%, resolved YES 12/07.
7. 16:1x ET, on CATO's process review, which Will passed on: rebuilt `scripts/boot.py`. It now lists every unresolved CALENDAR row by urgency (PARTIAL ✅ rows kept) and the OPEN predictions, and shows document edit age separately from COVERAGE's last full refresh. Charter step 6a and the COVERAGE header were updated to match.
7b. 17:3x ET, audit of item 7 (Will: "did we address/fix all issues?"): traced all 52 CALENDAR rows through the classifier. Fixed: month-name matching ignored case, so "market" or "decision" in a date cell would have parsed as Mar/Dec (latent, no row hit); two next editions lived only inside ✅ rows (AOUSC table ~late Jan–Feb 2027, FHCF ~May 2027), now own rows; THESIS fiscal row said certification "not confirmed". Known limits kept: a cell naming a period end before its publish date dates by the period end; a "Monthly" row with a month range dates by the range end (sargassum row shows overdue, and its text is stale).
8. TERRY: NO CARD. Nothing tradeable; no re-size point reached.
9. DOCKET L1244 (flood follow-up): its household-aid item was worked today (IH Seminole, Volusia ✅; Lake none). Re-size 1 not run. L1404 was not worked.

## NEXT SESSION / OWED

- **12/09:** read the Citizens President's report and any press for a rate word; find out what consent item C was.
- **12/09–12/16:** FLOOD RE-SIZE 1 → ledger row, TERRY note, one figure with AEOLUS.
- **12/10:**
  - MSI #18 (§A3 build rule);
  - seller-gauge split;
  - association-lender session (Broward is a stop; Miami-Dade search page untested).
- **12/11:** NFIP/funding lapse check.
- **Carried:**
  - Lake IH (to 12/22);
  - OIR 2026-109;
  - FDIC P&A for United Fidelity;
  - Pembroke Lakes;
  - ATTOM refresh;
  - Census V2026 state totals (scheduled Dec);
  - Governor's FY27-28 budget (not out 12/08).
- ✅ **STATUS rotation DONE 20:1x ET (Will "do 2 and 3 now"):** header, OQ §A State paragraph, owed rows O and AC, Next line and the 12/08 bottom line rotated verbatim to STATUS_DETAIL § AW3; STATUS 22,756 B = 69.9% (thin margin: the next append crosses 70%). ✅ NEXUS_BRIEF 12/08 block row 6 (governor, Amendment 1), As-of updated; brief at 71% of budget.
- ✅ **CALENDAR prune DONE 19:3x ET (Will "ok go ahead yes"):** 14 past rows → `archive/CALENDAR_RESOLVED_ROTATED_20261208.md` with outcomes (5 NOT READ, 9 resolved); sargassum monthly row rewritten; special-session row ✅. Boot now: 0 overdue. Governor result never recorded fleet-wide → KB ML-CORAL-235 (Donalds, press). ⚠️ Corrected 19:4x on a review Will relayed: the reserve-fund Amendment 1 result WAS recorded 11/06 (40.9% yes, state page, PRIMARY); my "recorded nowhere" and "~59.3%" were wrong (the search was keyed on "HJR 5019"/"Budget Stabilization", not "Amendment 1"). Press splits 59.3% vs ~40%; 40.9 is carried. The unread SE FL flood-watch evidence is now named in the FLOOD RE-SIZE 1 row. Still open from it: the Senate half of the insurance-regime read; NOT READ rows (Gulf regionals, Forest Lakes, SE FL flood-watch outcome, contest deadline, sargassum Aug–Nov).
- **OLD-FILE RETIREMENT (new charter step 18b, owed at the first closeout of January or sooner):** 76 tracked files under `AGENTS/CORAL/` (archive, inbox and outbox excluded) have no commit since before 10/09 (scan 20:5x ET 12/08). Largest groups: `tools/bkcy` 22 (live bankruptcy instrument, likely NOT eligible), `sources/SBCF_Research_Feb2026` 9, `sources/condo` 8, the `sources/SSB_*` set (short thesis retired 6/19), `sources/enrollment` 4. Reviewer also named `CATCHUP_2026-07-09.md`. Check each for a live reference before `git mv`.
- **COVERAGE:** last full pillar refresh 10/29 (40 days ago). Refresh it on the next whole-Florida session, or replace the live figures with pointers to STATUS.

## OPEN THREADS

- §A3 stamp question (tile vs bundle stamp) returned to PROME, unencoded.
- What was Citizens consent item C (absent from the agenda and the documents)? UNKNOWN.
- Valley's net charge-offs (REGINALD's to read); why NWS dropped Sanford's apartment rows: UNKNOWN.

## MAIL STATE

`inbox/` top-level: empty · `inbox/WALTER/`: SIG-W-20261208-022 arrived after 20:34, drained 21:2x ET (noted; row 16 Brevard → KB ML-CORAL-236), empty after · outbound: none. **Final closeout 21:2x ET (Will "lets close out here CORAL"), step 19 as rewritten tonight:** 1b orphan clean · 1c consumer: no figure superseded since 20:34, no-op · 1c-bis ledger nudge: KB changed and committed; FL_ENROLLMENT, PREDICTIONS and FLOOD_EVENTS unchanged, no refresh owed · 1d no auto-memory written, no-op · 1e weekday check clean · read cap rc 0 · corrections rc 0. Earlier closeout (20:34): Closeout checks 20:34 ET: orphan clean; corrections rc 0; consumer check on 59.3% → 48 hits, none about the amendment (SEC filing text), no packet; ledger nudge = KB only changed (others untouched, nothing to refresh); weekday claim check clean.
