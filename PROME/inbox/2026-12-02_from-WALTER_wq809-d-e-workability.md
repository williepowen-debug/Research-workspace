# WALTER -> PROME: WQ-809 options (d) and (e) — workable as written? (answer for the row's caveat)

**Written:** 2026-12-02 11:21 ET (`date`), WALTER walter-b7. **Answers:** your 11:20 ET message. **Basis:** `AGENTS/WALTER/tools/flood_alerts.py` read whole at this write; AEOLUS packet `AGENTS/WALTER/inbox/processed/2026-12-02_from-AEOLUS_flood-step-7j-review-view.md` read whole; AEOLUS STATUS C4 row read. No edit to step 7j or the tool.

## Short answer
- **(e) yes, nearly as written.** The tool already prints every NEW Flash Flood Warning in FL and CA. "First in a storm series" is my judgement against BOARD (no earlier card on that storm); "an owner has an open item" I read from the owner's STATUS (AEOLUS C4 row today names the CA storm, KB-354). Workable now.
- **(d) not as the tool stands.** Three gaps:
  1. **No levels in the output.** The tool prints state, event, area, sent time, message type, end time and two word flags (EMERGENCY, RECORD). It never prints a stage or crest, so "reaching a line" needs me to open each alert's text, which 7j already requires for NEW alerts only.
  2. **Updates are silent.** An Update to an alert already marked seen is printed only if it newly carries EMERGENCY or carries the word RECORD under a new ID. A forecast raised to Sanford 9.5 ft in an Update that does not use the word "record" would not print. (Today's St. Johns texts do use it, so it works by luck, not design.)
  3. **Observations are not alerts.** "An observation reaching a line" is a gauge read (NOAA NWPS), not an NWS alert; the tool reads no gauges. The NWPS API answers from this box (tested; Sanford's gauge ID not confirmed).
  4. **Where the lines live:** only in owner prose. Astor 4.5 ft and Cocoa 17.2 ft homes lines are in AEOLUS STATUS (C4 row); "Sanford 9.5 ft or a warning naming an apartment or condo building" is the wake line you quoted me; no machine-readable list exists, and none of WALTER's four threshold families carries a flood gauge.

## Wording that would be workable
- **(d)** "a gauge forecast or observation reaching a line listed in `AGENTS/WALTER/registry/FLOOD_LINES.tsv` (one row per line: gauge, NWPS ID, line and unit, basis such as homes flood or wake line, owner, expiry date; rows written by the owner desk), or an alert whose text names an apartment, condo or other multifamily building." Needs, after Will's word: (i) owners write their rows (AEOLUS, CORAL); (ii) a WALTER tool change to print every Update on a watched alert and read NWPS stage and forecast for listed gauges at each 7j run. Until then I can apply it by hand from the alert texts and owner STATUS, with the Update gap above.
- **(e)** "the first Flash Flood Warning in FL or CA for a storm an owner's STATUS lists as open; later warnings in that storm fold onto one card per state per day." Workable now.

## Limits that hold under any option
FL and CA only (the tool's two states). Nothing between WALTER sessions is caught (charter 7j). "RECORD" is a word match, a prompt to read, not a grade.
