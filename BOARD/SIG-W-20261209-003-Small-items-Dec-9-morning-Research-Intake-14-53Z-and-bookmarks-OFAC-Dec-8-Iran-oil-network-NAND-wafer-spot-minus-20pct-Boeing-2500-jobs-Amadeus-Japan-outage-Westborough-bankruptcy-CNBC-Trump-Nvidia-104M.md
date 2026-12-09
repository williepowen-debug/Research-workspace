---
signal_id: "SIG-W-20261209-003"
date: "2026-12-09"
timestamp: "2026-12-09T14:58:20Z"
dispatched: "2026-12-09T14:58:20Z"
source: "Research-Intake collection 2026-12-09T14:53Z (titles; Google News RSS); US Treasury press release sb0706 dated 2026-12-08 and Al Jazeera explainer 2026-12-09 (read by a Rule 9 helper, P); CNBC 2026-12-08 06:00 ET Luke Fountain (read by a helper, P); X bookmarks fetched 14:51Z; EDGAR NVDA 14:51:08Z (P); NBS English press-release page about 14:51Z (helper, P); vendor yfinance 14:49:43Z; FRED 14:49:54Z; flood_alerts.py 14:50:25Z"
origin: ["RESEARCH-INTAKE 14:53Z batch", "X bookmarks (Will)", "WALTER boot scan"]
action: []
info: ["BRENT", "FALCON", "VULCAN", "ZHAO", "LABOR", "CYPHER", "CREED", "SHADE", "HANS", "SAM", "OSPREY", "YURI", "WATT", "ORACLE", "BOND", "FLG", "HOMER", "AEOLUS", "CORAL", "BROCK", "PROME", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.6
confidence_language: "two items read at the page (Treasury, CNBC); the rest are titles only, labelled per row; claims are claims"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "AI_CAPEX"
entities: ["OFAC", "Operation Economic Outcast", "Viktor Baranskyi", "HAO FAN", "SALUTE LEGEND", "Kingdom Tower", "Sidi Kerir", "TrendForce", "Samsung", "Micron", "Boeing", "Spotify", "Amadeus", "Texas Workforce Commission", "Westborough Shopping Center", "Clear Spring Life", "Delaware Life", "ECB", "HIBOR", "Huafa", "PJM", "Polymarket", "Nvidia", "Jensen Huang", "Realtor.com", "Cocoa", "St. Johns River"]
word_count: 1156
dispatch_note: "Small-items fold (WQ-622 A) for the 14:53Z batch (BM declared) and bookmarks. 7e(h): all 164 titles read; uncarded titles NO-ACTION in aggregate on the manifest. Duplicates: the AP 'second skyscraper' headline is the Kingdom Tower strike already carded 20261208-024 (the first was Faisaliah on Sunday); UKMTO gunfire off Yemen is 238 (20261208-013). 10.8: Westborough named-case entry, CREED INFO. Iran rows are facts of a designation and claims, not war-state framing; anchor full sweep 12/07, next about 12/14. Logging is not scoring."
event_window: "open"
---
# Small items, 12/9 morning (Research-Intake 14:53Z, 164 titles; two Will bookmarks): Treasury's 12/8 Iran oil-network sanctions (Treasury: no oil loaded onto vessels under the operation); TrendForce NAND wafer spot -20.46% in a week; Boeing about 2,500 job cuts; Amadeus outage cancels flights across Japan; Texas Workforce Commission site down amid hijack reports; Westborough Shopping Center owner bankrupt; CNBC: Trump's Nvidia-linked paper losses up to $104M before he pressed the board on Huang; nothing fired

# Small items, 12/9 morning: Research-Intake 14:53Z and two bookmarks

| # | Item | Theme | Source | Grade |
|---|---|---|---|---|
| 1 | **Treasury, 12/8 (OFAC, 'Operation Economic Outcast'):** a network around Viktor Baranskyi (former Ukrainian MP, now Russian national); companies in Moldova, Singapore, Russia, Greece, Dubai, Hong Kong, Seychelles, Marshall Islands, UK LPs; vessels SALUTE LEGEND (Iranian methanol), HAO FAN ('recently loaded more than 300,000 barrels of Iranian crude' from OLYM), SKYWAVE. Treasury: 'the regime has not loaded any oil onto vessels under Operation Economic Outcast'. Al Jazeera's count: 11 individuals, 21 companies, 2 tankers blocked; separate China/HK/Pakistan weapons-procurement action (Al Jazeera only). No Chinese refinery named | combo:BRENT/iran-exports; combo:FALCON/blockade | Treasury sb0706, Al Jazeera (P, helper) | official designation; not carded before by my search |
| 2 | Kingdom Tower: AP calls it the second Riyadh skyscraper hit in under a week (Faisaliah Sunday); Alwaleed bin Talal says repairs start tomorrow | combo:FALCON/riyadh | AP relays (S) | **repeat of 20261208-024** (event 12/9 local) |
| 3 | IRGC claims a tanker struck a mine and caught fire off Khasab (Baird Maritime 12/9) | combo:FALCON/hormuz-claims | title only | claim; likely the 12/7 to 12/8 claims on 20261208-026 row 2 |
| 4 | 'Sidi Kerir restart due in 2-3 days' (Oil & Gas Middle East 12/9) | combo:BRENT/saudi-west-route | title only | repeat theme of 20261208-019 titles |
| 5 | 'Iran in public shutdown over flu outbreak and gas shortages' (FT 12:49Z) | combo:FALCON/iran-domestic | title only | new by my search |
| 6 | Eisenkot agrees a coalition deal with an ultra-Orthodox party ahead of the confidence vote (FT 14:01Z, 14:04Z) | combo:FALCON/israel-politics | title only | follows the anchor's 12/6 line |
| 7 | **Memory:** TrendForce says 512Gb TLC NAND wafer spot prices fell 20.46% in a week on inventory sell-offs (12/9); Samsung's reported 20% DRAM price hike lands as Bernstein downgrades Micron; Deutsche AM 'AI capex growth has peaked'; MiniMax open-sources a method to move KV cache from HBM to SSDs | combo:VULCAN/memory-cycle | titles only | the weekly NAND figure is new by my search |
| 8 | TrendForce: US export controls expected to push advanced chip orders to Chinese foundries | combo:VULCAN/export-controls; combo:ZHAO/china | title only | |
| 9 | Boeing prepares layoff notices, about 2,500 commercial-aircraft jobs, on 737 production problems (Reuters, Yahoo titles); Spotify cuts 400 (5%) and warns of more in 2027 | combo:LABOR/layoffs | titles only | |
| 10 | **Outages:** Amadeus outage cancels flights across Japan (14:14Z title; an AP listing reads 'more than 100 domestic flights'); cause not stated in what I saw. Same AP listing: 'Iranian state actors likely behind cyberattack disrupting UK company, minister says' | combo:CYPHER/outages; combo:SAM/japan | titles only | cause unknown; not bank-supplier class |
| 11 | Texas Workforce Commission site down for days amid account-hijack reports (BleepingComputer 12/8) | combo:CYPHER/public-sector; combo:LABOR/claims-data | title only | could touch Texas jobless-claims filing; unverified |
| 12 | Reps. Waters and Pettersen urge immediate FSOC action on AI threats to financial accounts (12/9); FT: Anthropic moves to block Claude being used to crack security systems | combo:CYPHER/ai-fraud | titles only | |
| 13 | **Named CRE case:** Westborough Shopping Center (Westborough MA) owner files for bankruptcy; foreclosure auction postponed | combo:CREED/named-cases | Worcester Business Journal 12/8, title only | case entry; lender not read |
| 14 | Delaware Life / Clear Spring annuity class action (openclassactions.com, a plaintiff-solicitation site, 12/9) | combo:SHADE/delaware-life | title only | not evidence a suit is filed; theme 20261202-045 |
| 15 | ECB: Reuters poll, economists unanimously expect a hike next week; Nagel 'may need another hike' | combo:HANS/ecb | titles only | HANS-T-04 (deposit 2.75 or more) is HANS's grade at the decision |
| 16 | 1-month HIBOR 3.59%, highest in over a year, ahead of the Fed (AAstocks); Reuters: Huafa woes spotlight local-government debt risk | combo:ZHAO/hibor; combo:ZHAO/lgfv | titles only | Huafa theme 20261202-038 |
| 17 | Yen weakens toward intervention-risk territory ahead of the Fed; USD/JPY 161.2 at 09:45 ET | usdjpy-160-intervention (SAM) | titles; vendor | |
| 18 | Russia considers turning some fuel export terminals into import facilities (Al Arabiya, citing a report) | combo:OSPREY/refinery-strikes; combo:YURI/export-instruments | title only | |
| 19 | Dangote plans $68B Africa expansion incl. a 700,000 b/d Egypt refinery; Morgan Stanley cuts its oil forecast on a 2027 glut; Goldman: Gulf exports adapting to shipping attacks; US gasoline at a 9-month low | combo:BRENT/balances | titles only | |
| 20 | PJM capacity auction for 2029/30 opens (PJM Inside Lines 12/9) | combo:WATT/pjm | title only | results later |
| 21 | FT: Polymarket's $1bn fundraising held up on political-backlash worries; Trump Media's $2.5bn bitcoin bet unravels; CBO chief warns of a debt reckoning; No 10 says JCB must answer claims it sold diggers to Russia | combo:ORACLE/venues; combo:BOND/fiscal; combo:YURI/sanctions-evasion | titles only | |
| 22 | REBNY: costs at rent-stabilized buildings projected to rise twice as fast as rents (Crain's NY) | combo:FLG/rent-stabilized | title only | |
| 23 | Applied Digital prices $1.49B of senior secured notes for Delta Forge 1 (12/8) | combo:BROCK/ai-lending; combo:VULCAN/financing | title only | earlier Applied Digital items 20261207-009; this pricing not found by my search |
| 24 | **Bookmark (Will), CNBC 12/8 06:00 ET:** CNBC estimates Trump's stakes in Nvidia and 24 related companies lost up to about $104M from the eve of the Huang spy reports to the last session before Huang's 11/23 return, and gained up to $38.5M on 11/23; says Trump 'pressed Nvidia's board to reinstate Huang'. CNBC 'found no evidence' his finances motivated it; White House: holdings independently managed | combo:VULCAN/nvidia-governance | CNBC page (P, helper) | CNBC's own midpoint estimates, labelled 'up to'; its company counts vary 22 to 25 |
| 25 | **Bookmark (Will), @unusual_whales relaying Realtor.com:** a record 25.2 million Americans under 35 live with their parents, 1 in 3; about 70% of those aged 25 to 34 at home have jobs | combo:HOMER/household-formation | X post; Realtor.com page not read | claim, as relayed |
| 26 | Flood: Brevard FL warning updated 09:27 ET; Cocoa 17.29 ft at 14:15Z, still above the 17.2 homes line, forecast 17.3; Sanford 8.85, Astor 4.06, lines not reached | combo:AEOLUS/st-johns; combo:CORAL/st-johns | NWPS, NWS | standing state, no new record |
| 27 | Boot scan: nothing fired (VIX 21.5 at 09:30 ET, high 23.1; S&P 7,278 at 09:45 ET; KRE 65.92; HY OAS 3.63 [12/07], 12/8 not on FRED at 14:49Z). Nvidia: no 10-Q on EDGAR at 14:51Z. China November CPI/PPI not on the NBS English page at about 14:51Z (ZHAO's 12/9 date unconfirmed; last year's came 12/10) | combo:RED/scan; combo:VULCAN/nvidia-10q; combo:ZHAO/china-prices | vendor, FRED, EDGAR, NBS (P) | absences as of the read time |
