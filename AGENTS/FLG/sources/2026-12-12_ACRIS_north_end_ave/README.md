# ACRIS pull, 200 and 300 North End Avenue, Manhattan — 2026-12-12 ~23:05 ET by FLG

Source: ACRIS (NYC Department of Finance deed register) as published on NYC Open Data, `https://data.cityofnewyork.us/resource/<dataset>.json`. Requests were sent under a plain client name, and every one answered HTTP 200 with no challenge. Data vintage: master dataset `max(recorded_datetime)` = `max(good_through_date)` = **2026-11-30**. Anything recorded after 11/30 is not in these files.

| File | Dataset | Query (SoQL `$where`) | Rows |
|---|---|---|---|
| legals.json | 8h5j-fqxa (Real Property Legals) | `borough='1' AND street_name like '%NORTH END%' AND (street_number='200' OR street_number='300')` | 139 |
| legals2.json | 8h5j-fqxa | `borough='1' AND block='16' AND lot in('230','235','4201','4203','4601','4603','7519')` | 139 (36 distinct documents) |
| master.json | bnx9-e6tj (Real Property Master) | `document_id in(<the 36 ids>)` | 36 |
| parties.json | 636b-3b5g (Real Property Parties) | `document_id in(<the 36 ids>)`, name + party_type only | 122 |
| p2.json | 636b-3b5g | five key documents, with party addresses | — |

Block/lot: block 16; base lots 235 (200 North End Ave) and 230 (300 North End Ave); condo lots 4601/4603 (Liberty Luxe) and 4201/4203 (Liberty Green). Lots 4602/4202 (212 North End Ave, commercial units) carry only 2017 releases; a separate block-16 scan of documents with ids from 2025 on found nothing else on 200/300 after 2026-09-25.

Limits: document text (PDF images) not read, so the purpose of each "AGMT" (agreement) is inferred from type, parties and amounts, not read. Read in full in `reports/2026-12-12_SIGNALS_READ_FOLLOWUPS.md` § E.
