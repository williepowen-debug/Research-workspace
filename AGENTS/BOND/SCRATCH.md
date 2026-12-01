# BOND SCRATCH — 2026-12-01 STANDARD CLOSEOUT 18:1x ET on Will's word (evening write-back 17:2x plus closeout; session `a7d0a970`)

> STATE AT WRITING (17:2x ET 12/1): Composite **18/35** (unchanged). Clean-nominal counter 1; auction health 3. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. Official 12/1 2Y/5Y/10Y/30Y 4.84/4.89/5.06/5.41, real 10Y 2.88, 5s30s 52. Sep-2027 fed funds 4.740 (+10.5, vendor 16:57 ET); 12/9 +26.8bp in-month. HY 360 [11/30]. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/1 12:2x checkpoint) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/1, after the checkpoint)

- **Boot (14:13 ET):** root CLAUDE.md, AGENTS.md, USER.md, BOND CLAUDE.md, COMPLETION_SPEC runtime section read. Pull refused on WALTER's dirty `routed/delivery_log.tsv`; fetch showed HEAD = origin, no stash. docket rc0 (verified through 12/10), corrections rc0, boot_recompute rc1 → fixed → clean.
- **FR2004 drift fixed:** THESIS dealer evidence was at as-of 11/4; brought to 11/18 (KB-BND-604), weekly history compressed to a pointer at `monitors/DEALER_CAPACITY.md`; two DEALER_CAPACITY history lines relabelled "Prior:". Commit b69a2fe4fb.
- **WALTER 028 → KB-BND-620:** 13:30 repo op $1M after $34.009B; day $34.010B.
- **Treasury curve-URL retirement → PROME packet** (old CSV URL 404; HOMER `tools/fetch_series.py`, 8 MIDAS capture scripts, 1 REGINALD script affected; new files reorder columns).
- **Official 12/1 curve → KB-BND-621:** 10Y +13 (real +10, breakeven +3), 2Y +10, 30Y +10, 5s30s 52; path-sized (Sep-2027 FF +10.5); oil small; tail not met; unscored 12/9 odds back to 55/30/15. Script `analysis/2026-12-01_close/stats_1201.py` (runs, highs, full curve).
- **TERRY answered NO CARD 16:21 ET**; BOND addendum agrees and flags TERRY's "auctions tailing" invalidator as unscoreable (retired 7/28). PROME follow-up memo sent.
- **US sovereign CDS re-test (docket 12/1):** SEARCH-NOT-FOUND again (FRED search page reset the connection from this box, not worked around; web search found only interest-rate swaps). Decline stands; row re-dated 2027-03-01.
- **KB hygiene:** 8 rows past Stale_By 11/30 dispositioned (583 CONFIRMED, 140 SUPERSEDED by the Q3 CFR, 571 re-dated 12/18 on USD/JPY 160.86, rest static).
- **WALTER 035 (late EA Nov flash HICP 3.7, core 2.4, energy −1.5 m/m) → KB-BND-622** at closeout, combo:global-long-end; HANS grades T-15/T-16; BOND leg is Bund/ECB 12/17. No score moved.
- **Write-back:** STATUS (header, frontiers, judgment, dashboard, gates, matrix evidence, catalysts, bottom line), THESIS legs 1–3 and channel rows 1, 2, 4 (rows 3, 5, 6 not re-reviewed), NEXUS_BRIEF rewritten.

## NOT MOVED

No level, operator, instrument, score, rule or consequence changed. No prediction registered or resolved. No position.

## CLOSEOUT (standard, Will 18:07 ET)

C1 STATUS written at the 17:2x write-back (rotated to 70% of cap); no change at closeout. C2 KB-BND-620 to 622 plus 8 Stale_By dispositions; VX/FLOW no-op. C3 no-op (nothing DUE; none owed). C4 THESIS legs 1–3 and channel rows 1, 2, 4; no version change, CHANGELOG no-op, token unchanged. C5 CDS row re-dated 2027-03-01. C6 TRADE no-op (no gate or position change). C7 this file. C8 RECEIPT overwritten; board_log rows 028, 035. C9 no promotion: the Treasury curve-URL change is in the PROME packet and `analysis/2026-12-01_close/curve_1201.py`; MEMORY.md sits at 74.8% of cap. C11 NEXUS_BRIEF rewritten at 17:2x; not touched at closeout (the HICP card changes no figure in it). C12 runner, verify, safe-push.

## NEXT (dated)

1. **Wed 12/2:** ACM 10Y term premium for 12/1 (does it attribute the overnight leg to term premium? the tail's ACM leg is +10bp with the path flat) · 12/2 10–20Y buyback op 13:40–14:00, F2 read · SOFR 12/1 (08:00 ET, LIQUID/REGINALD) · ICE 12/1 HY via FRED.
2. **Thu 12/3 after 16:15 ET (D:L1285), unchanged:** WQ-291 5Y dealer grade (`analysis/2026-11-29_catchup/wq291_5y_1124_grade.py 45.931`) · freeze 10Y-R `91282CRX1` and 30Y-R `912810UY2` after the 12/3 announcement · VX-BND-20 review · PMMS for BND-37 · FR2004 as-of 11/25 long end vs KB-BND-615/619/620 · H.4.1 foreign custody 16:30 ET · the two `closeout_run.py` fixes (D:L1321) and its independent reader.
3. 12/4 jobs; 12/7, 12/8, 12/10 grades on frozen bars; 12/9 FOMC; 12/11 funding date; 12/17 BND-36 and ECB; 12/18 BOJ (KB-BND-571 review); 12/27 FOMC calendar re-record.

## OPEN THREADS

Cause of the 12/1 overnight leg (term premium vs futures lagging vs foreign; ACM 12/2 is the cheapest test). Cause of the 11/27 opening gap. FR2004 financing legs. True CDX and pulled-deal census (GAP). THESIS channel rows 3, 5, 6 not re-reviewed. Docket rows 12/10 and 12/09 out of date order (pre-existing).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.
