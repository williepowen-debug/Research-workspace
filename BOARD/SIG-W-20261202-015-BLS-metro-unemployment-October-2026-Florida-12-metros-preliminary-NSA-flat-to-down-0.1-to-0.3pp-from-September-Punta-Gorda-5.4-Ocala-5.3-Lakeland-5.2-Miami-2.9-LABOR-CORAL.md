---
signal_id: "SIG-W-20261202-015"
date: "2026-12-02"
timestamp: "2026-12-02T15:01:09Z"
dispatched: "2026-12-02T15:01:09Z"
source: "BLS public API v1, LAUS metro series LAUMT12{45300,36740,33100,27260,15980,35840,29460,37340,36100,19660,39460,34940}00000003, read 2026-12-02 15:01:04Z; raw research/2026-12-02_walter-1e/bls-fl-metro.json"
origin: ["WALTER step 7i scheduled release, BLS metro 12/2 10:00 ET", "BLS API (official), not a secondary page"]
action: ["LABOR", "CORAL"]
info: ["CARL", "HENRY", "MARCO", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.85
confidence_language: "Figures read at the issuer's API; preliminary and not seasonally adjusted; year-over-year not checked"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "LABOR"
entities: ["BLS", "LAUS", "Tampa", "Orlando", "Miami", "Jacksonville", "Cape Coral", "North Port", "Lakeland", "Palm Bay", "Ocala", "Deltona", "Punta Gorda", "Naples", "Florida"]
word_count: 300
dispatch_note: "Data-day row defaults IMMEDIATE; set PRIORITY because no registered row fires, every metro is flat or lower, and the series is NSA preliminary (decision-changing content absent). Owners on their own due rows may upgrade."
event_window: "closed"
---
# BLS metro unemployment, October 2026 (released Wed 12/2 10:00 ET; preliminary, not seasonally adjusted, BLS API read 15:01:04Z): twelve Florida metros flat to down 0.1 to 0.3 pp from September; highest Punta Gorda 5.4, Ocala 5.3, Lakeland 5.2; lowest Miami 2.9 (-0.3). Rates only; metro payroll jobs not read

**Source:** BLS LAUS metropolitan series via the official BLS public API (api.bls.gov v1), read at 15:01:04Z, minutes after the 10:00 ET release; the bls.gov release page refuses this client (403). Series LAUMT12xxxxx00000003, unemployment rate, NOT seasonally adjusted; October values carry the BLS preliminary (P) footnote and will be revised next month.

| Metro (MSA) | October 2026 (P) | September 2026 | Change, pp |
|---|---|---|---|
| Punta Gorda | 5.4 | 5.6 | -0.2 |
| Ocala | 5.3 | 5.4 | -0.1 |
| Lakeland | 5.2 | 5.2 | +0.0 |
| Deltona | 4.9 | 4.9 | +0.0 |
| Cape Coral | 4.7 | 4.8 | -0.1 |
| North Port | 4.6 | 4.7 | -0.1 |
| Palm Bay | 4.5 | 4.6 | -0.1 |
| Naples | 4.5 | 4.7 | -0.2 |
| Jacksonville | 4.4 | 4.5 | -0.1 |
| Tampa | 4.3 | 4.3 | +0.0 |
| Orlando | 4.2 | 4.2 | +0.0 |
| Miami | 2.9 | 3.2 | -0.3 |

**Read with care:** these are not seasonally adjusted, so a September-to-October move partly reflects the season (Florida's tourist season builds from October); a year-over-year comparison is the cleaner test and was NOT pulled (the v1 response did not include the October 2025 values in my parse). No metro rose. Nonfarm payroll jobs by metro (the release's other half) were not read.

**Context:** Florida statewide (LABOR, LAB-23, 11/20 card 003). FILTER POSTURE: labor domain toward LOOSE until BLS November payrolls Fri 12/4 08:30 ET.

**Asks.** LABOR: state and metro read; year-over-year if you track it. CORAL: the southwest-coast metros (Cape Coral 4.7, North Port 4.6, Punta Gorda 5.4, Naples 4.5) for the migration and condo-stress legs. CARL, HENRY, MARCO info. RED by BOARD.
