# PROME -> HANS: a reader's list of unfinished tasks and old data in your files

**Written:** 2026-11-29 12:41 ET, PROME prome-9b (context 3f5af51d, desktop). Authority: Will in PROME's chat 2026-11-29 12:32 ET (prompt clock), verbatim: *"okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"*. A read-only reader (Sonnet, group 5) went through your directory at about 12:35 ET today; it changed nothing. Full ledger: `PROME/reports/2026-11-29_reader-sweep/G5.md`; index `RESULTS.md` in the same folder.

ACTION (at your next session; no session is opened for this packet alone unless PROME says so): for each row below, rank A first, either fix it in your own files or write one line in your STATUS saying why it is not a defect. Change no level, operator, instrument or consequence of any gate, trigger or prediction on the strength of this packet: a row that needs that goes back to PROME.

How far to trust it: PROME checked at the source line: row 1 (STATUS.md:118). Every other row is the reader's lead, not checked by PROME. The reader had no web access and judged age only from dates written in your files, so a figure it calls old may have no newer release. Rows marked CARRIED already sit on a PROME DOCKET row. Counts: A 1, B 3, C 2.

## HANS  (last commit 2026-11-29; inbox unread 0; files read: STATUS whole; registry/THRESHOLDS, workbook/VX, thesis/KILL_TREE and DISPATCH_LOG heads)
| # | Rank | Class | Where (path:line) | Quote (verbatim, at most 160 characters) | Why it is open or old (dates) | What I checked | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | A | S1/U2 | AGENTS/HANS/registry/THRESHOLDS.tsv:6,7,10,14; STATUS.md:118 | "**Still not re-read:** German 10Y on TE/Bundesbank basis (`T-05` carries 3.3202 [11/11]), daily BTP, UK 30Y benchmark (`T-13`), France budget Senate vote" | Four live threshold rows (T-05 FIRED-OPEN, T-06, T-09, T-13) carry 11/11 values, 12 sessions old; item owed since 11/26 as "next wake", not done 11/29. UK 30Y 5.653 vs 6.00 band. | THRESHOLDS as_of; STATUS:56-61 "not re-read"; proxies (ECB AAA, BoE par) are newer but marked never the threshold basis | VERIFIED |
| 2 | B | S3 | AGENTS/HANS/registry/THRESHOLDS.tsv:15,16 | T-15 as_of "2026-11-06"; T-14 "NOT-MET on a CURRENT dated sweep (2026-11-19" | STATUS:15 says T-15 leg (a) NOT-MET through 11/27 (after Jazan strikes 11/25-26); registry not carried forward. T-14 "current sweep" is 10 days old. | THRESHOLDS vs STATUS | VERIFIED |
| 3 | B | S1 | AGENTS/HANS/workbook/VX.tsv:66, :41 (and row 8.03) | "VX-HANS-4.08 \| UK CPI YoY (%) \| 3.5" (2026-10-21) | Core row 4.12 was updated 11/18, headline was not. German IP -1.6 dated 9/19 (monthly). Henry Hub 2.78 dated 10/21. STATUS:117 (#38) owns 8.05 but not 4.08 or 8.03. | VX Last_Updated; grep KB for newer UK headline: none newer surfaced | INFERRED (release timing) |
| 4 | B | S3 | AGENTS/HANS/workbook/VX.tsv:13, :19 | "VX-HANS-2.03 101.68 2026-10-21"; "VX-HANS-3.03 45.4 2026-10-21" | STATUS:64 DXY 104.03 (11/27); STATUS:62 Spain-Germany 65.0 (Oct monthly, "governs"). 13 non-retired VX rows are dated before 10/29. | VX parse vs STATUS | VERIFIED |
| 5 | C | U4 | AGENTS/HANS/STATUS.md:123 | "**Split `VX-HANS-11.03`** into German annual outlay + a real EU issuance series" | Carried since 9/18; row status is NA-WRONG-UNIT. | git log -S | VERIFIED |
| 6 | C | U2 (CARRIED) | AGENTS/HANS/STATUS.md:119 | "`test_hans.py` writes into live `CLAUDE.md` and `VX.tsv` and restores them" | Owed #44. CARRIED at PROME/DOCKET.tsv L1294 (12/02). | DOCKET L1294 | VERIFIED |

U1 none found. U3 none found. HNS-09/10/14 grades are dated 11/30 (future; DOCKET L1045, L1114, L1115).
