# CYPHER record, Thursday 2026-12-10: US wire disruptions, state unemployment systems, due rows, inbox drain

**Session:** PROME prome-82 C8 wake (WQ-369), launched about 16:58 ET; boot.py 16:58 ET (REVIEW). Runtime Claude Code, Opus 5.5; WebSearch and curl, SEC through `scripts/sec_contact.py`; no sub-agents. $0.
**Basis labels:** `[P]` read at a primary by CYPHER this session · `[R]` relayed (secondary, search summary or an unread primary) · `[I]` CYPHER's inference. Times are as printed by each source.

---

## 1. Card SIG-W-20261210-014: US wire disruptions since Tue 12/08 (CYB-INC-119)

### 1.1 What is confirmed, and where

| # | Fact | Source | Basis |
|---|---|---|---|
| 1 | Mercury incident "Payment processing disrupted for customers with accounts at Choice Financial Group", opened 2026-12-08 17:20Z ("delays for domestic and international wires on Choice accounts"); 12/08 19:37Z "We've identified the cause" (cause not stated); affected: domestic and international wires, Treasury transfers, checks, internal transfers between Choice accounts | status.mercury.com `/api/v2/incidents.json`, read 2026-12-10 about 17:00 ET | [P] |
| 2 | Latest Mercury update 2026-12-10 18:58Z, status "identified" (not resolved): ACH unaffected; internal transfers resumed 12/09; outgoing international wires "fix in place"; incoming wires backlog (12/08 wires still being processed); outgoing domestic wires processed manually, first in first out, "We don't yet have a confirmed time for full restoration"; checks sent, deposits and cancellations "remain impacted", check payments requested since Tuesday not yet mailed; wire drawdowns scheduled 12/08 to 12/10 cancelled. Next update promised by 20:00 ET 12/10 | same | [P] |
| 3 | Coinbase Exchange incident "USD wire delays", opened 2026-12-08 16:26 PST: "Some Fedwire deposits and withdrawals are delayed. Your funds are safe. Instant transfers through Customers Bank's CUBIX network are not affected." Identified, fixed and resolved within one minute at 2026-12-10 09:42 to 09:43 PST (about 41 hours open) | status.exchange.coinbase.com `/api/v2/incidents.json` | [P] |
| 4 | Bullish: "Degraded Performance - Delayed processing of Deposit and Withdrawal transactions of USD Wire transactions", opened 2026-12-09 15:56Z, still "investigating" at read; "Transactions over CUBIX Instant are unaffected" | status.bullish.com `/api/v2/incidents.json` | [P] (FinWire called Bullish unconfirmed; its own status page confirms it) |
| 5 | Kraken: "US Dollar (USD) - Domestic Funding Delays via Customers Bank", 2026-12-09 18:03Z, "identified", unresolved at read: "an issue with the US Dollar (USD) - Domestic funding gateway via Customers Bank ... with this provider only" | status.kraken.com `/api/v2/incidents.json` | [P] (new: WALTER's card did not have Kraken or Customers Bank by name) |
| 6 | **Fedwire itself: Normal Operations.** All 16 Federal Reserve services and access channels show "Normal Operations"; Fedwire Funds message, last updated 2026-12-09 21:00 ET: "The Fedwire Funds Service opened at 9 p.m. ET for business date 12/10/2026 and is operating normally." General notifications: "There are no notifications at this time." | app.frbservices.org/app/status/serviceStatus.do and message.do?sId=1, read 17:00 ET 12/10 | [P] |
| 7 | No notice on either bank's homepage (bankwithchoice.com, customersbank.com; text search for wire, delay, disruption, outage, alert, notice, incident) | read about 17:02 ET | [P] absence, SEARCH-NOT-FOUND at the homepage only |
| 8 | Customers Bancorp 8-K filed 2026-12-09: Item 8.01 is a $50M share repurchase program to 6/8/2027; no incident wording | EDGAR, accession 0001488813-26-000110 | [P] |
| 9 | Finzly newsroom: no incident or outage statement (latest item: a Money20/20 award) | finzly.com/newsroom, read about 17:02 ET | [P] absence |

### 1.2 What is only relayed

| # | Claim | Who says it | Basis |
|---|---|---|---|
| R1 | Disruption attributed to Finzly (bank payments middleware; CHK-33, CYB-INC-037) | Jason Mikula (Fintech Business Weekly), relayed by The Defiant 12/10 17:21Z, ChainCatcher, FinWire; his post not read | [R] single analyst |
| R2 | "Ransomware attack on Finzly"; Kraken and Blockchain.com also hit; Finzly "changed the compromised keys", customer operations not interrupted; **payment network operators may have suspended Finzly's access after a rise in fraudulent transactions; a Fed spokesperson would respond later on whether it paused access** | Crypto Times (page dated 12/11), via search summary only: **the site returned a Cloudflare block page to the plain client at 17:01 ET, a stop for good, not retried** | [R] unread |
| R3 | Customers Bancorp "faces payment disruptions and potential fraud exposure as a Finzly outage delays or derails wire and ACH transactions" | stocknow.ai headline citing Mikula | [R] |
| R4 | Finzly "has not issued a public statement acknowledging its role" | FinWire 12/10 (read) | [R] secondary, consistent with 1.1 row 9 |

### 1.3 CYPHER's reading

- **Two banks, not one:** Choice Financial Group (private, North Dakota; Mercury's sponsor bank) [P] and Customers Bank (CUBI) [P for Kraken; I for Coinbase and Bullish, whose wire legs are inferred to run through Customers because both carve out only Customers' CUBIX rail]. Duration: Choice 12/08 to now (3 business days, open); Customers 12/08 or 12/09 to now at Kraken and Bullish (open), resolved at Coinbase 12/10 09:43 PST.
- **Not Fedwire.** The Fed's own status page shows normal operations for the 12/10 business date [P]; the failure is on the participants' side or in a layer between them and the Fed. This is the shape the October Finzly leak pointed to (a shared connection to the Fed for several banks, CHK-33), but **the shared supplier is not confirmed at any primary.**
- **Cyber or not: UNKNOWN.** No victim, vendor, Fed or regulator statement gives a cause. The fraud-and-suspension account (R2), if true, would make it a cyber or fraud event with a control response (a connection cut), not a plain outage. Prior: Finzly confirmed an October intrusion with firewall keys and a map of the Fed link published (CYB-INC-037), and said keys were rotated.
- **Class:** INFRA-OUTAGE with cause UNKNOWN (re-class on a cause statement).

### 1.4 Which of CYPHER's rows it meets, by their letter

| Row | Letter | Reading 12/10 | Result |
|---|---|---|---|
| WAVE-2026-10 row 8 | "Loss-of-service outages outside Japan at banks or payment systems" (wave = PHP2Shell) | Operator-confirmed disruption at two US banks' wire processing, but no PHP2Shell tie stated; same treatment as Ghana (100) and Standard Chartered (108) | **NOT-FIRED** (re-read 12/10) |
| WAVE-2026-10 row 3 | Named US bank / CU / core-vendor victim, in the wave | No compromise is confirmed at Choice or Customers; no PHP tie | NOT-FIRED |
| Cluster watch (CATALYSTS row 2026-12-10, Will 10/29), outage limb | "one [incident or outage at a bank-core, CU-vendor or payment-messaging supplier] that disrupts processing at 2 or more institutions for 1 business day or more" -> P1 REGINALD, LIQUID, PROME, "not an escalation-row fire" | 2 institutions [P], 2 to 3 business days [P]; the supplier leg is relayed (R1) | **MET on the institution and duration legs; supplier leg RELAYED.** CYPHER escalates under the row (P1 REGINALD, LIQUID, PROME, plus GIBBS as the row's who_cares), and says plainly that the common cause is not confirmed |
| Send table, "a market-infrastructure or payment outage (exchange, CCP, Fedwire, SWIFT, Treasury clearing)" | LIQUID, BOND, PROME P1 | Fedwire normal; bank-side wire processing out | LIQUID and PROME P1 (covered above); BOND not sent: no Treasury-clearing or Fedwire Securities effect seen |
| WALTER ROUTING_TABLE CYBER v0.49, "multi-institution payment outage of 1+ business day" | WALTER's routing precedence, not a CYPHER row | Met on the same facts | (WALTER's row) |
| REGINALD's 10/30 boundary amendment (KB-CYP-084): "a multi-institution outage of 1 business day or more stays P2" | Packet floor | The cluster row's own P1 governs | P1 |

### 1.5 The money: institutions, instruments, mechanisms (FLOW.tsv)

| Reach | Instrument | Mechanism (FLOW.tsv) | Reading |
|---|---|---|---|
| Customers Bank's fintech and crypto deposit franchise (Coinbase, Kraken, Bullish fund through it) | CUBI equity ($71.34, -1.26% on 12/10 close, vendor read 17:03 ET) | FL-CYP-02 (bank incident -> deposits withdrawn fast): **no instance**; nothing says deposits moved. FL-CYP-04 (payments stop for hours to days): the To cell is reached (wires stopped for days at two banks) but the From cell (destructive malware or a faulty update) is not established | Operating and reputational; customers kept a working rail (CUBIX, ACH) |
| Choice Financial Group (private) and its fintech programs (Mercury) | none listed | same | Checks and wires for a startup-banking platform's customers stuck 3 days; drawdowns cancelled |
| Crypto venues' dollar on- and off-ramps (Coinbase COIN $100.59, -6.33% on 12/10, vendor 17:03 ET; Bullish; Kraken private) | COIN, BLSH | WQ-589 narrow question (a)-(d): (a) withdrawal limits or halts at other venues: USD wire delays at three venues, not a halt; (b) stablecoin redemption: not observed; (c) named US counterparty: Customers Bank [P via Kraken]; (d) US-listed transmission: COIN's -6.33% is not attributed (crypto prices also fell; no event-day test) | Reaches (c) only |
| Fed's payment system | Fedwire Funds | FL-CYP-05 (central-bank payment system unavailable): **NOT-OBSERVED stays**; Fed status normal | No flip |
| Several banks through one vendor | — | FL-CYP-22 (own-funds theft at several banks through one vendor): UNTESTED stays; a fraud wave through the vendor's connection is RELAYED only (R2) | Would flip on one primary statement of unauthorized transfers at a second bank through the same vendor |

**Forward view (CYPHER's, unscored, not a registered prediction):**

- **Base case, about 65%:** wires at Choice and Customers are fully restored within about a week (by Fri 12/18), the cause is stated, if at all, as a vendor or connectivity problem, no customer funds are reported lost, and no 8-K Item 1.05 or 8.01 incident filing comes from Customers Bancorp. Fits 0 of 5 past waves systemic for banks (KB-CYP-001) and the Fed's normal status.
- **Meaningful alternative, about 25%:** a primary (Finzly, the Fed, a bank or a regulator) confirms a cyber or fraud cause, such as unauthorized payment instructions through the shared connection, as the relayed suspension account says. That would flip FL-CYP-22 if a second bank's own funds are named, raise VX-CYP-01/02, and put Finzly's roughly 11 bank and credit-union clients (count only, guardrail 2) in question.
- **Tail, about 10%:** a loss large enough for an 8-K at Customers Bancorp, or a regulator action on the vendor.
- **What would change my mind:** a Fed statement that it paused a service provider's access; a Customers Bancorp 8-K; a state or federal notice of unauthorized transfers; Mercury or Kraken stating the cause.
- **Horizon:** the next 5 business days (to Thu 12/17).

## 2. Card SIG-W-20261210-015: state unemployment and payroll systems (CYB-INC-120)

### 2.1 Confirmed at a primary

| State | Fact | Source | Basis |
|---|---|---|---|
| Maryland | BEACON "temporarily offline in response to a cybersecurity incident, to protect user data"; "Temporarily, the system will not accept new claims"; kiosk staff "not able to accept new claims or assist with claims or payments" | beacon.labor.maryland.gov, read about 17:01 ET 12/10 | [P] (start date 12/08 evening per WBOC and the Baltimore Banner, [R]) |
| Kansas | KDOL: suspicious activity in the UI system noticed Mon 12/07; public access to the UI Benefits website disabled Tue 12/08; "remains unavailable to the public at the time of this release"; "aware of similar cyber incidents occurring in other states"; in contact with US DOL | getkansasbenefits.gov (response code 403 carrying the agency's notice), read about 17:01 ET | [P] |
| New Jersey | "our online application portal is temporarily unavailable" (no cause on the page) | myunemployment.nj.gov, read about 17:01 ET | [P] for the outage; offline since 12/02 after unusual single-sign-on activity (112 people) per AP and StateScoop [R] |
| Wisconsin | "The UI Claimant Portal is currently down due to maintenance"; help-center phone numbers | my.unemployment.wisconsin.gov (response code 403 carrying the notice) | [P] for the outage; the governor's office called it protective (AP) [R] |
| Pennsylvania, Texas, South Carolina, South Dakota, Missouri | No outage banner in the static page text | uc.pa.gov, twc.texas.gov, dew.sc.gov, dlr.sd.gov, uinteract.labor.mo.gov | SEARCH-NOT-FOUND (banners may load by script; not an all-clear) |

### 2.2 Relayed (AP, 12/10, read via ABC7 copy published 17:40Z, modified 19:00Z)

- At least 17 states' UI systems targeted since Fri 12/04, at least 7 took portals down (an unnamed official in one state); offline Wed evening 12/09 per AP: Kansas, Maryland, Missouri, New Jersey, Pennsylvania, South Carolina, South Dakota, Texas, Wisconsin; "not clear that all were related to attacks".
- **Fraud shape:** "spikes in unemployment insurance claims filed in the names of deceased people and an unusual number of changes to claimants' email and banking information".
- South Carolina: UI tax system "cyber incident", full name, partial SSN and wage data of about 2,400 workers accessed (state officials, Thursday afternoon).
- Payroll: CGI (vendor of payment services in several states) took websites down in Illinois and Iowa "to protect information amid attacks"; Arizona re-running the payroll of two weeks ago, "some workers may get the wrong amounts"; Wyoming payroll system down since Mon 12/07 (governor's spokesperson).
- DOL Inspector General Anthony D'Esposito, statement late Wed 12/09: investigating, "federal and state agencies are working together". Not found on oig.dol.gov's homepage at about 17:01 ET (SEARCH-NOT-FOUND).
- "AI-assisted": the nature of the AI used "is not known"; whether the attacks are related "not immediately clear".

### 2.3 CYPHER's reading

- **Cyber: yes, confirmed at two state primaries** (Maryland "cybersecurity incident"; Kansas "suspicious activity" and "similar cyber incidents ... in other states"). The multi-state count (17), the AI role and any common vendor are relayed.
- **Shape:** account takeover and fraudulent claims (changed bank details), the 2020 to 2021 pandemic UI-fraud shape at machine speed, plus protective shutdowns. Class: UNCLASSIFIED with a fraud shape (no data theft confirmed except South Carolina's [R]); STATE-CAMPAIGN not established (no attribution).
- **The money:** (1) federal and state UI trust-fund losses to fraud (not quantified); (2) **claims data**: Maryland takes no new claims since about 12/08, Kansas and New Jersey portals out; LABOR owns that consequence; (3) the receiving bank accounts for fraudulent payouts (no bank named); (4) CGI (NYSE: GIB, TSX: GIB.A), a listed vendor whose role is "took websites down", not "attacked" [R]; FL-CYP-10 (vector vendor) has no instance until CGI is confirmed as the route.
- **Rows:** none of the nine WAVE-2026-10 rows (no PHP tie; not a bank or payment operator; row 7 needs a government attribution, none). No other CYPHER escalation row covers state benefit systems.

### 2.4 Federal items on the card

NBC (Cyber Command networks breached), Reuters (Platform One), NYT (China-linked attacks on federal agencies): one search 12/10 found none of the three at a page; search summaries only. Logged, not ledgered (no financial or chokepoint victim). Row 7 stays NOT-FIRED: no government attribution statement.

## 3. Boot legs worked

| Leg | Item | Reading | Result |
|---|---|---|---|
| 8 | International Bancshares (IBOC) 8-K Item 1.05, filed 12/08 | Read whole at EDGAR [P]: aware 11/26 after an extortion demand; social engineering (impersonating company personnel); exfiltration 11/25 to 11/26 from an offsite cloud account "with no active use"; names, account numbers, addresses, SSNs and ID numbers of bank customers; "did not access any customer funds"; core systems and operations not affected; material on 12/02; costs not expected to be material | CYB-INC-121, CONFIRMED, PRIMARY-VERIFIED. **Not PHP**: rows 3 and 4 NOT-FIRED. Send table "named US bank is a CONFIRMED victim": REGINALD, GIBBS, PROME P1 |
| 8 | AGCO 8-K Item 1.05 (12/07) | Already CYB-INC-111 (12/08) | no change |
| 9 | LCNB Corp 8-K Item 8.01, filed 12/10 | Read [P]: about 12/03 social engineering gave access to an LCNB National Bank employee's computer, "a number of files", "certain non-public information", credential harvesting attempted; detected 12/04; customers to be notified | CYB-INC-122, CONFIRMED, PRIMARY-VERIFIED; second US bank social-engineering disclosure in one week (with IBOC) |
| 9 | Columbus McKinnon (CMCO), Boston Scientific (BSX) 8.01 | Not read (non-financial issuers; time) | SKIPPED, logged in board notes; NRG already CYB-INC-112 |
| 10 | Finzly headline (Crypto Times) | This record § 1 | worked |
| 10 | Kaseya Datto, N-able "4EverAble2Shell" | Not read this session | SKIPPED, carried to the 12/11 wake |

## 4. Escalation watch, 7-day pass (rows 1, 3 to 9; State_As_Of 12/03 -> 12/10)

| Row | Reading 12/10 | State |
|---|---|---|
| 1 | One search: no PHP2Shell victim named by a victim, IR report or national CERT. A SOC Prime page (published 10/29, PHP2Shell hunting headline) carries a paragraph on a 68.8 GB data theft from a Philippine government agency identified by certificate matching, but the paragraph names a different tool (GodPotato) and is a researcher's inference, not a victim or IR statement | NOT-FIRED |
| 3 | IBOC (121) and LCNB (122) are named US bank victims, both social engineering; Choice and Customers disruptions (119) not a confirmed compromise; none PHP | NOT-FIRED |
| 4 | Leg 8 LIVE: IBOC Item 1.05 is a bank but cites social engineering, not PHP | NOT-FIRED |
| 5 | Treasury press page (read 17:03 ET) has no 12/10 release; the reported FSOC meeting's readout not out. Fed Chair Warsh 12/09 remarks on AI cyber criminals (The National, [R]) are not a supervisory statement with a deadline or duty | NOT-FIRED |
| 6 | No PCS designation or modeler estimate for the wave found | NOT-FIRED |
| 7 | No US, UK or EU government attribution of the wave; NBC Cyber Command item unattributed [R] | NOT-FIRED |
| 8 | Wire disruptions at two US banks (119), operator-confirmed via their clients' status pages, no PHP tie; same rule as 100 and 108 | NOT-FIRED |
| 9 | Closes 12/10 (vendor, read 17:03 ET, after the 16:00 close): PANW $439.12, HACK $135.93, i.e. +29.0% and +14.8% from the 10/20 reference ($340.28, $118.38). On 11/25 they were $356.14 and $120.40, so the gain is about 11 trading days old, not 20, and is not attributed to the wave. The gain leg is HENRY and VULCAN's grade | NOT-FIRED (flagged to HENRY and VULCAN only through this record and the memo; no packet) |

## 5. Due catalyst rows

| Row | Result | Re-dated |
|---|---|---|
| 12/10 Arkéa weekly (059) | One French search: no item dated December; provider still unnamed by the bank; no second institution, no supervisory or rail statement. BRED restoration not searched. Nothing met | 12/17 P2 |
| 12/10 Cluster watch | **Outage limb MET** (§ 1.4). Count limb: 0 new confirmed incidents at the listed suppliers since 12/03 (Finzly is a listed supplier, CHK-33, but its role in 119 is relayed). VSoft (094): still no statement, dropped from the count question as the 12/03 note set. Fiserv allegation (106): nothing new found (not searched specifically) | 12/17 P2 (count above zero) |
| 12/10 Post-quantum (102) | One search: no OCC, Fed, FDIC, FFIEC or FS-ISAC deadline; no named break. Treasury meeting readout not out | Retired into the 12/11 Treasury row (its last open leg) |
| 12/11 Treasury/FSOC readout (DOCKET L1360) | Looked 17:03 ET 12/10 at home.treasury.gov/news/press-releases: newest items 12/09; no readout | Stays 12/11 (the Friday wake) |

## 6. Inbox (12 WALTER cards + 2 packets) and the correction

Dispositions are in `board_log.tsv` (12/10 rows). Packet dispositions:

- **DAEDALUS stop-note spec:** built this session (§ 7).
- **DEWEY MeridianLink return:** integrated as CYB-INC-123 (CONFIRMED potential security incident on MeridianLink's own status page as read by DEWEY; ARTIFACT-VERIFIED via DEWEY's report; type and data loss not disclosed). Bank-supplier grade: a chokepoint-class lending-decision vendor; disrupted processing at many lenders for 9 days (11/23 to 12/02) but **no lender is named at a primary**, so the cluster watch's outage limb is not met on it (the "2 or more institutions" leg is unnamed). Logged to `combo:supplier-route-to-banks`.
- **COR-20261208-21** (MeridianLink is private, no ticker): no CYPHER artifact cited a MeridianLink ticker (grep of workbook, STATUS and research: 0 MeridianLink hits before this session). Receipt NO-OP.

## 7. Stop note on the 14-day incident re-check (DAEDALUS spec 2026-12-09)

Built in `boot.py` leg 5 and `scripts/test_boot.py`; the printed alert and clean lines are recorded in § 7.1 after the run. No row receives a stop note this session (CYPHER's choice: the test needs two consecutive no-change re-checks plus no named source; rows 079 and 083 meet the first leg but the decision is left to the 12/22 re-check pass, where each row is looked at whole).

### 7.1 Test evidence

- `scripts/test_boot.py`, run 2026-12-10 about 17:06 ET: 39 tests, **T1, T2, T3 (new) pass**; 7 fail, every one ONLY on leg 1's live alert `PREDICTIONS.tsv (+34d behind, UNATTENDED (attention 36d))` (tallied per failing test: no other alert line). That alert reads the live desk ledger, predates this edit, and breaks the clean-path drills (`test_clean_all_quiet`, `test_801_clean`, `test_incident_blank_date_on_confirmed_row`, `test_kev_seen_quiets_matching_listing_only`, `test_news_clean_old_and_body_only_not_listed`, `test_terminal_rows_drop_kev_keys`, `test_thermometer_excluded_from_composite`). Carried as a gap, not fixed this session (the fix is a real PREDICTIONS review, not a header stamp).
- **Clean line watched (T1, every clock row given a complete note, drill date 2026-11-06):** `✓ enums valid; every live row dated; no REPORTED/ATTEMPTS-ONLY row older than 14d — 118 row(s)` then `ℹ️ re-check stopped by CYPHER's note: 30 row(s): CYB-INC-005 · CYB-INC-019 · …`
- **Alert line watched (T2, CYB-INC-005's note missing `reopen:`):** `⚠️ CYB-INC-005: incomplete RECHECK-STOP note (no 'RECHECK-STOP reason: ...; reopen: ...' in Notes) — row stays on the 14-day clock` then `⚠️ RE-CHECK DUE: 1 REPORTED/ATTEMPTS-ONLY row(s) last checked >14d ago: CYB-INC-005 (REPORTED, 2026-10-22)`, rc 1.
- T3 (token on a CONFIRMED row): alert `<row>: RECHECK-STOP token on a CONFIRMED row — left over; remove it`, rc 1.
- The existing `test_incident_recheck_alert_on_seed` still passes (a row with no note is still flagged).
- **Five rules that must survive (DAEDALUS):** state unchanged (the code never writes the ledger; the header says so) · reason and reopen both required · incomplete note alerts and stays on the clock · stopped rows listed on every run (clean and alert outputs) · T1 and T2 watched. All five hold.
- **Charter text added** (one bullet, § ESCALATION WATCH): who may record a stop note (CYPHER), what it holds, what reopens the row. **No authority, route or threshold moved:** the edit changes how CYPHER runs its own 14-day re-check; no gate, kill rule, band, escalation row, routing line or packet duty is touched (class C4 as PROME routed it).

## 8. Packets sent (carve-out ①)

| To | Commit | Content |
|---|---|---|
| LABOR | 42c5d116de | States confirmed unable to take or process claims and since when (Maryland, Kansas, New Jersey, Wisconsin), relayed rest |
| REGINALD, LIQUID, GIBBS | f701ee3cff, 73fc7921d2, 966bd4edd0 | Cluster-watch outage limb met (119), IBOC and LCNB (121, 122) |
| TERRY | e7de6afcc6 | Four-part lines: no investment implication today on either item, and why |

Not sent: BOND (no Treasury-clearing or Fedwire Securities effect seen); SHADE (no insured-loss figure, attribution or designation); VULCAN for HashiCorp (WALTER already routed it to VULCAN; CYPHER has not read the primary).

## 9. Site stops and refusals this session

- **www.cryptotimes.io: Cloudflare block page ("Sorry, you have been blocked") to the plain client, 2026-12-10 about 17:01 ET. A stop for good, not retried.** Reported to PROME in the memo GAPS.
- www.wpri.com: HTTP 429 (rate limit) to the plain client, once; not retried (another copy of the AP story read).
- getkansasbenefits.gov and my.unemployment.wisconsin.gov answered HTTP 403 with the agency's own outage notice in the body (the notice was read; not a block page).
