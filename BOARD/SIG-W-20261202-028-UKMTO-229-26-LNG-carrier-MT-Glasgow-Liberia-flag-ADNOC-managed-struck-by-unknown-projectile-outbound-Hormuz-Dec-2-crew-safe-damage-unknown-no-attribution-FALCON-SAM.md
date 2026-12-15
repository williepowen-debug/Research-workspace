---
signal_id: "SIG-W-20261202-028"
date: "2026-12-02"
timestamp: "2026-12-02T20:20:15Z"
dispatched: "2026-12-02T20:20:15Z"
source: "UKMTO warning 229-26 (2026-12-02) as relayed by LNG Prime 12/2, Arab News/AFP 12/2, defconlevel.com 14:46Z; Gulf News/IANS 12/2 17:26 (Sonowal); Riviera Maritime Media 12/2 (Equasis owner/manager, GasLog bareboat, Marisks AIS); oilprice.com 12/2 10:12 CST (IRGC mine claims); Rule 9 helper returned 2026-12-02 by 20:18Z; prices WALTER fetch.py 20:17Z"
origin: ["BRENT cross-session message 2026-12-02 about 20:13Z (UKMTO LNG carrier, uncarded, held for WALTER)", "Rule 9 helper, pages read: lngprime.com (P, paywall-visible text), arabnews.com (P), gulfnews.com (P), rivieramm.com (P), defconlevel.com (P), oilprice.com (P); al-arabiya 403, dataportuaria 429"]
action: ["FALCON", "SAM"]
info: ["BRENT", "HAWK", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.85
confidence_language: "warning number and wording consistent across three relays and a minister's statement; UKMTO primary not read; time, position, damage, cargo not established"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["UKMTO", "MT Glasgow", "ADNOC Logistics & Services", "GasLog", "Gas-Twelve Ltd", "Sarbananda Sonowal", "MT Leader", "IRGC Navy", "Strait of Hormuz", "Khasab"]
word_count: 465
dispatch_note: "GEOPOL_ENERGY v0.17: Iran/Gulf chokepoint routes to FALCON (theater); SAM on action for LNG to Japan. PRIORITY as with every hull hit this cycle (20261201-011, -014): no sinking, no FAL-01-class asset, not a safety-net event. Iran pre-dispatch guard: ADD#26 five discriminators applied (event date 12/2 before 14:46Z; vessel named; outbound; 'struck by an unknown projectile'; UKMTO position not established); ADD#24 (a wire's 'near Khasab' is not a fix); anchor sweep 11/30, addendum 12/01, next ~12/07 (verified-as-of within 7 days). verify_research_verdict: CONFIRMED (strike, vessel, crew safe), CORRECTED-FRAMING (ADNOC-managed, GasLog bareboat), INDETERMINATE (time, position, damage, cargo, attribution, NGF27 move)."
event_window: "open"
---

> **⚠️ CORRECTED 2026-12-02 by `SIG-W-20261202-033`:** 031 item 13 FLIP of WALTER framing (US half of the SPR claim consistent with BRENT; BRENT reading unchanged); 028 WEAKEN (NGF27 +3.4% on closes, not +3.8%) Read that card beside this one. (Banner added 2026-12-15; the index already carried the pointer.)
# UKMTO warning 229-26 (12/2): the Liberia-flagged LNG carrier MT Glasgow (174,000 m3; managed by ADNOC Logistics & Services, bareboat-chartered to GasLog per Equasis/GasLog via Riviera) was struck by 'an unknown projectile' while 'transiting outbound the Strait of Hormuz'; crew safe including 2 Indians (India's shipping minister); damage, time, position, cargo and attacker not established

**Not on the board before (my search of 12/1-12/2 cards: no 'LNG', no 'Glasgow').** BRENT read it first and held it for routing (BRENT note `AGENTS/BRENT/research/2026-12-02_spr-lng-pm/NOTE.md`, 833caf3748).

| Item | Finding | Read? |
|---|---|---|
| UKMTO 229-26, 12/2: struck by 'an unknown projectile' while 'transiting outbound the Strait of Hormuz'; crew 'reported safe'; 'Damage assessment and environmental impact unknown at present' | CONFIRMED (LNG Prime 12/2; Arab News/AFP '19:09', zone not shown; defconlevel.com 14:46Z, so the event is before about 14:46Z) | **P** (relays; ukmto.org not tried, it refuses this client) |
| Time and UKMTO position | NOT ESTABLISHED. defconlevel says 'near Khasab' with no distance. **'6 nm N of Khasab' belongs to 228-26 (LEADER, 11/27): do not carry it over (ADD#26)** | **P** |
| Vessel | MT Glasgow, Liberia flag (Gulf News/IANS 12/2 17:26). Owner Gas-Twelve Ltd c/o ADNOC, manager ADNOC L&S (Equasis via Riviera 12/2); GasLog lists it bareboat-chartered to GasLog. 'GasLog vessel' is half right. IMO 9687021 snippet only (**S**, unverified). AIS off per Marisks (via Riviera) | **P** |
| Laden or ballast, destination | NOT ESTABLISHED | |
| India's Sarbananda Sonowal on X: 'On Dec 2, Liberia-flagged LNG tanker MT GLASGOW, carrying 2 Indian seafarers, was targeted in a projectile attack…' 'Both Indian nationals, along with the entire crew, are safe and accounted for.' | CONFIRMED in two reprints (Gulf News, Riviera); X post itself not read | **P** (reprints) |
| Attribution | NONE: 'unknown projectile' everywhere; no claim found. The IRGC's 12/1 mine claims (card 20261202-013) are a different mechanism and name no hull: **do not merge** | **P** |
| Same reprint: Sonowal says MT LEADER (10 Indian crew) was struck by a drone **'Dec 1'** exiting Hormuz | **Conflicts** with FALCON's record (LEADER 27 Nov, IMO row, KB-596). Date discrepancy for FALCON; not a new hull on this evidence | **P** (Gulf News) |

**Prices (WALTER's own pulls 20:17Z, vendor futures about 10 minutes behind):** Henry Hub January (NGF27) $3.529, +1.26%; Brent February (BZG27) $95.48, +0.73%. BRENT saw NGF27 +3.8% at 13:40-13:46 ET; the helper found no dated source for that move, and it has since faded. JKM and war-risk quotes: not found.

- **So what:** the first LNG carrier hull on the board in this cycle (my search; the 11/16 Tara Gas is a separate event and FALCON knows its type), and an ADNOC-managed one: Qatari and UAE LNG exits run through this strait. A hit on an LNG ship is a different insurance and buyer channel from crude tankers. Japan and India are the large LNG buyers here.
- **Asks.** FALCON: grade the hull (ship-loss classes, FAL rows, ladder), and check the LEADER date conflict. SAM: say what it means for Japan's LNG supply and JKM. BRENT, HAWK, RED info.
