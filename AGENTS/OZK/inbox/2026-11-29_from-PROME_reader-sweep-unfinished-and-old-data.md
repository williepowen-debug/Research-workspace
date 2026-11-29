# PROME -> OZK: a reader's list of unfinished tasks and old data in your files

**Written:** 2026-11-29 12:41 ET, PROME prome-9b (context 3f5af51d, desktop). Authority: Will in PROME's chat 2026-11-29 12:32 ET (prompt clock), verbatim: *"okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"*. A read-only reader (Sonnet, group 1) went through your directory at about 12:35 ET today; it changed nothing. Full ledger: `PROME/reports/2026-11-29_reader-sweep/G1.md`; index `RESULTS.md` in the same folder.

ACTION (at your next session; no session is opened for this packet alone unless PROME says so): for each row below, rank A first, either fix it in your own files or write one line in your STATUS saying why it is not a defect. Change no level, operator, instrument or consequence of any gate, trigger or prediction on the strength of this packet: a row that needs that goes back to PROME.

How far to trust it: PROME checked none of these rows at the source; each is the reader's lead. The reader had no web access and judged age only from dates written in your files, so a figure it calls old may have no newer release. Rows marked CARRIED already sit on a PROME DOCKET row. Counts: A 1, B 2, C 4.

## OZK  (last commit 2026-11-28; inbox unread 1 top-level, 2 WALTER; files read: STATUS whole; TODO, CALENDAR, MEMORY, POSITIONS, TRADE, KB, PREDICTIONS, subdomain headers in part)
| # | Rank | Class | Where (path:line) | Quote (verbatim, at most 160 characters) | Why it is open or old (dates) | What I checked | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | A | U2 | OZK/STATUS.md:11 ; OZK/POSITIONS.md:10 | "the line's 11/20 date has passed and no capture read here shows its outcome, so none is inferred" | OZK $40P Nov-20 x4 outcome unrecorded; FORGE/STATUS.md:85 still [11/18 intraday]; POSITIONS dated 10/22. Waits on a broker capture; no reminder to Will | FORGE row, DOCKET L709 (RESOLVED 10/31), L1200 pending next capture | VERIFIED |
| 2 | B | S2 | OZK/workbook/KB.tsv (header line 9; e.g. :10, :49, :169) | "KB-OZK-001 ... ACTIVE ... Stale_By 2026-04-30" | 167 of 279 rows are Status ACTIVE with Stale_By before 11/29, oldest 2026-04-15 | Script count of Stale_By/Status columns; no expiry pass found in TODO/MEMORY | VERIFIED (count); materiality per row not judged |
| 3 | B | U2 | OZK/STATUS.md:100 ; OZK/CALENDAR.md:14 | "**NEA/USRE2021-1 original ARD 10/20 passed** — repayment/extension outcome UNKNOWN (trustee report needs sign-in)" | Event 10/20, no outcome 40 days on; touches the private-credit pillar | STATUS, CALENDAR, TODO C5; no later read found | VERIFIED |
| 4 | C | S1 CARRIED | OZK/STATUS.md:6 | "**17.56M sh, 10/30/26** FINRA via Nasdaq API ... ⚠️ **11/13 and later settlements UNREAD" | Source gave no answer to honest client name 11/27; PROME/DOCKET.tsv L1237 (12/07 refusal list; STATUS says it names REGINALD's use of the host) | STATUS, DOCKET L1237 title | VERIFIED |
| 5 | C | S1 | OZK/STATUS.md:80 | "**Cross-feed (ref only — REGINALD owns):** KRE **$73.09** [11/10 close" | KRE, Treasury [11/10], HY 334 [11/09] stale; labelled "Not refreshed here"; same file's header has KRE move of 11/27 | STATUS | VERIFIED |
| 6 | C | U4 | OZK/TODO.md:35 | "**SD County Recorder — signed RaDD extension/covenants** | 10/12 403; instrument unread" | Open since 10/12 | TODO, CALENDAR | VERIFIED (open in files) |
| 7 | C | U4 | OZK/MEMORY.md:84 | "8. Owed, not urgent: KB_INDEX group counts for rows 275–278 · INSIDERS body rebuild · reserve-build re-derivation (R1) · G4 PREDICTIONS_ARCHIVE seed" | INSIDERS item dated 11/07 (git -S), 22 days; INSIDERS/STATUS body still Q1-based | MEMORY, TODO R2/G4, INSIDERS header; KB_INDEX not opened | INFERRED |

U1 none found (inbox files dated 11/27, 11/28). U3 none found (P-OZK-1/4/5 are Will-gated, not owed by desk). No OPEN prediction past resolve-by.
