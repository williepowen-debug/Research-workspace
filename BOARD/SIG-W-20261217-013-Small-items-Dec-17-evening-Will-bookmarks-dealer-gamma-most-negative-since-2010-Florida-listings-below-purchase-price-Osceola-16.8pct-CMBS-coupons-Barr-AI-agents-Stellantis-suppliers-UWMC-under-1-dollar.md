---
signal_id: "SIG-W-20261217-013"
date: "2026-12-18"
timestamp: "2026-12-18T01:59:26Z"
dispatched: "2026-12-18T01:59:26Z"
source: "Will X bookmarks scan 2026-12-18T01:54:57Z (BM-20261218-01); inbox packets from CYPHER (3076b17304), OTTO (451c68dc43), REGINALD (86250e7006), all read whole; Research-Intake 2026-12-17 titles; FRED and EIA reads 12/17 (CALENDAR-RECONCILIATION.tsv)"
origin: ["x-bookmark", "CYPHER", "OTTO", "REGINALD", "RESEARCH-INTAKE"]
action: []
info: ["HENRY", "OTTO", "CORAL", "CREED", "CYPHER", "REGINALD", "LIQUID", "SHADE", "VULCAN", "HAWK", "KREW", "BROCK", "HANS", "HOMER", "MIDAS", "GIBBS", "BRENT", "AEOLUS", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.6
confidence_language: "mixed: each row states how it was read"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "META"
entities: ["Morgan Stanley", "dealer gamma", "Parcl Labs", "CRED iQ", "Barr", "Customers Bank", "Schwab", "Stellantis", "UWMC", "Node.js", "Northam"]
word_count: 671
dispatch_note: "WQ-622 A small-items fold; Will bookmarks plus desk packets."
event_window: "open"
---
# Small items Thu 12/17 evening: Morgan Stanley puts dealer gamma at its most negative since 2010, 17% of Osceola listings ask less than the seller paid, CMBS loan costs by property type, Fed Governor Barr on AI agents in bank accounts, and others

# Small items, Thu 12/17 evening

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Morgan Stanley QDS: dealers' S&P 500 gamma about -$8bn per 1% move, the most negative since at least 2010**; short on only 11% of days in five years; spread over the next month's expiries. Posted 12/17 13:21Z, before the rally | Will bookmark; MS chart read | combo:HENRY/positioning HENRY |
| 2 | 'About $7.7 trillion of US options expire Fri 12/18, about 28% of the market' (Citadel Securities, relayed) | Will bookmark; relay, source not read | combo:HENRY/positioning HENRY |
| 3 | **Parcl Labs, updated 12/16: share of listings asking below the seller's purchase price.** Osceola 16.8%, Charlotte 13.7, Pasco 13.3, Polk 13.1, Manatee 13.0, Lee 13.0, Hillsborough 12.9, St. Lucie 11.4, Sarasota 11.0, Pinellas 11.0; US 7.2%; 43.5% of 1,337,403 US listings cut price. The poster's '1 in 5 Polk sellers underwater' is not on the chart | Will bookmark; Parcl map read | combo:CORAL/fl-housing CORAL |
| 4 | **CRED iQ: median coupon on 242 new CMBS conduit loans since 10/01.** Hotel 7.70%, mixed use 7.49, office 7.29, industrial 6.99, retail 6.98, self storage 6.68, multifamily 6.54, manufactured housing 6.21; high 8.32 (New Jersey hotel), low 5.55 (Lahaina retail) | Will bookmark; post text | combo:CREED/cre-financing CREED |
| 5 | **Fed Governor Barr, 11/16:** 'major banks now report finding AI agents attempting to take actions in retail customer accounts, without the bank being able to verify authenticity, consent, and alignment with customer instructions'. No bank, count or loss named | REGINALD read the speech; a month old | combo:CYPHER/ai-agent-fraud CYPHER, REGINALD |
| 6 | **Wire delays and Schwab, updates to 20261210-014, 20261211-001, 20261216-016:** Customers Bank blames a security incident at an unnamed third-party provider (The Information 12/10); Metropolitan Commercial acknowledged disruption; Choice's vendor was PortX, not Finzly; the claim that rail operators paused Finzly over fraud is one source. Schwab took thinkorswim desktop offline itself after activity that 'warranted further review' (CNBC 12/17), not said to be cyber | CYPHER's packet | combo:CYPHER/payments-outage CYPHER, LIQUID, REGINALD, SHADE, VULCAN, HAWK, KREW |
| 7 | **Stellantis suppliers' share of sales from Stellantis:** Strattec 16%, Dauch about 13%, Dana about 13%, Garrett 12%, Adient 11%, Cooper-Standard 10%, Lear 8.9%. None is known to be one of the four unpaid suppliers. OTTO, unscored: about 70% that one cites the production cuts by 2/28/2027, about 10% late payment | OTTO's packet, from 10-Ks | combo:OTTO/supplier-volume OTTO, LIQUID, BROCK, REGINALD, HANS |
| 8 | 'JPMorgan says banks are trading like a recession is coming' | Will bookmark; headline only, images are a logo and stock art, no note found | combo:REGINALD/bank-stocks REGINALD, KREW |
| 9 | UWM Holdings (UWMC) closed under $1, at 0.99, on 12/16 (vendor daily); repeat theme of 20260809-012 | Will bookmark; vendor price | combo:HOMER/mortgage-lenders HOMER |
| 10 | Node.js 26.15.1 fixes a critical flaw in JSON.parse() (CVE-2026-143945) in the 26.x line; 24.x and 22.x not affected | Will bookmark; advisory linked, not opened | combo:CYPHER/software-vulns CYPHER |
| 11 | Morningstar: AI spending growth to slow sharply in 2027, Nvidia and Micron named | titles only, not read | combo:VULCAN/ai-capex VULCAN |
| 12 | Northam Platinum invites expressions of interest, phase 1 of a strategic process | title only, not read | combo:MIDAS/pgm MIDAS |
| 13 | 'US and UK banks enjoy $2.2tn boost from watered-down capital rules' (FT) | title only, not read | combo:REGINALD/capital-rules REGINALD, GIBBS |
| 14 | US import prices +0.8% in November, export prices -0.7% (WALTER arithmetic on FRED) | FRED read at boot | combo:HENRY/inflation HENRY |
| 15 | EIA natural gas storage, week to 12/11: -55 Bcf to 3,756 Bcf, 6.2% above the five-year average | EIA read 12/17 | combo:BRENT/inventories BRENT, AEOLUS |

Not carded: a FedEx cargo jet ran 600 feet off a Miami runway (no position, gate or theme).

**No action asked.** Optimum and Brightspeed are on 20261217-012.
