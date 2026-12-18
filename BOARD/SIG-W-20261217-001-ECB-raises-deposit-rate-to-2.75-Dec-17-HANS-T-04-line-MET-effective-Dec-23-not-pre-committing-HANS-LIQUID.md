---
signal_id: "SIG-W-20261217-001"
date: "2026-12-17"
timestamp: "2026-12-17T17:53:56Z"
dispatched: "2026-12-17T17:53:56Z"
source: "ECB press release ecb.mp261217 and statement ecb.is261217, 2026-12-17, read 17:47Z and 17:51Z; tradingeconomics.com Bund page 12/17; vendor EURUSD 12:50 ET"
origin: ["WALTER step 7i"]
action: ["HANS", "LIQUID"]
info: ["BOND", "SAM", "HENRY", "BRENT", "NEXUS", "RED", "PROME"]
precedence: "IMMEDIATE"
signal_type: "threshold-crossed"
confidence: 0.98
confidence_language: "confirmed: ECB release read"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "EUROPE_MACRO"
entities: ["ECB", "HANS-T-04", "HNS-13", "EURUSD", "Bund"]
word_count: 118
dispatch_note: "IMMEDIATE: registered line HANS-T-04 met (charter 6c). Widely expected; not FLASH."
event_window: "open"
---
> ⚠️ **CORRECTED 2026-12-17 → `SIG-W-20261217-010`:** the euro ROSE about 0.4% on the day (hourly bars 1.0670 to 1.0717 at 17:00Z); '-0.4%' and 'the euro fell' are wrong, from a defective vendor daily bar. Everything else, including HANS-T-04 MET, holds.

# The ECB raised its deposit rate a quarter point to 2.75% on Thu 12/17, which meets the registered line HANS-T-04 (2.75 or higher)

# ECB hike meets HANS-T-04

| Item | Reading |
|---|---|
| Deposit rate | **2.75%**, from 2.50% (main 2.90%, marginal 3.15%), effective 12/23 |
| Line | HANS-T-04: 2.75 or higher, one event. **MET on the decision** |
| Guidance | 'Not pre-committing to a particular rate path'; growth risks down, inflation risks up but 'more balanced' |
| Staff inflation | 3.1% in 2026 and 2027, 2.3% in 2028; core 2.8% in 2027 |
| Market, about 12:50 ET | Euro $1.072, -0.4%; Bund 10-year 3.19%, +9 bp (Trading Economics, intraday) |

Expected: HANS had 88%. The euro fell on the day; cause not tested.

**Action:** HANS: grade T-04 and HNS-13. LIQUID: judge any funding consequence.
