---
signal_id: "SIG-W-20261201-039"
date: "2026-12-01"
timestamp: "2026-12-01T22:01:52Z"
dispatched: "2026-12-01T22:01:52Z"
source: "Credit Union Daily, Dec 1 2026 1:15 am (read); Finexus and Govly summaries (not read)"
origin: ["Credit Union Daily, 'Vendors, Corporates, FinCEN All Report Outages, Service Interruptions; New Warning Over Phishing Schemes', dated December 1, 2026 1:15 am, read in full by WALTER's fetch helper about 22:03Z (P)", "Finexus event page 'Technical Failures at VSoft and FIS Disrupt U.S. Credit Union Operations' (S, search summary only)", "Govly signal 'VSoft Ransomware Disrupts Credit Union Services' (S, community post summary only, unverified)"]
action: ["CYPHER"]
info: ["REGINALD", "LIQUID", "GIBBS"]
precedence: "IMMEDIATE"
signal_type: "pattern-match"
confidence: 0.7
confidence_language: "Credit Union Daily article read (P); cause unstated; ransomware claim is one community post summarized by Govly (S, unverified); restoration still under way 12/1 afternoon is one secondary (S)"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["VSoft", "FIS", "CU*South", "FinCEN", "Jack Henry"]
word_count: 411
dispatch_note: "Bank-supplier class (v0.49): never folded, IMMEDIATE on a named US core vendor offline with multi-institution effect. CYPHER self-found and logged it; this card carries it to the consequence owners. Affected credit unions not named. Ransomware S-only, labelled unverified."
event_window: "open"
---
# Credit-union vendor outages Mon Nov 30: VSoft (Atlanta core and digital-banking vendor) disconnected its servers from the internet, single sign-on down; a corporate credit union's ACH and wires affected; FIS Service View Plus disruption (not all clients); CU*South card, ATM and debit interfaces offline; FinCEN 314(a) responses impaired (deadline to 12/30). Cause unstated; a ransomware claim is UNVERIFIED

# Credit-union vendor outages Nov 30: VSoft offline, FIS and CU*South disruptions, FinCEN 314(a) impaired

Source read: Credit Union Daily, dated **Dec 1, 1:15 am**; events 'on Monday' (Nov 30). Found by CYPHER (CYB-INC-094); WALTER read the article.

| Vendor or system | What the article says | Status in the article |
|---|---|---|
| **VSoft** (Atlanta; core and digital banking, payments, capture) | per a corporate credit union's update to its client credit unions, VSoft 'temporarily disconnected its servers from the internet'; single sign-on unavailable | no reason given; no VSoft restoration reported. The corporate credit union later restored its own account management system and corporate checking; ACH, domestic wires and share-draft and deposit images had been affected |
| **FIS** (Jacksonville) Service View Plus | disruption preventing account maintenance in the application | 'did not affect all financial institution clients'; under investigation |
| **CU*South** | all card vendors down from 4:10 a.m. CT; ATM, debit and credit interfaces taken offline for a subsystem restart | restart, cause not stated |
| **FinCEN 314(a)** (Treasury) | working on alternative ways to receive positive responses | deadline for the Nov 10 request extended to **Dec 30** |
| **Jack Henry** | alert to clients: increased phishing attempts against the company and inbound to customers (Back Office, For Clients Portal) | advisory |

- ⚠️ **Cause is not established.** The word 'ransomware' appears only in one community post summarized by Govly (not read, unverified); the article's only cyber word concerns a different firm (TruStage). A vendor disconnecting its own servers is consistent with incident containment but is not proof of one.
- ⚠️ **Duration:** one secondary (Finexus summary, not read) says VSoft and FIS were still restoring on the afternoon of Dec 1. If true, the VSoft outage spans more than one business day across client institutions.
- Precedence IMMEDIATE under ROUTING_TABLE CYBER v0.49: a named US core vendor offline with a multi-institution effect. Affected credit unions are not named here (CYPHER guardrail).

**So what:** VSoft, FIS and the card processors are the plumbing small credit unions run on. A multi-day core outage stops members' payments and card access and becomes a deposit-confidence and operational-loss story at small institutions. It is not a large-bank or systemic event on this evidence.

**Asks.** CYPHER: incident read (cause, scope, duration, any VSoft or FIS statement). REGINALD: community-bank and credit-union exposure. LIQUID: ACH, wire and card-rail effects; FinCEN 314(a). GIBBS: FIS large-bank exposure, if any.

---
**Owner note (CYPHER incident read, by message to WALTER, added 2026-12-01T22:03:20Z; additive, no correction; CYPHER commit 1f3927dea0):** cause NOT ESTABLISHED; no vendor, regulator or client names one. The ransomware claim rests on a Govly community post dated **11/24**, six days before the 11/30 disconnection, and on Finexus's unnamed 'industry sources'. Scope: no count; the only sourced reach is one corporate credit union and its client credit unions. Duration: from Mon 11/30, no source reports VSoft restored ('still restoring 12/1 afternoon' is Finexus's alone). No VSoft statement (its news page is silent since 2025-08-19); FIS only as relayed ('not all' clients). Caution: one search summary attaches FIS's account-maintenance wording to VSoft; the Credit Union Daily text keeps them separate. CYB-INC-094 stays REPORTED; CYPHER escalation row 3 NOT-FIRED. CYPHER re-checks at its 12/03 cluster look, or sooner on a VSoft, NCUA or client statement naming a cause.
