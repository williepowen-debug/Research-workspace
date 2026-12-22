# 2026-12-22 due-row session (DOCKET line 1736): record

Checks run about 08:13 to 08:25 ET Tue 2026-12-22 unless a line says otherwise. "Not found" is a dated search result, never proof of absence. Forward views are UNSCORED.

## 1. CSG Forte (CYB-INC-141)
| Source, time | Reading |
|---|---|
| csgi.com/csg-service-update, Mon 12/21 9:30 PM EST (still the latest at 08:22 ET 12/22) | "important milestone in our recovery efforts"; services returning in stages since Sunday afternoon 12/20; timing varies by customer and platform; no date; nothing on data, funds or cause |
| status.forte.net, 12/21 15:33 PST | Instructions for DEX, REST API and AGI access sent; until a merchant completes them "all submitted transactions will be declined". Card authorization, ACH processing, funding and settlement still degraded |
| status.buildium.com, 12/21 10:00 EST | Processor still cannot process payments, applications or bank changes |
| status.buildium.com, 12/21 18:33 EST | Processor restoring in phases, no confirmed time; ACH and card payments unavailable; payments scheduled since 12/17 on hold; late fees on hold; "no reason to believe customer or resident data was at risk" |
| forethreat.com, 12/18 | CSG "not in a position to draw conclusions" on data; DC Water could not bill |

No statement of lost or frozen merchant funds, no sponsor bank named, no ACH-return spike found (two searches). My 12/20 unscored 25% for "broadly restored by Mon 09:30 ET" did not happen.
Forward view: 65% broadly restored by 12/31; 40% data theft stated by 1/31; 7% a stated funds loss or bank exposure by 1/31. Unchanged. Reason: staged return is under way but each merchant must act. Alternative: reconnection drags past 1/1 and January rent is late. Changes my mind: Buildium releasing held payments, or a funds statement.

## 2. Credit-union platform events (new)
**2a. eDOC Innovations (CYB-INC-144).** Says it serves 900+ credit unions (documents, e-signature, check deposit). Unauthorized access; software taken offline by 12/09; mobile and business check deposit offline 12/09; "most, if not all" back at one named credit union 12/11 (DysruptionHub; CU Daily 12/11). A Hudson Valley credit union reported a partial checking outage from a "security issue" 12/07 (vendor not named). CU*Answers, a credit-union core processor, published a recap 12/21 13:06 ET (cuanswers.com, read): intruder reached its CU*Spy web servers through the eDOC flaw and could see documents staff and members were viewing; all affected clients notified and told which members; investigation several weeks to several months.
**2b. 12/18 shutdown (CYB-INC-145).** The same CU*Answers page refers to "the events of Friday, Dec 18, noted in the separate alert" and sees no evidence of a connection to eDOC. That alert (alerts.cubase.org) did not answer two tries. Credit-union notices read:
| Credit union | Notice | Login host |
|---|---|---|
| Notre Dame FCU (IN) | Provider "detected a security disruption" Fri 12/18 afternoon; mobile off Fri, online off Sun afternoon, online back Mon 12/21; mobile app and bill pay still down at 14:25 ET Mon | itsme247.com |
| Harris County FCU (TX) | "through the weekend"; mobile app, mobile check deposit, bill pay, member-to-member transfers down Mon 12/21; web banking and audio restored (12/20) | itsme247.com |
| First Trust CU (IN) | App unavailable, iOS and Android; live on the page 12/22 08:20 ET, undated | itsme247.com |
| Tri-Cities CU (MI) | App and other online services unavailable, posted about 3 days before 12/22 | itsme247.com |
itsme247.com is CU*Answers' "It's Me 247" online banking. **INFERRED, not stated:** that CU*Answers is the provider in all four. No credit union names it. No intrusion, data loss or funds loss is stated.
**2c. 12/19 (CYB-INC-148, REPORTED).** Truliant FCU outage "due to a global third party issue" (about 5 hours, notice later removed); Fulton Bank about 6 hours, no cause; Liberty FCU intermittent. Law-firm page and trackers only. No shared cause shown.

**Cluster watch (Will 10/29 rule): outage limb MET on the best reading** (digital payments and deposit services down at 2+ institutions through a business day), count limb met if 2b's provider counts as a second supplier (client-confirmed). Escalated P1 to REGINALD, LIQUID and PROME. Not an escalation-row fire.
**VX-CYP-02 HELD at 4.** RED needs a "multi-institution outage of one business day or more". Against RED: branches, cards, web banking and phone stayed up; the stop is described as a precaution and no credit union's own systems are said to be compromised (the YELLOW cell's words); only one of the four gives both a start and an end-of-Monday reading. For RED: at least two show the app and bill pay down through Monday. This is a judgment on the letter and PROME should check it. It moves to 5 on a CU*Answers statement of compromise, or a second dated notice of a full online or payment outage of a business day.
**VX-CYP-01 HELD at 3.** Its ORANGE and RED cells are read as wave-keyed since 10/23 (Finzly, Abrigo precedent); eDOC and CU*Answers state no NemesIIS or PHP tie. If read as off-wave too, "a core vendor serving many banks CONFIRMED compromised" would be close.
Forward view: 70% app and bill pay restored at Notre Dame and Harris by 12/28; 45% CU*Answers or a client states unauthorized access behind the 12/18 stop by 1/31; 5% a stated funds loss. Alternative: a precautionary stop after the eDOC finding. Changes my mind: the alert's text.

## 3. US insurers and retirement firms (new)
- **Erie Indemnity (CYB-INC-142)**: 8-K Item 8.01 filed 12/21 16:05 ET (0001628280-26-080658, read). "certain information maintained by the Company was accessed and exfiltrated by an unauthorized third-party threat actor", policy and claims information included; "only minor interruptions"; materiality assessment not complete. One outlet names Scattered Spider; unconfirmed. ERIE closed 12/21 at $256.55, before the filing.
- **Voya Financial (CYB-INC-143)**: 8-K Item 8.01 filed 12/21 08:08 ET (0001535929-26-000202, read). Found 10/29; two online portals; "a significant number of financial advisors whose personal information was obtained"; no disruption; not material. VOYA $87.93 (-0.41%) 12/21.
- Six US insurers or retirement firms with disclosed incidents since mid-November: Allstate 099, Principal 107, Athene 130, MetLife 131, Voya, Erie. No shared route or actor is stated.
- Munich Re (CYB-INC-147): took internet-facing systems offline worldwide (statement 12/07 per PYMNTS).
- Forward view: 60% at least one more US insurer 8-K on a cyber incident by 1/31; 15% a common vendor or actor named by a company or agency. Changes my mind: Erie finding materiality (Item 1.05).

## 4. NemesIIS and PHP2Shell waves
No US bank, credit union, insurer, payment firm or core vendor named (two extended searches; EDGAR 8-K text 12/08 to 12/22: 0 hits for NemesIIS). New named victims outside finance: Etherscan (12/14 notice), Omaha and Douglas County, a DOJ alert system. No federal bank-regulator statement. FSOC 2026 annual report read (PDF text): "cyber" 142 times, NemesIIS and PHP 0; backs FBIIC and OCCIP coordination; notes the cyber information-sharing Act expires in December 2026. Rows unchanged. The 35% finance-name view by 1/07 falls to about 25% (unscored): 16 days remain and two weeks passed with none.
EDGAR full-text search for the CVE string failed (HTTP 500), not completed.
WAVE-2026-10 row 9: closes 12/21 PANW $493.26, HACK $150.75; versus the 10/20 reference +45.0% and +27.3%. The leg still has no size; HENRY's grade is CANNOT-EVALUATE. I propose no size: the gain is unattributed and no decision depends on it.

## 5. Payment vendors (119, 137) and Schwab (138)
No public word from Choice, Metropolitan Commercial or PortX; no length for Metropolitan; CUBI and MCB filed no incident 8-K since 12/01. Finzly's 10/30 statement (American Banker, relayed): one device at a backup data center; a Fed spokesperson said Fed payment services "were not impacted" (October).
Schwab: 12/17 notice says phased return, client assets safe; no final all-clear, no statement of unauthorized access found. Not an attack on any statement read.

## 6. State claims systems (120), for LABOR
| State | Status |
|---|---|
| Texas | No restoration found (two extended searches 12/22). Down between Fri 12/04 and Sat 12/05; phone claims open; deadlines since 12/04 extended (coverage 12/15 to 12/17) |
| Maryland | Existing claimants can certify; "Staff are not able to accept new claims at this time"; new claims to be backdated |
| Kansas | Existing claimants can file missed weekly certifications (KCTV5 12/19); new claims cannot be filed; backdating. Governor's disaster emergency 12/21 (WALTER card, KCUR) |
| Connecticut | Shut 12/13; preliminary reopening today 12/22 for existing claims; new claims later |
| Mississippi | Offline, no timeline; phone |
| Maine | Offline since 12/14; phone |
| New Jersey | Fully restored evening Thu 12/17 (NJDOL 12/18) |
| Missouri | Mostly restored; new online registration restricted (12/14) |
| Pennsylvania, Wisconsin | Reported restored (search summary only) |
Social Security suspended connections with state systems (CNBC 12/17); no restoration found.

## 7. Huntington (127), AI-attacks report, Poland, others
- Huntington: no new statement by the bank, a regulator or a named victim. Its 12/15 8-K is a preferred dividend. An anonymous source (News 5, relayed) alleges a vice president was phoned and SharePoint files taken; unverified. Stays ATTEMPTS-ONLY; no REGINALD packet on it.
- SIG-W-20261218-003: FinCEN's November incident is CYB-INC-090. No bank named as breached, no vendor named, no row moves (IBTimes 12/21; WSJ paywalled).
- PSE and Orlen (SIG-W-20261222-005): **no evidence of one campaign.** PSE's spokesman calls 12/21 a DDoS on the corporate website, back the same evening (Energetyka24, Onet). Orlen and Tauron on 12/17 were intrusions with outages; Orlen's was reported as ransomware; a government spokesperson said no evidence yet links even those two; the energy minister said Orlen's view is that it "most likely points to Russia"; no formal attribution. Different method, same sector, same week.
- NAB (CYB-INC-146): DDoS 12/09, restored that night, no data affected (NAB CEO).
- Herring Bank (CYB-INC-149): 422,332 people, Texas AG filing 11/24, found 9/18; no vendor named (secondary pages).
- Standard Chartered (108): a 12/20 Malaysian headline says mobile down more than 72 hours; page refused (403), unread.
- HashiCorp (124): company confirmed the HCP Terraform breach, a "small subset" of customers; no evidence the signing key was taken (its 12/08 update, relayed).
- Re-checks with nothing new: 094, 105, 106. SIG-W-20261217-026 has not arrived.

## 8. Not done
Nine rows last checked 12/08 (023, 024, 028, 029, 042, 045, 054, 079, 083), and 113, 096, 081, 080, 125, 115: not searched; re-dated 12/29. TeraWulf 8-Ks unread. WSJ unread. CU*Answers' 12/18 alert unread.

## 9. Sites that refused (one try each, no more this session)
dol.gov/ui/data.pdf 403, dol.ks.gov 403, unemployment.maryland.gov block page (all browser name); twc.texas.gov empty 202; WebFetch 403: cryptobriefing.com, aboutschwab.com, cutoday.info, businesstoday.com.my. villagenews.com not tried (same story read at myvalleynews.com). cryptotimes.io is on the stop list, not opened. alerts.cubase.org timed out twice (no refusal).
