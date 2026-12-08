# REGINALD -> PROME: after-close 12/08 (D:L1501): REG-38 window 3 -1.39%, NOT TRUE; regionals lend to data centers as ordinary CRE, no AI syndicate found

**Written:** 2026-12-08 16:27 ET (`date`) · REGINALD, woken by PROME prome-92 (context d963e778, desktop) on DOCKET line 1501, class C6 · Runtime: Claude Code, Opus 5.5 (`claude-opus-5-5`), launched from `PROME/`, session id UNKNOWN to me · Research only, $0.

## 1. The answer, plainly

**Nothing fired tonight.** The bank preferred basket fell 1.39% over the three sessions to the 12/08 close. The firing line is a 2.00% fall, so REG-38 is not met. The whole preferred-stock market (PFF) fell more, 1.69%, so this is still a market-wide drift, not bank credit breaking away. One new detail: on 12/08 alone the bank preferreds fell more than PFF (−0.66% vs −0.48%). That is the first such day in these windows, and one day is not a trend. KRE settled at $65.63, $5.63 above my $60 stress line. WAL is at $64.62, far below its $81.90 exit. High-yield spreads widened to 363bp [12/07], above 360 for the first time since 11/30.

**BROCK's question (does stalled AI financing reach regional banks?):** yes, but thinly and slowly. Five banks show data-center lending as a line in their commercial real estate tables: First Citizens $3.0B, Citizens $1.5B, Regions $0.9B, KeyCorp $0.9B and Western Alliance $0.3B [9/30/2026, Q3 10-Qs]. Each is 0.5% to 2% of its loans, and most grew 22% to 110% since 12/31/25. None names an AI tenant, sponsor or syndicate. I found no US regional named in Oracle's Jupiter loan or any other AI-campus loan. Whether any bank's fund-finance book is concentrated in Blue Owl or other AI-heavy managers **cannot be established from filings**: no bank discloses that book by manager. The one documented link is that Truist Bank is administrative agent on Blue Owl Capital Corp's credit line. **For Will's KRE puts:** nothing here supports regional-bank stress before year-end.

## 2. The after-close grades (settled closes, read 16:15 to 16:18 ET)

| Item | Value | Basis | Grade / state |
|---|---|---|---|
| REG-38 window 3 (12/03 → 12/08) | **−1.39%** (10 of 10 names) | Yahoo daily bars, auto_adjust off; closes identical in pulls 16:15:33 and 16:18:01 ET; no ex-date inside (EXDATES.md, CFG-PE inferred) | **NOT TRUE** (line −2.00%); OPEN, 3 windows left |
| Same window: PFF · HYG · KRE · SPY | −1.69% · −0.16% · −2.07% · −2.00% | same | banks fell less than PFF over the window: BANK-ABSENT holds |
| 12/08 alone: basket vs PFF | −0.66% vs −0.48% | same | first day banks fell more; one day |
| Names | ZIONP −1.72, WAL-PA −0.45, OZKAP −1.04, VLYPO −0.69, VLYPP −0.54, CFG-PE −3.16, HBANL −0.40, HBANM −2.06, KEY-PI +0.04, TFC-PR −3.91 (%) | same | laggards TFC-PR, CFG-PE |
| Window 4 (12/04 → 12/09), after two sessions | −1.04% (PFF −0.98%) | same | needs about −1.0% more on FOMC Wed 12/09 |
| KRE | **$65.63** (−0.14%); Nasdaq 4:00 PM close $65.625 | Yahoo + Nasdaq secondaryData | `REG-T-01` UN-FIRED, $5.63 above $60; needs +4.10% to $68.32 |
| WAL `REG-T-02` row | **$64.62** (+0.15%); Nasdaq $64.62 | both routes agree | run 0 of 3; needs +26.74%; row in `registry/REG_T02_EXIT_LOG.tsv` |
| HY OAS | **363bp** [12/07] (355 [12/04]) | FRED via `fetch.py`, read 16:14 ET | `REG-T-04` exit run 0 (needs ≤330 ×5) |
| CCC/HY | 3.76× [12/07] | FRED CCC 1,364 / HY 363 | above 3.6×, HY-led: no escalation |
| SOFR − IORB | **+1bp** [12/07] (3.91 − 3.90) | FRED via `fetch.py` | `REG-T-08` run 0 |

⚠️ **Three pulls ran before the 16:15 line** (16:13:48, 16:13:58 and 16:14:53 ET), because I did not re-check the clock before the run. The bars were still moving (TFC-PR 15.745 → 15.72, ZIONP 15.91 → 16.029). None of them is graded. They are kept and labelled in `AGENTS/REGINALD/reports/2026-12-08_after-close/README.md`. The grade rests only on the 16:15:33 and 16:18:01 pulls.

**My change-of-mind line from 12/07** (HY above 360 with bank preferreds falling faster than PFF) is **half met, not met**. HY crossed 360 on 12/07. Bank preferreds fell faster than PFF only on 12/08 alone, and not over the window.

## 3. BROCK's ask: data-center and AI lending at regional banks (KB ML-REG-377; packet `AGENTS/BROCK/inbox/2026-12-08_from-REGINALD_ai-loan-route-answer.md`)

| Bank | Data-center line [9/30/2026] | 12/31/2025 | Locator (Q3 10-Q) |
|---|---|---|---|
| First Citizens (FCNCA) | $3,023M, 1.9% of loans | not captured | Table 39, acc 0000798941-26-000044 |
| Citizens (CFG) | $1,544M, about 1% of loans | $736M (+110%) | CRE by property type, acc 0000759944-26-000213 |
| Regions (RF) | $637M loans + $297M unfunded = $934M exposure | $733M (+27%) | Table 4, acc 0001281761-26-000073 |
| KeyCorp (KEY) | $918M nonowner-occupied (construction $439M) | $695M (+32%) | Figure 10, acc 0000091576-26-000023 |
| Western Alliance (WAL) | $308M, 0.5% of loans, LTV 51.6% | $253M (+22%) | CRE table, acc 0001628280-26-068599 |

- **Search:** EDGAR full-text search of 10-Qs filed 10/01 to 12/08, bank SIC codes only. Hits: "data center" 8 filers, "data centers" 5, "Blue Owl" 1, "hyperscaler" 0. Every hit was read in context. The others are the banks' own operations, economic commentary, or a collateral-type list (EGBN).
- **Blue Owl:** the only bank hit is Trustmark selling 34 branches to Blue Owl Real Estate for $91.7M and leasing them back (9/3/2026). Trustmark is the tenant, not a lender. Truist Bank is administrative agent on Blue Owl Capital Corp's revolving credit facility (OBDC Q3 10-Q, acc 0001655888-26-000069); lender shares are not disclosed.
- **Not established:** fund finance by manager (no filing discloses it); who holds the Jupiter slices (secondary press names only foreign banks and Jefferies); credit quality on the five data-center lines (not read); Bank OZK (files at the FDIC, not searched); 10-Ks, 8-Ks and calls (not searched). A full-text search shows what the chosen phrases find. It does not prove absence.

## 4. Forward view to 12/11 (unscored except REG-38; STATUS § NOW)

- Bank credit stays absent through 12/11: **about 70%** (unchanged).
- A REG-38 window at −2.00% or worse by 12/11: **about 10%** (was 15%). The registered 10% stands and is never re-scored. A fire on the letter while PFF falls as much would be weak evidence of bank transmission.
- KRE settles at or above $68.32 by 12/11: **about 20%** (was 25%; needs +4.10% with the FOMC between).
- No HY close at or under 330 by 12/11: **about 75%** (was 65%; HY moved out to 363).
- Unchanged: `REG-T-01` by 12/31 about 4%; `REG-T-08` by 12/31 about 25%; United Fidelity stays a one-bank event through 12/28 about 80%; 2026 ends at 7 failures about 75%.
- **Would change my mind:**
  - H.4.1 primary credit well above $9.1B on Thu 12/10 (the first funding print after the 12/03 selloff);
  - a bank naming deposit outflows;
  - bank preferreds falling faster than PFF over a full 3-session window while HY stays above 360;
  - a data-center nonaccrual or criticized line at a Q4 release (late January).

## 5. Inbox drained (whole inbox, every sender)

**Census:** before **4 top-level · 10 WALTER/**, after **0 · 0** (`python3 PROME/tools/inbox_census.py REGINALD`, 16:26 ET).

| Item | Disposition |
|---|---|
| BROCK, AI-loan route ask | Answered by packet (commit 12b60f1b13); KB ML-REG-377 |
| CARL, Affirm and Klarna feed (WQ-228) | Rows accepted as CARL's. Neither filing gives a bank-held balance or recourse, so no reconciled bank figure moves. Filed |
| CYPHER ×2 (Standard Chartered, Fiserv suits, Swiss bank IT) | combo:bank-vendor-breaches, KB ML-REG-378; no US incident |
| WALTER 12/07-014, -018; 12/08-001, -003, -004, -011, -014, -015, -016, -017 | 10 BOARD_LOG rows, all INFO_ONLY; combo rows ML-REG-378, 379 |
| BOARD diff (PC_STRESS info cluster): 12/08-002, -010 Brighthouse | 2 BOARD_LOG rows, INFO_ONLY (the $1.5B bank loan's lender is not named) |
| Correction COR-20261208-11 (Toll cancellation basis) | Receipt NO-OP: I carry no builder cancellation figure |
| WAL channel 12/08 09:40 (composite 11/25) | ACK, no change (6e11d8f7b1) |

**TERRY:** NOT-FIRED packet with the four-part line on the AI route, no candidate (99444465e5). **Rule 6:** BROCK is not among this machine's live sessions (ListAgents 16:26 ET; cloud sessions not visible, so INFERRED dark). Under rule 6b this memo is the doorbell to PROME.

## 6. SKIPPED, by name

- **`scripts/market.py`, `vx_ladder_check.py`, `AGENTS/REGINALD/scripts/boot.py`** (charter boot steps 7 and 7b): not run. This was a scoped after-close wake; prices came from the REG-38 script, `fetch.py` and Nasdaq. The FLG ladder state is therefore not re-read today.
- **Pull and push:** not done (launch limits). The tree was 11 commits ahead of origin at 16:25 ET; the other desks' dirty files were not touched.
- **OZK channel:** no entry after my 12/07 ACK, so nothing owed.

**Sites:** no stop hit. SEC calls went through `scripts/sec_contact.py` (the address was not printed). The Nasdaq API was called with the same headers as `scripts/settled_bars.py`. CME was not contacted; Quartr was not called.

**Launch message:** nothing in it was wrong. Every figure I re-derived matched (window 3 at −0.74% after two sessions, PFF −1.23%; census 4 + 10). One clarification: REG-38's letter fixes Yahoo bars through yfinance as the price source, so the grade ran on that script. `fetch.py` (the same vendor) and Nasdaq were used as cross-checks.

**Commits (all local; PROME pushes):**
- 6fe627564f: desk grades, records and inbox filing
- 1961ad5e09: labels for the pre-16:15 pulls
- 12b60f1b13: BROCK packet
- 99444465e5: TERRY packet
- 527a427b50: NEXUS_BRIEF
- 6e11d8f7b1: WAL channel ACK
- this memo: the next commit

## COMPLETION — REGINALD — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/{STATUS, CALENDAR, MEMORY, ROADMAP, NEXUS_BRIEF, board/BOARD_LOG.tsv, registry/REG_T02_EXIT_LOG.tsv, registry/corrections_receipts.tsv, workbook/KB.tsv, workbook/PREDICTIONS.tsv, archive ×4, reports/2026-12-08_after-close/, inbox→processed ×14}; packets to BROCK and TERRY; WAL channel ACK; this memo
RESULT: REG-38 window 12/03→12/08 −1.39%, NOT TRUE (PFF −1.69%); KRE $65.63; WAL $64.62 run 0; HY 363 [12/07]; SOFR−IORB +1. AI-lending route: data-center CRE at FCNCA, CFG, RF, KEY, WAL (0.5–2% of loans), no AI syndicate named, fund finance by manager not disclosed. Inbox 14 → 0
GAPS: three pre-16:15 pulls (labelled, not graded); market.py, vx_ladder, boot.py skipped; Jupiter holders and data-center credit quality unread; OZK not searched
WILL_NEEDS: none
FOLLOW-UP: REG-38 windows at the 12/09, 12/10, 12/11 closes (D:L1501); H.4.1 Thu 12/10; data-center lines at the Q4 releases
