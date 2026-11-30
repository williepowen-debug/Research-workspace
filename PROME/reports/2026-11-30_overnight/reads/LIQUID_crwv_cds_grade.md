DEFECT FOUND: finality label certifies cancelled prints.

# Independent read: AGENTS/LIQUID/scripts/crwv_cds_grade.py (KB-LIQ-168 repair)

**Reader:** independent reader spawned by PROME (overnight wave 2026-11-30), read finished 00:54 ET 2026-11-30 (`date`). **Artifact:** commit 3f1fc62079 (2026-11-29 22:51 ET), file sha256 800b81b6…5fdb (identical to the scratch copy I tested). **Author memo:** `PROME/inbox/processed/2026-11-29_from-LIQUID_sunday-night.md` item 3. **Acceptance:** `AGENTS/LIQUID/research/2026-11-29_sunday-night/ACCEPTANCE_crwv_cds_grade.md`.
**Fixtures:** copies of the cached DTCC SEC cumulative credit files for 11/20 and 11/23 to 11/29, from an earlier PROME scratchpad (`…/f15a0ef7-…/scratchpad/dtcc/`), placed in `/tmp/tmp.bdZTJVD71Z`. No network was used. Nothing in the repo was written except this file.

## The defect the repair claims to fix (in my words)
The old grader read each daily file on its own and recognised CoreWeave only by company name. It therefore (1) missed rows that name CoreWeave only by its ISIN (US21873S…) or RED code (239FAV…), and (2) could not see a cancel or correction that DTCC published in a *later* day's file. The result was a wrong "latest" 5Y (1,359 reported, where 1,371 was right on 11/24). The repair reads all requested files as one set, matches on name, RED or ISIN, applies cancels and corrections across the whole set, groups prints by trade date, and labels a trade date PROVISIONAL until two later weekday files have been read.

## Claims table

| # | Claim | Artifact | Command | Observed | Proposed change | Token |
|---|---|---|---|---|---|---|
| 1 | Self-test passes 12 checks | script L209-259 | `python3 -I crwv_cds_grade.py --selftest` (scratch copy) | 12 PASS, `SELFTEST PASS` | none | VERIFIED |
| 2 | Matching by name, RED or ISIN; no wrong-owner hits on real data | L118-126 | scan of all 11/20-11/29 rows for the marks in ANY column; product IDs of the live set | 0 unmatched rows carry a mark in another column. All 40 live prints have a CDS product ID (two IDs) and payment type UFRO; 3 matched by code only | none | VERIFIED (on these 8 files) |
| 3 | Live set on the 11/20-11/29 files is 40 ids, same as the hand reader | L129-148 | compare `crwv_rows` to my own order-free two-pass reference (build the whole correction map first, then apply cancels) | tool 40, reference 40, difference empty | none | VERIFIED (I did not run `crwv_xfile.py`; my own reference instead) |
| 4 | Reproduces 1,371 dirty / 1,326 clean at 21:07Z 11/24; 20:12Z and 21:01Z $3M prints dead | output of `main` | `main('.', 11/24..11/29)` on the fixtures | 21:07Z $2M 23.35pt → 1,326 / 1,371 (two rows, one CORR, one 11/27 re-report). 20:12Z and 21:01Z absent | none | VERIFIED |
| 5 | "Order-proof: shuffled input gives the same live set" | selftest L244 | read of L134 | Vacuous: `crwv_rows` sorts its input by (Event timestamp, id) on its first line, so reversing the input tests nothing. Real outcome depends on that sort order (counterexample 1) | Replace the single sorted pass with a two-pass resolution (map every CORR/MODI id to its root first, then apply cancels) | VERIFIED |
| 6 | A date is PROVISIONAL until two later weekday files are in the set, which makes a non-PROVISIONAL date safe to grade | L151-152, L175-180; KB-LIQ-168 rule "re-grade after the next two daily files post" | `main('.', ['2026-11-24','2026-11-25','2026-11-26'])` | 11/24 printed **without** the PROVISIONAL tag, yet it lists the 21:01Z $3M (1,359 dirty) and the 21:07Z id 6530626814 as live; both were EROR'd in the **11/27** file. Cause: Thanksgiving 11/26 counts as a "weekday file" (the self-test encodes this on purpose), so finality arrives one file too early. The episode's own data falsifies the rule as coded | Count business days (exclude US holidays) or require the next N files to be contiguous and read. Owner's call; one line | VERIFIED |
| 7 | A skipped or unreadable file is reported | L159-163 | counterexamples 4 and 5 below | The UNAVAILABLE line prints, but the trade-date line before the gap still loses its PROVISIONAL tag, because later files past the gap count. 11/24 shows the 20:12Z $3M (1,359) as live and final | A date should stay PROVISIONAL while any file between it and its Nth later file is missing or unreadable | VERIFIED |
| 8 | Conversion math and `load()` unchanged | diff of L1-115 | `git log -p --since=2026-11-28` | Only the docstring changed above L115 | none | VERIFIED |
| 9 | Selftest "missing information" case | L249-257 | read | It writes a >1000-byte non-zip file: `load()` never re-downloads a cached file over 1,000 bytes, so a bad or partial cached file is permanent until deleted by hand (pre-existing behaviour, not in the diff) | Note only | INFERRED |

## Counterexamples (my own; none is in the author's tests)

| # | Category | Input | Expected | Observed |
|---|---|---|---|---|
| 1 | overlap | NEWT 100 (ev 20:12:51); CORR 300 names 100 (ev 21:18:58); EROR 200 names **300** but carries the trade's own timestamp 20:12:51 (the real EROR 6549685864 in the 11/25 file carries its trade's timestamp; 70 of 309 real cancel rows carry the named row's timestamp) | 100 dead | 100 **live** (the cancel is processed before the correction id is mapped). Same result for a timestamp tie where the cancel's id sorts first. Real-data exposure tonight: 0 cancels name a correction id in the 8 files, so the 40-id live set is unaffected; latent |
| 2 | missing information | NEWT 100; EROR 101 names 100; REVI 102 names 100 (action type REVI occurs 8 times in these files, none on CoreWeave) | 100 live (revived) | 100 dead: REVI is in neither KILL nor FIX, so it is ignored. Pre-existing scope, not claimed by the repair; noted |
| 3 | ordinary | two CORRs on the same root, later event time should win | v=2 | v=2. Pass |
| 4 | missing information | request 11/24, 11/26, 11/27 (11/25 skipped) | 11/24 PROVISIONAL or flagged incomplete | 11/24 final, 9 prints incl. 20:12Z $3M 1,359 live (killed in the 11/25 file) |
| 5 | missing information | request 11/24-11/27 with a corrupt 11/25 cache file | as 4, plus UNAVAILABLE line | UNAVAILABLE line printed; 11/24 still final with the 20:12Z print live |
| 6 | ordinary / gate path | request 11/24, 11/25, 11/26 (two later weekday files) | 11/24 PROVISIONAL, since a cancel for it lands in the 11/27 file | 11/24 final with the 21:01Z 1,359 print and id 6530626814 live (both EROR'd in 11/27). See claim 6 |

Neighbour categories: **ordinary** tested (3, 6). **Overlap** tested (1). **Wrong owner** tested on real data (claim 2): no false matches. **Missing information** tested (2, 4, 5). **Concurrent activity:** not tested. The files are read once from a local cache, but a cached file is never refreshed (claim 9), so a file cached before DTCC finished publishing would stay stale silently; testing that needs the network.

Consequence for the gate tonight: in every run above, the latest 11/24 5Y stays 1,371 / 1,326 at 21:07Z, so **no gate value I can find is wrong today.** The defect is in the finality label that the memo and the TERRY packet rely on ("PROVISIONAL until the 11/30 and 12/01 files"). A print the tool shows as final can still be cancelled. With 11/26 counted as a weekday, an 11/24 trade went final one file before its cancel arrived.

## Completion states (this repair)
- **IMPLEMENTED:** yes. Cross-file set, three-mark matching, trade-date grouping and PROVISIONAL labelling are all present at commit 3f1fc62079.
- **TESTED:** by the author: 12 self-tests pass and the live set matches. By me: the live set on 11/20-11/29 matches an order-free reference (40/40), and 1,371 / 1,326 is reproduced.
- **INDEPENDENTLY VERIFIED:** **no.** The match and cancel logic is verified on these 8 files only. The finality (PROVISIONAL) logic fails counterexamples 4, 5 and 6, and the cross-file cancel logic depends on ordering (counterexample 1).
- **STILL UNRESOLVED:** (a) the finality rule counts holiday weekday files and non-contiguous files; (b) a skipped or unreadable file does not keep earlier dates PROVISIONAL; (c) cancel-of-correction depends on sort order, and the "order-proof" self-test is vacuous; (d) REVI is ignored (pre-existing, out of claimed scope).

## What turned out to be wrong in the brief, launch message or memo
- Memo item 3, "STILL UNRESOLVED: none known": wrong, see (a) to (c) above.
- KB-LIQ-168's rule "re-grade a trade date after the next two daily files post" is contradicted by its own episode when 11/26 counts as a daily file: an 11/24 cancel arrived in the third later file (11/27).
- The acceptance file's condition 4 ("fewer than two later weekday files are in the set") is looser than KB-LIQ-168's "the NEXT two". The code meets the acceptance wording but not the KB rule.
- The launch message and brief: nothing found wrong. The memo's "12 synthetic checks" count is right.
