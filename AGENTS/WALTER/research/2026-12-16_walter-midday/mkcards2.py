import json
c=dict(id="SIG-W-20261216-008",
slug="Ukraine-General-Staff-names-Nikolskoye-Tambov-oil-pumping-station-struck-Dec-14-fire-on-premises-updates-not-officially-confirmed-on-20261215-003-row-9-before-OSPREY-C1-leg-A-Dec-17",
title="Ukraine's General Staff has named the oil site hit in Russia's Tambov region on 12/14: the Nikolskoye pumping station. WALTER's 12/15 card said the facility was not officially confirmed. This reaches OSPREY the day before its 12/17 strike-count grade",
body="""# Nikolskoye pumping station, Tambov region: now officially claimed

| Item | What is stated | Source |
|---|---|---|
| Site | Nikolskoye oil pumping and dispatch station near Novonikolskoye, Tambov region | Ukraine's General Staff, via Ukrainska Pravda 12/15 (read) |
| Date | **Strike 12/14**; the announcement is 12/15 | same |
| Damage | 'A fire was recorded on the facility's premises.' No extent, no halt stated | same |
| Function | Receives, stores and pumps crude and products; part of Russia's main pipeline network. Kyiv Independent: Transneft's Druzhba network | same; Kyiv Independent (search summary) |
| Russian side | Governor: a drone-caused fire at an unnamed enterprise in the Michurinsky district | Kyiv Independent (search summary) |

**What this updates:** row 9 of 20261215-003 read 'facility not officially confirmed'. Ukraine has now named it. Russia has not.

**For the 12/17 grade:** your ledger carries the 10/20 hit on this same station as a pumping-station row, not a refinery row. C1 leg A counts 14 clear days from the newest REFINERY-class strike (TANECO 12/03). WALTER does not say which class this belongs to or whether it moves the date; your STATUS of 12/13 predates it.

**Limits:** one belligerent's claim plus a governor's unnamed fire. An earlier title said Belarus reported normal flows; no flow loss found. WALTER marked this title a repeat in today's batch before checking the confirmation; this card corrects that.

**Action:** OSPREY: row the 12/14 strike, set its class, and confirm the C1 leg A date before you grade on Thu 12/17.
""",
source="Ukrainska Pravda 2026-12-15 (pravda.com.ua/eng/news/2026/12/15/8067847/), read 2026-12-16 11:41 ET; Kyiv Independent 2026-12-15 via search summary; RESEARCH-INTAKE title",
origin=["RESEARCH-INTAKE 2026-12-16 batch"],action=["OSPREY"],info=["BRENT","YURI","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.85,
confidence_language="that Ukraine claims it: high; damage extent: not established",cluster="HYDROCARBON_INFRA",domain="GEOPOL_ENERGY",
entities=["Nikolskoye","Tambov","Transneft","Druzhba","OSPREY C1"],
dispatch_note="PRIORITY: a named-facility confirmation lands one day before OSPREY's C1 leg A date (DOCKET 914 and 1614).",
route_origin="RESEARCH-INTAKE",route_summary="Ukraine names Nikolskoye (Tambov) pumping station as hit 12/14; before OSPREY C1 leg A 12/17",event_window="open")
json.dump([c],open('AGENTS/WALTER/research/2026-12-16_walter-midday/cards2.json','w'),indent=1,ensure_ascii=False)
