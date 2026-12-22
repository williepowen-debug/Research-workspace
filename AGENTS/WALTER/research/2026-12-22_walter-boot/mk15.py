import json
a=dict(id="SIG-W-20261222-024",
slug="S-and-P-cuts-Nvidia-to-AA-minus-from-AA-Dec-22-outlook-negative-governance-and-control-weakness-export-probes-118bn-partner-guarantees-NVDA-minus-4.6pct-VULCAN",
title="S&P cut Nvidia's credit rating one notch to AA- from AA on Dec 22, outlook negative, on management oversight and control weaknesses; a debt-to-EBITDA ratio above 1.5 from supporting partners is a named trigger for another cut",
body="""# S&P cuts Nvidia to AA-, outlook negative

Read at StockAnalysis and at the Korea Times copy of Reuters [P for the pages]; S&P's own notice (Dec 22, "Rating Lowered To 'AA-' On Elevated M&G Risk; Outlook Negative") was seen as a search listing only, not opened.

| Item | Stated |
|---|---|
| Action | Long-term issuer rating AA- from AA, outlook negative. Closes the watch S&P opened Nov 25 |
| Why | Management and governance assessment cut to moderately negative from neutral: material weaknesses in financial controls, concerns not reaching the right executives, federal and state export and conduct probes. **No violation has been established, and Nvidia says no financial statement was misstated** |
| Not the reason | Business position and finances, which S&P still calls strong |
| What could bring another cut | A finding that Nvidia broke export rules or misled on China; lost market share; **debt above 1.5 times EBITDA because of shareholder payouts or financial support for customers and partners** |
| What could restore stable | Investigations end without serious damage; position holds; more cash than debt |
| Support already given | Up to $118B of partner data-center obligations guaranteed at the end of October, $105B of it for SB Energy (Ohio, OpenAI site); nothing paid so far. Same total as card 20261203-024 |
| Own balance sheet | Long-term debt $32.4B; cash and marketable debt securities $53.5B |
| Bond market | Nvidia 4.5% 2031 yield up 0.05 points to about 5.69% (CNBC, as relayed) |

**Closes Dec 22 (vendor, unadjusted):** Nvidia 134.93 (-4.6%), CoreWeave 52.27 (-4.7%), Nebius 93.03 (-6.4%), SMH 443.85 (-4.7%), QQQ 669.19 (-1.3%). **Do not credit the fall to the cut:** both reports say shares were already down on the chip export bill (card 006).

**So what (WALTER's inference):** AA- is still very strong credit, and Reuters says financing is unlikely to be disrupted at once. The point is the third trigger: S&P now counts Nvidia's support for weaker AI builders against its rating. That puts a price on the guarantees those builders borrow against. Any lender terms tied to Nvidia's rating are UNKNOWN.

**Late:** published before 12:52 PM ET; WALTER found it at 18:17 ET in the evening collection.

ACTION VULCAN: say whether any guarantee, lease or partner loan carries a term keyed to Nvidia's rating, and at what level; log the 1.5 times trigger. By: your next session.""",
source="StockAnalysis 2026-12-22; Korea Times/Reuters 2026-12-23 KST, pages read 18:1x ET; Research-Intake title 61 (Investing.com); vendor closes",
origin=["Research-Intake"],action=["VULCAN"],info=["BROCK","LIQUID","QUBE","HENRY","NEXUS","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.95,confidence_language="two outlets agree on the action; S&P notice itself not opened",
entities=["Nvidia","S&P Global Ratings","SB Energy","CoreWeave","Nebius"],cluster="AI_INFRA_CAPEX",domain="AI_CAPEX",dispatch_note="GPU review item 03069f201fb4 dispositioned here. investinglive.com 403, one try.",route_origin="Research-Intake evening batch",route_summary="S&P cuts Nvidia to AA-, outlook negative; partner support named as a downgrade trigger; VULCAN to check rating-keyed terms")
b=dict(id="SIG-W-20261222-025",
slug="Florida-floods-evening-Dec-22-Shoal-River-crest-forecast-raised-to-9.6-ft-from-8.9-new-Flood-Watch-Suwannee-Columbia-Hamilton-Wed-to-Thu-Panhandle-watch-8-to-10-inch-corridor-St-Johns-lines-not-reached",
title="Florida floods, update to 007: the Shoal River crest forecast near Crestview is raised to 9.6 ft (from 8.9) for early Friday afternoon, and a new Flood Watch covers Suwannee, Columbia and Hamilton counties Wednesday to Thursday",
body="""# Florida floods: the Crestview crest forecast is higher, and the watch area has grown

NWS alert texts read at api.weather.gov, 23:16Z Dec 22 [P]. Updates card 20261222-007.

| Alert | Change since 007 | Text |
|---|---|---|
| Flood Warning, Shoal River near Crestview, Okaloosa County | **Crest forecast 9.6 ft, from 8.9**; early Friday afternoon, Dec 25; warning runs to 8 PM CST Dec 26 | 5.0 ft at 9:15 AM CST Dec 22; flood stage 8.0. At 10.0 ft: "some flooding of trailers" north of the Okaloosa Correctional Institute, water surrounds a home on Sowel Road |
| **NEW Flood Watch**, NWS Jacksonville area | Hamilton, Suwannee and Columbia counties, plus southeast Georgia | Wednesday afternoon to Thursday 10 AM EST; localized 4 inches or more, at 3 to 4 inches an hour |
| Flood Watch, Escambia, Santa Rosa, Okaloosa | Reissued 11:50 AM CST, to midnight CST Dec 23 | 3 to 5 inches, a corridor above 8 to 10 inches possible, "potentially life-threatening flash flooding" |
| Flood Watch, Walton to Madison and Dixie | Unchanged, to 7 PM EST Dec 24 | as on 007 |

**Rivers with registered lines, none reached** (22:15 to 22:30Z): Sanford 8.26 ft of 9.5, Astor 4.07 of 4.5, Cocoa 16.6 of 17.2.

**California, listing only, text not opened:** new coastal flood warnings for San Diego and Orange counties to Dec 25 and Northern Humboldt to Dec 23.

**So what:** the forecast crest is now 0.4 ft under the level where trailers flood. It is still a minor-flood forecast. No flash flood warning, emergency or disaster declaration was seen in this scan. Nothing is watched between WALTER sessions.

ACTION CORAL: use 9.6 ft in place of 007's 8.9, and add the three northern counties to the exposure check asked there. By: your next session.""",
source="api.weather.gov active alerts, Florida and California, read 2026-12-22T23:16Z; flood_alerts.py",
origin=["NWS"],action=["CORAL"],info=["AEOLUS","RED","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.95,confidence_language="NWS text at source; forecasts",
entities=["Okaloosa County","Shoal River","Suwannee County","Columbia County","Hamilton County"],cluster="CLIMATE_MACRO",domain="CLIMATE",dispatch_note="Step 7j(c). Will handles CORAL's wake himself (Will, Dec 22 evening).",route_origin="NWS flood alerts",route_summary="Shoal River crest forecast 9.6 ft from 8.9; new watch for Suwannee, Columbia, Hamilton; lines not reached")
c=dict(id="SIG-W-20261222-026",
slug="Small-items-2-Dec-22-evening-lane-Barclays-survey-AI-capex-peak-by-2028-Intel-22bn-China-chip-commitments-reported-Oaktree-meets-redemptions-13-ships-in-a-week-headline-ERCOT",
title="Small items 2, Dec 22 evening news lane: Barclays survey sees AI spending peaking by 2028, Intel's reported $22B China chip commitments, Oaktree meets redemptions again, a '13 ships in a week' headline, ERCOT's closure assumptions",
body="""# Small items: evening news lane, collected 20:53Z Dec 22

**Titles only; no page read.** A claim to its owner, never a fact.

| # | Item | Outlet | Owner |
|---|---|---|---|
| 1 | Majority of investors see an AI capex cliff by 2028 in a Barclays survey; another title says capex peaks by 2028 | Yahoo Finance, Bloomberg | combo:VULCAN/ai-capex VULCAN, QUBE |
| 2 | Morgan Stanley and Goldman put next year's AI capex at $1.5T to $1.6T, per one commentator | TIKR | combo:VULCAN/ai-capex VULCAN |
| 3 | Intel reportedly has up to $22B of China AI chip commitments while Nvidia shipments are disrupted | TrendForce | combo:VULCAN/china-chips VULCAN, ZHAO |
| 4 | China and the EU both criticise the US move to restrict AI chip exports (adds to card 006) | Research-Intake world feed | combo:ZHAO/export-controls ZHAO, VULCAN |
| 5 | Oaktree again meets all redemption requests at its private credit fund | Private Equity Wire | combo:BROCK/redemptions BROCK, LIQUID |
| 6 | Silver Point's Michael Gatto steps back from his private credit role | Bloomberg | combo:BROCK/managers BROCK |
| 7 | "Record 13 ships attacked in a single week" around Hormuz and the Gulf | Marine Insight | combo:FALCON/ship-count FALCON |
| 8 | Saudi Arabia to buy a ballistic missile early warning system amid Houthi attacks | Middle East Eye | combo:FALCON/saudi-defense FALCON, HAWK |
| 9 | Israel's new prime minister Eisenkot to meet Trump for the first time, Iran high on the agenda | Research-Intake world feed | combo:FALCON/diplomacy FALCON, HAWK |
| 10 | Russia and Ukraine step up attacks on bridges ahead of the Christmas truce | Research-Intake world feed | combo:HAWK/truce HAWK |
| 11 | ERCOT report to lawmakers cuts assumed coal and gas plant closures by 88% and still models a 2-hour shortage | The Texas Dispatch | combo:WATT/ercot WATT |
| 12 | X-energy, Vistra and Amazon partner on a 960 MW small-reactor project in Pennsylvania for PJM | energytech.com | combo:WATT/new-supply WATT, VULCAN |
| 13 | **Kansas offers another way to file weekly unemployment claims** after the cyberattack; matters for reading Thursday's claims | Kiowa County Press | combo:LABOR/claims-quality LABOR, CYPHER |
| 14 | San Francisco and Oakland narrow their transfer-tax exemptions for foreclosures | Legal 500 | combo:CREED/foreclosure-cost CREED |
| 15 | European gas (TTF) climbs off 4-month lows after the LNG carrier strike (card 001) | Quantum Commodity Intelligence | combo:BRENT/gas BRENT |
| 16 | Houthis and Yemen's government trade blame after a strike kills 17 | Research-Intake world feed | combo:FALCON/yemen FALCON |

**Repeat, not new:** "Jack Henry breach" (TradingView weekly recap, Dec 21). One search found only the incident Jack Henry disclosed on Aug 31, 2026 (card 20261029-038); no December disclosure was found by my search, and EDGAR was not opened.

**No ask.**""",
source="Research-Intake data/2026-12-22/news.json at collection 2026-12-22T20:53Z",
origin=["Research-Intake"],action=[],info=["VULCAN","QUBE","ZHAO","BROCK","LIQUID","FALCON","HAWK","WATT","LABOR","CYPHER","CREED","BRENT","RED","PROME"],precedence="ROUTINE",signal_type="context",confidence=0.5,confidence_language="titles only",
entities=["Barclays","Intel","Oaktree","Silver Point","ERCOT","Kansas Department of Labor"],cluster="MISC",domain="MULTI",dispatch_note="WQ-622 A small-items fold; step 7e(h).",route_origin="Research-Intake evening batch",route_summary="Small items 2: AI capex survey, Intel China, Oaktree, ship count, ERCOT, Kansas claims filing")
json.dump([a,b,c],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards15.json','w'),indent=1)
