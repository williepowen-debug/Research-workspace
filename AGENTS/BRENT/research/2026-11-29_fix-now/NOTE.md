# Fix-now session, 29 November 2026 (written from 13:43 EST)

Session brent-fixnow-2026-11-29: PROME fix-now wave on Will's 13:29 ET word (brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`); list = PROME's reader-sweep packet of 11/29. Times from `date`. Desktop. Fetches with plain `curl`, no identity change.

## 1. The 42nd OPEC+ ministerial statement (DOCKET L1312, ministerial half)

| Item | Value | Basis |
|---|---|---|
| Primary | `https://www.opec.org/pr-detail/628-29-november-2026.html` | curl 200, 231,845 B, saved `628-29-november-2026.html`, sha256 `5ae7f45a…8feff7d2`; headers `hdr_628.txt` (`last-modified: Sun, 29 Nov 2026 15:39:44 GMT` = 10:39 ET) |
| Second read | body identical, 1,904 characters | re-fetched 18:35:41 UTC; extracted body `statement_628.txt` |
| Title | "42nd OPEC and non-OPEC Ministerial Meeting — Press Statement — Sunday, 29 November 2026 (via videoconference)" | page |
| Production table | none (no `<table>`) | grep |

**What the text says (items 4, 5, 7, verbatim):** "Endorse the outcome of the Maximum Sustainable Production Capacity (MSC) assessment of the Participating Countries as a reference for determining 2027 production baselines, while noting that some Participating Countries requested further deliberations with the independent consultants to be concluded by the end of March 2027." · "In view of current market conditions and uncertainty, the Participating Countries agreed to continue consultations and assess market developments, through existing mechanisms, with a decision on the required production levels for the subsequent period to be taken using the MSC assessment results at the 43rd OPEC and non-OPEC Ministerial Meeting on 6 June 2027, or earlier, if market conditions may permit." · "Hold the 43rd OPEC and non-OPEC Ministerial Meeting on 6 June 2027." Item 2 reaffirms that the JMMC meets every two months; no JMMC date is named.

**DOCKET L1312 answers:**
1. Q1 2027 rollover in the text? **OTHER.** No quarter and no number are stated. The text defers the decision on required production levels to 6 June 2027 or earlier; that current levels stand meanwhile is the default reading [INFERRED], not a sentence in the text. The wires' "rollover through Q1 2027" is the press gloss.
2. 2027 baseline or audit outcome: **MSC assessment endorsed** as the baseline reference; disputes to conclude by end of March 2027.
3. Next dates: **43rd ONOMM 6 June 2027** (confirmed). Next JMMC: every two months, date not named. Registered `docket/CATALYSTS.tsv` rows 2027-03-31 and 2027-06-06 (confirmed).

**69th JMMC release: SEARCH-NOT-FOUND at 13:35 EST.** Probe: ids 621–700 × `29-november-2026` (hits only 623, the seven-country statement, and 628); ids 624–627 and 629–630 redirect to `/404.html`; ids 621–680 × `30-november-2026` none; long-form ids (prefixes 1870, 1783, 1633, 1574, 1518 × 624–630) none; one web search (returned the 68th release and the 42nd ministerial only). No 403 or challenge on any request. The JMMC half stays on the 11/30 row.

**For the two-phase thesis:** no scheduled Phase 2 unwind lever before June 2027 unless an earlier meeting is called. It releases no barrels; deliverable spare stays small (EIA COPS_OPEC 0.01 mb/d to March 2027, 11/10 vintage; IEA OPEC+ effective 0.45, October). THESIS current assessment re-dated (minor refinement, v5.13 unchanged, CHANGELOG entry). TERRY packet: no investment implication.

## 2. Past calendar rows (reader row 2)

Graded or marked in place in `docket/CATALYSTS.tsv` (each note carries its source and basis): SPR exchange (DOE awards 10/29, more than 40M bbl, completes 172M) · Isaias (branch 1 BASE on the row's own basis from evidence already in the notes; refinery run-states GAP) · diesel tax relief (EO 14435, IRS IR-2026-122: penalty relief and deferral to 12/31, not forgiveness) · IEA OMR October (grade already made 10/14; marker added; 10/15 Board read) · G7 implementation (PARTIAL: no per-country deliveries found) · Texas waiver (extended to 11/13, nothing later found) · Sinokor (no enforcement found, SEARCH-NOT-FOUND) · MPC Q3 (released 11/3, R&M margin $45.70/bbl) · AAL/LUV (HEN-46 resolved by HENRY 10/22) · TotalEnergies Q3 (SATORP back to normal, secondary) · Aramco Q3 (PARTIAL: run-states not found) · COT #14 and BRT-33 (already graded; markers added). USO short interest: annotated, still unread. Web reads are search summaries, pages not opened, and are labelled so in each row.

## 3. Other rows

- CUSHING-20M: `instrument_check.py --id CUSHING-20M` 13:3x EST: reachable and fresh (EIA week 11/20, Cushing 25.613M, `eia:` probe reads the series). The SCRATCH carry "CUSHING-20M instrument stale" was obsolete and is removed. Registry cell `last_verified` 2026-08-13 is not what the probe uses; left unchanged.
- TANKER-LIVENESS: DEAD (all three quotes older than 30 minutes, market closed Sunday) and STALE (human stamp 2026-08-05). A same-session gate graded once at or after 14:00 ET; first possible live check Monday 11/30. It grades nothing while nothing is armed.
- INCIDENTS RF-009 (Kirishi): sourced receipt added pointing to OSPREY's rows RU-20260830-KINEF-KIRISHI and RU-20261109-KIRISHI-KINEF; this ledger's own 8/30 row stays owed until a primary naming KINEF is read (LESSONS #1).
- COT_VINTAGES header: "Last real data refresh" reconciled to the final row (#15, appended 2026-11-20T21:17:59Z).
- STATUS "Not refreshed" line: the FRED clause was out of date; boot's `thresholds.py` read FRED today (Dated Brent 91.80 and WTI spot 82.24 as of 11/24, HY OAS 3.770 as of 11/26).
- TRADE: POSITIONS table carries the FROZEN 2026-11-29 banner; header line replaced with a pointer to FORGE/STATUS. No row re-copied or inferred.
