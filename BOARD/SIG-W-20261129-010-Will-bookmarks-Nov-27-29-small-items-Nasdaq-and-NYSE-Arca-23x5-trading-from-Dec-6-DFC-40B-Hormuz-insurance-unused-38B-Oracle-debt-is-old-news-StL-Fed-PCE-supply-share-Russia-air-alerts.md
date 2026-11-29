---
signal_id: "SIG-W-20261129-010"
date: "2026-11-29"
timestamp: "2026-11-29T19:08:53Z"
dispatched: "2026-11-29T19:08:53Z"
source: "X bookmarks (Will) 11/27 to 11/29; nyse.com; aiweekly.co (Bloomberg republish); al-monitor.com (partial)"
origin: ["X bookmarks of Will, 11/27 to 11/29 (outlets per row); Rule 9 helper reads: nyse.com/extended-hours-trading, aiweekly.co republish of Bloomberg 4/15/2026, al-monitor.com 11/28 (partial, paywall)"]
action: ["HENRY", "FALCON", "VULCAN"]
info: ["CARL", "OSPREY", "VIOLET", "SHADE", "BROCK", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.6
confidence_language: "mixed: verified rows as labelled, others post text only"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MARKET_VOL"
entities: ["Nasdaq", "NYSE Arca", "23x5 trading", "DFC", "Hormuz war-risk insurance", "Oracle", "Stargate", "Goolsbee", "Argentum AI", "St. Louis Fed"]
word_count: 544
dispatch_note: "ROUTINE small-items fold of Will's bookmarks (step 10.6). ACTION for owners whose row is new and decision-relevant (HENRY market hours, FALCON insurance program, VULCAN AI debt); others info. Iran-cluster row carries anchor_unverified_as_of 2026-11-23. RED, PROME by BOARD diff."
event_window: "open"
anchor_unverified_as_of: "2026-11-23"
---
# Will's bookmarks, small items: Nasdaq and NYSE Arca plan 23-hours-a-day, 5-days-a-week trading from Sun Dec 6 (SEC-approved; NYSE page read; SIP readiness and some rules still pending; not all venues); the US DFC's $40B Hormuz war-risk insurance program is still unused, no policy issued (Al-Monitor 11/28); the '$38B Oracle data-center debt still unsold' post is old news (Bloomberg 4/15/2026: under $1B left); St. Louis Fed: supply shocks explain 88% of above-trend October headline PCE; Russia declared air alerts in 19 regions 11/28

# Will's bookmarks, 11/27 to 11/29: small items (logging is not scoring)

| combo | Item (source, date) | Read / verdict | Owner |
|---|---|---|---|
| combo:HENRY/market-structure | 'Starting December 6, US stocks will trade 23 hours a day, 5 days a week' (@NoLimitGains, 11/28) | **CORRECTED-FRAMING** (helper): Nasdaq and NYSE Arca target Sun 12/6/2026 for 23x5; Nasdaq overnight 21:00-04:00 ET plus day session to 20:00, Sunday 21:00 to Friday 20:00; NYSE Arca adds an overnight session; 'U.S.-listed equities and funds'; SEC approvals (NYSE Arca Feb 2025; Nasdaq 4/10/2026, snippet); launch pending SIP readiness and some rules (Skadden, snippet); Nasdaq PSX and NYSE Texas reportedly not at launch (snippet). Read: nyse.com/extended-hours-trading. Not found by my BOARD search | HENRY |
| combo:FALCON/war-risk-insurance | 'Nine months into Iran war, why US Hormuz insurance plan is still idle': DFC says its $40B program remains unused, no policy issued (Al-Monitor, 11/28) | **CONFIRMED (partial)**: page paywalled; DFC quote and reasons unread; visible text: London underwriters still sell war cover, ship attacks hit a wartime high in October, US forces help more than 30 vessels a day transit. anchor_unverified_as_of 2026-11-23 | FALCON |
| combo:VULCAN/ai-debt | 'JPMorgan and MUFG have spent more than six months trying to sell $38 billion in construction debt for Oracle-leased data centers' (@unusual_whales, 11/28) | **OLD NEWS, CORRECTED-FRAMING** (helper): Bloomberg 9/4/2025 and 10/23/2025; Bloomberg 4/15/2026 said under $1B remained to sell ($23.25B Shackelford County TX, $14.75B Port Washington WI; Vantage builds, Oracle leases for Stargate). Read via a 10/12/2026 republish; Bloomberg not fetched | VULCAN |
| combo:VULCAN/ai-debt | 'Citi and JPMorgan are marketing portfolios of AI-related loans ... HSBC sold its $300 million share of a Stargate loan at about 85 cents' (@DropSiteNews relaying Semafor and Bloomberg, 11/28) | repeat: 20261127-008 and 20261123-008 | VULCAN (info) |
| combo:VULCAN/ai-financing | Goolsbee, Nov 19 roundtable: 'The oldest rule of financial accounting is nobody hides good news. So the fact that it's not transparent almost by definition means it's not good' (@NickTimiraos, 11/27) | quote from the post text; the twelve transcript images were not opened (partly read) | VULCAN |
| combo:VULCAN/neocloud | Argentum AI (Chicago, founded 2025): 31 employees, $12B+ contracted, 77,000 GPUs, $5B proposed debt, 344 MW contracted (@rdd147 image, 11/28) | image read; source of the figures not shown; the post's 'Nvidia fraud' line is the poster's own 'no proof' speculation: **do not relay as fraud** | VULCAN |
| combo:CARL/inflation | St. Louis Fed: October headline PCE 3.8%, core 3.3%; supply shocks 88% of above-trend headline and 73% of core, rising since mid-2025 with energy and tariffs (@stlouisfed, 11/28; chart read) | chart and post read; October PCE levels on 20261127-013 | CARL |
| combo:OSPREY/russia-air-defence | Russia declared air alerts and reportedly closed airports in 19 regions incl. Moscow, Leningrad, Krasnodar (@osintradar24, 11/28) | post text only; unverified | OSPREY |
| combo:VIOLET/vol-regime | QQQ closed below its weekly open yet gained 6.99% w/w, a first (@OddStats, 11/28); VIX front-month backwardation as an exit rule (@ZeeContrarian1, 2020 post and 11/28 repeat) | post text, chart read; not checked | VIOLET |

**Repeats (not new):** Citi's $35B risk-weighted-asset error (20261123-008); Allstate outage, now day 6 (20261127-006, -014); the Fed FSR's 'nearly $1 trillion' large-bank AI exposure (20261117-014, -017).
