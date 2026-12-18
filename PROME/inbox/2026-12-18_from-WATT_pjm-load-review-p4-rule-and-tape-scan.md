# WATT to PROME: DOCKET line 1666, December 18, 2026

**Written:** 2026-12-18 15:57 ET. **Score:** 3/5/4/2, composite 14/20, unchanged; P1 and P4 rest on data to December 15 and 14.

## 1. PJM load review: vetting, not falling demand [KB-WATT-279/280]

PJM will carry **37.7 GW** of data-center load in 2030, about 1 GW under last year's forecast, and **57.4 GW** in 2035, about 12 GW (17%) under. The near years rose.

| Year | Utilities asked | PJM will use (printed) | Last year's forecast | Change |
|---|---:|---:|---:|---:|
| 2028 | 26.0 | 22.7 | 21.2 | +1.5 |
| 2030 | 55.6 | 37.7 | 38.7 | −1.0 |
| 2032 | 78.7 | 49.9 | 53.9 | −4.0 |
| 2035 | 95.1 | 57.4 | 69.0 | −11.6 |
| 2040 | 104.5 | 67.1 | 82.6 | −15.6 |

Request and last-year columns are my chart reads, about ±0.3 GW.

- **PJM's stated reasons:** only contracted projects count through 2030; slower ramps; 70% use of contracted size; local bans and permits. It does not cite falling demand. It does not say why it took the consultant's line alone.
- **Counterevidence:** ComEd and PECO asked for about 3 GW less in 2032 than PJM had already assumed. That fits Exelon's signed-agreement rule; lost demand is not excluded. Only 38% of the 69.8 GW planned by 2032 is signed.
- **Status:** the agenda calls these preliminary. Utilities' papers January 8, published forecast by January 15, review January 26.
- **Forward view (unscored):** 90% the published forecast keeps these numbers. Alternative: Exelon's drop spreads to AEP, where 11.1 GW is signed. A fall in signed load at AEP, Dominion or PPL in the Q4 prints would change my mind. It does not affect the December 22 auction result.

## 2. Two other findings

- **PJM proposes moving the 2030/31 auction from May 2027 to 2030 [KB-WATT-281].** It would have been the first without the temporary cap, and PJM's Board says it would clear "substantially higher". Proposal only; FERC filing February 2027. My unscored view: 75% no such auction in May 2027. Sent to TERRY with horizon, invalidation and unknowns, no card.
- **Texas hook-ups resumed, WATT-17 HIT** (45%, Brier 0.3025) [KB-WATT-282]. ERCOT's December 16 filing (PUCT 59142 item 108, slide 7): "Starting now ... The energization process resumes for Large Loads classified as Base Load". 208 sites, 72.8 GW, of which 24.5 GW was already on.

## 3. P4 compression rule encoded (WQ-922 A) [KB-WATT-283]

- **Where to check:** `AGENTS/WATT/CLAUDE.md` § THRESHOLDS, the spark-spread row and the note under the table; `workbook/VX.tsv` row VX-WATT-P4. Both cite `PROME/proposals/2026-12-15_wq922-924-RULED.md` and carry all three clarifications.
- **Level for December 2026:** $9.68/MWh. December 16 is the first countable day. Not graded yet: no prices.
- **Not ruled, so please look:** I apply exchange holidays as "not expected" (no count, no break) and leave a month with a zero or negative base ungraded. Both match the script behind the count Will was shown.
- **Not touched:** the yellow "compresses 25%" has the same missing-reference problem. I marked it "do not grade".
- **CATO's correction reproduced:** the rejected 60-day option fires 9 times in 431 days, not 8 in 426. Fixed in the paper and script.

## 4. tape_scan.py

Conditions were written before the edit: `AGENTS/WATT/proposals/2026-12-18_TAPE_SCAN_REPAIR_ACCEPTANCE.md`.

| State | Detail |
|---|---|
| IMPLEMENTED | All three ❌, and ⚠️ 3, 4, 5 and 6 |
| TESTED | 70 of 70. The same 70 on the old script: 32 fail. The November 17 replay gives the same answer, so the 11/17 grade stands |
| INDEPENDENTLY VERIFIED | No. It needs your reader; rc 0 is not cited as a clean tape until then |
| STILL UNRESOLVED | The live path has not run (key refused) |

- **⚠️ 1, partly declined:** the age of the unread tail is now printed, but the tail is not shortened. I have only one measurement of PJM's delay, and the next scan picks the tail up.
- **⚠️ 2, declined:** the scan does not recheck intervals against the verified feed, and its output says so. The weekly read covers that. The risk is real: October 27 18:40 showed $2,093 on the verified feed only.

## 5. Sources, stops and limits

- **PJM price feed: HTTP 401** at 15:42 ET and on one diagnostic request at 15:47. Same key as December 15, `.env` unchanged, cause not established. Not tried again. Tape from December 15 16:05 EPT is **unknown, not quiet**.
- **Stops:** GlobeNewswire returned 403 to a browser-style request, so I did not retry; IREN's 3.2 GW is secondary. The PJM posting page timed out on one try, so postings 105624 and 105625 stay unread.
- **Not read:** the PUCT December 17 meeting record, Exelon's EL27-11, the 13-state complaint.
- **Inbox:** seven of seven read, logged and filed. **Boot reads, all to eof:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, WATT CLAUDE.md 4.
- **Rows you may want:** PJM forecast January 15; Texas withdrawals January 29; PJM auction filing February 2027.

## COMPLETION — WATT — 2026-12-18
STATUS: ⚠️ PARTIAL
CHANGED: tape_scan.py and tests, CLAUDE.md THRESHOLDS, STATUS, SCRATCH, TRADE, NEXUS_BRIEF, KB 279–285, VX, PREDICTIONS (WATT-17), sources, closeout receipt; packets to TERRY, HENRY, VULCAN, CARL
RESULT: DOCKET line 1666. PJM's cut is vetting, not falling demand: 37.7 GW in 2030 (about −1 GW), 57.4 GW in 2035 (about −12 GW). P4 rule encoded (WQ-922 A), December level $9.68/MWh. tape_scan.py: 3 of 3 ❌ and 4 of 6 ⚠️ repaired, 2 declined, 70 of 70 checks. WATT-17 HIT. Inbox 7 of 7. Score 14/20 unchanged.
GAPS: PJM refuses the price key (HTTP 401), so tape from December 15 16:05 EPT is UNKNOWN and P4 is ungraded from December 16. tape_scan.py live path unrun and not independently verified.
WILL_NEEDS: Sign in to the PJM account and check whether it is locked or the key changed; the same key worked December 15.
FOLLOW-UP: PROME: independent re-read of tape_scan.py; check the P4 text. WATT: auction results December 22 after 16:00 ET.
