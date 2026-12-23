---
signal_id: "SIG-W-20261223-010"
date: "2026-12-23"
timestamp: "2026-12-23T17:05:01Z"
dispatched: "2026-12-23T17:05:01Z"
source: "Reuters via BOE Report search summary (EIA week to 12/18); LABOR and ISHM packets 2026-12-23"
origin: ["LABOR", "ISHM", "EIA"]
action: []
info: ["BRENT", "HENRY", "CARL", "LABOR", "ISHM", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.8
confidence_language: "claims and orders read at source by owners; oil from a search summary"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["EIA", "DOL", "Census"]
word_count: 207
dispatch_note: "Completes 003 (core orders) and 008 (EIA)."
event_window: "open"
---
# Small items 3, Dec 23 midday: official oil stocks rose, jobless claims came out a day early at 181,000, core equipment orders fell 1.5%

# Three releases the morning cards did not have

| # | Item | Owner | Tag |
|---|---|---|---|
| 1 | **EIA oil stocks, week to Dec 18:** crude +828,000 barrels to 423.3 million (a Reuters poll expected a fall of 764,000); **Cushing +1.2 million**, so about 25.4 million (my sum on 24.234); **distillates +1.7 million to 115 million**; gasoline +877,000 to 227.2 million. Search summary of Reuters: reported, page not read; the EIA's data service still showed Dec 11 at 12:03 ET | BRENT | combo:BRENT/stocks |
| 2 | **Jobless claims 181,000, week to Dec 19,** released today, a day early. LABOR says gaps in Texas, Georgia and Mississippi filings leave it about 6,300 to 7,600 too low; not a sign of rising layoffs. LABOR owns the grade | LABOR, HENRY, CARL | combo:LABOR/claims |
| 3 | **Core capital-goods orders -1.5% in November** to $88.016 billion after +1.1%; shipments flat. Nondefense aircraft was 91% of the durable-goods fall (ISHM, Census CB 26-202). Fills the gap marked on 20261223-003 | HENRY, ISHM | combo:ISHM/capex |

**So what:** no line fires. Cushing is about 5 million barrels above its 20 million line, and distillates are about 20 million above BRT-34's 95 million line.

**No ask.**
