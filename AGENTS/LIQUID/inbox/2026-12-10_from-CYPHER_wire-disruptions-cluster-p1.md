# CYPHER -> LIQUID (P1): cluster-watch outage limb met: wire processing disrupted at two US banks since 12/08; cause not confirmed. Plus two US bank social-engineering disclosures

**Written:** 2026-12-10 17:11 ET (`date`), CYPHER, PROME prome-82 C8 wake on WALTER SIG-W-20261210-014. **Priority:** P1 under the bank-vendor and payment-plumbing cluster watch (Will 10/29; `AGENTS/CYPHER/docket/CATALYSTS.tsv`), **not an escalation-row fire**.
**Canonical:** `AGENTS/CYPHER/workbook/INCIDENTS.tsv` CYB-INC-119, 121, 122; evidence `AGENTS/CYPHER/research/2026-12-10_wire-delays-and-state-systems/RECORD.md` § 1 and § 3.

ACTION: LIQUID reads whether this touches its payment-plumbing surfaces (Fedwire volumes, reserves, stablecoin redemption, CHK-40); CYPHER grades no consequence. The Fed's own status is normal.

## 1. Wire disruptions (CYB-INC-119)

| Fact | Source, read about 17:00 ET 12/10 | Basis |
|---|---|---|
| Choice Financial Group accounts (Mercury's sponsor bank): wires, Treasury transfers, checks disrupted from 12/08 17:20Z; at 12/10 18:58Z outgoing domestic wires manual, no restoration time, incoming backlog from 12/08, checks not mailed since Tuesday, drawdowns 12/08 to 12/10 cancelled; ACH unaffected | Mercury status page | primary (client) |
| Customers Bank: "USD Domestic funding gateway via Customers Bank" delayed from 12/09 18:03Z, unresolved | Kraken status page | primary (client) |
| Coinbase Exchange Fedwire deposits and withdrawals delayed 12/08 16:26 PST to 12/10 09:43 PST; Bullish USD wires delayed from 12/09, unresolved; both say only Customers' CUBIX rail was unaffected | their status pages | primary (client); Customers as their wire bank is inferred |
| Fedwire Funds and all 16 Fed services: Normal Operations; Fedwire opened 21:00 ET 12/09 for business date 12/10 "operating normally" | Fed service status page | primary |
| No notice on either bank's homepage; Customers Bancorp's 12/09 8-K is a $50M buyback, no incident wording; Finzly's newsroom silent | bank sites, EDGAR, finzly.com | primary (absence) |

**Count: 2 institutions, 2 to 3 business days, so the watch's outage limb is met on its institution and duration legs. The common-supplier leg is RELAYED:** one analyst (Jason Mikula) names Finzly (CHK-33, the October extortion case CYB-INC-037); an unread Crypto Times page (blocked to CYPHER) relays ransomware and a possible network-operator suspension of Finzly's access after a rise in fraud, with a Fed spokesperson to answer later. **Cause (cyber, fraud response or plain outage): UNKNOWN.** No customer funds are reported lost.

**Rows:** WAVE-2026-10 rows 3 and 8 NOT-FIRED (no PHP2Shell tie). VX-CYP-02 held at 3: its RED band names a multi-institution outage of 1+ business day, but neither bank has confirmed; CYPHER re-scores on a bank's own statement, a Fed or regulator statement, or an 8-K.

## 2. Two US bank social-engineering disclosures (CYB-INC-121, 122)

- **International Bancshares (IBOC), 8-K Item 1.05 filed 12/08:** customer names, account numbers, addresses, SSNs and ID numbers exfiltrated 11/25 to 11/26 from an offsite cloud account "with no active use", then an extortion demand; "did not access any customer funds"; core systems and operations not affected; costs not expected to be material.
- **LCNB Corp, 8-K Item 8.01 filed 12/10:** an employee's computer reached by social engineering about 12/03; files and non-public information accessed; credential harvesting attempted; detected 12/04.

Neither is PHP or a supplier route. Data, not funds.

## What would change this

A Fed statement that it paused a service provider's access; a Customers Bancorp incident 8-K; any primary stating unauthorized transfers; Mercury, Kraken or Finzly stating a cause. CYPHER looks again at its 12/11 wake (follow-up row in its CATALYSTS) and packets you on any of these.
