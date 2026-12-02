# USO research tracker

Setup / review date: October 20, 2026. SCOPED-PARTIAL: historical FINRA and issuer receipts imported; dated vendor lending/short-volume observations transcribed from the pages examined in this session. No new live price, option-chain or technical-chart study. Numerical observations live in [observations.tsv](observations.tsv).

The complete initial investigation and its source receipts are now stored under [research-2026-10-20-short-interest](research-2026-10-20-short-interest/REPORT.md). The subsequent discussion is consolidated in [FINDINGS.md](FINDINGS.md). Relocation does not refresh any source observation.

## Facts and assessment

| Question | Evidence | Assessment / confidence limit |
|---|---|---|
| What is the current short count? | Latest verified public settlement observation in the series is September 30. October 15 publication is scheduled October 26 per the initial report's verified FINRA calendar. | UNKNOWN for October 20. It may have risen or fallen. The next report will also predate today's selloff. |
| What historical pattern exists? | Primary rows show an early-September increase followed by a later net reduction; latest count remains above August 31 and below May 29. | Historical net balance pattern only. Neither all-covered nor newly-minted describes the remaining positions on this evidence. |
| Is borrow tightening continuously today? | One broker proxy's inventory replenished after the open, then fell; its fee was unchanged across those recorded post-open snapshots. | No continuously worsening shortage visible in that interval at this broker. Inventory changes cannot distinguish loan returns, new supply, transfers or borrowing. No market-wide conclusion. |
| Was yesterday's short-sale share exceptional? | Vendor-reported October 19 covered-volume percentage was below its stated 30-day mean. | This single comparison does not show an elevated share of short-marked trades yesterday. Underlying daily FINRA downloads attempted in session returned HTTP403; vendor methodology/mean not independently reproduced. No conclusion about today's flow or net positions. |
| Is USO itself becoming scarce? | Initial issuer receipt provides one dated outstanding-share, redemption and NAV-discount observation; creation/redemption mechanics documented in initial report. | Need a history and current creation-status verification. No current shortage or unrestricted-creation certification. |
| Is a squeeze or coordinated headline trade established? | No authenticated current consolidated loan/short balance, trader identity or motive. | Unproved. Borrow fee/availability and price moves cannot establish motive or imminent forced covering. |

## Missing evidence and next useful work

1. October26 evening ATTEMPTED twice: October15 file403, September30control200/reproduced. No new count authenticated. Retrieve the October15 row when accessible and compare the same series. This is a research dependency, not a promised scheduled run; it cannot answer October 20 positioning.
2. Obtain an authenticated daily USO securities-lending history: loans outstanding, new loans/returns, lendable supply, utilization and fees, with provider coverage. No subscription/account access has been assumed or purchased.
3. Build issuer share-count/creation-redemption and premium/discount history. Authenticate a September 30 denominator before computing its short percentage. Current creation restrictions remain to be checked.
4. Reproduce vendor short-volume observations from primary files when access works, preserving venue scope and its 30-day averaging definition. Do not derive net short balances by summing transactions.
5. During a USO technical review, compare timestamp-aligned USO returns to its actual futures basket and NAV across rolls. Examine relative volume, trend and volatility with a declared lookback; no new trigger levels established here.
6. Examine an authenticated options chain and next-day open-interest changes before drawing positioning inferences. Separate option structure from an outstanding share-short count.

## Conditional inferences to investigate

- Falling loan balances with elevated loan returns across consistent provider coverage would support an unwind/covering interpretation; it would still not identify all traders or motives.
- Rising loan balances alongside tighter supply and rising fees would support increased borrowing pressure. Utilization alone can rise when supply is withdrawn.
- A persistent USO premium to matched-time fair value, together with verified creation constraints and lending stress, would strengthen a share-scarcity interpretation. An oil rally alone would not.

These are analytical interpretations, not registered alerts, entry criteria or trade recommendations. Current holding rules/approvals remain at [TRADE.md](../TRADE.md). Earlier oil thesis and physical-flow evidence retain their original dates.

## Session source receipts

Primary numerical imports: the four `finra-*-USO.json` files and `issuer-dailyprice.json` under [initial research](research-2026-10-20-short-interest/REPORT.md). Vendor additions were read at [borrow history](https://chartexchange.com/symbol/nyse-uso/borrow-fee/) and [short volume](https://chartexchange.com/symbol/nyse-uso/short-volume/); transcribed rows are preserved in this folder's observations file, not claimed as raw primary files. Conflicting stale search snippets were excluded. October 19 short-volume primary retrieval was blocked; the vendor comparison remains provisional. No paid lending feed or current technical/options dataset was required to create the folder.

## Dated base case — 2026-12-02 17:0x EST (BRENT, Will's question; unscored)

Prices [EST vendor, yfinance, not settles; daily closes 12/02 read 17:02 EST]: USO **145.46** (+1.3% on the day; 137.47 on 11/30, so +5.8% in two sessions). WTI curve CLF27 87.48 · CLG27 86.24 · CLH27 84.93 · CLJ27 83.59 · CLM27 80.90 · CLZ27 74.34: **backwardated**, about 1.24 a month at the front (1.4%) and 13.14 (15%) from January to December 2027. USO/CLF27 ratio 1.663 (a mapping aid only; it changes at every roll).

| | Base case | Basis |
|---|---|---|
| What USO is | WTI front-month futures, rolled monthly, **not Brent**. The Gulf premium sits mostly in Brent (Brent−WTI about 9.5) | Issuer holdings 12/01, read 12/02 17:1x EST (below) |
| Near term (to 12/05) | USO tracks WTI inside about 84–89, i.e. USO about **140–148** [EST via the ratio], the "premium holds" path (about 45%) | BRENT THESIS 12/02 forward view |
| Roll | Backwardation gives a **roll tailwind of about 1.4% a month** while the curve keeps its shape: each roll sells the dearer expiring month and buys the cheaper next | Curve above |
| The real bet in holding USO | The curve already prices a fade (WTI December 2027 at 74.34). USO gains if the premium **outlasts** what the curve expects (roll plus spot); it goes roughly flat if spot fades along the curve, and loses on a faster fade (deal, Hormuz normalising): WTI 80 ≈ USO 133 [EST] | Arithmetic |
| Upside | A confirmed Gulf loss: Brent leads; WTI follows less if the US stays long crude, so USO lags Brent on a Gulf-only event | Brent−WTI widening 12/01–12/02 |

**Issuer and FINRA update, 12/02 17:1x EST [CONF primary; `research-2026-12-02_holdings/`, rows in `observations.tsv`]:**

| Item | Value |
|---|---|
| Holdings 12/01 | WTI January (CLF7) 14,772 contracts, $1,276.4M, **64.7%** of NAV; WTI February (CLG7) 3,745, $319.2M, **16.2%**; total return swaps on WTI indices (Macquarie 6.95%, SocGen 6.36%); the rest T-bills, money market and cash as collateral |
| Oil exposure | futures plus swaps about $1,858M on NAV $1,973.3M ≈ **94%** [own arithmetic] |
| Roll | **under way:** about 80/20 January/February by contracts at 12/01. On 12/01 settles the roll sells 86.41 and buys 85.23, about **+1.4%** roll gain. Completion date not stated by the issuer |
| NAV / price | NAV 143.79 (12/01, +6.69); market 143.55; premium −0.15% |
| Shares outstanding | **13,723,603** (12/01) against 12,323,603 (10/19): +1.40M, +11.4% since October; **net redemption of 800,000 shares on 12/01** (holders cashing in on the jump) |
| Short interest (FINRA) | 9/30 10.44M → 10/15 **12.40M** (+18.8%) → 10/30 **13.93M** (+12.3%, the high) → 11/13 **10.84M** (−22.2%; days to cover 1.98). End-November settlement not yet published (403 at 17:1x; normally about 12/09) |

Reading: shorts covered about 3.1M shares between 10/30 and 11/13 and remain large next to a fund of about 13.7M shares (different dates, so no ratio is claimed). No squeeze claim follows: no current loan or borrow data was read.

Gaps: borrow fee and availability not refreshed (last 10/20); options chain not read; end-November short interest pending. **No expiry or position content here (USER.md); positions → FORGE.**
