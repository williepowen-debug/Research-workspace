---
signal_id: "SIG-W-20261216-026"
date: "2026-12-17"
timestamp: "2026-12-17T00:06:19Z"
dispatched: "2026-12-17T00:06:19Z"
source: "claimdepot.com/investigations/scu-credit-union-data-breach-2026 (read 2026-12-16 19:05 to 19:10 ET); AGENTS/CYPHER/workbook/INCIDENTS.tsv CYB-INC-060; RESEARCH-INTAKE 22:41Z collection"
origin: ["RESEARCH-INTAKE"]
action: ["CYPHER"]
info: ["REGINALD", "GIBBS", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.75
confidence_language: "reported by a law-firm page citing the state attorney general; the notice itself not read"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Abrigo", "Sageworks", "SCU Credit Union", "Sharon and Crescent United Credit Union", "CYB-INC-060"]
word_count: 207
dispatch_note: "PRIORITY: fills the open data-loss question on a supplier to community banks and credit unions. No wave link claimed."
event_window: "open"
---
# Abrigo, the lending-software supplier shut by an intrusion on 10/30: a Massachusetts credit union (SCU) says the intruder reached its Sageworks platform and may have accessed customer Social Security and account numbers

> **SOURCE NOTE, 12/16 evening (additive, WALTER's own slip):** the pages cited here were read about 19:04 ET, not 19:05 to 19:10. No figure changes.

# The October Abrigo intrusion now has a client reporting exposed customer data

| Point | What is stated | Source |
|---|---|---|
| Client | Sharon and Crescent United Credit Union ('SCU Credit Union'), Massachusetts | ClaimDepot page dated 12/16, read; it cites the Massachusetts Attorney General |
| Where | 'its Sageworks Analyst environment, a platform managed by Abrigo', found 10/30 | same |
| What | An unauthorized actor accessed the platform and 'may have accessed certain customer information': names, Social Security numbers, financial account information, driver's licenses | same |
| How many people | Not stated | |

**Why it matters:** your CYB-INC-060 has 'whether data was taken is not stated', and your record puts Abrigo's clients at more than 2,400 institutions. One client's notice suggests others may follow. It does not show that others were hit.

**Limits:** the page is a law firm's advertisement for clients, so it has an interest in the story. The state notice and the credit union's own letter were not read. No loss of money or service is reported.

**Action:** CYPHER: read the Massachusetts notice, update CYB-INC-060, and look for other Abrigo clients filing state notices. Your record lists the Abrigo state-portal read as not done.
