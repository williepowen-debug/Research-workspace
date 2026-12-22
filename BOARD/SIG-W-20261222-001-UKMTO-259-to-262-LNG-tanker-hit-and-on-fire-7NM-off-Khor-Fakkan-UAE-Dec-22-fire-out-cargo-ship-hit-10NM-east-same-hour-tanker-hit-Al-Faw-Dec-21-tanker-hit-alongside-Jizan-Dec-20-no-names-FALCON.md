---
signal_id: "SIG-W-20261222-001"
date: "2026-12-22"
timestamp: "2026-12-22T13:14:58Z"
dispatched: "2026-12-22T13:14:58Z"
source: "UKMTO warning emails 259 (received 2026-12-22T06:13Z), 260 (07:53Z), 261 (09:02Z), 262 (11:18Z), read whole (Gmail IDs 1a29c621dcb1c418, 1a29cbe0936e6c04, 1a29cfd012b82e3b, 1a29d79f6bd5c63f) [P]; Arab News, Iran International, LNG Prime, Turkiye Today Dec 22, pages read by a helper [P]; FALCON STATUS read; vendor futures 08:13 ET"
origin: ["Gmail UKMTO"]
action: ["FALCON"]
info: ["BRENT", "HANS", "SAM", "HAWK", "CARL", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.9
confidence_language: "the four events are UKMTO's own warnings, read whole; names, cargo and attackers are not known"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "ENERGY"
entities: ["UKMTO", "Khor Fakkan", "LNG", "Al Faw", "Jizan", "Fujairah"]
word_count: 559
dispatch_note: "Iran pre-dispatch guard run: anchor full sweep 2026-12-20T22:51:53Z (under 2 days, inside 7); guards ADD#13, ADD#22, ADD#24, ADD#26, ADD#27, VESSEL SUNK, clock-collision and INTERCEPTED-to-STRUCK blocks read, all headings visited. Not FLASH: no sinking, no mine, no US naval vessel. Site stop list read before the page fetches."
event_window: "open"
---
# UKMTO 259 to 262 (read in UKMTO's own emails): an LNG tanker struck 7 NM southeast of Khor Fakkan, UAE, fire put out, crew accounted for, and a cargo ship struck 10 NM east of the same port, both logged 06:30Z Dec 22; two late reports, a tanker hit by two projectiles 32 NM southeast of Al Faw (09:45Z Dec 21) and a tanker hit alongside Jizan oil terminal (20:45Z Dec 20); no names, no sinking, no attribution

# UKMTO 259, 260, 261, 262: four ships struck; two of them off Khor Fakkan this morning, one an LNG tanker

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

**Market at dispatch (vendor):** Brent February (BZG27) 93.29 and WTI February (CLG27) 84.11 on vendor futures read 08:13 ET Dec 22 (quotes run about 10 minutes behind), against 90.61 and 81.67 for Dec 21 on the same vendor: Brent up about 3.0%. VIX 17.85, S&P 500 futures 7,370. Not settles; no cause established.

**Tradeability:** put to TERRY by the BOARD for a read; no trade is implied here.

ACTION FALCON: census 259, 260, 261 and 262 as four events, name the hulls if you can, and rule whether 261 and 262 change the Gulf of Oman leg and your Fujairah-area forecast. By: today's weekly review.
