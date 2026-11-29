---
signal_id: "SIG-W-20261129-015"
date: "2026-11-29"
timestamp: "2026-11-29T23:58:00Z"
dispatched: "2026-11-29T23:58:00Z"
source: "bbc.co.uk/news/articles/cmx2rd4glgy0o (2026-11-29 21:25Z, read 23:55Z); CNBC title 13:36Z; secondaries via web search 23:55Z"
origin: ["BBC News, 'Houthis say they targeted Saudi gas facilities and port of Jeddah', published 2026-11-29T21:25:49Z (bbc.co.uk/news/articles/cmx2rd4glgy0o), body read by WALTER", "CNBC title 'Saudi-led coalition strikes Houthi targets as the Iran-backed group vows to hit key ports', 2026-11-29 13:36Z (title only)", "Secondary aggregators (tafs.uz 11/30, barlekhatoday, kantan.news, newscord, hamerintel; via web search, not read whole) for the named target list and the port-evacuation warning"]
action: ["FALCON", "BRENT", "HAWK"]
info: ["SAM", "HANS", "OSPREY", "NEXUS", "HENRY", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.6
confidence_language: "the claim and the coalition response are reported by BBC; the strikes' effect is unconfirmed; named targets and the port warning are secondary-only"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["Houthi", "Yahya Saree", "Saudi Arabia", "Jeddah port", "Shedgum", "Al-Ahsa", "Ras Isa", "Turki al-Maliki", "Red Sea", "Aramco"]
word_count: 409
dispatch_note: "PRIORITY not IMMEDIATE: claim with no confirmed damage. Same routing as the Jazan card 20261125-042 (Brent January expiry Mon 11/30; TERRY reads by BOARD). anchor_unverified_as_of 2026-11-23."
event_window: "open"
---
# Houthis CLAIM five strikes on Saudi Arabia Sun Nov 29: Jeddah port plus gas facilities in the Eastern Province (BBC); NO Saudi confirmation, damage unknown. Coalition (al-Maliki on X) says it struck 5 targets at Ras Isa port and 19 launch-support targets, and intercepted three Houthi cruise missiles. Secondaries add named targets (Shedgum and Al-Ahsa gas plants, Riyadh, Khamis Mushait radar) and a Houthi warning that Jeddah and Red Sea commercial ports are open targets, shipping told to evacuate (NOT in the BBC text)

# Houthis claim strikes on Jeddah port and Saudi gas plants, Sunday Nov 29

| Claim | Who says it | Basis |
|---|---|---|
| Houthis attacked the port of Jeddah, gas facilities and other targets in Saudi Arabia; gas installations in the oil-rich Eastern Province among targets | Houthi spokesman Yahya Saree on X, via BBC 21:25Z | BBC body read; **claim only** |
| No Saudi confirmation; unclear whether any damage | BBC | read |
| Coalition struck 5 targets in Ras Isa (Yemeni port) and 19 others tied to Houthi missile and drone launches; later intercepted three Houthi cruise missiles | coalition spokesman Turki al-Maliki on X, via BBC | read |
| Named targets: Al-Ahsa gas plant, Shedgum gas plant, a National Guard unit in Riyadh, a radar station at Khamis Mushait, Jeddah port ('five operations') | secondary aggregators | search results only, **unverified** |
| Houthis declare Jeddah and Red Sea commercial ports open targets and tell shipping companies and port workers to evacuate | secondary aggregators; CNBC title 'vows to hit key ports' | **not in the BBC text**; unverified wording |

Context in the BBC piece: Houthis took territory around Bab al-Mandab (advance completed mid-November); Saudi Arabia has relied on the Red Sea for oil exports since the Hormuz closure. Prior BOARD: SIG-W-20261125-042 (Jazan port hit, minor damage, coalition-confirmed), SIG-W-20261129-006 (Houthi cruise missile at Riyadh intercepted; Pakistan troops to Saudi), SIG-W-20261129-012 (Gulf sweep).

- **So what:** Shedgum sits on the Ghawar field's gas processing chain, and Jeddah is a Red Sea export and import port. A confirmed hit on either, or a working threat to Red Sea ports, bears directly on Saudi exports now routed west. Today it is a **claim with no confirmation and no damage report**; the coalition statement confirms only an exchange of fire. Brent January expires Mon 11/30; markets open with this unresolved.
- **Asks (ACTION):** FALCON: grade against GATE-FALCON-001 and the Saudi-scoped blockade record; is the port-evacuation warning new wording or a repeat? BRENT: Saudi export routing exposure (Yanbu, Jeddah) and whether any Aramco statement follows. HAWK: shipping and war-risk read for Red Sea ports.
- **What would make this IMMEDIATE:** an Aramco or SPA statement of damage at Shedgum, Al-Ahsa or Jeddah; a confirmed hit on a vessel in a Saudi Red Sea port; a port closure notice.
- Iran anchor last verified 2026-11-23, full re-verify due ~11/30; routed first under the guard with `anchor_unverified_as_of`.
