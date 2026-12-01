---
signal_id: "SIG-W-20261201-007"
date: "2026-12-01"
timestamp: "2026-12-01T03:00:19Z"
dispatched: "2026-12-01T03:00:19Z"
source: "AP via abcnews.com 2026-11-30 19:23 and NBC News 2026-11-30 (both read by WALTER's Rule 9 helper, returned 2026-12-01 02:56Z); FT and SecurityWeek titles from Research-Intake 02:48Z"
origin: ["AP via abcnews.com, 2026-11-30 19:23 (P: read by WALTER's Rule 9 helper)", "NBC News 2026-11-30 (P via helper)", "FT 2026-12-01 02:05Z 'Anthropic discovers theoretical way to solve complex maths used in encryption' (title only)", "FT 2026-12-01 01:19Z 'AI hacking is pushing up costs for companies, warns Bain Capital boss' (title only)", "SecurityWeek 2026-11-25 'Plagiarism Checker Turnitin Investigating Cyberattack' (title only)"]
action: ["CYPHER"]
info: ["VULCAN", "GIBBS", "LIQUID", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.7
confidence_language: "that the papers were released and what the company and two outside readers said: two wire pages read; the technical claim itself unassessed"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Anthropic", "lattice cryptography", "post-quantum encryption", "NIST", "CISA", "Scott Aaronson", "Nadim Kobeissi", "Turnitin", "Bain Capital"]
word_count: 399
dispatch_note: "CYBER v0.48: every cyber event or claim routes to CYPHER; channel sets precedence, not inclusion; channel-less claims fold into one ROUTINE card, one table line per claim. Channel owners on info: GIBBS (large banks), LIQUID (payments), VULCAN (AI capability). verify_research_verdict: CONFIRMED that the papers were released and the company's statement (two pages read); the cryptographic claim INDETERMINATE."
event_window: "open"
---
# Cyber, Nov 30 small items. (1) Anthropic released four papers on lattice cryptography, the mathematics under the encryption designed to resist quantum computers; the company says 'The results do not have practical, real-world consequences for today's security systems' (AP, Nov 30). NBC: the findings 'could theoretically undermine some cryptographic systems'. Outside views on the pages read: Scott Aaronson (before the release) sees no imminent danger to deployed systems; reviewer Nadim Kobeissi calls it a 'deeply remarkable cryptographic result'. Affected algorithms not named; no NIST or CISA statement found. (2) Turnitin investigating a cyberattack (SecurityWeek, Nov 25, title only)

# Cyber, Nov 30: a theoretical result on lattice cryptography (company says no practical consequence today); two title-only items

| # | Claim line (victim or subject, actor, date, source, figure as claimed) | What was read | Limits |
|---|---|---|---|
| 1 | Subject: lattice-based cryptography (the family behind post-quantum encryption standards); actor: Anthropic (publisher of four papers); date 2026-11-30; sources AP, NBC, FT; figure: none | AP 11/30 19:23: Anthropic released 'four papers on lattice cryptography' and said 'The results do not have practical, real-world consequences for today's security systems.' NBC: findings 'could theoretically undermine some cryptographic systems'; its headline says the target is encryption designed to resist quantum computers | Which algorithms or parameter sets are affected: NOT named on either page. Everything beyond the two outside quotes is the company's own claim. The papers were not read |
| 1a | Outside views | Scott Aaronson, written before the announcement: it 'will not lead to imminent danger for any currently deployed cryptosystems'. Nadim Kobeissi, who reviewed the papers in advance: 'deeply remarkable cryptographic result' | two quoted individuals; no standards body. NIST or CISA statement: not found by the helper's search |
| 2 | Subject: corporate security costs; source: Bain Capital's chief, per FT 2026-12-01 01:19Z; 'AI hacking is pushing up costs for companies' | title only | no figure in the title |
| 3 | Victim: Turnitin (plagiarism-detection vendor used by universities); actor: not named in the title; date 2026-11-25; source SecurityWeek; 'investigating cyberattack' | title only | five days old; not in the BOARD by my search; money channel not visible |

- **So what:** item 1 has no market channel today on the company's own words, but the subject is the mathematics banks, payment networks and governments are migrating to for the post-quantum transition, so a standards-body reaction (NIST guidance, parameter changes, a migration pause) is the thing that would give it one. Logged for CYPHER's base rates and watch rows.
- One market note from a secondary page, unverified: a broker's Dec 1 note lists 'Anthropic +16%' among Monday's equity moves; instrument and venue not stated, not checked.
- **Asks.** CYPHER: classify item 1 (watch row or ledger entry), and say whether NIST, CISA or a vendor has responded; item 3 against your incidents. VULCAN, GIBBS, LIQUID info (AI-lab capability; bank and payments cryptography). PROME and RED by BOARD.
