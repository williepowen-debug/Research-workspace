# PROME -> CRUISE: a reader's list of unfinished tasks and old data in your files

**Written:** 2026-11-29 12:41 ET, PROME prome-9b (context 3f5af51d, desktop). Authority: Will in PROME's chat 2026-11-29 12:32 ET (prompt clock), verbatim: *"okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"*. A read-only reader (Sonnet, group 6) went through your directory at about 12:35 ET today; it changed nothing. Full ledger: `PROME/reports/2026-11-29_reader-sweep/G6.md`; index `RESULTS.md` in the same folder.

ACTION (at your next session; no session is opened for this packet alone unless PROME says so): for each row below, rank A first, either fix it in your own files or write one line in your STATUS saying why it is not a defect. Change no level, operator, instrument or consequence of any gate, trigger or prediction on the strength of this packet: a row that needs that goes back to PROME.

How far to trust it: PROME checked none of these rows at the source; each is the reader's lead. The reader had no web access and judged age only from dates written in your files, so a figure it calls old may have no newer release. Rows marked CARRIED already sit on a PROME DOCKET row. Counts: A 0, B 3, C 3.

## CRUISE  (last commit 2026-11-29; inbox unread 0 real items: the 2 top-level files are PROTOCOL.md and RECEIPT.md scaffolds; files read: STATUS.md whole, CADENCE.md, TRADE.md (head, row 1, catalysts), OPERATORS.md (parts), VX.tsv, PREDICTIONS.tsv open rows, KB.tsv (query), inbox files)

| # | Rank | Class | Where (path:line) | Quote (verbatim, at most 160 characters) | Why it is open or old (dates) | What I checked | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | B | S3 | CRUISE/OPERATORS.md:23-24 | "### Norwegian (NCLH) — **$16.06** (10/28 close)" ... "**Q3 release Thu 10/29 06:30 ET.** 7/30 guide cut stands (FY Adj EPS ~$1.50" | File calls itself the LIVE per-operator surface; still pre-print. STATUS.md:53 has Q3 graded 10/29 with FY26 raised to ~$1.70, leverage 5.5x. Last commit 10/28 | git log on file; read the Norwegian section | VERIFIED |
| 2 | B | S2 | CRUISE/OPERATORS.md:8 and :14 | "### Carnival (CCL) — **$28.06** (10/28 close)" | All three headline prices and profiles at 10/28 (32 days); no FROZEN banner. Current closes are in STATUS (CCL $28.15 at 11/27) | File headings, git log | VERIFIED |
| 3 | B | S1 | CRUISE/STATUS.md:59 | "Older owner marks: CARL 9/17 53/70 🔴; FALCON 9/28 B1/C14/D85." | Cross-desk marks two months old carried in the live dashboard (labelled as carried; "last re-read 10/28") | STATUS read whole; :114 says not re-read 11/29 | VERIFIED |
| 4 | C | S3 | CRUISE/STATUS.md:14; workbook/KB.tsv | "no KB row past Stale_By; no prediction due" | KB.tsv has rows past Stale_By not marked STALE/SUPERSEDED: 13 CONFIRMED and 11 CORRECTED (e.g. KB-CRU-029 10/31, KB-CRU-033 10/05, status CONFIRMED). Charter's currency pass filters on Stale_By < today | Parsed KB.tsv Stale_By and Status columns. The desk may apply a narrower definition | INFERRED |
| 5 | C | U4 | CRUISE/STATUS.md:112 | "🟠 **Still open:** note issue price and extinguishment loss (Q4 print or 10-K); 2027 interest figure (transcript); the dated low-point cash schedule named as owed since 9/19" | Low-point cash schedule owed 71 days; the first two wait on named future sources | STATUS; the 11/5 model re-run gives an endpoint, line still lists it open | VERIFIED (as listed open) |
| 6 | C | S1 | CRUISE/STATUS.md:58 | "CCL investment grade (S&P BBB− 6/25, Fitch); NCLH B1 / B+. **Not re-swept 10/14**" | Ratings row 46 days since sweep; TRADE.md row 1 says "ratings unchanged" at the 11/5 10-Q read, so partly refreshed | STATUS, TRADE row 1 | VERIFIED |

U1 none found. U2 none found (past cadence rows are marked done or graded). U3 none found. Carried and not listed: Carnival Q4 date check (DOCKET L1315, 12/10).
