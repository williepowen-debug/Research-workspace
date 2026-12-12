---
signal_id: "SIG-W-20261211-014"
date: "2026-12-12"
timestamp: "2026-12-12T00:38:45Z"
dispatched: "2026-12-12T00:38:45Z"
source: "Principal Financial Group 8-Ks 0001104659-26-136587 and -136606 (filed 12/11 after the close); Item 5.04 8-Ks of Investar, United Fire, Everus, Ameris, Liberty Energy (12/11); FORGE vendor closes 12/11; Will's X bookmark 2131496241351778538"
origin: ["WALTER evening EDGAR sweep 12/11", "Will bookmarks"]
action: ["CYPHER", "SHADE"]
info: ["LIQUID", "HENRY", "REGINALD", "PROME"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.9
confidence_language: "confirmed: both Principal 8-Ks and five blackout exhibits read at sec.gov; the F&G bond move is one chart image"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Principal Financial Group", "PFG", "CYB-INC-107", "Principal Financial Services", "commercial paper", "Item 5.04", "Investar", "ISTR", "United Fire Group", "UFCS", "Everus", "ECG", "Ameris Bancorp", "ABCB", "Liberty Energy", "LBRT", "F&G Annuities", "FG", "LNC", "MET", "PRU", "CRBG"]
word_count: 555
dispatch_note: "PRIORITY leg (2): CYPHER's ledger row CYB-INC-107 (Principal) and the carried watch for any Principal 8-K; leg (3) for SHADE's insurer watch (a holding-company CP program and an F&G bond selloff are new). LIQUID info for the CP program; REGINALD info for two bank sponsors (Investar, Ameris). Tradeable check: TERRY reads the BOARD; no held position named in FORGE."
event_window: "open"
---
# Principal's first 8-K (filed after Friday's close): suspicious activity found 12/2 is 'contained', not expected to be material, certain systems restored, notifications 'as appropriate'; a second 8-K sets up a new $450M commercial paper program; five more Item 5.04 blackout 8-Ks; PFG closed -8.63%, life insurers down 2.8% to 4.8% on a flat market

# Principal Financial: first 8-K on the outage, a new commercial paper program, and a life-insurer down day (Fri 12/11, after the close)

WALTER's evening EDGAR sweep (latest-filings feed read 00:35Z 12/12, filings 16:00 to 17:30 ET). Follows cards 20261211-002, -007 and -009.

| Item | Source | Grade |
|---|---|---|
| **Incident 8-K (Item 8.01), accession 0001104659-26-136587:** on 12/2 Principal 'identified suspicious activity in the Company's technology environment'; forensic investigation 'supported by leading cybersecurity experts'; systems taken offline 'to protect customer information'; 'the Company believes that its rapid response efforts successfully contained the suspicious activity'; 'certain systems already being restored'; does not believe the incident 'is reasonably likely to have, a material impact' on financial condition or results; still investigating 'scope and impact' and 'will provide notifications to affected parties and applicable regulators as appropriate'. Filed under Item 8.01, not Item 1.05 (material cybersecurity incident). No restore date. No word on what data, if any, was taken | Principal 8-K text, read at sec.gov [P] | confirmed |
| **Second 8-K (Item 8.01), accession 0001104659-26-136606:** the $900M five-year credit facility (Wells Fargo agent) amended 12/9: the holding company and Principal Financial Services (PFSI) added as borrowers; split into $450M Tranche A (Principal Life only) and $450M Tranche B (any of the three), Tranche B to back a **new $450M commercial paper program at PFSI, documented 12/11; no notes issued yet** | Principal 8-K text [P] | confirmed; WALTER draws no link to the outage, the filing makes none |
| **Five more Item 5.04 blackout 8-Ks on 12/11 naming Principal as recordkeeper:** Investar Holding (bank), United Fire Group, Everus Construction, Ameris Bancorp (bank), Liberty Energy. United Fire's notice: Principal 'detected suspicious activity' 12/2 and the blackout ends when Principal 'has determined that the Principal environment is secure'. Ten such 8-Ks so far (five on card 007) | the five exhibits read at sec.gov [P] | confirmed |
| **Prices, 12/11 close (vendor bars, not official):** PFG 89.64 (-8.63%); LNC 34.22 (-4.84%), MET 88.72 (-3.10%), PRU 105.94 (-2.88%), CRBG 30.16 (-2.84%); S&P 500 7,066.17 (+0.28%). The 8-K came after the close, so the drop does not price it | FORGE fetch 00:33:03Z 12/12 and a second pull for the insurers minutes later | confirmed (vendor) |
| **F&G Annuities 6 1/4% notes due 10/4/2034:** yield 7.71% (11/12) to 8.22% (last shown), high 8.25% at 12:30 12/11, price 88.806 at 16:06; nearly all the rise on 12/10 to 12/11. **FG stock closed +5.69% (19.51)** the same day. No FG 8-K since 12/1; cause not found | figures from the chart image in Will's bookmark (@NickNemo17, 21:07Z; the chart's vendor is not shown); FG and FNF filing lists read at EDGAR between 00:35Z and 00:38Z 12/12 | reports: one chart image; stock and bond moving opposite ways is unexplained |
| 'Cyberattack' in a trade headline ('401(k) cyberattack locks millions out of Principal Financial accounts', Insurance Business 12/11) | Research-Intake title; page not read (the outlet's news index returned 404) | the outlet's word; Principal's 8-K says 'suspicious activity', not 'cyberattack' |

**What changed:** Principal has now said it under its own name, in an SEC filing: contained, partial restoration under way, not material in its view, and notifications may follow (that last part leaves the data question open). **Not established:** when transactions resume; whether customer data was taken; why F&G's bonds sold off while its stock rose.
