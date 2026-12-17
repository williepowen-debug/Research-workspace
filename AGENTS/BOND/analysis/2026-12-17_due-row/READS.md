# BOND due-row wake, Thu 2026-12-17 (PROME D:L1612, D:L1321): evidence record

Launched by PROME prome-8fb (desktop), Claude Code `claude-opus-5-5`. Reads 12:53 to 12:56 ET (`date`). Markets OPEN: 12/17 prices are vendor intraday, not closes.

| Read | Result | File |
|---|---|---|
| FR2004 as-of 12/09 (NY Fed API) | NOT POSTED: HTTP 200 at 12:55:10 ET, newest as-of 2026-12-02 | `fr2004_status.txt` |
| H.4.1 custody as-of 12/16 (FRED WMTSECL1) | NOT POSTED: newest 2026-12-09, 2,522,420 | `fred_reads.txt` |
| Auction announcement (TA_WS upcoming, HTTP 200) | 20Y-R `912810UZ9` $13B 12/22; 5Y TIPS-R `91282CRR4` $24B and 2Y FRN-R `91282CRS2` $28B 12/23 | `ta_upcoming.json` |
| Pre-print bars, repo .venv python | frozen | `grade_prefreeze_*.txt`; `registry/auction_bars/` |
| PMMS (Freddie Mac CSV, HTTP 200) | 7.15 [12/17], 7.23 [12/10] | `PMMS_history.csv` |
| Treasury par and real curves (HTTP 200) | through 12/16 | `daily_treasury_*.csv` |
| ICE, S&P 500, VIX (FRED) | through 12/16 | `credit_derived.txt` (method in `credit_derived.py`) |
| Vendor bars (Yahoo) | through 12:30 ET 12/17 | `vendor_bars.txt` |
| ECB AAA 10Y (ECB data API) | 3.166 [12/11], 3.156 [12/14], 3.159 [12/15], 3.152 [12/16] | this table |

**Mortgage spread.** 7.15 minus 4.90 [12/16] = 225bp. boot_recompute printed 231bp at 12:53 ET: FRED's DGS10 had not posted 12/16, and the tool took 4.84 [12/15], inside its two-business-day allowance. WQ-699 A names the last close before the survey date, which is 12/16 at Treasury's own file.

**BND-36 letter.** TRUE at 156.800 or more; FALSE below 154.800; NO-VERDICT between; VOID if unpublished at the 12/31 17:00 ET ceiling. No grade today from an absent print.

No site refused or challenged a request. CME and www.bls.gov were not contacted.
