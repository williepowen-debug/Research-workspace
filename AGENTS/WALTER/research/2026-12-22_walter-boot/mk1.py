import json,os
P="Brent February (BZG27) 93.29 and WTI February (CLG27) 84.11 on vendor futures read 08:13 ET Dec 22 (quotes run about 10 minutes behind), against 90.61 and 81.67 for Dec 21 on the same vendor: Brent up about 3.0%. VIX 17.85, S&P 500 futures 7,370. Not settles; no cause established."
G="Iran pre-dispatch guard run: anchor full sweep 2026-12-20T22:51:53Z (under 2 days, inside 7); guards ADD#13, ADD#22, ADD#24, ADD#26, ADD#27, VESSEL SUNK, clock-collision and INTERCEPTED-to-STRUCK blocks read, all headings visited. Not FLASH: no sinking, no mine, no US naval vessel. Site stop list read before the page fetches."
c=[]
c.append(dict(id="SIG-W-20261222-001",
slug="UKMTO-259-to-262-LNG-tanker-hit-and-on-fire-7NM-off-Khor-Fakkan-UAE-Dec-22-fire-out-cargo-ship-hit-10NM-east-same-hour-tanker-hit-Al-Faw-Dec-21-tanker-hit-alongside-Jizan-Dec-20-no-names-FALCON",
title="UKMTO 259 to 262 (read in UKMTO's own emails): an LNG tanker struck 7 NM southeast of Khor Fakkan, UAE, fire put out, crew accounted for, and a cargo ship struck 10 NM east of the same port, both logged 06:30Z Dec 22; two late reports, a tanker hit by two projectiles 32 NM southeast of Al Faw (09:45Z Dec 21) and a tanker hit alongside Jizan oil terminal (20:45Z Dec 20); no names, no sinking, no attribution",
body=f"""# UKMTO 259, 260, 261, 262: four ships struck; two of them off Khor Fakkan this morning, one an LNG tanker

**Read whole at the issuer [P]:** UKMTO warning emails to Will's mailbox (step 7k), read by WALTER 2026-12-22 about 13:11Z. Four separate events (guards ADD#26); none is merged with another or with an earlier warning.

| Warning | Event time (UTC) | Position (UKMTO) | Vessel | What UKMTO says | Source of report |
|---|---|---|---|---|---|
| 261 | Dec 22, 06:30Z | 7 NM southeast of Khor Fakkan, UAE | **LNG tanker**, not named | struck by an unknown projectile "on the port side resulting in a fire which has since been extinguished"; all crew accounted for; damage and environmental impact unknown | company security officer |
| 262 | Dec 22, 06:30Z | 10 NM east of Khor Fakkan, UAE | cargo ship, not named | "struck by an unknown projectile"; crew safe; no environmental impact reported | Master |
| 259 (time-late) | Dec 21, 09:45Z | 32 NM southeast of Al Faw, Iraq | tanker, not named | struck on the starboard side "by two unknown projectiles"; no casualties; no environmental impact at time of report | Master |
| 260 (time-late) | Dec 20, 20:45Z | "35NM northwest of Jizan", and "alongside Jizan oil terminal" | tanker, not named | struck by an unknown projectile while alongside; damage unknown | Master |

**Relays checked [P]:** Arab News (Reuters copy), Iran International, LNG Prime and Turkiye Today, all Dec 22, add no ship name, flag, owner or cargo state for the LNG tanker and no attacker.

**Discriminate, do not merge:**
- 261 and 262 carry the same logged time but differ in position, ship type and reporter: two ships.
- 260 may be the tanker side of the Dec 20 Jizan berth hit that Saudi Arabia confirmed (card 20261221-002). Same port and day; UKMTO does not link them, and neither do I.
- 259 is Dec 21. It is not UKMTO 255 (Dec 20, 22.5 NM south of Al Faw) and not today's Basra hits (card 20261222-002).

**Why it matters:** Khor Fakkan lies outside the Strait, next to Fujairah, where ships wait and where crude that bypasses Hormuz loads. With 258 off Sohar on Dec 21, that is three strikes on the Gulf of Oman side in under 24 hours. A gas carrier hit there also bears on LNG supply. No loading halt at Fujairah or Khor Fakkan is reported in what I read.

**Gates:** no sinking, no mine on a hull, no US naval vessel; GATE 2 untouched. FALCON's own forward view had "Fujairah-area tanker hit" at 75% to Dec 25; whether 261 meets it is FALCON's call.

**Market at dispatch (vendor):** {P}

**Tradeability:** put to TERRY by the BOARD for a read; no trade is implied here.

ACTION FALCON: census 259, 260, 261 and 262 as four events, name the hulls if you can, and rule whether 261 and 262 change the Gulf of Oman leg and your Fujairah-area forecast. By: today's weekly review.""",
source="UKMTO warning emails 259 (received 2026-12-22T06:13Z), 260 (07:53Z), 261 (09:02Z), 262 (11:18Z), read whole (Gmail IDs 1a29c621dcb1c418, 1a29cbe0936e6c04, 1a29cfd012b82e3b, 1a29d79f6bd5c63f) [P]; Arab News, Iran International, LNG Prime, Turkiye Today Dec 22, pages read by a helper [P]; FALCON STATUS read; vendor futures 08:13 ET",
origin=["Gmail UKMTO"],action=["FALCON"],info=["BRENT","HANS","SAM","HAWK","CARL","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.9,
confidence_language="the four events are UKMTO's own warnings, read whole; names, cargo and attackers are not known",
entities=["UKMTO","Khor Fakkan","LNG","Al Faw","Jizan","Fujairah"],cluster="IRAN_HORMUZ",domain="ENERGY",dispatch_note=G,route_origin="Gmail UKMTO (step 7k)",
route_summary="UKMTO 259-262: LNG tanker and cargo ship struck off Khor Fakkan Dec 22; tanker off Al Faw Dec 21; tanker alongside Jizan Dec 20; no names; FALCON census"))
c.append(dict(id="SIG-W-20261222-002",
slug="Basra-Dec-22-two-tankers-attacked-near-Basra-Oil-Terminal-Trident-9-and-Ophelia-I-drone-fire-out-no-injuries-ship-to-ship-transfers-suspended-per-security-source-no-word-on-crude-exports-FALCON-BRENT",
title="Basra, Dec 22: Iraq's military says a drone hit the tanker Trident 9 in Iraqi waters, possible unexploded ordnance near its pump room; a security source says a drone also hit Ophelia I about 10:30 Baghdad time, fire out, no crew hurt, and ship-to-ship transfers near the Basra Oil Terminal are suspended as a precaution (Shafaq, Iran International, pages read); no word found on crude exports from the ministry, SOMO or the Basra Oil Company",
body=f"""# Basra, Dec 22: two tankers attacked near the Basra Oil Terminal; ship-to-ship transfers suspended

| Fact | Who says it | Read |
|---|---|---|
| A drone targeted **MT Trident 9** in Iraqi territorial waters, starboard side of the bridge; possible unexploded ordnance near the pump room; investigation under way | Iraq's military | Iran International live blog, 12:38Z Dec 22 [P] |
| "An oil tanker in Basra port was targeted by an unknown projectile"; ship not named, no damage or casualty detail | Lt. Gen. Saad Maan, Security Media Cell, to INA | Turkiye Today, 12:58 GMT+3 Dec 22 [P] |
| A drone struck **MT Ophelia I** "at around 10:30 a.m. Baghdad time" (07:30Z); fire at the rear of the crew accommodation, put out; no crew injured. Trident 9 "sustained material damage" | security sources, unnamed | Shafaq News, 11:31Z Dec 22 [P] |
| **Ship-to-ship transfers suspended as a precaution**; no group claims the attacks | same security sources | Shafaq News [P] |

**Three states, kept apart (guards ADD#24):**
- ATTACKED: yes; official for Trident 9, a security source for Ophelia I.
- DAMAGED: "material damage" to Trident 9 and a fire on Ophelia I, per the security source only.
- SHUT: the ship-to-ship area only, per the same source. **Nothing I read says crude loading at the terminals or exports stopped.** No statement from the Oil Ministry, SOMO or the Basra Oil Company was found by my search. Do not write "Basra exports halted".

**Conflicts left open:** Shafaq puts the attack "near the Basra Oil Terminal", the Security Media Cell says "Basra port". Whether the unnamed ship in Maan's statement is Trident 9 is not stated. Ophelia I is probably the OPHELIA1 that took debris on Dec 20 (card 20261220-020), which would make it hit twice in three days; not confirmed. Neither ship is shown to be UKMTO 259 (Dec 21, 32 NM off Al Faw; card 20261222-001).

**Why it matters:** the ship-to-ship area has now been attacked on Dec 16, Dec 20 and Dec 22. On Dec 20 to 21 the Basra Oil Company denied any stop to exports (card 20261221-007). A stop at the crude terminals would be a different order of event: Iraq's southern exports have no large alternative route.

**Gates:** no sinking, no mine, no US naval vessel. FALCON's own forward view had "another ship hit in Iraqi waters" at 40% and "a brief Basra stop" at 12%, both to Dec 22: FALCON grades them.

**Market at dispatch (vendor):** {P}

ACTION FALCON: census Trident 9 and Ophelia I (Dec 22), keep them apart from UKMTO 255 and 259, and grade your two forecasts that end today. By: today's weekly review.

ACTION BRENT: establish from the operator, SOMO or the ministry whether crude loading is affected, or only the ship-to-ship area, and for how long. By: your 14:42 ET session today.""",
source="Shafaq News 2026-12-22T11:31Z, Iran International live blog 12:38Z, Turkiye Today 12:58 GMT+3, pages read by a helper [P]; cards 20261220-020, 20261221-007, FALCON and BRENT STATUS read; vendor futures 08:13 ET",
origin=["Research-Intake"],action=["FALCON","BRENT"],info=["HAWK","SAM","CARL","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.75,
confidence_language="Trident 9 is official via one relay; Ophelia I, the damage and the ship-to-ship suspension are unnamed security sources at one outlet",
entities=["Trident 9","Ophelia I","Basra","Basra Oil Terminal","Iraq","SOMO"],cluster="IRAN_HORMUZ",domain="ENERGY",dispatch_note=G,route_origin="Research-Intake 11:46Z collection",
route_summary="Basra Dec 22: Trident 9 and Ophelia I hit by drones; ship-to-ship transfers suspended per a security source; crude export status unknown; FALCON, BRENT"))
c.append(dict(id="SIG-W-20261222-003",
slug="IRGC-says-it-fired-missiles-at-US-Patriot-site-Ali-Al-Salem-Kuwait-Dec-22-Kuwait-reports-interceptions-and-condemns-no-damage-confirmed-US-officials-say-US-struck-vehicle-in-Dhi-Qar-Iraq-Dec-21-four-dead-FALCON",
title="IRGC says it fired surface-to-surface missiles at a US Patriot site at Ali Al Salem air base, Kuwait (Dec 22), answering what it calls a failed US attack at Jask; Kuwait's military reports interceptions and its Foreign Ministry condemns Iran; no hit, damage or casualty confirmed and no US statement found. Separately, US officials cited by Axios and Al-Monitor say US forces struck a vehicle in Dhi Qar, Iraq, on Dec 21, killing three Iranians and a Kataib Hezbollah commander (relayed)",
body=f"""# Iran fires at Ali Al Salem, Kuwait; a US strike in southern Iraq the day before

**1. Kuwait, Dec 22.** Al Jazeera, published 22 Dec 2026, page read by a helper [P]:
- IRGC: it "fired surface-to-surface missiles at the Patriot site at Ali Al Salem airbase", in retaliation for "a failed US attack on positions in Jask in southern Iran".
- Kuwait's military: its air defences confronted "hostile missile and drone attacks"; the explosions heard were interceptions. Sirens sounded nationwide (KUNA).
- Kuwait's Foreign Ministry: "strongest condemnation and denunciation of the repeated, illicit Iranian aggressions".
- **Not established:** that anything was hit, any damage, any casualty, any US word. The Jask strike rests on the IRGC alone.
- Timing conflict: Iran International ties Kuwait's military statement to Monday and the attacks to early Tuesday.

**2. Iraq, Dec 21.** Iran International, 19:32Z Dec 21, updated Dec 22 [P]: an airstrike hit a vehicle on the Baghdad to Basra highway at al-Batha, Dhi Qar, killing four: three Iranians (confirmed by Iran's consul general in Basra) and, per AFP's sources, a Kataib Hezbollah commander.
- **US role:** Axios and Al-Monitor cite US officials saying American forces did it; both relayed, pages not read. CENTCOM declined to comment. Iran's Foreign Ministry and Badr's leader blame Washington.
- The group denied that its secretary-general was killed.

**Guards applied:** the IRGC has re-claimed this base before (Dec 14, card 20261214-002, where a US official called a related claim false), so the hit is CLAIM-ONLY. "Intercepted" must not become "struck". There is no ceasefire to break; do not use the word.

**Why it matters:** this is a direct US-Iran exchange across two countries in about a day, on the same morning as the ship strikes on cards 001 and 002. The Dec 20 full sweep recorded no US strike on Iran in its window. If US officials' account of Dhi Qar holds, US forces are again killing Iranian personnel, on Iraqi soil, next to the Basra export system.

**Gates:** an air base is not a US naval vessel; no FLASH line is met. Kuwait is one of FALCON's Gulf-ally states, but an air base is not a production asset.

**Market at dispatch (vendor):** {P}

ACTION FALCON: rule on both events, including whether the Dhi Qar strike or the claimed Jask attack counts toward FAL-09 (sustained US campaign) or resets the two-sided-quiet clock. By: today's weekly review.""",
source="Al Jazeera 2026-12-22 (irans-irgc-says-it-hits-us-patriot-missile-site-at-kuwait-military), Iran International 202612211687 and live blog, Shafaq 12:37Z Dec 22, pages read by a helper [P]; Axios and Al-Monitor relayed only; IRAN_WAR anchor and guards read; FALCON STATUS read; vendor futures 08:13 ET",
origin=["Research-Intake"],action=["FALCON"],info=["HAWK","BRENT","SAM","CARL","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.75,
confidence_language="the exchange is confirmed by Kuwait; the hit is an IRGC claim; US responsibility for Dhi Qar is unnamed US officials, relayed",
entities=["IRGC","Ali Al Salem","Kuwait","Patriot","Jask","Kataib Hezbollah","Dhi Qar"],cluster="IRAN_HORMUZ",domain="GEOPOLITICAL",dispatch_note=G,route_origin="Research-Intake 11:46Z collection",
route_summary="IRGC missiles at Ali Al Salem, Kuwait Dec 22 (intercepted per Kuwait, hit claim only); US officials say US struck vehicle in Dhi Qar Dec 21, 4 dead; FALCON"))
json.dump(c,open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards.json','w'),indent=1)
