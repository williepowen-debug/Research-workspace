---
signal_id: "SIG-W-20261221-004"
date: "2026-12-21"
timestamp: "2026-12-21T14:31:41Z"
dispatched: "2026-12-21T14:31:41Z"
source: "Research-Intake collection 2026-12-21T11:58Z (data/2026-12-21/news.json, 145 titles read); Gmail listed senders after 2026-12-20T22:50Z (Trepp, NMN read by a helper; Google Alerts headlines); flood_alerts.py 14:2xZ; vendor TTF quote; BOARD greps by proper noun"
origin: ["Research-Intake", "Gmail"]
action: []
info: ["OSPREY", "BRENT", "FALCON", "VULCAN", "ZHAO", "SAM", "HANS", "BROCK", "CYPHER", "YURI", "MARCO", "AEOLUS", "LABOR", "CREED", "HOMER", "CORAL", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.5
confidence_language: "mostly headlines only; Trepp and NMN read in the email"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Russia", "OPEC", "Iran", "Entity List", "Nvidia", "HIBOR", "PBOC", "Nomura", "Micron", "TTF", "Bumble", "Infoblox", "Abramovich", "Trepp", "Select Portfolio Servicing", "St. Johns River"]
word_count: 959
dispatch_note: "WQ-622 A small-items fold. Batch manifests BM for the news lane and the mail close on this card."
event_window: "open"
---
# Small items, Dec 21 morning (titles unless marked): Russia cuts oil output to a 23-year low on refinery attacks (Bloomberg); OPEC output at a 2026 record low; Iran resumes diesel exports; US adds three Nvidia-backed Japanese AI firms to the Entity List; US tightens TSV and hybrid-bonding controls; China threatens measures; 1-month HIBOR 4.01%; China's loan prime rates unchanged; Nomura on dollar-yen 164; Trepp and mail notes; Florida flood re-reads

# Small items, Mon Dec 21 morning

From the Research-Intake collection of 2026-12-21T11:58Z (145 titles, all read, step 7e(h)) and Will's listed-sender mail since 12/20 22:50Z (step 7k). **Title only, page not read, unless marked.** Logging is not scoring (WQ-622 A); each line names its owner theme.

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Russia cuts oil output to a 23-year low as refinery attacks bite** (Bloomberg title 12/21; Crypto Briefing relay). Earlier: Reuters 12/11 'refinery throughput at post-Soviet lows' (20261211-010). No figure read | title only | combo:OSPREY/russia-refining OSPREY, BRENT |
| 2 | **Iran war leaves OPEC weaker as output falls to a record low in 2026** (Marine Link title 12/21). No figure read | title only | combo:BRENT/opec-supply BRENT |
| 3 | **Iran resumes diesel exports for the first time since September** (bdglobaltimes title 12/20; one small outlet) | title only; unverified | combo:BRENT/product-exports BRENT, FALCON |
| 4 | **US adds three Nvidia-backed Japanese AI firms to the Entity List for chip smuggling** (title 12/20; amid scrutiny of Nvidia and Commerce Secretary Lutnick). Firms not named in the title; Federal Register not checked | title only | combo:VULCAN/export-controls VULCAN, ZHAO, SAM |
| 5 | **US stricter controls on TSV and hybrid-bonding tools aimed at China's in-house DRAM** (title 12/21) and **China threatens 'measures' against US laws to restrict AI chip exports** (FT title 12/21) | titles only | combo:VULCAN/export-controls; combo:ZHAO/china VULCAN, ZHAO |
| 6 | **1-month HIBOR rises to 4.01%, a near 20-month high, as year-end looms** (AAstocks and The Standard titles 12/21) | title only; HKMA fixing not read | combo:ZHAO/hk-peg ZHAO |
| 7 | **China's loan prime rates unchanged for a 19th month in December** (FXStreet, Anadolu titles 12/21); PBOC fix 6.7083, stronger than the 6.7104 estimate (titles) | titles only; release elapsed in the 7i window | combo:ZHAO/china ZHAO |
| 8 | **Nomura: can't rule out dollar-yen above 164 by year-end** (CNBC title 12/21). Dollar-yen 161.78 at the 12/18 evening read (STATUS) | title only | combo:SAM/usdjpy-160-intervention SAM |
| 9 | **Micron sells out 2027 HBM supply, sees DRAM shortage through 2028** (THE ELEC title 12/20); Omdia raises 2027 DRAM price growth forecast to 40.9% (title). Micron's New York HBM packaging plant is a repeat (20261216-007) | titles only | combo:VULCAN/memory-cycle VULCAN |
| 10 | **TTF slumps as weather models turn milder for Christmas** (Newsquawk title 12/21); TTF January 66.40 on a vendor quote 105 minutes stale at 14:2xZ, down 7.4%; HANS-T-07 L2 is an upward line (over 66), so a fall is no state change | title; vendor quote, not a settle | combo:HANS/eu-gas HANS |
| 11 | **Bumble: $300M private credit financing for its take-private** (Private Equity Wire, TradingView titles 12/21) | titles only | combo:BROCK/sponsor-lbo BROCK |
| 12 | **Infoblox data breach: employee SSNs and bank data copied** (openclassactions title 12/21). Victim: Infoblox (network services vendor) · actor: not named · claim date 12/21 · source: openclassactions.com · figure: none | title only | combo:CYPHER/claims CYPHER |
| 13 | **Abramovich helped the Kremlin build a sanctions-busting network, insiders say** (FT title 12/21) | title only | combo:YURI/sanctions YURI |
| 14 | **'Dunesday' weekend sets a US box office record at $465M** (title 12/20); PROME's Disney weekend routine owns the actuals | title only | combo:PROME/disney PROME, MARCO |
| 15 | **US braces for a storm that could disrupt Christmas travel**; Ecuador El Nino floods, toll 19 (Al Jazeera and others, 12/20 to 12/21; 47 dead was on 20261208-022 for an earlier period) | titles only | combo:AEOLUS/enso AEOLUS |
| 16 | **Layoff data: job cuts down 41% so far this year** (WSJ title 12/20) | title only | combo:LABOR/layoffs LABOR |
| 17 | **Trepp CRE Rundown, Dec 21 (email read whole [P]):** Cushman and Wakefield project 190,000 apartment deliveries next year, the fewest since 2013 (186,200); 249,849 completed this year through September; rents +2.3% y/y in Q3; RealPage November: 15.3% of stabilized units offered concessions, average 11.2% of annualized rent, the largest since 2010. Podcast teasers: a 51-story Minneapolis office tower sold for $1 million; an Aon Center $395 million discounted payoff option; Destiny USA's loan sale 'wiped out an entire CMBS deal, including its originally AAA-rated bonds' (Destiny on 20261214-006 and 20261220-009). Bank of America $190M construction loan for The George, 350 units, West Palm Beach | email read [P]; teasers unverified | combo:CREED/cre-distress CREED, HOMER, CORAL |
| 18 | **National Mortgage News, Dec 21 (HTML read [P]):** Select Portfolio Servicing sued over a loan-modification rate increase; a revised VA bill drops a fee increase on VA refinances | blurbs only | combo:HOMER/servicers HOMER |
| 19 | **Florida flood re-reads (step 7j, 14:2xZ):** routine updates of existing warnings (Santa Fe, St. Marys, Alachua and Columbia); no record, emergency or apartment flag; no new Florida warning; Sanford 8.34 of 9.5 ft, Astor 4.14 of 4.5, Cocoa 16.65 of 17.2, all under | NWS via tool | combo:CORAL/florida CORAL, AEOLUS |

**Repeats, no new card:** United Fidelity Bank's failure (20261215-003); Crimean Bridge rail halt and DEUTZ/ConnectWise (20261220-021); Carnival Cruise Line president Christine Duffy retiring (20261219-004; TradeWinds now calls it an executive shake-up, names not read); Los Bronces suspension (20261220-005); Sharon AI's $400M Brookfield facility (20261219-008); OpenAI's lender terms (20261220-021); PJM state complaints (20261219-004); Lennar's results (20261216-021); UKMTO Al Faw (20261220-018); Houthi claims on Saudi ports (20261220-022; Jazan now confirmed, 20261221-002). **Date trap:** EnergyNow 12/19 'Kharg Island, Struck by US' is a background piece; the anchor records no US strike on Iran 12/14 to 12/20 and the Kharg strikes of 3/13 and 4/7 (guards ADD#22); not carried as new.

**No ask.** Owners read their lines on the BOARD.
