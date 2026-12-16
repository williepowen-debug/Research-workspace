import json
C=[]
C.append(dict(id='SIG-W-20261216-016',
 slug='Cyber-Dec-16-self-spreading-worm-exploits-NemesIIS-Microsoft-confirms-Forbes-Justice-Department-alert-system-breached-Schwab-thinkorswim-desktop-down-since-0429-ET-no-cause-stated-cyberattack-claim-unsupported-CYPHER',
 title="Microsoft confirms a worm is now spreading through the NemesIIS web-server flaw by itself; Forbes reports a Justice Department alert system was breached; Schwab's thinkorswim desktop has been down since about 04:29 ET with no cause given, and the 'Schwab is being cyberattacked' post has no support found",
 body="""# Cyber, Wed 12/16: the Microsoft web-server wave now spreads by itself

| Item | What is stated | Source and standing |
|---|---|---|
| **Worm** | Microsoft confirmed on 12/15 a worm that uses NemesIIS (CVE-2026-142748) to move between unpatched web servers without an operator. ESET disclosed it 12/14 and named it 'NemesIIS Autohunt'; it favours 34 countries, the US and UK among them. Infected count not stated. 'Patching does not remove existing malware or persistence' (Microsoft) | The Record 12/16, page read. Microsoft's and ESET's own pages not opened |
| **Wider count** | Sophos: related activity on more than 1,600 servers at more than 1,200 customers, 12/08 to 12/13 | The Record, page read |
| **Justice Department** | Forbes 12/16: a system that sends emergency alerts to department staff was breached through NemesIIS with the ARTEX tool; databases with staff phone numbers and texts were reached; server offline as of 12/13. Evidence from Gambit Security | Tech Startups copy, page read; Forbes is a stopped site, not opened. The department says only that it 'continues to assess the impact'; it has **not** confirmed data was taken |
| **Counter** | One security firm, SOCRadar, says it has seen no successful breach of a Justice Department system | reported, page not read |
| **Schwab** | thinkorswim **desktop** login failures since about 04:29 ET. Schwab: 'aware of an issue with thinkorswim desktop'; its website, mobile app and thinkorswim web and mobile 'are fully available'. No cause and no repair time given | IBTimes Australia, page read, quoting Schwab's X post |

**Do not relay as:** 'Schwab was cyberattacked'. That is a user post (Will's bookmark, 18:16Z). Nothing found from Schwab or a security firm supports it, and no formal denial was found either. Same-day timing with the wave is not evidence.

**Not new:** the 81 government servers, NASA and Energy, and Trend Micro are on 20261215-007, its correction 036, or your ledger (CYB-INC-133, 134).

**No bank, insurer or payment firm was found named as a NemesIIS victim** in these searches. That is weak evidence, not an all-clear.

**Action, CYPHER:** (1) ledger rows for the worm and the Justice Department report; (2) whether a self-spreading version changes your WAVE-2026-12 read; (3) class the Schwab outage against WAVE-2026-12 row 8 (operator-confirmed outage **tied to the flaw**): on this evidence the outage is confirmed and the tie is not.
""",
 source="therecord.media/nemesiis-autohunt; techstartups.com 2026-12-16 (Justice Department); ibtimes.com.au article 1880655; all read 2026-12-16 about 15:50 ET; Will's X bookmarks 2133291611622932485 and 2133265123506823300",
 origin=['x-bookmark','WALTER own reads'],action=['CYPHER'],info=['REGINALD','SHADE','HAWK','VULCAN','LIQUID','KREW','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.85,confidence_language='reports: worm confirmed by Microsoft per The Record; Justice breach is Forbes plus one research firm; Schwab cause unknown',
 cluster='CYBER',domain='CYBER',entities=['NemesIIS','CVE-2026-142748','Autohunt','Microsoft','ESET','Justice Department','ARTEX','Schwab','SCHW','thinkorswim'],
 dispatch_note="PRIORITY leg 2: bears on CYPHER's registered WAVE-2026-12 row 8, and row 3 for named banks. Two Will bookmarks. source: x-bookmark.",
 route_origin='X-BOOKMARK',route_summary="NemesIIS worm confirmed by Microsoft; Forbes: Justice Dept alert system breached; Schwab thinkorswim desktop down, no cause, cyberattack claim unsupported"))
C.append(dict(id='SIG-W-20261216-017',
 slug='Stellantis-delays-year-end-payments-to-at-least-four-suppliers-into-2027-Bloomberg-one-over-50M-euro-shares-record-low-Barclays-cuts-credit-to-underweight-on-junk-risk-ratings-one-notch-above-OTTO',
 title="Stellantis has pushed year-end payments to at least four parts suppliers into 2027, Bloomberg reports, one of them over 50 million euros. Its shares hit a record low and Barclays cut its bonds on the risk of a fall to junk",
 body="""# Stellantis: supplier payments delayed, credit under pressure (Wed 12/16)

| Item | Figure | Source and standing |
|---|---|---|
| **Supplier payments** | At least four suppliers will not get some year-end payments until 2027; one is worth more than EUR 50M ($54M). Cause given: the company asked for more time and was hard to reach | Bloomberg, unnamed people; read through ZeroHedge's quotation and a Euronews copy on Yahoo. Bloomberg not opened (stopped site) |
| **Company answer** | 'We are working closely with our supplier partners and maintaining open and transparent communication'. It did not deny the delays in what was read | spokesperson via ANSA, Euronews copy, page read |
| **Shares** | NYSE $2.72, -9.9% on the day, lowest in the vendor's three-year record (about 15:50 ET, intraday); Milan EUR 2.582, about -9%, lowest since the 2021 merger | yfinance; Euronews copy |
| **Ratings** | Moody's Baa3, S&P BBB-, both the last step above junk; Fitch BBB; **all three outlooks negative** | Barclays credit note 12/15, first page read (image) |
| **Barclays** | Cut to Underweight from Market Weight on 12/15: production cuts raise the odds of negative cash flow in 2027 and of a downgrade to junk; index selling would add to the widening | same |
| **Credit spread** | 50 bp wider today and 80 bp since his 12/15 post, says Boaz Weinstein, who is **short this credit** and gains if it widens. Default insurance at its dearest since 2020 | his X posts, level not stated; ZeroHedge, no figure given |
| **Counter** | RBC: EUR 43B of industrial liquidity at the end of Q3 and strong backers; enough for 'some years of cash losses' | RBC note quoted by ZeroHedge |
| **Plants** | Melfi (Italy, about 4,400 workers) stops 12/21 to 2/10; this adds to the nine North American sites already carded | Euronews copy, page read |

**Why it matters:** late payment moves the strain from the carmaker to its suppliers, many of them smaller and already in debt. It is the step between a production cut and a supplier failure. It is **not** a missed bond payment, a default or a rating cut; none was found.

**Already carded:** the North American plant pauses (20261214-006 row 7; detail in 20261215-016 row 2).

**Action, OTTO:** does this move `combo:supplier-volume` (ML-OTTO-449)? Its stated condition, a named supplier citing Stellantis in a filing or petition, is **not** met: no supplier is named. **Info, LIQUID and BROCK:** a two-agency drop to junk would push a large borrower into the high-yield index; WALTER found no registered line for it. HANS: European auto-parts bonds (ZF, Forvia) are said to be under pressure, no figures given. REGINALD: Michigan supplier lending is the bank route, unmeasured.
""",
 source="zerohedge.com (stellantis-shares-crash), finance.yahoo.com Euronews copy 2026-12-16 13:28 ET, read about 15:50 ET; Barclays FICC note 2026-12-15 page 1 (image on Will's bookmark 2133217591518736623); yfinance 15:49 ET",
 origin=['x-bookmark','WALTER own reads'],action=['OTTO'],info=['LIQUID','BROCK','HANS','REGINALD','LABOR','ISHM','CARL','NEXUS','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.8,confidence_language='reports: payment delays are one Bloomberg report on unnamed people; ratings from the Barclays page; spread move from a holder of the short',
 cluster='CONSUMER_STAGFLATION',domain='SUBPRIME_AUTO',entities=['Stellantis','STLA','Barclays','Boaz Weinstein','ZF-Friedrichshafen','Forvia','Valeo','Melfi','RBC'],
 dispatch_note="PRIORITY leg 3: a new kind of event (a major carmaker paying suppliers late) with no owner line; could change OTTO's supplier theme ML-OTTO-449 and LIQUID's credit state. Will's bookmark. source: x-bookmark.",
 route_origin='X-BOOKMARK',route_summary='Stellantis delays payments to 4+ suppliers into 2027 (Bloomberg); record-low shares; Barclays cuts credit on junk risk; BBB-/Baa3 negative'))
C.append(dict(id='SIG-W-20261216-018',
 slug='US-industrial-production-November-minus-0.1pct-manufacturing-minus-0.2pct-business-equipment-minus-1.1pct-information-processing-equipment-minus-2.1pct-Fed-G17-primary-ISHM',
 title="US factory output fell 0.2% in November and business-equipment output fell 1.1%, with computers and related equipment down 2.1%; total industrial production -0.1% against +0.1% expected",
 body="""# Industrial production, November 2026 (Federal Reserve G.17, released Wed 12/16 09:15 ET; found by WALTER after 15:45 ET)

| Line (seasonally adjusted, 2022 base, preliminary) | November m/m | October m/m, now | October, first stated after the 11/24 revision |
|---|---|---|---|
| Total | **-0.1%** (+0.1% expected) | -0.4% | -0.4% |
| Manufacturing | **-0.2%** (+0.2% expected) | +0.4% | +0.3% |
| Manufacturing excluding vehicles and parts | -0.1% | not read | not read |
| **Business equipment** | **-1.1%** (+4.2% y/y) | +0.3% | +0.1% |
| of which information processing | **-2.1%** | not read | not read |
| of which transit | -2.1% | not read | not read |
| Durable manufacturing | -0.6% | not read | not read |
| Mining / utilities | +2.1% / -2.2% | -1.5% / -4.0% | not read |
| Capacity in use | 76.7% (76.8% expected) | 76.9% | 76.8% |

Fed page read by WALTER; the expected figures come from a DeItaone post (Will's bookmark), not checked.

**What it adds:** the weakness sits in the equipment lines, not only in cars or the weather-driven utilities line. The fall in information-processing output lands while imports of computers and parts were up 141% on the year in October (your FT-900 row), so it does **not** by itself show weaker AI spending; it may be the import gap you already describe. One month, preliminary, and October was revised up.

**Action, ISHM:** grade under VX-ISH-02 (manufacturing direction over a stated count of months: the count was two up, November is down). VULCAN (info): information-processing equipment, for the domestic-build side only.

**WALTER's miss:** this release was on today's calendar and was not in the midday calendar pass. Your 12/17 wake already covers it, so no date was lost.
""",
 source="federalreserve.gov/releases/g17/current, read 2026-12-16 about 15:50 ET; consensus from @DeItaone 2026-12-16 14:16Z (Will's bookmark 2133204499506323941); ISHM STATUS 2026-12-15 for the prior vintage",
 origin=['x-bookmark','WALTER own reads'],action=['ISHM'],info=['VULCAN','HENRY','LABOR','CARL','OTTO','RED','PROME'],
 precedence='PRIORITY',signal_type='data-release',confidence=0.95,confidence_language='confirmed: Fed release read directly; consensus secondary',
 cluster='CONSUMER_STAGFLATION',domain='INDUSTRIAL_CYCLE',entities=['Federal Reserve','G.17','industrial production','business equipment','capacity utilization'],
 dispatch_note="PRIORITY leg 2: registered rule VX-ISH-02. Will's bookmark. source: x-bookmark.",
 route_origin='X-BOOKMARK',route_summary='G.17 Nov: IP -0.1, mfg -0.2, business equipment -1.1 (info processing -2.1), utilization 76.7'))
C.append(dict(id='SIG-W-20261216-019',
 slug='Small-items-Dec-16-late-Will-bookmarks-bank-share-falls-checked-12-day-streak-ending-JPMorgan-BofA-21B-chip-plants-Japan-guaranteed-apartment-floaters-MSTR-yen-FHA-SPR-Invitation-Homes-is-November',
 title="Small items, Wed 12/16 late, Will's X bookmarks: big-bank share falls check out but the 12-day losing run is ending today; JPMorgan and BofA to lend on Japan-backed New York chip plants with a Japanese guarantee; the weak part of 2021-22 apartment debt is the floating-rate part",
 body="""# Small items, Wed 12/16 late (Will's X bookmarks, fetched 20:47Z)

Logging is not scoring (WQ-622 A). Prices are vendor, about 15:49 ET, session open.

| # | Item | Owner | Theme | Standing |
|---|---|---|---|---|
| 1 | Bank shares: KBW Bank Index 147.85, **-23.8%** from its 8/14 closing high; Bank of America -30.9%, Goldman -31.0%, Wells Fargo -23.2%, JPMorgan -20.2%, each from its own 2026 closing high. KRE and KBE fell **12 sessions in a row to 12/15**, the longest run in KRE's record since 2006; both are UP about 0.7% today, so 'plunge into a bear market' describes the run, not today | REGINALD, KREW, HENRY | combo:REGINALD/bank-equity | WALTER's arithmetic on yfinance closes. The big-bank index itself fell only 5 in a row |
| 2 | The same post blames AI debt: 'close to $1 trillion' of big-bank exposure to tech, data centers and their funders, per the Fed, and lending to private credit funds up about 20% in a year | REGINALD, LIQUID, BROCK | combo:REGINALD/ai-exposure | CLAIM; no Fed document named or found; do not quote the $1 trillion as a Fed figure |
| 3 | XLF in a second 10% correction this year; only 1999 and 2007 had two in one year (claim). XLF is -10.3% from its 11/04 closing high | HENRY, RED | combo:HENRY/financials | the fall checks; the history not checked; two past cases is not a rule |
| 4 | JPMorgan and Bank of America to lend about half of up to $21B for two New York chip plants, the rest from Japan's state lender JBIC. The two banks' part is **guaranteed by Japan's export insurer**, so the US credit risk is small; the point is that Japanese banks are short of dollars for such loans | SAM, VULCAN, REGINALD | combo:SAM/dollar-funding | Nikkei via Reuters copy, page read; BofA silent, JPMorgan declined comment |
| 5 | Apartment loans packaged in 2021 and 2022 ($89.1B, Trepp): 68% cover their payments 1.5 times or better; but **45% of floating-rate balances are under 1.15 times**, against 4% of fixed and hybrid. $8.3B is troubled; Texas is 34% of it; San Antonio has 42% of its balance in trouble; 81% of troubled balance still pays | CREED, HOMER, REGINALD | combo:CREED/multifamily | CRE Daily on Trepp, page read; Trepp's study not opened |
| 6 | $733B of commercial mortgages mature in 2027 (Trepp, via a Motley Fool stock article) | CREED | combo:CREED/maturity | headline image only; not comparable with other maturity counts until the scope is read |
| 7 | Oracle's debt: a post says its bonds fell again today, with a 5-year part near 8.3%; the shares are up 3.6% at $112.23 | VULCAN, LIQUID | combo:LIQUID/ai-credit | post only; no bond price checked |
| 8 | Treasury Secretary Bessent: 'could have a slowdown in AI build-out'; he also said the stock market 'is voting against the Democratic agenda' | VULCAN, HENRY | combo:VULCAN/capex-cut | wire-style posts 12/16; context not found |
| 9 | Strategy (MSTR) $53.70, lowest close level since 2/07/2024, -65% this year; bitcoin $43,753 | LIQUID, CARL | combo:none | price checks; the claimed $27B paper loss not checked |
| 10 | Yen 162.20 a dollar; the 2026 closing low for the yen is 163.86 on 7/29. Claim: over $170B of intervention by Tokyo and Washington, and more Treasury sales to come | SAM, BOND | combo:SAM/intervention | level checks; the $170B and the forecast are the poster's |
| 11 | 26.2% of active FHA borrowers (2.2M of 8.4M) have at some time been 90 or more days late; 20.0% of FHA borrowers who are current on the mortgage were 30 or more days late on another account in the past year (ICE, September; VA 12.4%, Fannie and Freddie 7.2%) | HOMER, CARL | combo:HOMER/fha | images. The first is a lifetime count, so it includes loans since cured and is NOT today's rate (6.51%, September, 20261214-006 row 10); its source is not shown |
| 12 | Families with debt and a payment 60 or more days late in the past year, 2025 against 2007: under 35, 13.1% against 9.4%; 75 and over, 5.2% against 1.0% (Fed Survey of Consumer Finances, table 18) | CARL, NEXUS | combo:CARL/delinquency-by-age | chart read; table not opened. The chart's base is families WITH DEBT; the survey's headline shares on 20261010-005 are of ALL families (20261012-018), so do not mix them; the age split is new. The post's 'worse than 2008 is coming' is opinion |
| 13 | '45% of private-debt companies at risk of breaching leverage covenants' | BROCK | combo:BROCK/covenants | CLAIM, no source named in the post |
| 14 | US emergency oil reserve 263.1M barrels [week ending 12/11], which is 10.7M above the 252.4M level the post calls a legal floor | BRENT | combo:BRENT/spr | arithmetic checks on BRENT's 12/16 read; BRENT already carries 252.4M |
| 15 | OPEC's chief: 'absolutely not' any oil surplus expected. US crude settled $78.34, +2.97% | BRENT | combo:BRENT/opec | posts |
| 16 | Plaza Continental (Ontario CA): no order found after 12/14 on a feed that lags one to three days; status hearing **Tue 1/19/2027 3:00 pm PT**. NOT 'the debtor lost its cash permission'; NOT a verdict on the Nano Banc lien | WAL, CREED | combo:WAL/nano-liens | DEWEY report 12/16, `AGENTS/DEWEY/output/2026-12-16_plaza-continental-after-12-14-recheck.md`; WAL and PROME have it direct |

**Date traps:** the Invitation Homes activist story (Land & Buildings, $2B a year) is from **11/17** (Hedgeweek, page read), not this week; the shares are $27.05, -2.7% this year, so 'collapse' is the poster's word. The hospital-bailout post is dated 9/25 with no source.

**Repeats:** 'up to five vessels struck in Hormuz' (13:37Z) adds no ship or place; the named 12/16 hits are near Basra and Ras Al Khafji, not in the strait (20261216-003, and 013 row 8).
""",
 source="Will's X bookmarks fetched 2026-12-16T20:47:14Z (text and images); wkzo.com Reuters copy 2026-12-16; credaily.com brief; hedgeweek.com 2026-11-17; yfinance 15:49 ET; DEWEY handoff 2026-12-16",
 origin=['x-bookmark','DEWEY'],action=[],info=['REGINALD','KREW','HENRY','LIQUID','BROCK','SAM','VULCAN','CREED','HOMER','BOND','CARL','NEXUS','BRENT','WAL','RED','PROME'],
 precedence='ROUTINE',signal_type='small-items',confidence=0.75,confidence_language='reports: per row',
 cluster='MISC',domain='META',entities=['KBW Bank Index','BKX','KRE','KBE','XLF','JPMorgan','Bank of America','GlobalFoundries','JBIC','NEXI','Trepp','Oracle','Bessent','MSTR','USDJPY','FHA','SPR','OPEC','Plaza Continental','Invitation Homes'],
 dispatch_note="Small-items (WQ-622 A); ROUTINE; Will-originated bookmarks. Row 16 is a property already in DEWEY's and CREED's case feed. source: x-bookmark.",extra_fm={'case':['Plaza Continental, Ontario CA [CASE-CREED-014]']},
 route_origin='X-BOOKMARK',route_summary='Small items: bank falls checked, JPM/BofA Japan chip loans, apartment floaters, FHA, yen, MSTR, SPR, Plaza; INVH story is Nov 17'))
json.dump(C,open('AGENTS/WALTER/research/2026-12-16_walter-evening/cards.json','w'),indent=1,ensure_ascii=False)
