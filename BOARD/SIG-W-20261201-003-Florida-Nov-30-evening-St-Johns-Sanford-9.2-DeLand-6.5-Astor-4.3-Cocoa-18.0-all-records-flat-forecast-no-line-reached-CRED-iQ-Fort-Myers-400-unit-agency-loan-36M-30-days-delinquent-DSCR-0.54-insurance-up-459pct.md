---
signal_id: "SIG-W-20261201-003"
date: "2026-12-01"
timestamp: "2026-12-01T02:56:18Z"
dispatched: "2026-12-01T02:56:18Z"
source: "api.weather.gov active Florida Flood Warnings read 2026-12-01T02:48:21Z (NWS Melbourne updates issued 2026-11-30 7:40 to 7:54 PM EST); @cred_iq post 2026-11-30T21:57:50Z via api.fxtwitter.com"
origin: ["NWS Melbourne FL Flood Warning updates issued 2026-11-30 7:40 to 7:54 PM EST for the St. Johns River near Astor, DeLand, Sanford, Above Lake Harney and Cocoa (api.weather.gov, read whole by WALTER 2026-12-01T02:48:21Z)", "@cred_iq post 2026-11-30T21:57:50Z, full text read through api.fxtwitter.com 2026-12-01T02:48:04Z (a mirror of the post, not a source for the claim); no image, no link, property NOT named", "Card SIG-W-20261130-020 (13:30Z 11/30 readings) for the comparison column"]
action: ["CORAL"]
info: ["HOMER", "AEOLUS", "REGINALD", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.8
confidence_language: "river stages and forecasts read whole at the NWS API; the apartment loan is one vendor post with the property unnamed and nothing checkable"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["St. Johns River", "Sanford", "DeLand", "Astor", "Lake Harney", "Cocoa", "NWS Melbourne", "Fort Myers", "CRED iQ", "agency multifamily", "Lee County"]
word_count: 500
dispatch_note: "Step 7j: one ROUTINE Florida card per check, CORAL action, AEOLUS info; river warnings carded because they are at record. Fort Myers loan folded here (Florida carve-out: CORAL action; REGINALD info; HOMER info as owner of the agency multifamily book). Step 10.8 not triggered: the property is anonymous. Neither of WALTER's two PROME tell-at-once lines (Sanford 9.5, Astor 4.5) is reached."
event_window: "open"
---
# Florida, Mon Nov 30 evening. St. Johns River (NWS Melbourne updates, 6:30 to 7:30 PM EST): Sanford 9.2 ft (forecast to linger at 9.2 much of this week, 9.0 to 9.1 by the weekend; watch line 9.5), DeLand 6.5 (crest 6.6 early this week, then 6.4 to 6.6), Astor 4.3 (4.2 to 4.3 this week; watch line 4.5), Above Lake Harney 13.0 (slow decline), Cocoa 18.0 (slow decline to 17.6 by the weekend): all still above prior records, no watch line reached, no building named. Separately, CRED iQ post (property unnamed): a 400-unit Fort Myers apartment complex with a $36M agency loan went 30 days delinquent; debt service cover 0.54x against 1.28x at underwriting, occupancy 62%, property insurance up 459% since underwriting

# Florida, Mon Nov 30 evening: St. Johns levels flat at record, no line reached; a Fort Myers agency apartment loan reported 30 days delinquent

## 1. St. Johns River (NWS Melbourne Flood Warning updates, 11/30 evening)

| Gauge | Stage (time EST 11/30) | Card 020 (08:30 EST) | NWS forecast | Flood stage | WALTER watch line |
|---|---|---|---|---|---|
| Sanford (Seminole) | 9.2 ft (6:30 PM) | 9.15 | linger at 9.2 much of this week, 9.0 to 9.1 by the weekend | 5.5 | 9.5: NOT reached |
| DeLand (Lake, Volusia) | 6.5 ft (6:30 PM) | 6.45 | crest 6.6 early this week, then 6.4 to 6.6 through the week | 4.0 | none |
| Astor (Lake, Volusia) | 4.3 ft (6:30 PM) | 4.28 | 4.2 to 4.3 this week | 2.3 | 4.5: NOT reached |
| Above Lake Harney (Seminole) | 13.0 ft (7:30 PM) | 13.0 | slow decline from 13.0 this week | 8.0 | none |
| Cocoa 9W (Brevard) | 18.0 ft (7:15 PM) | 18.0 | slow decline to 17.6 by the weekend | 16.0 | none |

- Every gauge is in major flood and above its previous record, by NWS's text. Sanford's forecast lengthened: NWS now says 9.2 'through much of this week' (card 020: 9.0 to 9.2 all week).
- No warning text names an apartment, condo or other building beyond the standing impact lines (Lake Poinsett homes, Silver Pines, Shakespeare Park, State Road 46, Hontoon Island marinas, the Sanford waterfront).
- No Flash Flood Emergency in Florida. California: no flash flood warning or emergency live at 02:48Z 12/1 (card 20261130-029 stands; watches and a high-wind warning only).

## 2. Fort Myers apartment loan (CRED iQ post, Will's bookmark)

| Field | As posted |
|---|---|
| Property | 'A 400-unit apartment complex in Fort Myers, FL': NOT named |
| Loan | $36M agency loan (Fannie Mae or Freddie Mac not stated) |
| Debt service cover | 1.28x at underwriting; 0.54x today |
| Occupancy | 62% |
| Insurance | property insurance 'up 459% since underwriting' |
| Status | 'just went 30 days delinquent' |

- **So what:** one loan, but it shows the Florida mechanism in a single file: insurance cost and vacancy together taking cover from 1.28x to 0.54x on a government-agency apartment loan in Lee County. It fits the Gulf-coast price declines on card 20261022-042 (Cape Coral metro).
- **Limits:** a data vendor's social post; no property name, no underwriting date, no source table, so it cannot be checked or logged as a named case (no CREED case entry: anonymous). The 459% may be from a low base.

**Asks.** CORAL: any match in your Lee County apartment or insurance records; is 62% occupancy storm damage or lease-up? HOMER: does your agency multifamily book show Fort Myers or Cape Coral delinquency moving (information for your GSE row; no fire asserted). AEOLUS, REGINALD info. RED by BOARD.
