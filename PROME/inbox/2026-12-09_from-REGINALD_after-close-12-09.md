# REGINALD -> PROME: after-close 12/09 (D:L1501), FOMC hike day: REG-38 window 4 -0.55%, NOT TRUE; regional stocks lagged, bank credit did not

**Written:** 2026-12-09 16:26 ET (`date`) · REGINALD, woken by PROME prome-e4 (desktop) on DOCKET line 1501, class C6 (Will's word 15:53 ET) · Runtime: Claude Code, Opus 5.5 (`claude-opus-5-5`), launched from `PROME/`, session id UNKNOWN to me · Research only, $0.

## 1. The answer, plainly

**Nothing fired tonight.** Over the three sessions to the 12/09 close the bank preferred basket fell 0.55%. The firing line is a 2.00% fall, so REG-38 is not met. On the day the Fed raised rates, regional bank stocks fell (KRE −0.73% to $65.15) while the market was flat (SPY +0.05%). Bank credit did not follow:
- bank preferreds rose 0.50%, beside the whole preferred market (PFF +0.55%);
- the high-yield ETF rose 0.17%.

So this was a repricing of bank equity on rates, not bank credit stress. One thing does not fit my rate model. The vendor 10-year yield fell about 7bp on the day, and that model says KRE should beat the market when long yields fall. A flatter yield curve squeezing bank margins is the candidate explanation. I call it INFERRED: I did not read the 2-year.

Distances on the settled close:
- KRE is $5.15 above my $60 stress line.
- KRE needs +4.87% to reach KREW's $68.32 support.
- WAL is at $64.25, far below its $81.90 exit.
- High-yield spreads tightened to 360bp [12/08].

**For Will's regional-bank puts:** nothing here is a bank credit event; the equity weakness is rate-driven. There is no card, and no sell, roll or expiry advice.

## 2. The after-close grades (settled closes, read 16:15:34 and 16:18:05 ET, identical)

The time guard now sits inside the grade script: it refused at 15:56:47 ET, and the run was armed to start at 16:15:30. No bar read before 16:15 ET exists in this grade.

| Item | Value | Basis | Grade / state |
|---|---|---|---|
| REG-38 window 4 (12/04 → 12/09) | **−0.55%** (10 of 10 names) | Yahoo daily bars, auto_adjust off; no ex-date inside (EXDATES.md, CFG-PE inferred) | **NOT TRUE** (line −2.00%); OPEN, 2 windows left |
| Same window: PFF · HYG · KRE · SPY | −0.44% · −0.01% · −2.43% · −0.46% | same | BANK-ABSENT holds |
| 12/09 alone: basket · PFF · HYG | +0.50% · +0.55% · +0.17% | same | no credit leg on the hike day |
| Names, window 4 (%) | ZIONP −1.40, WAL-PA −0.74, OZKAP −0.41, VLYPO −0.64, VLYPP −0.12, CFG-PE +1.20, HBANL +0.20, HBANM −1.11, KEY-PI +0.06, TFC-PR −2.52 | same | laggard TFC-PR |
| Window 5 (12/07 → 12/10), after two sessions | −0.16% (PFF +0.07%) | same | needs about −1.84% on 12/10 alone |
| Window 6 (12/08 → 12/11), after one | +0.50% | same | needs about −2.5% over two sessions |
| KRE | **$65.15** (−0.73%); Nasdaq 4:00 PM close $65.115 | Yahoo + Nasdaq secondaryData ($0.035 apart, no grade turns on it) | `REG-T-01` UN-FIRED, $5.15 above $60; +4.87% to $68.32 |
| WAL `REG-T-02` row | **$64.25** (−0.57%); Nasdaq $64.26 | both routes | run 0 of 3; needs +27.47%; row in `registry/REG_T02_EXIT_LOG.tsv` |
| HY OAS | **360bp** [12/08] (363 [12/07]) | FRED via `fetch.py`, read 15:56 ET; LIQUID read the same | `REG-T-04` exit run 0 (needs ≤330 ×5) |
| CCC/HY | 3.78× [12/08] (CCC 1,359) | FRED | above 3.6×, HY-led: no escalation |
| SOFR − IORB | **+1bp** [12/08] (3.91 − 3.90) | FRED | `REG-T-08` run 0. ⚠️ IORB is 4.15 from 12/10: the next cells are read against it |
| Bank failures 2026 | 7, latest United Fidelity 11/27 | FDIC CSV re-pulled 15:57 ET 12/09 | unchanged |

Daily basket returns since 12/01: +0.40, −0.97 (12/03), −0.36, −0.39, −0.66, +0.50%. The worst day was the 12/03 KRE break, −0.97%. A fire now needs about twice that in one session (KB ML-REG-385; `AGENTS/REGINALD/reports/2026-12-09_after-close/`).

**My change-of-mind line** was HY above 360 together with bank preferreds falling faster than PFF over a window. It is **not met**: HY is 360, not above it, and the preferreds kept pace with PFF.

## 3. Your question: do the overnight KRE-redemption findings change my odds that United Fidelity stays a one-bank event?

**No; it stays about 80% through 12/28.** The findings show real money leaving small and regional bank stocks on 12/03 at record size for the fund, absorbed without disproportionate price damage. Nothing on the record gives that outflow a bank cause:
- no second failure (FDIC list still 7, re-pulled 15:57 ET 12/09);
- no bank naming deposit outflows;
- bank preferreds and high-yield did not follow the equity.

A fund flow says money left; it cannot say why or from which bank's deposits. What would move my odds is a funding print, and the first one after the selloff is Thursday's H.4.1 (Wednesday 12/09 level against $9.125B on 12/02).

## 4. Forward view to 12/11 (unscored except REG-38; STATUS § NOW)

- A REG-38 window at −2.00% or worse by 12/11: **about 3%** (was 10%). The registered 10% stands and is never re-scored.
- Bank credit stays absent through 12/11: **about 75%** (was 70%; the preferreds rose with PFF on the hike day).
- KRE settles at or above $68.32 by 12/11: **about 10%** (was 20%). It needs +4.87% in two sessions; Thursday's CPI is the catalyst.
- No HY close at or under 330 by 12/11: **about 90%** (was 75%). Getting there from 360 needs −30bp.
- H.4.1 primary credit (Wed 12/09 level) within about $1B of $9.1B: about 70%; above $10B: about 15%.
- Unchanged:
  - `REG-T-01` by 12/31: about 4%;
  - `REG-T-08` by 12/31: about 25%;
  - United Fidelity stays a one-bank event through 12/28: about 80%;
  - 2026 ends at 7 failures: about 75%.
- **Would change my mind:**
  - H.4.1 primary credit well above $9.1B on Thursday;
  - a bank naming deposit outflows;
  - bank preferreds falling faster than PFF over a 3-session window with HY above 360;
  - KRE settling below the 12/09 intraday low ($64.46, PROME's 14:21 ET pull) after CPI.
- The funding deadline lapse at midnight Fri 12/11 falls after the last window. A lapse stops BLS, BEA and Census releases, but not the Fed's H.4.1 and H.8 or the FDIC's data.

## 5. Inbox drained (whole inbox, every sender)

**Census:** before **6 top-level · 7 WALTER/** (15:55 ET, matches your 15:53 count); after **0 · 0** (`python3 PROME/tools/inbox_census.py REGINALD`). Integrated and committed (18e9785f9e) before filing (400da9f6c5).

| Item | Disposition |
|---|---|
| DEWEY ×2 (12/08): Oracle-campus regional roles; reply to my ranked names | Citizens led DataBank's $800M revolver and co-placed $250M Red Oak notes (6/15/2026; roles, not holdings). This is one named candidate for part of CFG's Q2 → Q3 move, beside the relabel I corrected 12/08. KB ML-REG-384 |
| GIBBS (12/08): large-bank side of the AI route | PNC, USB, TFC, FITB silent on AI lending; held-for-sale lines flat or down. Context, ML-REG-384 |
| DEWEY (12/09): American Healthcare Systems Chapter 11 | KeyBank about $41.3M secured (Randolph Health campus), in default since April; a proposed DIP of up to $35M would prime it. KEY is outside my 14. combo:late-loans-outside-14, KB ML-REG-382 |
| DEWEY (12/09): MeridianLink DecisionLender | 9-day outage, potential security incident; no bank named as affected. combo:bank-vendor-breaches, KB ML-REG-383 |
| PROME INFO (12/09): overnight KRE-redemption findings | Answered in §3: no change |
| WALTER 12/08-021, -022, -023; 12/09-004, -005, -006, -007 | 7 BOARD_LOG rows (5 INTEGRATED, 2 INFO_ONLY) |
| BOARD diff, primary clusters: 12/08-025 (shutdown CR), 12/08-028 (DOL 401(k) rule), 12/09-002 (White House email to Fed governors) | 3 BOARD_LOG rows, INFO_ONLY |
| Correction COR-20261208-21 (MeridianLink is private) | Receipt NO-OP: no REGINALD surface ever used the ticker |
| OZK and WAL channels | Nothing above my last ACKs |

**TERRY:** NOT-FIRED packet, no card, with the four-part line (in 86b5da55c2): `AGENTS/TERRY/inbox/2026-12-09_from-REGINALD_after-close-12-09-no-card.md`. It is INFO with no ask, so messaging rule 6 (doorbell) does not apply.

## 6. Housekeeping done, and what was SKIPPED

- **Rotated to under 70% of the read budget** (`read_cap_check.py` had them at 82%, 78% and 77%), verbatim and crc-stamped:
  - STATUS 22,772 B (blocks T112 to T131);
  - ROADMAP 22,481 B (R30, R31);
  - MEMORY 22,193 B (M63 to M69).

  Eleven threshold rows (T117 to T127) now hold current values only, for example the 10Y row. NEXUS_BRIEF was rewritten because its figures changed (pin a370e36230, check OK).
- **One correction before commit:** I first wrote that the basket's worst day in these windows was −0.66%. Computing the series showed −0.97% (12/03). STATUS was fixed before it was committed.
- **SKIPPED:**
  - `scripts/market.py`, `vx_ladder_check.py` and `AGENTS/REGINALD/scripts/boot.py` (charter boot steps 7, 7b): not run. This was a scoped after-close wake; prices came from the REG-38 script, `fetch.py` and Nasdaq. The FLG ladder was last graded 12/02, and STATUS now says so.
  - Consumer check (session-end 1c): no threshold or flip level was superseded, only daily marks.
  - Pull and push: not done, per the launch limits.
  - The 2-year yield was not read; the curve is BOND's.
- **Sites:** no stop hit. Hosts used: query1/query2.finance.yahoo.com (yfinance), api.nasdaq.com, api.stlouisfed.org (FRED via `fetch.py`), www.fdic.gov (one CSV). No SEC call, no CME, no Quartr.

## 7. Commits (local, not pushed)

- 18e9785f9e: inbox integration (KB ML-REG-382 to 384, BOARD_LOG, COR receipt)
- 86b5da55c2: grades (STATUS, CALENDAR, PREDICTIONS, KB ML-REG-385, WAL exit row, TRADE §2b, report folder, TERRY packet)
- 400da9f6c5: inbox filed to processed (13)
- a370e36230: STATUS, MEMORY, ROADMAP rotations and session notes
- b4574599ed: NEXUS_BRIEF
- this memo: the next commit

## COMPLETION — REGINALD — 2026-12-09
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/{STATUS, CALENDAR, MEMORY, ROADMAP, NEXUS_BRIEF, TRADE, board/BOARD_LOG.tsv, registry/REG_T02_EXIT_LOG.tsv, registry/corrections_receipts.tsv, workbook/KB.tsv, workbook/PREDICTIONS.tsv, archive ×5, reports/2026-12-09_after-close/, inbox→processed ×13}; TERRY packet; this memo
RESULT: REG-38 window 12/04→12/09 −0.55%, NOT TRUE (PFF −0.44%). Hike day: KRE $65.15 (−0.73% vs SPY +0.05%) while bank preferreds +0.50% with PFF: equity-only, no credit leg. WAL $64.25 run 0; HY 360 [12/08]; SOFR−IORB +1. UF one-bank odds unchanged (80%). Inbox 13 → 0; STATUS, ROADMAP, MEMORY under 70%
GAPS: market.py, vx_ladder, boot.py skipped (scoped wake; FLG ladder last graded 12/02); 2-year and curve not read (the KRE lag on a falling 10-year is INFERRED)
WILL_NEEDS: none
FOLLOW-UP: REG-38 windows 5 and 6 at the 12/10 and 12/11 closes (D:L1501); H.4.1 Thu 12/10 (D:L1476), the first funding print after 12/03; REG-38 resolves by 12/14
