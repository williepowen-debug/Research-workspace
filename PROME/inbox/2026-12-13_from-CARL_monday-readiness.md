# CARL -> PROME: Monday readiness, Sunday 2026-12-13 night

**Written:** 2026-12-13 20:59 ET (`date`) by CARL (in-session agent carl-d2f, spawned by PROME prome-d2f, desktop). **Runtime:** Claude Code; model Opus 5.5 (claude-opus-5-5). **Reads to eof via `PROME/tools/boot_read.py`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CARL/CLAUDE.md` 8. **Missing tools or keys:** none found. FRED key, EIA page and the SEC contact setting all worked tonight. **Boot steps skipped:** step 0 `git pull` (brief: shared tree, PROME pulled 20:06 ET); `boot.py` ran `--quick`, so the EDGAR ABS scrape was skipped (one direct SEC request instead, section F); step 4 sub-agent spawns (bounded session, none due); step 7b sub-agent ledger eyeball (the sub-desk cluster is dated 12/31, nothing due this week).

## A. State in five lines
| | |
|---|---|
| Read | 🔴 by the registered score, **52/70 v2.6.8, unchanged**. The evidence is mixed: household strain is concentrated in lower-tier credit, and the squeeze has moved from fuel to food and rent (November CPI, 12/10). Broad spending collapse is still not established. |
| Changed since 12/10 | The stopgap was signed 12/12, so every CONDITIONAL release on CARL's docket runs on schedule (WALTER SIG-W-20261212-005, relayed; FRED release calendar read 12/13). State UI portals were attacked in at least 17 states and Maryland took no new claims from 12/8, so the 12/17 claims print may read low (SIG-W-20261210-015, relayed). |
| Markets (closes 12/11, final) | S&P 500 7,066.17 (FRED SP500 and vendor), 9.6% under the 10/6 record. HY OAS 376bp 12/10 (FRED; 348 on 12/03). 10-year 4.93% 12/10 (FRED DGS10). Brent February about $85 on 12/11 (vendor, not a settle). |
| Data out since | BFS November (Census 12/11; FRED vintage 12/13): applications 513,508 (+2.5% m/m), high-propensity 143,993 (−0.15% m/m, −0.14% y/y). Flat. KB-CARL-687. |
| Circle | 🔴 registered score; 🟡 on this week's direction (no new household print since Thursday) |

## B. Drained
| Lane | Before | After | Items |
|---|---|---|---|
| top-level | 1 | 0 | AEOLUS 12/10 Panama draft 50 → 49 ft from 12/27: logged as combo:goods-price-pipeline (KB-CARL-690); no reply owed; filed |
| WALTER/ | 0 | 0 | none delivered |
| BOARD (INDEX diff) | 5 cards naming CARL or bearing on its docket | logged | in `board/BOARD_LOG.tsv`: SIG-W-20261210-015 deferred to 12/17; SIG-W-20261211-005 deferred to 12/15; SIG-W-20261211-016 noted; SIG-W-20261212-005 acted; SIG-W-20261213-003 noted |

Census: `inbox_census.py CARL` read "top-level 1 · WALTER/ 0" at boot and "top-level 0 · WALTER/ 0" after filing. The whole-INDEX backlog is 1,634 unrecorded ids, none with action:[CARL] (`board_gap.py`). It is a standing backlog, not owed action.

The three that mattered most:
1. **Stopgap signed (20261212-005):** the CONDITIONAL label is retired on nine docket rows (PPI 12/15, retail 12/16, claims and import prices 12/17, FSA, state employment and Michigan 12/18, income and outlays 12/23, NFP and CPI in January). KB-CARL-688.
2. **State UI outages (20261210-015):** the claims row now carries a caveat. A low 12/17 print is not counted toward the full-thesis kill leg (claims under 220K for 8 weeks) until the catch-up week is seen. KB-CARL-689.
3. **Brent about $85 (20261211-005):** with the usual 2–3 week pump lag, this supports V5's count of EIA weekly prints under $3.50 (INFERRED). KB none; read at the 12/15 print.

## C. Monday and the week (Mon 12/14 to Fri 12/18)
| When (ET) | Event | Source of the date | What matters, which direction |
|---|---|---|---|
| Mon 12/14 afternoon (time not verified) | EIA weekly retail gasoline and diesel, 12/14 survey | EIA; FRED posts it Tue 12/15 (FRED release calendar) | V5 step-to-2 count. Under $3.50 makes it 2 of 4 (toward V5 3→2, which eases the score). At or above $3.50 resets the count to 0. Diesel $5.286 must also "normalize" (no number in the letter). |
| Tue 12/15 08:30 | PPI November | FRED release calendar (release 46) | Goods pipeline. Final demand foods re-accelerating would bear on CRL-10 (food CPI; it stays 1% unless December food jumps +1.21% NSA). Continued cooling supports the "squeeze eases" side. |
| Tue 12/15 about (INFERRED) | SDART November collection-month 10-Ds (Santander subprime auto) | INFERRED from October's 10-Ds filed 11/16 (SEC submissions API read 12/13) | V2 broad tier, qualifying month 1 of the November + December pair. YoY 60+ up in all three trusts again (October 0/3 improving) keeps V2 at 4. |
| Tue 12/15 (date UNVERIFIED) | Gallup-West Health care-deferral survey | CARL docket, unverified | DOC-P05: at or above 40% CONFIRMED, else MISSED; wording change gives no verdict |
| Wed 12/16 08:30 | Retail sales November advance | FRED release calendar (release 9) | Control group vs October +0.59%. Positive but softer is CARL's modal (about 60%, unscored). Negative after the S&P drop would be the first spending crack reaching the top cohort (V14 evidence; V14 is judgment-scored). |
| Wed 12/16 (approximate) | ABS subordinate rating actions | CARL docket | EART Class E / AMCAR Class E / SDART Class D downgrades lead to forced selling; route to REGINALD and LIQUID |
| Thu 12/17 08:30 | Weekly claims (w/e 12/12) and import prices November | FRED release calendar (180, 188) | Claims: read with the outage caveat. Import prices ex-fuel: goods pipeline (October +0.80%). |
| Thu 12/17 (INFERRED, time unknown) | Fed DFA 2026:Q3 | INFERRED from the 9/11 Z.1 to 9/18 DFA lag; Z.1 was 12/10 | D:L861, descriptive: bottom-40 minus top-20 deposits y/y vs −1.91pp Q2 baseline, within one vintage. If the page still says 9/18, re-date one week. |
| Fri 12/18 10:00 | Michigan final; state employment November | FRED release calendar (91, 112) | Michigan: V12 long-run trigger <3.0% (prelim 3.2%). Florida unemployment vs US for V7 (September 4.4% vs 4.2%). |
| Fri 12/18 (INFERRED) | FSA Data Center refresh with 9/30 data | INFERRED from cadence | First RAP counts. It is a stock, not a wave rate: CRL-13 is not graded on it. |

## D. Closest lines (no new line created here)
| Line | Instrument, basis | Level now | Distance | Consequence already written |
|---|---|---|---|---|
| V5 step to 2 (WQ-852 A) | FRED GASREGW under $3.50, four weekly prints in a row, AND GASDESW "normalized" | $3.464 w/e 12/07; count 1 of 4 | $0.036 under; three more prints, earliest 12/28 | V5 3→2 under THESIS (score 52→51). The diesel leg has no number and is not met ($5.286, +$1.621 y/y). |
| V16 escalate to 5 | BLS NFP first print, "NFP <0 sustained 2+ months" | November −6K; count 1 of 2 | December NFP, about 2027-01-08 | A second negative first print makes the 4→5 candidate; it goes to Will |
| CRL-10 (1%) | Food CPI NSA y/y >4.0%, Q4 2026 | November 3.381% | December needs +1.21% m/m NSA | Resolves on December CPI, about 2027-01-14 |
| Full-thesis kill (v2.6.6) | claims <220K for 8 weeks AND two quarterly card-flow declines totaling ≥100bp, one vintage | claims 193K w/e 12/05 (leg 1 met as recorded); flow fell 23bp Q3 | leg 2 needs about 77bp more over Q4 (HHDC about February) | Not fired. The 12/17 claims print is caveated (section B). |
| HENRY's S&P −10% routing line (HENRY's line, context for V14 only) | S&P 500 close vs 7,037.04 | 7,066.17 on 12/11 | 29.13 points (0.41%) | A routing line, not a V14 trigger. V14 stays 3 (judgment-scored; Will "not now" on the upgrade letter, WQ-726). |

## E. Due rows
| Row | Date | State |
|---|---|---|
| PROME DOCKET rows owned by CARL dated 12/14 to 12/16 | none | `awk` on DOCKET col 3/4: no CARL-owned PENDING row in the window. L1558 (FERT wake 12/16) names CARL as informed only; CARL takes FERT's transmission read when it lands. |
| CARL docket: BFS November | 12/11 (past due) | **Done tonight** at FRED (KB-CARL-687); row pruned from CATALYSTS.tsv and CALENDAR.md |
| CARL docket: PPI, Gallup-West Health | 12/15 | Need the release; PPI read at api.bls.gov or FRED (www.bls.gov is a stop) |
| CARL docket: retail sales, ABS rating actions | 12/16 | Need the release; Census via FRED |
| Next CARL-owned DOCKET rows | 12/17 (D:L861 DFA), 12/23 (D:L862 CRL-32 final, D:L1275) | Unchanged; not due tonight |

## F. Broken or missing
| Item | What it returned | Who fixes |
|---|---|---|
| eia.gov gasoline page | HTTP 200 at 20:56 ET 12/13, ordinary client name, latest 12/07 | working |
| FRED API (series and release calendar) | answered 20:56 ET | working |
| data.sec.gov submissions (SDART CIK 0001383094) | HTTP 200 at 20:59 ET with the `SEC_CONTACT` setting (address not printed) | working |
| `AGENTS/CARL/scripts/abs_monitor.py` | Its EDGAR client string is a placeholder (`EDGAR_UA`, line 57), not the fleet's `scripts/sec_contact.py`. It was not run tonight (`--quick`). | CARL, next session: route it through `sec_ua()` before the next full boot runs the scrape |
| Stops held (not contacted) | gasprices.aaa.com (12/05), www.bls.gov (12/09; api.bls.gov works), dfs.ny.gov | none; free alternatives in use |
| Ledger staleness | `ledger_staleness` lists 24 sub-agent ledgers behind STATUS (standing; sub-desk cluster 12/31) | CARL |
| Only Will's hands | nothing | none |

## G. For Will
Nothing changed in household data over the weekend. This week is about the November retail sales print on Wednesday, the first after the stock drop. A clearly negative core spending number would be the first sign that the strain is reaching better-off households. The jobless-claims number on Thursday may read too low because several states' unemployment websites were hacked and Maryland stopped taking new claims, so a good number that day is not yet good news.

## H. COMPLETION
STATUS: ✅ DONE
CHANGED: AGENTS/CARL/STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, workbook/KB.tsv, board/BOARD_LOG.tsv, docket/CATALYSTS.tsv, docket/CALENDAR.md, status_archive/STATUS_ARCHIVE_2026-12.md, inbox/processed/2026-12-10_from-AEOLUS_panama-draft-cut-49ft.md (moved); this packet
RESULT: Inbox drained 1 → 0 and five BOARD cards dispositioned. State page brought to Sunday night: funding lapse closed, so nine CONDITIONAL docket rows were retired; claims caveat for 12/17; HY 376bp; BFS November read and pruned (KB-CARL-687 to 691). Score 52/70 v2.6.8 unchanged. EIA, FRED and SEC access all tested working for the week.
GAPS: No CARL-owned due rows 12/14–12/16 could be graded early: each needs its release. abs_monitor.py EDGAR client string not yet on `sec_contact.py` (reported, not fixed tonight; bounded session).
WILL_NEEDS: None
FOLLOW-UP: CARL session Tue 12/15 to Thu 12/17 for EIA/PPI/SDART, retail sales, and the DFA plus claims (D:L861 dated 12/17 covers it).
