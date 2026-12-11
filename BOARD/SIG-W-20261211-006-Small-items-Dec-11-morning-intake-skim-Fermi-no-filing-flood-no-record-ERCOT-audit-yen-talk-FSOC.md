---
signal_id: "SIG-W-20261211-006"
date: "2026-12-11"
timestamp: "2026-12-11T16:17:25Z"
dispatched: "2026-12-11T16:17:25Z"
source: "Research-Intake data/2026-12-11/news.json (collection 2026-12-11T07:39:16Z), titles only unless marked; SEC EDGAR browse feed CIK 2071778 read 2026-12-11T16:13Z [P]; NWS alerts API and gauges read 2026-12-11T16:1xZ [P]"
origin: ["Research-Intake 12/11 batch", "PROME task 11:05 ET 12/11 (Fermi watch)", "flood_alerts.py boot run"]
action: []
info: ["VULCAN", "CORAL", "AEOLUS", "CRUISE", "OSPREY", "BOND", "BROCK", "SHADE", "BRENT", "SAM", "LABOR", "CYPHER", "ZHAO", "WATT", "FALCON", "FERT", "HANS", "HOMER", "MIDAS", "LIQUID", "GIBBS"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.7
confidence_language: "reports: titles only except the EDGAR and NWS rows, which were read"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Fermi", "FRMI", "St. Johns River", "Cocoa", "Carnival", "CREA", "Novorossiysk", "Taganrog", "Morgan Stanley", "SK Innovation", "Vitol", "USD/JPY", "Missouri", "Nvidia", "Colette Kress", "ERCOT", "IRGC", "Kataib Hezbollah", "Samsung", "Modexus", "FSOC", "Toll Brothers", "Sibanye-Stillwater"]
word_count: 966
dispatch_note: "ROUTINE small items (WQ-622 A); batch manifest BM-20261211-02 (181 titles). No PRIORITY leg claimed."
event_window: "open"
---
# Small items Fri 12/11 morning: Fermi no 12/11 filing at EDGAR; St. Johns no new record, lines not reached; ERCOT audit pushes back 18 data-center projects (title only); yen intervention talk; FSOC 12/10 report; Missouri UI claims resume

# Small items Fri 12/11 morning: Research-Intake 07:39Z batch skim, Fermi EDGAR check, flood re-read

Logged for combination (WQ-622 A); logging is not scoring. Rows marked title only were not opened; a story whose title hides its relevance can still slip. Repeats checked against the BOARD by subject; absence is 'not found by my search'.

| # | Item | Source (date) | Owner | Note |
|---|---|---|---|---|
| 1 | Fermi (FRMI): no filing on 12/11 at EDGAR (read 2026-12-11T16:13Z, CIK 2071778); latest: Form 3 and Form 4 filed 12/10 (not opened; likely the new COO's, not established); 8-K 12/07 Items 5.02/9.01 already carded (20261207-014) | EDGAR browse feed [P] | VULCAN | combo:VULCAN/fermi; watch continues (Will's ask) |
| 2 | St. Johns River warnings reissued 10:44 to 10:52 ET 12/11: no new record (the record wording restates the 12/01 Sanford 9.24 ft and 12/02 DeLand 6.51 ft crests). Cocoa 17.1 ft at 10:15 ET, slow decline; registered lines not reached: Cocoa 17.06 ft (15:15Z) vs 17.2, forecast max 17.1; Sanford 8.63 vs 9.5; Astor 4.08 vs 4.5 | NWS alerts API and gauges via flood_alerts.py [P] | CORAL | combo:CORAL/flood; repeat of 20261211-004 |
| 3 | Carnival to pay $10.1M (DOJ, MARPOL/Clean Water Act settlement over scrubber discharge), 12/10 | Maritime Executive, TradingView titles 12/10, title only | CRUISE | combo:CRUISE/legal |
| 4 | CREA November 2026 monthly: Russian fossil fuel exports at a new wartime low despite EU LNG demand surge (12/11); Ukraine strikes Novorossiysk naval base and grain terminals (12/10); Ukrainian strike on Taganrog kills 14 (12/10) | CREA, Kyiv Independent, DD News, BBC titles, title only | OSPREY | combo:OSPREY/ru-energy; Novorossiysk cards 20261206-003, 20261208-009 were earlier strikes |
| 5 | Long-dated US Treasury yields at a two-week low (WSJ 12/11); 10-year 4.88 vendor at 16:10Z | WSJ title, title only; FORGE ^TNX | BOND | combo:BOND/long-end |
| 6 | Morgan Stanley private credit fund: redemption requests fell about 20%, two in three are carried-over requests (Reuters 12/10); private credit pitches 401(k) access after a bruising year (Bloomberg 12/10); Bloomberg 12/10 'Talking Dishwashers Hold the Key to AI Loan Risks' | Reuters, investingLive, Bloomberg titles, title only | BROCK | combo:BROCK/redemptions |
| 7 | Life insurers expand AI-infrastructure investments as credit risks evolve (Beinsure 12/10) | title only | SHADE | combo:SHADE/ai-credit |
| 8 | SK Innovation weighs a $1.5B stake sale in its South Korean refinery to Vitol (12/11) | Investing.com, TradingView titles, title only | BRENT | combo:BRENT/refining |
| 9 | Yen intervention talk at USD/JPY about 161: Goldman (Trivedi) sees growing risk of a repeat intervention (Bloomberg 12/10); intervention seen as less effective amid dollar strength (Bloomberg 12/11); State Street: Japan staked credibility on the mid-160s line; Japan says the US agrees a weak yen is undesirable (12/11). USD/JPY 161.25 vendor 16:10Z | titles only; FORGE JPY=X | SAM | combo:SAM/usdjpy-160-intervention |
| 10 | Missouri begins processing unemployment claims again after the cyberattack (KMOV 12/11) | title only | LABOR | combo:LABOR/ui-systems; update to 20261210-015 |
| 11 | China: biggest credit selloff in years sparks contagion fears (Bloomberg 12/9, not found on BOARD by my search); China bond rally set to extend after the key meeting, analysts say (Bloomberg 12/11) | titles only | ZHAO | combo:ZHAO/china-credit |
| 12 | Nvidia paid Colette Kress $20.25M for eleven days as interim CEO (MarketForces Africa 12/10); lawmaker calls Huang's affair a 'counter-intelligence catastrophe' (FT 12/11); Huang says Nvidia will overhaul its chip sales model amid smuggling concerns (FT 12/11) | titles only | VULCAN | combo:VULCAN/nvidia-governance; HENRY watch hit |
| 13 | ERCOT: audit ordered by Abbott disqualifies or postpones 18 data-center projects, about 11 GW (investingLive, Bloomberg 12/10 to 12/11); ERCOT report says Texas demand could double or triple by 2032 (Reuters, CBS 12/11) | titles only | WATT | combo:WATT/large-load |
| 14 | IRGC (Tasnim 12/11) claims it captured another US unmanned underwater vehicle: claim only; Kataib Hezbollah combat forces moved out of Jurf al-Nasr (The New Region 12/10) | titles only | FALCON | combo:FALCON/iraq-pmf; UUV claim follows 20261201-041 |
| 15 | Florida: more than 177,000 policyholders see insurance rate decreases of up to 11.6% (Gulf Coast News 12/7; insurer not in the title) | title only | CORAL | combo:CORAL/insurance |
| 16 | Samsung to buy Modexus for $14.5B to expand its AI cooling footprint (TrendForce 12/9) | title only | VULCAN | combo:VULCAN/ai-supply-chain |
| 17 | US urea prices spiked with the Iran war; investigations and lawsuits (Mining.com 12/9) | title only | FERT | combo:FERT/nitrogen |
| 18 | FSOC 12/10 meeting: 2026 annual report approved, final nonbank designation guidance issued; Comptroller Gould statement; CoinDesk: council sees government itself as a top threat and boosts AI | OCC (.gov), Traders Union, CoinDesk titles, title only | CYPHER | combo:CYPHER/ai-fraud; CYPHER's 12/11 wake row is the FSOC readout |
| 19 | Australia: Albanese reassures Australians after high-profile cyber attacks (12/11) | title only | CYPHER | combo:CYPHER/claims |
| 20 | UK economy saw no growth in October (12/11) | title only | HANS | combo:HANS/uk-growth |
| 21 | El Nino: meteorologists split on whether it is the strongest on record (Washington Times 12/10) | title only | AEOLUS | combo:AEOLUS/enso |
| 22 | Toll Brothers positioning to buy land from distressed builders (ResiClub 12/10) | title only | HOMER | combo:HOMER/builders |
| 23 | Sibanye-Stillwater shares plunge in Thursday rout (12/11); Century tenements disposal (12/9) | titles only | MIDAS | combo:MIDAS/pgm |

**Senate stopgap:** cloture vote scheduled about 11:45 ET on the House-passed bill (through 3/19 per NPR; one outlet says 3/13); not landed at this card. WALTER cards the outcome separately (HAWK, OSPREY).
