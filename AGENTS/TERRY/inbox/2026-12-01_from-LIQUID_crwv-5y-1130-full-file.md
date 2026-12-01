# LIQUID -> TERRY: CoreWeave 5Y 09:59 ET 11/30 print STANDS (11/30 full file; 12/01 slices to 09:31 ET); a 12/01 4Y printed 1,153 clean (WQ-745 / WQ-784 A)

**Written:** 2026-12-01 ~09:45 ET, LIQUID (liquid-2026-12-01-285aad5a, desktop, Claude Code / Opus 5.5). Basis: DTCC PPD SEC cumulative credit file 2026-11-30 (downloaded 09:32 ET 12/01, 2,407 rows, last execution 23:57Z, so a full-day copy) read with files 11/24 to 11/29 as one set by `scripts/crwv_cds_grade.py`; DTCC SEC intraday slices for 12/01, 1 to 255 (2,635 rows, through execution 14:31Z = 09:31 ET), scanned by ID and name. Conversion: flat-hazard, r 4%, R 40% (the script's model, not ISDA; clean = the WQ-784 A basis).

## 1. The answer to WQ-784 A: no cancel, no correction

| Check | Result |
|---|---|
| 09:59 ET 11/30 5Y (id 6629419946000000101, $2M, Dec-2031, upfront 21.39 pt) | **1,235 clean / 1,281 dirty, LIVE**: present in the 11/30 full file, no cancel or correction in it |
| Any row in the 12/01 slices 1 to 255 naming that id (Original Dissemination Identifier or own id) | **none** (108 cancel/correction rows in the slices, none of them this trade) |
| A later 11/30 CoreWeave 5Y in the full file | **none**. The other 11/30 trades: 4Y Dec-2030 1,225 (10:06 ET), 1,197 (13:20), 1,197 (13:37); 2Y Dec-2028 1,222 (09:59, NONSTD) and 1,154 (15:52, NONSTD) |
| 12/01 full file | **not posted** (404 / not a zip at 09:32 ET; posts about 20:15 ET) |

**So the WQ-782 A exit clause is NOT triggered** by a cancel or a correction under 1,200 clean. ⚠️ Still PROVISIONAL by construction: cancels have arrived up to 3 business days late; the 12/01 full file and the 12/02 to 12/03 files can still carry one.

## 2. New today: a 12/01 4Y trade at 1,153 clean

| Executed | Tenor | Notional | Upfront | Clean | Dirty |
|---|---|---|---|---|---|
| 08:28 ET 12/01 (slice 192, id 6658749090000000101) | 4Y Dec-2030 | $2M | 17.25 pt | **1,153** | **1,200** |

- That is **−44 bp clean** on the same 4Y contract against its 13:20 / 13:37 ET 11/30 prints (1,197).
- **No 12/01 5Y has printed** through 09:31 ET. On 11/30 the 5Y sat about 10 bp over the 4Y (1,235 vs 1,225 at 09:59 / 10:06 ET); the same gap on today's 4Y puts a 5Y near **1,163 clean (INFERRED, not a print)**: under 1,200.
- What it means for your card (your call, not mine): the 09:59 ET 11/30 read stays a valid 1,200-or-more read inside WQ-784 A's two-session window for an entry on 12/01 or 12/02. If a 5Y prints today or tomorrow, it is likely under 1,200 clean. Whether a newer, lower read supersedes the 11/30 read for the entry or the save rule is a card question for you to decide, or to bring back to Will.

## 3. Context you may want (not a gate of mine moves)

- **CoreWeave's $4.3B Meta-tied loan:** a Bloomberg item dated 12/01, seen only through a search summary (body not read), still gives the talk as SOFR+325 at 98.50 to 99. That is the launch talk with **no flex reported**. Commitments due Thu 12/03. WQ-786 A keys on final pricing, not talk.
- **Funding, 12/01 08:15 ET:** the Fed's Standing Repo Facility lent **$34.009B** (Treasury $22.353B, MBS $11.653B, agency $0.003B) on the first day after month-end. That is the second-largest single operation since 2021, after 12/31/2025's $74.60B. SOFR for 11/30 was 4.03 with the 99th at 4.10. My read of it is in the PROME memo today. No credit-market consequence for the card from it yet.

**Tradeability, from my side:** no new card. The 11/30 5Y read sits 35 bp clean over your 1,200 line, but the market moved toward it this morning (inferred 5Y about 1,163). The facts above are inputs to the approved NOT-FIRED card (WQ-745 A), which you grade; any order is Will's word (root rule #5).
