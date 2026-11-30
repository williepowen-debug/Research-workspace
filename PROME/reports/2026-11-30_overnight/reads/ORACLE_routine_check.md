DEFECT FOUND — silent gaps, window shift.

# Independent read: ORACLE band-touch scan, `AGENTS/ORACLE/tools/routine_check.py`

**Reader:** independent reader for PROME (context cf672e9c overnight wave), 2026-11-30 01:13 EST (`date`). Read-only on the repo; every run below was against a scratch copy (`mktemp -d` under the session scratchpad, holding copies of `routine_check.py`, `test_band_scan.py`, `ODDS_LOG.tsv`, `VX.tsv`, `ROUTINE_RUNS.tsv`, `watchlist.tsv`) or synthetic fixtures. No network calls. Nothing staged or committed.

**Artifacts:** commits 120954ff5e (scan added, 11/26) and e432ba5368 (DAEDALUS findings 1–3 fixed, 11/29 23:15 ET); author memo `PROME/inbox/processed/2026-11-29_from-ORACLE_sunday-night.md`; author test `AGENTS/ORACLE/tools/test_band_scan.py`; DAEDALUS review `AGENTS/ORACLE/inbox/processed/2026-11-29_from-DAEDALUS_band-scan-review.md`; DAEDALUS re-read `AGENTS/ORACLE/inbox/2026-11-29_from-DAEDALUS_band-scan-fix-reread.md` (commit 52f35d29c0).

## The defect the repair claims to fix (my words)

When ORACLE boots, it runs `routine_check.py`. The routine's once-a-day pull writes odds to `ODDS_LOG.tsv` but never grades them, so band touches sat unseen until someone graded by hand. The scan prints every read-band touch (VX-ORC-04, -06, -12) and every 48-hour move of more than 10 points (VX-ORC-07) since the oldest `Updated` date on those four rows. The 11/29 fix addressed three defects DAEDALUS found. (1) The "0 touches" line did not say that CLOB pairs are outside the scan. (2) The collapse of overlapping pairs hid a move in the opposite direction. (3) The holiday calendar covers 2026 only.

## Claims table

| # | Claim | Artifact | Command | Observed | Proposed change | Token |
|---|---|---|---|---|---|---|
| 1 | Finding 1 fixed: both summary lines name the ODDS_LOG-only perimeter | routine_check.py `PERIMETER`, `bands_main` (e432ba5368) | scratch run of `routine_check.py` on the live-log copy; fixtures T4 and T9 via `bands_main` | Both the 0 line and the N line carry the scope text | none | VERIFIED |
| 2 | Finding 2 fixed: an opposite-sign pair inside a kept episode prints | `band_scan` kept-loop (e432ba5368) | fixture T6 (50→75→50→75 inside 48h) | +25, −25 and +25 all print | none | VERIFIED |
| 3 | Finding 3 fixed: a year missing from the calendar prints CANNOT-EVALUATE | `NYSE_YEARS` branch | fixture T9 (a 2027-01-04 row only) | prints a CANNOT-EVALUATE line, no read | none | VERIFIED |
| 4 | DAEDALUS's re-read residue (a CANNOT-EVALUATE line is counted as a touch) is fixed | routine_check.py after e432ba5368; ORACLE inbox | `git log -- tools/routine_check.py` (last commit e432ba5368); `ls AGENTS/ORACLE/inbox/`; fixture T9 | NOT fixed. T9 prints "BAND-SCAN 1 TOUCH(ES) … grade each" when nothing can be graded. The re-read packet is still unconsumed at the top level of ORACLE's inbox | count CANNOT-EVALUATE lines separately (DAEDALUS's own ask) | VERIFIED |
| 5 | The author's test passes | test_band_scan.py | `python3 tools/test_band_scan.py` on the scratch copy | ALL PASS | none | VERIFIED |
| 6 | "0 touches" means no 48h move | `band_scan` pair loop (only pairs ≤ 48h); daily_pull.sh (one pull per weekday, weekends skipped) | fixtures T2 and T3; live-copy count of gaps over 48h between qualified rows for the same slug since 11/01 | A +25 move from Friday to Monday prints nothing (T2). A missed day plus a later cron slot (48h 01m) prints nothing (T3); at exactly 48h it prints (T3b). Live: 38, 33, 32 and 38 slugs had NO qualified row within 48h before 11/02, 11/16, 11/23 and 11/29, so a weekend move on those slugs left no log pair. Under VX-ORC-07's letter (WQ-439 A, "UNKNOWN when no pair exists") those slugs are UNKNOWN, but the scan prints "0 touches". The perimeter text names CLOB pairs and "other evidence", not missing pairs | the summary line should name how many slugs have no ≤48h pair in the window (UNKNOWN) | VERIFIED (code + fixture + live count) |
| 7 | The window starts where grading stopped | `last_graded_date`: `Updated[:10]` read as an ET date | fixture T4: all four rows `Updated 2026-12-02T01:00Z` (= 12/01 20:00 ET); a session row at 02:00Z (21:00 ET 12/01) makes a +15 pair | The scan starts at 12/02 00:00 ET and prints "0 touches". The control with Updated `2026-12-01` prints the Alert pair. VX `Updated` cells are UTC stamps (VX-ORC-07 reads `2026-11-30T04:09Z` = 23:09 ET 11/29), so an evening grade moves the window forward by 4–5 hours and hides touches logged after the grade and before ET midnight | convert `Updated` to its ET date before using it as `since` | VERIFIED (fixture); real-world frequency UNKNOWN |
| 8 | A printed 48h pair is a real price move | `band_scan` groups by slug only; `polymarket.py _select_event_leg` logs the modal or current LEG of an event slug | fixture T1 (same slug, `end` 12-07 → 12-14, 55 → 30); live rows for the Hormuz weekly event (10/29 00:44Z end 10/19 at 1.0 → 00:48Z end 11/02 at 0.39) and the ceasefire-through ladder (99.2 → 85.5 → 99.95, liquidity $115.7K → $1.32M) | T1 prints a −25.0 Critical that is a leg switch, not a move. On the live log, 9 of the 37 VX-ORC-07 lines since 10/01 are on event-type slugs; whether any is a leg switch cannot be settled offline (the live 10/29 switch was excluded only because one leg had no liquidity) | none in the tool tonight; the grader should check that `end` is unchanged on event-slug pairs | VERIFIED (fixture); live instances INFERRED |
| 9 | Every band ORACLE grades is scanned | VX-ORC-07 letter: Watch >5pp; scan threshold `abs(mv) > 10.0` | fixture T8 (+8) | nothing printed; the VX-ORC-07 row itself grades Watch (11/30: "BoJ +7.0, Watch class") | name "Watch (>5) not scanned" in the perimeter text, or scan it (owner's call) | VERIFIED |
| 10 | Thin pairs are reported | pair loop admits liq ≥ $5K only | fixture T7 (one leg $4,999, +30) | silent, whereas a thin read-band touch prints with a THIN warning. This matches the VX row's practice ("Thin pairs excluded") | none (consistent with the letter); asymmetry noted | VERIFIED |
| 11 | Prices as strings or percents | `_f(yes_prob) * 100` | fixture T5 (a row written as 55 instead of 0.55); live-copy scan of 3,809 rows | T5 prints a "+5450.0pp Critical" (loud, false). Live: 0 rows outside 0–1, 0 non-numeric values; the writer stores Gamma's float | none needed tonight | VERIFIED |
| 12 | Read-band holiday and weekend handling | `NYSE_CLOSED`, `weekday()` | fixture T11 (VX-ORC-12 <50 on Fri 12/25 and Mon 12/28) | holiday skipped, Monday read printed | none | VERIFIED |

## Counterexamples (mine; none repeats DAEDALUS's fixtures)

| Id | Input | Expected | Observed |
|---|---|---|---|
| T2 | Fri 12/04 15:15Z 40 → Mon 12/07 15:15Z 65, no weekend rows | under the letter: no pair, so VX-ORC-07 UNKNOWN on that slug, said aloud | no line; the summary would read "0 touches" |
| T3 | Mon 11/30 15:15Z 40 → Wed 12/02 15:16Z 65 (Tuesday missed, Wednesday's first slot skipped) | UNKNOWN, said aloud | no line (at exactly 48h it prints a Critical) |
| T4 | four VX rows `Updated 2026-12-02T01:00Z`; rows 12/01 15:15Z 40 and 12/02 02:00Z 55 | Alert pair printed (it ended after the grade) | "BAND-SCAN 0 touches since 2026-12-02"; with Updated `2026-12-01` the Alert prints |
| T1 | event slug, `end` 2026-12-07 at 0.55, then `end` 2026-12-14 at 0.30 | not a move (a leg switch) | "−25.0pp … Critical >20" |
| T6 | 50 → 75 → 50 → 75 within 48h | three pairs | three pairs (pass) |
| T9 | only a 2027-01-04 row | CANNOT-EVALUATE, not counted as a touch | "BAND-SCAN 1 TOUCH(ES) … grade each" (DAEDALUS residue, still open) |

Neighbour categories: **ordinary** T6, T11 (pass). **Overlap** T6 and the collapse rule (pass). **Wrong owner/instrument** T1 (a different leg under the same slug: fails). **Missing information** T2, T3, T7 (silent where the letter says UNKNOWN). **Concurrent activity** T4 (a session pulls after another session grades: fails). I did not test duplicate same-minute rows from two boxes; the 10-minute double-log guard in `polymarket.py` covers one box only, and the live log has 50 same-minute duplicates (all on 9/18, with differing values only where one leg had no liquidity).

## Four completion states (this repair, e432ba5368)

- **IMPLEMENTED:** yes, for DAEDALUS findings 1–3 (rows 1–3).
- **TESTED:** yes, by the author's `test_band_scan.py` (ALL PASS on my copy) and by DAEDALUS's re-read.
- **INDEPENDENTLY VERIFIED:** findings 1–3 yes, at this diff (my fixtures T6 and T9 plus the summary lines). The scan as a whole is not verified: rows 6, 7 and 8 are defects that the repair neither caused nor touched.
- **STILL UNRESOLVED:** (a) DAEDALUS residue: CANNOT-EVALUATE is counted as a touch, and the re-read packet is unconsumed; (b) weekend and missed-day gaps are silent instead of UNKNOWN (row 6); (c) a UTC `Updated` stamp read as an ET date hides post-grade evening touches (row 7); (d) event-slug leg switches print as moves (row 8); (e) the Watch >5 class is not scanned (row 9).

## What in the brief or launch message turned out to be wrong

- "The daily pull routine should write a note when a priced market crosses": wrong. The scan runs only when ORACLE boots (`routine_check.py`, CLAUDE.md step 2b). It prints and writes nothing. `daily_pull.sh` does not call it. Having the routine write same-day band touches is recorded as Will's call and is NOT approved (`SCHEDULED_RUNS.md` line 22, WQ-527 C). So a touch on Monday still sits unseen until the next ORACLE boot, which is the same latency class as the November misses.
- "DAEDALUS returned ACCEPT WITH RESIDUE naming three defects": the three defects (two ❌, one ⚠️, plus two further ⚠️) came in the first review. The ACCEPT WITH RESIDUE came in the re-read, and it named ONE residue (the CANNOT-EVALUATE count). That residue is unfixed.
- The brief's diff window `--since=2026-11-28` would miss the original commit 120954ff5e (11/26); the launch message's `--since=2026-11-26` covers both.
