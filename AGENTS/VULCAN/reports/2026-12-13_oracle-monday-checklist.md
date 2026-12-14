# Oracle Monday 12/14 checklist: the figures that decide each leg

**Written:** 2026-12-13 20:45 EST (`date` in the writing command), VULCAN session vulcan-d2f (Monday-readiness sweep, PROME prome-d2f). Reading aid only: it changes no gate, threshold, grade, forecast letter or odds. Baselines are from `reports/2026-12-08_oracle-obligations-map.md` (sections 1 to 4 and 6) and KB-556..559; nothing below is new evidence.

**Order on Monday after the close (results about 16:05 ET, call 17:00 ET):** (1) EDGAR first: `python3 AGENTS/VULCAN/tools/edgar_watch.py` for the 8-K item 2.02 and its exhibit 99.1 (investor.oracle.com is a site stop since 10/25; do not try it). (2) Fill the table from exhibit 99.1. (3) Call remarks only for rows the release leaves blank, labelled as call remarks. (4) The 10-Q (ESTIMATED; window opened 12/10, latest 12/21 per edgar_watch) fills the last four rows.

## A. From the results release (Mon 12/14)

| # | Figure | Baseline (date, basis) | Reads benign if | Reads stressed if | What it feeds |
|---|---|---|---|---|---|
| 1 | Q2 FY27 capital expenditures (cash flow statement) | Q1 FY27 $28,499M (8/31, 10-Q); FY26 $55.7B | any level, read with rows 2 and 3 | not decisive alone | S1 context; Oracle alone never meets S1's letter (aggregate capex cut YoY) |
| 2 | FY27 capex plan, management words | 10-Q 9/11: FY27 "higher than fiscal 2026"; 10/28 Investor Day: "peak capex in FY27-FY28"; $90B-$95B is a RELAY only (KB-402) | plan held or raised | plan cut or deferred, ESPECIALLY with funding cost or a customer's ability to pay named (RED's O1 route) | unscored "plan lowered" about 0.40; TERRY's card terms; RED CHG-057 |
| 3 | Customer prepayments for capex (Oracle's own non-GAAP table) | $11,363M Q1 FY27; $4,592M Q4 FY26 | several billion again (my unscored odds at least $5B: about 0.6) | under about $5B with capex held or raised (TERRY's eligibility line); under $2B with capex held = my stressed row | D:L1075 (who pays); TERRY card eligibility |
| 4 | "Net cash outlay for capital expenditures" (Oracle's own line) | $17,966M Q1 FY27; $17,166M Q3 FY26 | falling | rising with capex held and no new funding source named | S5 mechanism read |
| 5 | Free cash flow (operating cash flow minus capex) | -$5,396M Q1 FY27; about -$16.8B without prepayments (my arithmetic) | improving | worse than Q1 with prepayments down | context |
| 6 | Any new capital-markets raise or a stated plan for one (bond, convert, preferred, ATM, commercial paper, revolver draw) | 10/28 pledge: at most $20B through FY2030, fully used 11/2 to 11/4 ($10B stock at $116, $10B bonds) | none beyond refinancing | any new raise or stated plan: breaks the pledge in its first quarter (my unscored odds about 0.15 by 12/31) | TERRY's card eligibility (a raise or plan qualifies); LIQUID/BROCK |
| 7 | Remaining performance obligations | $664.0B at 8/31 (13% in 12 months) | flat or up | down with a named cancellation | D:L1075 |
| 8 | Any customer named as prepayer or as the backlog's large share | OpenAI appears zero times in the 10-K and Q1 10-Q (KB-401) | unnamed, or named investment-grade | a named customer with a payment delay | D:L1075; S5 who-pays map |
| 9 | Cash, equivalents and marketable securities | $37,077M at 8/31 (before the $20B raised 11/2 to 11/4) | at or above about $37B | well below with no stated use | context |
| 10 | "Customer-provided hardware" or vendor-owned systems (Huang's 12/10 ownership plan) | named 10/28 at Investor Day (KB-559) | any figure or none | any statement that systems Oracle uses are owned by a vendor and cannot be pledged | S5 collateral question (KB-575) |

## B. From the 10-Q (ESTIMATED, after the results)

| # | Figure | Baseline | Decides |
|---|---|---|---|
| 11 | Leases signed, not yet commenced | $288B at 8/31 | Thesis-kill leg 4(a) reading 1 of 2 (at or under $288B at both Q2 and Q3). Leg 4 as a whole cannot complete in its window (Firmus counts under 4(c), EXIT_PROTOCOL 11/30 entry), so this is recorded, not a kill step |
| 12 | Any guarantee, lessor, landlord, residual value or letter-of-credit text | $3.3B lessor guarantee (5/31 10-K), absent from the 8/31 10-Q, outcome UNKNOWN | CATALYSTS 12/15 row: refinanced, extended, drawn, called; a guarantee called or paid is the S5 collateral row's stressed case |
| 13 | Restricted cash | $2.6B at 8/31 (new, purpose not stated) | rising or tied to a lease = stressed; explained or released = benign |
| 14 | Purchase commitments; vendor financing (short-term financing for capex) | $34.2B at 8/31; Q1 FY27 vendor financing net repayment $830M | vendor financing climbing back up = stressed |

## C. What none of these can do on Monday

- No S1, S2, S3, S4 or S5 letter keys on Oracle alone: S1's capex branch is the hyperscaler aggregate; S5's letters are a flex or PULLED deal, a second-jurisdiction tariff, or a developer failing to post collateral.
- The 10-Q date is ESTIMATED; a release without a 10-Q the same week is normal (window to 12/21).
- Prices: none in this file. On Monday cite the vendor or official close with its date; ORCL's last close in hand is $97.18 at 12/11 (FORGE vendor, read 20:44 ET 12/13, flagged stale because markets are shut).
