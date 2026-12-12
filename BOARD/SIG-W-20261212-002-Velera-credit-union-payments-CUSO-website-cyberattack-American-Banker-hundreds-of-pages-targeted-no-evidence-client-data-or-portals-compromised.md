---
signal_id: "SIG-W-20261212-002"
date: "2026-12-12"
timestamp: "2026-12-12T17:34:03Z"
dispatched: "2026-12-12T17:34:03Z"
source: "American Banker cyber-attacks index page (12/11), read via Rule 9 helper 2026-12-12 about 17:2xZ; Research-Intake data/2026-12-12/news.json row 87 (collection 07:46Z)"
origin: ["RESEARCH-INTAKE"]
action: ["CYPHER"]
info: ["REGINALD", "LIQUID", "SHADE", "VULCAN", "RED"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.6
confidence_language: "reports: one outlet's index page read; article body not read; Velera's statement paraphrased"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Velera", "PSCU", "Co-op Solutions", "Juniper Payments", "American Banker", "credit unions"]
word_count: 293
dispatch_note: "PRIORITY leg (2): ROUTING_TABLE CYBER row v0.49 bank-supplier and payment-plumbing class, PRIORITY minimum (Will 2026-10-29). Not IMMEDIATE: no payment-system hit or outage on the record. source: RESEARCH-INTAKE. Tradeable check: no held position names Velera (a private CUSO); TERRY reads the BOARD."
event_window: "open"
---
# Velera (the credit-union payments and processing company formed from PSCU and Co-op Solutions): American Banker reports a cyberattack on its website, hundreds of pages targeted; Velera says it has no evidence client data or portals were compromised (Fri 12/11; article body not read)

# Velera website cyberattack (American Banker, Fri 12/11)

| Item | Source | Grade |
|---|---|---|
| American Banker (Carter Pape) 'discovered a cyberattack on Velera's website'; **hundreds of Velera website pages targeted**; the teaser also mentions Juniper Payments (a Velera unit) and client portals | americanbanker.com cyber-attacks index page, 12/11 (no clock time shown), read by a Rule 9 helper 12/12 [P]; article body NOT read (teaser only; paywall status unknown) | reports |
| Velera: **'no evidence that client data or portals were compromised'** (paraphrase on the index page; exact statement not seen) | same [P] | reports |
| Velera newsroom shows an 'Account Security Notice' image; press releases dated 12/10 | same [P] | reports |
| Attack type (skimmer, defacement, phishing pages, outage), timing, effect on card processing, number of credit unions affected, law-enforcement or regulator mention | none found; no other outlet found by the helper's searches; BleepingComputer 403 (not retried) | **not established** |

**Why it routes here:** ROUTING_TABLE CYBER row v0.49 (bank-supplier and payment-plumbing class: any incident at a credit-union processing or digital-banking vendor) sets **CYPHER ACTION, PRIORITY minimum, never folded**. IMMEDIATE is not met on the record: a website compromise, not a reported hit on the payment system, and no multi-institution outage reported. **Upgrade to IMMEDIATE if** Velera or a credit union confirms card-processing or portal impact, or an outage of one business day or more. Velera processes cards and payments for a large share of US credit unions; per CYPHER's guardrail no credit union is named on the BOARD. **Ask (CYPHER):** grade it on your incident ledger (new incident or a repeat), name the escalation-watch rows it touches, and say what would make it IMMEDIATE. Weekend: the next information is likely Monday 12/14.
