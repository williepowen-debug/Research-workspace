import json
iran={"anchor_unverified_as_of":"2026-12-14"}
c=[]
c.append(dict(
id="SIG-W-20261220-006",
slug="Houthi-drone-attack-on-Khazeen-LPG-facility-Jeddah-Dec-20-stated-by-coalition-no-damage-given-Houthis-have-not-claimed-crew-account-says-LPG-ship-Meer-Gas-destroyed-and-two-tankers-hit-at-Ras-Isa",
title="The Saudi-led coalition says a Houthi drone attacked a cooking-gas storage company in Jeddah on Sun 12/20, hours after the threat to Saudi ports; separately, a crew member says the LPG ship Meer Gas was destroyed and two tankers hit at Ras Isa",
body="""# Jeddah gas facility attacked, Sun 12/20; first crew account from Ras Isa

| Point | What is stated | Status and source |
|---|---|---|
| **Jeddah** | 'The Khazeen gas company in Jeddah was attacked by a drone launched by the Houthi terrorist militia. Authorities are immediately responding' | Coalition spokesman al-Malki, quoted by Al Jazeera via Yahoo 09:24Z; read |
| Damage, casualties | **None given.** The quoted word is 'attacked'; 'hit' and 'struck' are the outlets' words | Iran International, The Defense Post; read |
| Houthi claim | None so far, and no footage | HUM News 09:31Z; read |
| What Khazeen is | Stores and fills liquefied petroleum gas inside the kingdom; a unit of Saudi Arabia's GASCO. **Not a port, not crude, not an export terminal** | Iran International, HUM News; read |
| Next step | The coalition promises 'a firm response' | same |
| **Ras Isa, Sat 12/19** | A crew member says the LPG ship **Meer Gas** was struck by missiles and destroyed, with six or seven crew hurt, and that **two oil tankers were hit first**, one with Indian crew, some reported missing | HUM News only, one unnamed crew member; **not confirmed** |
| What the coalition says of Ras Isa | It targeted three vessels it accused of smuggling; not named | Al Jazeera; read |
| Fri 12/18 | A Houthi attack on a Jazan power station caused a fire and a brief cut | Saudi statement, Al Jazeera; read |

**Follows SIG-W-20261220-004** (the port threat). The threat was followed by an attack in the named city within a day, on a city gas site and not on the port.

**Not found, by two searches:** any hit on Jeddah or Yanbu port, or any shipping line suspending calls. That is not proof there is none.

**Action, FALCON:**
1. Does this count against your 72 hours of two-sided quiet (the D to C test)?
2. Do Meer Gas and the two unnamed tankers go on your ship-loss ledger as candidates? This is the Red Sea, not Hormuz, and the stated attacker is the Saudi side.

**BRENT (info):** nothing here shows a loading change at Yanbu (BRT-32).

**Do not merge:** Meer Gas is not Tara Gas (Hormuz, November). The Jeddah oil depot fire is March 2022.

**Limits:** Saudi, UKMTO and US Central Command primaries not read. Markets shut; no oil price since Fri 12/18.""",
source="Al Jazeera via Yahoo News 2026-12-20T09:24Z; Iran International 2026-12-20 (updated 10:07Z); HUM News English 2026-12-20 14:35 PKT; The Defense Post 2026-12-20 14:28Z; read 2026-12-20 16:01Z to 16:03Z",
origin=["WALTER sweep"],action=["FALCON"],info=["BRENT","HAWK","RED","PROME"],
precedence="PRIORITY",signal_type="event",confidence=0.8,
confidence_language="reports: the Jeddah attack is stated by the coalition and unclaimed, damage unknown; the Ras Isa ship account is one unnamed crew member",
entities=["Khazeen","GASCO","Jeddah","Houthi","Turki al-Malki","Ras Isa","Meer Gas","Saudi Arabia"],
cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",extra_fm=iran,
dispatch_note="PRIORITY leg 2: bears on FALCON's registered D to C quiet test and ship-loss ledger. Not IMMEDIATE: a domestic gas site, not a port, export terminal or crude asset; no damage stated. IRAN_WAR_GUARDS read before dispatch. Full Iran sweep due about 12/21.",
route_origin="WALTER boot sweep 12/20 midday ET",
route_summary="Coalition says Houthi drone attacked Khazeen LPG facility in Jeddah 12/20, no damage stated; crew account of Meer Gas and two tankers hit at Ras Isa"))
c.append(dict(
id="SIG-W-20261220-007",
slug="National-Australia-Bank-online-banking-outage-Dec-9-confirmed-by-the-bank-as-a-denial-of-service-attack-not-in-our-records-until-now-Home-Affairs-department-hit-Dec-20-CYPHER-row-8",
title="National Australia Bank confirmed that its online banking outage of Wed 12/9 was a denial-of-service attack; our records did not have it, and it bears on CYPHER's watch for bank outages outside Japan. Australia's Home Affairs department reports an incident on Sun 12/20",
body="""# Australian bank outage of 12/9, found late, and a new government incident

| Point | What is stated | Status and source |
|---|---|---|
| **The outage** | NAB's internet and app banking disrupted Wed 12/9 (afternoon, Australian time) by a distributed denial-of-service attack | NAB statement, quoted by ABC News 12/9; read |
| Length | 'All services were restored last night' | NAB executive, ABC 12/10; read |
| Data | No customer data or money affected, says NAB | same |
| Other banks | Two more of the big four headed off similar attacks the same day, no disruption. Not named | ABC 'understands'; read |
| Regulators | APRA, ASIC and the Australian Signals Directorate called banks, pension funds and insurers to an emergency briefing on 12/10 | ABC 12/10; read |
| Attacker, link between attacks | **Not established** | ABC 12/9 |
| **New, Sun 12/20** | Home Affairs, which runs national cyber-security, says an incident affects 'a limited number of non-core online services'; some forms taken offline | BBC 12/20 05:26Z; read |
| Wider wave | Woolworths' online services stay down until the new year and some shelves are bare; Coles, Kmart, Aldi and Australia Post also named | BBC; read |

**Why now:** this is 11 days old. A search of the BOARD and of CYPHER's files found no NAB entry.

**Action, CYPHER:** WAVE-2026-10 row 8 (loss-of-service outages outside Japan at banks or payment systems) gives 'no operator-confirmed outage outside Japan' as its healthy reading. NAB is operator-confirmed. Nothing read ties it to that wave, which is the test you applied to CSG Forte on 12/20. Please grade it and log the incident.

**What it is not:** no theft, no US bank, hours and not days. Nothing read shows spread to payments between banks.

**Limits:** NAB's own page and the regulators' notices not read.""",
source="ABC News (Australia) 2026-12-09 and 2026-12-10; BBC News 2026-12-20T05:26Z; read 2026-12-20 16:02Z to 16:04Z",
origin=["RESEARCH-INTAKE","WALTER sweep"],action=["CYPHER"],info=["LIQUID","REGINALD","RED","PROME"],
precedence="PRIORITY",signal_type="event",confidence=0.9,
confidence_language="confirmed: by the bank and the department, as quoted; attacker and any link unknown",
entities=["National-Australia-Bank","NAB","APRA","ASIC","Australian Signals Directorate","Department of Home Affairs","Woolworths","Australia Post"],
cluster="CYBER",domain="CYBER",
dispatch_note="PRIORITY leg 2: CYPHER WAVE-2026-10 row 8. Not IMMEDIATE: one bank, restored the same night, 11 days old.",
route_origin="Research-Intake 10:15Z batch title 43, then WALTER search 12/20",
route_summary="NAB 12/9 online banking outage confirmed as a denial-of-service attack, missing from records; Australia Home Affairs incident 12/20"))
c.append(dict(
id="SIG-W-20261220-008",
slug="Small-items-Dec-20-midday-Ilsky-refinery-struck-two-nights-running-China-diesel-exports-Huawei-AI-chips-HBM-limit-Bernstein-memory-peak-2027-UK-property-tax-sovereign-funds-Israel-protests-Florida-flood-unchanged",
title="Small items, Sun 12/20 midday: Ukraine says it struck the Ilsky refinery two nights running; China's diesel exports; memory-chip titles; Israel protests; Florida flood warnings unchanged",
body="""# Small items, Sun 12/20 midday

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Ilsky refinery, Krasnodar: struck on the evening of 12/18 and again overnight into 12/19**, says Ukraine's General Staff. Fire at the storage tanks by Russian open-source accounts; damage not specified. Adds a second strike to 20261219-004 row 7 | LIGA.net 12/19, read | combo:OSPREY/refinery-strikes OSPREY |
| 2 | China's diesel exports nearly trebled from a year earlier in November, but fell for a second month | IntelliNews 12/20, title only | combo:BRENT/diesel BRENT, ZHAO |
| 3 | Huawei targets 2 million AI chips in 2027; memory supply (HBM) named as the limit | shattered.io 12/20, title only | combo:VULCAN/china-chips VULCAN |
| 4 | Bernstein: memory prices projected to peak in 2027, a more cautious stance | Futu 12/20, title only | combo:VULCAN/memory-cycle VULCAN |
| 5 | A US think tank wants Samsung and SK Hynix limited to US-approved HBM buyers | BigGo Finance 12/20, title only | combo:VULCAN/export-controls VULCAN |
| 6 | Firebird: AI data-center plan in Armenia, about $8B | Global Data Center Hub 12/20, title only | combo:VULCAN/ai-buildout VULCAN |
| 7 | Sovereign wealth funds review UK property investments ahead of a new tax | FT 12/20, title only | combo:HANS/uk-property HANS, CREED |
| 8 | Dozens hurt as anti-government protests in Israel turn violent; Prime Minister Eisenkot 'will not surrender' | FT and BBC 12/20, titles only | combo:FALCON/israel-politics FALCON, HAWK |
| 9 | Florida: ten river flood warnings re-issued, no new one. Sanford 8.41 ft (line 9.5) and Astor 4.18 (4.5) at 14:30Z; Cocoa 16.67 (17.2) at 15:15Z. All below the homes lines. California: a coastal flood warning to 12/21 | flood_alerts.py 16:02Z | combo:AEOLUS/st-johns CORAL, AEOLUS |

**Repeats, not new:** 'Judge upholds NYC rent freeze' (FLG watch hit) carries a 12/17 feed date but is the **11/25 ruling**, by a search that gives the Gothamist page's date as 11/25; see 20261209-012, and 20261216-025 for the appeal. Private credit's $107 billion (20261211-011); TeraWulf (20261219-008); CoreWeave loan and Kenya's ABC Bank (20261215-003); Micron's $25B HBM plant (20261220-005).

**Coverage:** 45 headlines, all titles read, collected through 10:15Z 12/20. The collector is thin (32 search items against a median of 123), so its silence is not quiet.

**No ask.**""",
source="Research-Intake data/2026-12-20/news.json, 10:15Z collection (45 titles, all read); LIGA.net 2026-12-19; flood_alerts.py 2026-12-20T16:02Z",
origin=["RESEARCH-INTAKE","WALTER sweep"],action=[],info=["OSPREY","BRENT","ZHAO","VULCAN","HANS","CREED","FALCON","HAWK","CORAL","AEOLUS","PROME"],
precedence="ROUTINE",signal_type="event",confidence=0.65,
confidence_language="reports: each row states how it was read",
entities=["Ilsky","Huawei","Bernstein","Samsung","SK Hynix","Firebird","Eisenkot","St-Johns-River"],
cluster="MISC",domain="META",dispatch_note="WQ-622 A small-items fold.",
route_origin="Research-Intake 10:15Z batch and WALTER boot 12/20",
route_summary="9 small items: Ilsky struck twice, China diesel exports, memory titles, UK property tax, Israel protests, Florida flood unchanged"))
json.dump(c,open('cards.json','w'),indent=1,ensure_ascii=False)
