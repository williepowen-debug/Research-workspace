import json
D="AGENTS/WALTER/research/2026-12-26_morning-boot/"
b1="""# Kataib Hezbollah tells residents to clear 250 metres around the US embassy in Baghdad from 6 PM local today

**No attack found in pages read to 14:27Z Dec 26. The stated hour is 15:00Z, 10 AM ET.**

| Point | Established | Basis |
|---|---|---|
| **Threat** | Keep 250 metres away from 6 PM; staff of firms tied to Prime Minister al-Zaidi told to quit within three days | Reuters, Al Jazeera, The National; read [P] |
| **Trigger** | Baghdad arrested several of its commanders and fighters | The National, read [P] |
| **Response** | Forces across Baghdad; highest alert | same |
| **Talks** | Iraqi team in Tehran on the tanker attacks | Iran International, read [P] |

**So what:** the militia standoff now has a named US target and an hour. An attack would raise the odds of US strikes in Iraq; the oil exposure is Basra loading, no slowdown reported. The embassy was attacked earlier in this war (search summary), so a hit would not be a first.

**Would weaken this:** the evening passes quietly.

**ACTION FALCON:** do your unscored odds to Dec 29 move (deadly clash about 25%; attack on US forces or diplomatic sites in Iraq about 20%; Basra stop 20%)? By your next session, today if possible.
"""
b2="""# Cuba: a US special-operations ship is photographed 7.5 miles off the coast and tankers fly to Florida; no order or strike

**Update to 20261225-006. No decision, order, strike or evacuation was found in pages read to 14:27Z Dec 26.**

| Point | What is established | Basis |
|---|---|---|
| **Ship** | USS Hershel "Woody" Williams, an expeditionary sea base, filmed Dec 24 about 12 km off Playa Covarrubias, northern Cuba, helicopters on deck. Reuters verified the video | Al Jazeera, Turkiye Today, read [P] |
| **Helicopters** | Army special-operations MH-60Ms and Marine UH-1Ys | Turkiye Today, read; others credit open-source trackers |
| **Official word** | Southern Command: "maritime and amphibious training events", including near Guantanamo. Pentagon officials met last week to update plans for a possible Cuba operation, two US officials said | ABC News, Dec 25, read [P] |
| **Tanker aircraft** | 10 to 19 reported flying to Florida Dec 25 and 26; counts differ. One outlet's flight-data check found three and could not support 19 | Clash Report, Geopolitiki, read; no official word |
| **Cuban side** | Rocket launchers placed around Guantanamo city | WSJ, by relay |
| **Diplomats** | Trinidad and Tobago is withdrawing its diplomats. No US embassy departure order found | Al Jazeera, read; one search |

**The Miami flight reroute is weak evidence.** The FAA order says only "special operations" and ends 9 PM ET tonight unless extended. An FAA operations plan, as reported by Clash Report, ties South Florida routing to the presidential flight restriction at Mar-a-Lago (Dec 16 to Jan 3). Trackers say it has been renewed since about Dec 17. The FAA has not explained it.

**Not evidence of a strike:** USNS Comfort is on a scheduled medical mission (search summaries). A viral claim of closed military airspace north of Cuba is unverified; the FAA's Cuba page, read today, shows no security bar on US airlines.

**So what:** forces that would support a raid are closer than on Dec 24, and Trump's own window runs to about Jan 7. The exposure is Florida first (migration, ports, cruise routes). US officials told reporters action is not imminent (Geopolitiki, by relay).

**ACTION HAWK:** VX-HAWK-CUBA-01. My reading is that no ORANGE condition is met: a sea base is not a carrier or amphibious group, and the reroute is not a bar on Cuban airspace. Do you agree, and do your unscored odds to Jan 31 (ORANGE about 30%, US strike about 12%) move? By your next session.
"""
base=dict(event_window="closed",safety_net="clear",route_origin="WALTER-SEARCH")
c=[
 dict(id="SIG-W-20261226-001",slug="Kataib-Hezbollah-warns-residents-250m-from-US-embassy-Baghdad-from-6PM-local-Dec-26-after-arrests-Iraq-on-highest-alert-no-attack-reported-yet-FALCON",title="Kataib Hezbollah warns residents to stay 250 metres from the US embassy in Baghdad from 6 PM local Dec 26 (10 AM ET); Iraq on highest alert; no attack reported at writing",body=b1,source="Reuters at WHTC; Al Jazeera; The National; Iran International; pages read 2026-12-26 morning ET",origin=["Reuters","Al Jazeera","The National","Iran International"],action=["FALCON"],info=["BRENT","HAWK","RED","PROME"],precedence="IMMEDIATE",signal_type="event",confidence=0.9,confidence_language="confirmed: the warning was issued; whether an attack follows is unknown",cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",entities=["Kataib Hezbollah","US Embassy Baghdad","Ali al-Zaidi","Iraq"],dispatch_note="IMMEDIATE: threat to a US diplomatic site with a stated hour today (15:00Z). Update to 20261225-005.",route_summary="Kataib Hezbollah warns residents 250m from US embassy Baghdad from 6 PM local 12/26 after arrests of its commanders; Iraq highest alert; no attack reported to 14:27Z",**base),
 dict(id="SIG-W-20261226-002",slug="Cuba-US-special-operations-ship-filmed-7-miles-off-coast-Dec-24-tankers-to-Florida-Miami-reroute-likely-Mar-a-Lago-no-order-or-strike-HAWK",title="Cuba: US sea base with special-operations helicopters filmed 7.5 miles off the coast Dec 24 and tanker aircraft fly to Florida; Miami reroute is weak evidence; no order or strike found",body=b2,source="ABC News; Al Jazeera; Turkiye Today; Clash Report; Geopolitiki; FAA Advisory 019; pages read 2026-12-26 morning ET",origin=["ABC News","Reuters via Al Jazeera","FAA","Clash Report"],action=["HAWK"],info=["CORAL","MARCO","CRUISE","BRENT","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.85,confidence_language="reports: ship and training statement are confirmed; tanker counts and helicopter types are open-source reports",cluster="MISC",domain="GEOPOL",entities=["Cuba","USS Hershel Woody Williams","Guantanamo Bay","FAA"],dispatch_note="PRIORITY leg 2: bears on VX-HAWK-CUBA-01. Update to 20261225-006.",route_summary="USS Hershel Woody Williams filmed 7.5 miles off Cuba 12/24; 10-19 tankers to Florida reported; FAA Miami reroute likely Mar-a-Lago VIP restriction; no order or strike",**base)]
json.dump(c,open(D+"cards1.json","w"),indent=1); print(len(b1.split()))
