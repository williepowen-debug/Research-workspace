# Acceptance conditions: crwv_cds_grade.py repair (KB-LIQ-168), written 2026-11-29 22:44 ET (`date`) before the edit

Defect (KB-LIQ-168): the grader matched CoreWeave by company name only, per file, so (1) rows named only by
ISIN US21873S* or RED 239FAV* were missed, and (2) a cancel or correction landing in a LATER day's file never
reached the trade it names.

The repaired grader must:

1. Treat a row as CoreWeave when any of Underlying Asset Name, UPI Underlier Name or Underlier ID-Leg 1 contains
   COREWEAVE, 239FAV (RED) or US21873S (ISIN).
2. Read every file given on the command line as ONE set and apply CORR/MODI and CANC/ERRO/EROR/TERM by
   Original Dissemination Identifier across the whole set, whichever file carries them; a cancel row with no
   name still kills the trade it names. A cancel naming a CORRECTION id kills the root trade.
3. Group live prints by EXECUTION date (trade date), not by the file that carried them, so a re-report of an
   11/24 trade in the 11/27 file is shown as an 11/24 trade.
4. Mark a trade date PROVISIONAL while fewer than two later weekday files are in the set (the KB-LIQ-168 rule:
   re-grade a trade date after the next two daily files post); name a requested file that could not be read.
5. Leave the conversion (conv_spread, legs, schedule, imm_prev) and load() byte-identical in behaviour, so the
   helper scripts that import it are unaffected.
6. Reproduce the 11/27 evening hand read on the 11/20 to 11/29 files: latest valid CoreWeave 5Y (Dec-2031) on
   11/24 = 21:07Z, 1,371 dirty / 1,326 clean; the 20:12Z $3M (1,359) and its 21:01Z re-report DEAD; the
   15:23Z $2M (1,359) LIVE; no live CoreWeave print executed 11/26, 11/27, 11/28 or 11/29.
7. Carry a --selftest of synthetic rows covering: name match (ordinary), ISIN-only row, RED-only row,
   cross-file cancel with no name, cancel naming a correction id (overlap), unrelated issuer with a
   similar-looking id (wrong owner), missing file (missing information). Concurrent activity: N/A, the files are
   read once from a local cache; a republished file is a new download the reader chooses to make.

States to report: IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED · STILL UNRESOLVED (separately). A gate input
(GATE-LIQ-069 L2, WQ-745): not called fixed until an independent reader with its own counterexample has read it.
