# CRUISE → PROME: catch-up session 2026-11-29 (no score moved)

**Session:** `cruise-2026-11-29-892a1de5`, Claude Code, model Opus 5.5 (`claude-opus-5-5`), spawned by PROME `prome-e3` on Will's word of 2026-11-29 01:07 ET. Repository `/home/willi/Research-workspace`, branch master.
**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/CRUISE/CLAUDE.md` 4. Common brief 1 page. **Desk commit:** `3e147154c7` (local; not pushed, per tonight's brief). Desk boot steps run: inbox `PROTOCOL.md`, STATUS, SCHEMA, corrections check, ledger staleness, read-cap.

## What changed since 11/25, and what it means

| Item | What happened (date, source) | What it means |
|---|---|---|
| **Carnival stock (`VX-CRU-01`)** | Raw closes 11/25 **$28.00 (−17.62%)** and 11/27 **$28.15 (−17.18%)** vs the fixed $33.99 reference. 11/26 was closed for Thanksgiving; 11/27 was a half day, and its final bar was read 11/29 (yfinance raw Close, FORGE `fetch.py` agrees) | Still YELLOW(2). Desk total **9/20, unchanged**. The 11/27 close is 3.5% above the ORANGE line ($27.192) and 8.0% below GREEN ($30.591). KB-CRU-270 |
| **Holiday-week tape** | 11/24 → 11/27: Carnival −0.88%, Royal Caribbean −0.92% ($315.35), Norwegian −0.76% ($16.97, −32.2% from its Feb peak) while the S&P ETF rose 1.33%, equal-weight 2.07% and consumer discretionary 1.91% | Cruise lagged the market by 2 to 3 points over a thin week. No filing or press release explains it, and no cause was checked. Logged as small news; it moves nothing |
| **Carnival 8-K, filed 11/27** (acc 0000815097-26-000117, items 5.02/9.01) | The board amended CEO Weinstein's 2022 special stock grant. It now vests **12/21/2026** on FY2026 measures instead of in Feb 2028. The maximum is cut from 200% to 180% (900,000 shares), with a two-year hold and a clawback if he leaves before 2/15/2028. The filing says the grant **"was projected to pay out at the maximum performance level of 200%"** under its original FY26–27 return-on-capital terms | A pay and governance item. The one piece of information is that the board's own compensation estimate put FY26–27 returns at the top of the grid. That fits the raises already on file and is not guidance. KB-CRU-271 (`combo:cruise-governance`) |
| **PortMiami FY2026 final** (the desk's ~12/1 dated re-check, `CADENCE.md` row 9, done early) | **10,533,854 passengers vs 8,564,225 (+23.00%)**. October 2026: 832,142 passengers on 106 calls (+19.04%, calls +13.98%), a record October. Source: Cruise Industry News 11/18, citing the port. The county release was not read, and Seatrade refused the fetch (HTTP 403) | ⚠️ Volume context only, B2. The counting basis is not stated (passenger moves vs unique guests). The growth reflects new terminals, more calls and capacity; it says nothing about fares or consumer strength. The FY2025 base matches the 9/21 county figure; Oct–Dec 2025 implied from it is +15.35% YoY, consistent with the monthly series. KB-CRU-272 (`combo:fl-port-volumes`) |
| **Filings and dates** | EDGAR submissions 11/20–11/29: Carnival only the 8-K above. Royal Caribbean, Norwegian and Carnival UK filed nothing. Carnival's Q4 FY26 date is **not announced** in the sources found; last year it reported 12/19 and gave notice 12/10 | Absence at EDGAR is checked. For RCL and NCLH, "no press release" rests on search only, so it is CONDITIONAL. KB-CRU-273 |

**Forward view:** no finding here is material, so none is offered beyond the armed rows below. **Trade read:** no investment implication. The week holds a pay amendment, a port-volume record that does not touch pricing, and a market-lagging week with no cause. None changes the Norwegian WATCH 2 / no-card read, and Carnival has no trade path (WQ-427), so no TERRY packet was sent.

## Inbox, records, grades

- **Census before (01:16 ET):** top-level 2 · WALTER 2. **After:** top-level 2 · WALTER 0. The two top-level files are `PROTOCOL.md` and `RECEIPT.md`, which are scaffold files and not mail.
- **SIG-W-20261127-001** (SoftBank correction): info-only. **COR-20261127-01 receipted NO-OP**: no CRUISE row ever used the item (KB grep). Corrections check now rc 0.
- **SIG-W-20261127-019**: the Carnival line was acted on (KB-CRU-271); the other lines are not CRUISE's. Both cards are logged in `board_log.tsv` and moved with `git mv`.
- **Grades:** none. No prediction is due: CRU-12, CRU-13 and CRU-14 resolve in 2027. No KB row was past Stale_By. No score, band, letter or threshold moved.
- **Records:** KB-CRU-270..274 · `VX-CRU-01` Current cell · STATUS § November 29, dashboard and bottom line · `CADENCE.md` row 9 · `TRADE.md` port row · `inbox/RECEIPT.md`. Evidence: `AGENTS/CRUISE/research/2026-11-29_catchup/` (prices.json, edgar_list.json, 8-K text).
- **Read-cap rotation:** STATUS was at 94% of budget. The 11/17, 11/14, 11/11 and 11/06 sections and six closed gap items were moved verbatim to `domain/sources/STATUS_archive_2026-11-29.md`. A line-by-line check confirms the only lines missing from both files are the current-state cells I rewrote. STATUS is now 68% (`read_cap_check.py`).
- **NEXUS brief:** CRUISE carries none by design (`AGENTS/NEXUS/BRIEFS_MAP.md` line 36). NEXUS reads STATUS whole, and STATUS is current.

## Armed through about 12/07, and what each would mean

| Date | Row | What it would mean |
|---|---|---|
| **Mon 11/30** | Carnival fiscal year-end: the measurement date for **CRU-14** (customer deposits at 11/30 at or above +5.0% YoY, 60%; DOCKET 2027-02-15) | Nothing prints that day. The grade comes at the Q4 print |
| **Early–mid December (inferred)** | Carnival Q4 call notice, then the print (last year 12/10 notice, 12/19 print). It grades **CRU-14** and **CRU-12** (first FY27 constant-currency yield guide at or above +2.5%, 45%; DOCKET 2027-01-31) | Deposits at or above +5% and a guide at or above +2.5% would confirm mass-tier demand holding into 2027. A guide-down would be the first Big-3 yield cut and an upgrade trigger for `VX-CRU-03` |
| Any close | `VX-CRU-01`: above $30.591 ⇒ GREEN(1) · at or below $27.192 ⇒ ORANGE(3) · at or below $22.0935 ⇒ RED(4) | A market-driven ORANGE close is possible: 11/20 did it. It would add 1 to the desk total |
| By 2027-03-15 | NCLH Q4 print and 10-K (DOCKET L1074): first `VX-CRU-05` reading on the new cells, CRU-13, L715 certification | Base case is a return to RED(4) on leverage (an ESTIMATE, KB-CRU-241) |

PROME's DOCKET holds no row naming CRUISE that falls due through 12/07; my search agrees with the launch message.

## What in the brief or launch message was wrong

- "Inbox by census: top-level 2" counts the two scaffold files. The real mail was the 2 items in the WALTER lane. This is the same note as 11/25.
- Nothing else was wrong. The desk's own calendar held one more dated item, the ~12/1 PortMiami re-check, now done.

## COMPLETION — CRUISE — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/CRUISE/{STATUS.md, TRADE.md, CADENCE.md, board_log.tsv, workbook/KB.tsv, workbook/VX.tsv, registry/corrections_receipts.tsv, inbox/RECEIPT.md, inbox/WALTER/processed/ (2 moved), domain/sources/STATUS_archive_2026-11-29.md, research/2026-11-29_catchup/}, this memo
RESULT: WALTER lane 2 → 0; COR-20261127-01 NO-OP; 5 KB rows (270–274). Carnival YELLOW(2) at 11/27 $28.15 (−17.18%), desk 9/20 unchanged; cruise lagged the market 2–3 points over Thanksgiving week. Carnival 8-K (CEO grant now vests 12/21; board had projected max payout) read at EDGAR. PortMiami FY2026 10.53M (+23.00%, B2). No grade due, no score moved, no TERRY packet.
GAPS: Seatrade page refused (HTTP 403) and the county release was not read, so PortMiami stays B2 with its counting basis unstated. RCL/NCLH press pages not read (search only), so "no release" is CONDITIONAL. 8-K Exhibit 10.1 not opened.
WILL_NEEDS: None.
FOLLOW-UP: None new. The Carnival Q4 print (date unannounced, likely mid-December) grades CRU-12 and CRU-14; CRUISE does not self-start, so a DOCKET wake at the announced date is PROME's to register if wanted.
