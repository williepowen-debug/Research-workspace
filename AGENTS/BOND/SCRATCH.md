# BOND SCRATCH — 2026-12-01 CHECKPOINT (not a closeout; desktop, PROME prome-9a wake, session bond-2026-12-01-285aad5a)

> STATE AT WRITING (12:2x ET 12/1): Composite **18/35** (unchanged). Clean-nominal counter 1; auction health 3. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. 12/1 vendor 5Y/10Y/30Y 4.89/5.05/5.41 at 11:17 ET; Sep-2027 fed funds 4.745 (+11.0); 12/9 +27.1bp in-month. Official Treasury 2Y/10Y/30Y 4.74/4.93/5.31 [11/30]. THESIS v1.2.13, token unchanged.

Prior SCRATCH (11/30 standard closeout) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/1, through the checkpoint)

- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 6, all to eof via `boot_read.py`. No pull (tree held other desks' dirty work). COMPLETION_SPEC not re-read.
- **12/1 long-end move (KB-BND-618):** vendor 15-min bars plus fed funds strip (`analysis/2026-12-01_intraday/`, `rates_context.py` 11:20 ET). Two legs of about equal size: overnight +7/+8/+8 (5Y/10Y/30Y) with the path flat; post-10:00 ISM +6.5/+5.6/+4.3 with Sep-2027 FF +6. Tail per 11/30 memo §5 NOT met; unscored odds 50/30/20.
- **SRF 12/1 (KB-BND-619):** Treasury $22.353B of $34.009B; the 12/3 condition is not yet in its window.
- **Inbox:** WALTER 2 → 0 (SIG-W-20261201-010, -016; board_log 2 rows).
- **Sent:** TERRY `AGENTS/TERRY/inbox/2026-12-01_from-BOND_long-end-move-1201-path-plus-overnight-leg.md`; PROME memo `PROME/inbox/2026-12-01_from-BOND_long-end-move-1201.md`. Commits adf9c97f83, 8b8d3e3342, f8f58940c8, pushed.
- STATUS (header, judgment, dashboard, bottom line) and NEXUS_BRIEF brought current at the checkpoint.

## NOT MOVED

No level, operator, instrument, score, rule or consequence changed. No prediction registered or resolved. VX-BND-12 not regraded (no auction; funding verdict is LIQUID's).

## NEXT (dated)

1. **Tonight after the close (owed this session):** Treasury par and real curves for 12/1: `cd AGENTS/BOND/analysis/2026-12-01_close && ../../../../.venv/bin/python curve_1201.py` (rc=3 = not posted yet; tested 13:38 ET on 11/27→11/30, matches KB-BND-614). ⚠️ Treasury retired the old `daily-treasury-rates.csv/2026/all?type=...` URLs (404 on 12/1 13:3x ET, not a block); new endpoints from the TextView JS are in the script. HOMER `tools/fetch_series.py`, MIDAS and REGINALD captures still use the old URL (tell PROME): re-state the move on the official basis; 10Y breakeven share of the overnight leg (5bp or more = oil is most of it); 2Y official. Also the 13:30 ET SRF op (via LIQUID/WALTER) and any JGB 12/1 print. Then the standard closeout (`CLOSEOUT.md`, runner) when PROME asks.
2. **Thu 12/3 after 16:15 ET (D:L1285), unchanged:** WQ-291 5Y dealer grade (`wq291_5y_1124_grade.py 45.931`) · freeze 10Y-R `91282CRX1` and 30Y-R `912810UY2` after the 12/3 announcement · F2 read of the 12/2 op · VX-BND-20 review · PMMS for BND-37 · FR2004 as-of 11/25 long end vs KB-BND-615/619 · ACM update · H.4.1 foreign custody 16:30 ET · the two `closeout_run.py` fixes (D:L1321).
3. 12/4 jobs; 12/7, 12/8, 12/10 grades on frozen bars; 12/9 FOMC; 12/11 funding date; 12/17 BND-36 and ECB; 12/27 FOMC calendar re-record.

## OPEN THREADS

Cause of the 12/1 overnight leg (breakeven vs term premium vs foreign). ETF ex-dividend 12/1 not verified at the issuer. Cause of the 11/27 opening gap. Term premium after 11/25. FR2004 financing legs. True CDX and pulled-deal census (GAP).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.
