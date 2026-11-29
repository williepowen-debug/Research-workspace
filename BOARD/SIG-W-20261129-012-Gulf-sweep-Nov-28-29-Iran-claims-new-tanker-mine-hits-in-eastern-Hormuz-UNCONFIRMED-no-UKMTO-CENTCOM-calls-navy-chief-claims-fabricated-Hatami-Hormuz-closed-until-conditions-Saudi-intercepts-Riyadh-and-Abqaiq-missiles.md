---
signal_id: "SIG-W-20261129-012"
date: "2026-11-29"
timestamp: "2026-11-29T19:41:16Z"
dispatched: "2026-11-29T19:41:16Z"
source: "Helper-read pages: cnbc.com 2026/11/29 saudi-houthi-ras-isa-jeddah-hormuz-tanker; abcnews.com iran live updates; tasnimnews.ir 2026/11/29 3760672; arabnews.com 3014443; english.news.cn 20261129; bradentongazette.com; houseofsaud.com; world-today-news.com; businessupturn.com; jpost 915628; newarab.com; middleeasteye.net; aljazeera.com liveblog 2026/11/29 (summary only)"
origin: ["Tasnim and Mehr relaying Iran's Army Navy (Artesh), 11/28 claim (via houseofsaud.com, world-today-news.com, ABC live page; read by helper)", "IRGC Navy social posts early 11/29 (via ABC News live updates, read by helper)", "CENTCOM on X 11/28, quoted by CNBC and Bradenton Herald/AP (primary X post not read)", "Tasnim 2026-11-29 10:44, Hatami Navy Day message (read by helper)", "Saudi-led coalition spokesman al-Maliki via Arab News and Xinhua 11/29 (read by helper); SPA headline only", "CNBC 2026-11-29 (read by helper)"]
action: ["FALCON"]
info: ["BRENT", "HAWK", "SAM", "CARL", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "pattern-match"
confidence: 0.75
confidence_language: "claims labelled; statements confirmed as quoted"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["Strait of Hormuz", "IRGC Navy", "Artesh Navy", "Tasnim", "CENTCOM", "Shahram Irani", "Amir Hatami", "USS Abraham Lincoln", "Houthi", "Abqaiq", "Riyadh", "Jeddah", "Ras Isa", "Saada"]
word_count: 644
dispatch_note: "PRIORITY Iran-cluster sweep: claims of new mine hits are unconfirmed (no UKMTO, no CENTCOM response), so not IMMEDIATE; a confirmed named-hull mine detonation would be. FALCON action (theater owner, live in PROME's wave 2). BRENT, HAWK, SAM info (ROUTING_TABLE GEOPOL_ENERGY); CARL info (Iran-cluster override). TERRY by BOARD. Iran pre-dispatch guard: inventory plus the mine, intercepted-to-struck and ADD#14 blocks read; anchor_unverified_as_of 2026-11-23."
event_window: "open"
anchor_unverified_as_of: "2026-11-23"
---
# Gulf sweep Nov 28-29: Iran claims NEW tanker mine hits in the eastern Strait of Hormuz (Army Navy: one of three tankers in a 'prohibited area' hit a mine and caught fire about 23:00 local Sat 11/28; IRGC: two more hit mines early Sun 11/29, one north of Khasab) — vessels unnamed, no UKMTO advisory found, no CENTCOM response to the mine claims: IRANIAN CLAIM ONLY. CENTCOM 11/28 called the navy chief's other claims (Lincoln hit, US tolls) 'fabricated'. Hatami 11/28: Hormuz 'will remain closed until Iran's conditions are fulfilled'. Saudi coalition intercepted missiles at Riyadh and Al-Ahsa/Abqaiq; no Saudi port or energy site reported hit since 11/27

# Gulf sweep, 28 to 29 November 2026 (helper read pages; claims labelled)

| # | Item | Source and date | Status |
|---|---|---|---|
| 1 | Iran's **Army Navy (Artesh, not IRGC)**: about 23:00 local Sat 11/28, three tankers with tracking off entered a 'prohibited area' in the eastern Strait of Hormuz; one hit a mine and caught fire, two turned back | Tasnim, Mehr relays | **IRANIAN CLAIM ONLY**: no name, IMO, flag or position; no casualties stated |
| 2 | **IRGC Navy**: two more tankers hit mines early Sun 11/29, one north of Khasab in the southern channel (said to be a VLCC, explosion), one leaving the eastern strait (fire) | IRGC social posts via ABC (06:03 EST 11/29) | **IRANIAN CLAIM ONLY**; Reuters and APA.az call the claims unverified |
| 3 | Independent signs | ABC runs a Copernicus/Reuters satellite image dated 11/28 of a ship on fire off Oman, not tied to either claim; Al Jazeera page summary cites JMIC: 17 tankers struck since 11/1 | not linked to 1 or 2; **no UKMTO advisory for 11/28-29 found** (ukmto.org and centcom.mil refused this machine, HTTP 403) |
| 4 | CENTCOM, Sat 11/28 on X: 'Iran no longer has a navy. The entire situation the Iranian military commander described is another fabricated lie.' and 'While U.S. forces and regional partners do control the Strait of Hormuz, there is no toll for passing ships.' Answering Navy chief Shahram Irani's 11/27 claims (Iran retook two tankers the US 'stole'; hit the USS Abraham Lincoln on 2/28; a $2.5M passage fee) | CNBC, AP via Bradenton Herald | **CONFIRMED** as quoted; CENTCOM denied a US seizure of Iranian tankers, not an Iranian seizure; it said nothing on items 1 and 2 |
| 5 | Army commander Maj. Gen. Amir Hatami, Navy Day message 11/28: 'The Strait of Hormuz will remain closed until Iran's conditions are fulfilled.' | Tasnim 11/29 10:44 | **CONFIRMED, fresh statement**; the same line was said by others 8/11 and 8/26; attribute to Hatami 11/28 |
| 6 | Saudi-led coalition (al-Maliki): 11/28 four ballistic and one cruise missile **intercepted** (south, Al-Shuqaiq, Riyadh province); about 02:30 11/29 one ballistic missile at Riyadh and one at Al-Ahsa/Abqaiq **intercepted**, debris, no casualties; coalition struck a missile launch platform in Saada used against Jazan (strike date 11/28 evening or 11/29, sources differ); civilians told to leave Ras Isa (a Houthi-held Yemeni port) | Arab News, Xinhua, CNBC, Business Upturn | **CONFIRMED** as coalition statements; Houthi spokesman Saree: 'the port of Jeddah and all enemy Saudi ports along the Red Sea coast will be targeted' (a THREAT) |
| 7 | Saudi ports and energy sites | | **No hit reported from 11/27 on**; last: Jazan refinery 11/26 (one dead, card 1126), Jazan port 11/25 (minor) |

**Guards applied (IRAN_WAR_GUARDS):** a Tasnim or IRGC mine claim does not fire GATE 2 or a FALCON rung on relay; several outlets relaying one Iranian channel is not corroboration; earlier IRGC mine claims (11/24, 11/25: cards 20261125-002, 20261126-008) and UKMTO 'projectile' events near Khasab (11/20, 11/21) are different events: do not merge; Abqaiq was **intercepted**, not struck ('intercepted becomes struck' in retellings).

- **So what:** the war-state reading is unchanged by confirmed facts: no confirmed mine detonation, no Saudi energy asset hit since 11/26, Iran restating closure. What is new is the tempo of Iranian mine CLAIMS (three in two nights) and Houthi fire at Riyadh and the Abqaiq area. FALCON grades; the anchor's ladder item 2 (a CONFIRMED mine detonation on a hull) is the line to watch; a named hull with a UKMTO or owner confirmation would be IMMEDIATE.
- **Anchor:** last full sweep 11/23; the next full sweep is due about 11/30. This card carries anchor_unverified_as_of 2026-11-23.
- **Tape:** oil futures reopen 18:00 ET tonight; Brent January expires Monday.
