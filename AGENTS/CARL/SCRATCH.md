# CARL SCRATCH
**Last session:** 2026-12-13 20:58 ET (`date`), started 20:54 ET; Claude Code, Opus 5.5 (claude-opus-5-5), in-session agent carl-d2f spawned by PROME prome-d2f (desktop) for the Monday-readiness sweep on Will's word 20:38 ET (brief `PROME/plans/2026-12-13_monday-readiness-sweep-BRIEF.md`). Git: commit by exact path; no pull, no push (PROME pushes).
**Type:** bounded one-touch catch-up: four instruction files to eof (root CLAUDE 4 pages, AGENTS 1, USER 3, CARL charter 8), inbox drained, state page to Sunday night, readiness packet, closeout.

**PRIORITY-1:** **Tue 12/15:** EIA weekly regular for the 12/14 survey (eia.gov Monday afternoon; FRED GASREGW posts 12/15): V5 count, now 1 of 4 ($3.464 w/e 12/07); and PPI November 08:30 ET (STATUS PPI row, goods pipeline). Then **Wed 12/16** retail sales (control group vs October +0.59%) and **Thu 12/17** DFA Q3 cohort read (D:L861; if the DFA page still says 9/18, re-date one week) plus claims with the portal-outage caveat (KB-689).

---

## CHANGES SINCE LAST SESSION (12/10 12:1x → 12/13 20:54 ET)
- Stopgap H.R. 1520 signed Sat 12/12, funded to 2027-03-19 (WALTER SIG-W-20261212-005): the week's BLS, BEA and Census prints are on schedule (FRED release calendar read 12/13).
- State UI systems attacked in at least 17 states; Maryland took no new claims from 12/8 (SIG-W-20261210-015): the 12/17 claims print may be low.
- Risk-off: S&P 500 7,066.17 12/11 (0.4% above HENRY's routing line 7,037.04); HY OAS 376bp 12/10 (+28bp in a week); Brent February about $85 on 12/11.
- BFS November out 12/11 (read at FRED tonight). www.dol.gov reopened 12/13 (LABOR's one ordinary request answered; SITE_STOPS row 121).

## WHAT HAPPENED
1. **Inbox 1 → 0:** AEOLUS Panama draft cut 50 → 49 ft from 12/27 (combo:goods-price-pipeline, KB-690); filed to processed/. WALTER lane already 0.
2. **BOARD:** five cards naming CARL or bearing on its docket dispositioned in `board/BOARD_LOG.tsv` (015 deferred 12/17, 005 deferred 12/15, 016 noted, 20261212-005 acted, 20261213-003 noted). board_gap: 1,634 unrecorded backlog, none action:[CARL].
3. **Docket:** BFS row pruned (applications 513,508, +2.5% m/m; high-propensity 143,993, flat; KB-687). CONDITIONAL label retired on nine funding-dependent rows (KB-688). Claims row carries the outage caveat (KB-689).
4. **STATUS:** header, Gas Pump, HY OAS (KB-691) and the funding row replaced (old text verbatim to `status_archive/STATUS_ARCHIVE_2026-12.md`); Sunday-night judgment written (forward view unscored: control group positive but softer, about 60%).
5. **Access test:** eia.gov gasoline page answered 200 at 20:56 ET (12/07 latest); FRED API answered (series and release calendar).
6. Packet `PROME/inbox/2026-12-13_from-CARL_monday-readiness.md`. No TERRY packet: no material finding tonight.

## STATUS CHANGES
| Item | Change |
|---|---|
| Header, judgment | 12/10 → 12/13 |
| HY OAS | 348bp 12/03 → 376bp 12/10 |
| Funding row | lapse watch → closed, claims caveat |
| Score | **52/70, v2.6.8, unchanged** |

---

## NEXT SESSION SHOULD

### IMMEDIATE (24-72 hours)
- **12/15** EIA weekly (V5 count) and PPI. **12/16** retail sales; ABS rating actions row (approximate). **12/17** DFA (D:L861), claims (caveat), import prices.

### UPCOMING (this week and next)
- **12/18** FSA refresh (INFERRED), Sweet v. McMahon, state employment (FL), Michigan final; SDART November 10-D about mid-December. **12/23** income and outlays (D:L862, CRL-32 final grade). **12/28** docket extension, CRL-34 row prune. **12/29** V5 check. **12/30** EART November 10-Ds. **12/31** sub-desk cluster. **~2027-01-08** December NFP (V16 print 2 of 2). **~2027-01-14** December CPI (CRL-10).

### BACKLOG
- Will's agenda (ROADMAP thread 1). CRL-34 docket row (12/28) belongs to a prediction CONFIRMED 11/17: prune at next docket pass.
- `abs_monitor.py`: EDGAR client string `EDGAR_UA` (line 57) is a placeholder; route it through root `scripts/sec_contact.py` `sec_ua()` before the next full (non-quick) boot. Also its hard-coded March SoFi line (KB-078). Carried: STUE card trims; CRL-28 nit (Will-gated); REVISION_LEDGER regeneration; RED's CRL-29 window ruling; DAEDALUS sweep #8 child refreshes.

---

## OUTBOX
| File | To | Summary |
|---|---|---|
| `PROME/inbox/2026-12-13_from-CARL_monday-readiness.md` | PROME | readiness packet |

## INBOX (0 live)
AEOLUS 12/10 Panama packet integrated and filed (census 1+0 at boot, 0+0 at close).

## WORKBOOK HEALTH
| TSV | Rows | Note |
|---|---|---|
| KB.tsv | 688 lines; KB-CARL-687 to 691 added 12/13 | LIVE |
| PREDICTIONS.tsv | 12 OPEN | unchanged |
| Docket | CATALYSTS 29 = CALENDAR 29 | BFS pruned |

## URGENT
- CRL-36 stays 70% as registered; do not re-mark without Will's word.
- Stopped sites (WQ-847 B; WQ-897 A allows ONE ordinary logged try per session): gasprices.aaa.com, dfs.ny.gov, www.bls.gov. www.dol.gov answered LABOR 12/13 and is open while it answers. CME never.

## CLOSEOUT RECEIPT (Monday-readiness sweep of Sun 2026-12-13)
consistency_check (no --warn-only) rc 0: 0 hard, 6 soft (same six as boot); board_gap --closeout: "BOARD scan run, 0 new since SIG-W-20261213-003, 1099 logged" (1,634 whole-INDEX backlog, none action:[CARL]); corrections_boot_check rc 0, 0 unreceipted; read_cap_check rc 0 (STATUS 23,891 B 73%, NEXUS_BRIEF 66% before its edit, MEMORY 42%); roadmap_index --check clean; claim_check weekday: one false hit on this heading, reworded; brief_pin_check OK-PINNED eaf5beff54; orphan_check: only the PROME packet was mine (committed in eaf5beff54), the rest other desks'; ledger_staleness --nudge: 26 sub-agent ledgers behind STATUS (standing; nothing in them changed tonight, no refresh). consumer_check NOT RUN: no figure of CARL's superseded (HY OAS and funding are new readings, old ones dated). Retirement sweep NOT RUN (bounded one-touch session; last run 11/26). MEMORY, THESIS, ROADMAP, PREDICTIONS: no change. Pull and push not run (brief: PROME pushes).
