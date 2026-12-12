# Huntington Bancshares breach claim (CYB-INC-127) — research record

**Written:** 2026-12-11 Friday, 22:02 EST (`date`), CYPHER, PROME prome-85 spawn (class C9, fired on Will's remark 21:56 ET: "I saw today something about huntington bank being hacked can you check on that"). Runtime Claude Code, Opus 5.5. $0. Sources: WebSearch (4 extended, 3 standard), one web-fetch helper (7 pages, 6 read), SEC EDGAR through `scripts/sec_contact.py`, FORGE `fetch.py`.

## 1. What is on the record, graded

Grades: **CONFIRMED** (primary: the victim, a filing, an agency) · **REPORTED** (reputable secondary, page read) · **CLAIMED** (the group's own words, as relayed) · **UNKNOWN**.

| # | Claim | Grade | Basis (who read what, when) |
|---|---|---|---|
| 1 | An email to Huntington executives says a group "breached, mapped, and extracted the entirety of the Huntington enterprise environment", "a catastrophic, Tier-1 data breach", "more than a terabyte", incl. "the granular commercial loan and lease extracts, customer valuations, and transaction histories" | **CLAIMED** (that the email exists: REPORTED) | News 5 Cleveland (WEWS, Jonathan Walsh), "We received a copy of an email"; page read whole by CYPHER's helper ~22:00 ET 12/11 |
| 2 | Huntington: "We are aware of a report of a cyber incident targeting Huntington." "We take reports like this seriously and have launched an investigation in partnership with outside experts." "At this time, we are not aware of any impacts to our operations or customer accounts related to this report." | **REPORTED** (quoted by News 5 and Investing.com/Yahoo; written statement, no on-camera interview) | Not found on Huntington's own newsroom or IR site: search returned no current incident release (22:00 ET). SEARCH-NOT-FOUND, not VERIFIED absent: ir.huntington.com not fetched |
| 3 | When the email was sent | **UNKNOWN** | No page read states it |
| 4 | When the story first ran | **REPORTED: no later than 18:52 ET Thu 12/10** | Wisevoter rewrite "Published Dec. 10, 2026, 6:52 p.m. ET"; Investing.com via Yahoo 23:02 EST 12/10 ("shares fall overnight"). News 5's own timestamp did not render: original time UNKNOWN |
| 5 | Group identity, track record, leak-site listing, samples, ransom, deadline | **UNKNOWN: none named on any page read** | News 5, Yahoo, Unusual Whales, Wisevoter, DigitalToday read; two extended searches for a name or listing returned none. No leak site visited (rule) |
| 6 | Anything verified beyond the group's words | **NONE FOUND** | No reporter, researcher or firm says it saw a sample. Unusual Whales: "cannot verify". TrustedSec quoted on customer advice only |
| 7 | Form 8-K (Item 1.05 or 8.01) | **CONFIRMED NONE FILED** through 22:00 ET 12/11 | EDGAR submissions JSON, CIK 0000049196, read 22:00 ET: newest 8-K is 10/22 (Items 8.01/9.01 and 2.02/9.01); filings since are Forms 4, 144, 13F, 10-Q. boot.py legs 8 and 9 (Item 1.05; 8.01 cyber terms, listing since 12/04) also show no Huntington filing |
| 8 | Regulator, law-enforcement or vendor statement | **NONE FOUND** | No OCC, Fed, FBI, CISA or vendor statement on any page read or in search |
| 9 | Operational sign (outage, wire or card disruption) | **NONE FOUND dated 12/10-12/11** | Huntington says no known impact; outage-tracker search returned only undated or old pages (IBTimes AU undated; Outage.Report page dated 7/26) |
| 10 | Insider trades in December | **CONFIRMED, context only** | Forms 4 at EDGAR: Scott D. Kleinman sold 19,424 shares at $14.97 on 12/01 (code S); director David L. Porteous gift of 2,000 on 12/04 (code G). Both precede the first story; the email's date is unknown, so no link is drawn or implied |

**Headline vs record:** moomoo ("hit by cyberattack") and silvertrade ("Hit by Alleged Data Breach") titles overstate the record. "Tier-1" is the sender's word, not a regulatory class. Do not relay as a breach.

**Earlier Huntington items found (not this event):** 2023 MOVEit-route vendor notice (Baesman Group, mailing subcontractor; name and account number); Maine AG listing of Alogent (2023, vendor). Both are 2023 and vendor-side.

## 2. Price read (vendor daily bars, not official; FORGE `fetch.py`, pulled 22:00 ET 12/11)

| | 11/27 | 12/09 | 12/10 | 12/11 | 12/10 day | 12/11 day | 12/10+12/11 |
|---|---|---|---|---|---|---|---|
| HBAN | 15.04 | 14.02 | 13.54 | **12.64** (vol 117.4M) | −3.42% | **−6.65%** | −9.84% |
| KRE | 70.35 | 65.15 | 63.75 | 62.54 | −2.15% | −1.90% | −4.01% |
| FITB | | | | 46.32 | | −1.55% | |
| KEY | | | | 17.91 | | −2.02% | |

(11/27-12/10 closes: PROME's pull 21:57 ET; 12/11 rows re-pulled by CYPHER 22:00 ET and match.) HBAN tracked KRE to 12/09 (−6.8% vs −7.4% from 11/27). **12/11 is the first full session after the first datable story:** HBAN −4.7 points against KRE, about $1.4B of market value at Unusual Whales' $27.29B cap (SECONDARY; derived). 12/10's −3.42% came on a broad down day (S&P −2.9%, Investing.com via Yahoo) and its close may precede the story: attribution UNKNOWN. HENRY/KREW own the price reading; REGINALD owns what it means.

## 3. Links to open rows

| Open item | Link to Huntington |
|---|---|
| CYB-INC-119 US wire disruptions (Choice Financial, Customers Bank) | **None shown.** Huntington reports no operational impact; no Huntington wire or payment disruption found |
| CVE-2026-105519 (Windows/IIS, KEV 12/09-12/10, KB-CYP-178) | **None shown.** No entry route stated by anyone |
| CYB-INC-121 IBOC, CYB-INC-122 LCNB | **None shown.** Both were social engineering at other banks; LCNB is also Ohio, a coincidence of geography only |
| CYB-INC-037 Finzly | **None shown** |
| CHK-39 SitusAMC (loan-servicing vendor, Nov 2025: client loan data at large banks) | **Analog only, INFERRED:** "commercial loan and lease extracts, customer valuations" is the data a loan-servicing, valuation or equipment-finance vendor holds. The LockBit "Federal Reserve" claim of June 2024 turned out to be Evolve Bank's data: a real theft named to the wrong victim. Nothing on the record names a vendor |

## 4. Ledger and rule outcomes

- **CYB-INC-127** opened: `DATA-THEFT` (claimed exfiltration, no encryption or outage claimed), `OFF-WAVE`, Event_State **REPORTED** (the claim is reported by a reputable outlet; nothing confirms a compromise), Basis SECONDARY-SOURCE. Intake rule (a): the victim is a financial firm.
- **Escalation row 3 (named US bank victim): NOT-FIRED, re-read 2026-12-11.** Row 3 is a WAVE-2026-10 row: it fires on a named US bank victim of the wave. Huntington is not a confirmed victim of anything, and no vector is stated. Row 4 (8-K Item 1.05): NOT-FIRED, re-read 12/11, no Huntington filing.
- **Send table:** the P1 "named US bank CONFIRMED victim" line does not trigger (not confirmed). Packets go on PROME's commission: REGINALD (consequence), KREW (price), TERRY (tradeability); GIBBS named in REGINALD's packet (HBAN stays in REGINALD's 14-bank cohort per GIBBS STATUS 11/16).
- **VX-01 (bank / core vendor) and every other score, band and gate: unchanged.** VX-07 equity reaction is a thermometer and is not added. Nothing on the record is a confirmed compromise, so no level, operator, instrument or consequence moves. **WILL_NEEDS: none.**
- **Re-check clock:** REPORTED row, 14-day clock; first re-check Mon 12/14 with the wire follow-up.

## 5. Forward view (UNSCORED; no PREDICTIONS row registered, because WQ-601 unit 4 governs new rows and these are outlooks)

Over the weekend (12/12-12/13): most likely nothing from Huntington (≈70%); a news follow-up is likely. By **Fri 12/18**, my odds:

| Event by 12/18 | Odds | Why |
|---|---|---|
| Huntington files a cyber 8-K (1.05 or 8.01) | ≈15% | Item 1.05 is due four business days after the company DETERMINES materiality, not after the email or discovery. A determination made Mon 12/14 would be due Fri 12/18. A bank that finds limited or no access files nothing, or an 8.01 if it chooses (Columbus McKinnon, LCNB pattern). Principal waited 9 days and filed 8.01 |
| Huntington or a regulator confirms unauthorized access to its own systems | ≈20% | Statement so far says no known impact; investigations of claimed data usually take weeks |
| A vendor (servicing, valuation, equipment-finance platform) is named as the source | ≈15% | The data type fits a vendor; SitusAMC and Evolve are the precedents |
| The group names itself, posts samples or lists Huntington on a leak site (per reputable reporting) | ≈30% | An email leaked to the press is a pressure tactic; groups with real data usually show samples within days to weeks. Silence lowers the claim's credibility |
| The claim is refuted (Huntington or a researcher says it is false or recycled) | ≈15% | The JPMorgan 2.7B-record claim (CYB-INC-125) shows big-bank claims that are absolute and unproven; Huntington has not denied, only said "no known impact" |

**Meaningful alternative:** real data, wrong victim or narrower scope: a vendor's or a single business line's files (commercial lending, equipment finance), dressed as "the entirety of the enterprise". **What changes my mind:** toward a real Huntington compromise: samples verified by a named researcher or reporter, an 8-K, regulator notices, or customer notification letters at state AG portals; toward a bluff: a week with no samples, no name and a Huntington statement that it found no access.

**What a commercial-loan data theft would and would not mean (the event side only; REGINALD owns the bank consequence).** It WOULD mean a confidentiality breach: borrower notification duties, regulatory exposure (Huntington National Bank is OCC-supervised), litigation, remediation and possibly client attrition in commercial banking; the precedent for scale is Capital One 2019 (about 106 million people; an $80M OCC penalty and a $190M class settlement; public record, recalled, not re-read this session). It would NOT, by itself, move money out of accounts, touch deposits, payment systems or capital ratios: no funds access is claimed, and Huntington reports no operational impact. None of the five past waves caused a bank run (KB-CYP-001). A deposit or funding effect would need a second step (an operational outage, a confidence run, a rating action), none of which is on the record. The 12/11 price move (about $1.4B of market value) is larger than typical direct breach costs; what it prices is REGINALD's and KREW's read.

## 6. Inbox drain (logged in `board_log.tsv`; packets filed per `inbox/PROTOCOL.md`)

| Item | Disposition |
|---|---|
| SIG-W-20261211-009 (correction of 007, Amex Feb 2 date) | LOG. CYPHER's 12/11 record already carried WALTER's "weeks" inference as inference and the Feb 2 date as the sponsor's choice (`research/2026-12-11_wire-fsoc-states-followup/RECORD.md` line 108): nothing to correct. Correction receipt COR-20261211-09 NO-OP |
| SIG-W-20261211-011 row 5 (Coinbase wire degradation) | LOG into CYB-INC-119 already (12/11 entry "NEW Coinbase wire-delay incident 10:53 ET"); same event |
| SIG-W-20261211-014 (Principal first 8-K) | INTEGRATE. CYPHER read the 8-K at sec.gov 22:01 ET (acc 0001104659-26-136587, Item 8.01): suspicious activity identified 12/2, "successfully contained", "certain systems already being restored", not reasonably likely material, notifications "as appropriate". CYB-INC-107 Notes and Last_Checked updated; Class stays UNCLASSIFIED (no attack type stated). CP program and blackouts: SHADE's and HENRY's (on WALTER's card) |
| SIG-W-20261211-016 rows 1, 2, 23 (Deloitte payroll, Ryanair 500,000, Iowa payroll) | LOG, KB-CYP-179. All titles or relays, pages not read; Deloitte says no clients or client systems affected |
| DAEDALUS packet (stop-note diff read) | LOG. Two optional fixes to `_recheck_stop()` accepted for a later session (not tonight: a boot.py edit needs `test_boot.py`); KB-CYP-180 |
| REGINALD packet (wire consequence: none observable) | INTEGRATE into CYB-INC-119 Notes (REGINALD's read, cited) |

Site-rule log: cybersixt.com returned HTTP 403 to the helper's ordinary client at about 22:00 ET; no retry. Crain's and investing.com not contacted (PROME's 403 tonight; SITE_STOPS row).
