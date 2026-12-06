# CYPHER catch-up record, Saturday 2026-12-05

**Session:** PROME prome-ba (session 6b63fab7) wake on Will's word 2026-12-05 21:36 ET, "Okay lets get the system caught up as of Saturday night". Brief `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`. boot.py 21:50 ET (copied wall clock), rc 1 REVIEW. Runtime Claude Code, Opus 5.5; WebSearch plus curl with the browser-style client name (WQ-847 B); no sub-agents (brief). $0. US cash markets last traded Fri 12/04; prices below are vendor bars from `FORGE/tools/market-data/fetch.py`, read 21:52 ET Sat 12/05, not exchange settles.

## 1. Post-quantum event (CYB-INC-102), what was published 12/03 to 12/05

| Item | Date | What it says | Basis |
|---|---|---|---|
| Joint statement, eight firms (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) | 12/02 | Back the US guidance; urge moving to NIST post-quantum standards "as soon as possible"; no statement about the nature or timing of a threat | WALTER card 20261203-014 (helper read at anthropic.com, P) |
| Cloudflare | 12/03 | Full post-quantum deadline moved 2029 to 2027; CEO post: "we were briefed on something ... it's a big deal"; later, per Reuters-syndicated copy, "We're not doomed, the researchers have been responsible" | card 014 (P for the blog and his own post); search summary for the later line (S) |
| FT, via Reuters syndication and Newsquawk | 12/03 to 12/04 | The disclosures came from OpenAI and Anthropic and did NOT affect RSA (RSA-2048 not broken), on two unnamed people | SECONDARY-SOURCE (FT page not read; anonymous sourcing) |
| Reuters (as summarised) | 12/03 | Could not reconcile the joint statement's "not immediate" with the NSA's "significant" | S |
| NYT claim: NSA asked OpenAI and Anthropic to pause cryptographic research | 12/03 post | Not found at the NYT by WALTER or by this session's search; one aggregator headline repeats "reportedly" | UNANCHORED, do not relay as fact |
| Coinbase "Code Red" | 12/03 | Sprint to end-2026 to harden custody; Armstrong: "no immediate threat" | card 021 (crypto.news, cryptobriefing, P); memo image not read |
| Dormant early bitcoin moving | 12/03 | Outlets disagree: 4 wallets x 50 BTC, or 13 addresses x 50 BTC, plus one 800 BTC wallet; a 12/04 post says 95 addresses, 4,750 BTC. No source ties any move to quantum knowledge | SECONDARY, counts conflict; carry all, pick none |
| FT titles | 12/04 and 12/05 | "Bitcoin plunges below $50,000 on fears AI could crack its security"; "Anthropic and OpenAI systems vulnerable to Chinese state hackers"; "OpenAI and Anthropic accelerate plans to overhaul encryption systems" | titles only |
| Regulators | to 12/05 | No OCC, Fed, FDIC, FFIEC or FS-ISAC post-quantum deadline or cost found. UK watchdog "urges banks to prepare" (Reuters title 12/01); Spain and Portugal "eye quantum-proof encryption to protect payments" (title 12/03); "Banks brace for multibillion-dollar bill to accelerate cyber security overhaul" (title 12/03, outlet not given) | titles; one extended search (S) |

Prices (vendor, Fri 12/04 last trade unless marked): KRE 66.77 (-0.37% on 12/04); COIN 91.32 (-6.22%); PFG 109.73 (+0.26%); BTC-USD 43,772 on the vendor's 2026-12-06 UTC bar read 21:52 ET Sat (crypto trades through the weekend; about -25.6% against the 12/02 bar of 58,868 carried on card 021).

**Reading.** Nothing published since 12/03 meets the IMMEDIATE row: no named practical break of a classical algorithm or deployed protocol, no theft or fraud attributed to a cryptographic weakness, no regulator or FS-ISAC deadline, no bank or core-vendor 8-K naming exposure. The best-sourced new fact points AWAY from a break of the keys banks use (FT, anonymous: RSA not affected). What grew is the response: industry migration pushes and a crypto-market fall that continued through Saturday. CYB-INC-102 stays DISCLOSED; no escalation wave opened.

**Forward view (unscored, horizon to the 12/10 look):** most likely (about 85%) more migration announcements and no named classical break; the meaningful alternative (about 10%) is a second disclosure naming an algorithm or a deployed protocol; a theft attributed to it is the tail (under 5%). What would change it: any lab, agency or vendor naming a scheme; a regulator putting a date or a cost on bank migration.

## 2. Principal Financial Group outage (new CYB-INC-107)

- Company notice as quoted by KCCI (12/04 12:16 PM CST, read by this session): "We are currently experiencing a system disruption impacting Principal.com, online customer portals, our call centers, and other platforms you may use to connect with us. We are working to resolve this disruption". KCCI got no reply. WALTER's helper read the banner at the company 12/05 (card 20261205-007).
- Still down Saturday 12/05 (several outlets, S). Start Thu 12/03 by user reports or Fri 12/04 by the notice: unresolved. No cause stated; no source read uses cyber, hack or ransomware; no 8-K (WALTER EDGAR read 12/05 22:58Z; boot leg 8 none since 11/28).
- PFG closed Fri 12/04 at 109.73 (+0.26%, vendor): no price reaction on the first notice day.
- neowin.net served a bot challenge: stop, not retried. businessrecord.com body did not render.
- Class INFRA-OUTAGE, Event_State CONFIRMED (outage, company's own notice), cause UNSTATED. Same shape as Allstate (099): a multi-day customer-system outage at a large US insurer with no cause stated. Two in two weeks is logged, not scored.

## 3. Other cards and leads

- BRED (104): no bank update found after 12/03 (search 12/05, French). One site says under 3% of customers' data; unsourced. Restoration UNKNOWN.
- Allstate (099): partial restoration (regular login back by 11/28 per ConsumerAffairs); Claims Journal 12/03 still describes disruption to email, phones, payments, quoting, claims over the past week; cause unstated; no 8-K. Due 12/04 check consumed late here.
- DWP (097): BBC title 12/04 "State pension and child maintenance sites back online after cyber-attack" (title only).
- N-able "4EverAble2Shell" (leg 10 lead dated 12/04): the coverage is the 11/12 to 11/13 events already in CYB-INC-065 (PoC 11/12, exploitation hours later, Monero miners); the 12/04 feed date is a re-index. N-able has since shipped Hotfix 3 (17 critical fixes, S). No new event.
- ConnectWise Cloud Backup "2,250 tenants" (shattered.io 11/29, leg 10): the October CYB-INC-018 event as summarised by a blog; no new ConnectWise statement read. Logged.
- Boot leg 9: NRG Energy 8-K Item 8.01 (12/04) and Boston Scientific 8-K 8.01/9.01 "closing press release" (12/01). Listed at EDGAR full-text search; the documents returned 403 at sec.gov Archives with the declared client string: not retried, unread. Neither is a bank or a financial vendor. Carried to 12/08.
- Claims kept as claims (board_log notes only): TSA outage "reportedly" (two posts 12/03); DoorDash customer data stolen (post citing CBC); refrigeration attack "spread to the UK" (post; CYB-INC-061 holds the European wave); American Bar Association AI-powered attack (BleepingComputer title); easyDNS AWS keys exposed (Channel Insider title); Greece tax site offline over a cyber attack (BBC title 12/05); "Vendors, Corporates, FinCEN All Report Outages" (Credit Union Daily title 12/04, no institution named in the title; not found by search).

## 4. DOCKET rows

- **L1360 (12/11, CYPHER):** PENDING, armed. The Treasury or FSOC meeting on cyber and AI is reported for 12/10 on one source (Politico). On 12/11 CYPHER reads home.treasury.gov press releases and the FSOC meetings page. A readout reporting compromise at regulated entities, setting a deadline or a reporting duty is the WAVE-2026-10 row 5 test and a P1 to REGINALD. Given this week, a post-quantum migration deadline for banks is the most consequential thing such a readout could carry; that would also meet the 12/10 post-quantum row's IMMEDIATE limb and KREW's lasting-reprice limb. A readout with no deadline, or no readout, is logged to KB-CYP-156 and re-dated by the desk's rule.
- **L1396 (12/17, R0):** awareness; nothing to do before 12/17.
- **L1425 (12/10, KREW):** see the memo; CYPHER's record holds titles only that bear on it (UK watchdog 12/01, Spain and Portugal 12/03, "Banks brace for multibillion-dollar bill" 12/03), none of them a vendor, regulator or FS-ISAC statement putting a cost or a deadline on US banks.
