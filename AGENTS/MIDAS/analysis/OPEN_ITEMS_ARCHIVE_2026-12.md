# MIDAS open items, archive December 2026

## Item 1a as written before the 12/16 close (moved verbatim 2026-12-16 after it was done)

1a. **Wed 12/16, after the close, two lines that can fire (DOCKET L1671; cite it in the packet):**
   - **STEP 1, between 17:00 and 18:00 ET (the evening session opens at 18:00):** from the repo root run `.venv/bin/python AGENTS/MIDAS/shared/sources/2026-12-16_close_1216/capture.py`, then `close_read.py` in the same folder. It refuses before 17:00 and after 18:00; after 18:00 check by hand that the 12/16 bar is not the evening session, then add `--late`. It prints copper's band and score under rule 8, the dollar run, gold's lines, the silver/PGM distances and the interim rail.
   - **STEP 2, copper, outcomes written before the close (WQ-918 B, `STATUS.md` rule 8; HGH27 vendor close, 2 decimals; base $6.76 on 9/17; LME +45.0% on 12/15, so a 5 is not reachable):**

     | 12/16 close | Band | I1 | Total | What the record says |
     |---|---|:---:|:---:|---|
     | at or below $5.288 | RED | 3 | 13/20 | 1 to 2 is the rule alone; 2 to 3 is red on the old 12/15 line too, so it includes new selling |
     | $5.29 to $5.40 (above $5.288, at or below $5.408) | RED | 3 | 13/20 | 1 to 2 is the rule alone; 2 to 3 is the moving line alone, not new selling |
     | $5.41 to $5.94 (above $5.408) | ORANGE | 2 | 12/20 | all of it is the rule changing; no new stress |
     | $5.95 or higher | yellow or none | 1 | 11/20 | not expected (needs about +12%) |

     Totals assume M1 2, M2 4, I2 4 hold on the same close. The 200-day measure binds only below $5.12. If red: packets to ZHAO and HENRY, and the move to TERRY for a tradeability read (PROME's 918 packet). Later red lines: $5.432 (12/17), $5.496 (12/18), $5.552 (12/21).
   - **STEP 3, dollar index:** the 10/23 gold letter's three-month line is DXY ≥ 105.0 on 5 consecutive closes. Run 4 of 5: 105.67, 105.51, 105.92, 105.72 (12/10, 12/11, 12/14, 12/15; MIRROR; 12/15 re-read 12/16 14:26 ET, was 105.81). **At or above 105.0: the line FIRES.** MIDAS reports it to PROME and TERRY and records the date. It does not move a score, the lean (already NEUTRAL since 11/27, on the fund-tonnes line), MIDAS-12 or any position. **Below 105.0: the run resets to 0** and nothing is reported as fired.
   - **STEP 4:** write the grade at STATUS, THESIS § I1, VX, NEXUS_BRIEF, KB; PROME packet citing D:L1671.
