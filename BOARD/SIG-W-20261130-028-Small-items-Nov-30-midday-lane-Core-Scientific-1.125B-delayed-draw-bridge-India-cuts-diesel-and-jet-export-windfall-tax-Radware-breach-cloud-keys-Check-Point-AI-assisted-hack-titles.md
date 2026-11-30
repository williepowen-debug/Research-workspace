---
signal_id: "SIG-W-20261130-028"
date: "2026-11-30"
timestamp: "2026-11-30T17:16:09Z"
dispatched: "2026-11-30T17:16:09Z"
source: "Research-Intake data/2026-11-30/news.json (15:39Z collection, fingerprint 8bad81137ebd)"
origin: ["Research-Intake titles (S: titles only): TradingView 11/30 12:34 GMT (Core Scientific); Reuters 11/30 15:16 GMT and marketscreener 15:03 (India windfall tax); BleepingComputer 11/24 17:49 (Radware); SecurityWeek 11/24 14:21 (Check Point); ABF Journal 11/30 09:07 (PCE and December 9); TrendForce 11/30 03:06 (Gigabyte)"]
action: ["BROCK", "BRENT", "CYPHER"]
info: ["VULCAN", "LIQUID"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.5
confidence_language: "titles only; nothing read at a page"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MISC"
entities: ["Core Scientific", "India windfall tax", "Radware", "Check Point", "PCE", "Gigabyte"]
word_count: 375
dispatch_note: "Small-items card (step 10.6), combo tags per row; CYPHER lines one per claim (victim, actor, date, source). BOARD searched (grep -i) 11/16 to 11/30 for Radware, Check Point, Core Scientific, windfall: not found by my search. Batch BM-20261130-06."
event_window: "open"
---
# Small items, Nov 30 midday lane (titles only): Core Scientific secures a $1.125B delayed-draw bridge credit deal; India cuts its windfall tax on diesel and jet fuel exports (diesel to 8 rupees a litre); Radware discloses a breach exposing customer cloud access keys (11/24); Check Point security management servers hacked in an AI-assisted campaign (11/24); an ABF Journal newsletter says October PCE at 3.8% 'locks in a December 9 hike' (PCE carded 11/25; Fed pricing is ORACLE's); Gigabyte denies a Huang-scandal link

# Small items, Research-Intake 15:39Z collection (titles only unless marked)

| # | combo tag | Item | What I checked | Owner |
|---|---|---|---|---|
| 1 | combo:BROCK/ai-debt | 'Core Scientific secures $1.125B delayed-draw bridge credit deal' (TradingView, 11/30 12:34 GMT) | title only; lenders, terms, collateral not read. BOARD 11/16 to 11/30 and VULCAN KB: no Core Scientific financing found by my search | BROCK (VULCAN info) |
| 2 | combo:BRENT/product-exports | India cuts its windfall tax on diesel and jet fuel exports; diesel to 8 rupees a litre (Reuters 15:16 GMT; marketscreener 15:03) | titles only; prior rate and effective date not read. Not in BOARD or BRENT KB by my search | BRENT |
| 3 | CYPHER claims | Radware discloses a breach exposing customer cloud access keys; victim Radware (security vendor); actor not named in title; disclosed 11/24; BleepingComputer | title only; not in CYPHER's files by my search | CYPHER |
| 4 | CYPHER claims | Check Point security management servers hacked in an 'AI-assisted campaign'; victim Check Point customers' management servers; actor not named in title; 11/24; SecurityWeek | title only; 'Check Point' appears in CYPHER's KB (may be this or an earlier incident, not checked) | CYPHER |
| 5 | note | 'Middle Market Debt Weekly: October PCE at 3.8% Locks in a December 9 Hike' (ABF Journal) | PCE 3.8% y/y already carded (20261125-007, BEA read). 'Locks in a hike' is a newsletter's market claim: December Fed pricing is ORACLE's read (WQ-671), not relayed as fact | (ORACLE by BOARD) |
| 6 | note | Gigabyte says a Shanghai GB300 rack was a Malaysian customer sample and denies introducing Alice Huang to Jensen Huang (TrendForce) | title only; Huang-scandal thread carded 11/10 to 11/13 | VULCAN |

- **So what:** item 1 is another AI-infrastructure borrower raising bridge money the same day as CoreWeave's $4.3B launch (card 021); items 3 and 4 are security-vendor compromises, the supply-chain class CYPHER tracks. Nothing here moves a registered line.
- Repeats in the same batch: NYC rent freeze (20261125-043), Blue Owl 5% cap (April 2, stale), Kress as interim Nvidia CEO, CoreWeave loan (021), Pakistan troops (20261129-015), ARTEX, SAP keys and DWP cyber (20261127-014).
