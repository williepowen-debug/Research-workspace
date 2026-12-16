# AI downturn contract: rule, clarifications, settlement and Nasdaq rows (raw evidence)

Fetched 2026-12-16 16:51 to 16:55Z by ORACLE (session spawned by PROME prome-20e). Every request answered HTTP 200 except where the memo says otherwise.

## 1. Venue state (gamma-api.polymarket.com/markets?slug=...&closed=true, 16:51:34Z)

- id: `691340`
- question: `AI bubble burst in 2026?`
- slug: `ai-industry-downturn-by-december-31-2026-857`
- conditionId: `0x857398c4502bc725fef7efb3cd503a30d3e18e486ab8173fdf505a76cf83b168`
- questionID: `0x7813e729981529ee320e1b94f2d0e781e4eb5cbecd44de58b2cf4d6af90ae9db`
- closed: `True`
- closedTime: `2026-12-16 05:33:28.335729+00`
- umaResolutionStatus: `resolved`
- umaResolutionStatuses: `["proposed", "proposed"]`
- outcomes: `["Yes", "No"]`
- outcomePrices: `["1", "0"]`
- lastTradePrice: `0.999`
- volume: `5028059.664522`
- resolvedBy: `0x65070BE91477460D8A7AeEb94ef92fe056C2f2A7`

Sibling markets in the event `ai-bubble-burst-by`:
- `ai-industry-downturn-by-march-31-2026-547` (id 691336): resolved, outcomePrices ["0", "1"], closed 2026-04-01 12:45:39+00, volume 385004
- `ai-industry-downturn-by-december-31-2026-857` (id 691340): resolved, outcomePrices ["1", "0"], closed 2026-12-16 05:33:28.335729+00, volume 5028060
- `ai-industry-downturn-by-december-31-2025` (id 692245): resolved, outcomePrices ["0", "1"], closed 2026-01-01 09:50:37+00, volume 202991
- `ai-bubble-burst-by-june-30-2027` (id 4838928): resolved, outcomePrices ["1", "0"], closed 2026-12-16 05:27:06.313289+00, volume 553056

## 2. Rule text (market `description`, verbatim)

This market will resolve to "Yes" if the AI industry experiences an industry downturn by the specified date, 11:59 PM ET. Otherwise, this market will resolve to "No".

For the purposes of this market, the AI industry will be considered to have experienced an industry downturn once at least three of the following events have occurred within 90 days of this market's specified timeframe:
- NVIDIA Corporation (NVDA) closing stock price is down 50% from its all-time high.
- iShares PHLX Semiconductor ETF (SOXX) closing stock price is down 40% from its all-time high.
- OpenAI, Inc. or Anthropic PBC declares bankruptcy.
- OpenAI, Inc. is acquired.
- H100 rental price falls to $1.00 or lower for five consecutive days, as shown on the SiliconData Silicon Index at:
https://www.silicondata.com/products/silicon-index.
- Major AI Hardware Supplier Collapse: Taiwan Semiconductor Manufacturing Company Limited (TSM), ASML Holding N.V. (ASML), Broadcom Inc. (AVGO), Arista Networks, Inc. (ANET), or Super Micro Computer, Inc. (SMCI), closing stock price is down 50% from its all-time high.

This market may resolve immediately once three conditions have been met within 90 days of the specified timeframe.

This market will not resolve to "Yes" until three conditions have been met, regardless of reporting of an industry downturn or similar claims.

The primary resolution source will be official information from the respective companies and listing exchanges; however, a consensus of credible reporting will also be used.

## 3. Clarifications (gamma-api.polymarket.com/market-clarifications?market_id=691340, verbatim)

### id 1375, created 2025-11-20T16:38:17.654051Z, on chain 2025-11-20T16:41:51.957448Z, tx `0xd24a1c1b5b5e18bf5bf96cbeccca0883d55b2d4f6ad34ef3ddfc1cab88a3fb09`, state success

For clarity, ‘within 90 days of this market’s specified timeframe’ means that three qualifying events must occur within a single 90-day window that ends no later than the market’s final resolution deadline. For example, with a December 31, 2026 deadline, if Event A occurs on January 10, Event B on February 5, and Event C on March 3 of 2026, this would qualify because all three fall within one 90-day span. By contrast, if Event A occurs on January 10, Event B on April 20, and Event C on November 1 of 2026, they would not qualify because they do not occur within the same 90-day window.

### id 47745, created 2026-12-11T14:28:21.218545Z, on chain 2026-12-11T16:01:15.978144Z, tx `0xda7362e7b2aae15854c31ba2fbdc1169cb03f717ba76f2d176100fdce7429e47`, state success

Per the rules, the AI industry “will be considered to have experienced an industry downturn once at least three of the following events have occurred within 90 days of this market’s specified timeframe,” including “NVIDIA Corporation (NVDA) closing stock price is down 50% from its all-time high” and “Major AI Hardware Supplier Collapse: Taiwan Semiconductor Manufacturing Company Limited (TSM), ASML Holding N.V. (ASML), Broadcom Inc. (AVGO), Arista Networks, Inc. (ANET), or Super Micro Computer, Inc. (SMCI), closing stock price is down 50% from its all-time high.”

For the stock price conditions, a ticker’s “all-time high” is the highest daily “High” shown for it on Nasdaq’s Historical Quotes page on or before the date of the relevant close, and its “closing stock price” is the “Close/Last” shown for that date on the same page (e.g., https://www.nasdaq.com/market-activity/stocks/nvda/historical). Both are split-adjusted as shown on that page. This applies to every listed ticker, including those not listed on Nasdaq (TSM, ANET). If Nasdaq’s Historical Quotes page is unavailable, the daily “High” and “Close” (not “Adj Close”) on Yahoo Finance’s historical data page for the ticker (e.g., https://finance.yahoo.com/quote/NVDA/history) will be used.

A condition will qualify on any date after this market’s creation on which it is met, regardless of whether it was first met prior to market creation, and three qualifying events must occur within a single 90-day window between market creation and the market’s resolution deadline.

The plain `markets` call does not carry either clarification. The event-level `description` carries only the first.

On-chain check 16:53Z (polygon-bor-rpc.publicnode.com, adapter getUpdates for creator 0x91430C...): returned one update, the 2025-11-20 text. The 12/11 text was not returned by that call (posted under another address or not indexed there: not established); its source is the venue clarification feed above.

## 4. Nasdaq Historical Quotes rows (api.nasdaq.com, 16:51 to 16:55Z; High and Close/Last as shown)

| Ticker | Date | High | Close/Last |
|---|---|---|---|
| NVDA | 06/22/2026 | $213.99 | $208.65 |
| NVDA | 10/06/2026 | $243.37 | $239.24 |
| NVDA | 11/20/2026 | $143.725 | $125.53 |
| NVDA | 11/24/2026 | $159.92 | $155.38 |
| NVDA | 11/25/2026 | $150.37 | $149.30 |
| NVDA | 12/08/2026 | $132.93 | $129.86 |
| NVDA | 12/09/2026 | $134.39 | $132.82 |
| NVDA | 12/10/2026 | $132.89 | $125.57 |
| NVDA | 12/11/2026 | $128.92 | $127.53 |
| NVDA | 12/14/2026 | $129.67 | $123.62 |
| NVDA | 12/15/2026 | $123.565 | $119.22 |
| SOXX | 06/22/2026 | 218.65 | 218.3366 |
| SOXX | 10/06/2026 | 198.7966 | 196.4833 |
| SOXX | 11/20/2026 | 135.41 | 123.40 |
| SOXX | 11/24/2026 | 134.39 | 128.62 |
| SOXX | 11/25/2026 | 128.09 | 127.98 |
| SOXX | 12/08/2026 | 133.90 | 130.95 |
| SOXX | 12/09/2026 | 135.88 | 135.55 |
| SOXX | 12/10/2026 | 137.20 | 128.74 |
| SOXX | 12/11/2026 | 134.69 | 133.75 |
| SOXX | 12/14/2026 | 136.815 | 129.36 |
| SOXX | 12/15/2026 | 132.57 | 128.40 |
| SMCI | 03/08/2024 | $122.90 | $114.001 |
| SMCI | 06/22/2026 | $36.80 | $35.46 |
| SMCI | 10/06/2026 | $44.74 | $43.46 |
| SMCI | 11/20/2026 | $23.52 | $21.65 |
| SMCI | 11/24/2026 | $23.86 | $22.62 |
| SMCI | 11/25/2026 | $23.35 | $23.31 |
| SMCI | 12/08/2026 | $23.29 | $22.34 |
| SMCI | 12/09/2026 | $24.06 | $23.87 |
| SMCI | 12/10/2026 | $24.0923 | $22.37 |
| SMCI | 12/11/2026 | $22.49 | $21.58 |
| SMCI | 12/14/2026 | $22.325 | $21.20 |
| SMCI | 12/15/2026 | $21.82 | $21.09 |

## 5. Price path (data-api.polymarket.com/v2/prices-history, 5-minute bars, hourly sample, UTC)

14 14:00 0.4895 · 14 15:00 0.488 · 14 16:00 0.473 · 14 17:00 0.576 · 14 18:00 0.6275 · 14 19:00 0.604 · 14 20:00 0.5855 · 14 21:00 0.683 · 14 22:00 0.6385 · 14 23:00 0.7115 · 15 00:00 0.704 · 15 01:00 0.6795 · 15 02:00 0.696 · 15 03:00 0.6925 · 15 04:00 0.6915 · 15 05:00 0.6905 · 15 06:00 0.7005 · 15 07:00 0.696 · 15 08:00 0.6875 · 15 09:00 0.6705 · 15 10:00 0.677 · 15 11:00 0.698 · 15 12:00 0.692 · 15 13:00 0.6335 · 15 14:00 0.682 · 15 15:00 0.7975 · 15 16:00 0.8605 · 15 17:00 0.794 · 15 18:00 0.882 · 15 19:00 0.9335 · 15 20:00 0.971 · 15 21:00 0.9965 · 15 22:00 0.9985 · 15 23:00 0.9985 · 16 00:00 0.998 · 16 01:00 0.9975 · 16 02:00 0.998 · 16 03:00 0.9975 · 16 04:00 0.9995 · 16 05:00 0.9995 · 16 05:33 1.0 (last)
