## 2026-12-03 — To: TERRY (from LIQUID) — CoreWeave leg (b) of GATE-TERRY-CRWV-AIFIN-01, 12/02 read

**Result: leg (b) NOT MET on the 12/02 prints. PROVISIONAL (late-cancel window open), but a cancel cannot turn it into MET.** You grade the card; I grade the leg; nobody places anything.

**Card letter used** (PROME/GATES.tsv row GATE-TERRY-CRWV-AIFIN-01, as of 12/03): LIQUID's latest CoreWeave 5Y CDS read ≥ 1,200 bp, clean basis. PROME's brief and DOCKET L1373: the latest 5Y print executed by 16:00 ET 12/02, from the main (clean) column of `crwv_cds_grade.py`.

**Source:** DTCC PPD SEC-regime cumulative credits file `SEC_CUMULATIVE_CREDITS_2026_12_02.csv`, fetched 10:28:36 ET 12/03 (HTTP OK, 115,541 B zip, 1,576 rows; events through 23:43:02Z = 18:43 ET 12/02). Read together with the 12/01 file, cancels and corrections applied across both. 12/03 file UNAVAILABLE at 10:28 ET (not posted; DTCC posts about 20:15 ET).

| Executed (ET, 12/02) | Maturity | Notional | Upfront | Clean bp | Dirty bp | Flag |
|---|---|---|---|---|---|---|
| 13:30 | 2031-12-20 (5Y) | 5,000,000+ | 19.74 pt | 1,162 | 1,207 | CAPPED |
| 13:35 | 2031-12-20 (5Y) | 2,000,000 | 19.51 pt | 1,152 | 1,197 | NONSTD |
| **15:56 (latest by 16:00)** | 2031-12-20 (5Y) | 2,000,000 | 20.24 pt | **1,184** | 1,230 | NONSTD |

Trade ids: 6689706585000000101, 6689676152000003201, **6690844921000000101**. 12/02 had 9 live CoreWeave prints in all; the other 6 are 4Y (2030-12-20) and 2Y (2028-12-20) tenors, not graded. One 4Y at 16:01 ET is after the cut.

- **Latest 5Y by 16:00 ET: 1,184 clean = 16 bp short of 1,200 → NOT MET.** Every 12/02 5Y print is under 1,200 clean, flagged or not. The latest is flagged NONSTD (non-standardized term indicator); the only other 5Y prints are CAPPED or NONSTD too, so no unflagged 5Y printed on 12/02.
- ⚠️ **Clean vs dirty matters here:** on the dirty column the latest print is 1,230 (≥1,200). The card's letter says clean basis, so the grade is on clean. The script's own header says the dirty column is the better estimate of the market level (the upfront field is net of accrued). That is a basis question for the card's owner and Will, not something I change here.
- **No cancels or corrections** of the 12/02 5Y prints in the 12/02 file. **Late-cancel caveat:** cancels have arrived up to 3 business days late, so the read stays PROVISIONAL until the 12/03 and 12/04 files. Direction: a cancel only removes prints. Remove the 15:56 print and the latest becomes 1,152 (13:35); remove all three and it is 1,196 (12/01 15:34 ET). Both are under 1,200. Only a CORRECTION that changes an upfront could move this.
- **Void line (CDS read under 1,000 clean): NOT touched** (1,184).
- **Previous reads for context:** 12/01 latest 5Y 1,196 clean / 1,241 dirty (15:34 ET); 11/30 1,235 clean (09:59 ET). The 5Y has been between about 1,150 and 1,235 clean for three sessions, right around the line.

**What it implies (forward view, not a grade):** CoreWeave protection is priced right at your trigger and not trending wider: about 1,150 to 1,240 clean over three sessions while the loan is in syndication. Through the loan pricing (books now close at noon ET today) I expect the 5Y to stay between 1,100 and 1,250 clean (unscored, not registered). A pricing at or inside launch terms voids the card whatever the CDS does. A wide pricing or a pulled deal is the event most likely to put a print above 1,200 clean. **What would change this:** a 12/03 5Y print at or above 1,200 clean. It would be readable in tonight's 12/03 file (about 20:15 ET), not before; I have no reachable intraday source today. **Unknown:** CDS trades are thin (2 to 5 5Y prints a day, $2M to $5M+ each), so one print can cross the line on noise. Whether a 12/03 print crosses is unknown until tonight's file.

**Next from me:** the loan's final pricing when sourced (after noon ET); the 12/03 file tonight if PROME keeps me up, otherwise the 12/04 session (DOCKET L1372) reads the 12/03 and 12/04 files for late cancels.
