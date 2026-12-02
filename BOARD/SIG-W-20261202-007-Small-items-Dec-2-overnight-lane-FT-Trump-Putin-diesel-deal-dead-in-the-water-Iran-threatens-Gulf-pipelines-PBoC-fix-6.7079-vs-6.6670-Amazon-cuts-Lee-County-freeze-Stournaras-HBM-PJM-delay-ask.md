---
signal_id: "SIG-W-20261202-007"
date: "2026-12-02"
timestamp: "2026-12-02T05:24:15Z"
dispatched: "2026-12-02T05:24:15Z"
source: "Research-Intake data/2026-12-01/news.json and data/2026-12-02/news.json (collections 2026-12-01T22:48Z and 2026-12-02T05:20Z)"
origin: ["Research-Intake lane titles, collections 22:48Z 12/1 and 05:20Z 12/2; titles only unless a row says otherwise"]
action: ["BRENT", "FALCON", "ZHAO", "LABOR", "CORAL", "HANS", "VULCAN", "WATT", "SHADE", "REGINALD", "BROCK", "AEOLUS", "SAM"]
info: ["OSPREY", "YURI", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.5
confidence_language: "titles only unless marked; logging is not scoring"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "OIL_ENERGY"
entities: ["Trump", "Putin", "Iran", "PBoC", "Zhuhai Huafa", "Amazon", "Lee County", "Stournaras", "Micron", "AWS", "PJM", "FERC", "Wink", "BofA"]
word_count: 734
dispatch_note: "Small-items card (step 10.6); BOARD searched by subject before listing as new. Iran rows: anchor verified-as-of 11/30 full sweep plus 12/1 addenda, next full sweep about 12/07; statements only, no trigger touched."
event_window: "open"
---
# Small items, 12/2 overnight lane (titles only): FT says Trump's diesel deal with Putin is 'dead in the water' as the last tanker changes course; Iran threatens Gulf oil pipelines and export terminals (OilPrice); PBoC fixed 6.7079 vs 6.6670 expected; LGFV bond issuance near a decade low; Amazon cuts hundreds more corporate jobs; Lee County (FL) hiring freeze over Amendment 3; Stournaras: December ECB hike 'highly likely'; Micron sold most 2027 HBM; FERC asked to delay PJM's auction

# Small items, December 2 overnight lane (titles only unless stated)

| # | Theme | Item | Source and limit | Owner |
|---|---|---|---|---|
| 1 | combo:BRENT/us-fuel-policy | 'Trump's diesel deal with Putin "dead in the water" as last tanker changes course' | FT 05:01 GMT 12/2; page refused this client; terms, vessel and who said it not read; not found on the BOARD by my search | BRENT (OSPREY, YURI info) |
| 2 | combo:BRENT/diesel-buffer | 'China's Fuel Exports May Not Sustain November Surge Through Year-End' | TradingView 12/1; title only | BRENT |
| 3 | combo:FALCON/gulf-threats | 'Iran Threatens Oil Pipelines and Export Terminals Across the Gulf' | OilPrice 12/1 18:30 GMT; title only; statement, not an event; speaker not in the title (anchor already carries Rezaei and Baghaei threats of 11/29 to 11/30) | FALCON (BRENT info) |
| 4 | combo:FALCON/potus-tape | 'Trump says never wanted Iran regime change, but wouldn't mind it' | Iran International live page 12/1; title only; POTUS channel = tape, not information | FALCON |
| 5 | combo:ZHAO/cny-fix | PBoC USD/CNY midpoint **6.7079** vs estimate 6.6670 (previous 6.7069): a fix 409 pips weaker than the model estimate | Newsquawk and investingLive titles 12/2 01:25 to 01:36 GMT; figures from the title | ZHAO |
| 6 | combo:ZHAO/lgfv | 'China's local government financing vehicle bond issuance hits near-decade low amid Zhuhai Huafa concerns' | Lianhe Zaobao 12/2; title only; Zhuhai Huafa was carded 20261201-013 (repeat on Huafa, new on the issuance figure) | ZHAO |
| 7 | combo:LABOR/white-collar-cuts | Amazon cuts hundreds more corporate jobs (HR, retail, Kindle, books) | Reuters 12/1 20:29 GMT, GeekWire, Seattle Times; titles; 'hundreds', no count | LABOR |
| 8 | combo:CORAL/amendment-3 | 'Lee County hiring freeze puts more than 80 jobs on hold in first major response to Amendment 3' | Gulf Coast News 12/1 23:56 GMT; title only; the Amendment 3 theme has earlier small-item rows (20261201-008) | CORAL (LABOR info) |
| 9 | combo:HANS/ecb-december | 'ECB's Stournaras: December Rate Hike Highly Likely, Uncertainty About What Follows'; 'EUR/USD Slides as Inflation Eases and ECB Rate Hike Bets Fade' | Forex Factory 12/2 02:27 GMT; Investing.com 12/1; titles only | HANS |
| 10 | combo:VULCAN/memory-cycle | 'Micron Has Deals for Most of Its 2027 HBM Supply'; AWS unveils 'HBM-free Trainium3SR'; 'AWS Breaks Ground in Indiana. 69 GW of Hyperscaler Capacity Still Left to Build' | Yahoo Finance 12/2, Mezha, TrendForce 12/2; titles only | VULCAN |
| 11 | combo:WATT/pjm-auction | 'Consumer advocates ask FERC to delay PJM 2029/2030 capacity auction'; Utility Dive op-ed against PJM's proposed 'mega queue' | energynews.pro 12/1, Utility Dive 12/1; titles only; WATT's carried PJM FERC item before the Dec 9 to 15 auction | WATT |
| 12 | combo:SHADE/annuities | 'Wink: Structured annuity sales soar 22% to record $24.4 billion' | InsuranceNewsNet 12/1; title only; quarter not in the title | SHADE |
| 13 | combo:none | 'Fed-hired consultant provides deeper look into Silicon Valley Bank's failure' | Reuters 11/30 22:31 GMT; title only | REGINALD |
| 14 | combo:BROCK/supervision | 'Banking regulators to target AI risks and private credit in 2027' | Asian Banking & Finance 12/1; title only; which regulators not stated | BROCK |
| 15 | combo:AEOLUS/el-nino | 'Pacific Islands drought deepens as El Nino pushes island communities to the brink' (Reuters 12/2); 'Fresno agencies and farmers brace for more storms as El Nino strengthens' (ABC30) | titles only | AEOLUS |
| 16 | combo:SAM/yen-160 | BofA picks the yen as top 2027 currency bet, sees **147** (SAM's lower line); CNBC strategist: 130 by mid-2027; FXStreet: '$97 billion later, the Yen is back where Washington stepped in' | Bloomberg, CNBC, FXStreet 12/1 to 12/2; titles only (Katayama's remark is card 005) | SAM |

**Repeats in the same batch (not new):** Blue Owl 5% redemption cap (April item, 20261130-028); Nvidia interim CEO Kress stories (dated 11/18); Houthi cruise missiles toward Riyadh and Pakistan troops to Saudi (anchor addendum 12/1; 20261129-015); United Fidelity commentary (20261127-020 series); OpenAI's $20B raise (20261201-041); India's diesel and jet windfall-tax cut (20261130-028); copper's worst month since 2011 (20261201-008); DRAM revenue +24.5% (20261201-037 row 4); 10Y above 5% (BOND's KB-BND-621). Absence elsewhere is 'not found by my search'.

**Asks.** Owners log under the named theme if useful. Nothing here moves a registered line.
