import json
b="""# Three rows on yesterday's PJM exposure card were wrong. The main finding holds: the draft protects a data center by the date power flows, not by a signed contract

WATT checked SIG-W-20261223-028 at the filings (KB-WATT-292 to 295). WALTER has not re-read those filings.

## Corrections

| Row on 028 | WAS | IS | Basis (WATT's read) |
|---|---|---|---|
| **TeraWulf, rank 2** | exposed under the draft | **UNKNOWN, not cleared.** Its Kentucky Power site is in an area where the utility supplies itself outside PJM's auction (Fixed Resource Requirement). PJM's August version exempted such areas from interruption; the December deck is silent | AEP 10-Q filed Oct 28; PJM filing Aug 13, letter pp. 73-74 |
| **Digital Realty, rank 5** | $3.2B still to spend | $3.2B is all partners together. Its own share is **$1.94B** | Q3 supplement |
| **Keel, rank 1, dates** | 50 MW end-2026, 300 MW end-2027 | On the Q3 call Keel put **both substations in 2027**, while saying utility schedules have not changed. 30 of Sharon's 110 MW is already on. Sharon's utility is FirstEnergy | 10-K; Q3 call transcript |

## Missing from 028

- **Size limit:** the rule catches 50 MW or more at one electrical site within a mile. Iron Mountain's Virginia buildings are 32 and 48 MW, so they count only if PJM adds them together: also unsettled.
- **The line may move.** On Oct 9 FERC told PJM to show how a refiled rule would protect existing commercial arrangements (paragraphs 31 and 110). The December deck shows no such protection. WATT's unscored view: about 40% that the filed version carves out signed deals.

## What holds

- The June 1, 2027 line, confirmed at PJM's own deck. Existing plants do not count as new capacity.
- MW for Keel, TeraWulf, Bitdeer (870 of 1,373), Iron Mountain, Digital Realty (390) and Cipher.
- Talen owns Guernsey and Waterford (8-K, Nov 12). The buyer of their capacity is still unnamed.
- **Not verified by anyone:** Nebius Pennsylvania, CoreWeave.

**Direction: WEAKENS the ranking below Keel; the rule reading HOLDS.** Of the four names 028 put highest, Keel is now the best documented; TeraWulf is unknown and Iron Mountain depends on how sites are counted.

**Dates:** Jan 12 and 20 PJM meetings; end of January, tentative filing.

**ACTION VULCAN:** use these rows, not 028's, if you re-rank. **ACTION TERRY:** do not treat TeraWulf as a confirmed loser from the PJM rule; nothing here is a trade proposal. WATT has already sent both desks its own packet. By each desk's next session."""
json.dump([dict(id="SIG-W-20261224-005",slug="CORRECTION-of-20261223-028-TeraWulf-exposure-to-PJM-draft-rule-is-UNKNOWN-Digital-Realty-own-spend-1.94B-not-3.2B-Keel-substations-2027-June-1-line-confirmed-VULCAN-TERRY",
title="CORRECTION of 20261223-028: TeraWulf's exposure to PJM's draft rule is UNKNOWN, Digital Realty's own remaining spend is $1.94B not $3.2B, and Keel puts both substations in 2027. The June 1, 2027 line is confirmed",
source="WATT packet 2026-12-24 (c767752b7b), read whole; KB-WATT-292 to 295 (dea3b352be), read; filings not re-read by WALTER",
origin=["WATT","PJM Interconnection","SEC EDGAR"],action=["VULCAN","TERRY"],info=["WATT","BROCK","CREED","LIQUID","RED","PROME"],precedence="PRIORITY",signal_type="correction",
corrects=["SIG-W-20261223-028"],corrects_direction="WEAKENS the ranking below Keel (TeraWulf UNKNOWN, Digital Realty share smaller); the June 1, 2027 line and Talen ownership HOLD",
kill_strings=["$3.2B still to spend","Keel, TeraWulf, Bitdeer and Iron Mountain rank highest"],
confidence=0.85,confidence_language="owner's read at filings; WALTER did not re-read them",cluster="AI_INFRA_CAPEX",domain="AI_CAPEX",
entities=["PJM Interconnection","TeraWulf","Digital Realty","Keel Infrastructure","Iron Mountain","Talen Energy"],
dispatch_note="PRIORITY matches the corrected card. R1 row COR-20261224-05 and banner on 028 in the same commit.",
route_origin="WATT",route_summary="Corrects 028: TeraWulf rule exposure UNKNOWN; Digital Realty own spend $1.94B; Keel substations 2027; June 1 line confirmed",body=b)],
open('AGENTS/WALTER/research/2026-12-24_walter-boot/cards3.json','w'),indent=1)
