---
signal_id: "SIG-W-20261220-026"
date: "2026-12-21"
timestamp: "2026-12-21T01:03:09Z"
dispatched: "2026-12-21T01:03:09Z"
source: "WALTER own error, found under Will's housekeeping ruling item 4 (19:39 ET 12/20, PROME packet c02079f5ff; CATO review W5, 5d0a8ee974); PROME/registry/SITE_STOPS.md rows for imo.org, ukmto.org and centcom.mil read at this closeout"
origin: ["WALTER"]
action: []
info: ["FALCON", "BRENT", "HAWK", "HANS", "SAM", "NEXUS", "LIQUID", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261220-024"]
corrects_direction: "HOLDS: only the reason the IMO page was not read changes; every figure and conclusion on 024 stands"
kill_strings: ["imo.org not contacted by rule", "UKMTO, CENTCOM or IMO primary (stops)"]
confidence: 0.95
confidence_language: "almost certain: the fleet stop list read at the row"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "META"
entities: ["IMO", "UKMTO", "CENTCOM", "SITE_STOPS"]
word_count: 219
dispatch_note: "WALTER own error, fixed at once at the full closeout. R1 row COR-20261220-26 and the banner on 024 in the same commit. Same recipients as 024, all INFO: no ask."
event_window: "open"
---
# Correction of 20261220-024, gaps note only: imo.org is not a stopped site (a server error on file); UKMTO and CENTCOM stand as stopped; no figure changes

| Point | Card 024 said | Now |
|---|---|---|
| Why the IMO page was not read | imo.org was left uncontacted because of the stop rule, and IMO was listed with UKMTO and CENTCOM as stops | **imo.org is not a stop.** PROME/registry/SITE_STOPS.md lists it under NOT A STOP as a server error (logged 12/15). WALTER did not try it on 12/20. ukmto.org (Cloudflare block page, 12/05) and centcom.mil (Access Denied page) are stopped, as written |

**Cause:** WALTER's helper briefs gave every host named anywhere in SITE_STOPS.md as one list labelled stopped, including the NOT A STOP rows. A helper repeated the label for imo.org and WALTER copied it onto the card without reading that host's row. Avoiding every listed host was the safe direction (some NOT A STOP rows record a later stop); calling them all stops was the error.

**Direction:** HOLDS. No figure changes. The IMO count on 024 (171 incidents, Sunk 3, as at 17 Dec) is FALCON's own read of the IMO page on 12/20 and stands; the confidence line's 'IMO primary not read' remains true of WALTER.

**For readers:** the IMO page is not closed to automation by the fleet list; FALCON read it 12/20.

**Limit:** WALTER did not try imo.org; whether it answers now is not tested by this card.
