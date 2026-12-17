import json
C=[dict(id='SIG-W-20261216-028',
 slug='Khafji-tanker-named-Mulberry-US-official-says-Iran-hit-it-3-crew-missing-and-three-tankers-hit-off-Fujairah-Dec-16-Ocean-Loyalty-Plata-Singapore-Mooni-plus-bulker-Merak-Dec-15-FALCON',
 title="Gulf ships, 12/15 to 12/16: the tanker hit east of Khafji is named (Mulberry) and an unnamed US official says Iran hit it, with three crew reported missing; a security firm also reports three tankers hit by drones off Fujairah the same day, where our earlier card had only falling debris",
 body="""# Gulf ships, 12/15 to 12/16: names, one US attribution, and three more tankers off Fujairah

| Ship | What is reported | Who says so | Already on file |
|---|---|---|---|
| **Mulberry**, crude tanker, Hong Kong flag, 305,801 dwt | Hit 12/16; engine-room fire; **three crew missing**. Tracking signal off; last position Fujairah anchorage 11/24. Owner Hongki New Materials (Hong Kong), manager Bernhard Schulte | **An unnamed US official told TWZ it was struck by Iranian projectiles, 'likely' a drone.** TWZ says it 'appears to be' the UKMTO ship 96 nautical miles east of Ras Al Khafji; Maritime Executive places it there. Missing crew and owner: Marisks, via Riviera | Card 003 and VI-0146, unnamed, no attacker, crew unknown |
| **Ocean Loyalty**, crude tanker, Marshall Islands flag | Four drones about 09:30 UTC 12/16, at anchor about 12 nautical miles off Fujairah; fire at a vent valve; one crew injured. Linked to South Korea's Sinokor | Marisks, via Riviera; Maritime Executive cites 'one report' | Not found by my search |
| **Plata Singapore**, crude tanker, Liberia flag | Two drones in the same attack; bow damage; crew condition not established. Also Sinokor-linked | Marisks, via Riviera | Not found by my search |
| **Mooni**, crude tanker, Antigua and Barbuda flag | One drone 12/16 in the Fujairah ship-to-ship transfer area; fire aboard; crew condition not stated | Marisks, via Riviera | Not found by my search |
| **SS Merak**, bulk carrier, Bahamas flag | Unknown projectile about 11:00 UTC **12/15**, outbound, 17 nautical miles northeast of Khasab; sailed on | Vanguard, via Riviera | Not found by my search |

**What changes:**
- Card 003 carried Fujairah as debris with minor deck damage (UKMTO warning 249-26). Marisks reports three direct hits there. Nobody read says whether the two accounts are one event.
- The US attribution covers **Mulberry only**. The official gave none for the ships in Iraqi waters. Marisks calls Iranian involvement off Fujairah 'plausible' and **unconfirmed**.
- TWZ calls Mulberry the first known Iranian strike this far north since 11/01.

**Conflict on SUMER:** Iraq's security media office calls it a tanker loaded with Iraqi crude. Marisks says it may be one of the two product tankers hit near Basra, and Maritime Executive lists it as a 30,800 dwt product tanker. If SUMER was the 'third tanker' on 003, that tanker and the Khafji ship are two ships, not one. That is my inference; no source says it.

**Pace:** Orbital Risk Intelligence counts 15 named ships struck in Hormuz and the Gulf of Oman in the first 14 days of December, against 10 in the same days of November (Maritime Executive).

**Limits:** one unnamed official to one outlet; the three Fujairah hits trace to one security firm. UKMTO and CENTCOM pages were not opened (stopped sites). No sinking, no claim of responsibility and no halt to loading at Fujairah or Basra is reported in the three pages read. GATE 1 and GATE 2 are not claimed.

**Action:** FALCON: (1) name VI-0146 and decide whether an unnamed US official meets your attribution standard; (2) decide whether the three Fujairah tankers and SS Merak become new rows or fold into warning 249-26; (3) re-check the 'probably one ship' reading of the third tanker against SUMER.
""",
 source='twz.com 2026-12-16 15:11 ET; rivieramm.com 90907 2026-12-16 17:00Z (updated 21:16Z); maritime-executive.com 2026-12-16 13:35 ET (all three pages read 2026-12-16 20:02 to 20:03 ET)',
 origin=['WALTER own reads'],action=['FALCON'],info=['BRENT','HAWK','SAM','NEXUS','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.75,
 confidence_language='reports: ship names from one security firm through trade press; the Iranian attribution is one unnamed US official',
 cluster='IRAN_HORMUZ',domain='GEOPOL_ENERGY',
 entities=['Mulberry','Ocean Loyalty','Plata Singapore','Mooni','SS Merak','Sumer','Sinokor','Fujairah','Ras Al Khafji','Marisks','UKMTO 249-26'],
 dispatch_note='PRIORITY, leg 2 of the test: bears on FAL-11 and on open row VI-0146. Not IMMEDIATE: FALCON marks exclude tankers and no gate is met. Iran pre-dispatch guard: anchor full sweep 12/14, guard file read whole 12/16 evening, ADD#26 five discriminators applied, no ships merged.',
 route_origin='WALTER own reads',
 route_summary='Mulberry named, US official says Iran hit it, 3 missing; Marisks: three tankers hit off Fujairah 12/16; SS Merak 12/15')]
json.dump(C,open('AGENTS/WALTER/research/2026-12-16_walter-laptop/cards.json','w'),indent=1)
