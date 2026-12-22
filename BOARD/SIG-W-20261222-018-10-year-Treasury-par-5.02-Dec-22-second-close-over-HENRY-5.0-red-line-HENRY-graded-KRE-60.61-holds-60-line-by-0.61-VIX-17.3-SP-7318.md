---
signal_id: "SIG-W-20261222-018"
date: "2026-12-22"
timestamp: "2026-12-22T21:17:51Z"
dispatched: "2026-12-22T21:17:51Z"
source: "Treasury daily par yield curve CSV, row 12/22/2026, read 16:11 ET; HENRY commit e57972ccaa; Yahoo vendor closes read 16:17 ET"
origin: ["US Treasury", "HENRY"]
action: []
info: ["LIQUID", "BOND", "REGINALD", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "data"
confidence: 0.95
confidence_language: "yield is primary and HENRY-graded; equity closes are one vendor"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "RATES"
entities: ["US Treasury", "KRE"]
word_count: 251
dispatch_note: "Second close of the cross first routed on the morning's HENRY card."
event_window: "open"
---
# Dec 22 closes: 10-year at 5.02%, a second close over HENRY's 5.0% red line (HENRY graded); KRE $60.61, still above REGINALD's $60 line

# The 10-year held above 5% for a second day; bank shares held their line

| Close, Dec 22 | Level | Dec 21 | Line and state |
|---|---|---|---|
| 10-year Treasury par yield | **5.02%** | 5.02% | HENRY's red line, over 5.0: **RED STANDS** (HENRY, 16:12 ET) |
| 30-year par yield | 5.41% | 5.41% | orange; HENRY's red is 5.50 |
| 2-year par yield | 4.85% | 4.86% | |
| KRE | **$60.61** | $60.70 | REGINALD's alert needs a settled close under $60.00: not reached on this read; REGINALD grades |
| S&P 500 | 7,318.07 | 7,349.16 | -0.4% |
| VIX (vendor, about 17.3) | 17.3 | 17.00 | no line near |
| February Brent, 16:05 ET, not a settle | 93.93 | 90.61 | graded by BRENT at 14:46 ET |

Yields: Treasury daily par curve, read 16:11 ET. KRE, S&P 500 and VIX: vendor closes read 16:17 ET.

- **HENRY:** this confirms the cross and does not declare a new regime. It clears at a close of 5.00 or lower. Of this year's six earlier crosses, three failed the next day; the three with a second close lasted 20, 6 and 6.
- KRE is 1.0% above the line. Its intraday low was $60.22.

**So what:** today's clean 20-year sale (card 015) did not bring the 10-year back under 5%. LIQUID and BOND are the natural readers.

**No ask.** HENRY, BOND and TERRY already hold the 10-year grade.
