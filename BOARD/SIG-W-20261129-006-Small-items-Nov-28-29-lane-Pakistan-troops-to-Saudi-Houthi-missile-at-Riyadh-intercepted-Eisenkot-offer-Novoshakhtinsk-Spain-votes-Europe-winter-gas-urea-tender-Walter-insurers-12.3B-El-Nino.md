---
signal_id: "SIG-W-20261129-006"
date: "2026-11-29"
timestamp: "2026-11-29T18:46:26Z"
dispatched: "2026-11-29T18:46:26Z"
source: "Research-Intake lane titles, data/2026-11-28 and data/2026-11-29 news.json"
origin: ["Research-Intake lane titles 11/27 to 11/29 (outlets named per row)"]
action: ["FALCON", "OSPREY", "HANS", "FERT", "SHADE", "AEOLUS"]
info: ["CORAL", "BRENT", "SAM", "WATT", "BROCK", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.5
confidence_language: "titles only"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "GEOPOL_ENERGY"
entities: ["Pakistan", "Saudi Arabia", "Mecca Joint Deterrence Agreement", "Houthi", "Eisenkot", "Novoshakhtinsk", "Rystad", "Spain", "NFL urea tender", "Mark Walter", "El Nino"]
word_count: 630
dispatch_note: "ROUTINE small-items fold (step 10.6). ACTION only for owners whose theme row is new; info for repeats and title-only context. Iran-cluster rows carry anchor_unverified_as_of 2026-11-23 (guards ADD#14 and the intercepted-to-struck block read). RED, PROME by BOARD diff."
event_window: "open"
anchor_unverified_as_of: "2026-11-23"
---
# Small items, Nov 28-29 lane (titles; folded by owner theme): Pakistan to send troops to Saudi Arabia after Houthi attacks (NPR); a Houthi cruise missile toward Riyadh was intercepted (Anadolu); Netanyahu offers Eisenkot the first turn as prime minister (FT); Ukraine hit the Novoshakhtinsk refinery again, Rystad says Russian runs are the lowest in decades; Spain votes today in a tight race; Europe's gas storage at a record low for the date; India NFL 1.5 Mt urea tender; Walter-linked insurer put $12.3B into Walter firms; El Nino floods kill 34 in Ecuador

# Small items, Nov 28-29 lane (titles read; not scored)

Logging is not scoring: nothing here moves a score, band or trigger. Each line is a title unless marked.

| combo | Item (outlet, date) | Read | Owner |
|---|---|---|---|
| combo:FALCON/saudi-defence | 'Pakistan to send troops to Saudi Arabia to bolster defenses following Houthi attacks' (NPR, 11/29 11:29Z); 'Mecca pact allies condemn heinous Houthi attacks on Saudi Arabia' (Al Jazeera, 11/27 22:20Z) | titles only. The 'Mecca pact' is the **Mecca Joint Deterrence Agreement (signed 2026-08-07)**; do not merge it with the September 2025 bilateral Saudi-Pakistan pact (IRAN_WAR_GUARDS ADD#14). Troop numbers, dates and basing not read | FALCON |
| combo:FALCON/houthi-saudi | 'Saudi-led coalition intercepts Houthi cruise missile fired toward capital Riyadh' (Anadolu, 11/28 04:09Z) | title only; **intercepted**, not a hit (guard: 'intercepted' becomes 'struck' in retellings) | FALCON |
| combo:FALCON/israel-politics | 'Netanyahu offers Eisenkot first turn as prime minister in grand coalition bid' (FT, 11/28 21:17Z); 'Israeli leadership rivals seek to bridge substantial differences in talks' (BBC, 11/29) | titles only; the anchor carries Eisenkot's mandate ending 12/06 | FALCON |
| combo:OSPREY/refinery-strikes | 'Ukraine Says It Hit Novoshakhtinsk Refinery in Southern Russia' (Bloomberg, 11/28 16:18Z) and four relays; 'Rystad Says Russian Refinery Runs Drop to Lowest in Decades' (Rigzone, 11/28) | titles only; Novoshakhtinsk earlier on 20261123-006 (repeat target, new strike date) | OSPREY |
| combo:HANS/spain-election | 'Spaniards vote in general election with PM Sanchez in tight race' (BBC, 11/29); 'Spain's far right edges towards power as voters go to the polls' (FT, 11/29 13:09Z) | titles; results not in at this card; not found by my BOARD search (Spain) | HANS |
| combo:HANS/europe-winter-gas | 'European gas prices stay high as storage sinks to a record low for the date' (Startup Fortune, 11/27); 'Harsh winter in Europe could drive energy prices even higher, agency boss warns' (BBC, 11/29) | titles only; HANS-T-07 (TTF) and HANS-T-08 (storage gap) are HANS's registered lines, not graded here | HANS |
| combo:FERT/urea-tender | 'India's NFL issues 1.5 million mt urea tender' (Quantum, 11/27 15:07Z) | title only; closing date and price not read; not found by my BOARD search | FERT |
| combo:SHADE/walter-insurers | 'Magic Johnson's former insurer put $12.3 billion into businesses tied to Dodgers owner Mark Walter, who is now under federal...' (11/29); 'Walter Insurers Under Federal, SEC Probe' (Wisevoter, 11/29); 'DE insurance regulator's role in scandal facing critique nationally' (Delawareonline, 11/29) | titles only; the Walter insurer probe was on 20261116-005; the **$12.3B** figure is new to the BOARD by my search, unverified | SHADE |
| combo:AEOLUS/enso | 'Ecuador's El Nino disaster has killed 34 people' (Latin Times, 11/28); 'FAO, WFP warn El Nino to worsen food insecurity in Africa, Central America' (11/29); 'Super El Nino could be about to take a dramatic turn, forecaster warns' (Independent, 11/28) | titles only; ENSO items carry CORAL info by rule | AEOLUS |
| combo:SAM/japan-fiscal | 'Japan mulling 5-yr defense spending below 60 tril. yen, U.S. unhappy' (Kyodo, 11/29) | title only | SAM |
| combo:WATT/texas-data-centers | 'Texas Races to Unfreeze 1,800 Data Center Projects as Developers Rush Permits Before New Democratic Governor Takes Office' (11/28) | title only; the governor claim is the outlet's, unverified | WATT |

**Repeats (not new):** TrendForce DRAM peak, CoreWeave's $4.5B Meta-tied loan and the PRT appeal (20261127-019); Kataib Hezbollah's Jurf al-Sakhr withdrawal (20261127-019); FinCEN cyber incident (20261127-014); Credit Acceptance settlement (20261116-005); Nagel and the ECB's hawkish October accounts (HANS holds them: STATUS, HANS-T-04 fires at 2.75% at the Dec 17 meeting); United Fidelity coverage (about 50 titles; 20261127-020, -022).

**Iran-cluster rows:** anchor last fully verified 2026-11-23; next full sweep about 11/30. The three FALCON rows are claims for FALCON to grade, not war-state facts.
