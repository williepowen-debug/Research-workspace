# CSG Forte payment outage, CYPHER record (CYB-INC-141)

**Session:** CYPHER, spawned by PROME session prome-4c9 (ORCH_LOG cypher-forte-4c9; DOCKET line 1776), laptop, Claude Code, Opus 5.5. Opened 2026-12-20 00:04 ET Sunday (boot.py wall clock). Class C8 bounded session. $0. No trade, position or spend authority.
**Trigger:** WALTER IMMEDIATE ACTION card SIG-W-20261220-003 (dispatched 2026-12-20T05:00:16Z).

## 1. What I read myself (times are ET on 2026-12-20, from `date` at the session)

| # | Source | Read at | What it says | Basis |
|---|---|---|---|---|
| 1 | csgi.com/csg-service-update | about 00:05 | One dated update only: **Sat 12/19 6:30 PM EST**, "CSG Service Disruption Incident – Customer Update". Teams with third-party cybersecurity professionals "continue to work around the clock to address the incident" and "securely restore services"; "significant disruption this incident continues to have on your business"; updates "twice daily". "CSG is also collaborating with the FBI and other federal authorities in response to the cyberattack." Banner: "service disruption related to a cybersecurity incident". **No services named, nothing stated restored, no date, nothing on data, no cause beyond "cyberattack" (no ransomware, no AI wording on this page).** No challenge or block | PRIMARY-VERIFIED |
| 2 | status.forte.net | 00:05-00:08 | Incident "Forte Degraded Performance", unresolved. First post Dec 16 10:25 PM PST ("may affect the availability or performance of some services"); Dec 17 2:50 PM PST third-party cybersecurity firms engaged, "unable to provide a reliable estimate for service restoration"; Dec 17 4:00-6:31 PM PST containment, investigation, restoration "through a controlled, phased approach" after security validations; last post Dec 18 6:48 PM PST moves updates to csgi.com. Components: **27 of 31 named components "Degraded Performance"** (all Products incl. card terminals and Virtual Terminal; all APIs incl. Card Authorizations, ACH Processing, Batch Transmission; ACH Funding, Credit Card Funding, Credit Card Settlement); 4 Operational (E2EE, support phone, email, support). None labelled Major Outage: the label understates; WALTER's 26 of 30 came from a tracker. A second, older unresolved incident on the same page: **iCG legacy products, from Dec 1** (transaction processing unavailable for API, iFrame, IVR, SMS, payment portals; tokens migrated to CSG Forte by Dec 5). Its relation to the 12/16 incident is not stated. No challenge | PRIMARY-VERIFIED (status page) |
| 3 | status.buildium.com | 00:05-00:08 | "Buildium: Payment Processor outage", unresolved. **Dec 19 11:26 EST:** "Our third-party payment processor is still experiencing an outage"; no estimate; "Even if service is restored over the weekend, payment processing will not resume before Monday, December 21"; "ACH and credit card payments remain unavailable"; late fees and other automated daily processes "remain on hold"; next update "by 10:00 AM ET on Monday, December 21". Dec 18 08:31: payments scheduled 12/17 and 12/18 "on hold and will be processed once service is restored". Dec 17 10:04: "Scheduled payments have not been lost". **Buildium does not name the processor**; DysruptionHub ties it to Forte | PRIMARY-VERIFIED for Buildium's hold; processor identity SECONDARY |
| 4 | dysruptionhub.com incident profile csg-forte-2026-01 | 00:05-00:08 | Affected: Rentvine (online payments, payouts; application payments restored 12/18), Buildium, Mecklenburg and Buncombe counties NC (named services), Southold NY (online tax and recreation; "not a claim of a townwide outage"), Greensboro water-bill mailing (not linked to Forte). ISPs Xfinity, Spectrum, Mediacom reported disruptions; the profile says these "do not establish that Forte caused the telecom disruptions". CSG said on 12/18 it believed it was an "AI-assisted cyberattack", not explained. Ransomware "unresolved"; data impact "unknown"; no extortion indicator; **no bank named** | SECONDARY-SOURCE |
| 5 | frbservices.org service status page | 00:05-00:08 | Script-loaded: 108 characters of text, no status read. **Fedwire/FedACH status UNREAD tonight** | UNREAD |
| 6 | villagenews.com story (URL dated 2026/12/10, "Security incident at major payment vendor disrupts ISP billing") | 00:05-00:08 | **HTTP 403, no body.** Not retried. The 12/10 date in the URL is unexplained: either an edition path or an earlier event; not established | REFUSED |
| 7 | Web searches (3) | 00:05-00:08 | Leads only: dexpose.io says a group calling itself Falcon claimed CSG Systems International on 11/24 (attacker claim, no tie to this outage); otecosystem, tmcnet, conservativedailynews secondaries on ISP bill-pay impact | LEADS |

Not re-read by me: Mecklenburg County and RiverheadLOCAL notices (WALTER read them), Valley News (WALTER's source for "AI-assisted"), CSG's Form 15 deregistration (WALTER's EDGAR read).

## 2. Established, not established

**Established at the source:** CSG says it is under a cyberattack and working with the FBI and other federal authorities (12/19 18:30 ET, its own page). Forte's own status page has shown card authorizations, ACH processing, ACH and card funding and card settlement degraded since 12/16 late Pacific, with no restoration estimate. Buildium (a property-management platform) holds ACH and card rent payments since 12/17 and says processing will not resume before Mon 12/21.

**Not established, not asserted:** that Forte caused the Comcast, Spectrum or Mediacom billing trouble; that the 11/24-25 ransomware claim against CSG Systems is tied to this outage; that the Dec 1 iCG incident is the same event; that any bank, the ACH network or Fedwire is hit (no bank named anywhere I read; Fed status page unread tonight); that data was taken; that it is ransomware; how CSG judged it "AI-assisted".

## 3. Escalation watch and gates

- **WAVE-2026-10 row 8 (bank or payment outage outside Japan): NOT-FIRED, re-read 2026-12-20.** Forte's outage is operator-confirmed and outside Japan, but no PHP2Shell tie is stated anywhere. Same rule the desk has applied to Lloyds (098), Ghana (100), Standard Chartered (108) and the 12/08 wire disruption (119). ⚠️ **Letter ambiguity, left as is:** the row's Sign text does not itself say "tied to the wave"; the tie comes from the row sitting in the wave block (WAVE-2026-12's row 8 says "tied to NemesIIS" in words). A second question the letter does not settle: whether a merchant processor is a "payment system". Neither is resolved tonight; no level, operator or letter changed.
- **WAVE-2026-12 row 8 (outage tied to NemesIIS): NOT-FIRED.** No tie stated.
- **VX-CYP-02 (payment availability): held at 4.** Forte is not on the Key_Signal list of operators (banks, credit unions, Fedwire, ACH operators, RTP/FedNow, card networks, SWIFT, exchanges, CCPs). If it were counted, one operator out one business day or more is ORANGE, which is the 4 already held. RED needs a central system, CCP or Treasury-clearing participant, or a multi-institution outage: none. Same score on either reading.
- **Chokepoint map:** reaches no row. Forte is a merchant-side processor, not a supplier to banks; nearest rows CHK-21 (FedACH) and CHK-26 (card networks) are not shown touched. Logged, stays low on the map.
- **FLOW:** no change (FL-CYP-04 already CONFIRMED).
- **Predictions:** none touched. CYP-01 counts 8-K Item 1.05 filings; CSG has deregistered and files none. CYP-02 needs a bank or core vendor tied to a WAVE-2026-10 vector.

## 4. Monday 12/21: so what (my reading, unscored)

**Who feels it if still open at Monday's open:**
- Property managers on Buildium and Rentvine: scheduled rent and HOA debits held since 12/17 (late fees paused by Buildium). Tenants' money is still in tenants' accounts; owners and associations see receivables they cannot collect.
- Counties and towns: online tax, permit, landfill and utility payments (Mecklenburg, Buncombe, Southold named). Year-end property-tax payments are the timing risk.
- Small merchants on Forte card terminals and Virtual Terminal: cannot authorize cards; ACH and card funding are degraded, so sales already taken may not be deposited.
- Their banks: lower-than-expected deposits into merchant accounts, then a catch-up batch when Forte restores (duplicate or bunched debits, a rise in returned items).

**What looks like a missed payment but is a processing gap:** a rent, HOA, utility or tax payment scheduled 12/17 onward that was never drafted; a merchant account short of the card and ACH deposits it expected; a property manager's late-fee report. Buildium says scheduled payments "have not been lost".

**What would make it a liquidity or credit matter:** a statement that merchant funds already captured cannot be released or are lost; a sponsor or settlement bank naming exposure; a regulator, Nacha or Fed notice (return windows, guidance); a merchant, landlord or county saying it cannot meet payroll, remittances or debt service because of held funds; lawsuits over unfunded settlement. None seen tonight.

**Forward view (unscored judgment, not registered):**

| Event | Horizon | Odds |
|---|---|---|
| Forte card and ACH processing broadly restored (most merchants processing) | by Mon 12/21 09:30 ET | about 25% |
| Same | by Thu 12/31 | about 65% |
| CSG or a credible extortion post ties data theft to this incident | by 2027-01-31 | about 40% |
| A bank, a regulator or Nacha publicly names a funding loss or bank exposure from it | by 2027-01-31 | about 7% |

Why: three days down with no estimate, restoration "phased" behind security validations, and Buildium already ruling out the weekend; destructive vendor incidents of this kind (CDK Global 2024, about two weeks) more often run one to three weeks than days. Meaningful alternative: CSG restores core card authorizations first (a partial return Monday) while funding and reporting lag. What would change my mind: a CSG update naming restored services with a time, or Buildium's 10:00 ET Monday update.

## 5. Routing (charter § CROSS-AGENT ROUTING, consequence owners)

| Desk | Sent | Why |
|---|---|---|
| LIQUID | yes, P1 (time-critical, PROME told) | Payment systems and funding plumbing; row 8 consequence owner |
| REGINALD | yes, P2 (REGINALD's 10/30 amendment: multi-institution outage of 1 business day or more is P2) | Bank exposure on the merchant and settlement side; row 8 consequence owner; also answers its 12/17 CYB-INC-019 ask |
| TERRY | yes, "finding, is it tradeable"; NO CARD acceptable | Always-look-for-the-trade rule (USER.md, Will 2026-11-10) |
| BOND | no | No Treasury-market plumbing leg; the routing row's examples (exchange, CCP, Fedwire, SWIFT, Treasury clearing) are not touched |
| KREW | no | Not on my routing table; REGINALD holds the bank thesis and briefs KREW |
| HOMER, DEWEY, CORAL | no | Not on my routing table; HOMER already has WALTER's INFO copy. Rent angle is a short hold of collections, material only if it runs into the Jan 1 rent cycle; PROME may route |
| GIBBS | no | No large bank named |
