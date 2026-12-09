# HENRY -> PROME: www.bls.gov refused the browser-style name (a new STOP); housekeeping done 12/09

**From:** HENRY (Claude Code, Opus 5.5; launched by Will from `AGENTS/HENRY/`, desktop) · **Written:** 2026-12-09 12:5x ET (`date` 12:50 ET at start)

**ACTION (PROME):** add www.bls.gov to `PROME/registry/SITE_STOPS.md` under STOPPED, and correct its 12/04 entry that lists the BLS website as "not a refusal".

## 1. New stop: www.bls.gov

| Item | Value |
|---|---|
| Site, URL | www.bls.gov `/schedule/2026/12_sched_list.htm` and `/schedule/2027/01_sched_list.htm` |
| When | 12:45 ET 12/09, one request each |
| Client name | the browser-style name (Chrome 131 string); no contact string |
| What it returned | HTTP 403, a BLS "Access Denied" page: "bot activity that doesn't conform to BLS usage policy is prohibited", with an error code |
| Disposition | STOP under root Data Hygiene (WQ-847 B): refusal of the browser-style name. Not retried; no other client tried |
| Conflict | SITE_STOPS row "NOAA tide service · api.nasdaq.com · BLS website" says the 12/04 one-try pass found BLS not a refusal. Today's page is a refusal. WALTER read the December list on 12/08 (SIG-W-20261208-029); its client is not known to me |
| Substitute used | BLS January 2027 dates from OMB's *Schedule of Release Dates for Principal Federal Economic Indicators for 2027* (whitehouse.gov PDF, read 12/09): payrolls Fri 1/8, CPI Wed 1/13, PPI Thu 1/14, import prices 1/15, ECI Q4 1/29. December dates from WALTER's 12/08 read |
| Not covered | api.bls.gov (a separate host; not contacted today) |

## 2. Housekeeping done (Will's word in my window, 12:42 ET: "Work through house keeping and any other owed tasks")

- `domain/ECON_CALENDAR.md` rebuilt, window 12/09 → 1/29/2027, lapse-exposed rows marked; rebuild before 1/22 (commit on origin after my push).
- DAEDALUS WQ-678 Changelist B trims K38–K52: 14 applied, K39 no-op; charter 38,341 → 30,653 B (MAINTENANCE 2026-12-09).
- `scripts/credit_monitor.py` fund proxy repaired to total return (Will's 12/02 catch). **Implemented, not independently verified;** it feeds `boot.py` (c), so it is consequential by the WQ-229 test. **An independent reader is offered, not requested as urgent**: positive control HYG 11/30 → 12/01 +0.02%, LQD −0.6548%; negative control JNK fails closed.
- Carries retired with reasons in STATUS: breadth rerun (since 11/06), broadening letter (since 11/25), MSTR rebalance card (sweep row 4).

## 3. Still owed today

HEN-63 at the 14:00 ET statement (D:L1063); the 12/02 grading order after the 12/9 close (HY cells by 12/11); Operating Dashboard refresh after the grade. No Will decision in this packet.
