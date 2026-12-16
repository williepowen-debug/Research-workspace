import json
C=[]
C.append(dict(id="SIG-W-20261216-003",
slug="Dec-16-drones-hit-two-tankers-at-Basra-transfer-area-one-on-fire-crews-off-third-Iraqi-crude-tanker-targeted-offshore-projectile-hits-tanker-96nm-E-of-Khafji-Fujairah-debris-no-Iraq-loading-halt-found-FALCON",
title="Wed 12/16: drones hit two tankers loading near Basra (one still burning, both crews off), a third tanker with Iraqi crude was targeted offshore, a projectile set a tanker's engine room on fire 96 nautical miles east of Ras Al Khafji, and debris fell on ships at Fujairah. No halt to Iraqi oil loading was found",
body="""# Gulf shipping, Wed 12/16: attacks reach Iraq's loading area for a second day

| Event | What is reported | Standing |
|---|---|---|
| **Two tankers near Basra** | Hit by drones while loading petroleum products in a ship-to-ship transfer area, 7 to 8 km west of Basra port. One struck at the stern and 'remained on fire'; the other damaged, no fire. Both crews evacuated, no casualties | Reuters (syndicated), Iraqi security, port and Oil Ministry sources. Hour and names not stated |
| **Third tanker, offshore** | Carrying **Iraqi crude**, targeted more than 100 nautical miles from Basra's ports. Damage not stated | Reuters, one Oil Ministry source |
| **Tanker off Ras Al Khafji** | Unknown projectile hit the port quarter at 05:55 GMT, 96 nautical miles east of Ras Al Khafji; fire in the engine room. Crew condition not stated | UKMTO, relayed by Reuters and Anadolu |
| **Fujairah anchorage** | Debris from unknown projectiles fell on several ships, minor deck damage | UKMTO Warning 249-26, relayed. Day in conflict: Wednesday (Reuters), Tuesday (Middle East Eye) |

**Do not add these up yet.** The third tanker and the Khafji tanker may be ONE ship: by WALTER's rough arithmetic the Khafji position is about 110 nautical miles from the Basra terminals, which fits 'more than 100'. No source says so. Tuesday's Pure Point strike (20261215-032) is separate. The 11/01 Khafji hit (LARGO ATOM, 72 nautical miles, two projectiles) is also separate.

**Who:** no attacker named. Iraq's government says the drones were unidentified, calls it an attempt to disrupt oil exports, and its security forces link it to the drive to disarm armed groups. The 72-hour order to three Kataib Hezbollah brigades (032) ends about Fri 12/18.

**Oil:** no source read reports a halt to loading, a lost export volume or a force majeure. Two of the ships carried products, not crude. A search also returns 'Iraq halts oil port operations after attacks on tankers': that is **March 2026**, not today. Brent February (BZG27) 85.42, up 2.7% on the day; WTI January 77.83, up 2.3% (vendor, intraday, 11:36 ET). Cause of the rise not established.

**Also 12/16:** an Iranian army research chief, Pourdastan, said Iran could strike US vessels pre-emptively if the blockade continues (a statement by one official, not an order). President Pezeshkian said Iran is open to dialogue but 'will never bow'. The Houthis say a Saudi strike killed 15 in Dhaleh (claim; AFP could not verify).

**Limits:** ukmto.org is a stopped site and was not opened; no ship is named in what was read. Nothing here is a reported sinking.

**Action:** FALCON: (1) hull rows and whether the offshore tanker and the Khafji tanker are one; (2) your unscored view 'another recorded ship hit' to 12/22; (3) whether repeated hits in Iraq's loading area move any registered line. BRENT (info): watch for a State Oil Marketing Organization statement on loading.
""",
source="Reuters copies 2026-12-16 (devdiscourse.com items 4022161 and 4022119; Arab News PK 20:28 local); Anadolu copy at usmuslims.com; Gulf News live page; Iran International live page; Middle East Eye, all read 2026-12-16 about 11:40 ET; prices yfinance 16:36Z",
origin=["RESEARCH-INTAKE 2026-12-16 batch","WALTER own reads"],
action=["FALCON"],info=["BRENT","HAWK","SAM","NEXUS","RED","PROME"],
precedence="IMMEDIATE",signal_type="event",confidence=0.9,
confidence_language="that the attacks happened: high; whether four ships or three: not established; attribution: none",
cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",
entities=["Basra","Ras Al Khafji","Fujairah","SOMO","UKMTO","Kataib Hezbollah","Pourdastan","BZG27"],
dispatch_note="IMMEDIATE: tankers hit in Iraq's loading area on a second straight day with US markets open and Brent up 2.7%. Iran pre-dispatch guard: anchor full sweep 12/14; guard file read WHOLE 12/16; ADD#26 discriminators and the wrong-sea rule applied. GATE 1 and GATE 2 not claimed. source: RESEARCH-INTAKE.",
route_origin="RESEARCH-INTAKE",route_summary="12/16: two tankers hit near Basra (one burning), third Iraqi-crude tanker targeted, Khafji tanker fire, Fujairah debris; no loading halt found",event_window="open"))
C.append(dict(id="SIG-W-20261216-004",
slug="December-flash-PMIs-US-composite-51.3-from-53.7-factory-output-falls-first-time-since-May-2025-input-costs-up-selling-prices-ease-German-manufacturing-52.1-from-55.1-day-before-ECB-ISHM-HANS",
title="December flash business surveys weakened together: US composite 51.3 from 53.7, with factory output falling for the first time since May 2025; German manufacturing 52.1 from 55.1, the day before the ECB decides; UK composite 50.5 from 53.4",
body="""# December flash PMIs (released Wed 12/16): a broad step down

| Survey | December flash | November | Expected |
|---|---|---|---|
| **US manufacturing** | **52.2** | 53.8 | 54 |
| US services | 51.7 | 53.8 | 54.5 |
| US composite | 51.3 | 53.7 | not read |
| **Germany manufacturing** | **52.1** | 55.1 | 54.8 |
| Germany services | 52.3 | 55.1 | not read |
| Germany composite | 53.1 | 55.9 | 55.3 |
| France composite | 46.0 | 47.1 | not read |
| Euro area composite | 51.3 | 51.9 | 52.0 |
| UK composite | 50.5 | 53.4 | 50.8 |

**US detail:** factory output fell, modestly, for the first time since May 2025; new orders grew at the slowest rate since February. Long delivery times still prop up the headline, partly a supply problem and not demand. **Input costs accelerated for the first time in four months while selling prices rose at the slowest rate in four months**: margins squeezed, not pricing power. Services confidence is among the lowest since the pandemic. The text also names 'unusually adverse weather'.

**Germany detail:** new orders fell for the first time in seven months and export sales weakened; November had been a near five-year high. Euro-area new orders rose at the fastest pace in three months, so the region's picture is mixed, not uniformly weak.

**Against it:** every reading except France is still above 50. These are flash numbers; ISHM's record shows the November US flash of 54.5 was revised down to 53.8. Same morning, November US retail sales excluding autos and gasoline rose 0.7% (Census).

**Limit:** SECONDARY. Trading Economics' summary of the S&P Global release; S&P's own sites are stopped for automation.

**Action:** ISHM: grade the US and German manufacturing cells, above all the output and new-orders turn. HANS: read the euro-area and German cells against HNS-13 (70% that the ECB raises to at least 2.75% on Thu 12/17).
""",
source="Trading Economics country pages (US manufacturing, services, composite; Germany manufacturing, composite; euro area, France and UK composite), read 2026-12-16 about 11:35 to 11:50 ET; Census CB26-203",
origin=["WALTER calendar catch-up 2026-12-16"],action=["ISHM","HANS"],info=["HENRY","CARL","BOND","VULCAN","RED","PROME"],
precedence="PRIORITY",signal_type="data",confidence=0.85,confidence_language="figures through one secondary relay; issuer pages closed to automation",
cluster="CONSUMER_STAGFLATION",domain="INDUSTRIAL_CYCLE",
entities=["S&P Global flash PMI","Germany manufacturing PMI","ECB","HNS-13"],
dispatch_note="PRIORITY: first US factory-output fall since May 2025 and the day before the ECB decision. Two ACTION desks because each owns a different leg.",
route_origin="WALTER-SCAN",route_summary="December flash PMIs: US mfg 52.2 (53.8), composite 51.3 (53.7); Germany mfg 52.1 (55.1); UK 50.5 (53.4)",event_window="open"))
C.append(dict(id="SIG-W-20261216-005",
slug="NAHB-builder-index-24-in-December-from-25-current-sales-26-from-28-price-cutters-42pct-back-under-HOMER-45pct-line-average-cut-7pct-largest-since-Dec-2022-Lennar-reports-after-close-HOMER",
title="US homebuilder confidence fell to 24 in December from 25. Fewer builders are cutting prices (42%, from 46%), but the cuts are bigger: 7% on average, the largest since December 2022. Lennar reports after today's close",
body="""# NAHB/Wells Fargo builder index, December (released Wed 12/16, 10:00 ET)

| Item | December | November | Note |
|---|---|---|---|
| **Index** | **24** | 25 | expected 26; fourth fall in a row; matches the lowest since April 2012 |
| Current sales | 26 | 28 | |
| Sales expectations, six months | 30 | 30 | |
| Buyer traffic | 16 | 16 | |
| **Builders cutting prices** | **42%** | 46% | lowest since September (38%) |
| **Average price cut** | **7%** | 6% | largest since December 2022 (8%) |
| Using incentives | 64% | 68% | 21st month in a row at 60% or more |

**For HOMER's lines:** the price-cutter share is back **under** the 45% red line it crossed in November (HOMER STATUS: 46%). That is one month, and the depth of cuts moved the other way, so total discounting may not have eased.

**Date trap:** Reuters' headline says a '15-year low'. NAHB's page gives no such comparison; Trading Economics says the index matches its lowest since April 2012 (about 14.7 years) and applies '15 years' to buyer traffic.

**Today:** Lennar reports fiscal Q4 after the close (HOM-12 is new orders below 20,018). LEN 68.82, down 3.7% (vendor, intraday, 11:36 ET). The survey says nothing about Lennar itself.

**Action:** HOMER: update the HMI and price-cutter rows; read Lennar's margin and incentive figures beside the 7% average cut.
""",
source="NAHB HMI page, December 2026 key findings, read 2026-12-16 about 11:33 ET; Trading Economics NAHB page (consensus, April 2012 comparison); Reuters title 15:06Z; yfinance 16:36Z",
origin=["RESEARCH-INTAKE 2026-12-16 batch","WALTER read at NAHB"],action=["HOMER"],info=["CARL","HENRY","REGINALD","RED","PROME"],
precedence="PRIORITY",signal_type="data",confidence=0.95,confidence_language="issuer page read; consensus and 2012 comparison secondary",
cluster="BANK_COLLATERAL",domain="HOUSING",entities=["NAHB","HMI","Lennar","HOM-12"],
dispatch_note="PRIORITY: HOMER's registered cutters line un-crosses on the day Lennar reports after the close. HOMER has a PROME touch open today.",
route_origin="RESEARCH-INTAKE",route_summary="NAHB December 24 (25); price cutters 42% (46%), average cut 7% (6%); Lennar after close",event_window="open"))
C.append(dict(id="SIG-W-20261216-006",
slug="Florida-Dec-16-11-09-ET-new-flood-warning-Anclote-River-Elfers-Pasco-crest-20.0-ft-at-flood-stage-Peace-Arcadia-forecast-cut-to-12.4-from-12.9-Horse-Creek-13.8-vs-14.0-Withlacoochee-Holder-35.2-vs-35.6-CORAL",
title="Florida rivers, 11:09 ET Wed 12/16: a new flood warning for the Anclote River at Elfers (Pasco County), minor; the Peace River at Arcadia forecast is cut to 12.4 ft from 12.9, so the level that floods dozens of homes looks less likely",
body="""# Florida flood warnings, National Weather Service Tampa Bay, 11:09 ET Wed 12/16

| River and gauge | Latest, then forecast (ft) | Change | Next level that matters |
|---|---|---|---|
| **Anclote at Elfers, Pasco (NEW)** | 19.3, then 20.0 just after midnight | new warning | 20.0 is flood stage: minor flooding only |
| **Peace at Arcadia, DeSoto** | 10.5, then **12.4 early Fri afternoon** | **down from 12.9** (20261216-002) | 13.0: several dozen homes flood. Now 0.6 above the forecast, was 0.1 |
| **Horse Creek near Arcadia, DeSoto** | 13.2, then 13.8 Thu morning | not on 002 | 14.0: buildings in Hidden Oak flood. 0.2 above the forecast |
| **Withlacoochee at Holder, Citrus** | 32.4, then 35.2 early Mon, more rise possible | extended | 35.6: water in homes, Arrowhead subdivision. 0.4 above the forecast |
| Little Manatee at Wimauma, Hillsborough | 11.3, then 12.6 after midnight | extended | 13.0: a parking area |
| Manatee near Myakka Head | 13.4, cresting this afternoon | continues | 15.0: State Road 64 |

**Cancelled:** Alafia at Lithia and Peace at Zolfo Springs.

**Unchanged and still the closest call:** St. Marys at Macclenny, forecast 15.8 against 16.0 (002); next statement 23:00 ET tonight.

**Registered lines, none reached** (gauges 15:15 to 15:30Z): Sanford 8.69 (line 9.5, forecast 8.9); Astor 4.35 (4.5, forecast 4.4); Cocoa 16.88 (17.2, forecast 17.0).

**Action:** CORAL: use these in place of the Arcadia row on 20261216-002.
""",
source="api.weather.gov active Florida Flood Warnings, 2026-12-16 11:09 ET texts, read 11:35 to 11:50 ET; AGENTS/WALTER/tools/flood_alerts.py 16:35Z",
origin=["WALTER boot step 7j"],action=["CORAL"],info=["AEOLUS","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.95,
confidence_language="primary alert texts",cluster="CLIMATE_MACRO",domain="CLIMATE_MACRO",
entities=["Anclote River","Peace River","Arcadia","Horse Creek","Withlacoochee River","Pasco County"],
dispatch_note="Step 7j (c): a new Florida warning. ROUTINE. No registered line reached.",
route_origin="WALTER-SCAN",route_summary="FL: new Anclote/Pasco warning (20.0 ft, minor); Peace at Arcadia cut to 12.4 from 12.9",event_window="open"))
rows=[
("US junk spreads, 12/15 cell [FRED]: all 391 bp (+6), BB 241 (+5), CCC 1,370 (-4; five-session change +11). On your own letter GATE-LIQ-069 leg 1 holds for a second cell. HY +5 is also met for leg 4, but the four cohort stocks ROSE on 12/15 (vendor). Reuters 12/16: riskiest junk bonds 'signal mounting distress' (title only)","LIQUID","combo:LIQUID/junk-spreads","primary cells; LIQUID grades"),
("RED-FT-11: the 30-year yield fell 13 bp over 12/07 to 12/14 (5.37 to 5.24), so the precondition is met. Legs: 30Y minus 5Y +1, 10Y breakeven -4, 2Y -7: NO-VERDICT by WALTER's arithmetic, no weight","RED","combo:RED/ft-11","FRED; RED classifies"),
("November retail sales [Census]: total 0.0% on the month, +6.2% on the year; excluding autos and gasoline +0.7%; gasoline stations -5.3%; October revised to +0.3%. CARL has graded it (control +0.73%)","HENRY","combo:HENRY/consumer-demand","primary"),
("BlackRock Private Credit Fund: 3.89% of shares (about 2.65M) tendered in the offer that expired 12/09, inside its 5% cap; Reuters: fewer withdrawal requests. Prior-quarter figure not read","BROCK","combo:BROCK/redemptions","search summary of the fund's 12/16 SEC filing; filing not opened"),
("Guggenheim's own release from prosecutors (20261216-001, leg 2) is now in Bloomberg and WSJ titles of 12/16; TWG Global issued a statement","SHADE","combo:SHADE/group-1001","titles only"),
("UK core inflation 2.8% in November, unchanged (expected 2.9). Dutch TTF gas about 67.0 euros, down 6.5% (contract for difference). EU gas storage 57.5% full (title). Yields 12/16: Bund 3.10, France 4.46, Italy 4.15, gilt 10-year 4.97 and 30-year 5.52 (so France over Germany 136 bp, Italy 105)","HANS","combo:HANS/ecb-week","Trading Economics, intraday, not closes"),
("Dollar at 162.17 yen (11:36 ET), near the level Al Jazeera says triggered intervention; Bank of Japan decides Fri 12/18. Euro 1.0677, down 0.6%","SAM, HANS","combo:SAM/usdjpy-160-intervention","vendor; title"),
("Gold 3,635, down 2.7% (vendor, 11:36 ET), no cause established. Bank of Korea resumes physical gold buying after 13 years (KED Global); UBS plays down central-bank selling after Australia and Kazakhstan sold","MIDAS","combo:MIDAS/central-banks","titles; price vendor"),
("Russia and Ukraine: 2,004 prisoners exchanged over two days in Belarus, the largest swap of the war, with Witkoff and Kushner present; Kushner says 3,404 in all. Kushner calls it 'a great breakthrough'; no ceasefire term reported in the article","OSPREY, YURI","combo:OSPREY/ceasefire","BBC read"),
("Russia again extends the deadline to sell Exxon's former Sakhalin-1 stake (Moscow Times)","YURI, OSPREY, BRENT","combo:YURI/export-instruments","title only"),
("Memory: TrendForce DDR5 spot prices down 5.28%; Morgan Stanley says Micron's HBM contracts face renegotiation, prices could nearly double; BofA sees 10 to 15% more downside in chip stocks. Micron 779.8, up 4.9% (11:36 ET)","VULCAN","combo:VULCAN/memory-cycle","titles; price vendor"),
("New York landlords appeal to revive the rent-freeze fight (Crain's)","FLG","combo:FLG/rent-freeze","title only"),
("UK retailers The Range, Wilko and Homebase warn that customer data was accessed; TruStage posts its last recovery update for 2026","CYPHER","combo:CYPHER/breaches","titles"),
("'Corporate America to boost prices sharply again in 2027' (FT)","CARL, HENRY","combo:CARL/price-setting","title only"),
("China 10-year about 1.52% (Trading Economics, 12/16), not under 1.5% as Bloomberg's title had it","ZHAO, BOND","combo:ZHAO/yields","secondary, two sources differ"),
]
t="| # | Item | Owner | Theme | Standing |\n|---|---|---|---|---|\n"+"\n".join(f"| {i} | {a} | {b} | {c} | {d} |" for i,(a,b,c,d) in enumerate(rows,1))
C.append(dict(id="SIG-W-20261216-007",
slug="Small-items-Dec-16-midday-HY-391-BB-241-GATE-LIQ-069-leg-1-second-cell-RED-FT-11-precondition-no-verdict-retail-sales-BlackRock-fund-3.89pct-tendered-TTF-down-prisoner-swap-2004",
title="Small items, Wed 12/16 midday: junk spreads at 391 bp with BB still widening; November retail sales flat only because gasoline fell; a BlackRock private credit fund's withdrawals stayed under its cap; largest prisoner swap of the Ukraine war",
body="# Small items, Wed 12/16 midday (165 lane titles read)\n\nLogging is not scoring (WQ-622 A).\n\n"+t+"\n\n**Repeats, not carded again:** Iraq brigade order (20261215-032), Gulf of Aden boarding (029), Houthi refinery claims (023), CoreWeave $4.3B loan (20261215-003).\n",
source="FRED cells to 2026-12-15; Census CB26-203; BBC 2026-12-16; Trading Economics 2026-12-16; yfinance 16:36Z; RESEARCH-INTAKE data/2026-12-16/news.json (collected 15:30:33Z) titles; search summary for the BlackRock fund filing",
origin=["RESEARCH-INTAKE 2026-12-16 batch","WALTER boot scan"],action=["LIQUID"],
info=["RED","HENRY","BROCK","SHADE","HANS","SAM","MIDAS","OSPREY","YURI","BRENT","VULCAN","FLG","CYPHER","CARL","ZHAO","BOND","PROME"],
precedence="ROUTINE",signal_type="small-items",confidence=0.8,confidence_language="per row; several rows are titles only",
cluster="MISC",domain="META",entities=["BAMLH0A1HYBB","GATE-LIQ-069","RED-FT-11","BlackRock Private Credit Fund","Guggenheim","TTF","USDJPY","Bank of Korea","Sakhalin-1"],
dispatch_note="Small-items (WQ-622 A); ROUTINE. ACTION LIQUID: grade the 12/15 cell for GATE-LIQ-069 legs 1 and 4. RED-FT-11 read NO-VERDICT, so RED on info.",
route_origin="RESEARCH-INTAKE",route_summary="Small items: HY 391/BB 241, FT-11 NO-VERDICT, retail sales, BlackRock fund 3.89%, TTF, swap 2,004, others",event_window="open"))
json.dump(C,open('AGENTS/WALTER/research/2026-12-16_walter-midday/cards1.json','w'),indent=1,ensure_ascii=False)
