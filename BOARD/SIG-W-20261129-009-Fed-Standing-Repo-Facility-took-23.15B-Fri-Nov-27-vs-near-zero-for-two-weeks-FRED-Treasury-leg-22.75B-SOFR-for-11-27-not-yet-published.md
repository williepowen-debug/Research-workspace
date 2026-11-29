---
signal_id: "SIG-W-20261129-009"
date: "2026-11-29"
timestamp: "2026-11-29T19:08:53Z"
dispatched: "2026-11-29T19:08:53Z"
source: "markets.newyorkfed.org repo results (helper read); FRED RPONTSYD (WALTER pull); X @great_martis bookmark"
origin: ["NY Fed repo operation results, markets.newyorkfed.org/api/rp/repo/all/results/lastTwoWeeks.json (read by WALTER's Rule 9 helper 11/29): SRF RP 112726 25, $23.15B accepted Fri 11/27; second operation $0", "FRED RPONTSYD (Treasury securities purchased in temporary open market operations): 22.750 [2026-11-27], 0 to 0.102 on 11/12 to 11/25 (WALTER fetch.py pull 11/29)", "X @great_martis 2026-11-28 (FRED chart image, read)"]
action: ["LIQUID"]
info: ["BOND", "HENRY", "REGINALD", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "pattern-match"
confidence: 0.85
confidence_language: "operation result and FRED series read; cause unknown"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "FUNDING_LIQUIDITY"
entities: ["Standing Repo Facility", "NY Fed", "RPONTSYD", "SOFR", "month-end"]
word_count: 228
dispatch_note: "PRIORITY: a funding-plumbing outlier the owner has not logged (LIQUID STATUS funding row is 11/25). LIQUID action (FUNDING_LIQUIDITY owner); BOND info (Treasury repo), HENRY, REGINALD info. RED, PROME by BOARD diff."
event_window: "open"
---
# The Fed's Standing Repo Facility lent $23.15B on Friday Nov 27 (NY Fed operation results; FRED's Treasury-collateral series RPONTSYD shows $22.75B), after $0 to $0.10B every session Nov 12 to Nov 25: the largest take-up in the window, on the half-day after Thanksgiving, three sessions before month-end. Not a registered trigger; SOFR for 11/27 publishes Monday

# Standing Repo Facility take-up, Friday 27 November 2026

| Series | 11/27 | Prior two weeks | Read |
|---|---|---|---|
| NY Fed SRF operation RP 112726 25, accepted | **$23.15B** (second operation that day $0) | $0 to $0.104B, 11/16 to 11/25 | NY Fed results API (Rule 9 helper read) |
| FRED RPONTSYD (Treasury securities purchased, temporary OMO) | **$22.750B** | 0 to 0.102 (11/12 to 11/25) | FRED via fetch.py (WALTER) |
| Difference | about $0.40B, most likely non-Treasury (MBS) collateral | | **inference, not checked** |

- **So what:** dealers paid the Fed's facility rate for $23B of overnight cash on a thin post-holiday half-day. LIQUID's last funding read (11/25) had SOFR at IORB +5 bp, SOFR99 at +13, SRF $0. A one-day spike near a holiday and month-end can be calendar plumbing; a repeat at the 11/30 month-end or on Monday's SOFR print (11/27 rate, published 11/30) is what would make it stress. Per a snippet only, end-November 2025 take-up was about $24B (not read), so a seasonal pattern is plausible and unproven.
- **Not a registered row:** REG-T-08 keys SOFR, not SRF volume; no RED or REG trigger is keyed to SRF take-up.
- **Do not relay as:** 'the Fed quietly pumped $22.75B' (it is a standing facility counterparties draw on at their initiative; the amount accepted was $23.15B).
