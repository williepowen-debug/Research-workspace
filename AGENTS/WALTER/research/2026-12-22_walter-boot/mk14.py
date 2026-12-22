import json
a=dict(id="SIG-W-20261222-021",
slug="Evening-Dec-22-UKMTO-264-time-late-tanker-struck-near-Basrah-Oil-Terminal-0936Z-UKMTO-263-bulk-carrier-and-military-forces-1812Z-Guards-Navy-claims-four-tankers-exploded-Hormuz-claim-only-Army-navy-claims-one-FALCON",
title="Gulf shipping, evening Dec 22: UKMTO adds a time-late tanker strike near Basrah Oil Terminal (09:36Z) and a bulk carrier incident with military forces (18:12Z); the Guards Navy claims four tankers exploded around Hormuz (claim only)",
body="""# Two more UKMTO warnings, and an Iranian claim of five burning tankers that nobody else confirms

| Item | What is stated | Status |
|---|---|---|
| **UKMTO 264-26** (sent 21:49Z, time-late) | Dec 22 09:36Z: a tanker "struck by an unknown projectile, on the starboard side, in the vicinity of Basrah Oil Terminal, Iraq". No casualties, no environmental impact at time of report. Source: third party | Read at the email [P] |
| **UKMTO 263-26** (sent 21:28Z) | Dec 22 18:12Z: "a maritime security incident involving a Bulk Carrier and military forces". No casualties; damage unknown. **No position in the email text**; the attached PDF was not opened | Read at the email [P] |
| **Guards Navy claim** | Four tankers "suffered explosions and fires" since early Tuesday: two in ship-to-ship crude transfers east of the strait, two that "encountered naval mines" in the west | Tasnim read [P for the claim]. **CLAIM ONLY.** No ship named |
| **Army navy claim** | One more tanker, tracking off, hit mines and stopped | Munsif Daily relay [S]. CLAIM ONLY; may or may not be one of the four |
| Threat | Supreme National Security Council secretary Rezaei: a "painful" response to recent killings of Iranians | Munsif Daily relay [S] |

**Do not merge:**
- **264 against card 002:** the two tankers there (Trident 9, Ophelia I) were hit near the same terminal this morning. 264's logged time is later than the strike times BRENT carries (01:30 and 02:30 ET, which is 06:30Z and 07:30Z). It may be a third ship or a late log of one of the two. NOT ESTABLISHED.
- **The four-tanker claim repeats a pattern:** near-identical wording was issued for Dec 7 (20261208-026) and Dec 16 (20261216-030), and two tankers were claimed on Dec 19 (20261219-002). None was confirmed when carded. No UKMTO warning WALTER has read today reports a mine strike.

**Market:** February Brent 93.97 at 16:55 ET (vendor), against 93.93 at 16:05 ET. No evening trade had been read when this was sent; the claim was public before the US open.

**Gates:** no mine strike confirmed by a non-Iranian source, no sinking. `anchor_unverified_as_of: 2026-12-20` (last full Iran sweep).

**ACTION FALCON:** log 263 and 264; say whether 264 is a third Basra ship or one of Trident 9 and Ophelia I; keep the four-tanker claim as claim-only unless a named hull appears. **By:** your next session.""",
source="UKMTO WARNING 264-26 and ADVISORY 263-26, emails read 2026-12-22 about 23:02Z; Tasnim English 3779044; Munsif Daily; Will's X bookmark (@FirstSquawk 12:53Z)",
origin=["UKMTO","Will's X bookmarks"],action=["FALCON"],info=["BRENT","HAWK","NEXUS","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.8,confidence_language="UKMTO items at source; Iranian claims unverified",
entities=["UKMTO","Basrah Oil Terminal","IRGC Navy"],cluster="IRAN_HORMUZ",domain="GEOPOL_ENERGY",dispatch_note="Iran guards: Tasnim mine-claim, clock and no-merge blocks applied. Doorbell row for FALCON.",route_origin="Will X bookmarks; UKMTO email",route_summary="UKMTO 263, 264; Guards Navy four-tanker claim (claim only); FALCON to reconcile 264 with Trident 9/Ophelia I")
b=dict(id="SIG-W-20261222-022",
slug="US-speeding-up-plans-for-possible-strikes-on-Cuba-NYT-Dec-22-hundreds-of-Marines-and-special-forces-to-Guantanamo-no-final-decision-China-pledge-covers-its-companies-not-defense-CORAL-MARCO-CRUISE",
title="Cuba, Dec 22: the US is speeding up planning for possible strikes and sending hundreds of Marines and special forces to Guantanamo (NYT); Trump has made no final decision. China's 'all necessary measures' line is about its companies",
body="""# A US strike on Cuba is being planned for, not ordered; Florida is the exposure

First Cuba card in WALTER's December record; no earlier one was found by my search.

| What | Source and standing |
|---|---|
| The US is accelerating plans for possible military or covert strikes on Cuba's drones, air defenses and equipment | New York Times, Dec 22, citing unnamed US officials; read in two relays (Clash Report, CubaHeadlines), **not at the Times** |
| **Trump has made no final decision**; timing unclear | same |
| Hundreds of Marines and Special Operations forces go to Guantanamo Bay in the coming days, for about a month; it may include a raid rehearsal meant to rattle Havana | same; Southern Command confirmed training on Dec 22 |
| The large naval force used before the January Maduro raid has **not** been assembled | same |
| An ex-Southern Command analyst reads it as "primarily" part of a pressure campaign | CubaHeadlines relay |
| Cuba's economy minister expects GDP to shrink about 12% in 2026; fuel blockade, food shortages, power cuts | TBS News relay, Dec 21 |

**One bookmarked claim is overstated.** @HormuzLetter says China will take "all necessary measures" to protect Cuba. The ministry's words, as relayed: it "will support Cuba" in upholding sovereignty, and will "take all measures necessary to safeguard the legitimate rights and interests of **Chinese enterprises in Cuba**". That is not a defense pledge.

**So what (WALTER's inference):**
- **Florida:** Cuba is 90 miles away. A strike or a deeper collapse could bring a migration surge (MARCO) and hit South Florida travel and business confidence (CORAL).
- **Cruise lines:** Caribbean routes and Florida home ports sit next to any operation (CRUISE).
- **Markets:** a second conflict beside Iran. No market move is tied to this report in what I read.

**What would change it:** a named order, a carrier or amphibious group moving to the Caribbean, airspace closures, a Coast Guard mass-migration notice, or cruise itineraries changing.

**No ask;** this is for your risk picture. Odds belong to ORACLE.""",
source="Clash Report and CubaHeadlines relays of the New York Times, Dec 22 2026; TBS News, Dec 21-22 2026; Will's X bookmark (@HormuzLetter 19:15Z)",
origin=["Will's X bookmarks"],action=[],info=["CORAL","MARCO","CRUISE","HAWK","ORACLE","HENRY","NEXUS","RED","PROME"],precedence="PRIORITY",signal_type="event",confidence=0.75,confidence_language="reported by the Times through relays; no decision made",
entities=["Cuba","US Southern Command","Guantanamo Bay","China Foreign Ministry"],cluster="MISC",domain="GEOPOLITICS",dispatch_note="gvwire.com (Times copy) returned 403, one try; not retried.",route_origin="Will X bookmarks",route_summary="Cuba: US strike planning speeds up (NYT), Marines to Guantanamo, no decision; China line is about its companies")
c=dict(id="SIG-W-20261222-023",
slug="Small-items-Dec-22-evening-bookmarks-debt-limit-room-448.5bn-Vistra-12529MW-at-cap-Athene-zero-pension-deals-2.1tn-refinancing-headline-record-1.7tn-buybacks-Japan-budget-over-150tn-yen",
title="Small items, Dec 22 evening (Will's bookmarks and SAM): $448.5B left under the debt limit, Vistra cleared 12,529 MW at the cap, no Athene pension deals this year, a $2.1T refinancing headline, record buybacks, Japan's budget over 150T yen",
body="""# Small items: Will's bookmarks, Dec 21 to 22, and one SAM packet

Post text only unless marked; reported, page not read.

| # | Item | Source | Owner |
|---|---|---|---|
| 1 | Treasury has **$448.5B of borrowing room** before the $41.1T debt limit as of Dec 18 | @FirstSquawk, citing Treasury | combo:BOND/debt-limit BOND, LIQUID |
| 2 | **Vistra** cleared about 12,529 MW in PJM's auction at a weighted average of $337.83 | @FirstSquawk, citing an SEC filing, not opened | combo:WATT/pjm-capacity WATT |
| 3 | **Athene:** $10.4B of pension deals in 2023, zero this year through September; a chart shows about 25% of its general account in non-mortgage asset-backed securities in 2024 against an average near 10% | @UnicusResearch; chart viewed, source line AM Best filings | combo:BROCK/life-insurers BROCK |
| 4 | **$2.1T of debt coming due** for the weakest borrowers | Bloomberg headline only (stopped site) | combo:BROCK/refinancing BROCK, LIQUID, BOND |
| 5 | Two more software companies refinanced leveraged loans at **higher rates** than the debt replaced | Bloomberg headline only | combo:BROCK/software-loans BROCK, LIQUID |
| 6 | **Record stock buybacks announced: about $1.7T** through Dec 14 | chart viewed, Birinyi Associates; these are announcements, not purchases | combo:HENRY/flows HENRY |
| 7 | Blackstone expects more than $1.175B of realized performance and investment income, Oct 1 to Dec 22 | @FirstSquawk, citing an SEC filing, not opened | combo:BROCK/alt-managers BROCK |
| 8 | "US home prices fall for the first time in 16 months" | @PolymarketMoney; **no source or index named, and one search did not find it**. Do not use as a figure | combo:HOMER/prices HOMER |
| 9 | 17 banks over $250B hold about 60% of deposits ($12.7T); 146 banks of $10B to $250B hold $5.3T; 4,121 under $10B hold $3.0T [Sep 2026] | chart viewed, FDIC data; the poster's remark that regionals "need" deposits to survive is opinion | combo:REGINALD/deposits REGINALD |
| 10 | **Florida dengue: 740 cases as of Dec 12**, called a US record; Hillsborough 511 | Palm Beach Post post; page refused (402) | combo:CORAL/tourism-health CORAL |
| 11 | Wealthy colleges cutting costs on rising expenses, falling enrollment and federal policy | Washington Post post text | combo:none |
| 12 | **Japan's FY2027 budget now reported over 150T yen**, from 122.3T initial for FY2026 (about 140.6T with the supplementary); new bonds still about 40T; Cabinet decision expected Dec 25 | SAM packet 17:22 ET (Kyodo, Mainichi, Jiji; not final) | combo:BOND/japan-fiscal BOND, LIQUID |

**Repeats, not carded again:** nine posts on the PJM auction (cards 016 and 019; one says prices are a "record", true in dollars but it is the regulated cap); Treasury's $6B buyback (BOND read it at 14:20 ET); consumer confidence 92.2 (card 014); 10-year above 5% (card 018).

**No ask.**""",
source="Will's X bookmarks, fetched 2026-12-22T23:00Z; SAM packet 2026-12-22 17:22 ET",
origin=["Will's X bookmarks","SAM"],action=[],info=["BOND","LIQUID","WATT","BROCK","HENRY","HOMER","REGINALD","CORAL","RED","PROME"],precedence="ROUTINE",signal_type="context",confidence=0.5,confidence_language="mostly post text",
entities=["US Treasury","Vistra","Athene","Blackstone","Birinyi Associates"],cluster="MISC",domain="MULTI",dispatch_note="WQ-622 A small-items fold.",route_origin="Will X bookmarks; SAM packet",route_summary="Small items: debt-limit room, Vistra, Athene, refinancing, buybacks, deposits, dengue, Japan budget")
json.dump([a,b,c],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards14.json','w'),indent=1)
