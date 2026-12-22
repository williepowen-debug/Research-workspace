import json
c=[]
def card(**k): c.append(k)
card(id="SIG-W-20261222-004",
slug="Apollo-Debt-Solutions-BDC-Q4-requests-13.3pct-capped-at-5pct-fourth-straight-quarter-over-the-limit-down-from-14.7pct-fills-about-38pct-BROCK-R2",
title="Apollo Debt Solutions BDC (about $25B, non-traded): Q4 2026 repurchase requests about 13.3% of shares, repurchases capped at 5%, the fourth straight quarter over the limit; Q3 was 14.7% (Private Equity Wire Dec 22 citing Bloomberg, page read; 8-K dated Dec 21 seen in search only)",
body="""# Apollo caps its private credit fund again: 13.3% asked to leave in Q4, 5% gets paid

| Item | Q4 2026 | Q3 2026 | Q2 2026 | Read |
|---|---|---|---|---|
| Requests, % of shares | **about 13.3%** | 14.7% | 16.8% | Q4 and Q3: Private Equity Wire, Dec 22, citing Bloomberg [P]; Q2: reported, page not read |
| Repurchase cap | **5%** | 5% | 5% | same |
| Share of requests paid (WALTER's arithmetic, cap over requests) | **about 38%** | about 34% | about 30% | derived |

- Fund size about $25B, so 5% is about $0.7B by the share-count basis the filing uses (8-K dated Dec 21: reported, page not read).
- The same summary says most Q4 requests were re-tenders, and that holders who tried to leave during 2026 will have received about 84% of what they asked for. **Company framing, page not read.**
- Bloomberg's story came from Will's X bookmarks; bloomberg.com was not opened.

**So what:** the queue is shrinking slowly (16.8, 14.7, 13.3) and the gate is still shut. Requests fell about 10% from Q3. BROCK's STATUS holds Q3 at 33.89% filled and counts this fund inside one Q2 wave, one vote. The preliminary Q4 fill is under 50%, the same side of the line as North Haven, OCIC and BCRED, which each fired GATE-BRK-R2.

**Not claimed:** a gate fire. R2's letter, its 50% basis and whether this fund is in scope are BROCK's.

ACTION BROCK: read the Dec 21 8-K, set the Q4 fill on your own basis, and rule whether it is a fourth R2 (a) fire or part of the same wave. By: your next session.""",
source="Private Equity Wire 2026-12-22 (privateequitywire.com, apollo-caps-private-credit-fund-withdrawals-as-13-3-seek-exit), page read by a helper [P]; search summaries of the 12/21 8-K [S]; X bookmark of Bloomberg 12/21; BROCK STATUS read",
origin=["Will X bookmarks"],action=["BROCK"],info=["LIQUID","SHADE","REGINALD","RED","PROME"],precedence="PRIORITY",signal_type="data",confidence=0.85,confidence_language="request and cap figures read at a trade outlet citing Bloomberg; dollars and the 84% are search summaries of the filing",
entities=["Apollo Debt Solutions BDC","Apollo"],cluster="PC_STRESS",domain="PRIVATE_CREDIT",dispatch_note="PRIORITY: names a fund inside BROCK's live redemption gate. Bookmark batch item 5.",route_origin="X bookmarks (step 7h)",route_summary="Apollo Debt Solutions Q4 requests 13.3%, cap 5%, ~38% filled; Q3 14.7%; BROCK to rule on R2")
card(id="SIG-W-20261222-005",
slug="Two-cyber-events-Dec-21-Poland-grid-operator-PSE-takes-main-website-down-after-attack-grid-systems-not-compromised-per-PSE-and-Kansas-governor-declares-disaster-emergency-over-AI-agent-unemployment-breach-CYPHER-LABOR",
title="Two cyber events, Dec 21: Poland's grid operator PSE took its main website down after a cyberattack and says no grid-control or market-data system was compromised (Polskie Radio, page read); Kansas Gov. Kelly declared a state of disaster emergency over the AI-assisted breach of its unemployment system, first seen Dec 7, with no date for full public access (KCUR, page read)",
body="""# Two separate cyber events dated Dec 21

**1. Poland, PSE (grid operator).** Polskie Radio [P]: on Monday PSE temporarily shut its main site, pse.pl, after a cyberattack. Its reporting site, raporty.pse.pl, kept working and the power system is running stably. PSE's spokesman: "No systems used to manage the power grid or exchange electricity market data were compromised."
- That is the operator's own word. No attacker is named. One search summary says the main site is back (reported, page not read).
- It follows the attack that cut systems at Orlen's Plock refinery and halted its gas trading in the week of Dec 14 (Security Affairs, Dec 17: reported, page not read). Two Polish energy names in about a week; no link between them is reported.

**2. Kansas, unemployment system.** KCUR, Dec 21 [P]: Gov. Laura Kelly declared a state of disaster emergency (Executive Order 26-08).
- Suspicious activity was seen Dec 7 and public access was cut Dec 8 (reported, page not read). The state calls the attack contained and gives no date for full public access.
- Late claims can be backdated beyond the usual two weeks. Certifications and payments will take longer to catch up.
- Data at risk may include Social Security and bank details of claimants since July 2018 (reported, page not read).
- Earlier cards: 20261214-004 and 20261220-021. Missouri and Maryland declared similar emergencies earlier in December (reported, page not read).

**Why it matters for LABOR:** a state whose claims system is down files fewer claims, then a bulge when it reopens. National initial claims printed 181,000 for the week of Dec 12 (FRED, read today). An AP report put the count of state systems attacked at 17 (reported, page not read). Part of the low print could be the outage. That is a candidate cause, not a finding.

ACTION CYPHER: log both events, and say whether PSE and Orlen look like one campaign. By: your session today.

ACTION LABOR: check whether the December claims prints carry state outage effects (Labor Department state notes), before you read a low number as strength. By: before Thursday's claims, or whenever that release now falls in Christmas week.""",
source="Polskie Radio 7784/3766073 Dec 21 and KCUR Dec 21, pages read by a helper [P]; search summaries for Orlen, the 17-state count and dates [S]; FRED ICSA read 13:1xZ Dec 22; X bookmarks",
origin=["Will X bookmarks","Research-Intake"],action=["CYPHER","LABOR"],info=["WATT","HAWK","OSPREY","HANS","CARL","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.85,confidence_language="both events read at named local outlets quoting the operator and the governor; the claims effect is a hypothesis",
entities=["PSE","Poland","Orlen","Kansas","Laura Kelly","KDOL"],cluster="CYBER",domain="CYBER",dispatch_note="Bookmarks items 2 and 3. PRIORITY: a grid operator, and a possible distortion of a watched weekly series.",route_origin="X bookmarks (step 7h)",route_summary="PSE Poland website down after attack, grid unaffected per PSE; Kansas disaster emergency over UI breach; LABOR claims distortion check")
card(id="SIG-W-20261222-006",
slug="Congress-passes-Export-Controls-Modernization-Act-AI-chip-curbs-on-China-House-331-0-Dec-21-Senate-unanimous-Dec-20-not-yet-signed-bonding-tools-list-within-90-days-China-summons-chipmakers-VULCAN-ZHAO",
title="Congress passed the Export Controls Modernization Act of 2026: House 331-0 on Dec 21, Senate unanimous on Dec 20; it curbs advanced AI chip exports to China, requires location verification and limits chipmaking-tool sales and servicing; not reported signed (NBC, CBS, Al Jazeera, pages read); China summoned its chipmakers (title only)",
body="""# Congress sends AI chip export curbs to the president; not yet signed

**Read at the page [P]** (NBC, CBS, Al Jazeera, Dec 21):
- The bill combines three earlier ones: AI OVERWATCH, Chip Security and MATCH.
- Votes: Senate unanimous early Sunday Dec 20; House **331 to 0** on Monday Dec 21. It now goes to the president. **No signature is reported.**
- It restricts advanced AI chip exports to China and other countries of concern, requires location verification, and limits sales and servicing of chipmaking equipment.

**The Elec [P]:** advanced thermocompression and hybrid bonders, the tools used to stack high-bandwidth memory, are among the targets; Commerce would list them within 90 days of enactment. Samsung's and SK hynix's existing China plants are exempt. The bill text was not read.

**Reaction, titles only:** "Chip stocks fall on US export curbs" and "China summons its chipmakers over threat from new US controls" (Dec 22). No Nvidia comment on the vote was found by my search.

**Beside it:** ASUS said on Dec 20 it had voluntarily paused some AI server business to Southeast Asian countries in US export group D:1 (TokenPost [P]). The chairman is Jonney Shih; one headline names S.Y. Hsu, which is wrong. The pause is not new: Asustek, Gigabyte and ASRock Rack reportedly paused shipments to five countries from Nov 19 (investinglive [P]).

**So what:** this turns export limits from agency rules, which a president can relax, into law, once signed. It hits Nvidia's China and Southeast Asia sales, and it aims at China's own memory build. A threat of Chinese countermeasures was already on card 20261221-004.

**Conditional:** everything above depends on signature. An unsigned bill changes no rule today.

ACTION VULCAN: size the exposure (Nvidia, equipment makers, memory) and name the signature deadline. By: your next session.

ACTION ZHAO: read China's response, including the chipmaker summons, at a Chinese source. By: your next session.""",
source="NBC rcna615847, CBS ai-export-controls-nvidia-congress, Al Jazeera 2026-12-21, The Elec 16635, TokenPost 79303, investinglive, pages read by a helper [P]; Research-Intake titles Dec 21 and 22",
origin=["Research-Intake"],action=["VULCAN","ZHAO"],info=["SAM","HENRY","QUBE","RED","PROME"],precedence="PRIORITY",signal_type="policy",confidence=0.9,confidence_language="passage and votes read at three outlets; tool detail from one trade outlet; bill text and signature status not verified at a primary",
entities=["Export Controls Modernization Act","Nvidia","ASUS","China","SK hynix","Samsung"],cluster="AI_INFRA_CAPEX",domain="AI_CAPEX",dispatch_note="NEW_WATCH theme export controls. GPU review items 11225e4efdd5 and adf41c6f493c dispositioned here, read at source.",route_origin="Research-Intake 11:46Z collection",route_summary="Export Controls Modernization Act passed House 331-0, Senate unanimous; unsigned; HBM bonding tools targeted; ASUS pause; VULCAN, ZHAO")
card(id="SIG-W-20261222-007",
slug="Florida-Panhandle-new-flood-warning-Shoal-River-Crestview-Okaloosa-forecast-crest-8.9-ft-Dec-25-over-8.0-flood-stage-and-flood-watch-to-Dec-24-with-corridor-of-6-to-10-inches-possible-CORAL",
title="Florida Panhandle: a new NWS Flood Warning for the Shoal River near Crestview, Okaloosa County (5.1 ft Dec 21, forecast crest 8.9 ft early Fri Dec 25, flood stage 8.0), under Flood Watches through Dec 23 and 24 that warn of 2 to 5 inches of rain and a possible corridor of 6 to 10 inches with life-threatening flash flooding",
body="""# Florida Panhandle: new river flood warning, and a flood watch for Christmas week

NWS alert texts read at api.weather.gov, about 13:15Z Dec 22 [P].

| Alert | Where | Level and forecast | Impact in the text |
|---|---|---|---|
| **Flood Warning, NEW** (NWS Mobile, 8:17 PM CST Dec 21) | Shoal River near Crestview, Okaloosa County | 5.1 ft at 7:15 PM CST Dec 21; above 8.0 ft flood stage Thursday afternoon; **crest 8.9 ft early Friday Dec 25** | at 8.5 ft, water in yards on Sowel Road |
| **Flood Watch, NEW** (NWS Tallahassee, 1:28 AM EST Dec 22) | Panhandle and Big Bend: Walton to Madison and Dixie, with Tallahassee, Panama City and nearby Alabama and Georgia | late tonight to 7 PM EST Dec 24; 2 to 4 inches, "in excess of 6 to 10 inches" possible in a corridor | "life-threatening flash flooding" |
| **Flood Watch, NEW** (NWS Mobile, 11:27 PM CST Dec 21) | Escambia, Santa Rosa and Okaloosa counties | Tuesday evening to midnight CST Dec 23; 3 to 5 inches, corridor of 8 to 10 or more possible | "life-threatening flash flooding" |

**Same scan, no change:** Myakka (Sarasota) 7.1 ft and Peace River at Arcadia (DeSoto) 11.9 ft are extensions of existing warnings, both falling. The St. Johns lines are not reached: Sanford 8.27 of 9.5 ft, Astor 4.08 of 4.5, Cocoa 16.6 of 17.2 (12:15 to 12:30Z). California coastal flood warnings run to Dec 25 and 26; Orange County and San Diego County are new since Dec 21 (listing only, text not opened).

**So what:** the river warning is minor on its own. The watch is what matters: it is a forecast, not a flood, and the corridor's location is not known yet. No flash flood warning, emergency or disaster declaration was in effect in this scan. Whether a storm there would touch insured housing or a named loan is CORAL's read.

ACTION CORAL: note the watch and name any Panhandle exposure you would want checked if a flash flood warning follows. By: your next session.""",
source="api.weather.gov active alerts FL and flood_alerts.py run 2026-12-22 about 13:12Z (rc 0 on the third try; the first two failed on a read error and a timeout)",
origin=["NWS"],action=["CORAL"],info=["AEOLUS","MARCO","SHADE","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.95,confidence_language="NWS texts read whole; rainfall is a forecast",
entities=["Shoal River","Okaloosa","Florida Panhandle","NWS"],cluster="CLIMATE_MACRO",domain="CLIMATE",dispatch_note="Step 7j test (c): a new Florida warning. ROUTINE by its letter.",route_origin="flood_alerts.py (step 7j)",route_summary="New FL flood warning Shoal River (crest 8.9 ft Dec 25) and Panhandle flood watches, 6-10 in possible; CORAL")
json.dump(c,open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards2.json','w'),indent=1)
