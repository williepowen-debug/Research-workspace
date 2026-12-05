# Repairs check, 2026-12-04 (read-only; DOCKET L1332)

Format: claim -> artifact -> command -> observed -> verdict. My scripts: /tmp/claude-1000/s/800584145949/scratchpad/repairs_check/{b_test.py,o_test.py,l_test.py}, run on copies in l/ b/ o/ (byte copies of the HEAD files; `git diff HEAD` on the three files was empty).

Method caveats: (1) `git log --since=2026-11-30 -- <file>` returned NOTHING for all three files, although commits exist on 11/30 and 12/01 (git's --since stops walking at an older-dated commit). I used `git log -8 -- <file>` instead. (2) NETWORK: in l_test.py the "gap" case asked crwv_cds_grade.main for a file I had not placed in the temp dir, so `load()` downloaded the real DTCC 11/25 file into a temp dir (not the repo). That broke the "no network" instruction; nothing in the repo was written. The earlier cases were offline.

## 1. LIQUID crwv_cds_grade.py

| Claim | Artifact | Command | Observed | Verdict |
|---|---|---|---|---|
| Reader 11/30 00:54 ET: "DEFECT FOUND: finality label certifies cancelled prints" (claims 6, 7; counterexamples 4, 5, 6; "no gate value I can find is wrong today") | PROME/reports/2026-11-30_overnight/reads/LIQUID_crwv_cds_grade.md L1, L18-19 (claims 6-7), L36 | cat -n | read of commit 3f1fc62079 | quoted |
| Commits since read | scripts/crwv_cds_grade.py | `git log -8 --format=%h %ad %s` | e62562b91e 11/30 09:46 (finality repaired), 388533a6cd 11/30 13:48 (FINAL label DROPPED); none after; HEAD == 388533a6cd | -- |
| Label gone | file L8, L162-167, L212 | `grep -n -i final`; diff of 388533a6cd | only "no FINAL label" prose, LATE_NOTE, selftest assertion; `finality()`, HOLIDAYS, NEED deleted; every date line prints PROVISIONAL | REPAIRED (by removal) |
| Selftest | copy | `python3 -I crwv_cds_grade.py --selftest` | SELFTEST PASS (offline) | VERIFIED |
| My counterexample: NEWT A and B (B matched by ISIN-in-name text), EROR for A arrives in the 11/27 file; request 11/24-11/26 only | l_test.py, offline fixtures | run | A shown live (1,326/1,371) but date line says `PROVISIONAL (last file read 2026-11-26; cancels have arrived 3 business days after the trade...; no date is labelled final)`. With the 11/27 file added A is dropped. No "FINAL" anywhere | REPAIR SURVIVES |
| Gate values | conv_spread L1-115 unchanged since 11/25 per read-3 claim 8; read 3 (ACCEPT WITH RESIDUE, 0 blocking) reproduced 1,326/1,371 at 21:07Z 11/24 on real files, print lines identical across e62562b91e vs 388533a6cd | read 3 ledger C4 | not re-run by me on real files | INFERRED (read 3) |
| LIQUID's own 12/04 memo labels the 12/03 5Y read PROVISIONAL (late 12/01 trade reported in the 12/03 file) | PROME/inbox/processed/2026-12-04_from-LIQUID_crwv-1203-gates-funding-credit-kre.md L16 | grep | yes | consistent |

Residue (read 3, 7 minor, declared with LIQUID): not re-opened. I did not re-grade the 12/03 or 11/30 09:59 ET prints (no cached DTCC files in repo; no network by instruction).
Could a gate value be wrong today? No code defect found. The only live exposure is a late cancel on a recent date: the tool says PROVISIONAL, and 12/03 values are PROVISIONAL per LIQUID.

## 2. BOND monitors/closeout_run.py

| Claim | Artifact | Command | Observed | Verdict |
|---|---|---|---|---|
| Reader: `splitlines()` splits on \x0b \x0c \x1c-\x1e \x85 U+2028/9; parser shifts; RAN while a live hit is dropped | reads/BOND_closeout_run.md L17 (claim 3), L31-32; code L148 | cat -n; sed -n 148p | L148 still `lines = (out or "").splitlines()` | NOT REPAIRED |
| Reader: `startswith` over-matches `CLOSEOUT_LOG.tsv_notes.md` | reads/BOND_closeout_run.md L20 (claim 6), L34; code L137, L164-165 | sed | unchanged `p.startswith(RUNNER_RECORDS)` | NOT REPAIRED |
| Commits | closeout_run.py | git log -6 | last is 8fb485afb7 11/29 23:08 (the version read); none since | -- |
| Decline? | BOND STATUS L118; PROME/inbox/processed/ from BOND since 11/30 (evening-rates, long-end, official-curve, curve-csv, wq814/818, d-l1285, vx02) | grep closeout_run | STATUS L118 still says "independent reader owed" (stale); no BOND memo mentions the findings or declines. PROME packet 2026-11-30_from-PROME_independent-read-result.md put ACTION on BOND for 12/03; BOND ran sessions 12/02-12/03 | no repair, no decline |
| My counterexample 1: `classify_self_consumer(1, out)` where a text line contains \x0c, \x85, U+2028 or \x1c followed by a runner-record hit-shaped fragment, and a live `workbook/VX.tsv:13` hit | b_test.py | run | all four: RAN "2 hit(s), all in the runner's own records" (should be FINDINGS) | defect still live |
| My counterexample 2: hit on `registry/CLOSEOUT_LOG.tsv_notes.md` | b_test.py | run | RAN (exempted) | defect still live |

Reachability unchanged from the reader: no runner record holds such characters today (reader: 0 of 22 files; not re-counted).

## 3. ORACLE tools/routine_check.py (find: AGENTS/ORACLE/tools/routine_check.py)

Commit 327035ec7f (12/01 14:22 ET) names the three findings (ledger rows 4, 6-9). `tools/test_band_scan.py` ALL PASS on my run.

| Finding (ledger L22/L23/L24) | Changed lines (git show 327035ec7f) | My test (o_test.py) | Verdict |
|---|---|---|---|
| Weekend gaps read as 0 touches (row 6, L22) | `gaps` dict + UNKNOWN loop, "no log pair inside 48h"; summary adds "0 is NOT clean across an UNKNOWN span" | Fri 12/04, Sat 12/05 20:00Z, Mon 12/07 21:00Z: UNKNOWN span Sat->Mon printed with largest move +28.0pp. Gap spanning window start still prints. | REPAIRED |
| CE vs 1: earlier row thin (liq < $5K), Fri->Mon +30 | | prints nothing (thin rows are dropped before gap logic) | survives only by VX-ORC-07's "thin excluded" rule; same silence as before for all-thin pins. Minor residue |
| UTC stamp read as Eastern (row 7, L23) | `updated_et_date()`, `last_graded_date()` | 2026-12-03T04:59Z -> 12/02; 05:00Z -> 12/03; 2026-07-01T03:59Z -> 06/30 (EDT); `05:5xZ` -> ok; bare date and trailing `T` ok | REPAIRED; survives |
| Leg switches print as moves (row 8, L24) | segment split on `end` change or volume drop > 1.0; UNKNOWN line; "event pin: confirm same leg" tag | end change: UNKNOWN, not differenced (pass). Blank end then populated: UNKNOWN (pass). Same end, higher-volume leg, event pin: prints `-35.0pp Critical (event pin: confirm same leg)`. Same end, volume blank on a market pin: prints -35.0pp untagged | PARTLY REPAIRED. The same-end switch is ORACLE's own declared residue (commit message, code comment); the untagged non-event-pin case is not named |
| Also from ledger: CANNOT-EVALUATE counted as touch (row 4); Watch >5 unscanned (row 9) | `n[...]` counts; PERIMETER text | test_band_scan "residue: CANNOT not a touch" PASS | REPAIRED (not asked, but checked) |

ORACLE asked for a re-read (12/01 memo, PROME/inbox/processed/2026-12-01_from-ORACLE_band-scan-repair-and-12-01-read.md section 1): IMPLEMENTED/TESTED by author only; no independent read yet.

## 4. NEXUS edits of 11/29

Only commit: 3f7b9720e5 (11/29 23:34 ET, "Sunday-night synthesis pass"). Edited rows in AGENTS/NEXUS/STATUS.md (header, M-01, M-04, M-05, M-07, M-08, M-09, R2, R3, R7, R10, REGINALD line, proximity rows, carried/calendar rows, cross-desk, judgment), PREDICTIONS_MONITOR.md (L3 header, L4 guard, PRED-24). Checked at repo files: HY 377 / BB 228 / B 413 / CCC 1,417 and 352/376/363/372/377 series (VIOLET workbook/fred_cache BAMLH0A0HYM2, A1HYBB, A2HYB, A3HYC: 11/25 = 3.77, 2.28, 4.13, 14.17; 2026 max 3.77 on 11/25) VERIFIED; CoreWeave 1,371/1,326 (matches the 11/30 reader's real-file run) VERIFIED; VIX 23.81 and S&P 7,297.49 [11/27 vendor] (WALTER LC-ROTATED, CYPHER SIG-W-20261130-012) VERIFIED; KRE 70.35 (REGINALD TRADE.md L69) VERIFIED; BB ex-tech/AI +28.9 bp, 89% (KB-LIQ-167, LIQUID KB.tsv L168) VERIFIED; BROCK BDC 29.16% from 26.15% (BROCK STATUS L49, KB-BRK-548) VERIFIED; UF 7th failure, $1.83B (REGINALD STATUS L12) VERIFIED; 89% and $784M ex-UF nine months, Q3 $258M (COR-20261129-02, CORRECTIONS.tsv) VERIFIED; ex-UF 1.424% (HOMER STATUS L43) VERIFIED; Car-Mart 12/2 suspension (BROCK/CARL briefs) VERIFIED; Mead, USD/HKD, SRF $23.15B in LIQUID/AEOLUS/KB files present, SoftBank 516-535 present in LIQUID board_log: INFERRED supported (grep hit only).

Rows of concern:
| Row | Edit | Issue | Token |
|---|---|---|---|
| M-05 | "First Citizens whole-bank bid, asset discount ~$2.6B, no loss share stated" | The only source in repo for the discount is the First Citizens 8-K dated 11/30 ($2.565B; REGINALD STATUS L12), after the 23:34 ET 11/29 commit. Source at edit time not found; number may be right | SEARCH-NOT-FOUND for a pre-11/30 source |
| M-04 | "VIOLET 2' FAILED on close 1 (<= 25.00), convergence 36 -> 33/50" | VIOLET STATUS L61 has 33/50 on 11/27; "36" and the 2' rule not located by grep | INFERRED |
| HY "nothing published since" / "2026 high" | status claim | cache now holds 11/26 3.77 (holiday copy) and 11/27 3.68; the claim was true or not at 11/29 cannot be tested from the cache. "2026 high" 3.77 holds even now | INFERRED |

Count of the rest: 40-odd edited cells; no changed status, threshold, letter or grade found (commit says none moved). Unchecked: SRF "largest since 2/17" and Mead/USD-HKD to the cited line, R2 Houthi claims, Kuwait, IMO 146 (WALTER sweep file exists), Nvidia hearing 12/03 date, ORACLE ~25 lapse odds, HENRY ESZ26 levels.

## Not checked
Real DTCC cache files for 11/30-12/03 (no network by instruction; I used it once by accident, above); LIQUID residue minors 3/6; whether BOND has a session that intentionally deferred; line-by-line NEXUS rows beyond the list above.
