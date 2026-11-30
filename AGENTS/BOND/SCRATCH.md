# BOND SCRATCH — 2026-11-29 heavy closeout (laptop, PROME prome-54 Sunday-night drain, Will 22:37 ET)

> STATE AT WRITING (23:0x ET 11/29): Composite **18/35** (5+3+2+4+1+1+2, unchanged). **Clean-nominal counter 1**; auction health 3. Outside composite: VX-BND-13=3, 15=2, 16=4, 17=1, 18=2, 19=3, 20=2. **OPEN predictions 3 (BND-35 to 37), earliest resolution 12/17.** Position **FLAT** (FORGE 10/30; last broker capture 10/30). Latest cells: Treasury 2Y/10Y/30Y 4.69/4.94/5.33 [11/27 half day]; real 10Y 2.79 [11/27]; 5Y5Y 2.14 [11/27]; HY/CCC/IG 377/1417/99 [11/25]; SOFR−IORB +4bp [11/24]; SRF $23.15B [11/27]; PMMS spread 230bp matched [11/25]; FR2004 long end $139.9B, 3–6Y $45.931B [as-of 11/18]; Monday-session futures ZNH27 106.422 (about +1.7bp vs Friday); December hike about 99% (vendor bars 11/29). THESIS v1.2.13, token unchanged.

Earlier sessions today: 01:3x ET catch-up and 13:5x ET fix-now. Their SCRATCH text is in git (`git log -p -- AGENTS/BOND/SCRATCH.md`) and in the 11/29 PROME memos.

## WHAT I DID (tonight)

- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 6, all to eof via `boot_read.py`. Read the brief, STATUS, SCRATCH, MEMORY, CLOSEOUT and DOCKET L1285/L1321 at their lines. **No pull** (brief). corrections rc=0. docket_check rc=0: 3 of 3 December coupons, verified through 12/10; the blind span 12/11–12/20 is UNVERIFIED as designed. boot_recompute rc=1: the same six FR2004 vintage lines in THESIS (4) and DEALER_CAPACITY (2), all dated history or labelled prior, left as is.
- **Inbox:** 0 top-level + 2 WALTER → 0 + 0 (census before and after). Card 009 (SRF) → KB-BND-611, acted. Card 013 (ECB minimum reserve) → KB-BND-612, noted. Two board_log rows; both files moved to `inbox/processed/`.
- **SRF, Treasury side (KB-BND-611):** Mon 11/30 settles $218B of coupons against about $160B maturing, about $58B net. Bills are about flat this week. Dealer awards were small and FR2004 fell into the settlement. Plumbing about 75%, unscored; LIQUID owns the verdict (its 70/30 agrees in direction). TERRY packet sent: no card.
- **Week calendar** on STATUS and the CATALYSTS row 2026-11-30 (TA_WS, read 23:00 ET).
- **Front end (KB-BND-613):** December about 99% of +25bp, unchanged; strip peak +74.0bp Aug-2027. Monday-session Treasury futures are about 1–2bp cheaper than Friday's last bar.
- **Grades:** none due. 11/24 5Y (2.37) and 11/25 7Y (2.43) were already graded 11/25 by the registered rule, and PROME's bid-to-cover pulls match.
- **DOCKET L1321, closeout_run.py v4:** acceptance conditions were written first. (1) `--self` hits in `registry/closeout_runs/` and `CLOSEOUT_LOG.tsv` are exempted by a positional parse of consumer_check's report; any other hit, or an incomplete parse, stays FINDINGS. (2) The digest hashes the in-scope `git ls-files -s` entries instead of HEAD. The live consumer_check output produced a counterexample to the first parser (a transcript text line quoting another desk's hit line), now a fixture. Selftest 28 → 41. The old code fails both new defect fixtures; checked. Live: 12 of 12 transcript hits classify RAN. **IMPLEMENTED · TESTED · NOT INDEPENDENTLY VERIFIED** (consequential, so a reader with its own counterexample is owed; PROME arranges).
- **C10:** the charter FILES row and CLOSEOUT.md C12.2 now describe v4.

## NOT MOVED

No level, operator, instrument, score, rule or consequence changed. Token unchanged. No prediction registered.

## NEXT SESSION (dated)

1. **Mon 11/30 — no BOND wake needed.** LIQUID reads SOFR 11/27 at 08:00 ET and the SRF ops. BOND's read changes only on LIQUID's lines (KB-BND-611). The ICE 11/27 cells are LIQUID's and TERRY's reads Monday morning; BOND refreshes them at 12/3.
2. **Thu 12/3 after 16:15 ET (PROME wake, DOCKET L1285):** `../../.venv/bin/python analysis/2026-11-29_catchup/wq291_5y_1124_grade.py 45.931` · after the 12/3 announcement, freeze 10Y-R `91282CRX1` and 30Y-R `912810UY2` via `grade_auction.py` (check the GAP cleared; if not, the tool needs a fix before 12/8) · F2 read of the 12/2 op · VX-BND-20 review · PMMS 12/3 for BND-37 · read FR2004 as-of 11/25 against the KB-BND-611 alternative (a dealer long-end build alongside the draw).
3. 12/7, 12/8, 12/10 grades on frozen bars; 12/8 F2; 12/9 FOMC; 12/17 BND-36 and ECB (minimum reserve, KB-BND-612); 12/27 re-record the FOMC calendar.
4. **DOCKET L1321 stays open** until the independent read of closeout_run v4. Quiet session: FR2004 10/21 revision cause; FR2004 financing legs (repo) for the SRF question; the 11/27 week HY count; TRADE.md recommendations table.

## OPEN THREADS

FR2004 10/21 revision cause unchecked. FR2004 financing legs not read. Japan intervention funding (custody +$19.8B [11/18]). True CDX and the pulled-deal census unchanged (GAP). WQ291 funding window UNGRADED. Cause of the 11/27 Treasury selloff not established. ECB 11/25 reserve-ratio outcome not found.

## STATED NO-OPS

THESIS/CHANGELOG (no thesis-level change) · TRADE.md (no gate or position change) · VX/FLOW (no indicator or channel moved) · predictions (none DUE, none registered) · MEMORY: no new BOND lesson; the parser counterexample is the fleet's existing `finding_test_the_guard_not_just_the_guarded` · auto-memory: none.

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL / DELIVERY

Sent: TERRY `AGENTS/TERRY/inbox/2026-11-29_from-BOND_srf-treasury-side-month-end-no-card.md` (copy in outbox); PROME memo `PROME/inbox/2026-11-29_from-BOND_sunday-night.md`. Not pushed (PROME pushes after the wave).
