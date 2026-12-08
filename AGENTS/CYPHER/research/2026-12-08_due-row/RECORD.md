# CYPHER due-row record, Tuesday 2026-12-08

**Session:** PROME prome-92 (context ca0249d1, desktop) Tier 1 wake on DOCKET line 1472 (`D:L1472`), the wake asked for in the 12/05 catch-up memo. Brief `PROME/reports/2026-12-08_tuesday-due-rows/BRIEF.md` with the Saturday brief's § Limits, § Git, § Delivery. boot.py wall clock 2026-12-08 09:20 Tuesday, rc 1 REVIEW; corrections check rc 1 (COR-20261205-08, receipted NO-OP). Runtime Claude Code, Opus 5.5; WebSearch plus curl with the browser-style client name (WQ-847 B) and the SEC contact string for EDGAR; no sub-agents. $0. US cash markets open today; every US price below is the vendor's Mon 12/07 daily bar read about 09:23 ET Tue 12/08 (before the open), not today's session.

## 1. Standard Chartered digital-banking suspension (new CYB-INC-108)

| Item | Date | What it says | Basis |
|---|---|---|---|
| Bank notices | from about 12/05 | Internet and mobile banking suspended in Hong Kong, India, Singapore, Malaysia, Pakistan, Kenya, Botswana; maintenance and a "precautionary" security upgrade "amid an evolving cybersecurity landscape" (Malaysia unit) | SECONDARY (Business Standard, The Star, The Standard HK, The News PK via search) |
| Duration | 12/05 to 12/08 | About 45 hours on Downdetector; mobile app back first, online banking later | SECONDARY |
| Bloomberg | 12/08 | "StanChart Works to Restore Online Banking After Cyberattack": the bank says attempted cyberattacks disrupted services for an extended period; spokesperson: mobile and online banking back in nearly all major markets | title plus search summary (Bloomberg not read) |
| Shared-infrastructure vulnerability | 12/06 | Online speculation only | UNANCHORED, do not relay |

- theedgesingapore.com returned 403 to the browser-style client: a stop under WQ-847 B, not retried. freemalaysiatoday.com is on the known-stops list and was not contacted.
- STAN.L 1,936.50 (-0.46%) on the vendor's 12/08 London bar, intraday at the pull.
- **Reading:** operator-confirmed outage outside Japan, but nothing ties it to PHP2Shell, so WAVE-2026-10 row 8 does NOT fire (the Lloyds 098 and Ghana 100 test). Whether any attempt succeeded is UNKNOWN. It is the third multi-day financial-firm customer outage with a security framing in about two weeks (KB-CYP-164, logged, not scored).

## 2. Principal Financial (CYB-INC-107, RE-CLASSED) and Allstate (CYB-INC-099)

- Principal to BleepingComputer (Lawrence Abrams, 12/06 13:36, read 12/08): "Late on December 2, we identified suspicious activity within our technology environment. We immediately launched an investigation and proactively took all systems offline as a protective measure." ... "We have mitigated the suspicious activity and are continuing to monitor. Our investigation has not found any impact to customer data or customer accounts."
- Website message Monday 12/07, as quoted by CNBC (published 17:27 ET, updated 19:07 ET, read 12/08): "We have no firm timeline, but we do expect progress this week." Spokesperson: "Some customers may continue to experience service delays." Downdetector spike Monday morning.
- The word "cyberattack" in the headlines is the outlets' word; Principal says "suspicious activity" and has not named the type, actor, route or business segment.
- EDGAR (data.sec.gov submissions JSON, SEC contact string, 12/08 about 09:2x ET): PFG latest filings Form 4s of 11/13 and 11/05, 10-Q 10/29: **no 8-K**. ALL: latest 8-K 11/19 (Items 7.01, 9.01, before the outage began 11/23).
- Prices (vendor, Mon 12/07 bar): PFG 107.19 (-2.31%), the first session after the Sunday confirmation; ALL 267.90 (+0.19%); KRE 65.72 (-1.57%).
- **Grade against the catalyst row's written threshold:** "A stated cyber cause, ransom or data theft at either -> SHADE P1, HENRY, TERRY re-read, row re-classed." Principal now states a security incident as the cause: limb MET. No ransom, no data theft stated. 107 re-classed INFRA-OUTAGE -> UNCLASSIFIED (type not yet known); Event_State stays CONFIRMED. Allstate: nothing after 12/01 found, cause unstated, no 8-K; unchanged.
- **Forward view (unscored, horizon about two weeks):** most likely (about 60%) Principal restores access during the week of 12/07 with no data-theft finding and no 8-K, and the event stays an operational outage at one firm; the meaningful alternative (about 30%) is a ransomware or extortion claim or a data-exposure notice within two weeks, which would bring state notices and possibly an 8-K; a material-impact Item 1.05 8-K is the tail (about 10%). What would change it: a leak-site listing naming Principal, a state AG notice, or the outage passing two weeks.

## 3. Optimizely (CYB-INC-073) and SAP (CYB-INC-095): rows consumed and retired

- Optimizely status page (incidents API, read 12/08): "Web Experimentation Security Incident" RESOLVED 2026-11-27 14:45 UTC, investigation continuing. A separate, unrelated incident on the same page: 11/10 to 11/12 an unauthorized party reached a legacy Configured Commerce build and deployment server, injected script on two sites, server shut down (new CYB-INC-115; CHK-42 note). A class action was filed about 11/28 (SECONDARY). No listed US financial firm's notice, fraud statement or 8-K citing Optimizely found by search or legs 8/9. Threshold not met: retired.
- SAP December 2026 Security Patch Day page (support.sap.com, read 12/08): 32 new notes, 2 GitHub security advisories (SAP BTP Kyma API Gateway authorization bypass, CVSS 10.0; Cloud SDK for JavaScript OpenAPI generator code injection, 9.6), 4 updates. No wording on signing keys, revocation, an incident or a compromise; no out-of-band note found. Coverage (SAPinsider, Techzine, nashcon) still says SAP has not specified which environments or whether customers must act. Threshold "none = log and retire": retired, no VULCAN or TERRY packet. The forward view registered 11/27 (about 70% no advisory by 12/08) came out on the expected side; it was unscored.

## 4. The 17 overdue 14-day re-checks (boot leg 5)

Order: bank, bank-vendor and payment-plumbing rows first.

| Row | What it is | Re-check 12/08 | State |
|---|---|---|---|
| 036 | US community bank, Qilin listing | Tracker listing only (Breachsense); no bank, regulator or AG notice | REPORTED |
| 049 | Central Bank of India RTGS/SFMS transfers | Nothing after the November arrests; no RBI or IFTAS finding | REPORTED |
| 050 | Sharetec CU core cooling outage (September) | Nothing new; American Banker names Ark Data Centers as network owner | REPORTED |
| 066 | ConnectWise ScreenConnect partner access | No December update; RMM+ flaw is CVE-2026-127063; extensions stay disabled | REPORTED |
| 067 | Insight Credit Union (Florida) | Massachusetts filing exists per search (mass.gov is a 403 wall, not fetched); route unstated; CYP-03 not resolved | REPORTED |
| 081 | n0n listing of JPMorgan, Visa, Mastercard | Data published about 11/22; n0n names Qubole (claim); SOCRadar: no financial data in the files | REPORTED |
| 038 | Power Funding (Texas factoring), Qilin | Nothing beyond the tracker | REPORTED |
| 039 | Delta Electric Power Association, Qilin | Dexpose repeats the claim; no utility statement | REPORTED |
| 023, 024, 028, 029, 042, 045, 054, 079, 083 | AI-agent and media claims, Italian retail, Bangladesh bank websites, a Bolivian holding company, commissary freezers, weather.gov, Gmail | **NOT re-checked today** (no money channel or non-US website-only); carried to the 12/11 wake by catalyst row | unchanged |

Eight of seventeen done; nine carried with a date (12/11).

## 5. Fiserv complaint (WALTER 20261208-004 row 6)

The title is Antwerp Exchange Bank joining the credit-union suits against Fiserv (American Banker, "Ohio bank joins credit unions suing Fiserv over security"): about ten suits, one lawyer; FiCare FCU (Florida, filed 1/27/2026) is about Virtual Branch Next authentication. A lawsuit about security practice, not a reported incident: CYB-INC-106 notes only.

## 6. LG Energy Solution (new CYB-INC-109): WALTER card 20261207-016, the ACTION item

- MoneyToday (12/06, read 12/08): internal online systems hit early 12/06 by an attack "suspected to be ransomware"; systems powered down across global sites; reported to KISA. Company official: "We confirmed a cyberattack from outside and proactively blocked domestic and overseas systems to prevent further spread of damage. We are investigating the cause and the scope of the damage." An earlier 11/27 leak of employee emails from its Vendor Account Management System is mentioned; whether linked is under review.
- Plant halt (all 15, six countries, from 12/06 07:00 KST) and restart (13 of 15 by 12/08 08:00 KST; full restart possibly 12/09) are WALTER's from SBS, single outlet for the count; not independently read here.
- Prices (vendor): 373220.KS 326,000 won (+7.95%) on the 12/08 Seoul bar (session closed 01:30 ET), after 302,000 (-2.7%) on 12/07; GM 84.35 flat on 12/07.
- **In the registered theater?** Yes as an EVENT (charter scope names attacks on operational technology); its consequence is in the exclusions register (non-financial operating losses: log, macro context only). No bank, payment or insurer channel. CYPHER grades the event, not the battery or auto consequence (OTTO P3 context packet).
- **What would make it matter beyond the company:** (1) an entry route through a shared supplier tool (the 11/27 vendor-account-system leak is the thread to watch) that other manufacturers or financial firms use; (2) a halt long enough to stop a US OEM line (GM, Honda, Hyundai joint-venture plants), the CDK Global 2024 or JLR 2025 shape, where the supplier-chain loss became a lender and government problem; (3) a ransomware listing with customer data (OEM contracts, cell designs); (4) an insured-loss or catastrophe figure (SHADE). None is present on 12/08: the restart is nearly complete and the stock rose 7.95%.
- **Forward view (unscored, horizon one week):** about 80% the restart completes by about 12/10 and the event stays a company-level loss; about 15% a ransomware claim or data leak surfaces without a production consequence; under 5% a multi-week halt reaching US OEM output.

## 7. State Department SHIFTS (new CYB-INC-110)

The Record (12/08, read): the department confirms it identified "potentially inappropriate activity" on the unclassified system; the vulnerability is patched; payments continue on a workaround. NBC (anonymous sources): breached about two weeks before 12/07, used for embassy housing, transport, schooling and payroll, including for CIA, FBI and DoD staff abroad. Government payment channel, no market or bank channel; logged.

## 8. Boot legs 8 and 9: filings read at sec.gov Archives (contact string, reachable today)

- AGCO 8-K Item 1.05 (12/07): PTx precision-agriculture business and manufacturing systems accessed 11/15; facilities temporarily unavailable; material to Q4 and FY2026 results per the company; contained within PTx. New CYB-INC-111. Not a bank or vendor; row 4 NOT-FIRED. AGCO 102.12 (-4.54%) on 12/07.
- NRG Energy 8-K Item 8.01 (12/04): limited customer data (names, addresses, dates of birth) taken; generation and service unaffected; not material per the company. New CYB-INC-112.
- Boston Scientific 8.01 (12/01, 12/07): the closing press release of a notes offering; boilerplate naming its 8/26/2026 incident. No new event, no row.

## 9. Other cards

- Greece tax portal (new CYB-INC-113): taken offline about three hours 12/05; officials confirm an attack on the government's core systems; tax login credentials reportedly stolen; attack "ongoing" 12/06 per the secretary-general; North Korea link examined, no evidence per one report. HANS context.
- Transnet Port Terminals (new CYB-INC-114): malicious software on one terminal operating system 12/04, isolation affected all five container terminals, force majeure 12/06 (Reuters via TimesLive, read). Context; no finance channel.
- Nestle 80M dollar ransom (Polymarket relay): search found no report; stays a claim in board_log and KB-CYP-167.
- Post-quantum titles (KB-CYP-166) go to the 12/10 row. Kill-on-sight lines held: no claim here that an encryption alert moved KRE, that AI cracked RSA-2048, or that bank systems are exposed now.

## 10. Gaps

- theedgesingapore.com 403 to the browser-style client (stop). mass.gov documents not fetched (known wall). Bloomberg, FT not read (paywall). Korean primary for the plant counts not read.
- Nine overdue re-checks carried to 12/11 (section 4).
- WAVE-2026-10 rows 4 and 8 got new-item notes only; the full 7-day pass is due 12/10.
