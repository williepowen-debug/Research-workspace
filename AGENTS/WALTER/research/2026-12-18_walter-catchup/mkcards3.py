import json
C=[]
C.append(dict(id="SIG-W-20261218-005",slug="US-data-Dec-18-Michigan-final-sentiment-56.4-year-ahead-inflation-3.5pct-Q3-current-account-deficit-361.4B-4.4pct-of-GDP-from-3.2pct-Florida-unemployment-4.1pct-sixth-straight-fall",
title="US data Fri 12/18: Michigan sentiment 56.4 final (51.5 in November); the third-quarter current account deficit jumped 39% to $361.4 billion, 4.4% of GDP; Florida unemployment fell to 4.1%",
body="""# US data, Fri 12/18

| Release | Reading | Before |
|---|---|---|
| **Michigan sentiment, December final** | **56.4** (current 52.9, expectations 58.7) | 55.7 preliminary; 51.5 November |
| Inflation expected in a year / long run | **3.5% / 3.2%** | 3.7% / 3.3% |
| **Current account deficit, Q3** | **$361.4B, 4.4% of GDP** | $260.0B (revised from 246.0), 3.2% |
| Net foreign financing, Q3 | $491.9B: foreigners added $668.2B of US assets, US residents $139.7B abroad | $358.2B (revised) |
| Net investment position, end of Q3 | -$23.18 trillion | -$22.43 trillion |
| **Florida unemployment, November** | **4.1%**, 456,000 people; +5,200 jobs on the month | 4.3% October; sixth straight fall |

**So what**
- **Consumer mood is better, not good.** Only 8% expect good business times in the coming year, as in November (secondary page). CARL's inflation-expectations line (under 3.0%) is not met.
- **The external gap is the news.** The US needed about $100 billion more foreign money in the quarter, mostly because goods imports rose. Over the same quarter foreigners did supply it. The release does not say who bought what, so it says nothing about Treasuries by itself.
- The net position worsened because of new borrowing (about -$529B net), not prices, which helped by about $173B (my arithmetic from the release).
- **Florida:** the fall says nothing yet about why. Check the size of the labor force before reading it as strength: nationally most of the recent fall came from people leaving the workforce.

**For LABOR:** your Florida line (over 5.0%) is not near. **For CORAL:** ML-CORAL-183 is the October row; November is now 4.1%. **For BOND and SAM:** the financing split by buyer comes in other releases.""",
source="University of Michigan Surveys of Consumers page (read 12/18) and stockanalysis.com 12/18 10:03 ET; BEA Q3 2026 release, read whole 12/18; FRED FLUR and WWSB mysuncoast.com 12/18 14:51 ET",
origin=["WALTER calendar"],action=[],info=["CARL","LABOR","CORAL","BOND","SAM","HENRY","LIQUID","MARCO","NEXUS","RED","PROME"],
precedence="ROUTINE",signal_type="data-release",confidence=0.95,confidence_language="confirmed: Michigan and BEA read at the issuer, Florida rate at FRED",
cluster="CONSUMER_STAGFLATION",domain="MACRO",entities=["University of Michigan","BEA","current account","Florida","FLUR"],
dispatch_note="ROUTINE: no registered line met. Three releases of one day in one card.",
route_origin="calendar 7i",route_summary="UMich final 56.4, 1y 3.5; Q3 current account -361.4B 4.4% GDP; FL unemployment 4.1%"))
C.append(dict(id="SIG-W-20261218-006",slug="Sharon-AI-borrows-up-to-400M-from-Brookfield-at-12.67pct-fixed-vs-9.95pct-on-its-October-GPU-loan-parent-guarantee-50pct-net-loan-to-value-cap-36-months-VULCAN-BROCK",
title="A small GPU cloud firm, Sharon AI, is paying Brookfield a fixed 12.67% for up to $400 million; its October chip loan cost 9.95%. The parent has to guarantee the new one",
body="""# GPU-backed loan: the price went up

| Term | New loan, signed 12/17 | October loan |
|---|---|---|
| Lender | Brookfield Infrastructure funds | Goldman Sachs and private credit funds |
| Size | up to **$400M** (A $150M, B $250M) | $356M |
| **Rate** | **12.67% fixed**, monthly | **9.95% fixed**, before fees |
| Fee on undrawn money | 2.46% a year | not read |
| Life | 36 months from first draw; principal repaid monthly from 1/31/2027 | not compared |
| **Guarantee** | **SharonAI Holdings guarantees it** until the later of 24 months or lenders having received 1.0x their money | not compared |
| **Loan-to-value cap** | net **50%**, tested quarterly on an **agreed GPU depreciation schedule** | not compared |
| Early exit | a minimum return is owed on any full repayment; change of control makes it all due | not compared |

**So what:** chip-backed money is still there, but this borrower is paying about **2.7 points more than eleven weeks ago**, with the parent on the hook. That fits the week's other prices: TeraWulf bonds talked near 11% and Applied Digital at about 9.6% (both reported).

**Why it may not be a market price:** it is one borrower, a different lender, an Australian unit, and the two loans may differ in loan-to-value, seniority, customer contracts and chip type. The filing does not give the customer or the GPU model.

**For VULCAN and BROCK:** a dated GPU-loan price with the depreciation clause written in. No ask.

Also today, title only: Korea's state bank is opening to GPU finance and local GPU finance has reached 12 trillion won but 'still relies on large corporations' credit' (Seoul Economic Daily, Aju Press); Hyundai's 20,000-GPU loan, reported at $1.31 billion (Dealroom).""",
source="SharonAI Holdings 8-K filed 2026-12-18, accession 0001493152-26-057289, read at SEC (exhibits not read); October terms from the company's 8-K exhibit 99.1, accession 0001493152-26-045368",
origin=["RESEARCH-INTAKE"],action=[],info=["VULCAN","BROCK","LIQUID","SHADE","RED","PROME"],
precedence="ROUTINE",signal_type="filing",confidence=0.93,confidence_language="confirmed: both loans read at the company's SEC filings; the comparison is mine",
cluster="AI_INFRA_CAPEX",domain="AI_FINANCE",entities=["SharonAI","SHAZ","Brookfield","Goldman Sachs","TeraWulf","Applied Digital","Hyundai"],
dispatch_note="ROUTINE: new deal terms, no registered line or held position named. Step 7e(g2) material item, read at source.",
route_origin="Research-Intake GPU_FINANCE_REVIEW",route_summary="Sharon AI up to $400M Brookfield loan 12.67% fixed vs 9.95% Oct; parent guarantee; 50% net LTV on GPU depreciation schedule"))
C.append(dict(id="SIG-W-20261218-007",slug="Gulf-notes-Dec-18-carrier-Bush-deployment-extended-a-third-time-no-return-date-no-attack-on-a-US-ship-found-LILAC-still-unclaimed-no-Basra-loading-halt-found-Brent-settled-90.01",
title="Gulf notes Fri 12/18: the carrier George H.W. Bush is extended a third time with no return date; I found no attack on a US ship, no claim for the LILAC sinking and no stop in Basra loading; Brent settled at $90.01",
body="""# Gulf notes (Fri 12/18, searched to 20:55Z)

| Item | Status | Source |
|---|---|---|
| **USS George H.W. Bush** | Deployment extended a **third** time; the captain's letter (12/17) gives no return date | Task & Purpose, read |
| 'for another round of attacks against Iran' | **Not supported.** That is the X post's wording; the article states no reason and no planned strike | Will bookmark against the article |
| Attack on a US Navy ship | **None found** for 12/17 or 12/18, after the reported order of 12/14 (20261216-009) | two searches |
| **LILAC** (sunk off Djibouti 12/16) | **Still unclaimed.** A Houthi denial is mentioned in one place (reported, page not read); the Al Jazeera page it is credited to does not contain it | Al Jazeera 12/16, read |
| **Basra** | No loading halt found. A state marketer official said 'loading is proceeding normally' | reported, page not read; dated 12/16 to 12/17 |
| Ship strikes on 12/18 | None found beyond those already carded | searches |
| MT Navig8 Prestige JKB, Singapore flag, 15 Indian crew, 'hit in Hormuz' | Name not on BOARD; date unknown | reported, page not read |
| **Brent February** | Settled **$90.01, +$0.36**; up over 6% on the week. US crude $81.25, down $0.26 | Reuters via AOL, read |
| How much Gulf crude is moving | **Two figures that do not agree:** JPMorgan 110% of the pre-war level, Al Jazeera about 80% | both reported; bases not stated |

**So what:** a carrier that stays means the US keeps its present strength in the region; it is not evidence of a coming strike. Oil rose on the week because of tankers, not because of any confirmed loss of output.

**For FALCON:** the Navig8 name is for your reconciliation of the week's strikes; it may be one you already hold. **For BRENT:** the two flow figures are yours to settle.

'None found' means my searches did not show it. UKMTO and US Central Command pages are closed to us, so a late report could be missing.""",
source="Task & Purpose (Bush, read 12/18); Al Jazeera 12/16 and 12/18 (read); Reuters via aol.com updated 2026-12-18 20:22 UTC; WALTER searches 12/18 20:30Z to 20:55Z",
origin=["x-bookmark","WALTER sweep"],action=[],info=["FALCON","BRENT","HAWK","SAM","NEXUS","RED","PROME"],
precedence="ROUTINE",signal_type="event",confidence=0.8,confidence_language="reports: each row states how it was read",
cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",entities=["USS George H.W. Bush","LILAC","Navig8 Prestige JKB","Basra","Brent","BZG27"],
dispatch_note="ROUTINE: no fire, no registered line. Guard file read whole 12/18; projectile items not merged; last full Iran sweep 12/14, next about 12/21.",
route_origin="Will bookmark and sweep",route_summary="Bush carrier third extension, no date; no US ship attack, LILAC claim or Basra halt found; Brent settle 90.01",
extra_fm={"anchor_unverified_as_of":"2026-12-14","narrative_channel":"centcom"}))
C.append(dict(id="SIG-W-20261218-008",slug="Florida-rivers-Dec-18-new-flood-warning-Cypress-Creek-Worthington-Gardens-Pasco-crest-8.2-vs-8.0-ft-St-Johns-steady-Sanford-8.55-Astor-4.25-no-registered-line-reached-CORAL",
title="Florida rivers Fri 12/18: one new minor flood warning, Cypress Creek in Pasco County; the St. Johns is steady to slowly falling but still in major flood; no registered line reached",
body="""# Florida rivers (weather service alerts and gauges, Fri 12/18)

| River | Now | Forecast | Line or flood stage |
|---|---|---|---|
| **Cypress Creek at SR 54, Worthington Gardens (Pasco), NEW** | 8.0 ft | 8.2 Sat morning, under flood stage Sun evening | 8.0; water reaches a recreation area |
| St. Johns at Sanford | 8.55 | 8.6, then steady | apartments line **9.5**, not reached |
| St. Johns at Astor | 4.25 | 4.3 | homes line **4.5**, not reached |
| St. Johns near Cocoa | 16.78 | 16.8, slow fall | homes line **17.2**, not reached |
| St. Johns near DeLand | 6.3 | steady, then slow fall | major flood; 'approaches the flood of record' is the alert's words |
| Steinhatchee near US 19 | 22.0 | none published | 19.5; water under some houses |
| Peace at Arcadia | 12.0 | 12.1 tonight, falling | 11.0 |
| Horse Creek, Little Manatee, Little Withlacoochee | falling | | minor |
| Santa Fe at High Springs / Fort White | rising | warning starts Sat afternoon / tonight | minor |

**So what:** the flooding is long, not growing. Most of the St. Johns stays in major flood into the middle of next week, but nothing on the board is forecast to reach the levels where apartments or homes take water.

**For CORAL:** no ask. The two Santa Fe warnings were already issued; only their start times moved. The bookmarked Sanford video shows a flooded waterfront car park, which matches the gauge. No new federal disaster declaration dated 12/18 was found.""",
source="api.weather.gov active Florida alerts, read 2026-12-18T20:53Z; gauges and forecasts from WALTER flood_alerts.py, observations 19:15Z to 19:30Z",
origin=["WALTER flood check"],action=[],info=["CORAL","AEOLUS","HOMER","PROME"],
precedence="ROUTINE",signal_type="event",confidence=0.95,confidence_language="confirmed: read at the National Weather Service",
cluster="CLIMATE_MACRO",domain="CLIMATE",entities=["Cypress Creek","Pasco County","St. Johns River","Sanford","Astor","Steinhatchee"],
dispatch_note="7j rule (c): one new Florida warning. ROUTINE.",
route_origin="flood check 7j",route_summary="FL: new minor warning Cypress Creek Pasco 8.2 vs 8.0; St Johns steady; no line reached"))
R=[
("**KRE put volume, five-day average about 247,000 a day, highest since spring 2023.** The post says '$247 million'; the Goldman chart appears to count **contracts**, not dollars. Check: today's KRE puts were about 111,000 contracts and $45M of premium at 15:55 ET","Will bookmark; chart read; WALTER option pull","combo:KREW/positioning KREW, HENRY"),
("**Software debt wall: about $270B of loans, private credit and junk bonds due by 2030, over $100B by end 2028.** 44% of listed application-software firms did not earn their interest in the first half, up almost 5 points. Some lenders ask private equity owners for lists of companies they will walk away from (unnamed sources). Blackstone says its software loans 'are performing well'","Bloomberg via swissinfo, read","combo:BROCK/software-credit BROCK, LIQUID"),
("**US insurers and AI debt (BIS chart):** holdings sit almost all in the A range; median extra yield over hyperscaler bonds about 140 bp (AAA to AA) and 170 (A), about 250 at BBB. A BIS paper is reported to put the total near $97B at end 2025","Will bookmark; chart read; total reported, page not read","combo:SHADE/ai-debt SHADE, VULCAN"),
("**Claros Mortgage Trust foreclosed on an Arizona apartment property on 12/17** (borrower XCS Phoenix Investment; city and name not given); loan carried at $100.9M after reserves at 9/30","8-K read","combo:HOMER/multifamily HOMER, CREED"),
("The Saguaro, Palm Springs hotel: foreclosure auction tied to $23.7M of debt","titles only, not read","combo:CREED/hotels CREED"),
("'42% of fixed-rate commercial mortgage bonds due in 2027 need $5.4B of new cash' (CRED iQ). I could not find it; CRED iQ's published 42% is for **apartment loans if the Fed hikes twice more**","Will bookmark; source not found","combo:CREED/cre-financing CREED"),
("**Nike quarter to 11/30: sales $11.0B, -11%; profit -31%; inventories -3%.** A hiring freeze and travel cuts are reported","8-K read; freeze titles only","combo:CARL/consumer CARL, LABOR"),
("**Cleveland, Texas hospital:** the chief executive said it needed $460,000 for Friday's payroll and could close Saturday; the operating chief said on 12/18 it is open and will stay open. Over 100 staff. The bookmarked claims of '50,000 jobs gone' and '3 million health job losses' have **no source I could find**","local paper read; X posts unsupported","combo:CARL/hospitals CARL, LABOR"),
("Kindbody is selling or closing its remaining fertility clinics to run benefits only; no bankruptcy stated. The '521 layoffs' is not confirmed","Femtech Insider read","combo:CARL/health-services CARL, LABOR"),
("**Quarterly options expiry:** Citigroup $7.6 trillion, Asym $8.3 trillion (20261217-013 had 7.7). Wells Fargo: over 30% of S&P 500 open interest; dealers about -$23B net gamma for this date. From Monday that hedging is gone, whichever way it pushed","Yahoo read; Asym reported, page not read","combo:HENRY/positioning HENRY, VIOLET"),
("Treasury bought back $12.5B of notes due 1/2027 to 12/2028 on 12/16, the maximum; $28.9B was offered","Will bookmark; results sheet read","combo:BOND/buybacks BOND"),
("Two more ships hit in Romanian waters late in the week, GMA Sultan (Togo) off Sulina, a captain missing","headline summary, page not read; a later search showed only October cases","combo:OSPREY/black-sea OSPREY"),
("A Vietnam refinery seeks urgent crude because of Gulf tanker attacks (Bloomberg). BWET tanker-freight fund: a poster bought a rebound after a claimed $50 a ton fall in Gulf freight","title only; post only","combo:BRENT/asia-supply BRENT, SAM"),
("Commerce Department adds dozens of foreign companies to its blacklist (Axios); Huawei targets over 2 million AI chips in 2027 but lacks memory (Reuters)","titles only, not read","combo:VULCAN/export-controls VULCAN, ZHAO"),
("Texas grid operator moves data-center connection study results to October 2027; Texas passes large-load transmission cost rules. PJM's 12/18 large-load slides are with WATT","titles only; WATT holds the files","combo:WATT/large-load WATT, VULCAN"),
("Fed officials warn a Fedwire outage 'could disrupt the banking system'; Hong Kong bank websites briefly shut; Abrigo client notices repeat 20261216-026","titles only, not read","combo:CYPHER/payments CYPHER, LIQUID"),
("Hong Kong one-month interbank rate 3.922% (3.768 on 20261217-009)","title only, not read","combo:ZHAO/funding ZHAO"),
("Impala Platinum buys Sibanye's half of the Mimosa mine in Zimbabwe for $220M","titles only, not read","combo:MIDAS/pgm MIDAS"),
("Florida governor-elect backs keeping Insurance Commissioner Yaworsky","title only, not read","combo:CORAL/insurance CORAL, SHADE"),
("Regulators (FSOC) issue final guidance on naming nonbanks for Fed supervision; Fitch: an AI spending pullback would hurt equipment lessors and their bonds","titles only, not read","combo:LIQUID/nonbank LIQUID, BROCK, SHADE"),
]
rows="\n".join(f"| {i} | {a} | {b} | {c} |" for i,(a,b,c) in enumerate(R,1))
C.append(dict(id="SIG-W-20261218-009",slug="Small-items-Dec-18-KRE-put-volume-chart-counts-contracts-not-dollars-software-debt-wall-270B-insurers-AI-debt-Claros-Arizona-foreclosure-Nike-sales-minus-11pct-Cleveland-Texas-hospital-options-expiry",
title="Small items Fri 12/18: the '$247 million' of KRE puts is really about 247,000 contracts, $270 billion of software debt comes due by 2030, a $100.9 million Arizona apartment foreclosure, Nike sales down 11%, and others",
body="# Small items, Fri 12/18\n\n| # | Item | Read how | Owner |\n|---|---|---|---|\n"+rows+"""

**Already on the BOARD, not repeated:** the bookmarked Bank of Japan, bank cyberattack and carrier posts (20261218-001, -003, -007); JPMorgan's recession odds and the bank-fund fall (20261217-013 row 8); Brightspeed and Apollo (20261215-028, 20261217-012); New York rent-freeze appeal (20261216-025); TeraWulf's 8.6% interest cap (20261215-008).

**Opinion, not evidence:** regional banks buying back shares instead of lending (two posts, one author); Bloomberg's editorial that AI credit losses could pass $2 trillion (headline only, the site is closed to us); 'the new bull market is led by breadsticks, cable and cruise lines', a one-day movers list.""",
source="Will X bookmarks scan 2026-12-18T20:41:40Z (23 posts, images opened); Research-Intake batches 12/17 and 12/18 titles; SEC 8-Ks CMTG 0001666291-26-000003 and NKE 0000320187-26-000222; pages named in the rows",
origin=["x-bookmark","RESEARCH-INTAKE"],action=[],info=["KREW","HENRY","BROCK","LIQUID","SHADE","VULCAN","HOMER","CREED","CARL","LABOR","VIOLET","BOND","OSPREY","BRENT","SAM","ZHAO","WATT","CYPHER","MIDAS","CORAL","REGINALD","RED","PROME"],
precedence="ROUTINE",signal_type="event",confidence=0.6,confidence_language="mixed: each row states how it was read",
cluster="MISC",domain="META",entities=["KRE","software debt","BIS","Claros Mortgage Trust","CMTG","XCS Phoenix Investment","Nike","NKE","Cleveland General Hospital","Kindbody","Sibanye","Yaworsky","FSOC"],
dispatch_note="WQ-622 A small-items fold; Will bookmarks plus intake titles. Two named property cases carried for CREED.",
route_origin="Will bookmarks and intake",route_summary="KRE put chart is contracts; software debt wall 270B; Claros Arizona foreclosure 100.9M; Nike -11%; Cleveland TX hospital; expiry sizes",
extra_fm={"case":["XCS Phoenix Investment multifamily property, city not stated AZ","The Saguaro, Palm Springs CA"]}))
json.dump(C,open('/home/willi/Research-workspace/AGENTS/WALTER/research/2026-12-18_walter-catchup/cards3.json','w'),indent=1,ensure_ascii=False)
