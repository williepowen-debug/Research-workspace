VERDICT: VERIFIED WITH RESIDUE for the cases tested. 0 ❌, 2 ⚠️. Files unchanged since c305b804d2 (git diff empty).

A. Suite: `python3 AGENTS/ORACLE/tools/test_band_scan.py` -> 18 PASS lines, 0 FAIL, "ALL PASS".

B. Conditions (routine_check.py): L in the added line (l.229) is the segment list from `for slug, L in segs` (l.220-ish loop), i.e. ONE leg segment of ONE slug, rows with liq>=5000 only. The span filter `a[0] <= x[0] <= b[0]` is inclusive of both ends.
(1) met: l.229 covers both ends and rows between. (2) met: rows outside the span are not examined. (3) met: `not note` guard, one tag. (4) met: only 4 lines added, segmentation (l.205-212) untouched.
Different slug or different segment: cannot enter L, so no wrong tag; a pair never spans a segment because a pair is built inside one segment.
Blank parsing: `_f` (l.107-111) -> None for "", whitespace, "None", "abc"; "0" -> 0.0; "nan" -> float nan.

C. My own cases (scratch: /tmp/claude-1000/s/312660489952/scratchpad/oracle_read/t.py, t2.py):
1. end vol "   " -> tagged "(volume blank...)". 
2. end vol "abc" -> tagged. 
3. end vol "0" (50000 -> 0): leg test fires, UNKNOWN leg line, no move line. Correct. 
4. start vol "0" -> 60000: prints untagged (0 is a real number; acceptable).
5. blank row in a later end-date segment: pair across the boundary is not formed (UNKNOWN printed); the later pair (blank at its start) tagged. Correct.
6. three rows, blank only at first row, pair is rows 2-3: untagged. Meets condition 2.
7. blank row with liq 1000 between 50000 and 8000 (row dropped by liq filter): UNKNOWN leg line from the volume fall; no hole.
Real log: ODDS_LOG.tsv 4714 rows, 5 blank volumes written as the string "None" (parses to None, tagged path works).

⚠️ 1. volume "nan" escapes the tag
claim: a NaN volume is neither None nor comparable -> leg test silent AND no tag.
artifact: routine_check.py l.107-111 (_f accepts "nan"), l.229 (`is None`).
command: t.py, end vol 'nan' -> output line printed with NO tag.
observed: "-25.0pp ... — Critical >20" untagged.
proposed: in _f return None when x != x (or use math.isfinite). Not present in the real log today (blanks are "None").

⚠️ 2. Tag wording says "market-pin" only by absence of event tag
claim: a blank-volume pair on an event pin gets only the event tag (by design, condition 3), so the "volume blank" fact is not shown there.
artifact: l.228-229. command: fixture "event pin + blank volume: one tag". observed: one tag, as the author's condition requires.
proposed: none needed; noting it because the event tag text is the same advice.

D. VERIFIED WITH RESIDUE: independently verified for cases 1-7 and the five author fixtures; residue = ⚠️1 (NaN), plus the author's declared event-pin higher-volume residue (not tested by me).
