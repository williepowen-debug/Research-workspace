# OSP-09: what survives of the sweep evidence (record made 2026-12-22, evening ET)

**Purpose:** preserve the dated searches, coverage and dispositions for OSP-09's registered sweep before another feed run overwrites local notes. **Not a grade.** 30%, the sweep requirement and the grading date (on or after 2027-01-04) are unchanged.
**Copies and recovered text:** `feed/OSP09_FEED_EVIDENCE_2026-12-22.tsv` (committed). Nothing in it was re-created: Part 1 copies files still on this laptop; Part 2 is the 12/22 morning run's notes, recovered from that session's own tool output of 13:18:58 UTC (titles cut there at source; URLs are not in that output); Parts 3 and 4 are search queries with their times.

**Update 2026-12-23 10:45 ET (desktop, D:L1843, KB-425):** the desktop held the missing files. 14 are committed byte-identical in `feed/osp09_desktop_copies_2026-12-23/` (runs 11/06 to 12/18; `SHA256SUMS` there). No feed run, no new disposition, no grade. The table below is brought up to date; the 12/22 wording is in git (`dc84d8ec70`).

**Update 2026-12-24 (D:L1808):** the daily queries for 11/29 to 12/17 are DONE (19 of 19 days), with a substitute time-indexed list and the missing row notes → `feed/OSP09_DAILY_SWEEP_2026-12-24.md`, `feed/OSP09_ROW_NOTES_2026-12-24.tsv`. The table "What the registered sweep still lacks" is brought up to date; text above it describes the state on 12/22 and 12/23. Not a grade.

## Coverage by run

| Run | Rows | Row-level notes | What is committed | Dates the logged searches cover |
|---|---:|---|---|---|
| 11/06 · 11/09 · 11/11 · 11/14 · 11/18 | 22 · 26 · 25 · 26 · 44 | **Survive** (desktop copies); 6 rows across 11/06, 11/09 and 11/11 carry only the script's own match text | copies; MATCHES, KB | per KB |
| 11/20 · 11/29 · 11/30 | 19 · 36 · 42 | **Survive** (Part 1) | HINTS or MATCHES, KB | per KB |
| 11/27 · 12/01 | 38 · 36 | File survives, but only 1 row of each has a note | same | per KB |
| 12/02 | 33 | **Survive**, 33 of 33 (desktop copy) | copy; HINTS; KB-343 (all 33 dispositioned) | to 12/02 |
| 12/04 | 35 | **Survive**, 35 of 35 (desktop copy) | copy; HINTS; KB-357 | to 12/04 |
| 12/05 | 28 | **Survive**, 28 of 28 (desktop copy) | copy; HINTS; KB-368 (NONE 25, UNDATED 2, NOT_READ 1) | 12/04–12/05, name-free EN and RU |
| 12/07 | 29 | **Survive**, 29 of 29 (desktop copy) | copy; HINTS; KB-373; memo 12/07 | 12/05–12/07, "each date", EN and RU |
| 12/09 | 25 | **Survive**, 25 of 25 (desktop copy) | copy; HINTS; KB-376 | to 12/09; **missed Tyumen 12/07** |
| 12/11 | 25 | **File survives; 0 of 25 rows carry a note** (see below) | copy; HINTS; KB-385; memo 12/11 | 12/09–12/11, two name-free |
| 12/13 | 18 | **Survive**, 18 of 18 (desktop copy) | copy; HINTS; KB-396; memo 12/13 | 12/07–12/13; found Tyumen |
| 12/17 | 22 | **Survive**, 22 of 22 (desktop copy) | copy; HINTS; KB-400; ledger header | 12/13–12/17 |
| 12/18 | 14 | **Survive**, 14 of 14 (desktop copy); Kyiv Independent feed timed out, re-read by hand | copy; HINTS; KB-407 | 12/18, news only |
| 12/22 morning | 28 | **Overwritten, then recovered** (Part 2) | HINTS overwritten too; KB-413 | 12/14–12/22 |
| 12/22 evening | 27 | **Survives** (Part 1), mostly judged on titles | HINTS; KB-416 | 12/20–12/22 |

**Covered now:** row-level notes for every run from 11/29 to 12/22 except the two below.

**Still missing:**
- **Run 12/11: no row was ever annotated.** The file's modification time is the minute the feed ran, and no command in that session's transcript wrote to it. "Feed 25/25 dispositioned" (KB-385, ledger header, 12/11 memo) therefore has no row-level record. 18 of the 25 items carry a note in another committed run. The other 7: three on Ust-Luga 12/11 (rowed as `RU-20261211-UST-LUGA-PORT`), Acron chemical plant, an RDX plant in Estonia, Novatek LNG prices, and the Reuters output-cut story. By title, none reports a different refinery strike. I have not back-filled notes.
- **Run 12/01 (and 11/27): 1 row each has a note.** The desktop holds no copy of either.
- **Publication date 12/14: no news item in any committed run file.** It falls inside the 12/04–12/17 span. Perm and Tambov 12/14 are known from other reading (KB-410, KB-398), so search 12/14 first.

**Note quality:** the 12/13 note on "Ukraine strikes Ust-Luga oil refinery" says "no Russian oil asset struck". That is wrong; the strike is rowed. Several 12/09 and 12/13 notes are one repeated phrase, so they show a title was sorted, not that a page was read. Copies are left as written.

**Why 11/06 to 11/18 are included:** OSP-09 counts from the newest row at or after 11/06. The desktop files of 9/15 to 11/02 predate that and were not copied.

## What the registered sweep still lacks

| Required by the row | State |
|---|---|
| `strike_feed.py` runs covering the run | **Runs exist** for 12/04–12/17, with row-level notes; those for 12/11 were written 12/24 from titles. No news item dated 12/14 in any run file; 12/14 is covered by the 12/24 searches |
| Name-free EN and RU query for **every day** of the run | **Done 12/24**, 19 of 19 days. Weak on quiet days: many English results did not change with the date |
| One time-indexed list (Reuters factbox or Kyiv Independent roundup) | **Substitute done 12/24** (WarHistory day pages). No December edition of either named type found |
| WQ-952 A: a dated search inside the window | **Done** 12/22 (KB-416) |
| 12/18–12/31 | Cannot hold a 14-day run ending by 12/31 (Ilsky 12/19). No daily pairs needed for the grade |

**Plan (done 12/24):** run the missing daily queries and the time-indexed list by 12/31, for 11/29–12/17 (11/29–12/03 is included because the TANECO hit is itself weakly confirmed). They will carry the date they are actually run. They will not be presented as December 4–17 notes.
**Safeguard, no tool change:** before a second same-day feed run, copy that day's `FEED_CANDIDATES` file into a dated evidence file here.
