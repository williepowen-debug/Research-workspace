# Source durability list, 2026-11-30

**For Will.** Prepared overnight 2026-11-30 from 01:33 ET by a read-only researcher for PROME, on your approval of PROME's option 11 at 01:08 ET. **Built only from records already in the repository. No site was contacted tonight, and no price was pulled.** Each line's file and line number is in `SOURCE_DURABILITY_evidence.md` beside this page.

## The whole story

About 80 outside websites have refused or challenged this machine's programs in the desks' records. Most of these refusals date from 11/17 to 11/30; CME's goes back to 9/24. Most of them cost little. **14 of them sit under something live** (rows 1–9, 11 and 14–16 below):
- 1 live gate: HOMER's thesis kill rail, through three of its legs.
- 10 dated forecasts or scheduled grades.
- 5 inputs to desk scores.
- No live trade card. TERRY's two live cards rely on FRED, the DTCC swap data and Yahoo, and none of those has refused us.

The other rows ranked below feed desk work but no registered gate, forecast, score or card.

**The three most dangerous single points of failure:**
1. **S&P Global (pmi.spglobal.com).** ISHM's registered factory-survey grade is due Tuesday 12/01 at 09:45 ET. It cannot fire without S&P's own release wording. S&P refused us four times between 11/23 and 11/30, and there is no free substitute.
2. **CME (cmegroup.com).** CME publishes the official settlement prices for futures. You promised CME in writing that we will not automate requests to it again. The gold rules now grade on a copy of the price from Yahoo, so that fallback depends on the Yahoo question. WILL_QUEUE 774 was withdrawn 01:47 ET 11/30 as a duplicate of WQ-735 (ruled 11/23); Yahoo goes on the 12/07 list (D:L1237).
3. **Investing.com, for the MOVE bond-volatility index.** MOVE feeds VIOLET's rates score, which currently sits at 5. Investing.com refused our plainly named client. The only fallback is Yahoo's copy of the index, which the desk calls unreliable on its own. The desk's script still reads Investing.com under a browser-style name: its ledger shows readings dated 11/25 and 11/27, both after the refusal.

**The biggest failure that is not a block:** PJM's price feed has rejected your access key since 11/16. Because of that, WATT's forecast due Wednesday 12/02 (WATT-13) cannot be graded. It has no substitute source.

**Limits:** "Refused" here means what a desk recorded, which is often one request on one day. Nothing was re-tested tonight. The count of about 80 is approximate, give or take about 5, because it depends on how sites are grouped.

## Ranked list, most dangerous first

The ranking asks four questions:
- Does a live gate, card or dated forecast become ungradeable without this source?
- Is there no substitute?
- How many desks use it?
- How often has it cost a reading in the records?

Evidence tags: **VERIFIED** means a dated desk record of the refusal. **RELAYED** means the record quotes another desk. **INFERRED** means the conclusion is drawn from records but no record states it directly.

| # | Source | What we use it for | What depends on it (owner) | How it refuses, since when | What desks do instead, and the cost | Disposition and reason | Tag |
|---|---|---|---|---|---|---|---|
| 1 | S&P Global (pmi.spglobal.com, www.spglobal.com) | Factory survey (PMI) releases; credit-rating texts | ISHM's factory grade R1, Tue 12/01 (DOCKET L1080): "CANNOT-FIRE" without the issuer's wording. Rating texts for SoftBank (SAM, SHADE, RED) | HTTP 403 on 11/23, 11/25, 11/29 and 11/30 | Press copies give the headline number only. The detail the rule needs is unread | **WILL DOWNLOADS BY HAND:** the monthly US manufacturing release page, once a month, next on 12/01. A paid licence is the only automated route | VERIFIED |
| 2 | CME Group (cmegroup.com) | Official futures settlements, FedWatch, contract dates | MIDAS gold score and its $3,317 kill line (WQ-763 B, WQ-770 A). BRENT settlement grades. HENRY, LABOR and at least nine desks in all | 403 "IP address is blocked due to suspected web scraping": first 9/24, a hard block about 10/26–10/28. Your 11/29 promise: no automation, ever | A vendor (Yahoo) daily close labelled as a copy, plus wire-reported settles. Weaker: the copy and the cross-check may share one data feed | **LICENSED FEED NEEDED:** CME's 11/29 reply pointed to its paid DataMine service. Your decision | VERIFIED |
| 3 | Investing.com (www.investing.com) | The MOVE bond-volatility index | VIOLET's rates-volatility score (5, red), last reading 95.30 [11/27] | 403 on 11/20, and on 11/23 to the plainly named client | Yahoo's ^MOVE, which froze for 17 sessions in July. The desk's script `move.py` still carries a browser-style name, and its ledger records Investing.com readings for 11/25 and 11/27 | **LICENSED FEED NEEDED:** MOVE belongs to ICE, and the 11/23 test found no free official source | VERIFIED |
| 4 | Fannie Mae (www.fanniemae.com) | Multifamily serious-delinquency figure | HOMER's kill rail, GSE leg (GATE-HOMER-THESIS-KILL): this leg helps decide whether the thesis is killed | 403 on 11/23 and 11/24 | You downloaded the October Monthly Summary PDF by hand on 11/24 (0.65%) | **WILL DOWNLOADS BY HAND:** the Monthly Summary PDF, once a month | VERIFIED |
| 5 | Cboe delayed-quote service (cdn.cboe.com, one endpoint) | Live option chains and quotes | HENRY's dealer-positioning map, unpublished since 11/19. VIOLET's live implied-correlation quote | Cloudflare 403 from 11/20, refused under both client names by 11/24. Desk scripts kept calling it after 11/20 | A vendor option chain through the same Yahoo library. HENRY calls it a free-tier proxy. A plainly named test of that library's option calls failed 0 of 6 on 11/23 | **SUBSTITUTE IN USE:** weak, and it depends on the Yahoo decision. Cboe's history files still work | VERIFIED |
| 6 | UKMTO and JMIC shipping notices (ukmto.org); CENTCOM releases (centcom.mil) | Confirmed attacks on ships, mines, losses | FALCON forecast FAL-12, due 12/31. The letter of FALCON's Red Sea gate names UKMTO, but that leg already fired on 7/23. FALCON's loss count; HAWK's war-risk read | UKMTO 403 at least five times, 11/21–11/29. CENTCOM 403 since 9/1 | Press and wire quotes of the notices, plus WALTER's images. Second-hand and late, and the hull names are often missing | **SUBSTITUTE IN USE:** quoted notices | VERIFIED |
| 7 | Mortgage Bankers Association (mba.org) | Delinquency survey; weekly mortgage applications | HOMER's FHA delinquency row and kill-rail amplifier A1 (graded, but it does not decide the kill) | 403 across the whole site since 11/20 | A word-for-word copy on CalculatedRisk. Secondary tier, and one part of A1 has no reading at all | **SUBSTITUTE IN USE:** the mirror | VERIFIED |
| 8 | FFIEC call-report website (ffiec.gov) | Bank call reports | REGINALD forecast REG-35, due 2027-03-01 (DOCKET L1052). FLG's Q4 call report | 403 on 11/25; CAPTCHA on 11/29 | FDIC-hosted copies | **OFFICIAL INTERFACE EXISTS:** FFIEC's call-report web service. FLG already holds a token for it, which expires 2027-01-31. Not tested tonight for REGINALD's fields | VERIFIED |
| 9 | Federal Register website (federalregister.gov) | Rule and disaster notices | CORAL forecast CORAL-04, due 12/31. CARL's Section 301 text, due 12/01 | An "unblock" page on 11/25; full-text search "temporarily deactivated" on 11/29 | CORAL read the Register's own API on 11/25 | **OFFICIAL INTERFACE EXISTS:** the Federal Register API and GovInfo. Untested tonight | VERIFIED |
| 10 | FEMA (fema.gov, DisasterAssistance.gov) | Florida disaster declarations; flood-insurance lapse wording | CORAL's Florida flood work and its FEMA cost-shift commission, due 12/04. AEOLUS | "Access Denied" from 11/24 to both plain client names; still refused 11/30 | OpenFEMA (the agency's open data) and the Federal Register. FEMA's page wording stays unread | **OFFICIAL INTERFACE EXISTS:** OpenFEMA, already in use | VERIFIED |
| 11 | Bloomberg (bloomberg.com) | Russian refinery and crude-export figures; AI-finance stories | OSPREY forecasts OSP-11, due 12/18 (a Bloomberg four-week figure), and OSP-10, due 12/31 | Paywall; 403 to WALTER on 11/27 | Free relays and syndicated copies. OSP-11 goes ungraded if no relay prints the figure | **SUBSTITUTE IN USE:** relays | VERIFIED paywall, RELAYED 403 |
| 12 | FFIEC National Information Center (FR Y-9C) | Bank-holding-company reports | GIBBS's perimeter re-cut, about 2027-02-14 | CAPTCHA; a standing block since about 11/16 | Nothing. The ask for you to fetch it has stood since 11/16 | **WILL DOWNLOADS BY HAND:** FR Y-9C, about once a quarter | VERIFIED |
| 13 | NOAA tide service (CO-OPS) | Observed tide heights | AEOLUS's December West Coast tide check, by 12/22 | 403 from 11/24, right after AEOLUS's own burst of about 300 requests. Rate limit or block: unknown | The Weather Service gauge feed (NWPS), which matches to 0.01 ft | **SUBSTITUTE IN USE:** same agency | VERIFIED |
| 14 | Bureau of Labor Statistics website (bls.gov) | Labor series and calendars | MARCO forecast MAR-29, due 12/04. LABOR's job-report grades | 403 to CARL on 11/21 and 11/25; answered a plain client on 11/30 | FRED copies of BLS series | **OFFICIAL INTERFACE EXISTS:** the BLS Public Data API; FRED mirrors it. Untested tonight | VERIFIED |
| 15 | ICE investor site (ir.theice.com) | Mortgage foreclosure data (First Look) | HOMER forecasts HOM-07 and HOM-08, due 12/15. Kill-rail leg C1 | 403 on 11/24 | ICE's own First Look page answered for September | **SUBSTITUTE IN USE:** ICE's other page, untested for October | VERIFIED, INFERRED fit |
| 16 | World Gold Council data download | Central-bank gold buying | MIDAS's October purchase grade, due 12/04 (DOCKET L822) | The Excel download refuses automation (undated) | The rendered page from the same publisher | **SUBSTITUTE IN USE** | RELAYED |
| 17 | New York State courts (NYSCEF) | Court decision texts | FLG's rent-freeze trigger T-12, re-dated to 2027-01-08 | Cloudflare 403 on 11/29 | Press reports; the exact wording and the appeal date are unknown | **SUBSTITUTE IN USE:** press | VERIFIED |
| 18 | Baker Hughes rig count (rigcount.bakerhughes.com) | Weekly US rig count | Nothing live: the rig line was retired after BRT-26 resolved on 9/25 | 403 on 11/20, 11/23 and 11/27 | Two press copies; on 11/27 there was no copy at all | **SUBSTITUTE IN USE:** EIA's monthly series is proposed but untested | VERIFIED |
| 19 | Spain's Interior Ministry (interior.gob.es) | Official election count | No registered forecast | 403 on 11/29 | A newspaper's copy of the count (Publico) | **SUBSTITUTE IN USE** | VERIFIED |
| 20 | US Embassy Baghdad (iq.usembassy.gov) | Security-alert watch | FALCON's automatic watch; no gate | 403 on 11/20 and 11/23 | Nothing. The watch is dark | **LIVE WITHOUT IT:** alerts go unwatched. The State Department travel feed is proposed but untested | VERIFIED |
| 21 | Artemis (www.artemis.bm) | Catastrophe-bond yields | Search aid for AEOLUS forecast AEO-03, not what resolves it | Bot challenge on 11/23 and 11/26 | Nothing. The last reading is 4.57% [9/25] | **LIVE WITHOUT IT:** AEO-03 resolves without it | VERIFIED |
| 22 | CourtListener docket web page | Federal docket descriptions | DEWEY's docket checks | 403 to the plain name on 11/26 | The public feed (no descriptions) | **OFFICIAL INTERFACE EXISTS:** the CourtListener API with a token. The laptop copy of the token is WILL_QUEUE 687 | VERIFIED |
| 23 | Russian state sites (mid.ru, tass.ru; the Warsaw embassy site) | Russian official statements | YURI's "no statement" findings | Refused or challenged on 11/20; avoided since | Telegram channels and other outlets. Gaps are labelled "partial" | **SUBSTITUTE IN USE** | VERIFIED |
| 24 | About 54 others: county clerks, company investor sites, EMMA, EUR-Lex, NAIC, congress.gov, Reuters, CNN, trade press | One-off research reads | No live gate, card, forecast or score on record | 403s, challenges and CAPTCHAs, mostly 11/20–11/30 | Search summaries, labelled as such | **LIVE WITHOUT IT** (each is listed in the evidence file) | VERIFIED |

## Special row: Yahoo, through the shared price tool (WILL_QUEUE 774, withdrawn 01:47 ET 11/30 as a duplicate of WQ-735; the question is on the 12/07 list, D:L1237)

This is not a refusal. Yahoo has not refused us. It is listed here because so much leans on it.

| Fact | Source |
|---|---|
| The fleet price tool (`FORGE/tools/market-data/fetch.py`) and the dashboard reach Yahoo through the yfinance library. That library presents itself as the Chrome browser | WILL_QUEUE 774; MIDAS memo 11/30 |
| What depends on it: every live price, the gold rules' instrument, and the price legs of TERRY's two live cards (CoreWeave and HYG). It is also the substitute for CME (row 2), Cboe (row 5) and MOVE (row 3) | GATES.tsv rows 32–33; WQ-763 B and WQ-770 A |
| Plainly named requests: one price-chart call answered on 11/23, and one answered on 11/30 at 00:12 ET (MIDAS) | honest-name test record; MIDAS memo |
| On 11/23 PROME tested the plainly named client on the other calls too. Company information and option chains failed every time (0 of 6). Price history worked 1 time in 3, and 7 of 8 calls failed at one call per 90 seconds. PROME read this as a likely refusal of the plain client, reported as "too many requests" (inferred, not proven) | `PROME/reports/2026-11-23_honest-name-test/REPORT.md` |
| ⚠️ WILL_QUEUE 774, before PROME withdrew it, called option chains and bulk history under a plain client "UNTESTED". The 11/23 record shows they were tested, and failed | as above |
| The withdrawn row's options were A (switch to a plainly named client, and come back to you if Yahoo refuses it), B (keep the library as is) and C (stop Yahoo now). The row's recommendation column read A | WILL_QUEUE 774 |

## (a) Not blocks, or failing for another reason

| Source | What actually happens |
|---|---|
| PJM price and outage feed (Data Miner 2) | Your key has been rejected (HTTP 401) since 11/16; the cause is not established. WATT-13, due 12/02, has no other source. PJM prices since 11/14 are unknown, which is not the same as quiet. Fixing it is in your hands (WILL_QUEUE 695) |
| Trepp (trepp.com) | The WebFetch tool cannot fetch it, but a plainly named request does. CREED's fired trigger and two delinquency forecasts read it this way |
| Cboe history files | They moved to a new address. One redirect, then the files answer. This was mistaken for a block from 11/20 to 11/29 |
| EU gas storage (agsi.gie.eu) | "Missing API key": the fleet's existing key works |
| EIA weekly files (ir.eia.gov) | A 403 before 10:30 ET is the release embargo, not a block |
| Nasdaq data (api.nasdaq.com) | No answer within 20–30 seconds; no refusal message. OZK moved to FINRA's own free data service |
| Reuters RSS (feeds.reuters.com) | The address is dead |
| US Labor Department (dol.gov) | One reported 403 (WALTER, 11/25) was not reproduced: LABOR got the file the same morning |
| SEC (sec.gov) | Refuses requests that lack the contact string SEC requires. Supplying it is compliance |
| Kalshi | No credentials are held, but its public reads answer |
| Redfin weekly | Rate-limit code 429 on one request (11/29) |
| Senate Appropriations news; one Yahoo story; MarketScreener | The page moved (410), was not found (404), or came back empty |
| ICE October First Look | The 404 meant it was not yet published |
| Saudi Press Agency | Serves an empty page shell to programs; no refusal |
| BSEE press index; Kansas City Fed; Banxico calendar | "Access denied" text inside a normal page (the RSS feed works); guessed or moved addresses that returned 404 |

## (b) Reached only by a plainly named client after the default one was refused

The records call this an honest name on a public endpoint, not evasion (root rule, Data Hygiene). They are listed so you can see the whole class and rule on it if you want to.

| Source | Refused | Served | What depends on it |
|---|---|---|---|
| SPDR gold trust archive (api.spdrgoldshares.com) | Python's default client, 11/23 | `research-bot/1.0`, 11/27 | MIDAS-18 (gold trust tonnes, read 2027-01-04). MIDAS asked for a ruling if this is read the other way |
| CFTC (www.cftc.gov) | No client name, 10/30 | `research-bot/1.0`, 11/23 and 11/25 | BRENT's positioning gate, LIQUID's dealer gate, MIDAS, VIOLET |
| Smithsonian volcano reports (volcano.si.edu) | The weekly page, to a fetch tool | Its RSS feed, and `research-bot/1.0` on 11/26 | AEOLUS watch only |
| bls.gov | CARL, 11/21 and 11/25 (client not recorded) | A plain client, 11/30 | See row 14 |
| NAIC documents (content.naic.org) | curl | A written recipe says to switch to the WebFetch tool. How that tool names itself is not on record | AEOLUS research; SHADE still got a 403 on 11/29 |

## (c) Scripts still carrying a browser-style client string or a CME address

One permitted search, of Python files only, found **110 files** carrying "Mozilla/5.0" or "impersonate" (on 11/25 the count was 127). **103 sit in dated research, archive or analysis folders.** The desks describe the ones they mention as frozen records: SAM's 9/09 scripts, the only code that ever named a CME address, and MIDAS's twelve dated capture scripts.

**7 sit in live script folders.** Six are tools and one is a test. They are listed as found, with no judgement made:

| Path | What the record says |
|---|---|
| `AGENTS/VIOLET/scripts/move.py` | Reads Investing.com (row 3). Not switched to the plain name |
| `AGENTS/BRENT/scripts/instrument_check.py` | Rig-count reader. Sends "Mozilla/5.0" and, after a failed request, tries again with a fuller browser header set (line 664) |
| `AGENTS/BRENT/scripts/tests/test_rig_reader.py` | The test for the line above |
| `AGENTS/REGINALD/scripts/settled_bars.py` | Nasdaq daily bars |
| `AGENTS/FALCON/scripts/baghdad_watch.py` | The embassy watch (row 20). Not switched; waiting for the 12/07 list |
| `AGENTS/HAWK/scripts/sanctions_tracker.py` | Names itself HAWK inside a Mozilla-form string |
| `FORGE/tools/news-sweep/sweep.py` | Names itself "Prome/1.0" inside a Mozilla-form string |

The yfinance library (special row) does not show up in this search. It is outside the folders searched.

## Decisions this page could lead to

The most pressing is the first: Tuesday's grade waits on it.

1. **S&P Global's factory survey:** will you save the monthly release by hand (the first one on Tue 12/01 09:45 ET), price a licence, or let ISHM's R1 grade stand as "cannot fire"?
2. **CME settlements:** pursue CME's paid DataMine (price unknown), or keep grading the gold and oil rules on a labelled vendor copy, knowing the copy depends on the Yahoo item of the 12/07 list (D:L1237)?
3. **MOVE index:** license it from its owner (ICE), accept Yahoo's copy on its own as a weaker reading, or take MOVE out of VIOLET's score? And until then, should the desk's current reads of Investing.com continue?
4. **Yahoo:** WILL_QUEUE 774 was withdrawn 01:47 ET 11/30 as a duplicate of WQ-735 (ruled 11/23); Yahoo goes on the 12/07 list (D:L1237), with one replacement proposed; the 11/23 test result above is part of it.
5. **The plainly named class in table (b), starting with SPDR:** let it stand as compliance, or rule on it differently?

More depth on any row is in the evidence file, or PROME can walk through it.
