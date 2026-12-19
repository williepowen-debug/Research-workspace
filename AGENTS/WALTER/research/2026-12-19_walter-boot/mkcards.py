import json,re,glob
def fm(p):
    h=open(glob.glob('BOARD/'+p+'*.md')[0]).read()
    return {k:re.search(r'(?m)^%s:\s*"?([A-Z_]+)'%k,h).group(1) for k in('cluster','domain')}
a,b,c,d=fm('SIG-W-20261216-001'),fm('SIG-W-20261218-007'),fm('SIG-W-20261218-008'),fm('SIG-W-20261218-009')
cards=[
dict(id="SIG-W-20261219-001",slug="AM-Best-cuts-Delaware-Life-Clear-Spring-Gainbridge-to-B-plus-plus-from-A-minus-Dec-18-under-review-negative-third-agency-this-month-SHADE",
title="AM Best cuts Mark Walter's insurers (Delaware Life, Clear Spring, Gainbridge) to B++ from A-, under review for another cut (Fri 12/18)",
body="""# AM Best cuts the Group 1001 insurers below A- (Fri 12/18, 4:58 PM ET)

| Point | What the release says |
|---|---|
| **Action** | Financial strength **B++ from A-**; issuer rating **bbb+ from a-** |
| Who | Delaware Life; Clear Spring Life and Annuity; Gainbridge Life; four Clear Spring property and casualty companies |
| Status | **All under review with negative implications.** More cuts are possible 'if targeted declines in these holdings are not realized over the coming months' |
| Reason | 'Material weaknesses' in risk management let affiliated assets build up 'while being incorrectly categorized as unaffiliated' |
| **New on timing** | Risk to stay elevated **into the second half of 2027**; asset transfers slower than first expected; future parent capital support uncertain |
| Offsets named | The prosecutors' letter (11/09); 'several billion dollars' of exchanges with the parent already done |
| Balance sheet | Life group 'adequate'; Gainbridge and the property group 'strong' |

**Third agency this month:** S&P 12/2 and Fitch 12/9, both to BBB+ with a negative watch (SHADE's record). AM Best was the last one still at A-.

**So what:** some annuity sellers and institutional buyers require an A- from AM Best. If that applies here, new sales get harder just as the group needs cash to unwind its affiliated holdings. That link is my inference; the release does not mention sales, distributors or surrenders.

**For SHADE (asks):**
1. Update the AM Best row on the Delaware Life ladder, step (2); your STATUS still shows A-, negative outlook.
2. Say whether 'slower than anticipated' changes SHD-05 (affiliated share at or under 25.0% at 12/31/2026, 20%).
3. Look for a distributor or funding-agreement buyer that stops at B++.

**Limits:** this is a rating opinion, not a loss. No sign of a run was looked for or found. I read the full release as reposted by FinancialContent, not on AM Best's site.""",
source="AM Best release via Business Wire 2026-12-18 16:58 ET, read whole at financialcontent.com 2026-12-19; Bloomberg title 2026-12-18 23:25 GMT; Will X bookmark 2134046487143383168; SHADE STATUS 2026-12-16",
origin=["RESEARCH-INTAKE","x-bookmark"],action=["SHADE"],info=["BROCK","LIQUID","REGINALD","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.95,
confidence_language="confirmed: release text read; the effect on sales is inference",
entities=["Delaware Life","Clear Spring Life","Gainbridge","Group 1001","AM Best","Mark Walter"],
dispatch_note="PRIORITY leg 2: bears on SHADE's registered Delaware Life ladder step (2) and SHD-05. No fire claimed; SHADE grades.",
route_origin="Research-Intake 12/19 and Will bookmark",route_summary="AM Best cuts Group 1001 insurers to B++/bbb+ from A-/a-, under review negative; risk elevated into 2H 2027",**a),

dict(id="SIG-W-20261219-002",slug="Gulf-notes-Dec-19-Guards-claim-two-tankers-hit-mines-in-Hormuz-unnamed-unconfirmed-Sanaa-strikes-kill-7-Houthi-count-burning-tankers-in-the-video-are-road-gas-trucks-FALCON",
title="Gulf notes Sat 12/19: Iran's Guards claim two more tankers hit mines in Hormuz (unnamed, unconfirmed); strikes in Sanaa kill seven by the Houthi count, and the 'burning tankers' there are road gas trucks, not ships",
body="""# Gulf notes, Sat 12/19 (read to about 15:25Z)

| Item | Status | Source |
|---|---|---|
| **Guards' Navy: two tankers hit mines in Hormuz on Saturday**, one north of Ghanam Island, one in the east of the strait; both abandoned and on fire | **Claim only.** Ships not named; the report says it is not independently verified | IBTimes India, read; Middle East Eye, title only |
| US reply to this claim | **None found.** On 12/13 US Central Command called an earlier five-tanker mine claim false. It denied the mines, not that ships were hit | Euronews via Yahoo, read |
| **Strikes in Sanaa** | Seven killed, says the Houthi health ministry, which blames Saudi Arabia. No Saudi comment; not independently verified | AP, 12/19, read |
| What was hit | 'Gas tankers on the main al-Hatarish road and at al-Mafzar station', per Houthi media | AP, read |
| **Will's bookmark: 'two burning tankers', expect Red Sea disruption** | **These look like road tankers, not ships.** The still shows tank trailers on dry hillside, which fits AP's account. It is not evidence of a ship attack | image opened; video not watched |
| Day before | The Saudi-led coalition said the Houthis hit a power distribution station in al-Madaya, Jazan; the Houthis claimed it | AP, read |

**So what:** no confirmed new ship loss and no reported loss of oil output. The Saudi-Houthi exchange is still escalating, and a Houthi reply at sea is possible; nothing read here shows one.

**For FALCON:** do not add hulls from the Guards' claim without a name or a UKMTO notice, and do not merge it with the four-tanker claim of 12/17. A mine report is not a confirmed detonation, so no gate moves on this.

**Limits:** UKMTO and US Central Command pages are closed to us, so a late notice could be missing. Markets are shut; Brent February was last $90.02 on 12/18.""",
source="IBTimes India 2026-12-19 (read); Associated Press via kdhnews.com 2026-12-19 (read); Euronews via Yahoo 2026-12-18 (read); Will X bookmark 2134222650386129010 (image opened); Middle East Eye title 2026-12-19 07:44 GMT",
origin=["RESEARCH-INTAKE","x-bookmark"],action=[],info=["FALCON","BRENT","HAWK","SAM","NEXUS","RED","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.6,
confidence_language="reports: both events rest on one side's claims; the road-tanker reading is from a still image plus AP",
entities=["IRGC Navy","Ghanam Island","Strait of Hormuz","Sanaa","al-Hatarish","al-Madaya","CENTCOM"],
dispatch_note="ROUTINE: claim only, no vessel, no gate. Guard file read whole 2026-12-19 before dispatch. Last full Iran sweep 12/14, next about 12/21.",
extra_fm={"anchor_unverified_as_of":"2026-12-14","narrative_channel":"irgc"},
route_origin="Research-Intake 12/19 and Will bookmark",route_summary="Guards claim 2 unnamed tankers mined in Hormuz 12/19, unconfirmed; Sanaa strikes hit road gas tankers, not ships",**b),

dict(id="SIG-W-20261219-003",slug="Florida-rivers-Dec-19-new-flood-warning-Myakka-River-State-Park-Sarasota-crest-7.0-at-flood-stage-St-Johns-slowly-falling-no-registered-line-reached-CORAL",
title="Florida rivers Sat 12/19: one new minor warning, Myakka River at the state park (Sarasota County); the St. Johns is slowly falling but still in major flood; no registered line reached",
body="""# Florida rivers (weather service alerts and gauges, Sat 12/19 morning)

| River | Now | Forecast | Line or flood stage |
|---|---|---|---|
| **Myakka at Myakka River State Park (Sarasota), NEW 08:51 ET** | 6.9 ft | crest **7.0** just after midnight, below flood stage Sun evening | 7.0; a park trail floods, water nears cabin steps |
| St. Johns at Sanford | 8.49 | 8.5, then a slow fall | apartments line **9.5**, not reached |
| St. Johns at Astor | 4.21 | 4.2 | homes line **4.5**, not reached |
| St. Johns near Cocoa | 16.74 | 16.8, slow fall | homes line **17.2**, not reached |
| St. Johns near DeLand | 6.22 | 6.2, steady | major flood; record **6.51** set 12/01, so about 0.3 ft under it |
| Horse Creek and Peace near Arcadia (DeSoto) | 12.8 and 12.2 | minor; warnings **extended** to Mon night and Wed night | a camp and one access road |

**So what:** flooding is long, not growing. All three registered St. Johns gauges are a little lower than on Friday, and nothing is forecast to reach the levels where apartments or homes take water.

**For CORAL:** log the Myakka warning and the two DeSoto extensions. No reply needed. The DeLand alert says it 'approaches the flood of record'; that is the alert's wording, not a forecast of a new record.""",
source="api.weather.gov active Florida alerts, read 2026-12-19T15:20Z; gauges from WALTER flood_alerts.py and api.water.noaa.gov (DLAF1), observations 14:15Z to 14:30Z",
origin=["WALTER flood check"],action=["CORAL"],info=["AEOLUS","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.95,
confidence_language="confirmed: read at the National Weather Service",
entities=["Myakka River","Sarasota County","St. Johns River","DeLand","Sanford","Astor","DeSoto County"],
dispatch_note="7j rule (c): one new Florida warning. ROUTINE. RECORD word prompt read: no observed or forecast record.",
route_origin="flood check",route_summary="New minor warning Myakka State Park crest 7.0 ft; St. Johns slowly falling; no line reached",**c),

dict(id="SIG-W-20261219-004",slug="Small-items-Dec-19-Northern-Village-St-Louis-County-foreclosure-KCOM-to-lenders-Brighthouse-sale-restarted-CFO-leaving-Bermuda-asset-claims-unverified-Ilsky-refinery",
title="Small items Sat 12/19: foreclosure starts at Northern Village Apartments near St. Louis, Macquarie hands KCOM to its lenders, Brighthouse restarts its sale and loses its CFO, and others",
body="""# Small items, Sat 12/19

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Northern Village Apartments, St. Louis County MO: foreclosure started.** Lender Stabilis says the borrower is in default and expects completion **January 15, 2027**; it would take ownership if an investor deal fails. Owner named by tenants: Mendel Fischer. Overdue water bill about $700,000, partly paid by the lender. Loan size not established: one summary says $36M in 2023 under the prior owner (reported, page not read) | First Alert 4 and FOX 2 via Yahoo, 12/18, read | combo:none HOMER, CREED |
| 2 | **KCOM (Hull, UK broadband): Macquarie transfers control to its lenders.** Bank debt falls to GBP 120M from GBP 425M; a sale attempt had failed; bought in 2019 for GBP 627M | The Hull Story, read; FT, title only | combo:none HANS, BROCK |
| 3 | **Brighthouse: sale process restarted; CFO Ed Spehar leaves for Aegon on March 5, 2027.** The company says this is unrelated to its accounts | Insurance Business, read | combo:SHADE/insurer-stress SHADE |
| 4 | Will's bookmark: **S&P cut Brighthouse to BBB-.** Not found by my search. SHADE already holds Moody's cut of the senior debt to Ba1, below investment grade, on 12/10 | post read; claim unverified | SHADE |
| 5 | Same post: first Bermuda asset filings, 122 insurers, $1.26T of investments, 34% private, $117B affiliated. **Figures not found by my search;** a summary says the first statements are out (reported, page not read) | post read; claim unverified | SHADE, BROCK |
| 6 | Same post: insurers hold 18% of AI build-out debt (credited to the BIS); 48% of insurer bond books are 5% or more under book value (credited to Clearwater) | post read; neither source checked | SHADE, VULCAN |
| 7 | **Ilsky refinery, Krasnodar: fire after a reported drone strike 12/18.** A repeat target this year; damage unknown | three outlets, title only | combo:OSPREY/refinery-strikes OSPREY |
| 8 | Russian oil refining still at post-Soviet lows | Moscow Times 12/18, title only | OSPREY |
| 9 | **Wolf & Company (bank auditor):** a mailing error sent some bank customers another customer's account confirmation; bank and count not named | state notice dated 12/10 (reported, page not read; mass.gov refused) | combo:CYPHER/bank-suppliers CYPHER, REGINALD |
| 10 | Carnival Cruise Line president Christine Duffy to retire; Royal Caribbean up 7% on Friday | title only | combo:CRUISE/bookings CRUISE |
| 11 | US office vacancy 18.3%, falling | Commercial Observer 12/18, title only | combo:CREED/office CREED |
| 12 | Bronx rent-stabilized building sales down 61% after the rent freeze | Bushwick Daily 12/19, title only | combo:FLG/rent-regulated FLG |
| 13 | Core Scientific: ERCOT base-load status for 731 MW in Texas | Blockspace 12/18, title only | combo:WATT/large-load WATT |
| 14 | SpaceX: $32B of new debt | Globe and Mail 12/19, title only; date of the deal not checked | LIQUID |
| 15 | Huawei targets over 2M AI chips in 2027, memory short | Dealroom 12/19, title only | VULCAN |
| 16 | Ecuador floods with deaths and missing; Fiji extends its drought disaster; California king tides at Christmas | title only | AEOLUS |

**Repeats, not new:** the 47 firms added to the US export blacklist (20261218-013), Sharon AI's $400M chip-backed loan (20261218-006), the 13-state PJM complaint (20261216-027), the Djibouti tanker, which is the LILAC sinking of 12/16 (20261216-020).

**Not used:** 'Heat wave prompts US electrical grid emergency' (wrong season for its date; looks like an old story) and 'Nvidia names Kress interim CEO' (dated 11/12). The Atlantic piece on an AI takeover in 2027 refused our request, so only the post about it was read.

**For HOMER and CREED:** row 1 is a named case. **For SHADE:** rows 4 to 6 are claims from one X account; check before using any figure.""",
source="Research-Intake batch data/2026-12-19/news.json (114 titles, all read); Will X bookmarks scan 2026-12-19T15:19Z (3 posts); pages named in the rows, read 2026-12-19",
origin=["RESEARCH-INTAKE","x-bookmark"],action=[],info=["SHADE","HOMER","CREED","HANS","BROCK","OSPREY","CYPHER","REGINALD","CRUISE","FLG","WATT","LIQUID","VULCAN","AEOLUS","RED","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.6,
confidence_language="reports: each row states how it was read",
entities=["Northern Village Apartments","Stabilis","KCOM","Macquarie","Brighthouse","Ilsky","Wolf & Company","Core Scientific","Bermuda Monetary Authority"],
dispatch_note="WQ-622 A small-items fold; Will bookmarks plus intake titles. One named property case carried for CREED.",
extra_fm={"case":["Northern Village Apartments, St. Louis County MO"]},
route_origin="Research-Intake 12/19 and Will bookmarks",route_summary="16 small items: Northern Village foreclosure, KCOM to lenders, Brighthouse sale and CFO, Ilsky fire, unverified insurer claims",**d)]
json.dump(cards,open('AGENTS/WALTER/research/2026-12-19_walter-boot/cards.json','w'),indent=1)
