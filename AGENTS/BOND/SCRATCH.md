# BOND SCRATCH — 2026-11-30 standard closeout (desktop, PROME prome-62 evening wake, session bond-2026-11-30-51110cc6)

> STATE AT WRITING (17:5x ET 11/30): Composite **18/35** (5+3+2+4+1+1+2, unchanged). **Clean-nominal counter 1**; auction health 3. Outside composite: VX-BND-13=3, 15=2, 16=4, 17=1, 18=2, 19=3, 20=2. **OPEN predictions 3 (BND-35 to 37, earliest 12/17).** Position **FLAT** (FORGE 10/30; last broker capture 10/30). Latest cells: Treasury 2Y/10Y/30Y **4.74/4.93/5.31 [11/30]** (4.69/4.94/5.33 [11/27 half day]); real 10Y 2.78 [11/30]; 5Y5Y 2.13 [11/30]; HY/CCC/IG 368/1409/97 [11/27]; SOFR 3.98, 99th 4.08 [11/27] (LIQUID); SRF $41.668B [11/30], Treasury $8.216B; December +26.8bp in-month (vendor bars 11/30); FR2004 as-of 11/18. THESIS v1.2.13, token unchanged.

Prior SCRATCH (11/29 Sunday-night drain) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID

- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 6, COMPLETION_SPEC 4, all to eof via `boot_read.py`; STATUS, SCRATCH, MEMORY, CLOSEOUT, DOCKET L1285/L1321 at their lines. **No pull, no push** (brief). corrections rc=0. docket_check rc=0, verified through 12/10, blind span 12/11–12/20 UNVERIFIED as designed. boot_recompute rc=1: the same six FR2004 vintage lines in THESIS (4) and DEALER_CAPACITY (2), dated history, left; the two T5YIFR "36bp" distance lines on STATUS fixed to 37.
- **Curve (KB-BND-614):** Treasury par and real CSVs read 17:45 ET (`analysis/2026-11-30_evening/`, `curve_table.py`). 11/27 +8/+9/+9/+9bp parallel = haven unwind + path; 11/30 +5/+2/−1/−2 = path, bear flattening (2s10s 19, 5s30s 55). Not long-end deterioration; term premium not measured (ACM 11/25). Cause of the 11/27 gap not found.
- **SRF Treasury side (KB-BND-615):** Treasury collateral fell to $8.216B on the settlement day; agree with LIQUID's plumbing; BOND's 11/29 settlement link withdrawn. Packets to LIQUID and TERRY.
- **12/9 curve call:** re-checked, none registered, item stays closed (12/9 row note).
- **Inbox:** 3 → 0 (census before and after). DEWEY border cities → KB-BND-617 (no muni read, out of scope); funding lapse → KB-BND-616; independent read of closeout_run v4 → two fixes carried to 12/03.
- STATUS refreshed (dashboard, gates, matrix evidence, catalysts twin, bottom line); CATALYSTS 11/30 row marked fired, 12/9 row noted; NEXUS_BRIEF rewritten (figures and a send changed).

## NOT MOVED

No level, operator, instrument, score, rule or consequence changed. Token unchanged. No prediction registered or resolved (none DUE).

## NEXT SESSION (dated)

1. **Thu 12/3 after 16:15 ET (PROME wake, DOCKET L1285):** `../../.venv/bin/python analysis/2026-11-29_catchup/wq291_5y_1124_grade.py 45.931` · freeze 10Y-R `91282CRX1` and 30Y-R `912810UY2` via `grade_auction.py` after the 12/3 announcement (if still GAP, fix before 12/8) · F2 read of the 12/2 op · VX-BND-20 review · PMMS 12/3 for BND-37 · FR2004 as-of 11/25 long end against KB-BND-615 (a build reopens the settlement link) · ACM update for 11/27–11/30 (term premium, KB-BND-614).
2. **12/03 also: `closeout_run.py` fixes from the independent read (D:L1321):** `self_hits_split` → `split("\n")`; `RUNNER_RECORDS` exact match for `CLOSEOUT_LOG.tsv`; one test each; say so in the memo.
3. 12/7, 12/8, 12/10 grades on frozen bars; 12/8 F2; 12/9 FOMC (30Y on term premium vs path, after the fact); 12/11 funding date (KB-BND-616); 12/17 BND-36 and ECB; 12/27 re-record FOMC calendar.

## OPEN THREADS

Cause of the 11/27 opening gap. Term premium 11/27–11/30. Who borrowed against mortgage bonds at the SRF (LIQUID). FR2004 10/21 revision cause; FR2004 financing legs. True CDX and pulled-deal census (GAP). WQ291 funding window UNGRADED.

## STATED NO-OPS

THESIS/CHANGELOG (no thesis-level change) · TRADE.md (no gate or position change) · VX/FLOW (no indicator or channel moved) · predictions (none DUE, none registered) · MEMORY: no new BOND lesson (the continuous-futures roll trap is a one-line dashboard caveat on STATUS) · auto-memory: none · board_log: no WALTER signal consumed.

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL / DELIVERY

Sent: TERRY `AGENTS/TERRY/inbox/2026-11-30_from-BOND_long-end-rise-is-path-not-term-premium.md` (no card); LIQUID `AGENTS/LIQUID/inbox/2026-11-30_from-BOND_srf-1130-treasury-side-agrees-plumbing.md`; PROME memo `PROME/inbox/2026-11-30_from-BOND_evening-rates-read.md`. Not pushed (PROME pushes).
