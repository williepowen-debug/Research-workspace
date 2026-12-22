# FAL-11: does FALCON's 12/22 read meet the in-window search requirement? (PROME check, on Will's word)

**Written:** 2026-12-22 11:08 ET (`date`) by PROME prome-fc5 (context fc50c11d, laptop). **Asked by Will** in PROME's chat, prompt clock 11:06 ET Tue 2026-12-22, verbatim: "Check whether FALCON’s December 22 read satisfies FAL-11’s registered search requirement. If it does, retain that evidence. If it doesn’t, arrange the necessary read before the December 24 deadline. Don’t wait for the December 29 checkpoint."

**Answer: YES for the in-window dated search. The row's own grading read on 12/31 is still owed and nothing here replaces it.** This is a consumer check and a kept copy of the evidence. It is not a grade: FAL-11 is FALCON's, and its letter says it is graded only on the 12/31 read.

## The requirement

| Item | Text | Where |
|---|---|---|
| FAL-11's instrument | "the table's Date column at imo.org/en/mediacentre/hottopics/pages/middle-east-highlighted-incidents.aspx, read on 2026-12-31 late in the day ET" | `AGENTS/FALCON/thesis/PREDICTIONS.tsv` line 30 |
| FAL-11's window | 2026-11-07 to 2026-12-24 | same |
| FAL-11's grading | "Graded only on the 12/31 read, even if a stretch looks complete earlier, because the table back-fills" | same |
| The fleet rule, as Will read it on 12/22 (WILL_QUEUE 952 A) | at least one dated search inside the window, with the row's own instrument; the later grading read covers the rest of the window; the row's own search dates and evidence requirements stay | `PROME/proposals/2026-12-22_wq952-RULED.md` |

## What FALCON's committed record shows (VERIFIED at the files)

| Evidence | Text | Where |
|---|---|---|
| A dated read of the named instrument on 12/22, inside the window | "IMO table own fetch 13:12:50Z 12/22 (HTTP 200)"; "IMO: 175 incidents, 30 seafarer deaths (171 / 27 as at 17 Dec), Sunk 3"; title "the IMO table as at 21 December" | `AGENTS/FALCON/workbook/KB.tsv`, row KB-FALCON-756 (dated 2026-12-22; on origin/master) |
| The read applied to FAL-11 the same session | "FAL-11 12/18 to 12/24 cannot be an empty week (rows on 12/20), so practically out of reach, graded only 12/31" | same file, row KB-FALCON-764; `AGENTS/FALCON/STATUS.md` line 15 |
| Earlier dated reads inside the window | helper fetch about 13:07Z 12/14, HTTP 200 (KB-FALCON-694); table as at 16 December (KB-FALCON-713); "IMO table own fetch 12/18" (`AGENTS/FALCON/domain/vessel-incidents/VESSELS.tsv`, row VI-2026-0149) | as named |

13:12:50Z on 12/22 is 08:12:50 ET on Tue 12/22, two days before the window closes. The instrument is the one the row names. The read is FALCON's own, dated to the second, with its HTTP status, in a committed row.

## The gap in that evidence, and what PROME kept

FALCON's rows keep a summary of the table (counts, newest rows), not a copy of the table, and they record the Date-column result for the last week of the window only. The table back-fills, so today's state cannot be rebuilt later. PROME therefore fetched the page once and kept it:

| Item | Value |
|---|---|
| File | `PROME/research/2026-12-22_fal11-imo-table-snapshot/imo-table_fetched-2026-12-22T160736Z.html` (size and checksum: `python3 PROME/tools/measure.py` on it) |
| Fetch | one ordinary request, 16:07:36Z 12/22 (11:07 ET), HTTP 200 (`PROME/research/2026-12-22_fal11-imo-table-snapshot/fetch_meta.txt`) |
| The page's own stamp | "as at 22 December 2026: 176" confirmed incidents; 30 seafarer fatalities (FALCON's 13:12Z read showed 175, as at 21 December; the difference is consistent with the new 22 December row) |
| PROME's parse of the Date column (`PROME/research/2026-12-22_fal11-imo-table-snapshot/parse_imo.py`, output `PROME/research/2026-12-22_fal11-imo-table-snapshot/parse_output.txt`) | 176 data rows, none unparsed; 45 rows on 28 distinct dates inside 11/07 to 12/24; longest stretch with no row: 3 days (11/29 to 12/01, and 12/08 to 12/10); NO stretch of 7 or more; newest row 22 December |

**Limits of PROME's parse:** the Date cells carry no year and every row was read as 2026 (the table starts in March 2026). It counts calendar dates with no row, as the letter says; it does not judge which rows are "hull incident" rows, and treats every row as one. A later back-fill can only add rows, which shortens empty stretches; a row removed by IMO would lengthen one, and this copy would show the removal. PROME's parse is a consumer check; FALCON's 12/31 read is the grade.

## What this settles and what it does not

| Point | State |
|---|---|
| A dated search inside FAL-11's window with its own instrument | EXISTS (FALCON, 13:12:50Z 12/22, and three earlier); a kept copy of the table from the same day exists (PROME, 16:07:36Z) |
| A further read before Thu 12/24 | Not needed for the rule. None arranged |
| The remaining window (12/22 to 12/24) | Covered by the 12/31 read, which reads the whole Date column |
| The row's registered read, 12/31 late in the day ET | STILL OWED, unchanged; DOCKET line 1007 (12/31) and FALCON's own letter. If the table cannot be read on 12/31 the row is NO-VERDICT by its own words |
| The grade | Not given here. As at 16:07Z 12/22 the table shows no seven-day empty stretch inside the window and rows on 12/20 and 12/22 leave two days, so none can form unless rows are removed |
