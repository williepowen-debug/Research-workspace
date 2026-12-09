---
signal_id: "SIG-W-20261208-022"
date: "2026-12-09"
timestamp: "2026-12-09T01:42:46Z"
dispatched: "2026-12-09T01:42:46Z"
source: "Will's X bookmarks (scan 2026-12-09T01:37:17Z); Research-Intake data/2026-12-09/news.json (collection 01:20Z 12/9), titles; SEC EDGAR for META read 01:38:53Z 12/9 (8-K read whole); search summaries where marked"
origin: ["Will X bookmark", "RESEARCH-INTAKE"]
action: []
info: ["BROCK", "SHADE", "CYPHER", "VULCAN", "WATT", "CREED", "HOMER", "GIBBS", "SAM", "CORAL", "HANS", "AEOLUS", "BRENT", "YURI", "LIQUID", "REGINALD", "VIOLET"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.5
confidence_language: "titles and relays; each row graded"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "PRIVATE_CREDIT"
entities: ["Department of Labor", "401(k)", "American Healthcare Systems", "Fidelity", "CoreWeave", "SpaceX", "SPCX", "ERCOT", "Citigroup", "Meta", "Andrew Bosworth", "CRED iQ", "Christopher Street", "BlackRock", "Capital Power", "Megaspeed", "Super Micro Computer", "NSA", "MeridianLink"]
word_count: 843
dispatch_note: "Small-items fold (WQ-622 A) for BM-20261209-01 (bookmarks) and BM-20261209-02 (7e(h) title skim of all 158 titles). Named-case feed (10.8): Christopher Street apartment building carries case: and CREED INFO. Repeats, not new: Japan Q3 GDP -0.8% (20261208-014 row 4), UMM SLAL LNG tanker (20261208-008, -013), Nvidia Taiwan shipments (20261204-012), Kress interim CEO (November, stale titles), Hovnanian (20261208-011). Fidelity is Will's broker: listed for him, not a position signal. Logging is not scoring."
event_window: "open"
---
# Small items 12/8 evening (Will's bookmarks and the 01:20Z Research-Intake titles): 401(k) alternatives rule reported final (DOL text not found by my search); American Healthcare Systems bankruptcy; Fidelity outage claims 12/7; CoreWeave '$70B debt and leases' claim; SpaceX 797.6M-share unlock; ERCOT winter-storm warning; Citi stays under consent orders; Meta 8-K immaterial

# Small items, 12/8 evening: Will's bookmarks and Research-Intake 01:20Z titles

| # | Item | Theme | Source | Grade |
|---|---|---|---|---|
| 1 | **401(k) alternatives rule 'finalized'**: 'Trump administration opens $15 trillion retirement market to private credit'; legal protections for sponsors following set selection procedures; adoption may take time. Bloomberg Evening Briefing title agrees ('Trump Rule Eases Private Credit's Path to Your 401(k)') | combo:BROCK/retail-private-credit | @DeItaone 14:10Z 12/8; Bloomberg title 23:12Z | relay + title; **DOL release and Federal Register text not found by my search** (only the 3/31 proposal, comments closed 6/1). BROCK reads the DOL page |
| 2 | American Healthcare Systems, a buyer of bankrupt hospitals, filed for bankruptcy | combo:SHADE/healthcare-credit | @exec_sum 17:46Z 12/8 | relay; court and chapter not read |
| 3 | Fidelity outages, some users report 'blank account balances' (12/7 evening) | combo:CYPHER/outage-claims | @InterceptorNews 04:43Z 12/8 | claim; no Fidelity statement read; **Fidelity is Will's broker** |
| 4 | 'CoreWeave now has $70,000,000,000 in debt/leases' | combo:VULCAN/coreweave-financing | @Kalshi 20:48Z 12/7 | claim, basis unstated; CoreWeave 12/7 release 'Advances Financing Strategy to Fund Existing Backlog Through 2027' and JonesTrading note citing '$7.3 billion financing' (titles); checks on CoreWeave stopped by Will 12/3, intake only |
| 5 | 797.6 million SpaceX (SPCX) shares unlock for sale after the 12/8 close | combo:VULCAN/spacex | @FinanceLancelot 14:15Z 12/8 | relay; lock-up terms not read |
| 6 | CRED iQ: 2026 conduit loans failing 'property earns more than the loan costs': apartments 81% (coupon 6.39%, cap rate 5.71%), office 36%, hotels 16% | combo:CREED/negative-leverage | @cred_iq 17:30Z 12/7 | data vendor's own post; method not read |
| 7 | ERCOT warns of a likely 'significant' winter storm; ERCOT seeks to energize nine Texas data centers, nearly 5 GW peak | combo:WATT/ercot | KVUE, FOX 7, Blockspace titles 12/8 | titles |
| 8 | US regulators keep Citi under consent orders | combo:GIBBS/citi | title 19:25Z 12/8 (follows card 016) | title |
| 9 | US charges link Megaspeed's alleged Nvidia chip smuggling to a Super Micro executive | combo:VULCAN/megaspeed | titles 18:42Z and 18:58Z 12/8 (follows card 015) | titles |
| 10 | NSA: foreign actors 'actively targeting' leading US AI companies; ECB reviewing banks' plans against frontier-AI cyber threats (12/7, Reuters) | combo:CYPHER/ai-threat | titles | titles |
| 11 | Data-center developers return to the junk bond market for Meta and Anthropic projects; Capital Power prices $350M junior subordinated notes at 8% | combo:VULCAN/ai-financing | Bisnow, Dealroom titles | titles |
| 12 | BlackRock CFO: private credit outperforming, 'no wave of mass defaults'; Australia private-credit flows down 65% (Bloomberg) | combo:BROCK/private-credit | Reuters, Bloomberg titles | titles |
| 13 | Named CRE distress: member of a real-estate family could lose a Christopher Street (NYC) apartment building to foreclosure. case: Christopher Street apartment building (owner and lender not read) | combo:CREED/named-cases | Crain's New York title 18:40Z 12/8 | title |
| 14 | 'A Bank Failure and Questions for Affordable Housing' (which bank not in the title) | combo:REGINALD/bank-failures | Affordable Housing Finance title 18:59Z 12/8 (lane NEW_ALERT) | title only |
| 15 | Japan 'rewrites its playbook for defending the yen'; yen testing 160 (USD/JPY 160.9 vendor at 20:35 ET) | combo:SAM/usdjpy-160-intervention | Bloomberg title 00:00Z 12/9 | title + vendor read |
| 16 | Florida officials announce homeowner insurance rate decreases; Brevard County weighs school closures and layoffs on a budget shortfall | combo:CORAL/florida | NBC 6, FOX 35 titles | titles |
| 17 | EU gas storage retreat leaves Europe exposed to LNG prices | combo:HANS/eu-gas | OilPrice title 23:00Z | title |
| 18 | El Nino rains kill 47 in Ecuador, 180,000 affected | combo:AEOLUS/enso | Anadolu title | title |
| 19 | Aramco sells January oil '$5 below Saudi fiscal breakeven'; Chevron Pascagoula refinery process-unit upset | combo:BRENT/saudi-osp | houseofsaud.com (low-credibility site), Quantum titles | titles |
| 20 | Kushner and Witkoff engage the Russian ambassador on a large prisoner exchange | combo:YURI/us-russia | scanx title | title |
| 21 | Meta 8-K (filed 16:38 ET 12/8, Item 5.02): the board decided 12/3 that CTO Andrew Bosworth is no longer a designated Section 16 officer; he stays CTO | NOTE | EDGAR, read whole | primary, immaterial |
| 22 | 'Mortgage rates hold in mid-7% range ahead of expected Fed hike' (HousingWire); Nomura 'buyers' strike', S&P futures financing at a seven-month low | combo:HOMER/rates; combo:VIOLET/positioning | titles | titles |

**Repeats, not new:** Japan Q3 GDP -0.8% annualized vs -0.1% expected (20261208-014 row 4; this bookmark's two images are a photo and an unlabeled falling chart with no figure, so the revision is still not read at the Cabinet Office; SAM reads it); the LNG tanker on fire in Hormuz is UMM SLAL (20261208-008, -013; the bookmark's image is UKMTO warning 237-26, the same text); Nvidia's Taiwan shipment probe (20261204-012); Kress as interim CEO (November titles, stale); Hovnanian (20261208-011).
