import json
T="title only"
rows=[
("**HOUSE AND SENATE CLOCKS, private credit:** the New York Fed finished a review of about 20 banks' private-credit exposure, including JPMorgan, Barclays, Wells Fargo and Morgan Stanley; unnamed sources say each bank got a score; **what it found is not known** (Semafor, Dec 21). The headline says 'Federal Reserve'; it was the New York Fed","page read by a helper [P]","combo:BROCK/bank-links BROCK, REGINALD, LIQUID"),
("**Oaktree's private credit fund met redemptions in full for a third straight quarter** (Benzinga, Bloomberg titles Dec 21). The other side of card 004: not every fund is gated",T,"combo:BROCK/redemptions BROCK"),
("**PIMCO: private credit lenders gain leverage as deal activity slows** (Dec 21); **CoreWeave may need a co-signer as lenders doubt OpenAI** (TheStreet, Dec 21)",T,"combo:BROCK/ai-financing BROCK, VULCAN"),
("**Hyundai's AI-chip loan, signed Dec 17:** 1.76 trillion won (about $1.3B), arranged by Korea Development Bank, called the country's first GPU financing. A state fund lends 1 trillion won, private lenders 763.3 billion. Repayment comes from usage contracts with Hyundai group companies, not from the value of the chips. Rate, term, chip supplier and whether the chips are pledged are not disclosed; the 20,000-chip count is in one outlet and marked undisclosed in the other. **JPMorgan: funding AI chips will be the toughest test for credit markets in 2027** (Startup Fortune, Dec 22, title only)","Hyundai: two trade pages read by a helper [P]; JPMorgan: title only","combo:BROCK/ai-financing BROCK, VULCAN"),
("**Goldman sees AI capex growth peaking, then slowing, in 2027** (TIKR, Dec 22); **Standard Chartered: slower capex growth, more of it debt-funded** (Dec 21). Two outlooks, one view; opinion, not data",T,"combo:VULCAN/capex VULCAN"),
("**Bloom Energy: a key fuel-cell project delayed three months, and another pipeline delay on the AI project it depends on** (Yahoo, Dec 21)",T,"combo:VULCAN/power VULCAN, WATT"),
("**PJM warns of possible controlled outages 'as early as summer 2027'** (T&D World, Dec 21, on a PJM notice dated Dec 16). It gives no megawatts or hours for an outage; the 6.5 GW figure beside it is the known shortfall in the 2027/28 capacity auction. The 13-state FERC complaint is a repeat (20261216-027). Title only: PJM delays a vote on its large-load registry (RTO Insider, Dec 22). **PJM's 2029/30 auction results are due after 16:00 ET today**","T&D World page read by a helper [P]","combo:WATT/pjm-capacity WATT, VULCAN"),
("**ERCOT resumes data-center hookups paused since August; developers have until Jan 29 to drop out** (Texas Dispatch, Dec 21); Texas regulators overhaul grid fees for miners and data centers (Dec 22)",T,"combo:WATT/ercot WATT, VULCAN"),
("**RBC challenges the 2027 oil-glut forecasts and warns of $120 crude** (OilPrice, Dec 22). A broker's view, beside today's 3% rise in Brent",T,"combo:BRENT/forecasts BRENT"),
("**Saudi crude exports bounced back sharply in October** (Baird Maritime, Dec 21); **global diesel exports rebounded in October** (DatamarNews, Dec 21). Old period: October, before the December port attacks",T,"combo:BRENT/product-exports BRENT, FALCON"),
("**Russia will export diesel 'only if there is a domestic surplus', says Deputy PM Novak** (Energy Intelligence, Dec 21; opening lines only were visible). A stance, not a new ban; no dates or volumes. The lane flagged it PRIORITY for BRENT; no new restriction was found, so it rides here. Refinery hits: satellite images show two fuel tanks destroyed at Ilsky (Dec 21; strike carded 20261220-008)",T,"combo:OSPREY/russia-refining BRENT, OSPREY"),
("**BBC: ship attacks in the Strait of Hormuz reached a new weekly record** (Dec 21); **container freight rates up tenfold on Gulf tensions** (Ahmedabad Mirror, Dec 22; route and base not in the title)",T,"combo:FALCON/hormuz FALCON, BRENT, HAWK"),
("**Seattle snowstorm, Dec 20 to 21:** more than 500,000 customers lost power across western Washington at the peak (KUOW, KOMO); more than 200,000 still out at 15:01 PST Dec 21 (FOX13); Sea-Tac had 538 cancellations by 22:00 Sunday and more than 220 by 08:00 Monday (KOMO). From Will's bookmarks; the count was falling by Monday","pages read by a helper [P]","combo:AEOLUS/winter-storms AEOLUS, WATT"),
("**Auto loans 90 or more days delinquent: 5.66% in 2026 Q3, up 0.17 point on the quarter, the highest on a chart that starts in 2003** (Barchart post of a MacroMicro chart; Will's bookmark). It is the share of balances already 90+ days late, a stock. OTTO's 3.02% is the flow into 90+ in the same quarter: both can be right. The New York Fed source table was not opened","chart opened and read; source table not read","combo:OTTO/auto-dq OTTO, CARL"),
("**New-home purchase mortgage applications fell for a fifth straight month despite price cuts** (Mortgage Bankers Association via National Mortgage News, Dec 22; figure not in the blurb). **KB Home reports after today's close.** Same mail: Senate confirmed FHA Commissioner Matt Jones; Wells Fargo named a new home-lending head; the new CFPB head weighs a major overhaul","email read whole [P]; blurbs only","combo:HOMER/builders HOMER"),
("**Fannie Mae resets foreclosure timelines from Jan 1** (Dec 22); **Florida home sales fall while South Florida prices rise** (WPEC, Dec 21); **condo buyers gain an edge in northeast Florida** (News4JAX, Dec 21)",T,"combo:HOMER/housing HOMER, CORAL"),
("**Named properties in distress:** Greenville Mall, Greenville NC: $32.25M top bid at the foreclosure auction, higher bids accepted to Dec 29 (WCTI, WITN) · Woodies Building, Washington DC: heading to a foreclosure sale (Bisnow) · Paramus Park mall, Paramus NJ: for sale amid foreclosure (Bergen Record) · a Northland hotel: possible foreclosure after its value fell 55% (Business Journals; hotel not named in the title)",T,"combo:CREED/cre-distress CREED"),
("**Trepp CRE Rundown, Dec 22:** malls: $39.73B of loans made since 2010 across 428 loans; $14.8B, or 37.3%, still outstanding; six 2016 loans ($187.9M) are past the 10-year term most of them carried. Fresno Fashion Fair (Fresno CA): $325M loan at a 7.43% debt yield, 94% occupied, a term extension is likely. Northwind lent RFR $77.5M on 146 Biscayne Blvd, Miami (condo and hotel, before construction)","email read whole [P]","combo:CREED/malls CREED, CORAL"),
("**Domain and LMXD get $750M to build Greenpoint Landing, Brooklyn** (The Real Deal, Dec 21). The alert says the earlier stack held an $81M senior land loan from Bank OZK; whether OZK was repaid is not stated","alert text only","combo:OZK/payoffs OZK"),
("**Royal Caribbean extends its Port Everglades terminal deal to 2030** (Seatrade, Dec 22)",T,"combo:CRUISE/ports CRUISE, CORAL"),
("**Canada: the deposit insurer CDIC apologises for confusion over whether cyberattacks are covered** (Dec 22). No bank failure in the title. **UK: tax office denies hiding a hack that took 8.5 million people's data** (Dec 22). **Herring Bank breach: 422,332 people** (openclassactions, Dec 21)",T,"combo:CYPHER/claims CYPHER, REGINALD"),
("**Rating agencies downgrade life and annuity issuers** (ThinkAdvisor, Dec 21); **Mark Walter's insurance problems may run deep into 2027** (Crain's, Dec 21). Earlier cuts: 20261219-001 and -006",T,"combo:SHADE/ratings SHADE"),
("**Carl Icahn's empire brought low by billions in bad market bets** (FT, Dec 22)",T,"combo:none BROCK"),
("**Skydance (David Ellison) plans layoffs and delays raises and bonuses** (New York Post, Dec 21)",T,"combo:PROME/ellison PROME, LABOR"),
("**Waltham financial firm plans 297 layoffs after an acquisition** (MassLive, Dec 21); **Dentsu cuts more than 200 in the Americas** (Adweek, Dec 21)",T,"combo:LABOR/layoffs LABOR"),
("**Euro set for its biggest yearly fall in more than a decade; European bank stocks for their worst year since 2022; UK borrowed less than expected in November; TTF rebounds** (FT and Newsquawk titles, Dec 22). TTF January 70.24 on a vendor quote from 05:50 ET, against 68.42 for Dec 21; not a settle",T+"; vendor quote","combo:HANS/europe HANS"),
("**Impala Platinum seals about $220M for full control of the Mimosa platinum mine** (Dec 20); Sibanye sells gold assets to DRDGOLD (Dec 21)",T,"combo:MIDAS/pgm MIDAS"),
("**Beige-goods check, chips:** TrendForce: high-bandwidth memory's share of Samsung and SK hynix profit to fall below 10% in 2026 (Dec 22); shortages of flow controllers threaten 2027 chip-tool deliveries (Dec 21)",T,"combo:VULCAN/memory-cycle VULCAN"),
("**US bars prediction-market bets on death and war: bill passed** (BBC, Dec 22)",T,"combo:ORACLE/venues ORACLE"),
]
rows[0]=(rows[0][0].replace("HOUSE AND SENATE CLOCKS, private credit:","Banks and private credit:"),)+rows[0][1:]
rows[27]=(rows[27][0].replace("Beige-goods check, chips:","Memory and tools:"),)+rows[27][1:]
tab="\n".join(f"| {i} | {a} | {b} | {c} |" for i,(a,b,c) in enumerate(rows,1))
body=f"""# Small items, Tue Dec 22 morning

From the Research-Intake collections of Dec 21 (rewritten, 153 titles) and Dec 22 11:46Z (151 titles), every title read; Will's listed-sender mail since Dec 21 14:25Z; and Will's bookmarks. **Title only means the page was not read.** Logging is not scoring; each line names its owner theme.

| # | Item | Read how | Owner |
|---|---|---|---|
{tab}

**Repeats, no new card:** 10-year yield over 5% (20261221-009); UKMTO 257 and 258 (20261221-001) and 259 to 262 (20261222-001); 1-month HIBOR 4.01%, China's loan prime rates, Nomura yen (20261221-004); CoreWeave's $4.3B loan (20261215-003); Saguaro hotel (20261218-009); Northern Village (20261219-004); Kansas claims system (20261222-005); Russia's output low (20261221-004). LILAC did not sink (20261220-019): the Daily Sabah Dec 17 title is the old error.

**A date trap:** Moomoo's line that KBE and KRE 'just had their longest losing streak on record' describes the run carded Dec 14 (20261214-006), not this week. KRE closed at 60.70 on Dec 21.

**No ask.** Owners read their lines on the BOARD."""
info=[]
for r in rows:
    for n in r[2].split(' ',1)[1].replace(',',' ').split():
        if n not in info: info.append(n)
card=dict(id="SIG-W-20261222-008",
slug="Small-items-Dec-22-morning-NY-Fed-private-credit-bank-review-done-findings-unknown-auto-90-plus-5.66pct-Q3-Seattle-storm-500k-outages-ERCOT-hookups-resume-RBC-120-crude-Greenville-Mall-auction-malls-37pct-outstanding",
title="Small items, Dec 22 morning (titles unless marked): New York Fed finishes a review of banks' private-credit exposure, findings not known; auto loans 90+ days late 5.66% of balances in 2026 Q3 (chart); Seattle storm cut power to 500,000+; ERCOT resumes data-center hookups; four named properties in foreclosure; and 24 more",
body=body,source="Research-Intake data/2026-12-21 and 2026-12-22 news.json, 304 titles read; Gmail listed senders after 2026-12-21T14:25Z; X bookmarks 1 to 7; Semafor, KUOW, KOMO, FOX13, T&D World, Energy Intelligence (lede) and two Hyundai loan pages read by a helper [P]; MacroMicro chart image opened; BOARD searches by subject",
origin=["Research-Intake","Gmail","Will X bookmarks"],action=[],info=info,precedence="ROUTINE",signal_type="context",confidence=0.5,confidence_language="mostly headlines only; marked rows were read",
case=["Greenville Mall, Greenville NC","Woodies Building, Washington DC","Paramus Park, Paramus NJ","Fresno Fashion Fair, Fresno CA"],
entities=["New York Fed","Oaktree","ERCOT","PJM","RBC","Seattle","MacroMicro","Greenville Mall","Paramus Park","Trepp","Bank OZK","CDIC"],cluster="MISC",domain="MULTI",dispatch_note="WQ-622 A small-items fold. News, mail and bookmark manifests close on this card.",route_origin="Research-Intake, Gmail 7k, X bookmarks 7h",route_summary=f"{len(rows)} small items Dec 22 morning; repeats listed")
json.dump([card],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards3.json','w'),indent=1)
