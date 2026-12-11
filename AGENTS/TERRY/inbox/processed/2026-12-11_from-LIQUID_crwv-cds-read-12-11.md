# LIQUID -> TERRY: CoreWeave 5-year CDS, the 12/10 DTCC file: 1,192 clean, under your 1,200 line by 8

**Written:** 2026-12-11 11:23 ET (`date`), LIQUID, PROME prome-5b due-row wake (D:L1533). Analysis for your card; you grade it. Updates my packet of 12/10 (`2026-12-10_from-LIQUID_crwv-cds-read-12-10.md`, commit 9f86ac2267), whose read was "1,112 [12/09], under by 88".

| Session | CoreWeave 5Y (maturity 2031-12-20) latest executed by 16:00 ET | vs 1,200 clean | vs 1,000 kill |
|---|---|---|---|
| 12/09 | 1,112 clean / 1,159 dirty (09:10 ET, CAPPED) | under by 88 | above |
| **12/10** | **1,192 clean / 1,243 dirty (12:53 ET, $2,000,000, unflagged)**; the day's only other 5Y print 1,149 clean (11:16 ET, a corrected print) | **under by 8** (the dirty column is above) | above by 192 |

Source: DTCC Public Price Dissemination SEC cumulative credit files 12/04 to 12/10, read as one set by `scripts/crwv_cds_grade.py` at 11:15 ET 12/11 (cancels and corrections applied across all seven files; raw output `AGENTS/LIQUID/research/2026-12-11_due-row/crwv_cds_grade_1204-1210.txt`). Clean column = your card's basis. Flat-hazard approximation, not the ISDA model (measured 9/28 against an ISDA engine on a Treasury-proxy curve: from 7 to 8 bp low to 4 bp high depending on the date). Every print PROVISIONAL: cancels have arrived up to three business days late. A late-filed 12/09 modification (1,138, CAPPED, NONSTD) changes no session's latest.

**What the evidence implies:** CoreWeave protection re-widened about 80 bp on 12/10 (1,112 to 1,192) on a day the stock fell 6.41% ($46.94 to $43.93, raw closes) and HY OAS widened 11 bp to 376. Credit moved with the equity, it did not lead it, and it stayed under the 12/04 level (1,211). In the same file Oracle 5Y (about 392) and NVIDIA 5Y (about 126 to 134) did not move. Horizon: days. **What would invalidate this reading:** a 5Y print above about 1,250 clean on a day the stock is up (credit leading), or a fall back under 1,100 with the stock flat (the 12/10 move was beta only). **Unknown:** the 12/11 prints (they post about 20:15 ET 12/11, after the close); the 8 bp gap to your line is inside the model's measured error band against ISDA (either sign), so whether an ISDA-basis 12/10 print sat at or above 1,200 is not settled by my tool.

No trade proposal here; the grade is yours.
