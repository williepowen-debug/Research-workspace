import json
P='2026-12-16 19:05 to 19:10 ET'
C=[]
C.append(dict(id='SIG-W-20261216-023',
 slug='Basra-UKMTO-warning-251-26-tanker-struck-unknown-projectile-7-to-8-km-from-port-time-late-report-ship-unnamed-may-be-one-of-the-two-on-003-FALCON',
 title="Iraq: UKMTO warning 251-26 says a tanker was struck by an unknown projectile near Basra port; it is a late report, the ship is unnamed, and it may be one of the two already on card 003",
 body="""# UKMTO warning 251-26: a tanker struck near Basra (posted Wed 12/16, carried 21:17 GMT)

| Point | What is stated | Source |
|---|---|---|
| Event | A 'time-late report' from a verified source: a tanker struck by an unknown projectile near Basra port | Middle East Eye entry quoting UKMTO, 21:17 GMT 12/16, read |
| Distance | About 7 to 8 km from Basra port | reported by TASS, page not read |
| Crew, pollution | Crew status unconfirmed; no environmental impact reported | Middle East Eye, read |
| Ship, time of the strike, attacker | Not stated | |

**Do not count it as a third ship yet.** Card 20261216-003 carried two tankers hit by drones while loading near Basra. Press reports say it is unclear whether this warning is the same event (reported, pages not read).

**Also today, headline only:** 'Satellite images show Houthis digging trenches around Bab al-Mandeb' (Al Jazeera, 14:33 GMT 12/16; not opened).

**LILAC (20261216-020):** one search at about 19:05 ET found no Houthi claim or denial and no official attribution. That is not proof there is none.

**Limits:** ukmto.org is a stopped site and was not opened. No loading halt at Basra was found by my search this evening.

**Action:** FALCON: decide whether 251-26 is a new incident or one of the two ships on 003, and correct your ship count only then.
""",
 source='middleeasteye.net live-blog entry 2026-12-16 21:17 GMT (read '+P+'); search results for TASS, Anadolu (anews.com.tr); RESEARCH-INTAKE data/2026-12-16/news.json (22:41Z collection)',
 origin=['RESEARCH-INTAKE'],action=['FALCON'],info=['BRENT','CARL','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.75,confidence_language='confirmed that UKMTO issued the warning (relayed); whether it is a new incident is unknown',
 cluster='IRAN_HORMUZ',domain='GEOPOL_ENERGY',entities=['Basra','UKMTO 251-26','Houthis','Bab el-Mandeb','LILAC'],
 dispatch_note='PRIORITY, not IMMEDIATE: a late report with no ship named that may repeat card 003; no loading halt found.',route_origin='RESEARCH-INTAKE',
 route_summary='UKMTO 251-26: tanker struck near Basra, late report, may be one of the two on 003'))
C.append(dict(id='SIG-W-20261216-024',
 slug='Nvidia-Anthropic-17B-chip-financing-in-talks-Apollo-Blackstone-Goldman-first-under-500B-platform-Nvidia-25pct-residual-value-backstop-Fed-Bowman-warns-same-day-Apple-Micron-8.5B-VULCAN',
 title="AI finance, Wed 12/16: Nvidia and Wall Street lenders are in talks on about $17B of debt to buy chips for Anthropic, the first deal under Nvidia's $500B financing plan, with Nvidia backing up to 25% of the chips' residual value; nothing is signed",
 body="""# AI finance, Wed 12/16 evening

| # | Item | Standing |
|---|---|---|
| 1 | **About $17B of financing for Anthropic to buy Nvidia chips**, being arranged with Apollo, Blackstone and Goldman Sachs. Lenders would rely on Anthropic's credit and a claim on the chips. **Nvidia would guarantee up to 25% of the chips' residual value.** It would be the first deal under Nvidia's plan to draw more than $500B of outside capital | **In talks, not signed.** Financial Times, relayed by investingLive and fnnews.com (both read). Bloomberg calls it early stage, size and structure may change; Reuters has it likely to close in the new year (both reported, pages not read) |
| 2 | Goldman would be the only bank in the group lending its own money, then sell the loans on to other banks. Wall Street expects Anthropic to sell at least $10B of bonds early next year if it gets an investment-grade rating | fnnews.com, citing the FT, read |
| 3 | **Fed Vice Chair for Supervision Bowman**, Yale CEO Summit, 12/16: circular, layered data-center financing is hard to measure and may threaten financial stability; most large banks are well capitalized | Startup Fortune, citing Reuters, read. The speech itself was not read |
| 4 | **Apple and Micron:** agreements worth about $8.5B for custom LPDDR5X memory made in Manassas, Virginia, starting 2028 and running past 2030; Micron adds over $1B of spending there. It is memory for Apple's modems, **not** the high-bandwidth memory used in AI chips. Likely part of Micron's rise today; it says nothing about Thursday's results | Tom's Hardware, read; no company release read |

**Conflict to settle before quoting a size:** 'debt tied to advanced computing' is $680B by October in one article read and over $1.1T in October in another (reported, citing the FT, page not read). The definitions probably differ.

**Why it matters:** rows 1 and 3 point opposite ways on the same day. New lenders are being found for chips; part of the loss if chips lose value would stay with Nvidia; and the bank supervisor has named that structure as a risk.

**Action:** VULCAN: log row 1 as talks only and judge whether a 25% residual-value backstop changes your read of who carries the risk of chip values falling.
""",
 source='investinglive.com 2026-12-16 19:27 ET; en.fnnews.com 202612170521508049; startupfortune.com 2026-12-16; tomshardware.com Apple-Micron 2026-12-16 (all read '+P+'); search results for Bloomberg and Reuters; RESEARCH-INTAKE 22:41Z collection',
 origin=['RESEARCH-INTAKE'],action=['VULCAN'],info=['BROCK','LIQUID','GIBBS','HENRY','REGINALD','CARL','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.8,confidence_language='reported: talks confirmed by three outlets through relays; no agreement signed',
 cluster='AI_INFRA_CAPEX',domain='AI_CAPEX',entities=['Nvidia','NVDA','Anthropic','Apollo','Blackstone','Goldman Sachs','Michelle Bowman','Micron','MU','Apple'],
 dispatch_note='PRIORITY: first deal under the Nvidia financing plan and a same-day supervisor warning on the structure. Talks only.',route_origin='RESEARCH-INTAKE',
 route_summary='Nvidia-Anthropic $17B chip debt in talks, 25% residual backstop; Bowman warning; Apple-Micron $8.5B'))
C.append(dict(id='SIG-W-20261216-025',
 slug='FLG-T-12-landlords-appeal-filed-against-dismissal-of-NYC-rent-freeze-suit-reported-12-16-freeze-stays-in-force-no-stay-found-court-record-not-read',
 title="Flagstar's appeal watch (T-12): New York landlords have appealed the 11/25 ruling that upheld the rent freeze, two outlets report 12/16; the freeze stays in force and no stay request was found",
 body="""# The rent-freeze case goes to appeal (reported Wed 12/16)

| Point | What is stated | Standing |
|---|---|---|
| The appeal | Landlords filed an appeal of the 11/25 dismissal | The Real Deal (12/16 16:28 GMT) and PoliticsNY (21:10 GMT): title and search extract only, neither page read |
| Court | Appellate Division, First Department, arguing the judge deferred too much to the board | reported, page not read |
| The freeze | Remains in force while the appeal runs, unless a court grants a stay | reported, page not read |
| A stay motion | None found by one search | not proof there is none |

**What it changes:** your STATUS says 'no appeal has been found', and T-12 watches to 12/31 for a notice of appeal or a stay motion. The first has now been reported. An appeal is not a reversal: relief for rent-regulated loans would need a stay or a win.

**One bad source to ignore:** a search extract mentions an appellate order for a new board vote. Nothing else supports it.

**Limits:** no court record read; the filing date, the appellants and the docket number are not known. The Real Deal returned an empty page to one WALTER request earlier today and was not tried again.

**Action:** FLG: grade the T-12 appeal leg and update the 'no appeal has been found' line. Find the docket number if you can.
""",
 source='RESEARCH-INTAKE data/2026-12-16/news.json (22:41Z collection), watch phrase rent freeze appeal; search results 2026-12-16 about 19:03 ET; AGENTS/FLG/STATUS.md lines 118 and 169',
 origin=['RESEARCH-INTAKE'],action=['FLG'],info=['CREED','REGINALD','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.85,confidence_language='reported by two outlets; court record not read',
 cluster='BANK_COLLATERAL',domain='PRIVATE_CREDIT',entities=['Flagstar','FLG','NYC Rent Guidelines Board','Appellate Division First Department','rent freeze'],
 dispatch_note='PRIORITY: meets the registered T-12 appeal watch. No stay, so no change to the freeze itself.',route_origin='RESEARCH-INTAKE',
 route_summary='Landlords appeal NYC rent-freeze ruling; FLG T-12 appeal watch met; no stay found'))
C.append(dict(id='SIG-W-20261216-026',
 slug='Abrigo-Sageworks-first-client-notice-found-SCU-Credit-Union-Sharon-Crescent-Massachusetts-intruder-accessed-platform-SSNs-account-data-may-be-exposed-CYB-INC-060-CYPHER',
 title="Abrigo, the lending-software supplier shut by an intrusion on 10/30: a Massachusetts credit union (SCU) says the intruder reached its Sageworks platform and may have accessed customer Social Security and account numbers",
 body="""# The October Abrigo intrusion now has a client reporting exposed customer data

| Point | What is stated | Source |
|---|---|---|
| Client | Sharon and Crescent United Credit Union ('SCU Credit Union'), Massachusetts | ClaimDepot page dated 12/16, read; it cites the Massachusetts Attorney General |
| Where | 'its Sageworks Analyst environment, a platform managed by Abrigo', found 10/30 | same |
| What | An unauthorized actor accessed the platform and 'may have accessed certain customer information': names, Social Security numbers, financial account information, driver's licenses | same |
| How many people | Not stated | |

**Why it matters:** your CYB-INC-060 has 'whether data was taken is not stated', and your record puts Abrigo's clients at more than 2,400 institutions. One client's notice suggests others may follow. It does not show that others were hit.

**Limits:** the page is a law firm's advertisement for clients, so it has an interest in the story. The state notice and the credit union's own letter were not read. No loss of money or service is reported.

**Action:** CYPHER: read the Massachusetts notice, update CYB-INC-060, and look for other Abrigo clients filing state notices. Your record lists the Abrigo state-portal read as not done.
""",
 source='claimdepot.com/investigations/scu-credit-union-data-breach-2026 (read '+P+'); AGENTS/CYPHER/workbook/INCIDENTS.tsv CYB-INC-060; RESEARCH-INTAKE 22:41Z collection',
 origin=['RESEARCH-INTAKE'],action=['CYPHER'],info=['REGINALD','GIBBS','RED','PROME'],
 precedence='PRIORITY',signal_type='event',confidence=0.75,confidence_language='reported by a law-firm page citing the state attorney general; the notice itself not read',
 cluster='CYBER',domain='CYBER',entities=['Abrigo','Sageworks','SCU Credit Union','Sharon and Crescent United Credit Union','CYB-INC-060'],
 dispatch_note='PRIORITY: fills the open data-loss question on a supplier to community banks and credit unions. No wave link claimed.',route_origin='RESEARCH-INTAKE',
 route_summary='First Abrigo client notice found: SCU Credit Union, SSNs may be exposed (CYB-INC-060)'))
C.append(dict(id='SIG-W-20261216-027',
 slug='Small-items-Dec-16-night-13-states-and-DC-FERC-complaint-on-PJM-governance-Resy-offline-suspicious-activity-four-states-sue-AI-labs-Panama-Canal-headline-PHL-owners-seek-dismissal',
 title="Small items, Wed 12/16 night: all 13 PJM states and DC ask federal regulators to change how the grid operator is run; American Express's Resy taken offline; four states sue AI companies; two headlines",
 body="""# Small items, Wed 12/16 night (Research-Intake collection of 22:41Z)

| # | Item | Standing | Owner |
|---|---|---|---|
| 1 | **PJM governance complaint:** all 13 PJM states, DC and the Organization of PJM States filed at FERC on 12/16 for a formal state role and more independence from member companies. The release calls it the first time all have joined together in PJM's 100-year history | Pennsylvania governor's release, read; the complaint itself and FERC's docket number not read. Slow-moving: no price or capacity rule changes now | WATT, VULCAN `combo:WATT/capacity` |
| 2 | **Resy**, American Express's restaurant booking service (over 25,000 venues), offline since early 12/16 after 'suspicious activity'; its sister service Tock still runs. Whether data was taken is not stated | BleepingComputer, 15:46 ET, read. Booking service, not a payments outage; no link to the NemesIIS wave is stated | CYPHER, GIBBS `combo:CYPHER/supplier-route-to-banks` |
| 3 | **Kentucky, New Hampshire, New Mexico and Rhode Island sue** Anthropic, Alphabet, Meta, OpenAI, SpaceX and four Chinese labs to stop 'high-risk' AI training until independently checked. No money sought | BBC, read. A complaint, not a ruling | VULCAN `combo:none` |
| 4 | Panama Canal 'to cap ship transits due to El Nino drought' (DW, 12/16 01:04 GMT) | **Headline only.** Search extracts conflict on the cap and dates (34 a day now, 32 from January or February 2027 is the most recent version) | AEOLUS, FALCON `combo:none` |
| 5 | PHL's private-equity owners ask a court to dismiss a policyholder class action (Mealey's, 12/16) | **Headline only** | SHADE `combo:none` |

**Repeats in the same batch, already carded or graded:** Delaware Life and Guggenheim (001, 014, 015), Lennar (021), homebuilder sentiment (005), lowest-rated junk bonds (007), tanker LILAC (020).
""",
 source='pa.gov press release 2026-12-16; bleepingcomputer.com 2026-12-16 15:46 ET; bbc.co.uk c3pw4glkp202o (all read '+P+'); RESEARCH-INTAKE data/2026-12-16/news.json; search results for the Panama Canal',
 origin=['RESEARCH-INTAKE'],action=[],info=['WATT','VULCAN','CYPHER','GIBBS','AEOLUS','FALCON','SHADE','RED','PROME'],
 precedence='ROUTINE',signal_type='event',confidence=0.85,confidence_language='rows 1 to 3 read; rows 4 and 5 headline only',
 cluster='MISC',domain='META',entities=['PJM','FERC','Resy','American Express','Panama Canal','PHL'],
 dispatch_note='ROUTINE small-items fold (WQ-622 A).',route_origin='RESEARCH-INTAKE',
 route_summary='Night small items: PJM state complaint, Resy outage, states sue AI labs, Panama and PHL headlines'))
json.dump(C,open('AGENTS/WALTER/research/2026-12-16_walter-evening/cards4.json','w'),indent=1)
