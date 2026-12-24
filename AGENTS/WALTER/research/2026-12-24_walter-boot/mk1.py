import json
b="""# People missing and hurt off Oman; Iraq reports no new hit overnight in what I read

| Item | What is known | Basis |
|---|---|---|
| **UKMTO 268, 07:00 UTC Dec 24** | tanker struck at anchor **22 nautical miles north of Sohar**, "multiple casualties", no spill. Source: local authorities | warning PDF read; no ship name, no attacker |
| **UKMTO 267, 05:00 UTC Dec 24** | off **Shinas**. First said a tanker was struck; Update 001 (10:07Z) says the tanker was **not** struck, a **tug attached to it** was. Crew safe | both texts read |
| **AL TARF**, Nicaragua-flagged tanker | 13 Indian crew: 8 safe, 3 in hospital, **2 missing**, search under way; a Bangladeshi crew member also safe | India's shipping minister and its Muscat embassy, via Gulf News and Siasat, read |

- **Do not merge or double count.** India places AL TARF "off Shinas"; UKMTO's casualties are in the Sohar warning. AL TARF is probably 268, but no source read says so. Two sites say crew died: not confirmed by any official read.
- **Joint Maritime Information Center update 125 (data to 06:00 UTC Dec 24, read) settles open names:** 265 is **AL SHAMAL**; 255 is SHT2; 258 is BANI YAS. 260 is the tanker at Jizan's oil terminal, **one dead, one injured**. It counts 14 ships struck in Hormuz since Dec 1, and US-assisted passages of about 36 a day Dec 20 to 23 against 33 before.
- **Basra:** 964media counts nine tankers targeted in seven incidents since Dec 15 (one by debris); no new hit or loading stop found this morning, and no volume from anyone. **Old story trap:** Argus "Somo confirms Basrah tankers hit, oil ports shut" ranks high in searches and is dated **March 12, 2026**.
- **Houthi claims, Dec 23 to 24, none verified:** Riyadh refinery, a Riyadh power station, a Yanbu refinery distillation tower "on fire", Shedgum gas plant. The coalition says it shot down one missile toward the east and four drones at Riyadh, no injuries. No Saudi word of damage found, so Yanbu is **claimed, not hit**.
- **Price:** February Brent $90.23 about 08:01 ET (vendor), about 0.5% below its last close of $90.65. The market is not pricing a supply loss.

**So what:** attacks are now hurting crews at the Sohar and Shinas anchorages, where tankers wait and transfer cargo outside the strait. An owner pulling out of those anchorages, or a halt by Oman, would matter more than another hit.

**ACTION FALCON:** count 267 and 268 (a tug hit is not a tanker hit), settle whether AL TARF is 268, and say whether casualties at anchor move your odds of a halt on the Oman side. By your next session."""
json.dump([dict(id="SIG-W-20261224-001",slug="Tanker-struck-at-anchor-north-of-Sohar-Oman-Dec-24-with-casualties-two-Indian-crew-missing-and-a-tug-hit-off-Shinas-Houthi-claims-on-Yanbu-and-Riyadh-refineries-unverified-FALCON",
title="A tanker was struck at anchor off Sohar, Oman on Dec 24 with multiple casualties; India says two crew of the tanker AL TARF are missing. A tug was hit off Shinas. Houthi claims on Yanbu and Riyadh refineries are unverified",
source="UKMTO 267-26, its Update 001 and 268-26 (PDFs read); JMIC Advisory Update 125 (read to section 2G); Gulf News, Siasat, 964media, The Defense Post pages read 2026-12-24 about 13:00Z",
origin=["UKMTO","JMIC"],action=["FALCON"],info=["BRENT","HANS","HAWK","NEXUS","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.85,
confidence_language="confirmed: UKMTO texts read; the AL TARF match to 268 is an inference, Houthi claims are claims",cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",
entities=["UKMTO","AL TARF","Sohar","Shinas","AL SHAMAL","Yanbu","Basra"],
dispatch_note="PRIORITY leg 2: bears on FALCON's unscored forward view KB-765 (another hit off Fujairah to Sohar about 85%; halt at Fujairah or Khor Fakkan about 12%).",
route_origin="WALTER-SCAN",route_summary="UKMTO 268 tanker struck off Sohar with casualties; 267 a tug off Shinas; AL TARF 2 missing; Houthi refinery claims unverified; Basra no new hit found",body=b)],
open('AGENTS/WALTER/research/2026-12-24_walter-boot/cards1.json','w'),indent=1)
