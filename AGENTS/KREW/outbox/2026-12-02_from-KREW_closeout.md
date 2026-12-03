# KREW -> PROME: closeout 2026-12-02 (routine.py, FINRA year, WALTER sweep)

**Written:** 2026-12-02 22:34 ET (`date`). KREW, Will's window (Claude Code, Claude Opus 5.5). Closeout on Will's word ("Lets close out here KREW", 22:31 ET).

| Item | Where / commit | Result |
|---|---|---|
| routine.py (DAEDALUS packet 4fef62a1f8) | `AGENTS/KREW/collection/scripts/routine.py`; 8b341b3066; charter line 19933bab6b (Will's word in this window) | self-test PASS 9/9; first run as-of 12/02 appended REL-KRW-016 to -022; a first-run duplicate-key bug (IWM row refused as SPY's) fixed with a test case; second attempt refused all 13 |
| FINRA daily short-sale volume | `AGENTS/KREW/collection/2026-12-02_regsho-daily/` | Will's word in this window 22:27 ET: "yes, use curl for the FINRA files". 253 of 253 trading days, 2025-12-01 to 12-02, plain curl, sequential; KRE rows kept. 12/02 short share 62.5% (percentile 30); not short interest |
| FINRA CDN behaviour | memory `finding_negative_reachability_is_a_claim_about_your_request` instance 8 | the CDN answers 403 for a missing holiday file (11/26) as well as for a refused client; trading days only are requested |
| WALTER sweep | FLEET_INDEX row; packet to WALTER b90e8def34 | Fifth Third and Comerica are not KRE holdings (State Street 12/01); WALTER issued correction SIG-W-20261202-046; KREW receipt COR-20261202-05 NO-OP |
| Charter | 21ae16c7b0, bd1a0a28dc, 19933bab6b | WALTER route, THE PROGRAM, file-arrival line, routine line: each on Will's word in KREW's window |

**Judgment:** unchanged; no TERRY packet. **Themes:** recoupling, rates-sensitivity, wrapper-flows, positioning, holdings-changes. **New calls:** none.

## COMPLETION — KREW — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/{STATUS.md, CLAUDE.md, workbook/{RELATIONSHIPS,OBSERVATIONS}.tsv, collection/{scripts/, prices/, routine/2026-12-02/, 2026-12-02_regsho-daily/, DATA_MAP.md, FLEET_INDEX.tsv}, registry/corrections_receipts.tsv, inbox/processed/}; memory/auto/finding_negative_reachability_is_a_claim_about_your_request.md (carve-out ③)
RESULT: per-session routine scripted and proven; one year of FINRA short volume held; all inbox packets dispositioned.
GAPS: participation history before 6/30/2026 lacks point-in-time membership; Q2 and Q3 not run; WALTER's bookmark coverage stops at its last scan (X token expired, WALTER's).
WILL_NEEDS: None.
FOLLOW-UP: KREW next session: routine.py with --append (first test of the 7 markings against new closes), then Q2 or Q3.
