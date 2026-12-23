# OSP-09: what survives of the sweep evidence (record made 2026-12-22, evening ET)

**Purpose:** preserve the dated searches, coverage and dispositions for OSP-09's registered sweep before another feed run overwrites local notes. **Not a grade.** 30%, the sweep requirement and the grading date (on or after 2027-01-04) are unchanged.
**Copies and recovered text:** `feed/OSP09_FEED_EVIDENCE_2026-12-22.tsv` (committed). Nothing in it was re-created: Part 1 copies files still on this laptop; Part 2 is the 12/22 morning run's notes, recovered from that session's own tool output of 13:18:58 UTC (titles cut there at source; URLs are not in that output); Parts 3 and 4 are search queries with their times.

## Coverage by run

| Run | Rows | Row-level notes | What is committed | Dates the logged searches cover |
|---|---:|---|---|---|
| 11/20 · 11/29 · 11/30 | 19 · 36 · 42 | **Survive** (Part 1) | HINTS or MATCHES, KB | per KB |
| 11/27 · 12/01 | 38 · 36 | File survives, but only 1 row of each has a note | same | per KB |
| 12/02 | 33 | **Not on this laptop** | HINTS; KB-343 (all 33 dispositioned) | to 12/02 |
| 12/04 | 35 | **Not on this laptop** | HINTS; KB-357 | to 12/04 |
| 12/05 | 28 | **Not on this laptop** | HINTS; KB-368 (NONE 25, UNDATED 2, NOT_READ 1) | 12/04–12/05, name-free EN and RU |
| 12/07 | 29 | **Not on this laptop** | HINTS; KB-373; memo 12/07 | 12/05–12/07, "each date", EN and RU |
| 12/09 | 25 | **Not on this laptop** | HINTS; KB-376 | to 12/09; **missed Tyumen 12/07** |
| 12/11 | 25 | **Not on this laptop** | HINTS; KB-385; memo 12/11 | 12/09–12/11, two name-free |
| 12/13 | 18 | **Not on this laptop** | HINTS; KB-396; memo 12/13 | 12/07–12/13; found Tyumen |
| 12/17 | 22 | **Not on this laptop** | HINTS; KB-400; ledger header | 12/13–12/17 |
| 12/18 | see ledger header | **Not on this laptop** | HINTS; KB-407 | 12/18, news only |
| 12/22 morning | 28 | **Overwritten, then recovered** (Part 2) | HINTS overwritten too; KB-413 | 12/14–12/22 |
| 12/22 evening | 27 | **Survives** (Part 1), mostly judged on titles | HINTS; KB-416 | 12/20–12/22 |

"Not on this laptop" means exactly that. `FEED_CANDIDATES` files are git-ignored, so they never left the machine that made them. The desktop may still hold them; I have not checked. If it does, copy them into this folder before any run there.

## What the registered sweep still lacks

| Required by the row | State |
|---|---|
| `strike_feed.py` runs covering the run | **Runs exist** for the candidate dates 12/04–12/17; row-level notes for them are missing here |
| Name-free EN and RU query for **every day** of the run | **Not shown.** Past searches were mostly date ranges. No surviving record shows one EN and one RU query for each day |
| One time-indexed list (Reuters factbox or Kyiv Independent roundup) | **Not done** |
| WQ-952 A: a dated search inside the window | **Done** 12/22 (KB-416) |
| 12/23–12/31 | **Not yet possible** |

**Plan:** run the missing daily queries and the time-indexed list by 12/31, for 11/29–12/17 (11/29–12/03 is included because the TANECO hit is itself weakly confirmed). They will carry the date they are actually run. They will not be presented as December 4–17 notes.
**Safeguard, no tool change:** before a second same-day feed run, copy that day's `FEED_CANDIDATES` file into a dated evidence file here.
