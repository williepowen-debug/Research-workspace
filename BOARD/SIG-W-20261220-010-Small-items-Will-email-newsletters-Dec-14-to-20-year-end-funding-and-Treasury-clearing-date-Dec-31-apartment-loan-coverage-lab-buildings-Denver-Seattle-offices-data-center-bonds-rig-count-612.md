---
signal_id: "SIG-W-20261220-010"
date: "2026-12-20"
timestamp: "2026-12-20T19:00:15Z"
dispatched: "2026-12-20T19:00:15Z"
source: "Will's Gmail, approved senders only (WQ-907, 2026-12-20): Trepp CRE Rundown 12/14 to 12/18, Lighthouse Macro 12/14 and 12/19, National Mortgage News 12/14 to 12/18, Baker Hughes 12/18, ICE 12/16, Google Alerts 12/19 and 12/20, Sun Sentinel alerts 12/17 to 12/20; read 18:56Z to 18:58Z"
origin: ["Will's Gmail newsletters"]
action: []
info: ["LIQUID", "BOND", "CREED", "REGINALD", "FLG", "HOMER", "OZK", "VULCAN", "BROCK", "CORAL", "BRENT", "CARL", "SAM", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.7
confidence_language: "reports: each row states how it was read"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Trepp", "Lighthouse Macro", "Baker Hughes", "Bank OZK", "SouthState", "Selig", "Westbrook Corporate Center", "Hilton Suites Chicago Magnificent Mile", "Coral Springs"]
word_count: 814
dispatch_note: "WQ-622 A small-items fold; first read of the second Gmail trial (WQ-907). ROUTINE, no PRIORITY leg claimed; no threshold crossed. TERRY reads BOARD."
event_window: "open"
case: ["Selig Office Portfolio, Seattle WA [CASE-CREED-192]", "Westbrook Corporate Center, IL [CASE-CREED-157]", "Hilton Suites Chicago Magnificent Mile, Chicago IL", "Urban Equities apartment complex, Franklin TN"]
---
# Small items from Will's email newsletters, 12/14 to 12/20: year-end funding meets the Treasury clearing date on 12/31; weak coverage on 2021-22 apartment loans; lab buildings; Denver and Seattle offices; data-center bond spreads; US rig count 612

# Small items: Will's email newsletters, Mon 12/14 to Sun 12/20

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Year-end funding.** Lighthouse Macro: reserves $2.996T [12/16], SOFR 2 bp over the Fed's reserve rate [12/17]. The SEC's central-clearing date for Treasury cash trades is also **12/31** (repo 6/30/2027). Last year-end the Fed's repo facility lent a record $74.6B | newsletter 12/19, full text; clearing dates also on the SEC's page by search extract, a later extension not ruled out | combo:LIQUID/year-end-funding LIQUID, BOND |
| 2 | **Treasury buybacks:** dealers offered $326.8B this quarter to 12/17, Treasury bought $45.9B, its largest quarter. Dealers held $474.7B of Treasuries [12/09], down from $520.0B [11/25] | Lighthouse Macro 12/19, full text; not checked at Treasury or the New York Fed | combo:LIQUID/year-end-funding BOND, LIQUID |
| 3 | **Apartment loans made in 2021 and 2022:** $32.5B earn under 1.15 times their debt payments, $19.4B under 1.0 times, out of $212B reporting [Nov]. Nearly half of the floating-rate loans are under 1.15 | Trepp 12/17, newsletter summary; report not opened | combo:CREED/apartment-coverage CREED, REGINALD, FLG, HOMER |
| 4 | **Lab buildings:** 4.41% of CMBS loan balance in special servicing, from 0.44% a year earlier; delinquency only 0.35%. Parking garages 16.16% delinquent, on $0.93B [both Oct] | Trepp 12/18, full text. Trepp warns one large loan can move these | combo:CREED/lab-space CREED, OZK |
| 5 | **Denver offices:** 23.4% of $2.5B of CMBS office loans delinquent, foreclosed, lender-owned or past maturity; about 39% in special servicing. Downtown vacancy 40.1% (CBRE, Q3) | Trepp 12/17, full text | combo:CREED/office-markets CREED |
| 6 | **Seattle, Selig portfolio** [CASE-CREED-192]: nine buildings appraised at $250.8M, from $544.5M in 2015; 56% occupied. Downtown vacancy 35.8% (Cushman, Q3) | Trepp 12/14, full text | combo:CREED/office-markets CREED |
| 7 | **Westbrook Corporate Center, Illinois** [CASE-CREED-157]: appraised in September at $42.2M against an $84.5M loan; bondholders taking control after an August foreclosure sale; a tenant with about 11% of the space is leaving | Trepp 12/17, full text | combo:CREED/named-cases CREED |
| 8 | **Hilton Suites Magnificent Mile, Chicago:** the bond trust is selling it for conversion to 288 apartments, closing due in January; price not known. Loan was $64.45M, last appraisal $37.1M | Trepp 12/15, citing Crain's, full text | combo:CREED/named-cases CREED |
| 9 | **Apartment complex in Franklin, Tennessee** (name not given): Urban Equities handed it to its lender, Harbor Group, over a 2021 loan | Nashville Business Journal 12/18 alert: reported, page not read | combo:CREED/named-cases CREED |
| 10 | **Data-center bonds:** investors asked 177 bp over benchmark on the top class by 11/13, from 123 bp in January, while other single-borrower deals tightened to 130 from 134. No such loan is delinquent [Oct] | Trepp 12/16, full text | combo:VULCAN/data-center-debt VULCAN, BROCK, CREED |
| 11 | **Bank OZK** lent nearly $94M to build 405 apartments in West Palm Beach (Belvedere Park). A Donald Trump Jr. group is a sponsor, per the Palm Beach Post | Trepp 12/14, full text; Palm Beach Post 12/18: reported, page not read | combo:OZK/new-lending OZK, CORAL |
| 12 | **Coral Springs, Florida** paused a sports complex, described as among the first local projects stopped by Amendment 3, the property tax cut | Sun Sentinel 12/17, email headline and summary | combo:CORAL/amendment-3 CORAL |
| 13 | **SouthState,** a Florida bank, faces a federal fair-housing probe of a lending program; Wells Fargo was the first such target | National Mortgage News 12/17, headline and summary | combo:CORAL/florida-banks CORAL, REGINALD |
| 14 | **US oil rigs 476, up 4 on the week and 70 on the year** [12/18]; all US rigs 612 (+4). Canada 223 (-21) | Baker Hughes email 12/18, full text. This reaches us by email while its website refuses us | combo:BRENT/rig-count BRENT |
| 15 | **Home equity:** owners withdrew $55.4B in Q3, 47% below the norm. ICE's December Mortgage Monitor is out, but its email is a link with no figures | National Mortgage News 12/15, headline; ICE email 12/16 | combo:HOMER/home-equity HOMER, CARL |
| 16 | **Japanese companies** raised a record $160.4B in bonds overseas, 1.5 times their domestic issuance | bloomingbit and Nikkei Asia alerts: reported, page not read | combo:SAM/japan-funding SAM |

**Repeats, not new:** builder sentiment 24 (20261216-005); Terminal Warehouse (20261220-002); the 12-day bank-stock slide (20261216-019); final bank capital rules (20261210-010); the 12/02 buyback's $75.8B of offers (20261204-005); Destiny USA is card 20261220-009.

**Forward view (WALTER's, routing only):** rows 1 and 2 meet on 12/31. Funding is quiet now, and the test is how fast any year-end borrowing is repaid. Grading is LIQUID's (LIQ-11).

**Coverage:** 14 newsletters, 19 Google Alerts (168 headlines, read by a helper) and 25 Sun Sentinel alerts (titles). A newsletter gives its own account, not the original article.

**No ask.**
