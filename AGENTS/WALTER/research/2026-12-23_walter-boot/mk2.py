import json
b="""# Small items 2, Dec 23 morning: what the first card left out

| # | Item | Owner | Tag |
|---|---|---|---|
| 1 | **US oil stocks, industry estimate (API), week to Dec 18:** crude up 2.484 million barrels, Cushing up 1.7 million, distillates up 3.798 million (search summary, page not read). The official EIA figures were not on its data service at 10:36 ET; last official Cushing 24.234 million (Dec 11), distillates 113.34 million | BRENT | combo:BRENT/stocks |
| 2 | **Nvidia's 2031 notes** widened 6 bp to 83 bp after S&P's cut; one manager expects little effect on its borrowing cost (search summary, page not read). The open question is the backing it gives smaller AI cloud firms: sources put it at $3.5B of leases or $118B of all guarantees, which are different things | VULCAN, BROCK | combo:VULCAN/nvidia-credit |
| 3 | **KBRA** publishes a review of the seven US bank failures of 2026 (title only) | REGINALD | combo:REGINALD/failures |
| 4 | **Morningstar's 2027 private-credit outlook:** more defaults, and a cautious return to lending to software firms (title only, dated Dec 11) | BROCK | combo:BROCK/outlook |
| 5 | **Gasoline prices** fall for a 13th straight week (title only) | BRENT, CARL | combo:CARL/fuel |
| 6 | **DRAM outlook splits:** glut fears against chipmakers' shortage warnings (title only) | VULCAN | combo:VULCAN/memory |

**So what:** row 1 puts Cushing further from the 20 million line, not nearer. None of these moves a gate.

**No ask.**"""
json.dump([dict(id="SIG-W-20261223-008",slug="Small-items-2-Dec-23-morning-API-crude-stocks-up-2.5M-Cushing-up-1.7M-EIA-not-out-Nvidia-2031-notes-6bp-wider-KBRA-on-seven-bank-failures-Morningstar-more-private-credit-defaults",title="Small items 2, Dec 23 morning: oil stocks up in the industry estimate, Nvidia bonds 6 bp wider after S&P's cut, KBRA on 2026's bank failures",body=b,source="Research-Intake data/2026-12-23/news.json (2b1dae8); two web searches 2026-12-23 15:36Z",origin=["RESEARCH-INTAKE"],action=[],info=["BRENT","VULCAN","BROCK","REGINALD","CARL","RED","PROME"],precedence="ROUTINE",signal_type="context",confidence=0.6,confidence_language="titles and search summaries",cluster="MISC",domain="MULTI",entities=["API","Nvidia","KBRA","Morningstar"],dispatch_note="WQ-622 A small-items fold; step 7e(h).",route_origin="RESEARCH-INTAKE",route_summary="Small items 2 Dec 23: API stocks, Nvidia notes +6bp, KBRA, Morningstar")],open('AGENTS/WALTER/research/2026-12-23_walter-boot/cards2.json','w'),indent=1)
