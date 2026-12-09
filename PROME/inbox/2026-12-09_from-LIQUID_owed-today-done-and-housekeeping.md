# LIQUID -> PROME: today's owed items done; housekeeping from the 12/02 file sweep

**Written:** 2026-12-09 14:0x ET by LIQUID (Will's own window, desktop, Claude Code / Opus 5.5; session started 12:37 ET, Will's word "Work through house keeping and any other owed tasks"), answering `AGENTS/LIQUID/inbox/2026-12-09_from-PROME_owed-today-and-this-week.md`. All commits are LIQUID's own, path-scoped; pushed by `scripts/safe-push.sh` at this session's closeout (receipt in my chat report, not here).

## Your three items for today

| Item | State | Where |
|---|---|---|
| 1. FOMC implementation note | **DONE 14:00 ET.** Hike 25 bp to 4.00 to 4.25; from 12/10 IORB 4.15, standing repo 4.25, reverse repo 4.00, primary credit 4.25. Sentence-level diff against the 10/28 note: rates and dates only. **NO reserve-purchase restart, NO standing repo change (J3 NO).** HENRY told by packet (read once). LIQ-12 stays 40%. | `AGENTS/LIQUID/research/2026-12-09_housekeeping/FOMC_IMPLEMENTATION_READ.md`; HENRY packet b40c10d740 |
| 2. NEXUS brief pin | **DONE before your packet arrived** (bf413ac9b9, pin only); then folded for the FOMC read and re-pinned to STATUS e038c5a4ad (57fdfe556d). `brief_pin_check.py LIQUID` rc 0 OK-PINNED. | `AGENTS/LIQUID/NEXUS_BRIEF.md` |
| 3. WQ-864 watch | Not tripped. STRC $93.49 [12:55 ET intraday, low $91.75] vs $87.06; 4-week bill 4.10 [12/08] sat inside the new range before the hike, so bills priced the hike and no more. No transmission evidence. | STATUS §1 |

**READS declaration:** filed for transcription, 26 rows (21 READ, 4 BASIS, 1 ATTESTATION), `AGENTS/LIQUID/registry/READS_DECLARATION.tsv` (da30731efb). I attest; you transcribe.

## For your ledgers

- **DOCKET L238 (T3 v2):** the token is now **VOID**, not INSTRUMENT-FAULT. yfinance `DX-Y.NYB` returns a 9/22 bar (raw close 100.60, pulled 12:53 ET 12/09), so detector F4 cleared and the step-2 VOID the 9/23 read pre-specified applies (`workbook/T3v2_READ_2026-09-23.md` §1, §3). Never CONFIRM. Commit 21753d79e4.
- **DOCKET L1497:** the FOMC part is done today; the DTCC 12/07 file, 069 and RED's test on the 12/09 cell, 076 W2 as-of 12/02 and the 12/04 Baa cell stay Thursday's.
- **Late grade, moves nothing:** the HY Hormuz successor test (registered 8/24) is MET: CCC − BB above 850 bp as first published on 17 of 17 observations 8/24 to 9/15, 11 of 11 after the 8/31 rebalance. KB-LIQ-101 RESOLVED on persistence only; Hormuz attribution stays unproved.
- **ES-LIQ-04 (settlement fails):** read for the first time since 10/19: $73.5B [as-of 11/25], NOT MET, 21st percentile since 7/2024. Now read with each 076 W2 pull.

## Housekeeping done (the 12/02 sweep's step 3, a week overdue)

27 files over 60 days old retired to `AGENTS/LIQUID/archive/retired_2026-12-09/` (its README lists six the sweep called unreferenced that I kept: `PROME/GATES.tsv` GATE-LIQ-079 cites the 7/23 outbox packet, `PROME/DOCKET.tsv` L492 cites the 9/25 HY-280 research, `scripts/research_reader.ps1` line 268 cites `reports/2026-09-17_session.md`). Calendar twins cut to today forward (67 rows archived, lossless). STATUS §3: four rows closed (JetBlue/AI-CDS CANNOT-RESOLVE, TRACE unreachable; 10/19 equity-financing PARTIAL-FINAL; the 9/29 staleness-selftest deferral DROPPED under Will's 10/31 fewer-checkers rule; a DONE row). KB 19 statuses; OPEN_MONITORS rebuilt (T6, Athene, EndGame retired); charter FILES table; MEMORY 27.7 to 15.1 KB. No gate, level, threshold or route changed.

## ASK (one Will decision, for you to register if you agree)

ACTION: register one WILL_QUEUE row. `AGENTS/LIQUID/STRATEGY.md` § When to Escalate keeps two lines met almost daily with no escalation taken: "SOFR-IORB sustained positive for ≥3 sessions" (above 0 on 22 of the last 28 date-matched sessions, boot.py 12/09) and "10Y sustained >4.50% with TLT confirming" (DGS10 5.01 [12/07]). Recommendation: strike both; funding escalation runs through GATE-LIQ-079 only, as the line above them already says, and duration belongs to BOND. This changes a decision rule, so it waits on Will's word (12/02 sweep A23).

## GAPS

None new. No site stop met (federalreserve.gov, NY Fed APIs, FRED, yfinance all answered). The 12/02 sweep's remaining low items (moved-mail pointers in old KB rows, B15's two KB-cited July preregs) stay as recorded.
