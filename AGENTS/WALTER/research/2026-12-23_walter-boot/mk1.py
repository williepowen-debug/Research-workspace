import json
C=[]
def card(n,slug,title,body,source,origin,action,info,prec,typ,conf,lang,cluster,domain,ents,summ,note="",**k):
    C.append(dict(id=f"SIG-W-20261223-{n:03d}",slug=slug,title=title,body=body,source=source,origin=origin,action=action,info=info,precedence=prec,signal_type=typ,confidence=conf,confidence_language=lang,cluster=cluster,domain=domain,entities=ents,dispatch_note=note or "Boot dispatch.",route_origin=", ".join(origin),route_summary=summ,**k))

card(1,"Qatari-LNG-carrier-Al-Shamal-hit-in-Arabian-Gulf-Dec-22-owner-confirmed-damage-UKMTO-265-crew-safe-and-Brent-Feb-down-3.6pct-after-Trump-says-no-immediate-plan-on-Iran-FALCON-BRENT",
"Qatari gas tanker Al Shamal hit in the Arabian Gulf on Dec 22, owner confirms damage, crew safe; oil down about 3.6% on Dec 23 after Trump says there is no immediate plan to strike Iran",
"""# Another Qatari gas ship is hit on the day oil rose; oil gives it back on Trump's words

| Item | What is stated | Status |
|---|---|---|
| **Al Shamal, LNG carrier** | Nakilat (Qatar Gas Transport): its jointly owned ship "was hit by an unidentified object in the Arabian Gulf on Tuesday" (Dec 22). It "has sustained damage"; no crew hurt; pollution check still open | Peninsula Qatar / QNA copy of the owner's statement, read [P] |
| **UKMTO 265-26** (issued Dec 23, time-late) | An LNG tanker in the Arabian Gulf struck by an unknown projectile on Dec 22; crew safe; damage being assessed; no environmental impact. Reporter: the Master. Ship not named | Read at the email [P]; the attached PDF was not opened |
| **Iran, Trump** | After meeting Israel's prime minister Eisenkot, Trump said there are no immediate plans regarding Iran | Reuters copy at Arab News, Dec 23, read [P] |
| **Mine claim** | "Two oil tankers hit mines near Khasab" (Mehr, Dec 23) | Title only, page not read. IRANIAN CLAIM ONLY |

**Do not merge:**
- 265 and Al Shamal are probably one event (same ship type, sea and day). UKMTO names no ship, so this is an inference.
- Al Shamal is **not** the LNG tanker of UKMTO 261 (GasLog Greece, off Khor Fakkan, Gulf of Oman; card 20261222-001). Two gas carriers were hit on Dec 22, one on each side of the Strait.

**Oil:** February Brent (BZG27) 90.49 and February WTI (CLG27) 80.94 on vendor bars of 10:20 ET Dec 23, against 93.90 and 84.34 on the same vendor for Dec 22: down about 3.6% and 4.0%. Not settles. Reuters gives three causes: Trump's remark, a firmer dollar, and an unexpected rise in US crude stocks, in thin holiday trading. TTF gas fell too (67.18 from 70.09, vendor). The market is pricing the statement, not the ships.

**So what:** the price fell while the shipping record got worse. "No immediate plan" is a statement about US intent, not a ceasefire and not an Iranian commitment. The Guards have promised to answer the Dec 21 Iraq strike (titles only, pages not read).

**Gates:** no sinking, no mine confirmed by a non-Iranian source, no US naval vessel. `anchor_unverified_as_of: 2026-12-20` (last full Iran sweep).

**ACTION FALCON:** census Al Shamal, rule whether it is UKMTO 265, and grade your Qatari-linked-hull view, which stood at NO so far for the window to Dec 22. **By:** your next session.""",
"UKMTO WARNING 265-26 email, read 2026-12-23; The Peninsula Qatar (QNA) 2026-12-22; Reuters via Arab News 2026-12-23 06:48Z; vendor bars 10:20 ET",
["UKMTO","RESEARCH-INTAKE"],["FALCON"],["BRENT","HANS","HAWK","NEXUS","RED","PROME"],"PRIORITY","event",0.9,"owner's statement read; UKMTO match inferred","IRAN_HORMUZ","GEOPOL_ENERGY",["Nakilat","Al Shamal","UKMTO"],
"Qatari LNG carrier Al Shamal hit Dec 22 (owner), probably UKMTO 265; Brent Feb about -3.6% on Trump no-immediate-plan","Iran guards read whole. Clock, no-merge and mine-claim blocks applied.")

card(2,"Florida-Panhandle-flash-flooding-under-way-Dec-23-five-considerable-warnings-up-to-6-inches-fallen-Shoal-River-crest-forecast-10.3-ft-over-10.0-trailer-flood-level-no-emergency-declared-CORAL",
"Florida Panhandle, Dec 23: flash flooding is under way, with five warnings tagged 'considerable' and up to 6 inches fallen; the Shoal River forecast is now 10.3 ft, above the level where trailers flood",
"""# The forecast flood has arrived; no flash flood emergency so far

National Weather Service text read at 10:32 ET Dec 23 (15:32Z).

| Area | Rain already fallen | More expected | Until |
|---|---|---|---|
| **Washington County** (Vernon) CONSIDERABLE | 4 to 6 in | 2 to 3 in | 12:15 ET |
| **S Okaloosa, SE Santa Rosa** CONSIDERABLE (Fort Walton Beach, Destin and Niceville are in the warned area per an alert relay) | 3 to 5 in, rates of 4 to 5 in an hour | 2 to 3 in | 13:00 ET |
| **SW Walton** (Freeport, Eglin) CONSIDERABLE | 3 to 5 in | 1 to 3 in | 11:45 ET |
| **Jackson County** (Marianna) CONSIDERABLE | 3 to 5 in | 2 to 4 in | 12:45 ET |
| **NW Gadsden** and nearby Georgia CONSIDERABLE | 3 to 4 in | 2 to 4 in | 13:30 ET |
| Seven other flash flood warnings, incl. Escambia, Holmes, Bay, Calhoun, Liberty | 2 to 4 in where stated | up to 5 in | latest 15:15 ET |

The five carry the words "life threatening flash flooding".

| River | Now | Forecast crest | What that level does |
|---|---|---|---|
| **Shoal River, Crestview** | 5.8 ft (09:15 ET) | **10.3 ft Friday morning, Dec 25** (9.6 on card 20261222-025) | At 10.0 ft: "some flooding of trailers", water surrounds a home. At 11.0 ft two named areas are threatened |
| Perdido, Barrineau Park | 6.8 ft | 14.8 ft tonight | At 14.0 ft: bridge roadway floods |
| Blackwater, Baker | 5.0 ft | 12.2 ft Thursday | Secondary roads |
| Shoal River, Mossy Head | 7.8 ft | 15.5 ft Thursday morning | Woods; bridge road at 16.0 ft |
| Big Coldwater, Milton | 5.7 ft | 10.5 ft Thursday | Fish camps |

A Tornado Warning (Franklin, Wakulla) ran to 11:15 ET on radar rotation, and a Tornado Watch covers 15 Florida counties to 13:00 ET.

**Not found:** a flash flood emergency, a disaster declaration, rescues, evacuations or counts of damaged homes. One news search covered the last three; absence there is weak evidence.

**St. Johns lines not reached:** Sanford 8.19 of 9.5 ft, Astor 4.04 of 4.5, Cocoa 16.55 of 17.2. DeLand is steady at 6.0 ft in major flood; the text says it "approaches the flood of record", not that it set one.

**So what:** this is flash flooding in towns, and standard homeowners policies generally exclude flood. The river part is still minor. Nothing is watched between WALTER sessions.

**ACTION CORAL:** use 10.3 ft in place of 025's 9.6, and name any insured housing or loan exposure in Okaloosa, Walton, Washington and Jackson counties. **By:** your next session.""",
"NWS Mobile and Tallahassee warnings via api.weather.gov, read 2026-12-23T15:32Z; NOAA gauge CRVF1; AGENTS/WALTER/tools/flood_alerts.py",
["NWS"],["CORAL"],["AEOLUS","REGINALD"],"ROUTINE","event",0.95,"warnings read at source","CLIMATE_MACRO","CLIMATE_PHYSICAL",["Okaloosa County","Walton County","Washington County","Shoal River"],
"Panhandle flash flooding under way, five considerable-tag warnings; Shoal River crest 10.3 ft over trailer-flood level; no emergency")

card(3,"Data-Dec-23-core-PCE-0.2pct-on-month-3.4pct-on-year-from-3.3-not-over-HENRY-hot-line-saving-rate-4.2pct-real-spending-0.3-Q3-GDP-4.3pct-third-estimate-durable-goods-minus-1.6pct-HENRY-CARL-ISHM",
"Data, Dec 23: core PCE inflation +0.2% on the month and 3.4% on the year; saving rate 4.2%; Q3 growth 4.3%; durable goods orders down 1.6%",
"""# Inflation is firmer on the year, not hot on the month; the consumer is still spending

| Release (Nov unless stated) | Now | Prior | Line |
|---|---|---|---|
| **Core PCE, month** | **+0.2%** | +0.3% | HENRY fires at 0.4 or higher: **not fired** |
| **Core PCE, year** | **3.4%** | 3.3% as first carried by HENRY | no line found |
| Headline PCE, month / year | +0.1% / 3.8% | +0.3% / not read | |
| **Saving rate** | **4.2%** | 4.1% first print for October | CARL's CRL-32 needs 3.8% or lower: **not met on this leg** |
| Personal income / spending | +0.3% / +0.4% | +0.8% / +0.2% | |
| Real spending / real disposable income | +0.3% / +0.3% | -0.1% / +0.5% | |
| **GDP, Q3, third estimate** | **+4.3% annual rate** | Q2 +2.2% | |
| **Durable goods orders** | **-1.6%** to $340.6B | +0.1% | first fall after five rises |
| Durables ex-transportation | -0.2% | not read | |

**Read together:** the month-on-month inflation figure gives the Fed no new reason to hike; the 3.4% annual rate gives it no reason to ease. Real spending recovered from October's -0.1%. Transportation equipment was $5.1B of the $5.7B durable goods fall.

**Limits:** October real spending is now -0.1%; CARL carried 0.0 on the first print. Not read: core capital goods, GDP deflators, corporate profits. 10-year yield about 5.02% on the vendor index at 09:15 ET, little changed.

**ACTION HENRY:** grade the core PCE letter. **ACTION CARL:** final grade of CRL-32 (docket row due today). **ACTION ISHM:** durable goods, on your Dec 23 wake. **By:** your next session.""",
"BEA Personal Income and Outlays, November 2026, and BEA GDP page (third estimate), read 2026-12-23T15:31Z; Census advance durable goods (M3), read 15:31Z",
["BEA","Census"],["HENRY","CARL","ISHM"],["BOND","KREW","QUBE","RED","PROME"],"PRIORITY","data",0.98,"read at the issuer","CONSUMER_STAGFLATION","MACRO",["BEA","Census Bureau"],
"Core PCE +0.2/3.4% y/y, saving 4.2%, GDP Q3 4.3%, durables -1.6%; HENRY letter not fired, CRL-32 not met on the saving leg")

card(4,"New-home-sales-562000-in-November-down-25.8pct-on-year-October-cut-to-632000-from-701000-supply-10.1-months-South-341000-from-440000-HOM-13-letter-under-650000-met-HOMER",
"New-home sales fell to a 562,000 annual rate in November, 25.8% below a year ago; October was cut from 701,000 to 632,000, and supply is 10.1 months",
"""# October's surprise jump has mostly been revised away, and November is lower still

| Census, November 2026 | Now | Compare | Significant? |
|---|---|---|---|
| **Sales, annual rate** | **562,000** | 757,000 a year ago: **-25.8%** (±9.5) | **yes** |
| On the month | -11.1% (±11.5) | October 632,000 | no, just short |
| **October, revised** | **632,000** | first printed 701,000 | |
| September, revised | 615,000 | 614,000 | |
| **Months of supply** | **10.1** | 8.9 in October, 7.7 a year ago (+31.2%, ±17.1) | on the year, yes |
| Homes for sale | 471,000 | 470,000 | no |
| **South** | **341,000** | 440,000 in October, 460,000 a year ago | error band not read |
| West / Midwest / Northeast | 104,000 / 88,000 / 29,000 | 91,000 / 86,000 / 15,000 | |
| Median price | $411,800 | +2.3% on the year (±6.5) | no |

**So what:** homes for sale barely moved. Supply rose because buyers left. The South carried October's jump and gave it back, which fits KB Home's Southeast orders (down 26%, card 20261222-017) and the builder index at 24 (20261216-005). Median price is up, but the mix of homes sold moves it, so it does not show pricing power.

**Limits:** Census revises the first figure by about 6.7% on average, and October shows how large it can be. One month is not a trend by Census's own rule (four months). Census changes its sample with the January data, published Feb 24.

**HOMER's call HOM-13** (below 650,000, 60%): the figure is below the line. HOMER grades.

**ACTION HOMER:** grade HOM-13 and restate the October row (701,000 is superseded). **By:** your next session.""",
"US Census Bureau and HUD, CB26-205, PDF and tables, 2026-12-23 10:00 ET, read 15:33Z",
["Census"],["HOMER"],["REGINALD","CORAL","CARL","HENRY","OZK","WAL","RED","PROME"],"PRIORITY","data",0.98,"read at the issuer","BANK_COLLATERAL","HOUSING",["US Census Bureau"],
"New-home sales 562K, -25.8% y/y; Oct revised 701K to 632K; supply 10.1 months; HOM-13 line met, HOMER grades")

card(5,"Western-Alliance-Bank-added-to-NY-Fed-Standing-Repo-counterparties-effective-Dec-22-access-not-use-facility-use-2M-that-day-per-LIQUID-WAL-REGINALD",
"Western Alliance Bank can now borrow overnight from the New York Fed's Standing Repo facility (effective Dec 22): access, not use",
"""# A new funding backstop for Western Alliance, with no sign it has been used

| | |
|---|---|
| What | Western Alliance Bank was added to the Standing Repo counterparty list, effective Dec 22 |
| What it allows | Overnight borrowing from the Fed against Treasuries and agency securities |
| What it does **not** show | Why it joined, or that it has borrowed. Total facility use on Dec 22 was $0.002B |
| Peers added in 2026 | DNB (Dec 11), Old National (Aug 14), DZ Bank (Aug 4), TD (Jun 23) |

**So what:** LIQUID's read is that one addition among several this year is not a stress sign. It bears on cash access, not on loan losses. No LIQUID gate moves.

**No ask.**""",
"LIQUID packet 2026-12-22 21:42 ET, citing newyorkfed.org standing-repo-counterparties, read by LIQUID 21:41 ET Dec 22",
["LIQUID"],[],["WAL","REGINALD","FLG","KREW"],"ROUTINE","event",0.95,"owner's read of the NY Fed page","FED_FRAMEWORK","BANKING",["Western Alliance Bank","New York Fed"],
"Western Alliance joins Standing Repo counterparties Dec 22; access not use")

card(6,"Flagstar-pushing-sale-of-700-unit-Bronx-Park-East-rent-regulated-complex-Eastdil-hired-per-Bloomberg-via-Real-Deal-summary-page-not-read-rent-freeze-upheld-in-November-FLG-CREED-HOMER",
"Flagstar is reported to be pushing the sale of the 700-unit Bronx Park East complex, a test of what rent-regulated buildings fetch under the rent freeze",
"""# A price test for Flagstar's rent-regulated loans may be coming

| What | Standing |
|---|---|
| Flagstar is pushing for the sale of Bronx Park East, 700 units in Allerton, and Eastdil Secured is marketing it | The Real Deal, Dec 16, citing Bloomberg: search summary, page not read |
| The complex is exempt from property tax through 2063 under an affordability program | same, page not read |
| Crain's (Dec 16) says the freeze helped push "a Bronx complex" to a distressed sale; it did not name it in what circulated | Bushwick Daily, search summary, page not read. **Same property is likely, not confirmed** |
| A judge dismissed the landlords' suit against the two-year freeze in November; landlords seek an appeal | same, page not read |

**Not known:** the loan amount, whether it is in default, the asking price, or any bid.

**So what:** a sale would put a public price on this kind of collateral. The tax exemption makes this building better than most, so a weak price here would be worse news for the rest of the book than it looks.

**ACTION FLG:** confirm the loan (size, status, reserve) at the source and say what price would matter. **By:** your next session.""",
"Search summaries of The Real Deal 2026-12-16 (citing Bloomberg) and Bushwick Daily 2026-12-23; Research-Intake batch 2026-12-23 title 13",
["RESEARCH-INTAKE"],["FLG"],["CREED","HOMER","REGINALD"],"ROUTINE","event",0.6,"secondhand, pages not read","BANK_COLLATERAL","CRE",["Flagstar","Bronx Park East","Eastdil Secured"],
"Flagstar pushing sale of 700-unit Bronx Park East (Bloomberg via Real Deal summary, unread); FLG to confirm loan",
"therealdeal.com is on the stop list and was not opened.",extra_fm={"case":["Bronx Park East, Bronx NY"]})

card(7,"Small-items-Dec-23-morning-USA-Rare-Earth-says-1.6B-federal-deal-could-default-Palm-Coast-layoffs-from-Amendment-3-Nvidia-chips-in-Iranian-drones-NYT-Capital-One-Cars.com-993M-Cuba-no-immediate-situation",
"Small items, Dec 23 morning: federal rare-earth deal at risk, first Florida city layoffs tied to Amendment 3, Nvidia chips in Iranian drones, Capital One buys Cars.com, and more",
"""# Small items, Dec 23 morning

"Title only" and "page not read" mean exactly that.

| # | Item | Owner | Tag |
|---|---|---|---|
| 1 | **USA Rare Earth** says its 2027 plan does not match its $1.6B Commerce deal, which Commerce could treat as a default. No default declared. Stock closed at $4.69 on Dec 22, down about 26% in two days (search summary, page not read) | ZHAO, HAWK | combo:none |
| 2 | **Palm Coast, Florida** offers 500-plus staff $5,000 to $20,000 to leave and expects layoffs: it must cut $17M of an $88M general fund because of **Amendment 3**. The manager also expects a higher tax rate and new fees. FlaglerLive, Dec 22, read [P] | CORAL, LABOR | combo:CORAL/amendment-3 |
| 3 | **Nvidia chips found in Iranian drones** used against US forces, New York Times, Dec 22 (post read, article not read). Different from the early-December satellite story | VULCAN, HAWK | combo:VULCAN/export-controls |
| 4 | **Nvidia ratings:** no Moody's or Fitch move found after S&P's cut to AA-. Moody's last acted Nov 18 (Aa1 affirmed, outlook to stable); Fitch does not appear to rate it (search summary, page not read) | VULCAN | combo:VULCAN/nvidia-credit |
| 5 | **Capital One buys Cars.com** for $17 a share, about $993M in cash, announced Dec 21, closing Q1 2027 (search summary, page not read) | GIBBS, OTTO | combo:none |
| 6 | **Cuba:** Trump told Politico no "immediate situation" needs US action; Fox says the Guantanamo training has begun (search summary, page not read). Softens 20261222-022, does not cancel it | CORAL, MARCO, CRUISE | combo:none |
| 7 | **Iraq:** the Guards vow a "firm and harsh response" to the Dec 21 strike (title only). Al Arabiya cites a US official saying US forces did it (search summary, page not read); Iraq ordered an investigation (Asharq Al-Awsat, read [P]) | FALCON, HAWK | combo:FALCON/iraq |
| 8 | **Sanaa:** a strike killed 17; Houthis and the Yemeni government blame each other (BBC and Reuters, titles only) | FALCON | combo:FALCON/yemen |
| 9 | **Russian strikes** kill at least 10 in Ukraine on the eve of a Christmas ceasefire (BBC, title only) | OSPREY | combo:none |
| 10 | **Japan** drafts a record 151.7 trillion yen budget for FY2027; Bank of Japan minutes show members agree to keep raising rates (Kyodo and FXStreet, titles only). Dollar-yen 161.85, vendor, 10:30 ET | SAM | combo:SAM/jgb |
| 11 | **42% of 2027 fixed-rate CMBS maturities can't refinance**, from a test of $40.1B of loans (Yahoo / CRE Daily alert snippet only) | CREED | combo:CREED/maturity-wall |
| 12 | **32 Avenue of the Americas, NYC:** OpenAI leased 190,100 sq ft in a building 57% occupied through September; its $425M loan was modified and runs to Nov 2027 (Trepp email, read [P]) | CREED | combo:CREED/office |
| 13 | **Mall of America:** $1.39B loan still paying, extended to Sept 2028, cash flow about 30% under the original estimate (Trepp email, read [P]) | CREED | combo:CREED/malls |
| 14 | **Commercial property sales fell 27% in November** (GlobeSt), yet are up 35% to $653B for the year through November (The Real Deal): alert snippets only, bases may differ | CREED | combo:CREED/sales |
| 15 | **New York** quadruples registration fees for mortgage servicers and writes free foreclosure counsel into law (National Mortgage News, read [P]) | HOMER | combo:HOMER/servicers |
| 16 | **Reciprocal deposits** passed $500B in Q3; smaller banks hold 82% (St. Louis Fed alert snippet only) | REGINALD, LIQUID | combo:REGINALD/deposits |
| 17 | **OZK preferred stock** at a 52-week low of $13.96: this is the 4.625% preferred, not the common (alert snippet only) | OZK | combo:OZK/preferred |
| 18 | **Memory chips:** Samsung put at 40% of 2027 HBM; The Information says the shortage may last to 2030 (titles only) | VULCAN | combo:VULCAN/memory |
| 19 | **Silver:** 25 million ounces left COMEX vaults in two weeks (FXStreet, title only) | MIDAS | combo:none |
| 20 | **El Nino** to peak in January and stay strong for months, UN weather agency (Al Jazeera, title only) | AEOLUS, CORAL, FERT | combo:AEOLUS/enso |
| 21 | **Cyber:** Dicker Data breach aimed at 62 Microsoft customers; suit over an IBC Bank breach (titles only) | CYPHER | combo:none |
| 22 | **PwC** executives work to contain an accounting fraud in Japan (FT, title only) | SHADE, SAM | combo:none |
| 23 | **Eagle Bancorp (EGBN)** 8-K, Dec 22: a director retires Mar 1, no disagreement. Read at EDGAR [P]. **Not a signal** | REGINALD | combo:none |

**PJM bookmarks:** the auction shortfall is a repeat of 20261222-016 and -019. New from PJM's own page: the 16,313 MW gap **leaves out** supply that some utilities secured beyond their current obligation, so it overstates the physical gap by an amount PJM does not give in the page shown (WATT).

**No ask.**""",
"Research-Intake data/2026-12-23/news.json (2b1dae8); Will's X bookmarks (6, scan 15:30Z); Will's Gmail newsletters Dec 22-23; EDGAR 0001050441-26-000117",
["RESEARCH-INTAKE","Will's X bookmarks","Gmail"],[],["ZHAO","VULCAN","CORAL","LABOR","HAWK","GIBBS","OTTO","MARCO","CRUISE","FALCON","OSPREY","SAM","CREED","HOMER","REGINALD","LIQUID","OZK","MIDAS","AEOLUS","FERT","CYPHER","SHADE","WATT"],"ROUTINE","event",0.7,"mixed; standing given per row","MISC","MULTI",["USA Rare Earth","Palm Coast","Nvidia","Capital One"],
"Small items Dec 23 morning, 23 rows plus a PJM bookmark note")
json.dump(C,open('AGENTS/WALTER/research/2026-12-23_walter-boot/cards.json','w'),indent=1)
