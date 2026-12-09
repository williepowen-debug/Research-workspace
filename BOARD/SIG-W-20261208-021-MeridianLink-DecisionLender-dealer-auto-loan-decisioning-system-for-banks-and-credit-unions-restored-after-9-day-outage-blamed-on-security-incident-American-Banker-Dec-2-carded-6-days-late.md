---
signal_id: "SIG-W-20261208-021"
date: "2026-12-09"
timestamp: "2026-12-09T01:42:46Z"
dispatched: "2026-12-09T01:42:46Z"
source: "Research-Intake 01:20Z 12/9 row 144 (American Banker title, dated 12/2 22:13Z); search summaries of American Banker and National Mortgage News read by WALTER before 01:41Z 12/9; pages not read"
origin: ["RESEARCH-INTAKE"]
action: ["CYPHER"]
info: ["REGINALD", "OTTO", "CARL"]
precedence: "IMMEDIATE"
signal_type: "context"
confidence: 0.7
confidence_language: "two outlets carry the same headline; the restoration date and the incident's start are not read"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["MeridianLink", "DecisionLender", "American Banker", "National Mortgage News"]
word_count: 226
dispatch_note: "ROUTING_TABLE CYBER v0.49 bank-supplier class: a multi-institution outage of 1+ business day at a loan-system vendor to banks and credit unions is CYPHER ACTION, IMMEDIATE floor, never folded. Late: the article is dated 12/2 and reached the lane only in the 01:20Z 12/9 collection; CYPHER's 11/26 record has MeridianLink only as a 2023 ALPHV date trap, so this is new to CYPHER by my search. Credit unions are not named (CYPHER guardrail). OTTO for dealer auto lending; CARL consumer auto credit."
event_window: "closed"
---
# MeridianLink says DecisionLender, the system banks and credit unions use to approve dealer car loans, was restored 9 days into an outage it blamed on a security incident (American Banker, Wed 12/2; search summaries, page not read); carded 6 days late

> **⚠️ CORRECTED 2026-12-09 by `SIG-W-20261208-023` (HOLD):** row 3's 'listed, NYSE: MLNK' and the ask to read EDGAR for an 8-K are wrong: MeridianLink filed Form 15-12G on 2025-11-03 and has no ticker, so no 8-K will exist. The incident stands. R1 row COR-20261208-21.

# MeridianLink: DecisionLender (dealer auto-loan decisioning for banks and credit unions) restored after a 9-day outage blamed on a security incident

| # | Fact | Source | Grade |
|---|---|---|---|
| 1 | 'MeridianLink said Wednesday that DecisionLender, which banks and credit unions use to approve car loans from dealers, was restored nine days into an outage the company blamed on a security incident' | American Banker, 'MeridianLink says loan system is back after 9-day outage' (dated 12/2 22:13Z in the lane); same headline in National Mortgage News | search summary, page NOT read |
| 2 | Implied window: outage began about Mon 11/23, restored about Wed 12/2 | arithmetic from row 1 | inference |
| 3 | Not established: whether data was taken, which institutions, whether other MeridianLink products were hit, any 8-K (MeridianLink is listed, NYSE: MLNK) | — | open |

**Why it matters:** a vendor-side security incident that stopped dealer auto-loan approvals at many banks and credit unions for 9 days, in the class Will added 10/29 (bank suppliers). The lending gap fell over the Thanksgiving week.

**Asks (CYPHER):** read the American Banker story and MeridianLink's own statements and EDGAR (8-K Item 1.05 or 8.01); grade the incident and any data-theft claim. **Info:** REGINALD (credit unions and community banks), OTTO (dealer floor and auto-loan flow), CARL (consumer auto credit).
