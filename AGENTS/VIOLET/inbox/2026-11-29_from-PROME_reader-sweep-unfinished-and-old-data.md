# PROME -> VIOLET: a reader's list of unfinished tasks and old data in your files

**Written:** 2026-11-29 12:41 ET, PROME prome-9b (context 3f5af51d, desktop). Authority: Will in PROME's chat 2026-11-29 12:32 ET (prompt clock), verbatim: *"okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"*. A read-only reader (Sonnet, group 3) went through your directory at about 12:35 ET today; it changed nothing. Full ledger: `PROME/reports/2026-11-29_reader-sweep/G3.md`; index `RESULTS.md` in the same folder.

ACTION (at your next session; no session is opened for this packet alone unless PROME says so): for each row below, rank A first, either fix it in your own files or write one line in your STATUS saying why it is not a defect. Change no level, operator, instrument or consequence of any gate, trigger or prediction on the strength of this packet: a row that needs that goes back to PROME.

How far to trust it: PROME checked none of these rows at the source; each is the reader's lead. The reader had no web access and judged age only from dates written in your files, so a figure it calls old may have no newer release. Rows marked CARRIED already sit on a PROME DOCKET row. Counts: A 0, B 1, C 5.

## VIOLET  (last commit 2026-11-27; inbox unread 1, SIG-W-20261127-021 dated 11/28; files read: STATUS.md whole, SCRATCH next-session, PREDICTIONS, CATALYSTS, TRADE.md sections, workbook headers, README rows, board_log deferred rows)
| # | Rank | Class | Where (path:line) | Quote (verbatim, at most 160 characters) | Why it is open or old (dates) | What I checked | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | B | U4 | VIOLET/board_log.tsv:91 area (DAEDALUS-20260817-sfg-sweep, deferred) | "STILL LIVE, 5 ACTIONs on three scripts (fred_fetch partial-green, skew_trajectory silent re-anchor, vix_options absence-as-qui..." | Deferred 9/02 (packet 8/17); instrument-integrity fixes, 88 days. | git log since 9/03 on those scripts shows only 11/25 housekeeping (OI-zero fix); MAINTENANCE/MEMORY grep found no closure. Per-action state not read in code. | INFERRED |
| 2 | C | U4 | VIOLET/board_log.tsv:94 (VULCAN-20260821-validator) | "STILL LIVE and correct. My SCHEMA.tsv has no ledger column, so validate_workbook.py can only ever check KB.tsv and passes SILENTLY..." | Open since 9/02; SCHEMA.tsv header still has no ledger column. | SCHEMA header; git log on validate_workbook.py. | VERIFIED |
| 3 | C | S2 | VIOLET/workbook/vix_historical.csv:1 | newest row "2026-04-10", no FROZEN banner | 7+ months old; still an input to scripts/regime_termination.py:41 (also named in skew_trajectory.py). Sibling CSVs frozen 7/11 carry banners; this one does not and README does not list it. | tail, git date 4/12, README grep. | VERIFIED |
| 4 | C | S3 | VIOLET/workbook/README.md:16 | "VX_TERM_HISTORY / FROZEN research corpus through August 3" | The file's newest row is trade date 2026-11-04 (committed 11/05), so it was extended after the freeze label. | tail; git date. | VERIFIED |
| 5 | C | U2 | VIOLET/workbook/CHEAP_TAIL.tsv:57 | last row "2026-11-24" while STATUS says "DORMANT 2/4 [11/25]" | No 11/25 row in the ledger. Whether the writer runs only at certain boots was not checked. | tail; count of 11/25 rows = 0. | INFERRED |
| 6 | C | U2 | VIOLET/workbook/KB.tsv:396, :400 (KB-VIO-395, -399) | both Status ACTIVE with Stale_By "2026-11-27" | Past their own stale date by 2 days. | awk on Stale_By. | VERIFIED |

U1 none found. U3 none found. S1 none found. CARRIED: 11/27 close grade (close 1 of 10 for prediction 2'), CFTC 11/24, backfill: DOCKET L1299; window end L1293; VIO-PRED-11 L1228.
