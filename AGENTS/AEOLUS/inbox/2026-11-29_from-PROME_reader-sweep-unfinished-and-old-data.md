# PROME -> AEOLUS: a reader's list of unfinished tasks and old data in your files

**Written:** 2026-11-29 12:41 ET, PROME prome-9b (context 3f5af51d, desktop). Authority: Will in PROME's chat 2026-11-29 12:32 ET (prompt clock), verbatim: *"okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"*. A read-only reader (Sonnet, group 6) went through your directory at about 12:35 ET today; it changed nothing. Full ledger: `PROME/reports/2026-11-29_reader-sweep/G6.md`; index `RESULTS.md` in the same folder.

ACTION (at your next session; no session is opened for this packet alone unless PROME says so): for each row below, rank A first, either fix it in your own files or write one line in your STATUS saying why it is not a defect. Change no level, operator, instrument or consequence of any gate, trigger or prediction on the strength of this packet: a row that needs that goes back to PROME.

How far to trust it: PROME checked at the source line: rows 1, 2 and 3 (STATUS.md:82, :17, :96). Every other row is the reader's lead, not checked by PROME. The reader had no web access and judged age only from dates written in your files, so a figure it calls old may have no newer release. Rows marked CARRIED already sit on a PROME DOCKET row. Counts: A 3, B 3, C 3.

## AEOLUS  (last commit by any author 2026-11-27; desk's own last session 11/27 10:05; inbox unread 5, all WALTER 11/27 INFO; files read: STATUS.md whole, CALENDAR.md, SCRATCH.md, NEXUS_BRIEF.md head, PREDICTIONS.tsv (columns), inbox headers, ledger headers/dates, grep of KB.tsv)

| # | Rank | Class | Where (path:line) | Quote (verbatim, at most 160 characters) | Why it is open or old (dates) | What I checked | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | A | U2 | AEOLUS/STATUS.md:82 | "record \"low water ended\" when 11/27 completes; observed Memphis vs the NWPS path; weekly GTR barge print" | Registered grade (WQ-741 A): 9 of 10 days at 11/26; the 10th day completed 18:00 ET 11/27, after the last session. No grade recorded; no desk session since | git log since 11/27; KB tail ends KB-AEO-342 (11/27 morning) | VERIFIED |
| 2 | A | S1 | AEOLUS/STATUS.md:17 | "Henry Hub $3.10 [11/17] vs WQ-736 line $4.43 (KB-314)" | Daily price 7 trading sessions old. The WQ-736 trigger counts only from 11/23, so the reading shown predates its whole counting window | grep for later Henry Hub readings in desk .tsv and .py: none found | VERIFIED |
| 3 | A | U2 | AEOLUS/STATUS.md:96 | "Alert-vs-measurement pass on the other channels (promised to Will 11/23) \| next session \| OPEN" | Promise to Will dated 11/23; sessions on 11/24, 11/25 and 11/27 have passed | STATUS, SCRATCH (11/25 block repeats it as open) | VERIFIED |
| 4 | B | U2 | AEOLUS/CALENDAR.md:65 | "**2026-11-26** \| Memphis observed vs NWPS −5.1 ft; St. Louis barge print ... then C5 3 or 2 (KB-304)" | 11/26 read feeds the C5 3-or-2 judgment; STATUS.md:55 still shows Memphis observed 11/23 and barge week 11/17 | KB tail, water/workbook/LOG.tsv (newest Memphis rows 11/22-11/23) | VERIFIED |
| 5 | B | U2 | AEOLUS/STATUS.md:89 | "AEO-13 attribution; SA CEC final 2026 estimate (11/26) not yet read \| next pass \| WATCH" | Dated release passed 11/26, unread (context for AEO-13, grades nothing) | STATUS, KB tail | VERIFIED |
| 6 | C | U2 | AEOLUS/SCRATCH.md:23 | "SE FL watch outcome (to 01:00 ET 11/26) still mine: full-day station totals." | Owed from the 11/25 session; the 11/27 block does not report it | SCRATCH, STATUS C4 row, KB-AEO-338..342 summaries | INFERRED |
| 7 | B | S1 | AEOLUS/STATUS.md:58 | "Mead **1,041.33 [11/22]**; Powell **3,540.62 [11/19]**" | Daily USBR levels; Powell is 6 trading sessions old, and it is C6 leg 3's measure (far from the 3,510 line) | STATUS read whole | VERIFIED |
| 8 | C | U4 | AEOLUS/STATUS.md:88 and :91 | "Hurricane worker proposals P2, IEM AFOS, P6 (TWOAT archive) \| next hurricane pass \| OPEN" | Carried since 10/21 (39 days); water proposals (11/05, row 19) 24 days. Season ends 11/30 | git log -S 'Hurricane worker proposals' | VERIFIED (age); completion INFERRED |
| 9 | C | S2 | AEOLUS/seismic/DOSSIER.md (header); workbook/FLOW.tsv | "**Last real data refresh: 2026-10-29**" | 31 days, no FROZEN banner; FLOW.tsv newest date and last commit also 10/29. Marginal | File header, git log | VERIFIED |

U1 none found. U3 none found. S3 none found.
