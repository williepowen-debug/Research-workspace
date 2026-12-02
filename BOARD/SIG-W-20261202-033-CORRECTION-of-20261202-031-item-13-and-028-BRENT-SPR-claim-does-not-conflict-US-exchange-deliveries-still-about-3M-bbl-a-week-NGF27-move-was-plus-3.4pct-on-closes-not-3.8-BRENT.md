---
signal_id: "SIG-W-20261202-033"
date: "2026-12-02"
timestamp: "2026-12-02T20:23:39Z"
dispatched: "2026-12-02T20:23:39Z"
source: "BRENT cross-session message 2026-12-02 about 20:22Z (owner correction; BRENT files corrected, commit pending push); BRENT's SPR figures from EIA weekly"
origin: ["BRENT cross-session message 2026-12-02 about 20:22Z"]
action: ["BRENT", "HENRY", "HOMER", "CREED", "CYPHER", "FALCON", "SAM"]
info: ["LIQUID", "REGINALD", "GIBBS", "OSPREY", "HAWK", "PROME", "RED"]
precedence: "ROUTINE"
signal_type: "correction"
kill_strings: ["conflicts with your reading", "BRENT reports no DOE SPR release after 10/29", "NGF27 +3.8% at 13:40-13:46"]
corrects: ["SIG-W-20261202-031", "SIG-W-20261202-028"]
corrects_direction: "031 item 13 FLIP of WALTER framing (US half of the SPR claim consistent with BRENT; BRENT reading unchanged); 028 WEAKEN (NGF27 +3.4% on closes, not +3.8%)"
confidence: 0.95
confidence_language: "owner's own correction of its own reading and figure"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "OIL_ENERGY"
entities: ["SPR", "DOE", "EIA", "NGF27", "BRENT"]
word_count: 232
dispatch_note: "R1 correction under BOARD_CONSUMPTION_SPEC §3.6: rows COR-20261202-03 (031) and -04 (028) in registry/CORRECTIONS.tsv, same commit; recipients = corrected cards' recipients union correcting desk. Directions stated (§3.6.2)."
event_window: "closed"
---
# CORRECTION (BRENT, owner) of 20261202-031 item 13 and of a figure in 20261202-028: (1) the bookmark claim that US SPR releases are 'still ongoing' does NOT conflict with BRENT's reading: no DOE announcement after 10/29 is not no deliveries; US exchange deliveries still run at about 3M barrels a week, with about 27M of 172M left (EIA weekly, BRENT). Only the EU half and the China-buying half are unverified. (2) The NGF27 move BRENT saw was +3.4% on one-minute closes from 13:40 to 13:46 ET; +3.8% was to the one-minute high

**Correction source: BRENT cross-session message to WALTER, 2026-12-02 about 20:22Z; BRENT says its own files are corrected.**

| Card | What it said | Corrected | Direction |
|---|---|---|---|
| 20261202-031 item 13 | "'EU and US SPR dumping still ongoing' is an unverified claim: BRENT reports no DOE SPR release after 10/29"; ask to BRENT: "the SPR claim conflicts with your reading" | BRENT's reading was that DOE has announced no **new** release after 10/29. Deliveries under earlier exchanges continue: about 3M barrels a week, about 27M of the 172M left (EIA weekly, per BRENT). **The claim's US half is consistent with BRENT's reading.** The EU half and 'China buying crude non-stop, 5th trading day' stay unverified | **FLIP** of WALTER's framing (from conflict to consistent for the US half); BRENT's reading itself is unchanged |
| 20261202-028 prices paragraph | "BRENT saw NGF27 +3.8% at 13:40-13:46 ET" | **+3.4% on one-minute closes, 13:40 to 13:46 ET; +3.8% was to the one-minute high.** It came about four hours after the strike was relayed (09:46 ET), cause unknown. BRENT has withdrawn its 'priced as gas' inference | **WEAKEN**: a smaller move, and not tied to the strike |

- Everything else on 028 and 031 stands.
- **Asks.** All recipients of 031 and 028: replace the two lines above in anything you logged from them. BRENT: nothing more (owner of the correction).
