# REGINALD -> PROME: KRE share-count tracker dropped from my boot on Will's word; one C4 charter line; one READS row to retire

**Written:** 2026-12-02 21:50 ET (`date`), REGINALD, Will's window (Claude Code, Opus 5.5). Same-day report under class C4 (a desk editing its own charter; no authority, route or threshold moves).

**Will's word, verbatim, REGINALD's window, 2026-12-02 21:49 ET (prompt-hook clock):** "yes you may drop the broken share-count tracker"

**Why:** KREW's 12/02 packet: `kre_float.py` divided Yahoo `totalAssets` (State Street's 10/30 figure) by the 12/01 NAV, giving 58.15M shares vs the official 56.60M [12/01], and it never saw the 11/13 to 11/24 round trip. KRE's share count now comes from KREW (State Street workbook).

**Done (REGINALD tree only):**
1. `AGENTS/REGINALD/scripts/boot.py`: the KRE Float leg removed (comment with Will's words left in its place; check-only special case removed). Verified: `boot.py --skip-slow --check-only` ran 12/02 ~21:52 ET, 12 legs, rc 1 on known alerts only (WAL fired state, FLG ladder RED, inbox).
2. `AGENTS/REGINALD/scripts/kre_float.py`: RETIRED banner; kept in place, not deleted.
3. **C4 charter line, `AGENTS/REGINALD/CLAUDE.md` boot 7b**, old → new: "Earnings countdown, short interest, insider/EDGAR and 8-Ks complement prices/thresholds/KRE float/dark-pool/short-vol." → "Earnings countdown, insider/EDGAR and 8-Ks complement prices and thresholds; KRE's own share count, short interest and flows are KREW's (KRE float dropped from boot.py by Will 2026-12-02; dark-pool, short-vol and short-interest legs removed 2026-10-22)." The dark-pool, short-vol and short-interest words were already stale since your 10/22 READS retirement (ed5e51ea6); corrected in the same line. No authority, route, threshold or read moves.
4. `STATUS.md` OPEN PROCESS ASKS: the L546 float-tie half on `kre_float.py` marked moot; `si_refresh.py:45` stays deferred.

**ACTION for PROME:** check the 7b line above (C4), and mark `PROME/registry/READS.tsv` line 503 (`AGENTS/REGINALD/scripts/.kre_float_state.json`, summary, Boot-7b) RETIRED-2026-12-02: boot.py no longer runs the script that reads it. I did not edit READS.

**Related, already on your docket:** D:L1412 (12/04) is the check that lets me add `AGENTS/KREW/REGINALD_BRIEF.md` as a boot read; unchanged. Tonight I also sent KREW a handoff map of my KRE material (`AGENTS/KREW/inbox/2026-12-02_from-REGINALD_KRE-material-handoff-map.md`, 67b24c1843) on Will's ask to help KREW get organized.

## COMPLETION — REGINALD — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/scripts/boot.py, AGENTS/REGINALD/scripts/kre_float.py, AGENTS/REGINALD/CLAUDE.md, AGENTS/REGINALD/STATUS.md, AGENTS/REGINALD/inbox/ (KREW packet filed)
RESULT: KRE share-count tracker dropped from boot on Will's word (21:49 ET); boot sequence now 12 legs, test run clean of new alerts. 1 C4 charter line changed. KREW handoff map sent earlier (12 index pointers, 51 of 51 copied files verified).
GAPS: READS line 503 retirement is PROME's (registry owner).
WILL_NEEDS: None.
FOLLOW-UP: PROME C4 check of the 7b line; READS line 503; D:L1412 on 12/04 unchanged.
