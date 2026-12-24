import json
base=dict(origin=["RESEARCH-INTAKE"],safety_net="clear",route_origin="RESEARCH-INTAKE")
c2=dict(base,id="SIG-W-20261224-002",slug="China-Commerce-Ministry-confirms-trade-truce-extension-to-July-10-2027-on-Dec-24-and-calls-the-unsigned-chip-export-bill-a-breach-of-leaders-understandings",
title="China's Commerce Ministry confirmed the six-month trade truce extension on Dec 24, to July 10, 2027; Beijing says the unsigned US chip export bill undermines the leaders' understandings",
source="NPR/AP updated 2026-12-24 04:33 ET, page read; WMUR/AP, page read",action=[],info=["CARL","HENRY","REGINALD","RED","MARCO","ISHM","ZHAO","VULCAN","PROME"],
precedence="PRIORITY",signal_type="event",confidence=0.95,confidence_language="confirmed: two AP pages carrying the ministry's statement read; the ministry's own page not read",
cluster="MISC" ,domain="TARIFF_TRADE",entities=["China Ministry of Commerce","Scott Bessent","Jamieson Greer","Export Controls Modernization Act","Guo Jiakun"],
dispatch_note="PRIORITY leg 2: closes the 'China unconfirmed' label card 20261223-025 asked CARL to carry on the Jan 10 truce date. No new ask.",
route_summary="China's Commerce Ministry confirms truce to 7/10/2027; Foreign Ministry says chip bill would severely disrupt trade order; bill unsigned",
body="""# China has now confirmed the truce extension, so the January 10 date is off on both sides' word

Updates card 20261223-025, which recorded the extension as announced by the US and unconfirmed by China.

| Item | What is known | Basis |
|---|---|---|
| **Truce to July 10, 2027** | China's Ministry of Commerce confirmed it Thursday, Dec 24 | AP on NPR and WMUR, both read; ministry page not read |
| **What it holds in place** | low tariff rates and eased export limits, including China's rare earths | same |
| **Chip export bill** | passed by Congress, **not signed** in anything read by 08:00 ET Dec 24 | NPR/AP |
| **China's warning on the bill** | the Foreign Ministry says it "deviates from the important common understandings reached by the two leaders" and would "severely disrupt" trade order and supply chains if enacted | quoted by AP |

**So what:** drop the "China unconfirmed" label. The nearer risk to the truce is now the president's decision on the chip bill, not January 10. A signature is the event to watch; China has promised countermeasures but named none.

**No ask.**""")
c3=dict(base,id="SIG-W-20261224-003",origin=["NWS"],slug="Florida-Panhandle-Dec-24-five-new-river-flood-warnings-Ochlockonee-40.7-ft-Monday-Choctawhatchee-near-Bruce-raised-to-19.8-ft-near-20-ft-homes-level-no-emergency-CORAL",
title="Florida Panhandle, Dec 24: new river flood warnings, with the Ochlockonee near Concord forecast at 40.7 ft Monday and the Choctawhatchee near Bruce raised to 19.8 ft, just under the level that floods homes",
source="NWS alert texts read 2026-12-24 about 13:00Z; NOAA river gauges 11:45Z to 12:15Z; WEAR Pensacola page read",action=["CORAL"],info=["AEOLUS","REGINALD","PROME"],precedence="ROUTINE",signal_type="event",
confidence=0.95,confidence_language="confirmed: alert texts and gauge readings read at source; crests are forecasts",cluster="CLIMATE_MACRO",domain="CLIMATE_PHYSICAL",
entities=["National Weather Service","Ochlockonee River","Choctawhatchee River","Chipola River","Blackwater River"],dispatch_note="Step 7j (c): new Florida warnings. Follow-up to 20261223-016, -022 and -029.",route_origin="WALTER-SCAN",
route_summary="Ochlockonee near Concord fcst 40.7 ft Mon; Choctawhatchee at Bruce raised 17.7 to 19.8 ft Sat vs 20.0 homes level; Blackwater 16.3; Chipola 25.8; no emergency, no declaration found",
body="""# The rain has moved into the rivers: crests come Friday to Monday

No flash flood emergency. No evacuation order, shelter opening or state declaration found in one search; that is not proof there is none.

| River | Latest | Forecast crest | What that level does | Basis |
|---|---|---|---|---|
| **Choctawhatchee near Bruce** (Walton, Washington) | 10.34 ft, 06:45 ET Dec 24 | **19.8 ft Sat evening**, up from 17.7 on card -022 | at **20.0 ft**, several non-elevated structures on BH Reddick Road flood; previous crest 19.9 ft, Sept 2020 | NEW warning |
| **Ochlockonee near Concord** (Gadsden, Leon) | 32.3 ft, 20:46 ET Dec 23 | 36.9 ft Fri, dip, then **40.7 ft early Mon** | moderate; previous crest 41.3 ft, April 2016 | NEW warning |
| **Choctawhatchee at Caryville** | 12.04 ft, 07:00 ET | 17.0 ft Fri and again Sun | water reaches County Road 179 | update, up from 16.0 |
| **Chipola near Altha** | 19.21 ft, 07:00 ET | 25.8 ft Fri | moderate; previous crest 26.1 ft, 1964 | unchanged |
| **Blackwater near Baker** | 13.6 ft, 21:00 ET Dec 23 | 16.3 ft this morning, down from 16.5 | some homes flood at 16.0 | update |
| **Shoal near Mossy Head** | 14.2 ft, 14:15 ET Dec 23 | 18.9 ft overnight, from 19.1 | at 18.0, Plantation Lane homes cut off | update; outcome not read |
| **Yellow at Milligan; Shoal near Crestview; Big Coldwater near Milton; Perdido at Barrineau Park** | below or near flood stage | 13.2, 11.5, 11.6 and 14.9 ft, Thu to Fri | minor; water nears homes at Ellis and Antioch Roads and Trevor Court | NEW warnings |

- **Damage reported Dec 23:** 6.5 inches in a few hours at Niceville; Holt and Santa Rosa County roads closed; Interstate 10 and 110 lanes closed for a time (WEAR).
- **St. Johns:** Sanford 8.13 ft, Astor 4.0, Cocoa 16.49, all under your registered lines.
- **California tides:** warnings re-issued with no change in level: 9.8 to 10.2 ft at Humboldt Bay today, 8.1 ft at San Francisco today and Friday.

**So what:** the Choctawhatchee near Bruce is the one that moved: its forecast rose 2.1 ft and is now 0.2 ft under the homes level.

**ACTION CORAL:** add the Bruce and Ochlockonee crests to the open flood record and say whether Bruce needs a registered line at 20.0 ft. By your next session.""")
c4=dict(base,id="SIG-W-20261224-004",slug="Small-items-Dec-24-morning-Los-Bronces-copper-mine-shut-with-no-end-date-Japan-bond-plan-168.5T-yen-steady-US-45B-LNG-to-Europe-before-Jan-1-Russian-ban-Paramus-Park-mall-for-sale-Burry-on-Oracle",
title="Small items, Dec 24 morning: Los Bronces copper mine shut with no end date; Japan's bond plan steady at 168.5 trillion yen; US LNG push before the Jan 1 EU ban; Paramus Park mall for sale in foreclosure; Burry on Oracle",
source="RESEARCH-INTAKE batch 2026-12-24 (180 titles read), Will's X bookmarks, Gmail newsletters; pages read where stated",
action=[],info=["MIDAS","SAM","BOND","HANS","BRENT","OSPREY","YURI","HAWK","FALCON","VULCAN","BROCK","LABOR","HOMER","CREED","CORAL","CYPHER","RED","PROME"],precedence="ROUTINE",signal_type="event",
confidence=0.7,confidence_language="reports: mixed; each row states what was read",cluster="MISC",domain="MULTI",
entities=["Anglo American","Los Bronces","Japan Ministry of Finance","Novatek","Paramus Park","Oracle","OpenAI","Erie Indemnity","Man Group","IRGC"],extra_fm={"case":["Paramus Park, Paramus NJ"]},
dispatch_note="Small items (WQ-622 A). Rows 1 and 5 update 20261220-005 and 20261222-008.",
route_summary="Los Bronces open-ended halt; JGB plan 168.5T steady, 2y cut 200B/month; US 45B LNG pitch; Paramus Park for sale; Burry on Oracle; Ohio continued claims 45,391; Erie data theft",
body="""| # | Item | Basis | Owner |
|---|---|---|---|
| 1 | **Los Bronces copper mine, Chile: the halt no longer has an end date.** The mining regulator suspended extraction and production until Anglo American meets four corrective measures it missed by Tuesday. This follows the 10-day order. Some reports say 15 working days from Dec 24, which is the company's own extension. Anglo has not sized the lost copper | Miningmx carrying Bloomberg, Dec 24, read; 15 days from search summary (reported, page not read) | combo:MIDAS/copper-disruption MIDAS |
| 2 | **Japan's bond plan for the year from April: 168.5 trillion yen of market sales, unchanged; 20-, 30- and 40-year sales held steady; 2-year sales cut by 200 billion yen a month from January.** Formal plan due Friday Dec 25 with the budget | Reuters document story via search summary (reported, page not read); page blocked us, not read | combo:SAM/jgb-supply SAM, BOND |
| 3 | **US expects to sell $45B of gas to Europe over 13 years** as the EU ban on Russian liquefied gas starts Jan 1; Washington also wants to replace Novatek at the Belgian terminal. The figure is the US ambassador's estimate, not signed contracts. Russia supplies about 7% of EU gas needs | The Edge carrying the FT, read | combo:HANS/eu-gas HANS, BRENT |
| 4 | **Ukraine and European allies asked Russia to run the 48-hour truce into January.** Reports conflict on the Kremlin's answer: not discussed, no reply, or rejected. A barrage hours before it began killed 17 and hit energy and port targets | AP via PBS read for the barrage; the rest search summary (reported, page not read) | combo:OSPREY/truce OSPREY, YURI, HAWK |
| 5 | **Paramus Park mall, Paramus NJ, is for sale while a $120M foreclosure proceeds.** Goldman Sachs loan of 2015, matured Sept 2025 unpaid, court receiver in place, about 776,000 sq ft and 90.1% occupied. $120M is the loan, not a value | search summary (reported, page not read) of NJ.com and Daily Voice; page refused us | combo:CREED/malls CREED |
| 6 | **Washington DC apartments sold 37% below their 2014 price:** Flats 130, 643 units, $185.5M against $295M. No distress stated | Trepp email, Dec 24 | combo:HOMER/multifamily-pricing HOMER, CREED |
| 7 | **Michael Burry says Oracle "could fail"** if OpenAI does. Oracle's $638B backlog is about half OpenAI, an estimate. His opinion, not new evidence | Will's X bookmark; search summary (reported, page not read) | combo:VULCAN/oracle-openai VULCAN, BROCK |
| 8 | **Man Group says expectations for big-tech AI spending may have peaked.** The headline's $150B 2027 cash shortfall was not found in any other source | titles, search summary (reported, page not read) | combo:VULCAN/ai-capex VULCAN |
| 9 | **Nvidia-leased San Jose building sold for $66.9M;** permit to convert to a 20-megawatt data center by July 2027 | Trepp email | combo:VULCAN/data-center VULCAN |
| 10 | **Ohio continued jobless claims 45,391, week of Dec 13 to 19, up 2,312;** new claims 7,907, up 884. Not seasonally adjusted | Ohio press via search summary (reported, page not read); state release not found | combo:LABOR/claims LABOR |
| 11 | **Erie Indemnity: policy and claims data stolen,** found about Dec 16, disclosed Dec 21. No count of people affected | search summary (reported, page not read) of its SEC filing, not read | combo:CYPHER/insurers CYPHER |
| 12 | **Mortgage lenders are discounting rates by 15 to 100 basis points into January** (Pennymac, Rocket, United Wholesale). California fined 30 lenders over $15M on wildfire reporting | National Mortgage News email | combo:HOMER/mortgage-demand HOMER |
| 13 | **Clearwater weighs cutting 134 city jobs; Oviedo about 71; Palm Coast offers buyouts** ahead of the Jan 1 property-tax cut | search summary (reported, page not read) | combo:CORAL/amendment-3 CORAL |
| 14 | **Iranian claims, Dec 24, none confirmed:** four more tankers on fire from mines east of Hormuz, a US MQ-9 shot down near Jask, a US drone boat destroyed. No US answer found. UKMTO reports no mine strike | Turkiye Today read; search | combo:FALCON/claims FALCON |
| 15 | **Finland:** the object shot down Dec 23 crossed from Russia; drone or missile, and who launched it, still open | search summary (reported, page not read) | combo:HAWK/finland HAWK, YURI |

**Checked, nothing new:** Fermi has filed nothing at the SEC since an insider-transaction form on Dec 21 (EDGAR read about 08:03 ET). Vanke's note vote: no Dec 24 notice found; a page saying holders rejected it matches December **2025**.""")
json.dump([c2,c3,c4],open('AGENTS/WALTER/research/2026-12-24_walter-boot/cards2.json','w'),indent=1)
