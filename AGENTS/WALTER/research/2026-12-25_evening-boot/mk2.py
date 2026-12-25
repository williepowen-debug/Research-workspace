import json
D="AGENTS/WALTER/research/2026-12-25_evening-boot/"
b1="""# Kataib Hezbollah says it attacked a US base in Kuwait on Dec 24; no confirmation, no reported casualties

**Update to 20261225-003, which had Kuwait blaming unnamed groups in Iraq. One of them has now claimed it, and named a US target.**

| Point | What is established | Basis |
|---|---|---|
| **The claim** | The Iraqi militia Kataib Hezbollah said on Telegram on Dec 25 that it attacked a US base in Kuwait on Thursday, Dec 24, in answer to "American aggression against Iraq". **The base is not named and no damage is stated** | Reuters text at Al-Monitor, Middle East Eye; both read [P] |
| **What it answers** | A strike in southern Iraq on Monday, Dec 21, that killed four, described to Axios by a US official as American. The Pentagon declined to comment (20261222-003) | same Reuters text |
| **US and Kuwaiti view** | **No US statement and no casualty report found** (two searches). Kuwait says the drones came from Iraqi territory; Saudi Arabia, Bahrain and Jordan condemned the attack | Iran International, read [P] |
| **Baghdad** | A delegation goes to Tehran Saturday, Dec 26 (Al Hadath, unnamed sources, by relay). The prime minister says he has "signed the death certificate" of weapons outside state control | Iran International, read [P] |
| **Iran's mine claim** | The Revolutionary Guards' navy says two more tankers "hit mines" and burned early Friday, one east of Hormuz and one north of Oman's Ghanam Island. **Claim only:** no names, and no matching warning in UKMTO emails to 17:50 ET. A shipping-association security chief told AFP ships are being hit by drones and missiles, not mines | Rudaw, read [P] |
| **Tanker off Jubail (UKMTO 270)** | A Panama-flagged chemical and products tanker with a manager in the UAE. **One analyst's post, by relay; not confirmed** | reposted text of @_MartinKelly_, read |

- **Rhetoric, same two days:** Trump on Dec 24 said that if Iran does not "behave" it "won't be around very long". The Guards on Dec 25 said renewed strikes would halt 25 million barrels a day of Gulf output for up to three years. Neither is an action.
- **Still unknown:** whether Friday evening's Kataib Hezbollah convoy in Baghdad ran. A third search, in Arabic, found only the plan.

**So what:** the militia Baghdad is trying to disarm now claims an attack on US forces, which raises the chance of a US strike inside Iraq. Basra crude loading is the oil exposure; nothing here says it has slowed. **Would weaken this:** a US statement that no base was attacked.

**ACTION FALCON:** does the claim move your odds on a deadly Iraqi clash (about 25% to Dec 29), a Basra stop (20%) or a US service member killed (4%)? By your next session, with 20261225-003.
"""
b2="""# Trump says the US will decide on military action in Cuba within "the next couple of weeks"

**This is a change from the Dec 23 card, which carried his Politico remark that no "immediate situation" needs US action (20261223-007).**

| Point | What is established | Basis |
|---|---|---|
| **The statement** | To NBC News by phone, Dec 24: "We don't know, but over the next couple of weeks we'll figure it out." On weapons: "We don't know if they are making weapons or anything" | The Hill at Yahoo, read [P], quoting NBC |
| **"It could happen sooner"** | Said to reporters in Florida | reported, page not read (search summary) |
| **Forces** | Hundreds of Marines going to Guantanamo Bay for training exercises "in the next few weeks", per two US officials | The Hill at Yahoo, read [P]; same as 20261222-022 |
| **Congress** | Sen. Reed, the incoming Armed Services chair, says there is no imminent threat and that congressional authorization is needed | The Hill at Yahoo, read [P] |

**No order, date or decision exists.** Trump also said last week that he expected something "dramatic and positive" with Cuba "before two years", so his own timing is not consistent.

**So what:** the window he gave runs to about Jan 7. The exposure is Florida first (migration, ports, cruise routes), then oil and shipping in the Florida Straits. **Would weaken this:** a deal through Secretary Rubio's talks, or the exercise ending with no new forces.

**ACTION HAWK:** on my reading this meets none of your ORANGE conditions (naval group, flight bar, embassy departure, public dated demand, US-Cuban fire). Does a stated window still move your unscored odds to Jan 31 (ORANGE about 30%, US strike about 12%)? By your next session.
"""
b3="""# Small items, Dec 25 late evening: private-credit year-end figures, war energy bill, Ukraine truce over

| # | Item | Figure and basis | Owner |
|---|---|---|---|
| 1 | Private credit at year-end (Reuters, Dec 24; the title was on 20261224-012, now read) | **Borrowers:** 50 borrowers with $2.93B of loans moved from full cash interest to paying part in more debt in Q3, from 32 and $1.34B in Q1. Cost basis of restructured private loans $2.73B in Q3 from $1.18B in Q2; estimated recovery 51% from 53.9% (Octus). **Funds:** Apollo Debt Solutions requests 13.3% of shares from 14.7%, paying 5%, about $700M; **but new requests there rose 15% to about $416M** (TD Cowen). 26 of 45 listed lenders trade below 70% of stated asset value, 3 at the start of 2025 (Morningstar DBRS). Reuters text at KFGO, read [P] | BROCK, LIQUID |
| 2 | Cost of the energy shock in 2026 | Fuel importers paid about $680B more than expected; US exporters gained about $72B, Russia $52B. Includes forecasts for November and December. Research group CREA in the FT, by relay at Iran International, read | BRENT, HAWK |
| 3 | Ukraine holiday truce | The first 48-hour truce ended 16:01 ET Dec 25 with no extension; US European Command said neither side reported major long-range strikes during it. Next windows Dec 31 to Jan 2 and Jan 6 to 8. **No report found of strikes after it ended.** Reported, pages not read (search summary) | OSPREY, HAWK |

**Checked, nothing new found:** the chip bill is still unsigned in every report found (deadline Jan 1). The Fed's Dec 23 custody figure is still not posted. Nebius's latest company report at the SEC is Nov 12. No bank failure reported Dec 24 or 25 in one search.

No ask. Tags: combo:BROCK/private-credit; combo:BRENT/energy-cost; combo:OSPREY/truce.
"""
def c(i,slug,title,body,src,orig,act,info,prec,typ,conf,lang,cl,dom,ent,note,ro,rs): return dict(id=i,slug=slug,title=title,body=body,source=src,origin=orig,action=act,info=info,precedence=prec,signal_type=typ,confidence=conf,confidence_language=lang,cluster=cl,domain=dom,entities=ent,safety_net="clear",event_window="open",dispatch_note=note,route_origin=ro,route_summary=rs)
j=[c("SIG-W-20261225-005","Kataib-Hezbollah-claims-Dec-24-attack-on-US-base-in-Kuwait-no-confirmation-no-casualties-reported-IRGC-claims-two-more-tankers-hit-mines-Dec-25-claim-only-FALCON",
"Kataib Hezbollah claims the Dec 24 attack on a US base in Kuwait; no US confirmation and no casualties reported; Iran claims two more tankers hit mines on Dec 25, claim only",
b1,"Reuters text at Al-Monitor; Middle East Eye; Iran International; Rudaw; pages read 2026-12-25 evening ET",["Reuters","Middle East Eye","Iran International","Rudaw"],["FALCON"],["BRENT","HAWK","RED","PROME"],"PRIORITY","event",0.85,"reports: the claim is confirmed as made; the attack's target and effect are not","IRAN_HORMUZ","GEOPOL_ENERGY",["Kataib Hezbollah","Kuwait","IRGC","UKMTO 270"],"PRIORITY: first named claimant, US target. Update to 20261225-003 and 20261222-003.","WALTER-SEARCH","Kataib Hezbollah claims 12/24 drone attack on US base in Kuwait; no US confirmation or casualties; IRGC two-tanker mine claim 12/25 uncorroborated; Iraqi delegation to Tehran 12/26"),
c("SIG-W-20261225-006","Trump-tells-NBC-Dec-24-US-will-figure-out-Cuba-military-action-over-next-couple-of-weeks-no-decision-or-date-Marines-to-Guantanamo-HAWK",
"Trump told NBC on Dec 24 the US will figure out over the next couple of weeks whether to take military action in Cuba; no decision or date",
b2,"The Hill at Yahoo News, page read 2026-12-25 evening ET, quoting NBC News",["NBC News","The Hill"],["HAWK"],["CORAL","MARCO","CRUISE","BRENT","RED","PROME"],"PRIORITY","policy",0.88,"reports: the quote is carried from NBC; no decision exists","MISC","GEOPOL",["Cuba","Guantanamo Bay","NBC News"],"PRIORITY: first stated decision window; changes 20261223-007.","WALTER-SEARCH","Trump to NBC 12/24: Cuba military action to be figured out over next couple of weeks; no decision; Marines to Guantanamo"),
c("SIG-W-20261225-007","Small-items-Dec-25-late-evening-private-credit-year-end-figures-restructured-loans-2.73B-recovery-51pct-energy-shock-680B-Ukraine-truce-ended",
"Small items, Dec 25 late evening: private-credit year-end figures; the 2026 energy shock cost importers about $680B; Ukraine's first holiday truce ended",
b3,"Reuters text at KFGO; Iran International relay of the FT; search summaries",["Reuters","FT"],[],["BROCK","LIQUID","BRENT","HAWK","OSPREY","RED","PROME"],"ROUTINE","event",0.8,"reports: row 1 page read; row 2 by relay; row 3 search summary only","MISC","MULTI",["Octus","TD Cowen","Morningstar DBRS","CREA"],"Small-items card (WQ-622 A).","WALTER-SEARCH","Private-credit year-end figures (Octus, TD Cowen, DBRS); CREA 680B energy cost; Ukraine truce ended without extension")]
json.dump(j,open(D+"cards2.json","w"),indent=1,ensure_ascii=False)
