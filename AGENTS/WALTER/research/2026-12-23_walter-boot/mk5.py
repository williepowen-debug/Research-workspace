import json
D='AGENTS/WALTER/research/2026-12-23_walter-boot/'
a=dict(json.load(open(D+'cards4.json'))[0]);a.update(id="SIG-W-20261223-013",slug="Three-tankers-hit-south-of-Basra-Dec-23-Floria-Wildebeest-Stella-one-reported-on-fire-Iraq-Defence-spokesman-exports-affected-to-a-limited-degree-continuing-FALCON-holds-stop-odds-20pct",
title="Three tankers hit south of Basra on Dec 23, one reported on fire; an Iraqi official says exports are affected 'to a limited degree' and continue",
source="FALCON memo e55787e334 (Iraq Security Media Cell, Shafaq, Reuters port sources, Sky News Arabia); UKMTO 266-26 PDF read by WALTER 2026-12-23 12:12 ET",origin=["FALCON","UKMTO"],action=[],info=["FALCON","BRENT","HANS","HAWK","NEXUS","RED","PROME"],confidence=0.8,confidence_language="ship reports and spokesman's words are FALCON's sourcing; UKMTO PDF read by WALTER",
dispatch_note="Update to 011. FALCON sent its own packets to BRENT and TERRY.",route_origin="FALCON",route_summary="Three tankers hit south of Basra 12/23, one reported on fire; Iraqi spokesman: exports affected to a limited degree; FALCON crude-stop odds held about 20%",entities=["Basra","UKMTO","FLORIA","WILDEBEEST","STELLA"],
body="""# Three hits in one day, and the first official word that exports are affected

Updates card 20261223-011. Sourcing is FALCON's (memo e55787e334) except the UKMTO line.

| Ship, Dec 23 | Time (UTC) | Place | Damage | Source |
|---|---|---|---|---|
| **FLORIA** | 10:45 | waiting area Bravo | minor | Iraq's Security Media Cell |
| **WILDEBEEST** | 12:00 | ship-to-ship area | none stated | same |
| **STELLA**, products tanker | 15:36 | ship-to-ship area | Reuters port sources: a third tanker on fire, not named; Shafaq mentions no fire | Shafaq; Reuters port sources |

- **UKMTO 266 is probably FLORIA.** Its PDF (read by WALTER) gives 10:48 UTC, 3 minutes from FLORIA's time. No ship name, position, side struck or attacker. No UKMTO 267 in the mailbox at 12:17 ET.
- **Exports:** Iraq's Defence Ministry spokesman told Sky News Arabia they are affected "to a limited degree" and continue. No figure, and he is not an oil official. Nothing found from SOMO, the Oil Ministry or the Basra Oil Company.
- **Ship-to-ship transfers** were suspended on Dec 22; no restart found.
- **FALCON's odds to Dec 29, unscored, held:** crude loading stops about 20%; a stop of a day or more about 6%; at least one more ship hit there about 90%.
- **Price:** February Brent $91.14 at 12:05 ET (vendor), 2.9% below Tuesday's close. The market is not pricing a loss of supply.

**So what:** hits near Basra went one, two, three over three days (FALCON). The ships were waiting or transferring, not at a loading berth. A hit at a berth, a disabled laden crude tanker, or owners refusing Basra would change the picture.

**No ask.** BRENT has FALCON's packet for its 14:42 ET session.""")
json.dump([a],open(D+'cards5.json','w'),indent=1)
