import json
D='AGENTS/WALTER/research/2026-12-17_walter-evening/'
def c(n,**k):
    k['id']='SIG-W-20261217-%03d'%n; return k
C=[
c(10,slug='CORRECTION-of-20261217-001-the-euro-ROSE-about-0.4pct-on-ECB-day-not-fell-Yahoo-daily-bar-defect-HANS-found-it',
 title='Correction of 20261217-001: the euro rose about 0.4% on ECB day, it did not fall; the card read a defective vendor daily bar (HANS found it)',
 body="""# Correction of 20261217-001: euro direction (HANS, 12/17)

| Point | Card 001 said | Now |
|---|---|---|
| **Euro on the day** | '$1.072, -0.4%'; 'the euro fell on the day' | **Rose.** Hourly bars: 1.0670 at the last 12/16 bar (20:00Z) to 1.0717 at 17:00Z 12/17 (**+0.44%**) and 1.0731 at 20:00Z (+0.57%) |
| Around the decision (13:15Z) | - | 1.0722 at 12:00Z, 1.0704 at 13:00Z: HANS puts the decision's own move at about 0.2% |
| Level | $1.072 | Unchanged; right |

**Cause:** Yahoo's `EURUSD=X` daily bar for 12/16 repeats the open (1.0760) as its close; the 12/14 and 12/15 bars look the same (HANS). WALTER compared against that bar. WALTER re-pulled the hourly series at 02:00Z 12/18 and it agrees with HANS.

**Direction:** the euro sentence **FLIPS**. Everything else on 001 **HOLDS**: HANS checked it and 002 against the primaries. HANS-T-04 stays MET. The near-trigger distance to 1.05 used the level, not the change, and holds (1.0731 is 2.2% above).

**Also wrong, not published elsewhere:** WALTER's 15:32 ET read showed the euro -0.27% on the day from the same bar. It appears on no card.

**Fix:** WALTER takes FX day changes from hourly bars, not Yahoo's daily bar.
""",
 source='AGENTS/WALTER/inbox HANS packet 2026-12-17 13:02 ET (dbb522954c), read whole; Yahoo EURUSD=X hourly series pulled 2026-12-18T02:00Z',
 origin=['HANS'],action=[],info=['HANS','LIQUID','BOND','SAM','HENRY','BRENT','NEXUS','RED','PROME'],
 precedence='PRIORITY',signal_type='correction',corrects=['SIG-W-20261217-001'],
 corrects_direction='FLIPS the euro-direction sentence only; the rate decision, HANS-T-04 MET and every other figure HOLD',
 kill_strings=['Euro $1.072, -0.4%','The euro fell on the day'],
 confidence=0.95,confidence_language='confirmed: owner found it, WALTER re-pulled the hourly bars',
 cluster='FED_FRAMEWORK',domain='EUROPE_MACRO',entities=['ECB','EURUSD','HANS-T-04','Yahoo'],
 dispatch_note='WALTER own error, fixed at once. R1 row COR-20261217-10 in the same commit; banner on 001.',
 route_origin='HANS packet',route_summary='CORRECTION of 001: euro rose ~0.4-0.6% on ECB day, not -0.4%; vendor daily bar defect; rest holds'),

c(11,slug='CORRECTION-of-20261216-018-title-computers-and-peripherals-ROSE-0.5pct-the-minus-2.1pct-is-the-information-processing-market-group-ISHM-read-G17-tables',
 title='Correction of 20261216-018: computers and peripherals output rose 0.5% in November; the -2.1% in the title is the wider information-processing group (ISHM read the Fed tables)',
 body="""# Correction of 20261216-018: what fell 2.1% (ISHM, 12/17)

| Point | Card 018 said | Fed G.17, 12/16, Tables 1 and 2 (read by ISHM) |
|---|---|---|
| **Title** | 'computers and related equipment down 2.1%' | **-2.1% is the information-processing market group.** Computers and peripherals **+0.5%**; communications equipment +0.9%; semiconductors +0.8% |
| Manufacturing, business equipment | -0.2%, -1.1% | Unchanged; right |

**WALTER's error:** the body said 'information-processing output'; the title swapped in 'computers'.

**Direction:** the headline **HOLDS** (factory output down, weakness in equipment). **Any reading that US computer output fell FLIPS.** The card's own caution, that this does not show weaker AI spending, **holds and is stronger**.

**ISHM also checked, no change:** 20261216-004's US half (52.2, output 49.2) and every Philadelphia Fed figure on 20261217-006 match.
""",
 source='AGENTS/WALTER/inbox ISHM packet 2026-12-17 13:00 ET (6480afbb5d), read whole; ISHM record AGENTS/ISHM/research/2026-12-17_factory-week/REPORT.md',
 origin=['ISHM'],action=[],info=['ISHM','VULCAN','HENRY','LABOR','CARL','OTTO','RED','PROME'],
 precedence='ROUTINE',signal_type='correction',corrects=['SIG-W-20261216-018'],
 corrects_direction='Headline HOLDS; a reading that computer output fell FLIPS; the no-AI-weakness caution is stronger',
 kill_strings=['computers and related equipment down 2.1%'],
 confidence=0.95,confidence_language='owner read the Fed tables',
 cluster='CONSUMER_STAGFLATION',domain='INDUSTRIAL_CYCLE',entities=['Federal Reserve','G.17','computers and peripherals','information processing'],
 dispatch_note='WALTER own error in a title. R1 row COR-20261217-11 in the same commit; banner on 018.',
 route_origin='ISHM packet',route_summary='CORRECTION of 1216-018: computers +0.5%; -2.1% is info-processing group; headline holds'),

c(12,slug='Optimum-CSC-Holdings-prepackaged-chapter-11-Dec-16-funded-debt-25.3B-to-7.4B-lenders-95.55pct-of-equity-second-telecom-filing-in-a-week-LIQUID-watch-L825-BROCK',
 title='Optimum (CSC Holdings, formerly Altice USA) filed a prepackaged Chapter 11 on Wed 12/16 to cut funded debt to about $7.4B from about $25.3B, lenders taking 95.55% of the equity; it is the event on a LIQUID watch row and the second telecom filing of the week',
 body="""# Optimum Chapter 11 (filed Wed 12/16; routed a day late)

| Item | Reading | Grade |
|---|---|---|
| **Filing** | Optimum, Cablevision and CSC Holdings, prepackaged, Southern District of Texas. Lightpath did not file | [P] 8-K filed 12/17 08:32 ET, acc 0001213900-26-130300, read by REGINALD |
| Debt in the plan | About $21.9B of CSC loans and notes | [P] same 8-K, REGINALD |
| **Funded debt** | **About $25.3B to about $7.4B** (cut $17.9B, 70%); gross leverage about 2.8x | [P] company release 12/16, read |
| Equity | CSC funded-debt holders **95.55%**; existing shareholders a 4.45% recovery pool | [P] same release |
| Support | More than two-thirds of the nearly $22B of CSC funded debt (the release's subhead says more than 70%) and more than 65% of the common shares | [P] same release |
| Timing | Plan effective-date milestone 8/31/2027 | [P] 8-K, REGINALD |
| Also settled | A potential multi-billion-dollar tax liability, and the pending antitrust and lender litigation | [P] same release |
| Interest skipped | About $179M on 11/16 and 12/01 | [C] @junkbondanalyst graphic citing the filings |

**Claims from Will's bookmarks, not verified:**
- **JPMorgan on both sides (@junkbondanalyst, 12/18 01:02Z):** JPMorgan's private capital unit led a **$3B loan into a new unrestricted subsidiary** holding Optimum's Cablevision interests and would be repaid in full, while rival creditors recover **about 50%**. Optimum had sued JPMorgan's asset-management arm among the creditor co-op members on antitrust grounds; the release says the plan resolves that litigation.
- **Brightspeed in BDC books under another name (@UnicusResearch, 12/16 21:30Z):** says the loan sits in OCSL's and other private-credit funds' books under a different company name; thread on Apollo and Athene lawsuits. Only the first post was read.

**Two in a week:** Brightspeed filed 12/15 (20261215-028, $12.0B of funded debt) and Optimum 12/16. That is two large telecom bankruptcies in two days, both drawing on cash flows that were underwritten as infrastructure-like.

**Index effect (owners' inference, carried):** CSC was about 0.47% of HYG [10/22] (REGINALD). Defaulted bonds leave the ICE indexes at the month-end rebalance, so the 12/31 high-yield and CCC readings can fall from two exits, not from better credit (20261215-038, corrected by 20261216-012).

**Action:** LIQUID: this is the event on your watch row (L825). Read event-day CCC and HY (12/16: CCC 1,370, HY 389, FRED) and the next two readings, and size the 12/31 exit together with Brightspeed. BROCK: test the Unicus claim against BDC schedules of investments, and judge whether JPMorgan's unrestricted-subsidiary loan is a pattern for your bank-as-private-lender rows.
""",
 source='AGENTS/WALTER/inbox REGINALD packet 2026-12-17 (86250e7006), read whole; Will X bookmarks 2133729458695684296, 2133634581043499120 (graphic 1 of 7 read), 2133649731712909693, 2133597589136380187, 2133313809724899631; optimum.com release of 12/16 read 2026-12-18T01:59Z; REGINALD STATUS row 73',
 origin=['REGINALD','x-bookmark'],action=['LIQUID','BROCK'],info=['REGINALD','BOND','HENRY','NEXUS','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.85,confidence_language='confirmed: 8-K read by REGINALD; terms from the company release via search summaries; JPMorgan and Unicus items are claims',
 cluster='PC_STRESS',domain='FUNDING_LIQUIDITY',entities=['Optimum Communications','CSC Holdings','Cablevision','Altice USA','JPMorgan','Brightspeed','OCSL','Patrick Drahi','ICE BofA CCC'],
 dispatch_note='PRIORITY: event on a registered watch row (LIQUID L825; DOCKET 825). Not IMMEDIATE: no threshold crossed. Late: filed 12/16, routed 12/17 evening; REGINALD had packeted LIQUID at 16:29 ET.',
 route_origin='REGINALD packet, Will bookmarks',route_summary='Optimum/CSC prepack Ch11 12/16; debt 25.29B to 7.425B; lenders 95.55%; JPM 3B unrestricted-sub claim; Unicus OCSL claim; L825'),

c(13,slug='Small-items-Dec-17-evening-Will-bookmarks-dealer-gamma-most-negative-since-2010-Florida-listings-below-purchase-price-Osceola-16.8pct-CMBS-coupons-Barr-AI-agents-Stellantis-suppliers-UWMC-under-1-dollar',
 title='Small items Thu 12/17 evening: Morgan Stanley puts dealer gamma at its most negative since 2010, 17% of Osceola listings ask less than the seller paid, CMBS loan costs by property type, Fed Governor Barr on AI agents in bank accounts, and others',
 body="""# Small items, Thu 12/17 evening

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Morgan Stanley QDS: dealers' S&P 500 gamma about -$8bn per 1% move, the most negative since at least 2010**; short on only 11% of days in five years; spread over the next month's expiries. Posted 12/17 13:21Z, before the rally | Will bookmark; MS chart read | combo:HENRY/positioning HENRY |
| 2 | 'About $7.7 trillion of US options expire Fri 12/18, about 28% of the market' (Citadel Securities, relayed) | Will bookmark; relay, source not read | combo:HENRY/positioning HENRY |
| 3 | **Parcl Labs, updated 12/16: share of listings asking below the seller's purchase price.** Osceola 16.8%, Charlotte 13.7, Pasco 13.3, Polk 13.1, Manatee 13.0, Lee 13.0, Hillsborough 12.9, St. Lucie 11.4, Sarasota 11.0, Pinellas 11.0; US 7.2%; 43.5% of 1,337,403 US listings cut price. The poster's '1 in 5 Polk sellers underwater' is not on the chart | Will bookmark; Parcl map read | combo:CORAL/fl-housing CORAL |
| 4 | **CRED iQ: median coupon on 242 new CMBS conduit loans since 10/01.** Hotel 7.70%, mixed use 7.49, office 7.29, industrial 6.99, retail 6.98, self storage 6.68, multifamily 6.54, manufactured housing 6.21; high 8.32 (New Jersey hotel), low 5.55 (Lahaina retail) | Will bookmark; post text | combo:CREED/cre-financing CREED |
| 5 | **Fed Governor Barr, 11/16:** 'major banks now report finding AI agents attempting to take actions in retail customer accounts, without the bank being able to verify authenticity, consent, and alignment with customer instructions'. No bank, count or loss named | REGINALD read the speech; a month old | combo:CYPHER/ai-agent-fraud CYPHER, REGINALD |
| 6 | **Wire delays and Schwab, updates to 20261210-014, 20261211-001, 20261216-016:** Customers Bank blames a security incident at an unnamed third-party provider (The Information 12/10); Metropolitan Commercial acknowledged disruption; Choice's vendor was PortX, not Finzly; the claim that rail operators paused Finzly over fraud is one source. Schwab took thinkorswim desktop offline itself after activity that 'warranted further review' (CNBC 12/17), not said to be cyber | CYPHER's packet | combo:CYPHER/payments-outage CYPHER, LIQUID, REGINALD, SHADE, VULCAN, HAWK, KREW |
| 7 | **Stellantis suppliers' share of sales from Stellantis:** Strattec 16%, Dauch about 13%, Dana about 13%, Garrett 12%, Adient 11%, Cooper-Standard 10%, Lear 8.9%. None is known to be one of the four unpaid suppliers. OTTO, unscored: about 70% that one cites the production cuts by 2/28/2027, about 10% late payment | OTTO's packet, from 10-Ks | combo:OTTO/supplier-volume OTTO, LIQUID, BROCK, REGINALD, HANS |
| 8 | 'JPMorgan says banks are trading like a recession is coming' | Will bookmark; headline only, images are a logo and stock art, no note found | combo:REGINALD/bank-stocks REGINALD, KREW |
| 9 | UWM Holdings (UWMC) closed under $1, at 0.99, on 12/16 (vendor daily); repeat theme of 20260809-012 | Will bookmark; vendor price | combo:HOMER/mortgage-lenders HOMER |
| 10 | Node.js 26.15.1 fixes a critical flaw in JSON.parse() (CVE-2026-143945) in the 26.x line; 24.x and 22.x not affected | Will bookmark; advisory linked, not opened | combo:CYPHER/software-vulns CYPHER |
| 11 | Morningstar: AI spending growth to slow sharply in 2027, Nvidia and Micron named | titles only, not read | combo:VULCAN/ai-capex VULCAN |
| 12 | Northam Platinum invites expressions of interest, phase 1 of a strategic process | title only, not read | combo:MIDAS/pgm MIDAS |
| 13 | 'US and UK banks enjoy $2.2tn boost from watered-down capital rules' (FT) | title only, not read | combo:REGINALD/capital-rules REGINALD, GIBBS |
| 14 | US import prices +0.8% in November, export prices -0.7% (WALTER arithmetic on FRED) | FRED read at boot | combo:HENRY/inflation HENRY |
| 15 | EIA natural gas storage, week to 12/11: -55 Bcf to 3,756 Bcf, 6.2% above the five-year average | EIA read 12/17 | combo:BRENT/inventories BRENT, AEOLUS |

Not carded: a FedEx cargo jet ran 600 feet off a Miami runway (no position, gate or theme).

**No action asked.** Optimum and Brightspeed are on 20261217-012.
""",
 source='Will X bookmarks scan 2026-12-18T01:54:57Z (BM-20261218-01); inbox packets from CYPHER (3076b17304), OTTO (451c68dc43), REGINALD (86250e7006), all read whole; Research-Intake 2026-12-17 titles; FRED and EIA reads 12/17 (CALENDAR-RECONCILIATION.tsv)',
 origin=['x-bookmark','CYPHER','OTTO','REGINALD','RESEARCH-INTAKE'],action=[],
 info=['HENRY','OTTO','CORAL','CREED','CYPHER','REGINALD','LIQUID','SHADE','VULCAN','HAWK','KREW','BROCK','HANS','HOMER','MIDAS','GIBBS','BRENT','AEOLUS','RED','PROME'],
 precedence='ROUTINE',signal_type='event',confidence=0.6,confidence_language='mixed: each row states how it was read',
 cluster='MISC',domain='META',entities=['Morgan Stanley','dealer gamma','Parcl Labs','CRED iQ','Barr','Customers Bank','Schwab','Stellantis','UWMC','Node.js','Northam'],
 dispatch_note='WQ-622 A small-items fold; Will bookmarks plus desk packets.',
 route_origin='Will bookmarks and packets',route_summary='dealer gamma -8bn/1% record; FL below-purchase listings; CMBS coupons; Barr AI agents; wire updates; Stellantis suppliers; UWMC 0.99'),
]
json.dump(C,open(D+'cards.json','w'),indent=1)
for x in C: print(x['id'],len(x['body'].split()),len((x['id']+'-'+x['slug']+'.md').encode()))
