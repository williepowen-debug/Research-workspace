---
signal_id: "SIG-W-20261202-014"
date: "2026-12-02"
timestamp: "2026-12-02T14:55:27Z"
dispatched: "2026-12-02T14:55:27Z"
source: "FRED API SOFR and RPONTTLD (read 2026-12-02 before 14:55:04Z); X bookmarks 2127814986160328767, 2127879238229315845, 2128134597888094234, 2128097048490823819, 2128002021911376148, 2127974089000165563, 2128005030133256639, 2122639252878172586 (images opened); Research-Intake data/2026-12-02/news.json titles; Car-Mart 8-K/A 0001171843-26-007728 (helper, P); NWS alerts API Florida 12/2 08:32 to 08:47 ET"
origin: ["Will X bookmarks scan 14:52Z", "Research-Intake 12/2 batch", "flood_alerts.py step 7j"]
action: ["LIQUID", "VIOLET", "HOMER", "CORAL"]
info: ["VULCAN", "ZHAO", "HANS", "CYPHER", "LABOR", "BRENT", "OSPREY", "OTTO", "BROCK", "BOND", "ORACLE", "AEOLUS", "WATT", "HENRY", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.6
confidence_language: "Items 1 to 3 and 16 checked at primaries; the rest titles only"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "FUNDING_LIQUIDITY"
entities: ["SOFR", "Standing Repo Facility", "RPONTTLD", "VIX", "Charlie Bilello", "Polymarket", "MBA", "America's Car-Mart", "Synergy", "Nvidia", "TruStage", "SAP", "Dangote", "Warren Buffett", "St. Johns River", "Sanford", "DeLand", "Astor"]
word_count: 830
dispatch_note: "Small-items card; owners named per line. Bookmarks are Will-originated: every body and image read. Flood line satisfies step 7j for this check (one card, both states)."
event_window: "closed"
---
# Small items, Dec 2 morning (lane titles and Will's 8 bookmarks): SOFR's first 2026 prints at or above 4% were 11/30 (4.03) and 12/1 (4.02), FRED-confirmed; Fed repo three-day total 98.83B (11/27 to 12/1) is 2026's largest, FRED-confirmed, the 'beats dot-com and GFC' comparison NOT checked; Bilello: VIX -46.3% over six sessions to 19.26, second-largest since 1990; MBA applications -3.6% w/w (FirstSquawk, MBA page not read); Car-Mart Nasdaq suspension at today's open (repeat of 20261124-003); St. Johns unchanged

Small-items card (step 10.6). Logging is not scoring.

| # | Item | Check | Owner | combo |
|---|---|---|---|---|
| 1 | Will bookmarks (Barchart, PolymarketMoney): SOFR 'above 4% for the first time this year'; 'tops 4% one week before the Fed's expected rate hike' | CONFIRMED at FRED (read before 14:55:04Z): 2026 maximum before 11/30 was 3.98 (11/27); 11/30 4.03, 12/1 4.02 (carded 011, +12 bp over IORB 3.90). 'Expected rate hike' is market pricing: ORACLE's figure, not read here | LIQUID | combo:LIQUID/year-end-funding |
| 2 | Will bookmarks (Barchart, HormuzLetter): Fed 'pumped 99B' through overnight repos in three days, 'largest 3-day injection this year', 'surpasses the peak of the Dot Com Bubble and the Global Financial Crisis' | Sum CONFIRMED at FRED RPONTTLD: 23.15 + 41.668 + 34.01 = 98.83B (11/27, 11/30, 12/1); largest three-day total of 2026 (prior single-day high 30.5B on 2/17). The dot-com and GFC comparison is NOT checked and is doubtful (the Fed's September 2019 overnight operations alone ran 75B or more a day, WALTER's recollection, not read at a primary). Calendar versus persistent reading is LIQUID's (card 20261201-040 test; 12/2 08:15 2.6B, card 011) | LIQUID | combo:LIQUID/year-end-funding |
| 3 | Will bookmark (Charlie Bilello, 12/1): VIX -46.3% over six sessions (35.89 to 19.26), second-largest six-day decline since 1990 (YCharts, chart opened) | End level matches vendor and FRED VIXCLS 19.26 [12/1]; start level not checked. Table's forward returns are history, not a forecast | VIOLET | combo:VIOLET/vol-regime |
| 4 | Will bookmark (PolymarketMoney, 12/1): 10Y +13 bp to 5.05%; Polymarket 'hits 5.3% before 2027' 21% (+11) | The move is BOND's (KB-BND-621, 4.93 to 5.06 official). Odds are ORACLE's to cite | BOND, ORACLE | combo:none |
| 5 | Will bookmark (FirstSquawk 12/2 07:00): MBA mortgage applications -3.6% w/w (prior +6.1%) | MBA page not read; reported | HOMER | combo:HOMER/mortgage-rate |
| 6 | Will bookmark (The Information, 11/17): Nvidia retrofitting old telecom buildings | REPEAT of 20261129-017 | VULCAN | repeat |
| 7 | Lane (scanx.trade 12/2): 'America's Car-Mart in talks for sale' | STALE: the stalking-horse sale and Chapter 11 were filed 11/24 (8-K, carded 20261124-003); 8-K/A of 11/25: Nasdaq suspension at the open 12/2, then Form 25 (EDGAR page read by helper); suspension itself not confirmed after the open; no OTC symbol found | OTTO, BROCK | repeat |
| 8 | Lane: 'AI capex growth peaked in Q3, and the Mag 7 may contract: Synergy' (InvestmentNews 12/2) | title only; same source as the 11/27 Synergy title on 20261127-019 | VULCAN | combo:VULCAN/capex-guide |
| 9 | Lane: 'Tencent, Alibaba, ByteDance reportedly shift 2027 NVIDIA budgets toward domestic chips as U.S. curbs tighten' (Howl.Link 12/2) | title only, low-tier relay; not found by my search on the BOARD | VULCAN, ZHAO | combo:VULCAN/export-controls |
| 10 | Lane: 'Europe power prices surge to 2022 high as wind output collapses' (Bloomberg 12/2) | title only | WATT, HANS | combo:HANS/energy |
| 11 | Lane: ECB's Kocher: November inflation drop won't change the rate-hike outlook (12/2); BoE's Breeden: December hike 'in play' (Reuters 12/1, repeat of 20261201-037) | titles only | HANS | combo:HANS/ecb-path |
| 12 | Lane: BBC 'Open second bank account in case of cyber shutdown, Britons told' (12/2); Credit Union Daily: TruStage says it restored lending services for about 700 credit unions, claims and servicing backlogs remain (12/2) | titles only; TruStage follows 20261201-039 | CYPHER | combo:CYPHER/bank-supplier |
| 13 | Lane: SAP weighing 10,000 layoffs (HR Executive, 'reports say'); Playtika -15%; Ohio WARN 500+ in November | titles only | LABOR | combo:LABOR/white-collar |
| 14 | Lane: Dangote refinery Nigeria IPO raised about 2B (WSJ), fell after debut (Bloomberg); 'Diesel major Russia turns to imports amid refinery strikes' (Rigzone) | titles only | BRENT; OSPREY | combo:OSPREY/strike-campaign |
| 15 | Lane: Buffett tributes: 'Obama and Clinton lead tributes' (BBC), 'Bill Gates and Jamie Dimon lead tributes' (FT) | titles only; two more outlets' headlines treat the death as fact; card 006 stands; no Berkshire statement read | HENRY | follow-on to 006 |
| 16 | Flood check (step 7j, run before 09:55 ET): St. Johns warnings updated 08:32 to 08:47 ET; Sanford 9.2 steady through the week; DeLand 6.5, crest 6.6 Thu then 6.4 to 6.5; Astor 4.3 (homes line 4.5 not reached), falling to about 4.0 early next week; Above Lake Harney 12.8 falling; Cocoa 17.9 falling to 17.2. Records were already exceeded (carded 20261129-007); no new record, no line reached. California: Inyo flood warning (expired 08:00 PST), Lake Havasu area flood watch to 16:00 PST | NWS api.weather.gov texts read | CORAL (FL), AEOLUS | unchanged from 008 |

Gulf-theater-4 lane query (PROME's, first batch): 11 titles; 0 new hull events; about 6 of 11 noise (three copies of the New Orleans river-cruise tanker story, a DAZN football match in Dibba, a Caribbean drug-boat strike, Musandam tourism). Reported to PROME separately.
