import json
C=[dict(id="SIG-W-20261218-004",slug="Houthis-claim-Dec-18-strikes-on-a-Riyadh-refinery-and-power-station-Jizan-refinery-Eastern-Province-gas-facility-coalition-says-a-Jazan-power-station-was-attacked-no-damage-confirmed-FALCON",
title="The Houthis claim strikes on two Saudi refineries, two power stations and an Eastern Province gas facility (Fri 12/18); the Saudi-led coalition confirms only an attack on a Jazan electricity station; nobody reports damage or lost output",
body="""# Houthi claims on Saudi energy sites (Fri 12/18)

| Item | What is stated | By whom | Status |
|---|---|---|---|
| **Riyadh** | A refinery, 'and distillation towers', and a power station | Houthi spokesman Saree | **CLAIM** |
| **Jizan** | A refinery and a power station | Saree | **CLAIM** |
| **Eastern Province** | A 'gas facility', **not named** | Saree | **CLAIM** |
| **Jazan** | An **electricity distribution station** was attacked | Saudi-led coalition, on X | stated by the target's side |
| Weapons, numbers, time of attack | none given | - | unknown |
| Damage, fire, lost output, Aramco or energy ministry word | **none found** | - | unknown |

Sources: Reuters copy at whbl.com (12/18) and AFP at naharnet.com (12/18), both read whole. A third page refused.

**Why it is not bigger than that**
- It is the second such list in four days; the 12/15 one (20261215-023) is still unconfirmed, and FALCON holds it as claim only.
- The Jizan refinery has been **shut since 7/27** and no restart was ever confirmed, so a hit there is not a new outage.
- Interceptions have been retold as strikes before. A 'gas facility' could be anything from a pipeline valve to a main processing plant.

**Oil did not treat it as an outage:** Reuters has Brent settling at **$90.01, +$0.36 (+0.4%)**, and US crude down $0.26 at $81.25. The week's gain, over 6%, is put on the tanker attacks.

**What would change this:** a Saudi or Aramco statement naming a plant, or dated satellite fire data at a gas plant in the Eastern Province. That province holds the main gas processing plants, so the unnamed site is the one worth checking.

**Action, FALCON:** log the claim, and run your facility sweep on the Eastern Province gas plants and the Riyadh refinery. By your own rule, refineries, gas plants and power stations sit outside the production step. **BRENT is on info:** no barrel is reported lost.""",
source="Reuters via whbl.com 2026-12-18 13:15 local; AFP via naharnet.com 2026-12-18 16:58; Reuters oil report via aol.com updated 2026-12-18 20:22 UTC; read 20:48Z to 20:52Z",
origin=["RESEARCH-INTAKE","WALTER sweep"],action=["FALCON"],info=["BRENT","HAWK","SAM","NEXUS","HENRY","RED","PROME"],
precedence="PRIORITY",signal_type="event",confidence=0.75,confidence_language="reports: two wires agree that the claim was made; the strikes themselves are unconfirmed",
cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",entities=["Houthis","Yahya Saree","Riyadh refinery","Jizan","Jazan","Eastern Province","Aramco","Brent","BZG27"],
dispatch_note="PRIORITY leg 2: bears on FALCON's production-step letter (D 85 to 92), which it does not meet. Not IMMEDIATE: no confirmed hit on a producing asset, no price line crossed. Guard file read whole 12/18 (intercepted-to-struck, Jizan shut, date traps applied); last full Iran sweep 12/14.",
route_origin="Research-Intake title, Reuters and AFP read",route_summary="Houthi claim 12/18: Riyadh and Jizan refineries, 2 power stations, E Province gas facility; coalition confirms only Jazan power station; Brent 90.01",
extra_fm={"anchor_unverified_as_of":"2026-12-14","narrative_channel":"houthi"})]
json.dump(C,open('/home/willi/Research-workspace/AGENTS/WALTER/research/2026-12-18_walter-catchup/cards2.json','w'),indent=1,ensure_ascii=False)
