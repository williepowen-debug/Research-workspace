import json
C=[]
C.append(dict(id='SIG-W-20261216-020',
 slug='Tanker-LILAC-sunk-by-projectile-33nm-NE-of-Djibouti-Dec-16-1337Z-19-of-23-rescued-4-missing-Saudi-linked-Houthis-likely-no-claim-first-reported-Red-Sea-zone-hit-since-Aug-24-GATE-FALCON-001-override-FALCON',
 title="A tanker was sunk by a projectile 33 nautical miles northeast of Djibouti at 13:37 UTC on Wed 12/16; 19 of 23 crew rescued, four missing. A security firm says the Houthis are the likely attacker; nobody has claimed it. This bears on the event override of GATE-FALCON-001",
 body="""# Tanker sunk near the Bab el-Mandeb strait, Wed 12/16

| Item | What is stated | Source and standing |
|---|---|---|
| **The loss** | Tanker struck by an unidentified projectile 33 nautical miles NE of Djibouti, 'resulting in multiple casualties and the tanker being sunk'. Incident time 13:37 UTC 12/16 | UKMTO Warning 250-26, relayed by gCaptain, AFP (Gulf News) and Maritime Executive, pages read. ukmto.org is a stopped site, not opened |
| **Ship** | LILAC, IMO 9411721, Dominica flag, oil and chemical tanker, about 7,500 dwt, built 2009. Owner given as the **Saudi Bakri Group** | Vanguard (security firm); Maritime Executive for IMO and owner. UKMTO names no ship |
| **Crew** | 23 aboard: 19 rescued by a sailing yacht that saw the attack, 4 missing, 2 injured with burns. No confirmed deaths | Vanguard, via AFP and Maritime Executive |
| **Cargo** | Probably empty: had unloaded oil at Djibouti that morning and was bound for Fujairah | statement attributed to Djibouti's president, Maritime Executive |
| **Attacker** | 'Likely' the Houthis | Vanguard to AFP. **No claim of responsibility and no official attribution found by 16:53 ET** |
| **Last one before this** | No corroborated attack on merchant shipping in the Red Sea since 8/24 (the Saudi tanker AMZAN, off Yanbu) | Joint Maritime Information Center assessment of 12/10, via gCaptain |

**Which sea:** the western Gulf of Aden, at the approach to Bab el-Mandeb. It is **not** Hormuz, so GATE 2 (a Hormuz test) is not touched. Do not add it to today's Basra, Khafji or Fujairah incidents (20261216-003); no source links them.

**Why it matters:** Saudi Arabia has been sending crude out through the Red Sea to avoid Hormuz. An attack here is on that second route, after almost four months without one. WALTER found no statement of rerouting, a Saudi loading stop or a change in insurance terms since the attack; that is early, not reassuring.

**The gate (letter: PROME/GATES.tsv, FALCON's FRESH_LEG_BASELINE.md):** GATE-FALCON-001 says review immediately on any Bab-theater enforcement event, and its examples include 'a hull attacked in the zone'. FALCON's 12/16 11:50 ET status reads override NOT TRIGGERED, no attack found 12/15 to 12/16; that pre-dates these reports. On October 7 an **unclaimed** near miss with no hull hit did not trigger it. Here a hull was hit and sunk, but the attacker is still unnamed officially. FALCON grades it.

**Also today, same theater:** the Saudi-led coalition says a Houthi projectile targeted a power plant in **Jazan province**. Reports conflict: 'struck' (Anadolu) against intercepted and destroyed (Arab News, per a search summary; page not read). Not the Farasan Island plant attack of about 12/06. US embassies in Saudi Arabia, Kuwait and Bahrain issued new security alerts on Houthi and Iranian threats (Anadolu, read); similar alerts went out earlier this month (20261202-027).

**Iran's mine claim, Wed 12/16:** Iran's army says a tanker in a 'prohibited zone' east of Hormuz hit a mine, caught fire and cannot move (Fars, via Anadolu, read). **Claim only**: no ship named, no neutral confirmation. Central Command called earlier claims of this kind false. No gate claimed.

**Market:** Brent February 86.47, up 4.0% on the day; WTI January 78.73, up 3.5% (vendor, about 16:50 ET). The sinking was at 08:37 ET, but WALTER did not establish what drove the rise.

**Action, FALCON:** (1) grade the GATE-FALCON-001 event override on this hull; (2) if it is attributed to the Houthis, say whether it also meets the 'enforcement act on a hull' condition in leg 2's exclusion clause; (3) hull row, and whether confirmed losses go from 7 to 8. **Info, BRENT:** watch Yanbu loadings and tanker routing. **HAWK:** embassy alerts.
""",
 source="gcaptain.com tanker-sinks-after-attack-off-djibouti; maritime-executive.com tanker-sinks-after-attack-in-the-red-sea; gulfnews.com (AFP) 1.500786608; arabnews.pk 3010209; aa.com.tr 4160841 and 4161966; all read 2026-12-16 16:51 to 16:54 ET; yfinance 16:52 ET",
 origin=['WALTER evening sweep'],action=['FALCON'],info=['BRENT','HAWK','SAM','OSPREY','NEXUS','RED','PROME'],
 precedence='IMMEDIATE',signal_type='event',confidence=0.9,confidence_language='confirmed by UKMTO as relayed: a tanker was sunk; reports: ship name, owner and crew count; assessed: Houthi attribution, by one security firm',
 cluster='IRAN_HORMUZ',domain='GEOPOL_ENERGY',entities=['LILAC','IMO 9411721','Bakri Group','Houthis','Djibouti','Bab el-Mandeb','UKMTO 250-26','Vanguard','Jazan','GATE-FALCON-001'],
 dispatch_note="IMMEDIATE: ship sunk in the zone of GATE-FALCON-001, whose letter says review immediately on a hull attacked there. Iran pre-dispatch guard: anchor full sweep 12/14; guard file read WHOLE 12/16; wrong-sea rule and ADD#26 discriminators applied; GATE 1 and GATE 2 not claimed.",
 route_origin='WALTER-SWEEP',route_summary='Tanker LILAC sunk off Djibouti 12/16 13:37Z, 4 missing, Houthis likely, unclaimed; GATE-FALCON-001 event override for FALCON'))
C.append(dict(id='SIG-W-20261216-021',
 slug='Small-items-Dec-16-evening-Lennar-Q4-orders-15954-minus-20pct-margin-guide-11pct-shares-minus-9pct-after-hours-HOMER-graded-Caesarstone-Chapter-11-Fervo-loan-headline-NY-retail-condo-receivership-headline',
 title="Small items, Wed 12/16 evening: Lennar's orders fell 20% and it guides to an 11% gross margin, shares down 9% after hours (HOMER has graded it); Caesarstone files for Chapter 11; two headlines not yet read at source",
 body="""# Small items, Wed 12/16 evening sweep

| # | Item | Standing | Owner |
|---|---|---|---|
| 1 | **Lennar, fiscal Q4:** orders 15,954, -20% y/y, against its own guide of 19,500 to 20,500; gross margin 12.2% (14.4% before $163M of impairments) against a guide of 15.5 to 16.0%; next-quarter gross margin guided at about 11%, with overhead also about 11% of sales; 2027 deliveries planned at about 70,000 against 77,670. Shares $63.50 at 16:53 ET, -9.1% from the close; D.R. Horton -2.1%, PulteGroup -2.0%, KB Home -1.5% (vendor, thin trading) | HOMER read the 8-K at sec.gov (accession 0001628280-26-079770); WALTER read HOMER's packet, not the filing. HOM-12 graded HIT; TERRY has HOMER's packet. Company call Thu 12/17 11:00 ET. **No action: HOMER owns it** | CARL, REGINALD, ISHM, LABOR, CORAL `combo:HOMER/builders` |
| 2 | **Caesarstone** (countertop maker, CSTE, -55%) filed for Chapter 11 in Delaware to sell the business, after a $47.7M silica injury judgment; about 700 claims stayed; up to $35M of financing; little or nothing for shareholders | Yahoo-hosted article 10:26 ET, read. The stated cause is lawsuits, not housing demand | HOMER, BROCK `combo:none` |
| 3 | Fervo Energy up on a $4.8B conditional Energy Department loan for geothermal power | **Headline only** (CNBC movers page, via search). A follow-up search did not find the department's announcement | WATT `combo:none` |
| 4 | A New York retail condo sold out of receivership for $26.5M, 'less than half its debt' | **Headline only** (The Real Deal, 12/16). The page returned an empty response to one request and was not retried. Address, lender and debt not known | CREED `combo:none` |

**Nothing new dated 12/16 found by my search** on private-credit withdrawals, a named bank, insurer or payment firm hit through NemesIIS, a Stellantis rating cut, or a halt to Iraqi oil loading. Absence here means not found, not disproved.
""",
 source="AGENTS/TERRY/inbox/2026-12-16_from-HOMER_lennar-q4-grade-margin-guide-11pct.md (commit 6ba63a63bc); finance.yahoo.com Caesarstone 2026-12-16 10:26 ET, read 16:53 ET; search results for CNBC and The Real Deal; yfinance 16:53 ET",
 origin=['WALTER evening sweep'],action=[],info=['HOMER','CARL','REGINALD','ISHM','LABOR','CORAL','BROCK','WATT','CREED','RED','PROME'],
 precedence='ROUTINE',signal_type='event',confidence=0.8,confidence_language='reports: row 1 from HOMER at the filing, row 2 read, rows 3 and 4 headline only',
 cluster='BANK_COLLATERAL',domain='HOUSING',entities=['Lennar','LEN','Caesarstone','CSTE','Fervo','D.R. Horton'],
 dispatch_note="ROUTINE small-items fold (WQ-622 A). Row 1 is already graded by its owner. Row 4: CREED INFO under the named-case feed; no case entry possible without an address.",
 route_origin='WALTER-SWEEP',route_summary='Evening small items: Lennar Q4 (HOMER graded), Caesarstone Ch 11, Fervo and NY retail condo headlines'))
json.dump(C,open('AGENTS/WALTER/research/2026-12-16_walter-evening/cards2.json','w'),indent=1)
