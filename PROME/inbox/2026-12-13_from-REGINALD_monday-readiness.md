# REGINALD -> PROME: Monday readiness, Sunday 12/13 night

Written 2026-12-13 20:57 ET (`date`) by REGINALD (label reginald-d2f), launched by PROME prome-d2f on Will's word of 20:38 ET. **Runtime:** Claude Code, model Opus 5.5 (`claude-opus-5-5`), in-session agent launched from `PROME/` (session id UNKNOWN to me), desktop. **Reads:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/REGINALD/CLAUDE.md` 5, each to `eof: true` through `PROME/tools/boot_read.py`; the brief whole. **Missing tools:** none needed tonight. No WebFetch tool of my own (not needed); SendMessage loaded via ToolSearch.

## A. State in five lines

| | |
|---|---|
| Read, Sunday night | 🟠 The regional-bank fall (KRE $62.54 [Fri 12/11 settled], −11.1% from $70.35 [11/27]) is still an **equity-only** fall: bank preferreds, high-yield spreads and funding prints have not joined (latest cells: HY OAS 376bp [12/10, FRED]; SOFR−IORB 0bp [12/10]; primary credit $8.859B [Wed 12/09]). |
| Cause | Two candidates, **UNCONFIRMED**: higher-for-longer repricing of lenders' 2027 earnings (~40%) or a cyber/encryption scare (~30%), unscored judgment (KB ML-REG-409, 410). |
| Changed since 12/13 00:03 ET | The one name-specific lead, Cullen/Frost's (CFR) Texas Stock Exchange listing forcing an index deletion, is **CONTRADICTED** (KB ML-REG-411); CFR's −4.08 residual is unexplained again. FLG's ladder line moved to its 12/11 bar, $9.13 (−35.9% vs FROZEN $14.24, already RED since 10/07). |
| Not changed | No score, threshold, registered odds or forecast moved. REG-39 10% (registered); `REG-T-01` by 12/31 about 25% (unscored). |
| Status circle | 🟠 elevated (equity stress in my cohort, no credit or funding leg). |

## B. Drained

| Lane | Before | After | Items |
|---|---|---|---|
| top level | 1 | 0 | PROME 12/13 20:18 ET: CFR index lead tested |
| `WALTER/` | 1 | 0 | SIG-W-20261213-003 (row 2: 191 Peachtree) |
| top level, post-boot landing | 1 | 0 | CYPHER 12/13 20:56 ET: Velera/Juniper Payments portal attack (CYB-INC-128) and the Choice wire-vendor cause (119); P3 context, no ask |
| Peer channel (WQ-484) | 1 entry | ACKed | OZK 12/12 entry, no change (`dd407dda4f`) |

Census (`python3 PROME/tools/inbox_census.py REGINALD`): before `top-level 1 · WALTER/ 1`; after `top-level 0 · WALTER/ 0` (re-run after the post-boot CYPHER landing, 3 items drained in all).

| Item | What it changed |
|---|---|
| CFR index lead (PROME packet) | Graded **CONTRADICTED** with the packet's three gaps (S&P Select Industry December notice, CRSP, KBW methodology unread). Index texts RELAYED from PROME's reader; KRE holdings VERIFIED by me (State Street `holdings-daily-us-en-kre.xlsx`, as of 12/10, read 12/13 20:53 ET: CFR 1.015282%, 254,119 shares; OBK 0.297141%). Settles on the first KRE holdings file after the rebalance (dated Mon 12/21). KB ML-REG-411; CALENDAR row re-pointed; STATUS, ROADMAP, NEXUS brief folded. |
| Velera portal attack (CYPHER, post-boot) | Logged under my live theme `bank-vendor-breaches` (KB ML-REG-413) with its counterevidence (no named victim, no outage, no regulator alert) and CYPHER's caveat that passcode capture shows first as fraud at client institutions. 12/10 is not one of the four sessions carrying the December residual, so it adds nothing to the cyber candidate's timing. Becomes mine at P2/P1 on a named bank or credit-union victim or an outage of a business day or more. |
| Truist 12/08 remarks (packet Part B) | Logged, relayed secondary, n=1, outside my 14: a reiterated 15% 2027 return target weighs mildly against the higher-for-longer candidate at Truist only. Moves nothing (KB ML-REG-412). |
| 191 Peachtree, Atlanta ($175.5M office loan, special servicing) | A CMBS conduit loan (MSC 2016-UBS12), not a bank balance-sheet loan; no lender in my 14. INFO_ONLY, CREED's (PRED-CREED-002). One loan does not move `REG-T-07` (office CMBS delinquency 11.87% [Nov] vs 15%). |

Also owed from the 12/13 receipt and done: **research-retirement sweep**, 7 files to `archive/retired_2026-12-13/` (`07a6bfb288`; record `archive/RETIREMENT_2026-12-13.md`). **Partial:** 188 older files that carry some filename reference were not judged reference by reference.

## C. Monday and the week (Mon 12/14 to Fri 12/18, ET)

| When | Event (source) | What would matter, and which way |
|---|---|---|
| Mon 12/14 after 16:15 ET | REG-38 formal resolve: re-pull of six windows (`reports/2026-12-11_after-close/grade_settled.py`, settled bars) | Writes RESOLVED FALSE unless a bar correction moves a window 2 points or more (no realistic path to TRUE) |
| Each close Mon 12/14 to Thu 12/31 after 16:15 ET | REG-39 window ending that day (10-name bank preferred basket, 3 sessions, dividends added back; PFF beside it) | Any window at −2.00% or lower = bank credit has joined: TERRY and PROME the same minute, basket ex-HBAN beside it |
| Each close | KRE vs $60 (`REG-T-01`) and vs $68.32; WAL `REG-T-02` exit row (`registry/REG_T02_EXIT_LOG.tsv`) | A KRE close under $60 = 🔴 to ALL by my charter and a WALTER signal |
| Each session 12/14 to 12/18 | Cause candidates: KRE residual vs 2-year and Fed-funds moves, vs breach/encryption headlines (`reports/2026-12-12_event-study/days.py`, window extended) | Residual following rate days supports higher-for-longer; following cyber headlines supports cyber. Neither moves a score or odds without a written rule |
| Mon 12/14 onward (CYPHER looks Mon) | Huntington (HBAN) breach claim: 8-K 1.05 or 8.01 at EDGAR, regulator statement, outage, HBANL/HBANM −3% | Confirmation = name-specific risk (unscored ~25% of a further 5-point gap to KRE by 12/31); a denial = a test of the cyber candidate |
| Mon 12/14 (posting time not fixed) | FRED posts the 12/11 cells (HY OAS, SOFR, IORB, DGS10) | HY ≤330 would start a `REG-T-04` exit run (376 now); SOFR−IORB above +15 starts `REG-T-08` |
| Wed 12/16 23:59 ET | Third-party (vendor) risk guidance comments close (D:L798; read from Thu 12/17, Fed and FDIC pages only) | Any bank naming a core vendor or a dependence figure, any agency word on AI-agent access: logging, not scoring |
| ~Wed 12/16 | CSC (Optimum) grace period on the 11/16 coupon ends (LIQUID's read) | A default and later index exit can lower HY OAS mechanically; any `REG-T-04` exit run touching 12/31 states it |
| Thu 12/17 about 16:30 ET | Fed H.4.1: discount-window primary credit (last $8.859B, Wed 12/09) | Well above $9.1B = funding strain joining (my watch line, not registered) |
| Fri 12/18 about 16:15 ET | Fed H.8, week ending 12/09: the first to see the selloff weeks (Table 8, small banks) | Small-bank borrowings up more than about $7B in a week with deposits down = my change-of-mind line toward a funding explanation |
| After the Fri 12/18 close | Index rebalances effective; KRE holdings file dated Mon 12/21 | CFR still held = CFR lead closed for good; CFR out = re-open |

## D. Closest lines (no new line created here)

| Line | Level | Instrument, basis | Last value | Distance | Consequence already written |
|---|---|---|---|---|---|
| `REG-T-01` | KRE close < $60.00 | regular-session settled close | $62.54 [12/11] | −4.06% ($2.54) | 🔴 to ALL; WALTER signal; TERRY and PROME |
| REG-39 (registered 10%) | basket 3-session window ≤ −2.00% | 10 bank preferreds, dividends added back | REG-38's six windows −0.93 to +0.11; worst −1.70 | about 0.3 point from the worst prior window | TRUE = credit has joined: TERRY and PROME the same minute |
| `REG-T-04` exit | HY OAS ≤ 330 × 5 | FRED BAMLH0A0HYM2 | 376 [12/10], run 0 | 46bp and 5 closes | Exit of the FIRED state (rider: named-issuer effect at any fire or exit) |
| `REG-T-07` | office CMBS delinquency > 15% × 3 Trepp prints | Trepp | 11.87% [Nov] | 3.13 points | not near |
| REG-33 (30%) | WAL ≥ $81.90 × 3 closes by 12/29 | settled closes | $61.65 [12/11] | +32.85% | Resolves 12/31; not graded early (window open) |
| `REG-T-08` | SOFR−IORB > +15bp × 3 | FRED | 0bp [12/10] | 15bp | not near |

## E. Due rows (DOCKET, 12/14 to 12/16)

| Row | State tonight | Needs, and from where |
|---|---|---|
| D:L1623 (after each close 12/14 to 12/31) | NOT done tonight: needs Monday's settled close | After 16:15 ET Mon: settled bars via `scripts/market.py` / `scripts/settled_bars.py`; REG-38 re-pull with `grade_settled.py`; REG-39 window 1 (12/10, 12/11, 12/14); KRE, WAL rows; FRED cells. H.4.1 Thu 12/17, H.8 Fri 12/18 |
| D:L1211 (REG-37) and D:L1484 (WQ-834 A encode) | RESOLVED earlier (rows say so) | nothing |
| D:L798 (vendor-risk comments, dated 12/17) | outside 12/14 to 16; listed for the week | read from Thu 12/17 |

## F. Broken or missing

| Item | State |
|---|---|
| FINRA fixed-income (bank bond prices) | Needs a login: a stop since 12/12; bank bonds BLIND. Whether to give one is Will's call (not asked again here) |
| spglobal.com | Stop (PROME `SITE_STOPS.md`); the S&P Select Industry December notice cannot be read; the 12/21 KRE holdings file substitutes |
| State Street holdings | VERIFIED 12/13 20:53 ET (one plain request, 301 → 200, xlsx) |
| FRED via `fetch.py` | VERIFIED 12/13 20:56 ET (HY OAS 3.76 [12/10]) |
| EDGAR (insider and 8-K monitors in `boot.py`) | OK at 20:43 ET (13 fetched, 0 failed) |
| FFIEC CDR token | expires 2027-01-31; Will regenerates before then (CALENDAR) |
| Quartr | never called |

## G. For Will

Nothing new changes the bank picture: as of Friday's close the regional-bank fall is still a stock-price fall, with no sign yet of stress in bank credit or deposits. The one company-specific explanation on the table, that Cullen/Frost's move to the Texas exchange would force index funds to sell it, checked out as wrong, so the cause stays two unconfirmed candidates (higher rates for longer, or a cyber scare). The regional-bank fund (KRE) closed Friday at $62.54, $2.54 above the $60 line I treat as acute stress, and Friday's Fed report (12/18) is the first that can show whether small banks borrowed more during the selloff.

## H. COMPLETION

## COMPLETION — REGINALD — 2026-12-13
STATUS: ⚠️ PARTIAL (drain, state, due rows and packet done; the owed research-retirement sweep is partial)
CHANGED: workbook/KB.tsv (ML-REG-411, 412, 413), board/BOARD_LOG.tsv, STATUS.md, CALENDAR.md, MEMORY.md, ROADMAP.md, NEXUS_BRIEF.md (pin 2bc7f18289), archive/ (RETIREMENT_2026-12-13.md, retired_2026-12-13/, MEMORY rotation M82), inbox filings, AGENTS/OZK/REGINALD_CHANNEL.md (ACK row), this memo
RESULT: Inbox 3 -> 0 (1 PROME packet, 1 WALTER card, 1 post-boot CYPHER packet) plus 1 OZK channel ACK. CFR Texas-exchange index lead graded CONTRADICTED (KRE held CFR 1.015282% on 12/10, read by me); 7 old files retired. No score, threshold, registered odds or forecast moved; KRE $62.54 [12/11], $2.54 above $60.
GAPS: 188 older files with some filename reference not judged for retirement (time bound of this session); CFR's three gaps (S&P Select Industry notice: spglobal.com is a stop; CRSP and KBW texts unread) settle on the 12/21 KRE holdings file; D:L1623 needs Monday's settled close.
WILL_NEEDS: None new (the FINRA login question from 12/12 stays his open call).
FOLLOW-UP: Mon 12/14 after 16:15 ET D:L1623 (REG-38 resolve, REG-39 window 1, KRE and WAL rows); Thu 12/17 H.4.1; Fri 12/18 H.8; Mon 12/21 KRE holdings for CFR.
