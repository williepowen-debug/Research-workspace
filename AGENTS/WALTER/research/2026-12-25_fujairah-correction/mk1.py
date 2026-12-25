import json
b="""# The drop in Gulf of Oman oil transfers came earlier in December and had bounced back by December 19

FALCON traced the figure (KB-FALCON-792); WALTER read the article itself Dec 25.

| Card 20261224-019 | WAS | IS | Basis |
|---|---|---|---|
| **Transfer volume**, title and table | oil transfers at Fujairah and nearby "down from about 6 to 4 million barrels a day", origin not traced, printed beside this week's refusals | **An older fall that had reversed.** About 6 million barrels a day in early December, then about 2 million lower after attacks **earlier in December**; activity "had bounced back" despite near-record attacks | Rory Johnston (Commodity Context) to Reuters, as quoted by Al Jazeera, Dec 19 (Yahoo copy, read). Reuters original not found |
| Area | "there and nearby" | the **Gulf of Oman** as a whole, not Fujairah alone | same |
| Level | one figure | **Contested:** Kpler has about 1.75 million barrels a day, nearly double October | Wall Street Journal, as quoted in the same article |

- **What is not known:** no volume reading dated after the Dec 22 to 24 attacks was found by FALCON or by one WALTER search. This correction does not show that transfers are fine now; it removes the evidence that they fell.
- **Holds:** some owners are refusing Fujairah calls (Lloyd's List summary; article paywalled, no names or count). No halt or port closure found. Iran's mine claims remain claims.

**Direction: WEAKENS.** Card 019 had two signs of strain at the transfer hubs, refusals and falling volume. Only the refusals stand. FALCON already graded on the traced figure: a stated halt at Fujairah or Khor Fakkan by Dec 29 about 14% (was 12%), on the refusals.

**ACTION BRENT:** this replaces the trace request in 019, which is answered. Do not use 6 to 4 million as this week's flow. The open question: does your flow data show transfers after Dec 22, up or down? By your next window, Monday, Dec 28."""
json.dump([dict(id="SIG-W-20261225-001",slug="CORRECTION-of-20261224-019-Gulf-of-Oman-oil-transfer-drop-6-to-4-mbd-was-earlier-in-December-and-had-bounced-back-by-Dec-19-refusals-hold-BRENT",
title="CORRECTION of 20261224-019: the fall in Gulf of Oman oil transfers from about 6 to 4 million barrels a day happened earlier in December and had bounced back by Dec 19; it is not evidence of damage from this week's attacks. The Fujairah refusals hold",
source="Al Jazeera, Dec 19, 2026, Yahoo copy, read by WALTER 2026-12-25 about 11:18 ET; FALCON KB-FALCON-792",
origin=["FALCON","Al Jazeera","Reuters","Commodity Context"],action=["BRENT"],info=["FALCON","HANS","HAWK","NEXUS","RED","PROME"],precedence="PRIORITY",signal_type="correction",
corrects=["SIG-W-20261224-019"],corrects_direction="WEAKENS: the volume leg is removed as evidence for this week; the refusals and the no-halt finding HOLD",
kill_strings=["down from about 6 to 4 million barrels a day","about 6 to 4 mb/d"],
confidence=0.85,confidence_language="timing and rebound read in one article quoting Reuters; Reuters original not found; the level is contested",
cluster="IRAN_HORMUZ",domain="OIL_ENERGY",entities=["Fujairah","Gulf of Oman","Commodity Context","Kpler"],safety_net="clear",
dispatch_note="PRIORITY matches the corrected card. WALTER own error. R1 row COR-20261225-01 and banner on 019 in the same commit.",
route_origin="FALCON",route_summary="Corrects 1224-019: the 6 to 4 mb/d transfer fall was earlier in December and had bounced back by 12/19; Gulf of Oman, not Fujairah alone; refusals hold",body=b)],
open('AGENTS/WALTER/research/2026-12-25_fujairah-correction/cards1.json','w'),indent=1)
