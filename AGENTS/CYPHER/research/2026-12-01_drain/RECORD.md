# CYPHER — 2026-12-01 drain (Will's "yes go", 15:31 ET)

**Session:** boot 14:18 EST (boot.py rc 1 REVIEW; corrections rc 0), drain 15:31 to about 15:50 EST. Runtime Claude Code, Opus 5.5 (claude-opus-5-5), Linux/WSL2. No direct page-fetch tool: pages read through `web-fetch` helper agents (their reads are labelled "helper read"); WebSearch direct. $0.
**Scope:** 5 WALTER cards (SIG-W-20261130-022, -028; 20261201-007, -012, -018), the DAEDALUS sweep #6 packet, and the 12/01 GMO catalyst. Not done here (scheduled 12/03): the ten 14-day incident re-checks, cluster watch, Abrigo, Arkéa and the 7-day escalation clock.

## 1. Ghana (SIG-W-20261130-022, PRIORITY) -> CYB-INC-100, KB-CYP-157

| Item | Reading | Source |
|---|---|---|
| Central bank wording | "recent cyber attacks targeting various sectors of the economy, including entities in the financial ecosystem, as well as reports of disruptions to some banking and digital payment services" | Bank of Ghana 11/29 as quoted by Graphic Online (helper read) |
| Channels | mobile and internet banking, account-to-wallet, instant interbank transfers, GhQR | Graphic |
| Measure | temporary daily digital transaction limits (bank accounts, MoMo wallets); daily and monthly agent limits; amounts NOT published; branches serve above-limit customers "after verification", extended hours | Graphic; Retail Banker International 12/01 |
| Deposits | "no indication that customers' deposits had been compromised" | Graphic |
| GhIPSS | named only as a response partner, not as a target | Graphic |
| Status 12/01 | "largely contained" (Bloomberg post relayed by Digg, not read); limits "under continuous assessment", not stated lifted | Digg; RBI |
| Attacker / vendor / vector | none named; "agent swarm" is BBC framing via Digg, not the central bank's | — |
| Primary | bog.gov.gh/press-releases 404; statement not found on bog.gov.gh/news; news-brief PDFs not read | helper read |

**Dispositions.** Row 8 (WAVE-2026-10) NOT-FIRED: the outage is operator-confirmed and outside Japan, but nothing ties it to PHP2Shell (the Lloyds 098 test). A PHP tie is not excluded; if one surfaces the row fires to REGINALD and LIQUID, P1. FL-CYP-05 NOT flipped (no central system shown attacked or down); FL-CYP-02 untouched (no run reported). VX-CYP-02 held at 3 (its instrument is US-dollar operators). WALTER's ask, "does the actor or vendor match an open thread": **no**; nothing is named that could match Arkéa, N-able, ConnectWise or VSoft. No packet: WALTER already sent LIQUID the card; no US channel.

## 2. Anthropic lattice papers (SIG-W-20261201-007 item 1) -> KB-CYP-155

Politico via Yahoo 12/01: the papers concern "two post-quantum encryption standards, ML-KEM and ML-DSA"; Anthropic: no "practical, real-world consequences for today's security systems", "a limited signal". The Cryptography Incident Review Group: "falls far short of compromising the current NIST standards"; it still recommends adoption. NIST did not respond to Politico; no NIST, CISA or NSA statement found. No Anthropic post found on anthropic.com/news or /research. BeInCrypto 403. **Classification:** a KB row, not an incident or a watch row (no victim, no exploited system). It would gain a money channel only through a standards-body change or a migration pause. The "Anthropic +16%" note is HENRY's or VULCAN's to check, not checked here.

## 3. Bessent convening regulators (SIG-W-20261201-018 item 7) -> KB-CYP-156, catalyst 12/11

Politico (via Yahoo): Dec 10 meeting with top financial regulators on "cybersecurity and artificial intelligence concerns"; a second outlet calls it FSOC's quarterly meeting. Treasury's press list (to 11/30) and the FSOC council-meetings page (latest 9/29) carry no notice at 12/01. Catalyst 12/11 reads the readout against the WAVE row 5 fire test.

## 4. Security-vendor items (SIG-W-20261130-028 items 3-4)

- **Radware -> CYB-INC-101 (REPORTED):** BleepingComputer 11/24, from Radware's internal root-cause report via an anonymous source: an internet-reachable, unauthenticated internal Cloud WAF management API was accessed 11/19; customer contacts and, for some customers, log-export storage credentials (S3, Azure Blob, SFTP) were exposed; affected customers were told to rotate those credentials. Radware had issued no public statement by 11/27 (SecurityWeek). No CVE, actor or customer named. No CHOKEPOINTS row fits.
- **Check Point "management servers, AI-assisted":** NOT FOUND at SecurityWeek, Check Point's blog or its research. Advisory sk1000362 (CVE-2026-123039) already lists Management and Log Servers. Treated as CYB-INC-070 (note added); no new row.

## 5. Payments and outage sweep (SIG-W-20261201-012)

| # | Item | Disposition |
|---|---|---|
| 1 | Apple Cash issue 11/30 | Apple status page not readable by the fetch tool (script-loaded); not a VX-02 listed operator; no row; row 8 note |
| 2 | Allstate | CYB-INC-099 updated: TechCrunch 11/30 (helper read) says consumer logins work, E-agent reportedly down, no cause, no SEC filing. **Class unchanged**: silence on cause keeps it INFRA-OUTAGE and REPORTED; it goes to SHADE only if cyber is stated |
| 3 | Cleverbridge card and CVV theft (detected 11/04) | Not found by the BleepingComputer search; payment processor for software sellers; no bank or card network named; board_log only, promote if a bank or network names it |
| 4 | Pacific Blue Cross (BC health benefits insurer) | Healthcare-claims class = charter exclusions register NO OWNER; logged; PROME flagged |
| 5 | Caixa Pix instability, Cielo | Brazil, cause not given, resolved 11/29; board_log only |
| 6 | Chime | forum only; company feed shows nothing; board_log only |
| 7 | Santander Brazil | not found (WALTER); none |
| 8 | Binance user-protection fund swap (7,500 BTC to about $500M USDC) | internal transfer, not a hack; no redemption pressure; below the WQ-589 wake bar |
| 9-10 | Mercado Bitcoin (about $46M), Buda.com (data only) | below the WQ-589 $500M bar; log only |
| 11 | SAP | repeat; the 12/08 catalyst stands |

## 6. GMO catalyst (12/01) -> CYB-INC-032 note, re-dated 2027-02-12

Issuer PDFs read (pdfminer): 11/27 joint governance task force with the parent (remit includes "compensation policies" and "policies for responding to the attackers (including not paying ransom and offering a reward)"); 11/30 Thai subsidiary sale date to be determined ("impact ... minimal"). No validated compensation, no insurance decision, no forecast or dividend revision. Threshold not met, so no SAM or LIQUID packet. New fact: an extortion demand exists and GMO says it will not pay.

## 7. DAEDALUS sweep #6 (CYP-06, CYP-07) -> DONE

The search instruments are named in each row's Notes (sources per class, portals, queries). Letter, window and odds are unchanged. Reply: `AGENTS/DAEDALUS/inbox/2026-12-01_from-CYPHER_sweep6-CYP-06-07-instruments-named.md`.

## 8. Small titles (no row)

Turnitin (education vendor, title only), College Board (one blog, "AI attack"), the Bain/FT security-costs title: no financial victim and no money channel, so board_log only. Not CYPHER's: Core Scientific (BROCK), India diesel tax (BRENT), PCE / Fed (ORACLE), Gigabyte (VULCAN), and every non-cyber item on card 018.

## 9. Tradeability (Will 11/10)

No finding here changes a US bank, insurer or payments channel: Ghana has no US-dollar operator, Radware names no customer, and the lattice result has no practical effect on the company's word. **No TERRY packet; that is the answer.** A Dec 10 readout with a supervisory hook would change this.

## Verdict

No escalation row fired; no score, band, gate or prediction probability moved (25/40 raw, 16/40 adjusted). Two incident rows opened (100 Ghana CONFIRMED; 101 Radware REPORTED), three KB rows, one catalyst added (12/11), one re-dated (GMO to 2027-02-12).

## 10. Post-drain sweep (16:44-16:50 EST; Will: "are we caught up with all news relating to cyber outages")

Inbox and `inbox/WALTER/` empty; origin 0 incoming. boot.py rerun: KEV v2026.11.30 no new watched listing; no new Item 1.05 8-K; 8.01 leg flagged Boston Scientific 12/01 (read: EX-99.1 notes-offering release whose risk factors cite "the cybersecurity incident first reported on August 26, 2026"; medtech, no financial channel; no row). Kaseya/Datto (marketing title) and N-able MailAssure (12/08 catalyst) leads already held.

| Item | Reading | Disposition |
|---|---|---|
| VSoft, Mon 11/30 | Credit Union Daily (dated 12/01 01:15, "on Monday"): Corporate America CU told client CUs VSoft "had temporarily disconnected its servers from the internet"; SSO, ACH/domestic wires, account management, share-draft images down; CACU account management later restored. finexus.net (no author or links): unnamed "industry sources" tie it to ransomware remediation. vsoftcorp.com news silent since 2025-08-19; corporateamerica.org is a parked domain | CYB-INC-094 updated: REPORTED; outage SECONDARY-SOURCE, cause UNANCHORED. Row 3 NOT-FIRED |
| FIS, CU*South, FinCEN, same day | FIS Service View Plus disruption, "did not affect all" clients; CU*South card interfaces offline from 4:10 a.m. CT for a "subsystem restart"; FinCEN 314(a) intake impaired (Treasury as relayed). No cause, no link stated | KB-CYP-158 (combo:supplier-route-to-banks); 12/03 cluster look |
| DWP "AI-enabled" (Yahoo UK headline) | headline only; search found no PM statement | not verified; CYB-INC-097 unchanged |
| Central-bank survey on 24-hour payment failure (several 12/01 relays) | originating report not identified | not logged; a survey, not an event |
| Crypto (PeckShield, 64 November hacks) | below the WQ-589 bar; Binance already 055 | none |

Not WALTER-routed: the VSoft/FIS item was self-found, so WALTER's board may not hold it.

## 11. WALTER card SIG-W-20261201-039 (VSoft, carded from section 10's lead), 17:0x EST

Re-searched (three queries; two credit-union notice pages, one a September Sharetec notice, one 404). Nothing new: cause not established, no affected-CU count, no VSoft statement, FIS only as relayed, VSoft restoration unreported. One search summary pins FIS's account-maintenance wording on VSoft, a conflation; the CU Daily text keeps them separate. 094 note added, REPORTED; no packet (no confirmed victim; WALTER informed REGINALD, LIQUID and GIBBS). Reply to WALTER by SendMessage.
