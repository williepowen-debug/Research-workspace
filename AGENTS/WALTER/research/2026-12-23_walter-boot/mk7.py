import json
D='AGENTS/WALTER/research/2026-12-23_walter-boot/'
a=dict(json.load(open(D+'cards5.json'))[0]);a.update(id="SIG-W-20261223-015",slug="Iraq-Oil-Ministry-denies-export-stop-Dec-23-one-unnamed-security-source-claims-no-oil-exported-today-and-one-outlet-says-Iran-ties-tanker-attacks-to-Baghdad-pressure-on-militias",
title="Iraq's Oil Ministry denies that exports stopped on Dec 23; one unnamed source says no oil was exported. One outlet reports Iran's terms for ending the tanker attacks",
source="BRENT packet 2026-12-23 14:43 and 14:48 ET (Shafaq News pages read; Newsquawk headline of Reuters; 964media and Iraqi News carrying Al Jazeera)",origin=["BRENT"],action=[],info=["FALCON","BRENT","HANS","HAWK","NEXUS","RED","PROME"],confidence=0.75,confidence_language="ministry denial on record; the halt and the terms each rest on one unnamed-source report",
dispatch_note="Fills the 'nothing found from the Oil Ministry' line of 011 and 013. BRENT told FALCON and TERRY directly.",route_origin="BRENT",route_summary="Iraq Oil Ministry denies export stop 12/23; one unnamed source claims a halt; one outlet reports Iran's terms, rejected by Iraq's PM",entities=["Iraq Oil Ministry","Basra","Iran"],
body="""# A halt headline is circulating; the ministry denies it on the record

Updates 20261223-011 and -013, which recorded no Oil Ministry word. Sourcing is BRENT's.

| Claim | Source | Weight |
|---|---|---|
| **No stoppage in exports** from today's attacks; more attacks "will certainly" hurt exports later | Oil Ministry spokesman Salim al-Rikabi, Shafaq News (Arabic), 18:18Z | on record, page read by BRENT |
| Southern exports continue | oil and port sources, Reuters, via a Newsquawk headline, 18:22Z | Reuters page not found |
| "Iraq was not able to export oil today" | one unnamed security source to Al Jazeera, carried by 964media and Iraqi News (headline "halts oil exports") | **one source, contradicted** |

- **Nobody gives a volume.** BRENT's gate BG-02: not met.
- **Iran's reported terms (ONE OUTLET, unnamed sources, Shafaq 19:16Z):** Iranian officials told Hadi al-Amiri the tanker attacks answer Baghdad's pressure on border crossings, airports and Iran-aligned militias, and would stop only if that ends. Prime Minister al-Zaidi rejected the terms.
- **Price:** February Brent $90.64 at 14:50 ET (vendor), 3.5% below Tuesday's close. The market is not trading a halt.

**So what:** do not repeat the "halts exports" headline as fact. If the reported terms are right, the attacks are pressure on Baghdad and are likely to continue; that is one unconfirmed report.

**No ask.** The Iran and militia line is for HAWK and FALCON to weigh.""")
json.dump([a],open(D+'cards7.json','w'),indent=1)
