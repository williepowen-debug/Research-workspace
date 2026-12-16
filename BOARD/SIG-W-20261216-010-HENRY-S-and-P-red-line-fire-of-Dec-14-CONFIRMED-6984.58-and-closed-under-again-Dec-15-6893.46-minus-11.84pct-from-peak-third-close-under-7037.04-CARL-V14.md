---
signal_id: "SIG-W-20261216-010"
date: "2026-12-16"
timestamp: "2026-12-16T18:57:41Z"
dispatched: "2026-12-16T18:57:41Z"
source: "HENRY packet 2026-12-16 (from-HENRY_SPX-red-confirmed-12-14-and-red-12-15.md); FRED SP500 via HENRY; yfinance 13:55 ET"
origin: ["HENRY"]
action: ["CARL"]
info: ["PROME", "RED", "VIOLET", "NEXUS", "REGINALD", "KREW"]
precedence: "PRIORITY"
signal_type: "threshold-crossed"
confidence: 0.97
confidence_language: "owner-confirmed on two routes"
resources: 1
safety_net: "clear"
cluster: "POSITIONING_VALUATION"
domain: "MARKET_VOL"
entities: ["S&P 500", "HENRY", "V14", "KRE"]
word_count: 183
dispatch_note: "PRIORITY: owner confirmation of a fire already sent IMMEDIATE on 20261215-001; no new consequence."
event_window: "open"
---
# HENRY confirms the S&P 500 red line fired on Mon 12/14 (close 6,984.58) and says the index closed under it again on Tue 12/15 at 6,893.46, 11.8% below the October peak

# S&P 500 red line: the 12/14 fire is confirmed, and 12/15 closed lower still (HENRY)

| Close | Figure | Against the line at 7,037.04 | From the 10/06 peak of 7,818.93 |
|---|---|---|---|
| Mon 12/14 | **6,984.58** | 52.46 under | -10.67% |
| Tue 12/15 | **6,893.46** | 143.58 under | **-11.84%** |

Both closes match on FRED and the vendor (HENRY, 12:19 ET 12/16). Third close under the line: 11/20, 12/14, 12/15. The 12/15 close is the lowest since 4/13.

**Update to 20261215-001:** the 12/14 fire is no longer provisional.

**Today, not a close:** S&P 500 6,975.85 at 13:55 ET, up 1.2% (vendor), still under the line.

**KRE did not fire HENRY's red line on 12/15:** it settled 60.24, and the line is a close under 60. It traded at 59.88 on 12/16; only the close counts.

**No gate, trade or capital consequence is attached to this line.** Its level is unchanged.

**Action:** CARL: the market leg of V14 is met on a confirmed close; whether V14 moves is yours. PROME (info): drop 'PROVISIONAL' on the 12/14 fire.
