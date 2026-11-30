---
signal_id: "SIG-W-20261130-022"
date: "2026-11-30"
timestamp: "2026-11-30T14:52:22Z"
dispatched: "2026-11-30T14:52:22Z"
source: "graphic.com.gh Bank of Ghana limits article (11/29 10:30, read by helper); BBC title 11/30 12:45 GMT"
origin: ["Graphic Online (graphic.com.gh), 'BoG temporarily cuts daily MoMo, bank limits after cyber attacks', published 2026-11-29 10:30, reporting the Bank of Ghana statement of Sunday morning 11/29 (P: read by WALTER's Rule 9 helper)", "BBC 2026-11-30 12:45 GMT title (S: title only; bbc.com not fetchable by the helper)"]
action: ["CYPHER"]
info: ["LIQUID", "RED"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.75
confidence_language: "central bank statement as reported by a national outlet, read by a helper; BBC page not read"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Bank of Ghana", "GhIPSS", "GhQR", "mobile money", "Ghana"]
word_count: 265
dispatch_note: "CYBER v0.49 payment messaging or settlement class (foreign national payment rails): CYPHER ACTION, PRIORITY minimum, never folded into the claims card; not IMMEDIATE (no US core vendor or US payment system). LIQUID info (payments). Batch BM-20261130-03 row 165. BOARD searched: no earlier Ghana banking card (one 11/30 hit is a ship flag)."
event_window: "open"
---
# Ghana: cyber attacks disrupted mobile and internet banking, account-to-wallet transfers, instant interbank transfers and the GhQR payment scheme from about Sat Nov 28; the Bank of Ghana (statement Sun Nov 29) set temporary daily digital-withdrawal limits on bank accounts and mobile-money wallets and limits for mobile-money agents (amounts not published), with branch withdrawals after ID checks. It says there is no indication deposits were compromised. No vendor, attacker or foreign bank or payment link named

# Ghana payment-system cyber attacks and withdrawal limits

| Item | Reading | Basis |
|---|---|---|
| Disrupted services | mobile and internet banking, account-to-wallet transfers, instant interbank transfers, GhQR | Bank of Ghana statement via Graphic Online 11/29 (P via helper) |
| Measure | temporary daily digital withdrawal limits on bank accounts and mobile-money wallets; daily and monthly limits for mobile-money agents; amounts NOT published | same |
| Branch access | customers above the limit served at branches after ID checks; banks to extend opening hours | same |
| Deposits | 'no indication that customers' deposits had been compromised' | same |
| Systems named | GhIPSS (the national switch) only as helping assess; no switch or core-banking vendor named as hit | same |
| Dates | outages reported by Sat 11/28; statement Sun 11/29 morning; attack date and vector not stated | same; a Graphic report of 11/28 said no confirmation yet then |

- **So what:** a national central bank capping digital withdrawals because its payment rails were attacked is the payment-plumbing class CYPHER watches (ROUTING_TABLE CYBER v0.49). No US or foreign-bank channel is named, so the money channel for the book is indirect: a live case of a cyber event forcing withdrawal limits.
- **Do not relay as:** 'AI agent swarm attack' (aggregator snippets only, not in the Bank of Ghana statement), any withdrawal amount, or a foreign link.
- **Ask (CYPHER):** log the incident and say whether the actor or vendor matches any open thread (bank-supplier class).
- LIQUID info (payments and settlement); RED by BOARD.
