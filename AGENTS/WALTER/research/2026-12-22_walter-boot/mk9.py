import json
c=dict(id="SIG-W-20261222-014",
slug="Data-Dec-22-consumer-confidence-92.2-from-102.4-labor-differential-5.9-from-12.2-expectations-73.8-inflation-expectations-5.4pct-Richmond-Fed-manufacturing-4-from-3-orders-minus-3",
title="Data, Dec 22 10:00 ET: consumer confidence fell to 92.2 from 102.4, giving back most of November's jump; the jobs plentiful-minus-hard-to-get gap halved to 5.9 points; Richmond Fed manufacturing 4 from 3 with new orders at -3",
body="""# Consumer confidence gives back November's jump; the job-market answers fell most

All figures read at the Conference Board page and the Richmond Fed PDFs, Dec 22.

| Conference Board, December (preliminary, survey Dec 1 to 16) | December | November | Change |
|---|---|---|---|
| Consumer Confidence Index (1985=100) | **92.2** | 102.4 (first printed 103.3) | -10.2 |
| Present Situation | 119.9 | 131.3 (derived) | -11.4 |
| Expectations | **73.8** | 83.0 (derived) | -9.2 |
| Jobs plentiful | 26.3% | 30.1% | -3.8 |
| Jobs hard to get | 20.4% | 17.9% | +2.5 |
| Plentiful minus hard to get | **+5.9** | +12.2 (derived) | -6.3 |
| Net expectation for the labor market, six months | -9.1 | -2.0 (derived) | -7.1 |
| Average 12-month inflation expectation | 5.4% | not stated | third monthly fall |
| Planning a vacation in six months | 40.3% | 45.0% | -4.7 |

- The Conference Board says the index is 'just above October levels' (October first printed 91.9) and that November was 'likely affected by optimism following the elections'. So this is a jump reversed, not a new low.
- Plans to buy cars and homes fell on the month and on a six-month average. Net expected household income held at +6.2.
- On recession within 12 months, 'somewhat likely' rose while 'very likely' and 'already in one' fell.

| Richmond Fed, December (monthly index) | December | November | October |
|---|---|---|---|
| Manufacturing composite | **4** | 3 | -2 |
| Shipments | 7 | 2 | 0 |
| New orders | **-3** | 2 | -8 |
| Manufacturing employment | 10 | 6 | 3 |
| Manufacturing prices paid, past 12 months | 6.86% | 7.59% | 7.12% |
| Manufacturing prices received, past 12 months | 5.15% | 5.27% | 5.27% |
| Non-manufacturing revenues | **-8** | -7 | 2 |
| Non-manufacturing demand | -2 | 3 | 7 |
| Non-manufacturing employment | 1 | 6 | 3 |
| Non-manufacturing prices paid, past 12 months | 5.50% | 5.90% | 6.12% |

- **November's apparent conflict is explained.** The data table on the Richmond web page carries the 3-month moving average (December 1.7, November -0.3); the text and the PDF carry the single month (4 and 3). The PDF's charts label both lines. Quote the monthly figure and name the basis.

**So what:** households turned more cautious about jobs in the same month that service firms in two Fed districts reported weaker activity (Philadelphia is on card 20261222-011). One month of survey answers is not job loss. ISHM grades Richmond on its Wed Dec 23 wake.

**No ask.**""",
source="conference-board.org/topics/consumer-confidence, page updated Dec 22, 2026; richmondfed.org mfg_12_22_26.pdf and nmf_12_22_26.pdf; all read by WALTER 10:1x ET",
origin=["Conference Board","Federal Reserve Bank of Richmond"],action=[],info=["CARL","LABOR","HENRY","ISHM","OTTO","HOMER","CRUISE","RED","PROME"],precedence="PRIORITY",signal_type="data",confidence=0.95,confidence_language="primary pages read; December confidence is preliminary; rows marked derived are arithmetic from the stated change",
entities=["Conference Board","Federal Reserve Bank of Richmond"],cluster="CONSUMER_STAGFLATION",domain="MACRO",dispatch_note="Richmond monthly versus 3-month average basis resolved; November print of 3 stands.",route_origin="scheduled release (step 7i)",route_summary="Consumer confidence 92.2 from 102.4; labor differential +5.9 from +12.2; Richmond mfg 4, orders -3, non-mfg revenues -8")
json.dump([c],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards9.json','w'),indent=1)
