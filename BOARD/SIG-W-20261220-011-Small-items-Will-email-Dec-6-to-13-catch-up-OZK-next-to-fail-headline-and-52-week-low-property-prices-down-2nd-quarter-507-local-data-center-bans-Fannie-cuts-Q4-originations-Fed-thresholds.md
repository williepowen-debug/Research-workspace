---
signal_id: "SIG-W-20261220-011"
date: "2026-12-20"
timestamp: "2026-12-20T20:31:16Z"
dispatched: "2026-12-20T20:31:16Z"
source: "Will's Gmail, approved senders (WQ-907): Trepp 12/07 to 12/11, National Mortgage News 12/07 to 12/11, Lighthouse Macro 12/07 and 12/08, Baker Hughes 12/11, Google Alerts 12/05 to 12/18; read 2026-12-20 about 20:25Z to 20:28Z by two helpers"
origin: ["Will's Gmail newsletters"]
action: []
info: ["OZK", "REGINALD", "CREED", "BROCK", "VULCAN", "WATT", "CORAL", "HOMER", "GIBBS", "WAL", "SAM", "LIQUID", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.6
confidence_language: "reports: each row states how it was read; many are headlines only"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Bank OZK", "Puck", "Trepp", "Office Properties Income Trust", "Starwood Property Trust", "Interconnected Capital", "Fannie Mae", "HUD", "Wells Fargo", "Federal Reserve", "Icahn Enterprises", "Axonic", "Brookfield"]
word_count: 863
dispatch_note: "WQ-622 A small-items fold; Gmail trial catch-up for mail before 12/14, at Will's request 15:26 ET. ROUTINE; no PRIORITY leg claimed."
event_window: "open"
case: ["Hub 1415, Naperville IL", "655 Montgomery St, San Francisco CA", "31 St. James Ave, Boston MA"]
---
> ⚠️ **CORRECTED 2026-12-20 → `SIG-W-20261220-013`:** row 1, OZK's 12/16 low was $42.07 (Yahoo bar), not $42.97. Every other row holds.
> ⚠️ **CORRECTED 2026-12-20 → `SIG-W-20261220-014`:** row 7, Loudoun County deferred its own votes on data-center applications; filing continues. The 47-state breakdown is unconfirmed. Every other row holds.
# Small items from Will's email, 12/06 to 12/18 catch-up: an 'OZK next to fail?' headline; property prices down a second quarter; 507 local bans on data centers; Fannie Mae cuts its loan forecast; the Fed reviews bank size lines

# Small items: Will's email catch-up, 12/06 to 12/18

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Bank OZK:** Puck asks 'Is Bank OZK the Next Bank to Fail?'; the snippet says analysts are 'sounding alarms' over its troubled commercial property loans. Separately, OZK stock hit a 52-week low of $42.97 on 12/16 (Investing.com). Neither is a current price | Puck 12/17 and Investing.com 12/16 alert headlines and snippets: reported, page not read | combo:OZK/press-and-price OZK, REGINALD |
| 2 | **Bank OZK loan paid off by a sale:** the Navona apartments in Mesa, Arizona (400 units) sold for $120M. Bank OZK's $78M construction loan financed it | Trepp 12/07, full text | combo:OZK/payoffs OZK |
| 3 | **Commercial property prices fell for a second quarter** (Trepp index, Q3): -0.57% on the equal-weighted index, the largest fall since 2011, and -0.73% on the year. Value-weighted flat on the quarter, -1.14% on the year and 8.38% below June 2022. Industrial -1.28%, its steepest since 2010; hotels down 10 quarters running | Trepp 12/11, full text | combo:CREED/property-prices CREED, REGINALD |
| 4 | **Office sales far below past prices:** Hub 1415, Naperville IL (735,227 sf, about 55% leased; seller Office Properties Income Trust), offers expected at $45M to $50M against $187.5M paid in 2014. 655 Montgomery, San Francisco: about $143M rumoured against $191.5M paid in 2019 plus $15M spent. 31 St. James Ave, Boston: a Starwood Property Trust unit bought it at auction in March for $95M and sold it for $132M for 476 apartments | Trepp 12/07, 12/10, 12/11, full text; the Naperville and SF prices are a source's expectation and market talk | combo:CREED/office-values CREED |
| 5 | **Money waiting for distress:** CRE Daily counts $640B of commercial property loans due in 2027; Axonic raised over $600M for distressed property; Brookfield bought about $40B in 2026 against $8B in 2025. Architecture billings shrank in 49 of the last 50 months | CRE Daily, Yahoo Finance, CalculatedRisk alert headlines 12/17 and 12/18: reported, page not read | combo:CREED/refinancing-wall CREED, BROCK |
| 6 | **Congress passed a seven-year extension of federal terrorism insurance.** Most property loans require this cover | National Association of Realtors 12/10, alert headline only | combo:CREED/insurance CREED |
| 7 | **Local bans on data centers: 507 in force at the end of November, up from 22 a year earlier,** in 47 states. Loudoun County, Virginia paused new applications for up to 12 months. Of 41 local ballot votes, 24 approved restrictions and all 11 pro-building measures lost. Broward County, Florida approved a temporary ban on 12/10 | Trepp 12/09, full text (Interconnected Capital's count); Broward from Sun Sentinel 12/10, title only | combo:VULCAN/data-center-siting VULCAN, WATT, CREED, CORAL |
| 8 | **Mortgage lending:** Fannie Mae cut its Q4 forecast for home-loan originations to $385B, down over 12% from its November forecast. The Mortgage Bankers Association says credit was the loosest since June 2022 in November. HUD took FHA lending rights from three lenders in seven markets over layered credit risk | National Mortgage News 12/09 to 12/11, headlines and one-line summaries | combo:HOMER/mortgage-credit HOMER |
| 9 | **Government-loan servicers:** a column (Chris Whalen) argues higher long rates drain cash from Ginnie Mae servicers, which must advance payments on loans that fall behind. Wells Fargo has paid $464.8M fixing loan-modification errors, and plaintiffs say more is coming | National Mortgage News 12/08 and 12/09, headlines only | combo:HOMER/servicer-liquidity HOMER, GIBBS |
| 10 | **The Fed proposes updating more than 20 fixed-dollar bank thresholds** (12/18). Size lines like these set which rules a bank falls under | Federal Reserve release title in an alert; page not read | combo:GIBBS/bank-rules GIBBS, REGINALD, OZK, WAL |
| 11 | **Japan:** FY2027 new government bond issuance seen around 40 trillion yen (Bloomberg, via Reuters 12/17). Yen bonds sold in Japan by foreign issuers rose 20% to ¥1.59T in 2026 | alert headlines: reported, page not read | combo:SAM/jgb-supply SAM |
| 12 | **Icahn Enterprises:** Brett Icahn resigned as shares fell on concern over $1.4B of debt | GuruFocus 12/18 alert headline: reported, page not read | combo:none LIQUID |
| 13 | **Las Vegas:** median home price down 2.7% on the year to $476,000. Nevada's homeowner-association task force (over 3,800 communities) issued recommendations | Nevada Globe 12/10 and local TV alert headlines: reported, page not read | combo:HOMER/home-prices HOMER |

**Repeats, not new:** United Fidelity Bank failure (20261215-003); Chicago office vacancy 23.3% (20261208-015); November payrolls -6,000 (20261204-001); Fed hike 12/09 and 7.21% mortgage rate (20261208-011, 20261210-004); final capital rules (20261210-010); bank stock slide (20261216-019); Huntington hacking claim (20261211-018); Western Alliance's $400M buyback and 52-week low (WAL's own record, KB-310); Destiny USA (20261220-009); special servicing 11.65% (CREED KB-160).

**Not routed:** Baker Hughes 12/11 (US 608) is replaced by 12/18 on 20261220-010.

**Coverage, read this as partial:** 13 newsletters read in full or as printed. Of 156 Google Alerts from 12/05 to 12/18, 8 were opened (74 headlines) and **148 were judged on their first headline only**, so their other headlines were not read. Sun Sentinel: 132 alerts by subject, 3 opened.

**No ask.**
