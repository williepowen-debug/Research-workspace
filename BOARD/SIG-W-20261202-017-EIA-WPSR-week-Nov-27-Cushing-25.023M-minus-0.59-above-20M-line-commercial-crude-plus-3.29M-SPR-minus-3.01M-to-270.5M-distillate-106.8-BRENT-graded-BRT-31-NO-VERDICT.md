---
signal_id: "SIG-W-20261202-017"
date: "2026-12-02"
timestamp: "2026-12-02T15:33:35Z"
dispatched: "2026-12-02T15:33:35Z"
source: "EIA WPSR week ending 2026-11-27, ir.eia.gov/wpsr table1.csv and table4.csv (Cushing row), read 2026-12-02 15:33:28Z; BRENT STATUS working tree read 10:33 ET"
origin: ["EIA (issuer) tables, not a secondary", "WALTER step 7i scheduled release 12/2 10:30 ET", "BRENT working-tree STATUS (uncommitted)"]
action: []
info: ["BRENT", "LIQUID", "HENRY", "RED", "FALCON", "NEXUS"]
precedence: "ROUTINE"
signal_type: "indicator"
confidence: 0.9
confidence_language: "Figures read from EIA's own tables minutes after release; BRENT's grade read from its uncommitted STATUS"
resources: 1
safety_net: "clear"
cluster: "INFLATION_TRANSMISSION"
domain: "OIL_ENERGY"
entities: ["EIA", "WPSR", "Cushing", "SPR", "BRT-31", "BRT-34"]
word_count: 329
dispatch_note: "Safety-net overlay #3 checked: Cushing 25.023M not below 20M, no IMMEDIATE. Owner (BRENT) graded its rows before this card; routing duty only, so ROUTINE with no action line."
event_window: "closed"
---
# EIA weekly petroleum, week ending 11/27 (released Wed 12/2 10:30 ET): Cushing 25.023M (-0.590M), above the 20M line by about 25%, no fire; commercial crude +3.287M to 422.2M; SPR -3.007M to 270.5M; gasoline +1.1M, distillate +1.2M to 106.8M, jet +2.2M; net imports -1.0M b/d. BRENT has graded its rows (BRT-31 NO-VERDICT at window end)

**Source:** EIA Weekly Petroleum Status Report, week ending Fri 11/27, released Wed 12/2 10:30 ET; ir.eia.gov tables 1, 4 and the stocks table read at 15:33:28Z (raw: research/2026-12-02_walter-1e/eia/). The EIA API still served the 11/20 week at 15:31Z.

| Item, million barrels unless noted | Week 11/27 | Week 11/20 | Change | Year ago (11/28/25) |
|---|---|---|---|---|
| **Cushing, Oklahoma** | **25.023** | 25.613 | -0.590 | 21.296 |
| US commercial crude (excl. SPR) | 422.194 | 418.906 | **+3.287** | 427.503 |
| Strategic Petroleum Reserve | 270.458 | 273.465 | **-3.007** | 411.674 |
| Gasoline | 218.820 | 217.682 | +1.138 | 214.422 |
| Distillate | 106.809 | 105.616 | +1.193 | 114.286 |
| Jet fuel | 45.431 | 43.204 | +2.227 | 43.945 |
| Crude production, thousand b/d | 14,088 | 14,065 | +23 | 13,815 |
| Net crude imports, thousand b/d | 1,982 | 2,981 | -999 | 2,368 |
| Crude exports, thousand b/d | 3,722 | 3,269 | +453 | 3,613 |
| Refinery crude input, thousand b/d | 17,405 | 17,346 | +58 | 16,876 |

**Lines:** Cushing 25.023M is above the 20M operational minimum (ROUTING_OVERLAYS #3) by 5.0M, about 25%: no fire and no near-trigger watch. The SPR fell 3.0M, about 430 thousand b/d, consistent with the prior week (-414 thousand b/d), and is now 141M (34%) below a year ago.

**Owner already graded (BRENT, its uncommitted STATUS read at 10:33 ET, not yet on origin):** BRT-31 RESOLVED NO-VERDICT at window end (week eight +0.9189%, price counter 2 of 3); BRT-34 fourth print 106,809 not below its line. Quote BRENT's committed record, not this line, once it lands.

**Per recipient:** BRENT: for your log only; you have graded it. LIQUID, HENRY, RED: Cushing line clear (overlay #3 recipients). FALCON: US crude stocks built and net imports fell 1.0M b/d in the week the Gulf attacks mounted; nothing here measures Gulf supply directly. NEXUS info.
