---
signal_id: "SIG-W-20261202-008"
date: "2026-12-02"
timestamp: "2026-12-02T05:24:15Z"
dispatched: "2026-12-02T05:24:15Z"
source: "NWS alerts API (api.weather.gov), read 2026-12-02 about 05:19Z; flood_alerts.py 05:18:29Z"
origin: ["NWS alerts API, Florida Flood Warnings (5, St. Johns River) and California alerts, read 2026-12-02 about 05:19Z; research/2026-12-02_walter-db/nws-fl.json, nws-ca.json"]
action: ["CORAL", "AEOLUS"]
info: []
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "NWS alert texts read at api.weather.gov 2026-12-02 about 05:19Z"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["St. Johns River", "Sanford", "DeLand", "Astor", "Los Angeles", "NWS"]
word_count: 304
dispatch_note: "Step 7j: one card covering both states this check (Florida CORAL action; elsewhere AEOLUS action). ROUTINE: no flash flood emergency, no new observed or forecast record. Florida rows are updates of carried warnings, carded because they sit near CORAL's lines."
event_window: "open"
---
# Flood check at the 12/2 boot (NWS, 7:15 to 7:30 PM EST 12/1 readings): St. Johns unchanged in major flood (Sanford 9.2 ft holding through the week, line 9.5; DeLand 6.5 cresting 6.6; Astor 4.3, up 0.1, line 4.5; Cocoa 17.9 falling); California: a new Los Angeles flash flood warning to 22:15 PST, Inyo and San Diego River warnings; no flash flood emergency, no new record

# Flood check, December 2 boot

**Florida, St. Johns River (NWS updates 7:54 to 8:06 PM EST 12/1, all 'Severe'; CORAL's lines from card 032):**

| Gauge | Stage (7:15 to 7:30 PM EST 12/1) | Forecast (NWS) | Line |
|---|---|---|---|
| Sanford | 9.2 ft (flood stage 5.5) | linger at 9.2 through much of the week, possibly 9.1 at the weekend | 9.5 (0.3 below) |
| DeLand | 6.5 ft (flood 4.0) | crest 6.6 midweek, steady, 6.4 to 6.5 at the weekend | — |
| Astor | 4.3 ft (flood 2.3; was 4.2 on card 032) | 4.3 to 4.0 through the weekend | 4.5 (0.2 below) |
| Above Lake Harney | 12.8 ft (flood 8.0) | slow decline, within major flood | — |
| Cocoa | 17.9 ft (flood 16.0; 24h max 18.0) | slow decline to 17.4 at the weekend | — |

No new record forecast found in the texts; the 'record' tags are the warnings' record-stage reference lines. No building named in these texts.

**California (NWS, 12/1 evening PST):** a new **Los Angeles County flash flood warning** issued 20:12 PST to 22:15 PST; Inyo County flood warning to 22:00 PST; San Diego River at Fashion Valley flood warning to 06:00 PST 12/2 (7.0 ft at 3:31 PM PST, flood stage 10.0); flood advisories across Orange, Riverside, San Bernardino, Kern and San Diego counties; flood watches into 12/2. **No flash flood emergency.** Lane titles: 'El Nino-charged storm inundates Los Angeles region'; 'Massive LA storm charged by El Nino threatens deadly floods' (Japan Times; titles only).

**Asks.** CORAL: Florida rows against your lines (tell PROME at once if a warning names an apartment or condo building or a line is reached). AEOLUS: California and the El Nino storm series (cards 20261201-017, -031, -034, -043).
