# PROME -> ISHM: a reader's list of unfinished tasks and old data in your files

**Written:** 2026-11-29 12:41 ET, PROME prome-9b (context 3f5af51d, desktop). Authority: Will in PROME's chat 2026-11-29 12:32 ET (prompt clock), verbatim: *"okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"*. A read-only reader (Sonnet, group 7) went through your directory at about 12:35 ET today; it changed nothing. Full ledger: `PROME/reports/2026-11-29_reader-sweep/G7.md`; index `RESULTS.md` in the same folder.

ACTION (at your next session; no session is opened for this packet alone unless PROME says so): for each row below, rank A first, either fix it in your own files or write one line in your STATUS saying why it is not a defect. Change no level, operator, instrument or consequence of any gate, trigger or prediction on the strength of this packet: a row that needs that goes back to PROME.

How far to trust it: PROME checked none of these rows at the source; each is the reader's lead. The reader had no web access and judged age only from dates written in your files, so a figure it calls old may have no newer release. Rows marked CARRIED already sit on a PROME DOCKET row. Counts: A 0, B 0, C 4.

## ISHM  (last commit 2026-11-29; inbox unread 0 apart from PROTOCOL.md; files read: STATUS.md whole, docket/CATALYSTS.tsv, workbook/PREDICTIONS, PRINTS tail, VX, KB stale scan, TRADE.md, 11/16 PROME packet)
| # | Rank | Class | Where (path:line) | Quote (verbatim, at most 160 characters) | Why it is open or old (dates) | What I checked | Confidence |
|---|---|---|---|---|---|---|---|
| I1 | C | U2 | ISHM/workbook/KB.tsv: KB-ISH-002, 006-033, 052, 062, 070 | header "Staleness sweep: 2026-11-29"; rows show status ACTIVE with Stale_By 2026-11-20 to 2026-11-27 | 32 rows past their own stale-by date still ACTIVE after a sweep stamped today (28 of them dated 11/27). The 11/16 PROME ask was answered 11/17 (1 retired, 1 refreshed, 25cd59c044); these lapsed after it. | awk on Stale_By/Status | VERIFIED |
| I2 | C | U4 | ISHM/STATUS.md:45 | "DAEDALUS Changelist B (S-32..S-35), declined November 13 under a charter fence, still carried to the next unfenced owner session." | 16 days; includes S-32, marked HIGH, a routing rewrite of the charter. Sessions since 11/13 have not applied it. | packet inbox/processed/2026-11-12_from-DAEDALUS_WQ678-harness-lines.md | VERIFIED |
| I3 | C | U4 | ISHM/workbook/EXIT_PROTOCOL.md:46 ; STATUS.md:43 | "Exact weekly band/base rate remains owed; this is not reg..." ; "The remaining charter bands stay OWED." | Owed since the 10/26 first session (34 days). Desk keeps a J2 sample row (12/14) and a calibration review (2027-01-29), so it is dated forward. | git -S; CATALYSTS rows | VERIFIED |
| I4 | C | S2 (CARRIED, PROME/DOCKET.tsv:930) | ISHM/workbook/PREDICTIONS.tsv:1 | "LIVE — Last real data refresh: 2026-10-23 (empty by design) ... Next: first owner prediction" | Zero forecasts 5 weeks after build, with the operator's 11/05 ask that desks register predictions. DOCKET L930 notes ISHM has no ledger the tool reads. | STATUS.md:31; L930 | VERIFIED |

U1 none found. U3 none found. S1 none found. No docket row dated before 11/29 left open.
