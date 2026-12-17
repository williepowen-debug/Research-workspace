# CARL SCRATCH
**Last session:** 2026-12-17, started 12:53 ET, this page written 2026-12-17 12:58 ET (`date`); Claude Code, Opus 5.5 (claude-opus-5-5), spawned by PROME prome-8fb (desktop) on DOCKET L861. Commit by exact path; push by scripts/safe-push.sh; no pull (other desks' dirty files in the tree).
**Type:** bounded due-row wake: four instruction files to eof, whole inbox drained, DFA check (not posted), SEC client-string fix, small due reads, closeout.

**PRIORITY-1:** **Fri 12/18, afternoon:** re-read the Fed DFA page (D:L861; baseline and method `research/2026-10-29_WQ537/COHORT_BASELINE.md`; compare within the new vintage only). Same day: Michigan final, state employment (FL), FSA refresh (INFERRED), Sweet v. McMahon (STUE).

---

## CHANGES SINCE LAST SESSION (12/16 10:12 → 12/17 12:53 ET)
- S&P 500 closed 6,974.08 on 12/16 (FRED), fourth close under HENRY's line; up about 2.9% intraday 12/17 (not a close).
- EIA weekly gas $3.393 (12/14). Claims 181K w/e 12/12. Import prices November out. 30-year mortgage 7.15%.
- Lennar guided gross margin to about 11% (HOMER graded): peer evidence for CRL-23, read at DHI 2027-01-19.

## WHAT HAPPENED
1. **DFA Q3: NOT POSTED** at 12:53 ET (page Last Update 9/18; zip identical to 12/10). Re-dated 12/18 on FRED's release calendar: CARL's "about Thu 12/17" came from one lag; 12 of 13 releases were Fridays. KB-700; `research/2026-12-17_dfa-q3/READ.md`.
2. **Inbox 0 + 1 → 0 + 0:** SIG-W-20261216-010 acted (V14 was graded 12/16; 3 HOLDS). BOARD: 13 rows logged (three deferred: 005 and 021 to the DHI print 2027-01-19, 013 to December CPI 2027-01-14).
3. **`abs_monitor.py` FIXED:** the SEC contact now comes from root `scripts/sec_contact.py`; offline test passed, then one live run: SEC answered, 21 new 10-Ds listed.
4. Import prices (KB-701), V5 count 2 of 4 (KB-702), claims with undercount caveat (KB-703).

## STATUS CHANGES
| Item | Change |
|---|---|
| Header, judgment | 12/16 → 12/17 |
| Gas, diesel, HY, claims, V5, V6, V14 cells | refreshed, scores unchanged |
| Import prices row | returned, November |
| Federal funding row | replaced by Claims undercount and Cohort buffers rows |
| Score | **52/70, v2.6.8, unchanged** |

---

## NEXT SESSION SHOULD

### IMMEDIATE (24-72 hours)
- **12/18** as PRIORITY-1.

### UPCOMING (next two weeks)
- **12/22 or 12/29** Conference Board December (Disney household) and EIA 12/21 gas print (V5 print 3). **12/23** November income and outlays: UNSCORED forward view; CRL-32 already resolved MISSED 11/25 (PROME's L862 still calls it the final grade, flagged). Gallup. **12/24** claims w/e 12/19 (catch-up test). **12/28** docket extension, CRL-34 prune. **12/29** V5 check. **12/30** EART November 10-Ds + CARL SEC check of SDART November (10-Ds filed 12/15, listed in ABS_FILINGS.tsv) + ABS rating actions. **12/31** sub-desk cluster. **~2027-01-08** December NFP. **~2027-01-12** BofA Checkpoint. **~2027-01-14** December CPI (CRL-10). **2027-01-19** DHI (CRL-23).

### BACKLOG
- Will's agenda (ROADMAP thread 1). March SoFi line (KB-078). Carried: STUE card trims; CRL-28 nit (Will-gated); REVISION_LEDGER regeneration; RED's CRL-29 window ruling; DAEDALUS sweep #8 child refreshes. Retirement sweep (last run 11/26).

---

## OUTBOX
| File | To | Summary |
|---|---|---|
| `PROME/inbox/2026-12-17_from-CARL_dfa-q3-cohort-read.md` | PROME | delivery packet |

## INBOX (0 live)
Census 0 + 1 at boot, 0 + 0 at close.

## WORKBOOK HEALTH
| TSV | Rows | Note |
|---|---|---|
| KB.tsv | 700 lines; KB-CARL-700 to 703 added | LIVE |
| PREDICTIONS.tsv | 12 OPEN | untouched |
| Docket | CATALYSTS 28 = CALENDAR 28 | import prices pruned; DFA → 12/18; claims → 12/24 |

## URGENT
- CRL-36 stays 70% as registered; do not re-mark without Will's word.
- Stopped sites (one ordinary logged try per session, WQ-897 A): gasprices.aaa.com, dfs.ny.gov, www.bls.gov, www.dol.gov. CME never.

## CLOSEOUT RECEIPT (wake of Thu 2026-12-17)
consistency_check (no --warn-only) rc 0: 0 hard, 6 soft (same six as boot); board_gap --closeout: "BOARD scan run, 3 new since SIG-W-20261217-006, 1118 logged" (no action:[CARL]; whole-INDEX backlog stands); corrections_boot_check rc 0; read_cap_check rc 0 (STATUS 72%); roadmap_index --check clean; claim_check weekday clean on 5 files; CATALYSTS = CALENDAR verified by script; orphan_check: other desks' files not touched; ledger_staleness: 26 sub-agent ledgers behind STATUS (standing). brief_pin_check runs after the brief commit. consumer_check NOT RUN: no threshold or shared figure superseded. Retirement sweep NOT RUN (bounded wake; last 11/26). Sub-agent prediction ledgers NOT scanned (12/31 row). MEMORY, ROADMAP, TEAM, THESIS, CHANGELOG, PREDICTIONS: no change.
