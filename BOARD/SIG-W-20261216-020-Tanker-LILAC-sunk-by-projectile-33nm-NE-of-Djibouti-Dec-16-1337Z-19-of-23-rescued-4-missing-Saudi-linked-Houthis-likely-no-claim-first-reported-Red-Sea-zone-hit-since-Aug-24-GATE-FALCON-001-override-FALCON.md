---
signal_id: "SIG-W-20261216-020"
date: "2026-12-16"
timestamp: "2026-12-16T21:54:28Z"
dispatched: "2026-12-16T21:54:28Z"
source: "gcaptain.com tanker-sinks-after-attack-off-djibouti; maritime-executive.com tanker-sinks-after-attack-in-the-red-sea; gulfnews.com (AFP) 1.500786608; arabnews.pk 3010209; aa.com.tr 4160841 and 4161966; all read 2026-12-16 16:51 to 16:54 ET; yfinance 16:52 ET"
origin: ["WALTER evening sweep"]
action: ["FALCON"]
info: ["BRENT", "HAWK", "SAM", "OSPREY", "NEXUS", "RED", "PROME"]
precedence: "IMMEDIATE"
signal_type: "event"
confidence: 0.9
confidence_language: "confirmed by UKMTO as relayed: a tanker was sunk; reports: ship name, owner and crew count; assessed: Houthi attribution, by one security firm"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["LILAC", "IMO 9411721", "Bakri Group", "Houthis", "Djibouti", "Bab el-Mandeb", "UKMTO 250-26", "Vanguard", "Jazan", "GATE-FALCON-001"]
word_count: 615
dispatch_note: "IMMEDIATE: ship sunk in the zone of GATE-FALCON-001, whose letter says review immediately on a hull attacked there. Iran pre-dispatch guard: anchor full sweep 12/14; guard file read WHOLE 12/16; wrong-sea rule and ADD#26 discriminators applied; GATE 1 and GATE 2 not claimed."
event_window: "open"
---
> ⚠️ **CORRECTED 2026-12-20 → `SIG-W-20261220-019`:** the tanker did NOT sink. UKMTO 250-26 Update 001 (issued 12/17): "the Tanker has not sunk. The vessel remains on fire and 4 crew members reported as missing." The attack holds.
# A tanker was sunk by a projectile 33 nautical miles northeast of Djibouti at 13:37 UTC on Wed 12/16; 19 of 23 crew rescued, four missing. A security firm says the Houthis are the likely attacker; nobody has claimed it. This bears on the event override of GATE-FALCON-001

> **UPDATE, 19:06 ET 12/16 (additive; from FALCON's packet of 17:05 ET, commit ad0ab3177f):** FALCON graded the GATE-FALCON-001 event override TRIGGERED for review, with the attacker NOT established; FALCON's ship losses go 7 to 8. Two facts here are in conflict with other sources: **crew** (this card: Vanguard, 23 aboard, 4 missing; Djibouti's state agency: 26 aboard, 7 missing) and **owner** (this card: Bakri Group, Maritime Executive; Lloyd's List via House of Saud: Tarazona Shipping, Panama, operator Red Sea Marine Services, Dubai). Djibouti's presidency says the cause of the fire is unknown and will be investigated. Neither conflict is settled.

# Tanker sunk near the Bab el-Mandeb strait, Wed 12/16

| Item | What is stated | Source and standing |
|---|---|---|
| **The loss** | Tanker struck by an unidentified projectile 33 nautical miles NE of Djibouti, 'resulting in multiple casualties and the tanker being sunk'. Incident time 13:37 UTC 12/16 | UKMTO Warning 250-26, relayed by gCaptain, AFP (Gulf News) and Maritime Executive, pages read. ukmto.org is a stopped site, not opened |
| **Ship** | LILAC, IMO 9411721, Dominica flag, oil and chemical tanker, about 7,500 dwt, built 2009. Owner given as the **Saudi Bakri Group** | Vanguard (security firm); Maritime Executive for IMO and owner. UKMTO names no ship |
| **Crew** | 23 aboard: 19 rescued by a sailing yacht that saw the attack, 4 missing, 2 injured with burns. No confirmed deaths | Vanguard, via AFP and Maritime Executive |
| **Cargo** | Probably empty: had unloaded oil at Djibouti that morning and was bound for Fujairah | statement attributed to Djibouti's president, Maritime Executive |
| **Attacker** | 'Likely' the Houthis | Vanguard to AFP. **No claim of responsibility and no official attribution found by 16:53 ET** |
| **Last one before this** | No corroborated attack on merchant shipping in the Red Sea since 8/24 (the Saudi tanker AMZAN, off Yanbu) | Joint Maritime Information Center assessment of 12/10, via gCaptain |

**Which sea:** the western Gulf of Aden, at the approach to Bab el-Mandeb. It is **not** Hormuz, so GATE 2 (a Hormuz test) is not touched. Do not add it to today's Basra, Khafji or Fujairah incidents (20261216-003); no source links them.

**Why it matters:** Saudi Arabia has been sending crude out through the Red Sea to avoid Hormuz. An attack here is on that second route, after almost four months without one. WALTER found no statement of rerouting, a Saudi loading stop or a change in insurance terms since the attack; that is early, not reassuring.

**The gate (letter: PROME/GATES.tsv, FALCON's FRESH_LEG_BASELINE.md):** GATE-FALCON-001 says review immediately on any Bab-theater enforcement event, and its examples include 'a hull attacked in the zone'. FALCON's 12/16 11:50 ET status reads override NOT TRIGGERED, no attack found 12/15 to 12/16; that pre-dates these reports. On October 7 an **unclaimed** near miss with no hull hit did not trigger it. Here a hull was hit and sunk, but the attacker is still unnamed officially. FALCON grades it.

**Also today, same theater:** the Saudi-led coalition says a Houthi projectile targeted a power plant in **Jazan province**. Reports conflict: 'struck' (Anadolu) against intercepted and destroyed (Arab News, per a search summary; page not read). Not the Farasan Island plant attack of about 12/06. US embassies in Saudi Arabia, Kuwait and Bahrain issued new security alerts on Houthi and Iranian threats (Anadolu, read); similar alerts went out earlier this month (20261202-027).

**Iran's mine claim, Wed 12/16:** Iran's army says a tanker in a 'prohibited zone' east of Hormuz hit a mine, caught fire and cannot move (Fars, via Anadolu, read). **Claim only**: no ship named, no neutral confirmation. Central Command called earlier claims of this kind false. No gate claimed.

**Market:** Brent February 86.47, up 4.0% on the day; WTI January 78.73, up 3.5% (vendor, about 16:50 ET). The sinking was at 08:37 ET, but WALTER did not establish what drove the rise.

**Action, FALCON:** (1) grade the GATE-FALCON-001 event override on this hull; (2) if it is attributed to the Houthis, say whether it also meets the 'enforcement act on a hull' condition in leg 2's exclusion clause; (3) hull row, and whether confirmed losses go from 7 to 8. **Info, BRENT:** watch Yanbu loadings and tanker routing. **HAWK:** embassy alerts.
