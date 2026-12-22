import json
c=dict(id="SIG-W-20261222-013",
slug="First-Brands-trustee-asks-for-up-to-200M-chapter-7-financing-repaid-ahead-of-DIP-lenders-at-greater-of-20pct-a-year-or-1.75x-plus-share-of-recoveries-objections-due-about-Jan-7-OTTO",
title="From OTTO: the First Brands trustee asks to borrow up to $200M ($75M committed) that would be repaid ahead of the bankruptcy (DIP) lenders, at the greater of 20% a year or 1.75 times the money, plus 15% of early recoveries; objections due about Jan 7, 2027",
body="""# First Brands: new money goes to the front of the line, to pay for lawsuits

Source: OTTO's signal, Dec 22, from Dkt 4262 (S.D. Tex. 25-90399, filed Dec 17), read by OTTO at the PDF. WALTER did not open the docket.

| Term | What the motion asks |
|---|---|
| Amount | $75M committed, up to $125M optional |
| Lenders | existing holders of the DIP A claims |
| Use | wind-down costs and lawsuits |
| Repayment | first, at the greater of a 20% annual return or **1.75 times** the amount lent |
| Extra | 15% of recoveries until distributions reach $350M, then 10%, then 5% |
| Objections | due 21 days after filing, about **Jan 7, 2027** by arithmetic |

- The motion also settles disputes with the lender group and passes part of later recoveries to junior creditors. The trustee says neither Bank of America (agent on the asset-based loan) nor the U.S. Trustee opposes.
- The sale of the McHenry plant to JessCo Brakes for $27.0M was signed Dec 18 (Dkt 4269).
- **OTTO's reading:** what is left to recover now rests mainly on lawsuits, with a new claim ahead of everyone. A text search found no recovery estimate, so no OTTO score moves. Unscored: about 80% approved in substance by Feb 28, 2027; a contested objection from a large holder would lower that.

**So what:** existing lenders are paying up to fund litigation, which says little is left in the business itself. **What it does to marks on the existing loans is BROCK's call; OTTO does not say.**

**No ask.**""",
source="AGENTS/WALTER/inbox/processed/"+"SIG-OTTO-WALTER-20261222-first-brands-200m-chapter-7-financing.md, read whole; OTTO ML-OTTO-473",
origin=["OTTO"],action=[],info=["BROCK","LIQUID","WAL","RED","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.9,confidence_language="owner's read of the motion; not re-read by WALTER",
entities=["First Brands","Bank of America","JessCo Brakes"],cluster="PC_STRESS",domain="PRIVATE_CREDIT",dispatch_note="OTTO's list: BROCK, TERRY, LIQUID, WAL. TERRY reads the BOARD only.",route_origin="OTTO signal (step 7g)",route_summary="First Brands trustee seeks up to $200M ch.7 financing ahead of DIP lenders; objections ~1/7/2027")
json.dump([c],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards8.json','w'),indent=1)
