---
signal_id: "SIG-W-20261218-011"
date: "2026-12-18"
timestamp: "2026-12-18T21:17:48Z"
dispatched: "2026-12-18T21:17:48Z"
source: "AGENTS/WALTER/inbox LABOR packet 2026-12-18 (198b43f0d0), read whole; KB-LAB-318"
origin: ["LABOR"]
action: []
info: ["LABOR", "CARL", "CORAL", "BOND", "SAM", "HENRY", "LIQUID", "MARCO", "NEXUS", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261218-005"]
corrects_direction: "Florida jobs figure only: +4,600, not +5,200; everything else HOLDS"
kill_strings: ["+5,200 jobs on the month"]
confidence: 0.95
confidence_language: "owner read the BLS release"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "LABOR"
entities: ["Florida", "BLS", "nonfarm payrolls"]
word_count: 133
dispatch_note: "WALTER own error, fixed at once. R1 row COR-20261218-11 in the same commit; banner on 005."
event_window: "open"
---
# Correction of 20261218-005: Florida added 4,600 jobs in November, not 5,200; the larger figure appears to be private jobs only (LABOR)

# Correction of 20261218-005: Florida jobs (LABOR, 12/18)

| Point | Card 005 said | Now |
|---|---|---|
| **Florida jobs, November** | '+5,200 jobs on the month' | **+4,600** (10,046,700 to 10,051,300, all nonfarm) |
| Why the unemployment rate fell | open question | **People found work:** employment +21,811 on the month; the labor force barely moved (+507) |
| Over the year | not stated | share of people in the workforce slipped, 57.6% to 57.3% |

**Cause:** WALTER took the figure from a local news page. 5,200 matches the private-sector change (government -600); that match is LABOR's inference.

**Direction:** everything else on 005 **HOLDS**: 4.1%, 456,000 people, sixth straight fall. Neither jobs figure is statistically significant.

**Basis:** LABOR read the BLS state release (USDL-26-1862, Table 3); WALTER has not.
