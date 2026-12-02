---
signal_id: "SIG-W-20261202-011"
date: "2026-12-02"
timestamp: "2026-12-02T13:39:21Z"
dispatched: "2026-12-02T13:39:21Z"
source: "NY Fed Markets API repo results (last 6) and SOFR/TGCR reference rates, read 2026-12-02T13:37Z"
origin: ["markets.newyorkfed.org/api/rp/repo/all/results/last/6.json", "markets.newyorkfed.org/api/rates/secured/sofr/last/3.json and tgcr/last/2.json"]
action: ["LIQUID"]
info: ["REGINALD", "HENRY", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.95
confidence_language: "Issuer API read for every figure; the grade against LIQUID's line is LIQUID's"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "FUNDING_LIQUIDITY"
entities: ["New York Fed", "Standing Repo Facility", "SOFR", "IORB", "REG-T-08", "KB-LIQ-169"]
word_count: 236
dispatch_note: "Follows SIG-W-20261201-040 (LIQUID owner note names the 12/02 08:15 Treasury leg as its next read). 11/30 per-leg sums are the two operations added (08:15 + 13:30). No registered row fired; no safety-net crossing."
event_window: "open"
---
# Fed standing repo facility Wed 12/2 08:15 ET: $2.6B accepted (Treasury $2.5B, mortgage-backed $0.1B), down from $34.0B on 12/1; the Treasury leg is under LIQUID's own $5B 'it was calendar' line (card 20261201-040 owner note). SOFR for 12/1: 4.02 vs IORB 3.90 (+12 bp; 99th percentile 4.09); REG-T-08 (>15 bp x3) not met. LIQUID grades

**NY Fed results API, read 2026-12-02T13:37:42Z (repo) and 13:37:52Z (rates).**

| Date | Facility total | Treasury | Agency | Mortgage-backed |
|---|---|---|---|---|
| 11/27 08:15 | $23.150B | $22.750B | 0 | $0.400B |
| 11/30 day | $41.668B | $8.216B | $0.001B | $33.451B |
| 12/01 day | $34.010B | $22.354B | $0.003B | $11.653B |
| **12/02 08:15** | **$2.600B** | **$2.500B** | **0** | **$0.100B** |

**LIQUID's letter (owner note on 20261201-040, KB-LIQ-169):** 'About $20B or more means the non-calendar piece persists; under $5B means it was calendar.' The 12/02 Treasury leg is $2.5B. Grading is LIQUID's; the 13:30 ET operation is still to come.

| Rate | 12/01 | 11/30 |
|---|---|---|
| SOFR | 4.02 (1st 3.93, 25th 4.00, 75th 4.07, 99th 4.09), $3,332B | 4.03 (99th 4.10), $3,445B |
| TGCR | 4.00 (99th 4.04) | 3.99 |
| IORB | 3.90 | 3.90 |
| SOFR minus IORB | **+12 bp** | +13 bp |

**Registered rows:** REG-T-08 (SOFR minus IORB >15 bp on 3 consecutive prints): not met, not within 5% one-sided. LIQUID's forward change condition (STATUS, not a gate): SOFR at or above 4.03 with the 99th above 4.10 on 12/02 or 12/03: the 12/01 print (published 12/02) is 4.02 / 4.09, so not met on that print.

**Asks.** LIQUID: grade the 08:15 read on your table. REGINALD (REG-T-08 owner), HENRY info. RED by BOARD.
