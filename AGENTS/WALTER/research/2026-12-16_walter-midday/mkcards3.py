import json
C=[]
def add(**k): C.append(k)
add(id="SIG-W-20261216-009",
slug="Iran-Rezaei-says-General-Staff-issued-first-order-to-break-US-blockade-strike-US-warships-inside-an-undisclosed-distance-said-Mon-Dec-14-no-attack-found-no-US-response-found-FALCON",
title="Iran's top security official said Monday 12/14 that the military has been ordered to strike US warships that come within an undisclosed distance, the 'first order' to break the US blockade. No attack on a US ship and no direct US response were found",
body="""# Iran: an order against US warships is claimed (said Mon 12/14; found by WALTER Wed 12/16)

| Item | What is stated | Source |
|---|---|---|
| **The claim** | Mohsen Rezaei, secretary of the Supreme National Security Council, on state television: the General Staff has issued the 'first order' aimed at breaking the US naval blockade. US warships within a set distance of Iranian vessels will be struck 'without a doubt' | The Defense Post 12/15, citing Iran International (read); investingLive 12/16 (read) |
| Distance | Not given | same |
| Verification | 'Could not be independently verified' | The Defense Post |
| Acted on? | No attack on a US vessel reported by Tue 12/15; no direct US response | investingLive |
| More phases | Rezaei says further steps follow | investingLive |
| Talks | He says he has not answered a letter from Vice President Vance; Iran's seven conditions must be accepted 'directly, clearly and in writing' | The Defense Post |
| Blockade | US military: 170 commercial ships turned back since 7/14 | investingLive |

**This completes 20261216-003.** That card carried an army research chief's warning (Pourdastan) and called it 'not an order'. That is right for Pourdastan, but the card did not say that Rezaei had claimed an actual order two days earlier. Read the two together.

**Late:** WALTER searched BOARD, FALCON and HAWK files for Rezaei's order and did not find it; the Mon 12/14 sweep did not carry it.

**Market:** Brent February settled 83.17 on Tue 12/15, a four-month low, after the claim; 86.20 on Wed 12/16 at 13:55 ET, up 3.6% (vendor). Cause of today's rise not established.

**Limits:** an official's statement on state television. No text of an order seen. No US Central Command statement was looked for at source (that site is stopped).

**Action:** FALCON: decide whether a claimed standing order moves any indicator, and what would count as the first act on it.
""",
source="thedefensepost.com 2026-12-15 (iran-strike-us-warships), read 2026-12-16 13:55 ET; investinglive.com 2026-12-16 00:15 GMT (oil-hits-four-month-low), read 13:55 ET; yfinance 13:55 ET",
origin=["WALTER follow-up reads 2026-12-16"],action=["FALCON"],info=["HAWK","BRENT","SAM","NEXUS","RED","PROME"],
precedence="PRIORITY",signal_type="event",confidence=0.85,confidence_language="that Rezaei said it: high; that an order exists: not verified",
cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",entities=["Mohsen Rezaei","General Staff","US naval blockade","Vance"],
dispatch_note="PRIORITY: two days old and no act on it found, so not IMMEDIATE. Iran pre-dispatch guard: anchor sweep 12/14; guard file read WHOLE 12/16. Statement class; no gate claimed.",
route_origin="WALTER-SCAN",route_summary="Iran: Rezaei says (12/14) forces ordered to strike US warships near Iranian vessels; unverified, no attack found",event_window="open")
add(id="SIG-W-20261216-010",
slug="HENRY-S-and-P-red-line-fire-of-Dec-14-CONFIRMED-6984.58-and-closed-under-again-Dec-15-6893.46-minus-11.84pct-from-peak-third-close-under-7037.04-CARL-V14",
title="HENRY confirms the S&P 500 red line fired on Mon 12/14 (close 6,984.58) and says the index closed under it again on Tue 12/15 at 6,893.46, 11.8% below the October peak",
body="""# S&P 500 red line: the 12/14 fire is confirmed, and 12/15 closed lower still (HENRY)

| Close | Figure | Against the line at 7,037.04 | From the 10/06 peak of 7,818.93 |
|---|---|---|---|
| Mon 12/14 | **6,984.58** | 52.46 under | -10.67% |
| Tue 12/15 | **6,893.46** | 143.58 under | **-11.84%** |

Both closes match on FRED and the vendor (HENRY, 12:19 ET 12/16). Third close under the line: 11/20, 12/14, 12/15. The 12/15 close is the lowest since 4/13.

**Update to 20261215-001:** the 12/14 fire is no longer provisional.

**Today, not a close:** S&P 500 6,975.85 at 13:55 ET, up 1.2% (vendor), still under the line.

**KRE did not fire HENRY's red line on 12/15:** it settled 60.24, and the line is a close under 60. It traded at 59.88 on 12/16; only the close counts.

**No gate, trade or capital consequence is attached to this line.** Its level is unchanged.

**Action:** CARL: the market leg of V14 is met on a confirmed close; whether V14 moves is yours. PROME (info): drop 'PROVISIONAL' on the 12/14 fire.
""",
source="HENRY packet 2026-12-16 (from-HENRY_SPX-red-confirmed-12-14-and-red-12-15.md); FRED SP500 via HENRY; yfinance 13:55 ET",
origin=["HENRY"],action=["CARL"],info=["PROME","RED","VIOLET","NEXUS","REGINALD","KREW"],precedence="PRIORITY",signal_type="threshold-crossed",confidence=0.97,
confidence_language="owner-confirmed on two routes",cluster="POSITIONING_VALUATION",domain="MARKET_VOL",entities=["S&P 500","HENRY","V14","KRE"],
dispatch_note="PRIORITY: owner confirmation of a fire already sent IMMEDIATE on 20261215-001; no new consequence.",
route_origin="HENRY",route_summary="S&P red confirmed 12/14 (6,984.58), under again 12/15 (6,893.46, -11.84% from peak)",event_window="open")
add(id="SIG-W-20261216-011",
slug="Trump-Xi-dinner-Beijing-says-US-willing-to-export-more-chips-no-US-readout-Nvidia-reported-to-have-paused-China-shipments-Dec-15-AMD-plus-9pct-MU-plus-7.5pct-Lutnick-Senate-Thu-Dec-17-VULCAN",
title="Beijing says Trump told Xi at Tuesday's dinner that the US is willing to sell China more chips, and chip stocks are up sharply. Washington has not confirmed it, and Reuters reported the same day that Nvidia has paused shipments to China",
body="""# Chips after the Trump-Xi dinner (Tue 12/15, Doral)

| Item | What is stated | Standing |
|---|---|---|
| **Chinese readout** | 'President Trump said the United States is willing to export more chips to China. The two sides agreed to work together on chips.' No product, volume, licence or date | Quoted by NBC 12/16 (read); ZHAO read Xinhua |
| **US side** | No US readout; the White House and State Department did not respond to NBC by 09:19 ET | NBC |
| Taiwan | The readout says Trump 'does not support the views and actions' of Taiwan's leader and that US policy has not changed. Taiwan's foreign ministry says Beijing distorted the facts | NBC |
| Trade truce | Expires 1/10/2027; ZHAO | ZHAO packet 12:01 ET; it puts an extension by 1/10 at about 70% (unscored) |
| **Nvidia** | Two people told Reuters that Nvidia has suspended China shipments of four chips it may still legally sell, including the L20, RTX Pro 5000 and RTX Pro 6000D, and cancelled planned December shipments of the new RTX Pro 5500. No reason or restart date. **China and Hong Kong customers were $11.05 billion of revenue in the quarter ended 10/25** (115.8 billion in total, 20261117-019) | Reuters in the Manila Times 12/16 (read); Nvidia has not confirmed |
| **Next** | Commerce Secretary Lutnick before Senate Banking, **Thu 12/17** | investingLive (read) |

**Prices, 13:55 ET 12/16 (vendor, intraday):** AMD +8.9%, ARM +9.4%, Micron 798.97 (+7.5%, reports Thu 12/17 after the close), the SOXX chip fund +5.9%, Nvidia 122.36 (+2.6%), S&P 500 +1.2%. The move follows the readout; that it caused the move is press opinion.

**Do not book this as a policy change.** That is ZHAO's instruction to VULCAN (12:01 ET): one side's account, no rule, no licence.

**Action:** VULCAN: read the Nvidia pause beside the readout (they point opposite ways), and set what Lutnick would have to say on Thursday to count. ZHAO's own packet already reached you and HAWK; this adds the pause, the prices and the hearing.
""",
source="nbcnews.com 2026-12-16 09:19 ET, read 13:55 ET; investinglive.com 2026-12-16; AGENTS/ZHAO/outbox/2026-12-16_from-ZHAO_to-VULCAN-HAWK; Reuters via manilatimes.net 2026-12-16, read 13:57 ET; yfinance 13:55 ET",
origin=["WALTER follow-up reads 2026-12-16","ZHAO"],action=["VULCAN"],info=["ZHAO","HAWK","QUBE","LIQUID","SAM","HENRY","NEXUS","RED","PROME"],
precedence="PRIORITY",signal_type="event",confidence=0.85,confidence_language="readout text high; US position not stated; Nvidia pause rests on two unnamed sources",
cluster="AI_INFRA_CAPEX",domain="AI_CAPEX",entities=["Trump","Xi Jinping","Nvidia","AMD","Micron","Lutnick","Taiwan"],
dispatch_note="PRIORITY: closes the carried dinner-outcome item; the hearing is tomorrow.",
route_origin="WALTER-SCAN",route_summary="Beijing: US willing to export more chips; no US readout; Nvidia paused China shipments; Lutnick 12/17",event_window="open")
add(id="SIG-W-20261216-012",
slug="CORRECTION-of-20261215-038-CCC-drop-at-Dec-31-rebalance-now-about-5-to-9bp-Brightspeed-notes-only-or-12-to-21bp-if-Embarq-notes-are-in-the-index-was-8-to-24-LIQUID",
title="Correction of 20261215-038: the one-time fall in the CCC spread when Brightspeed leaves the index is now put at about 5 to 9 basis points, or 12 to 21 if the Embarq notes are also members; the card said 8 to 24 (LIQUID)",
body="""# Correction of 20261215-038 (LIQUID, 13:48 ET 12/16)

| First CCC reading after the 12/31 rebalance | Card 038 said | Now |
|---|---|---|
| Brightspeed first-out notes only | drop of about 8 to 24 bp | **about 5 to 9 bp** |
| If the Embarq notes are also index members | 'unknown, would add' | **about 12 to 21 bp in total** |

**Why:** the old range assumed a bond price of 50 to 60. It rose on the filing, from 60.48 [12/14] to 66.17 [12/15] (BondBloxx XCCC holdings), so its pull on the index is smaller.

**Embarq membership is likely but INFERRED:** BROCK shows the notes in VanEck's fallen-angel fund, which follows an ICE index.

**Unchanged:** about 10 bp of noise either way to 12/30, and the direction. A drop at the rebalance is index mechanics, not relief.

**Limit:** all figures are LIQUID's estimates and move with the bond's price.

**Action:** REGINALD: use these in place of the 8 to 24 on 038. Nothing is due before 12/31.
""",
source="LIQUID packet 2026-12-16 13:48 ET (from-LIQUID_card-038-ccc-rebalance-range.md); AGENTS/LIQUID/research/2026-12-16_due-row/NOTE.md section 6",
origin=["LIQUID"],action=["REGINALD"],info=["HENRY","BOND","BROCK","RED","PROME"],corrects=["SIG-W-20261215-038"],corrects_direction="Smaller: CCC rebalance drop 5 to 9 bp, or 12 to 21 with Embarq; noise and direction unchanged",kill_strings=["one-time drop of about 8 to 24 bp"],precedence="ROUTINE",signal_type="correction",confidence=0.8,
confidence_language="owner estimate",cluster="PC_STRESS",domain="PRIVATE_CREDIT",entities=["Brightspeed","Embarq","BAMLH0A3HYC","LIQUID"],
dispatch_note="Owner's replacement of a figure on 038; R1 row in the same commit.",
route_origin="LIQUID",route_summary="Correction of 038: CCC rebalance drop 5 to 9 bp, or 12 to 21 with Embarq (was 8 to 24)",event_window="open")
rows=[
("Bank of America fund manager survey, December (161 managers, 12/04 to 12/10): hedge-fund net stock exposure about 16%, lowest since February 2009, while everyone else leaned in: cash 3.5% (BofA's sell signal), net 51% overweight stocks (from 41). Long dollar is the most crowded trade","VIOLET, HENRY, NEXUS, SAM","combo:VIOLET/positioning","Will's bookmark; investingLive read; BofA's report not seen; 16% read off a chart by the poster"),
("The bookmarked note says stocks rose in the six months after all five earlier lows (+10.7% to +38.8%). Five lows picked after the fact, and by its own account the Fed was cutting or on hold each time; it is now raising (4.00 to 4.25%)","VIOLET, RED","combo:VIOLET/positioning","poster's arithmetic, not checked; text partly read, chart read whole"),
("Same survey: 56% expect a big AI spender to announce a capex cut within six months (30% in October); 42% call AI bonds the likeliest source of a credit event; only 14% want companies to spend more","VULCAN, LIQUID, BROCK","combo:VULCAN/capex-cut","investingLive read; secondary"),
("Same survey: a record net 33% call gold undervalued, and few hold it","MIDAS","combo:MIDAS/positioning","secondary"),
("Claim: 'Record bank stock buybacks immediately precede recessions.' Its chart runs 2000 to 2012 and shows ONE case: $32B, $35B and $33B in 2005 to 2007, then $6B in 2008. American Banker: the largest banks bought back a record $33B in Q1 2026 alone","REGINALD, KREW","combo:REGINALD/bank-payouts","chart read whole (Kansas City Fed data, large stress-tested banks); 2026 figure reported, page not read; one case is not a rule"),
("Some economists expect food inflation to speed up in 2027 on tariffs and energy (Bloomberg newsletter: cheaper wholesale food may not lower grocery bills)","CARL, HENRY","combo:CARL/food-prices","headline only; Bloomberg is a stopped site"),
("Japan's 20-year yield 3.450% early 12/16 (FirstSquawk). Korea's KOSPI opened sharply lower on AI worries but ended up 0.59% at 5,040 (Trading Economics)","SAM, VULCAN","combo:SAM/jgb","posts; close secondary"),
("Shipping agency count now 167 incidents and 27 deaths as at 12/16 (FALCON); it replaces 163. FALCON: the Khafji tanker and the 'third tanker' on 003 are PROBABLY ONE ship, not established. HAWK: the Iraqi prime minister's office names one targeted tanker, SUMER, carrying Iraqi crude and contracted by the state oil marketer","BRENT, HAWK, NEXUS","combo:FALCON/vessel-count","owner packets"),
("Russia's truce order at source (Defence Ministry, 12/14): 12/24 to 12/26, 12/31 to 1/02, 1/06 to 1/08, across all of Ukraine; energy sites, ports and ships are NOT named. It overtakes the 'line of contact only' scope on 20261213-005 row 1","FALCON, HENRY, WAL","combo:OSPREY/ceasefire","YURI at primary; OSPREY, BRENT, HAWK and HANS have it direct"),
]
t="| # | Item | Owner | Theme | Standing |\n|---|---|---|---|---|\n"+"\n".join(f"| {i} | {a} | {b} | {c} | {d} |" for i,(a,b,c,d) in enumerate(rows,1))
add(id="SIG-W-20261216-013",
slug="Small-items-Dec-16-afternoon-Will-bookmarks-BofA-survey-hedge-fund-exposure-lowest-since-2009-others-all-in-cash-3.5pct-56pct-expect-AI-capex-cut-bank-buybacks-claim-one-case-IMO-167-truce-order-at-source",
title="Small items, Wed 12/16 afternoon, mostly Will's X bookmarks: hedge funds hold the least stock since 2009 while other managers are all in; over half of managers expect an AI spending cut within six months",
body="# Small items, Wed 12/16 afternoon (Will's bookmarks and owner packets)\n\nLogging is not scoring (WQ-622 A).\n\n"+t+"\n\n**Repeat:** the NAHB index bookmark is on 20261216-005.\n",
source="Will's X bookmarks fetched 2026-12-16T18:54:31Z; investinglive.com 2026-12-15 15:11 GMT, read 13:55 ET; FALCON, YURI packets 2026-12-16; HAWK to FALCON 11:59 ET (commit subject 20d7217d8c); Trading Economics KOSPI page",
origin=["x-bookmark","FALCON","YURI"],action=[],info=["VIOLET","HENRY","NEXUS","SAM","RED","VULCAN","LIQUID","BROCK","MIDAS","REGINALD","KREW","CARL","BRENT","HAWK","FALCON","WAL","PROME"],
precedence="ROUTINE",signal_type="small-items",confidence=0.75,confidence_language="per row",cluster="MISC",domain="META",
entities=["BofA Fund Manager Survey","hedge funds","bank buybacks","KOSPI","IMO","SUMER"],
dispatch_note="Small-items (WQ-622 A); ROUTINE; Will-originated bookmarks read in full where possible. source: x-bookmark.",
route_origin="X-BOOKMARK",route_summary="Small items: BofA survey split, AI capex-cut poll, bank-buyback claim (one case), IMO 167/27, truce order at source",event_window="open")
json.dump(C,open('AGENTS/WALTER/research/2026-12-16_walter-midday/cards3.json','w'),indent=1,ensure_ascii=False)
