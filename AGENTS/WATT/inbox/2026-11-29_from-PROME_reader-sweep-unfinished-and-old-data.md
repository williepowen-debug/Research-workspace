# PROME -> WATT: a reader's list of unfinished tasks and old data in your files

**Written:** 2026-11-29 12:41 ET, PROME prome-9b (context 3f5af51d, desktop). Authority: Will in PROME's chat 2026-11-29 12:32 ET (prompt clock), verbatim: *"okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"*. A read-only reader (Sonnet, group 7) went through your directory at about 12:35 ET today; it changed nothing. Full ledger: `PROME/reports/2026-11-29_reader-sweep/G7.md`; index `RESULTS.md` in the same folder.

ACTION (at your next session; no session is opened for this packet alone unless PROME says so): for each row below, rank A first, either fix it in your own files or write one line in your STATUS saying why it is not a defect. Change no level, operator, instrument or consequence of any gate, trigger or prediction on the strength of this packet: a row that needs that goes back to PROME.

How far to trust it: PROME checked none of these rows at the source; each is the reader's lead. The reader had no web access and judged age only from dates written in your files, so a figure it calls old may have no newer release. Rows marked CARRIED already sit on a PROME DOCKET row. Counts: A 0, B 2, C 2.

## WATT  (last commit 2026-11-29; inbox unread 0; files read: STATUS.md whole, SCRATCH.md head, TRADE.md, THESIS.md grep, KILL_MEMO/NEXUS heads, workbook/PREDICTIONS, VX, FLOW, KB tail; no docket/ dir)
| # | Rank | Class | Where (path:line) | Quote (verbatim, at most 160 characters) | Why it is open or old (dates) | What I checked | Confidence |
|---|---|---|---|---|---|---|---|
| W1 | B | U2 | WATT/STATUS.md:88 | "Wagner to November 17, 202-26-40 to November 20; read renewals after each date, WATT ... Wagner renewal not yet read" | Both dates passed; sessions ran 11/19, 11/25, 11/29. Last DOE index read recorded 11/14 (STATUS.md:3). SCRATCH.md:16 still lists both under "Remaining". | grep KB.tsv for Wagner / 202-26-40: nothing after KB-216 (11/14); git log since 11/17 | VERIFIED |
| W2 | B | S3 | WATT/TRADE.md:12 vs STATUS.md:14 | TRADE: "+$31.15/MWh HR7 window proxy using October 30–November 4 power and November 5 gas" | STATUS and VX carry +$48.43 (Nov 8-13 power, Nov 13 gas). TRADE "Evidence reviewed: November 5". | VX.tsv P4 | VERIFIED |
| W3 | C | S1 (CARRIED, PROME/DOCKET.tsv:1161) | WATT/STATUS.md:14, :72-73 | "November 14 11:00 to now: price UNKNOWN (DM2 401)" ; P4 "Positive +$48.43 window proxy November 8–13" | P1 price tape and P4 spread are more than 5 sessions old; weekly coverage 11/21 and 11/28 MISSED. Cause stated: PJM key refused since 11/16 (WILL_QUEUE 695, operator's action). WATT-13 (12/02) cannot be graded without it. | DOCKET L1161 PENDING; WILL_QUEUE row 695 | VERIFIED |
| W4 | C | S3 | WATT/THESIS.md:3, :40 | "Last evidence refresh: 2026-10-20 ... Operational tape cutoff remains October 20" ; "EL26-67 responses 11/16 with section 205 proviso" | Stage table predates the 11/16 filings and the 11/29 WATT-09 HIT. File itself says STATUS wins. | grep THESIS for WATT-09 / EL26-67 | VERIFIED |

U1 none found. U3 none found. U4 none found (STATUS.md:96 "retained open work" list is undated; I did not date each entry). S2 none found.
