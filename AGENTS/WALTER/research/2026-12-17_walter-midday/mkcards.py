import json
D='AGENTS/WALTER/research/2026-12-17_walter-midday/'
def c(n,**k):
    k['id']='SIG-W-20261217-%03d'%n; return k
C=[
c(1,slug='ECB-raises-deposit-rate-to-2.75-Dec-17-HANS-T-04-line-MET-effective-Dec-23-not-pre-committing-HANS-LIQUID',
 title='The ECB raised its deposit rate a quarter point to 2.75% on Thu 12/17, which meets the registered line HANS-T-04 (2.75 or higher)',
 body="""# ECB hike meets HANS-T-04

| Item | Reading |
|---|---|
| Deposit rate | **2.75%**, from 2.50% (main 2.90%, marginal 3.15%), effective 12/23 |
| Line | HANS-T-04: 2.75 or higher, one event. **MET on the decision** |
| Guidance | 'Not pre-committing to a particular rate path'; growth risks down, inflation risks up but 'more balanced' |
| Staff inflation | 3.1% in 2026 and 2027, 2.3% in 2028; core 2.8% in 2027 |
| Market, about 12:50 ET | Euro $1.072, -0.4%; Bund 10-year 3.19%, +9 bp (Trading Economics, intraday) |

Expected: HANS had 88%. The euro fell on the day; cause not tested.

**Action:** HANS: grade T-04 and HNS-13. LIQUID: judge any funding consequence.
""",
 source='ECB press release ecb.mp261217 and statement ecb.is261217, 2026-12-17, read 17:47Z and 17:51Z; tradingeconomics.com Bund page 12/17; vendor EURUSD 12:50 ET',
 origin=['WALTER step 7i'],action=['HANS','LIQUID'],info=['BOND','SAM','HENRY','BRENT','NEXUS','RED','PROME'],
 precedence='IMMEDIATE',signal_type='threshold-crossed',confidence=0.98,confidence_language='confirmed: ECB release read',
 cluster='FED_FRAMEWORK',domain='EUROPE_MACRO',entities=['ECB','HANS-T-04','HNS-13','EURUSD','Bund'],
 dispatch_note='IMMEDIATE: registered line HANS-T-04 met (charter 6c). Widely expected; not FLASH.',
 route_origin='ECB release',route_summary='ECB deposit rate 2.75 from 2.50; HANS-T-04 MET; effective 12/23; no pre-commitment'),
c(2,slug='Bank-of-England-holds-4pct-on-5-4-vote-and-euro-area-core-inflation-final-2.4-first-of-two-exit-prints-HANS-T-16-motor-fuel-down-5.8pct-T-15b-not-met-HANS',
 title='Bank of England held at 4% on a 5-4 vote against an expected hike, and euro-area November core inflation is final at 2.4%, the first of two prints needed to close HANS-T-16',
 body="""# Bank of England and euro-area inflation, Thu 12/17

| Item | Reading | Against the registered row |
|---|---|---|
| Bank of England | **Held 4.00%, 5-4**; four voted for 4.25%. 'A further increase as soon as February is possible' | none registered; a hike was about 80% priced (CNBC 12/16, seen in a search summary, page not read) |
| UK inflation in its summary | 3.6% November, services 3.7%, expected near 4% by mid-2027 | - |
| Euro-area core, November FINAL | **2.4%** (October 2.6%) | **HANS-T-16 exit count 1 of 2** (needs two finals under 2.5). Earliest close is the December final in January |
| Euro-area headline, final | 3.7% (October 4.0%); energy 17.9% (21.0%); services 3.1% | - |
| Motor fuel CP0722 | **-5.8% on the month** (October -1.5%); +20.5% on the year | **HANS-T-15 leg (b) not met**: no upward break from falling oil |
| Bond yields, intraday (Trading Economics) | UK 10-year 5.05, UK 30-year 5.58, Bund 3.19, France 10-year 4.54 | T-06 (over 5.50) and T-13 (over 6.00) not met; Bund stays over the 3.00 watch. France-Germany gap about 135 bp, T-10 stays open |

The ECB decision is on 20261217-001.

**Limits:** these are WALTER's comparisons, not grades. T-10 is graded on HANS's own screen, not Trading Economics.

**Action:** HANS: grade T-16's first exit print, T-15 leg (b) and the Bank of England row.
""",
 source='bankofengland.co.uk December 2026 summary and minutes; Eurostat 2-17122026-ap; Eurostat API prc_hicp_minr CP0722 updated 2026-12-17 11:00 CET; tradingeconomics.com yield pages; all read 17:47Z to 17:50Z',
 origin=['WALTER step 7i'],action=['HANS'],info=['BOND','LIQUID','HENRY','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.97,confidence_language='confirmed: official releases read; yields are vendor intraday',
 cluster='FED_FRAMEWORK',domain='EUROPE_MACRO',entities=['Bank of England','Eurostat','HANS-T-16','HANS-T-15','gilts'],
 dispatch_note='PRIORITY: registered row HANS-T-16 exit count starts.',
 route_origin='BoE and Eurostat releases',route_summary='BoE held 4% 5-4; EA core final 2.4 = T-16 exit 1 of 2; CP0722 -5.8 m/m, T-15b not met'),
c(3,slug='Reuters-sources-count-eight-tankers-hit-in-24-hours-most-in-a-day-since-the-war-began-plus-a-new-Hormuz-strike-reported-Dec-17-LILAC-still-unclaimed-Brent-Feb-about-89-FALCON-BRENT',
 title='Reuters sources count at least eight oil tankers hit in 24 hours, the most in one day since the war began; a further tanker was struck in Hormuz; nobody has claimed the LILAC; Brent February about $89',
 body="""# Gulf shipping, Thu 12/17

| Item | What is stated | Source |
|---|---|---|
| **Count** | Iran hit **at least eight** oil tankers in the last 24 hours, the most in a day since February; six carried crude | Unnamed maritime security sources, Reuters |
| What Reuters lists | Two near Basra (one ablaze), at least two in the Fujairah ship-to-ship area, one in Hormuz 'early on Thursday'. It does not list or name all eight | Reuters |
| **Newest strike** | Tanker hit by an unknown projectile in Hormuz, reported by its master; no ship name, no crew status in the alert. **Date conflict:** Reuters and ABC say Thursday morning; another report says the event was Wed 12/16 | ABC; search summary of a Mehr or WANA copy, page not read |
| LILAC | Houthis suspected by security sources; **no claim and no official attribution**. An analyst says they 'may never' claim it. A Djibouti minister says it was empty | Reuters; Latin Times citing Daily Sabah |
| LILAC missing | Four (Indian minister) or seven (Djibouti); the gap equals the three guards | ABC, Reuters, Latin Times |
| US ships | An Iranian army study centre head says pre-emptive action against US blockade ships may come 'in the near future'. **No attack on a US ship found** | Reuters |
| Guards Navy claim (030) | Still unverified; no ship names found | Reuters |
| Loading halt or port closure | None found | pages read |

**Do not add eight to the ledger.** Most of these are probably the ships already on 20261216-003, -023 and -028. Whether the count includes LILAC is not stated; the article treats it separately.

**Price:** Brent February **$88.94** at 12:41 ET (vendor, high 89.72) against 86.18 at the 12/16 close, +3.2%. WTI January $81.05, +3.5%. Diesel February +3.4%. Not settlements.

**Limits:** the UKMTO page is a stopped site and was not opened.

**Action:** FALCON: reconcile the eight with your rows, and settle whether the Hormuz hit is 12/16 or 12/17. BRENT: judge whether two days of gains change your February read.
""",
 source='Reuters (Saul) via kfgo.com 2026-12-17 08:50 local and arabnews.com 3016815; abcnews.com live updates 11:30 ET; latintimes.com 602963; vendor quotes 12:41 ET; read 17:47Z to 17:51Z',
 origin=['WALTER boot sweep'],action=['FALCON','BRENT'],info=['HAWK','SAM','NEXUS','HENRY','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.75,confidence_language='reports: one Reuters article on unnamed sources for the count',
 cluster='IRAN_HORMUZ',domain='GEOPOL_ENERGY',entities=['Strait of Hormuz','Fujairah','Basra','LILAC','Houthis','Brent','BZG27','UKMTO'],
 dispatch_note='PRIORITY: bears on GATE-FALCON-001 override and the FALCON loss ledger. Not IMMEDIATE: no attribution, no US ship, no loading halt, no price line. Guard file read whole 12/17; ADD#26 five-point rule applied, nothing merged.',
 route_origin='Reuters, ABC',route_summary='Reuters sources: 8 tankers hit in 24h, war record; new Hormuz strike, date conflict; LILAC unclaimed; Brent Feb 88.94'),
c(4,slug='Iraq-says-it-controls-Jurf-al-Sakhar-after-Kataib-Hezbollah-withdraws-without-a-fight-Dec-17-181-drones-seized-near-Baghdad-completion-not-confirmed-FALCON',
 title='Iraq says its forces control Jurf al-Sakhar after Kataib Hezbollah withdrew without fighting on Thu 12/17, a day before the deadline; whether the group has really disbanded is open',
 body="""# Iraq: the stand-off eases

| Item | Reading |
|---|---|
| **Government statement** | Interior Ministry: federal police, army and PMF have 'taken full control' of the town, 'smoothly and without any violations' |
| Brigades 45, 46, 47 | Going to camps in Balad, Al Khalis and Karbala under police escort. Government says about 4,000 members already joined other PMF units |
| Weapons | Separate raid: 181 drones plus missiles and warheads seized at three warehouses outside Baghdad |
| **Still open** | How many complied, whether it is complete, and the group's final position. It has units outside the PMF. Its spokesman had called the order 'impulsive', and other reports quote members saying they would not leave (search summary, page not read) |

**Update to 20261215-032 and 20261216-002**, where the group refused to leave and asked for six months.

**Why it matters:** less risk of fighting near Baghdad. It does not show that drone attacks on tankers off Basra will stop; nobody has been named for those.

**Limits:** one article, resting on Iraqi government statements.

**Action:** FALCON: update the Iraq row and say whether the drone seizure bears on the Basra attacks.
""",
 source='thenationalnews.com 2026-12-17 (Sinan Mahmoud, Baghdad), read 17:48Z',
 origin=['WALTER boot sweep'],action=['FALCON'],info=['BRENT','HAWK','RED','PROME'],
 precedence='ROUTINE',signal_type='event',confidence=0.8,confidence_language='reports: one named outlet quoting the Interior Ministry',
 cluster='IRAN_HORMUZ',domain='GEOPOL_ENERGY',entities=['Kataib Hezbollah','Jurf al-Sakhar','Iraq','PMF','Ali Al Zaidi'],
 dispatch_note='ROUTINE: de-escalation on a tracked deadline; no registered line.',
 route_origin='The National',route_summary='Iraq controls Jurf al-Sakhar; KH withdrew without fighting; 181 drones seized; completion unconfirmed'),
c(5,slug='Stocks-Dec-17-midday-S-and-P-up-2.9pct-back-above-HENRY-7037-line-intraday-Nvidia-up-10pct-Lutnick-promises-chip-disable-rule-within-a-month-QQQ-664-at-top-of-bounce-put-band-Micron-after-close-HENRY-VULCAN',
 title='Stocks at midday Thu 12/17: the S&P 500 is up 2.9% and back above the red line at 7,037, led by a 10% rise in Nvidia; press credits a rebound and reported Anthropic orders; Commerce promises a chip-disable rule within a month; Micron reports after the close',
 body="""# Midday rally, Thu 12/17 (vendor quotes about 12:36 to 12:51 ET, not closes)

| Instrument | Now | Against 12/16 close | Line |
|---|---|---|---|
| **S&P 500** | **7,175** | +2.9% | **Above HENRY's red line 7,037.04**; a close above would be the first since 12/11 |
| **QQQ** | **664.34** (high 664.69) | +4.0% | GATE-TERRY-QQQ-BOUNCEPUT-01 needs a close of 652.00 to 664.00. **$0.34 above the top; the close decides** |
| Nvidia | 136.05 | +10.4% | - |
| Micron | 838.91 | +4.6% | reports after the close |
| VIX | 20.65 | from 23.77 | no line near |
| KRE | 61.58 | +1.7% | REG-T-01 and HENRY: close under 60 |
| 10-year yield | 4.98% | +8 bp | stocks and yields up together |
| Copper March | 5.483 | +3.6% | MIDAS's red line for today 5.432; above it now |

**Why, as reported (not tested):** Yahoo ties Nvidia's rise to reports that Anthropic is in talks to buy about $17 billion of its hardware, already on 20261216-024. AP calls it a recovery of losses tied to high interest rates. A Spartan Capital economist told Reuters it rests 'more on technical factors', including Friday's options expiry (search summary, page not read).

**Lutnick at Senate Banking (over by 12:19 ET):** **he expects a rule within the next month** that would make chipmakers build in technology to disable chips diverted to China. He said law enforcement believes Megaspeed diverted 'some chips, not all', and expects former executive Alice Huang to be indicted 'very soon'; the Attorney General would not comment. No licence decision was found. He said an affiliate rule was traded away in the China talks over rare earths.

**New today:** Micron will put $25 billion into an advanced-packaging site at Marcy, New York, online by 2031, and $200 million into Wolfspeed (Yahoo).

**Action:** HENRY: grade the S&P close against 7,037.04. VULCAN: judge the promised chip-disable rule and whether the testimony changes the China-sales view, before Micron's call. TERRY grades the QQQ card at the close (BOARD).
""",
 source='finance.yahoo.com live blog 12/17; AP (Choe) via daytondailynews.com, as of noon ET; nbcnews.com live blog 12:36 ET; vendor quotes pulled 17:51:32Z',
 origin=['WALTER boot sweep'],action=['HENRY','VULCAN'],info=['LIQUID','QUBE','VIOLET','KREW','REGINALD','BOND','MIDAS','CARL','NEXUS','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.85,confidence_language='reports: prices are vendor intraday; causes are press attributions',
 cluster='POSITIONING_VALUATION',domain='MARKET_VOL',entities=['S&P 500','QQQ','Nvidia','Micron','VIX','Lutnick','Megaspeed','Wolfspeed','GATE-TERRY-QQQ-BOUNCEPUT-01'],
 dispatch_note='PRIORITY: HENRY red line (7,037.04) and GATE-TERRY-QQQ-BOUNCEPUT-01 both turn on today\'s close. No registered line crossed on a closing basis.',
 route_origin='Yahoo, AP, NBC, vendor quotes',route_summary='S&P +2.9% above 7,037 intraday; QQQ 664.34 at band top; NVDA +10%; Lutnick: chip-disable rule within a month; Micron after close'),
c(6,slug='US-data-Dec-17-jobless-claims-181K-in-LABOR-band-A-housing-permits-minus-8.2pct-starts-1.191M-Philadelphia-factory-index-2.3-but-new-orders-21.5-LABOR-HOMER-ISHM',
 title='US data Thu 12/17: jobless claims fell to 181,000, housing permits dropped 8.2%, and the Philadelphia factory index slipped to 2.3 while its new orders jumped',
 body="""# US releases, Thu 12/17 08:30 ET

| Release | Reading | Prior | Owner's line |
|---|---|---|---|
| **Initial claims, week to 12/12** | **181,000** | 195,000 (revised from 193,000) | **LABOR band A (185,000 or less): a Kill B leg.** Count is 1 to 2 of 5, or 0 to 1 if the band-B week reset it; the rule does not say |
| Four-week average | 187,000 (my sum of 191, 181, 195 and 181) | 191,750 | T-01 needs over 250,000 |
| Continuing claims, week to 12/05 | 1,683,000 | 1,661,000 first print | - |
| **Building permits, November** | **1,191,000, -8.2%**; single-family 743,000, -4.4% | 1,297,000 revised | no band |
| Housing starts, November | 1,191,000, -7.1% (margin 12.6, not significant); single-family 786,000 | 1,282,000, revised from 1,309,000 | no band |
| Completions, November | 1,109,000, -12.4% (significant) | 1,266,000 | - |
| **Philadelphia Fed, December** | Activity **2.3**; **new orders 21.5**; jobs 5.3; prices paid 51.3; prices received 23.2 | 6.3; -0.4; 11.6; 58.2; 47.0 | ISHM regional tally: 0 of 2 negative on new orders |
| 30-year mortgage, Freddie Mac | 7.15% | 7.23% | - |

**Reading:** few layoffs, weaker homebuilding. Housing is the soft part, in line with the builder index of 24 (20261216-005).

**Limits:** claims and the mortgage rate are read at FRED, not at the issuer. Holiday-season weeks distort claims; LABOR's card covers that.

**Action:** LABOR: grade the frozen 12/17 card. HOMER: record starts and permits. ISHM: add Philadelphia.
""",
 source='FRED ICSA, CCSA, MORTGAGE30US pulled 17:46Z; census.gov CB26-201; philadelphiafed.org MBOS December 2026; read 17:48Z',
 origin=['WALTER step 7i'],action=['LABOR','HOMER','ISHM'],info=['HENRY','CARL','REGINALD','BOND','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.96,confidence_language='confirmed: Census and Philadelphia Fed pages read; claims via FRED',
 cluster='CONSUMER_STAGFLATION',domain='LABOR',entities=['initial claims','Census','building permits','housing starts','Philadelphia Fed','Kill B'],
 dispatch_note='PRIORITY: LABOR registered card band A (Kill B leg).',
 route_origin='FRED, Census, Philadelphia Fed',route_summary='Claims 181K band A; permits -8.2% 1.191M; starts 1.191M; Philly 2.3, orders 21.5'),
c(7,slug='Florida-Realtors-November-single-family-sales-minus-10.8pct-condo-sales-minus-4.6pct-condo-median-295000-8.2-months-supply-CORAL',
 title='Florida November home sales: single-family closings fell 10.8% from a year ago, condo closings fell 4.6%, and condo supply was 8.2 months',
 body="""# Florida Realtors, November 2026 (existing homes)

| | Single-family | Condo and townhouse |
|---|---|---|
| Closed sales, year over year | 15,773, **-10.8%** | 5,818, **-4.6%** |
| Median price | $416,185, +1.5% | **$295,000, -1.4%** |
| Months' supply | 4.6 | **8.2** |
| Active listings, year over year | -5.5% | -7.7% |

A further month of falling single-family sales; October was also down more than 10%. The chief economist cites mortgage rates about a point higher than a year ago. Listings rose modestly from October in both groups.

**Reading:** fewer buyers, not a flood of sellers. Prices are nearly flat statewide; this says nothing about a single county or building.

**Action:** CORAL: rebuild the financed condo ratio from the November print (DOCKET 1177).
""",
 source='prnewswire.com Florida Realtors release 302969503, read 17:49Z',
 origin=['WALTER step 7i'],action=['CORAL'],info=['HOMER','MARCO','REGINALD','RED','PROME'],
 precedence='ROUTINE',signal_type='event',confidence=0.95,confidence_language='confirmed: issuer release read',
 cluster='BANK_COLLATERAL',domain='HOUSING',entities=['Florida Realtors','Florida','condo'],
 dispatch_note='Scheduled print, CORAL DOCKET 1177; no registered line checked by WALTER.',
 route_origin='Florida Realtors',route_summary='FL Nov SF sales -10.8%, condo -4.6%, condo median 295K, 8.2 months supply'),
c(8,slug='Florida-Dec-17-flash-flood-warning-Broward-Fort-Lauderdale-Hollywood-to-13-15-ET-river-forecasts-steady-or-lower-Holder-warning-cancelled-no-registered-line-CORAL',
 title='Florida floods Thu 12/17: a flash flood warning covered Fort Lauderdale and Hollywood to 13:15 ET; river forecasts are steady or lower and no registered line is reached',
 body="""# Florida flood warnings, read 12:50 ET Thu 12/17

| Place | Reading (ft) | Change since 20261216-031 |
|---|---|---|
| **Central Broward: Fort Lauderdale, Hollywood, airport area** | **Flash flood warning 11:52 to 13:15 ET.** 3 to 4 inches fallen, 1 to 3 more possible | new |
| Peace at Arcadia | 11.6, crest 12.0 Fri morning | lower (12.1); 13.0 is the homes level |
| Santa Fe at Fort White | 21.9, crest 24.8 Mon | lower (25.0, the homes-damage level) |
| Santa Fe at High Springs | 33.2, crest 35.8 Sun | lower (35.9) |
| St. Marys at Macclenny | 15.1, falling to 14.0 Sun | lower (14.1) |
| Horse Creek near Arcadia | 13.3, falling | crest passed |
| Withlacoochee at Holder | **warning cancelled** | was 35.1 forecast |
| Steinhatchee at US 19 | 22.2, cresting | water under homes |
| St. Johns: Sanford, Astor, Cocoa | 8.63, 4.30, 16.87 | steady; lines 9.5, 4.5 and 17.2 not reached |

**Limits:** no property damage report was looked for in Broward. Nothing is read between WALTER sessions.

**Action:** CORAL: use these rows in place of 20261216-031 and add Broward.
""",
 source='api.weather.gov Florida warnings read 17:50Z to 17:51Z; flood_alerts.py gauges 16:15Z to 16:30Z',
 origin=['WALTER flood check'],action=['CORAL'],info=['AEOLUS'],
 precedence='ROUTINE',signal_type='event',confidence=0.95,confidence_language='confirmed: warnings read',
 cluster='CLIMATE_MACRO',domain='CLIMATE_MACRO',entities=['Broward','Fort Lauderdale','Hollywood','Peace River','Santa Fe River','St. Johns River'],
 dispatch_note='WQ-809 D (c): new Florida warning (Broward); rivers fold in.',
 route_origin='WALTER flood check',route_summary='Broward flash flood warning to 13:15 ET; rivers steady or lower; no line reached'),
c(9,slug='Small-items-Dec-17-midday-PJM-proposes-dropping-May-2027-capacity-auction-BlackRock-Asia-credit-fund-no-deals-Hong-Kong-1-month-rate-3.77-chip-backed-debt-232bn-title-Cushing-24.2M',
 title='Small items Thu 12/17 midday: PJM proposes to cancel its May 2027 power auction, a BlackRock Asia private-credit fund closed no deals in its extension, Hong Kong one-month money at 3.77%, and others',
 body="""# Small items, Thu 12/17 midday

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **PJM proposes to cancel its May 2027 capacity auction** (for 2030-31) and buy closer to delivery from 2030. Stakeholder workshop 12/21; federal filing targeted for February 2027 | one brief read; Bloomberg's article and PJM's own paper not read | combo:WATT/capacity-market |
| 2 | BlackRock Asia private credit fund completed no new deals during its extended investment period | title only, source not reviewed | combo:BROCK/private-credit |
| 3 | Hong Kong one-month interbank rate 3.76839%, reported highest in over a year; the yuan headed for an 11th losing session although the central bank set its rate stronger than expected for the first time since March | titles only, not read | combo:ZHAO/funding |
| 4 | 'AI chip-backed debt hits $232 billion' | title only, source not reviewed; a $200 billion figure is on 20261214-004 | combo:VULCAN/gpu-finance |
| 5 | Cushing crude stocks 24.234 million barrels, week to 12/11 (24.491 before); the line is under 20 | EIA series read | combo:BRENT/inventories |
| 6 | Iran's statistics centre: economy down 10.8% March to September, oil included; down 4% without oil | Gulf News read, relaying state media | combo:FALCON/iran-economy |
| 7 | 'China signals extension of US trade war truce' | title only, not read | combo:HAWK/us-china |
| 8 | Crypto theft over $10 billion in 2026, against $4.34 billion in 2025; $6.3 billion of it from Binance in October (Chainalysis) | Yahoo read | combo:CYPHER/crypto-theft |

PJM differs from the state complaint on 20261216-027: that asks the federal regulator to change PJM's governance; this is PJM's own plan.

**No action asked.** WATT may want PJM's paper before the 12/21 workshop.
""",
 source='thecircuitry.to brief 12/17; Research-Intake 2026-12-17 titles; EIA v2 API pulled 17:50Z; gulfnews.com 12/17; finance.yahoo.com live blog 12/17',
 origin=['RESEARCH-INTAKE','WALTER boot sweep'],action=[],info=['WATT','VULCAN','BROCK','ZHAO','SAM','BRENT','FALCON','HAWK','CYPHER','RED','PROME'],
 precedence='ROUTINE',signal_type='event',confidence=0.6,confidence_language='mixed: each row states how it was read',
 cluster='MISC',domain='META',entities=['PJM','BlackRock','HIBOR','Cushing','Chainalysis','Binance'],
 dispatch_note='WQ-622 A small-items fold.',
 route_origin='RESEARCH-INTAKE and sweep',route_summary='PJM May 2027 auction cancel proposal; BlackRock Asia fund; HIBOR 3.77; chip debt title; Cushing 24.2M; Iran GDP'),
]
json.dump(C,open(D+'cards.json','w'),indent=1)
for x in C: print(x['id'],len(x['body'].split()),len((x['id']+'-'+x['slug']+'.md').encode()))
