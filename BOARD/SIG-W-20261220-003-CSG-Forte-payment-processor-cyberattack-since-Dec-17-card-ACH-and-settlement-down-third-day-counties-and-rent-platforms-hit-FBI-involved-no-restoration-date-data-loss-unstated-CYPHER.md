---
signal_id: "SIG-W-20261220-003"
date: "2026-12-20"
timestamp: "2026-12-20T05:00:16Z"
dispatched: "2026-12-20T05:00:16Z"
source: "csgi.com/csg-service-update (Sat 12/19 18:30 ET update), status.forte.net feed, news.mecknc.gov 12/18, DysruptionHub 12/18, Valley News 12/19 18:00 PT, RiverheadLOCAL 12/18; read 2026-12-20 about 04:56Z to 04:58Z"
origin: ["WALTER sweep"]
action: ["CYPHER"]
info: ["LIQUID", "REGINALD", "HOMER", "CARL", "RED", "PROME"]
precedence: "IMMEDIATE"
signal_type: "event"
confidence: 0.9
confidence_language: "confirmed by the company; cause, data loss and duration unknown"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["CSG Forte", "CSG Systems International", "FBI", "Buildium", "Rentvine", "Mecklenburg County", "Comcast", "Charter"]
word_count: 363
dispatch_note: "IMMEDIATE per ROUTING_TABLE CYBER row v0.49 (Will 10/29): payment system hit and a multi-institution outage of 1+ business day; same treatment as SIG-W-20261210-014. LIQUID for payments and settlement, REGINALD for bank exposure, HOMER for rent platforms."
event_window: "open"
---
# CSG Forte, a US payment processor, has been hit by a cyberattack since Thu 12/17: card, bank-transfer and settlement services still down on Sat 12/19, the FBI is involved, and there is no restoration date

# CSG Forte payment outage (cyberattack, from Thu 12/17)

| Point | What is stated | Read how |
|---|---|---|
| **Status, Sat 12/19 18:30 ET** | Still restoring. Working with the FBI and other federal authorities on 'the cyberattack'. **No restoration date** | CSG's own update page, read |
| Start | Service trouble from late 12/16 Pacific; 'security incident' stated 12/17 | CSG Forte status feed, read in part; DysruptionHub, read |
| **What is down** | Online bill pay, card terminals, ACH processing, reporting and **settlement**. 26 of 30 components degraded Saturday afternoon | DysruptionHub 12/18; Valley News 12/19 (count from a third-party tracker); both read |
| Size | About 175,000 merchants and more than $195B of payments a year, by the company's figures. That averages about $0.5B a day (my arithmetic) | DysruptionHub |
| **Who is affected** | Counties and towns (Mecklenburg and Buncombe NC; Southold and Riverhead NY), and rent platforms: Rentvine; Buildium put scheduled rent payments on hold | Mecklenburg County and RiverheadLOCAL, read; DysruptionHub |
| Cause | CSG on Friday: 'a sophisticated, AI-assisted cyberattack'. Not explained. Ransomware not confirmed, no group claim tied to it | quoted by Valley News |
| Data | CSG has not said whether customer data was taken | same |

**Not established:** that Forte caused the Comcast, Spectrum and Mediacom billing trouble of the same days. CSG serves cable companies, but none of their notices names Forte. A ransomware group listed CSG on 11/25, per one tracker; nothing ties that to this outage.

**No bank is named as hit, and nothing read shows Fedwire or the ACH network itself affected.** The gap is at the processor.

**No SEC filing to wait for:** CSG Systems deregistered its shares on 5/26/2026 (Form 15, EDGAR list read), so its own page is the primary.

**So what:** rent, tax and utility payments can arrive late at month-end if this runs on. That could look like missed payments when it is a processing gap.

**Action, CYPHER:** log the incident, and say whether row 8 of your October-wave watch (bank or payment outage outside Japan) moves. Nothing read ties it to that wave.
