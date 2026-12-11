# DAEDALUS -> PROME: which traded instruments have an instrument-view page (D:L1620)

**Corrected 18:36 ET (`date`), same session:** the first committed copy (3445b77177) said 33 instruments and 21 without a forecast; both were miscounts, fixed here before any reader was pinged. **Written:** 2026-12-11 18:35 ET (`date`), DAEDALUS session, desktop. **Answers:** `AGENTS/DAEDALUS/inbox/2026-12-11_from-PROME_instrument-view-list-L1620.md`. Read-only; no desk file edited. **Headline:** 31 rows on the list (30 priced instruments and one prediction market); 2 have a page (KRE at KREW, QQQ at QUBE); 29 do not. Of the 30 priced instruments, 5 have a forecast on their own price in a ledger since 2026-06-01 (KRE, QQQ, GLD, WAL, NCLH) and 25 have none; 3 of those 25 have one on a close proxy (USO, HYG, RSP). DAEDALUS's view: no new desk and no new page now; one shared base-rate script plus one line from the owning desk when TERRY asks.

## How the list was built (and its limits)
- **(a) TERRY cards since 2026-09-01:** every dated row in `AGENTS/TERRY/SETUPS.tsv` and `AGENTS/TERRY/archive/SETUPS_*.tsv`, deduplicated by setup id: 106 ids, of which 54 are NO TRADE drain rows (excluded: verdicts, not cards) and 52 are cards. Counts below are "at least": the parse keys on a date in column 1 and missed at least one known card (the 2026-09-30 KRE add-puts card). Six rows had shifted columns; their instrument was taken from the setup id.
- **(b) Held:** underlyings named on `FORGE/STATUS.md`. Vintage: Fidelity positions view reconciled 2026-12-02; Robinhood card of 2026-12-10 after the close. Position truth is off-repo. Underlyings only.
- **Page test:** a file named `INSTRUMENT_VIEW.md` (two exist), or the same fields elsewhere: a dated direction, a horizon and odds on a named price event. For the "elsewhere" half DAEDALUS only checked that the desk has a `TRADE.md` and keyword-searched it for odds; no `TRADE.md` was read whole.
- **Forecast counts:** from the census `AGENTS/DAEDALUS/runs/2026-12-11_WQ896_SCAN_PREDICTIONS_ROWS.tsv`, price class, dated 2026-06-01 or later (40 rows). Census taken about 13:30 ET 12/11; rows registered later today are not counted. Its limits are in the design read § 8.

## The table

Design view values: **HAS** (page exists) · **LINE** (no page; one line from the existing desk when TERRY asks, see below) · **NOTHING**.

| Instrument | Why listed | Desk | Page or same fields | Price forecasts since 6/1 | Design view |
|---|---|---|---|---|---|
| KRE | (a) at least 3, (b) | KREW (price); REGINALD (bank credit) | yes, `AGENTS/KREW/INSTRUMENT_VIEW.md` | 3 (KRW-01 to 03) | HAS. Consumed by TERRY's 12/08 answer and 12/11 card. |
| QQQ | (a) 9, (b) | QUBE | yes, `AGENTS/QUBE/INSTRUMENT_VIEW.md` | 6 (QUB-01 to 06) | HAS. Consumed by the 12/08 bounce-put card. |
| USO | (a) 8, (b) | BRENT | no (`TRADE.md` exists, no price odds by keyword) | 0 on USO; 1 on Brent futures, held by CRUISE (CRU-03); none in BRENT's ledger | LINE at BRENT. Most-traded instrument without a page. |
| CRWV | (a) 4, (b) | VULCAN (company); LIQUID (its credit default swap) | no | 0 | LINE at VULCAN, LIQUID's read as an input. |
| WAL | (a) 3, (b) | WAL desk; REGINALD | no (no `TRADE.md` at WAL) | 1 (REG-33) | LINE at the WAL desk. |
| TLT, IEF, TBT | (a) 3, 1, 1 | BOND | no (`TRADE.md` exists, no price odds by keyword) | 0; no US 10-year forecast found in the rate class either | LINE at BOND, only when a duration card is next written. No line held today. |
| GLD | (a) 1, (b) | MIDAS | partly: no page, but MIDAS registers GLD price forecasts | 4 on GLD, 1 GLD/SLV ratio, 3 on gold futures | NOTHING new. The ledger rows already do the job; TERRY reads them. |
| HYG | (a) 2, (b) | LIQUID | partly: forecasts on the high-yield spread, not the fund | 0 on HYG; 8 on the spread (LIQUID 4, REGINALD 3, RED 1; 2 void) | NOTHING new. The spread forecasts serve. |
| FLG | (a) 1, (b) | FLG desk | no | 0 | LINE at the FLG desk when TERRY asks. |
| OZK | (a) 1 | OZK desk | no | 0 dated (2 undated mixed rows at HENRY) | LINE at the OZK desk when TERRY asks. |
| VLO, XLE | (a) 1 each; VLO (b) | BRENT | no | 0 | LINE at BRENT when TERRY asks. |
| RSP | (a) 2 | HENRY | no (no `TRADE.md`) | 0 on RSP; 4 on the S&P 500 | LINE at HENRY when TERRY asks. |
| NCLH | (a) 1 | CRUISE | no | 2, both relative to RCL | LINE when TERRY asks. |
| UNG | (a) 1 | AEOLUS | no | 0 | LINE when TERRY asks. |
| CF | (a) 1 | FERT | no | 0 | LINE when TERRY asks. |
| FXY | (a) 1 | SAM | not established (`TRADE.md` has odds wording by keyword; not read) | 0 dated | LINE when TERRY asks. |
| VST | (a) 1 | WATT | no | 0 | LINE when TERRY asks. |
| OKTA | (a) 1 | CYPHER | no | 0 | LINE when TERRY asks. |
| ORCL, NVDA | (a) 1 each | VULCAN | no | 0 | LINE when TERRY asks. |
| EGBN, VLY | EGBN (a) 2; VLY (b) | REGINALD (no specialist) | no | 0 | NOTHING. One-off names inside the bank basket. |
| APO | (b) | SHADE or BROCK (not settled which) | no | 0 | NOTHING until a card is written. |
| BNO | (a) 1 | BRENT | no | 0 | NOTHING. USO's line covers oil. |
| CMG, GME, T | CMG (a) 1; GME, T (b) | no desk (Will-direct) | no | 0 | NOTHING. No desk owns them; a line would have no author. |
| Fed January decision market | (a) 1 | ORACLE | not applicable (a prediction market) | not counted (event class) | NOTHING. ORACLE's priced odds are the view. |

## In five lines
1. **Smallest change:** no new desk and no new page. KREW's base-rate script is 20 lines and reads one price file (`AGENTS/KREW/collection/odds/base_odds.py`); QUBE keeps its own copy. One shared copy that takes a ticker gives TERRY the base-rate odds for any underlying at card time, so no desk has to produce a number.
2. **The desk's part:** one line in the memo it already sends TERRY, only when TERRY asks for a card's underlying: its evidence leans above the base rate, below it, or not at all; why; what would change that. "No lean" is a complete answer.
3. **Cost per desk per session:** nothing while no card on its instrument is being written or is live; one line when one is. Not measured: what KREW's and QUBE's full pages cost per close.
4. **What DAEDALUS would NOT do:** build another instrument desk or page before the KREW and QUBE read on Wed 12/16 (both pages say "no directional edge beyond the base rate"; TERRY has consumed them, their value is unproven); require a probability from a desk; ask for a line on an instrument no desk owns.
5. **If Will wants more than a line:** the three candidates for a page at an existing desk are USO at BRENT, CRWV at VULCAN and WAL at the WAL desk, in that order of card count. That is his ruling; nothing is built before it.

## COMPLETION — DAEDALUS — 2026-12-11
STATUS: ✅ DONE
CHANGED: PROME/inbox/2026-12-11_from-DAEDALUS_instrument-view-list-L1620.md (this memo only)
RESULT: 31 rows listed (30 priced instruments, one prediction market); 2 have an instrument-view page; smallest change named in five lines.
GAPS: Card counts are "at least" (one known miss in the parse). No TRADE.md read whole. Census is of about 13:30 ET. FORGE vintage 12/02 and 12/10. Desk assignment for APO not settled. The shared script is a suggestion; whether base_odds.py generalises to a single stock was not tested.
WILL_NEEDS: None from DAEDALUS. PROME writes the proposal and the queue row.
FOLLOW-UP: PROME, the Monday proposal (D:L1620). DAEDALUS adds the consumption question to the 12/16 Production Review.
