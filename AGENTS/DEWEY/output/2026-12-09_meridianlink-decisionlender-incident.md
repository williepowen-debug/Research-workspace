# MeridianLink DecisionLender incident (11/23 to 12/08): what it was, who was exposed, who holds the debt
**Date:** 2026-12-09 (written 09:55 EST by `date`) | **Mode:** Thesis | **Confidence:** High on timeline, scope statements and loan holders (primary); Low on incident type and data loss (not disclosed)
**Commission:** REQ-DEWEY-20261209-001 (WALTER, Will-approved 12/08 22:29 ET). DOCKET row D:L1552. Status: **PARTIAL** (the incident type and any data loss are not public; every other scope item answered or bounded).

## Key Finding
MeridianLink's own status page shows DecisionLender (the dealer auto-loan approval system) was down from Mon 11/23 14:16 ET, paused as "a potential security incident" on 11/24, quarantined 11/25, and restored with partner links on Wed 12/02; as of 12/08 the consumer account-opening portal was still not back. The company has **not** said whether this was ransomware or whether borrower data left its systems; no state breach notice names MeridianLink in the California or Washington registers as of 12/09. Its $960M-class term loan is a **private-credit club loan, not broadly syndicated**: about $606M of it sits in 15 SEC-registered funds of Ares, Blue Owl, Goldman Sachs, Blackstone, Antares and Varagon, marked at 98 to 100 cents on 9/30/2026, before the incident.

## Evidence

### 1. Incident facts at source (scope item 1)
All rows from MeridianLink's status page, incident "ML DecisionLender is currently experiencing an Outage" [PRIMARY: status.meridianlink.com, JSON feed `api/v2/incidents.json`, read 2026-12-09T14:51Z; page time zone Pacific; times below converted to ET].

| When (ET) | MeridianLink's words (verbatim or close extract) |
|---|---|
| Thu 11/19 09:28 to 16:23 | Separate incident "DecisionLender4 - Production Issues", impact **major**: logins failing with 502 errors; "issue has been resolved". No security wording. Four days before. Relation to 11/23 UNKNOWN. |
| Mon 11/23 14:16 | "ML DecisionLender 4 is currently experiencing an Outage." Components: App, Reporting DBS, Partner Integrations. |
| Mon 11/23 16:17 | "Our technical and security teams are actively investigating" |
| Mon 11/23 21:38 | "working with external specialist" |
| **Tue 11/24 10:47** | "**investigating a potential security incident** in connection with a service disruption … initiated our incident response protocols and engaged external experts … **temporarily paused the service**. This incident is only impacting DecisionLender and there are no impacts to other services. … You will be receiving information on how to **rotate your integration partner credentials**" |
| Tue 11/24 18:01 | "required actions, including the immediate rotation of specific integration partner credentials" (email to impacted customers) |
| Wed 11/25 12:27 | "We have **quarantined the DecisionLender environment** … engaged third-party incident response experts" |
| Wed 11/25 16:19 | "remediate **the security incident** impacting DecisionLender" (the word "potential" dropped) |
| Fri 11/27 to Sun 11/29 | no material change; "restoration and validation efforts remain ongoing" |
| Mon 11/30 11:15 | expects restoration "within the next 24 hours for customers whose services have not yet been restored" |
| Tue 12/01 11:35 | ready "to engage with any customer who is ready to proceed with restoration" |
| **Wed 12/02 11:20** | "DecisionLender services and partner integrations have been restored"; Consumer Portal still down |
| Fri 12/04 12:59 | "all integrations are active" |
| Mon 12/07 11:03 | Consumer Portal lending restored; "**Portal Account Opening – In Progress**" |
| Tue 12/08 11:00 | unchanged; incident still in "monitoring", not resolved |

**Also on the same status page, a second product touched (scope item 3):** "ML App Portal – Check Status Page", Fri 11/27 12:28 to Sat 11/28 19:48 ET: "As a **precautionary measure**, MeridianLink has temporarily disabled the Check Loan Status functionality within the MeridianLink Consumer Application Portal … working to implement **additional security measures**" [PRIMARY: same feed]. This is outside DecisionLender. It does not contradict the "isolated to DecisionLender" statement (it is a precaution, not an impact), but it shows a security response reaching a second consumer-facing surface.

**Law enforcement:** "A MeridianLink spokesperson said the company notified law enforcement" [NEWS: CU Daily, 2026-12-04, citing the company and American Banker, https://thecudaily.com/after-9-day-outage-meridianlink-says-it-has-restored-decisionlender-platform/]. Forensic firm: not named anywhere read ("external experts", "third-party incident response experts").

**Incident type: NOT DISCLOSED.** No statement read says ransomware, encryption, extortion or data theft. "The company had yet to disclose whether any data was stolen" [NEWS: CU Daily 12/04 citing American Banker]. American Banker's own story (Carter Pape, 2026-12-02 22:13Z, updated 12/03 13:05Z) is paywalled; only its AI summary line was readable [NEWS: https://www.americanbanker.com/news/meridianlink-says-loan-system-is-back-after-9-day-outage].

**Threat-actor claim: none found for 2026.** Every ransomware-gang hit for "MeridianLink" is the **November 2023 ALPHV/BlackCat** episode (the gang filed an SEC complaint; MeridianLink then said it found no unauthorized access to production platforms) [NEWS: The Record; TechTarget; BleepingComputer, all 2023]. ⚠️ Date trap: do not attach the 2023 ALPHV claim to the 2026 incident. Leak sites themselves were not searched (out of the public-source perimeter).

### 2. Data: breach-notification filings (scope item 2)
| Register | Result | Basis |
|---|---|---|
| California AG | **0 notices** naming MeridianLink, Meridian Link or DecisionLender since 2026-10-01 | [PRIMARY] `scripts/breach_notices.py` 2026-12-09T14:52Z; control run on Marquis and 700Credit returned 7 notices, newest CA 2026-11-27, so the list is live and the tool works |
| Washington AG | **0 notices** (same terms) | [PRIMARY] same run (data.wa.gov) |
| Maine AG | **STOPPED**: CloudFront "Request blocked" page | 2026-12-09T14:52Z |
| Vermont, Texas | not read (Vermont URL tried was a 404; Texas register is a dynamic portal, not tried) | GAP |

Absence of a notice is weak evidence at 16 days: notices typically follow a forensic review by weeks to months (700Credit's breach of 10/28–10/30/2026 reached California on 11/27). A notice could also be filed by the lenders as data owners rather than by MeridianLink (Marquis filed "on behalf of business customer data owners").

### 3. Exposure (scope item 3)
| Item | Finding | Source |
|---|---|---|
| Products affected | DecisionLender 4 (app, reporting database, partner integrations, consumer portal incl. account opening). MeridianLink says "no impacts to other services". Separate precaution on the Consumer Application Portal's Check Loan Status (11/27–11/28). | [PRIMARY] status page |
| MeridianLink One, Mortgage Cadence, LoansPQ, consumer and mortgage LOS | No incident entries naming a security cause 11/15–12/09. Routine entries only (LoansPQ table error 12/03; PriceMyLoan FHLMC errors 12/02; TazWorks slowness 11/25–11/30) | [PRIMARY] status page |
| Number of client institutions affected | **Not stated** by MeridianLink or any source read | — |
| Named institutions disclosing impact | **None found.** A secondary relay (American Banker via a translated aggregator) says MeridianLink names Axos Bank and Bristol County Savings Bank plus two credit unions as DecisionLender customers, and that none answered questions. Customer status is not impact; credit unions are not named here (CYPHER guardrail: no primary names them). | [UNVERIFIED] relay; MeridianLink's product page (read 14:55Z) names no customers |
| Credential exposure | Customers told to rotate "integration partner credentials" (the keys DecisionLender uses to talk to dealer portals and other third parties). This is the one concrete sign that secrets inside the environment were considered at risk. | [PRIMARY] status page 11/24, 11/25 |

⚠️ A search summary claimed Principal Bank's indirect auto system was among those hit. **Not supported:** American Banker's 12/08 Principal Bank story is about Principal's own website, portals and call centers for retirement-rollover customers, with no MeridianLink mention in the readable text [NEWS: https://www.americanbanker.com/news/principal-bank-still-offline-days-after-suspicious-activity]. Do not link the two.

### 4. Market effect (scope item 4)
No source read quantifies dealer indirect-auto volumes or funding delays. The only text describing dealer effects ("dealerships reported a noticeable dip … most said they were able to catch up") is from Finexus, an aggregator page whose same paragraph says "all affected data has been verified as intact and normal service levels have resumed for all customers", which MeridianLink's own status page contradicts (portal and account opening not restored on 12/02) [UNVERIFIED: api.finexus.net, read 14:54Z; treat as machine-written and unreliable]. The outage window covered Thanksgiving week (11/23–12/02), a lower-volume car-sales week, which cuts both ways for the size of the gap.

### 5. Owner and debt (scope item 5)
- **Owner:** funds managed by Centerbridge Capital Partners IV and affiliates; merger closed 2025-10-24, "equity contributions … as well as third-party debt financing"; the old Bank of America credit agreement was paid off [PRIMARY: MeridianLink 8-K 2025-10-24, accession 0001140361-25-039178]. Deregistered by Form 15-12G on 2025-11-03 [PRIMARY: EDGAR submissions, CIK 1834494]. A Silversmith minority stake is reported [NEWS, not verified at a filing].
- **Debt package (reported):** $960M term loan, $250M delayed-draw term loan, $150M revolver, seven years, SOFR + 4.75%, led by Goldman Sachs Asset Management with Blackstone, Ares, Blue Owl and Antares [INSTITUTIONAL: Bloomberg 2025-08-14 via SFNet and PE Insights; unnamed sources]. The merger proxy names no lenders ("certain lenders (the Financing Sources)") [PRIMARY: DEFM14A 2025-09-22].
- **Not broadly syndicated:** it is a private-credit club loan, so there is **no daily public loan price**. The public signal is the quarterly fair-value mark in the lenders' SEC filings.

**Holders and marks at 9/30/2026** (first-lien term loan, maturity 10/25/2032, SOFR + 4.25%, cut from 4.50% at 12/31/2025) [PRIMARY: each fund's 10-Q for the quarter ended 2026-09-30, schedule of investments; EDGAR full-text search "ML Holdco", 15 filers]:

| Lender family | Vehicles (ticker where listed) | Term loan par, $M | Mark 9/30/2026 (12/31/2025) |
|---|---|---|---|
| Ares | ARCC; Ares Strategic Income Fund | 186.2 | 98.0 (99.4–99.5) |
| Blue Owl | OTF; Blue Owl Technology Income; Blue Owl Credit Income; Blue Owl Capital Corp II | 184.3 | 99.0 (99.5) |
| Goldman Sachs | GSBD; GS Private Credit Corp; Phillip Street BDC; West Bay BDC | 124.7 | 98.5 (99.5) |
| Blackstone | BCRED; BXSL | 69.0 | 100.0 (99.4–99.5) |
| Antares | Antares Private Credit Fund; Antares Strategic Credit Fund | 33.8 | 100.0 (99.8) |
| Varagon | Varagon Capital Corp | 7.9 | 98.0 (99.5) |
| **Total, 15 SEC filers** | | **606.0** | **98.75 weighted** |

Delayed-draw: mostly unfunded at 9/30/2026 (funded pieces under $1M per vehicle). Size against holders: the largest single line is OTF $106.1M; BCRED's $67.9M is 0.17% of its net assets. **None of these marks reflects the incident** (they are as of 9/30). The first marks after it are the 12/31/2026 schedules in 10-Ks, due about late February to March 2027. The remaining roughly $350M of the reported $960M is held outside SEC-registered funds (private funds or balance sheets) and is not visible.

### 6. Falsifier (scope item 6)
This was a **contained availability event with no data loss** if: (a) MeridianLink's closing statement or a customer letter says the forensic review found no access to or exfiltration of borrower or dealer data; (b) no state AG notice naming MeridianLink, DecisionLender or a DecisionLender client "on behalf of" MeridianLink appears within about 90 days (by early March 2027); (c) no extortion-group claim appears; and (d) the 12/31/2026 marks on ML Holdco stay at 98 or above. It would be shown **not** contained by any breach notice, a ransomware claim, a forensic finding of exfiltration, or a mark cut.

## Counter-Evidence
- **Against "data was taken":** MeridianLink repeatedly says the incident was isolated to one product; it paused the service itself ("as a proactive measure"); restoration was staged and customer-by-customer, which also fits a cautious rebuild after a credential compromise without theft; no breach notice in CA or WA; no gang claim found.
- **Against "contained availability event":** nine days down plus two more weeks for the consumer portal is long for a pure availability fault; the company "quarantined" the environment and ordered rotation of integration credentials (secrets were treated as compromised); a second consumer-facing portal function was disabled for "additional security measures"; the company has declined to say whether data was accessed. The 11/19 major outage four days earlier is unexplained.
- **Against reading the loan as stressed:** the marks are pre-incident and were drifting only from 99.5 to 98–99 alongside a spread cut, which is a borrower-friendly repricing, not distress.

## Source Quality Assessment
High for the timeline and scope statements (the company's own status page, timestamped) and for holders and marks (15 SEC 10-Qs). Low for incident type and data (nothing disclosed). Trade press beyond headlines was unreachable: American Banker and National Mortgage News paywalled; CU Today, Auto Finance News and isdown.app returned block or bot-challenge pages (stopped). The lender list from Bloomberg is now confirmed and extended (Varagon added) by filings.

## References (accessed 2026-12-09, 14:50–14:56Z)
- MeridianLink status page feed: https://status.meridianlink.com/api/v2/incidents.json ; history https://status.meridianlink.com/history
- American Banker, "MeridianLink says loan system is back after 9-day outage", 2026-12-02: https://www.americanbanker.com/news/meridianlink-says-loan-system-is-back-after-9-day-outage (paywalled; summary line read)
- CU Daily, 2026-12-04: https://thecudaily.com/after-9-day-outage-meridianlink-says-it-has-restored-decisionlender-platform/
- WiseVoter, 2026-12-04: https://wisevoter.com/world/us/2026/12/04/meridianlink-restores-decisionlender-after-outage [UNVERIFIED aggregator; consistent with the status page]
- Finexus aggregator: https://api.finexus.net/api/news/events/7a5100de-1771-46b4-b5a0-707dd12c095a/html [UNVERIFIED; contradicted]
- American Banker, Principal Bank, 2026-12-08: https://www.americanbanker.com/news/principal-bank-still-offline-days-after-suspicious-activity
- SEC: MeridianLink 8-K 2025-10-24 (0001140361-25-039178); DEFM14A 2025-09-22 (0001140361-25-035721); submissions CIK 1834494
- SEC 10-Qs for 2026-09-30 naming "ML Holdco": ARCC 0001628280-26-067383; ASIF 0001628280-26-071717; OTF 0001747777-26-000036; OTIC 0001869453-26-000066; OCIC 0001812554-26-000060; OBDC II 0001655887-26-000025; GSBD 0001193125-26-450076; GS PCC 0001193125-26-450086; Phillip Street 0001193125-26-455679; West Bay 0001193125-26-455689; BCRED 0001803498-26-000063; BXSL 0001736035-26-000020; Antares PCF 0001193125-26-458365; Antares SCF 0001193125-26-458458; Varagon 0001193125-26-460047
- Debt package reports: SFNet 2025-08-18; PE Insights (Bloomberg 2025-08-14)
- 2023 ALPHV episode: https://therecord.media/meridianlink-confirms-cyberattack-after-sec-threat

**Reproduction recipe:** status feed: GET the JSON above, filter incidents created ≥ 2026-11-15. Breach registers: `python3 AGENTS/DEWEY/scripts/breach_notices.py --name MeridianLink --name "Meridian Link" --name DecisionLender --since 2026-10-01 --out <file>`. Holders: EDGAR full-text search `"ML Holdco"`, form 10-Q, 2026-10-15 to 2026-12-09 (15 hits), through `scripts/sec_contact.py`; parse schedule rows containing "ML Holdco" (exclude "FFML Holdco", an unrelated New Zealand borrower in BCRED).

## Process Report
**Searches run:** 8 web searches; 1 EDGAR full-text pair; 18 SEC documents; 12 web page fetches.
**Data gaps:** incident type; data accessed; number of client institutions; named institutions with impact; dealer volume effect; Maine, Vermont and Texas registers; the ~$350M of the term loan outside SEC filers.
**Source frustrations (stops, do not retry):** cutoday.info (CloudFront block page), autofinancenews.net (bot challenge), isdown.app (Cloudflare challenge), maine.gov AG breach list (CloudFront block page). dysruptionhub.com returned 502 (server error, not a refusal). techora.ru 503.
**Confidence in findings:** High on what MeridianLink said and who holds the loan; the decision question itself (ransomware or theft) stays open.
**If I had more time/tools:** re-read the status page and CA/WA registers on a schedule; the 12/31/2026 marks in the lenders' 10-Ks.
**Suggestions:** the status-page JSON feed is a clean primary for any vendor on Atlassian Statuspage; worth noting in `scripts/BACKLOG.md` as a pattern rather than a new script.
