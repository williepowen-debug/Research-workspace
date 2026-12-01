---
signal_id: "SIG-W-20261201-012"
date: "2026-12-01"
timestamp: "2026-12-01T03:36:18Z"
dispatched: "2026-12-01T03:36:18Z"
source: "Apple system status data; TechCrunch 2026-11-30; EDGAR Allstate submissions; BleepingComputer 2026-11-22 and 11-30; KTVU 2026-11-30; NC News 2026-11-30; Bitcoin Magazine 2026-11-30; Cointelegraph 2026-11-02; Crypto Briefing 2026-11-29; Yahoo Finance 2026-11-30; SecurityWeek 2026-11-27; all read by WALTER's Rule 9 helper, returned 2026-12-01 03:28Z"
origin: ["apple.com system status data file (P: read by WALTER's Rule 9 helper)", "TechCrunch 2026-11-30 on Allstate; SEC EDGAR submissions file for Allstate, read with the fleet's declared contact (P)", "BleepingComputer 2026-11-22 and KTVU 2026-11-30 on Cleverbridge; BleepingComputer 2026-11-30 on Pacific Blue Cross (P)", "NC News (Brazil) 2026-11-30 on Caixa; status.chime.com history feed (P)", "Bitcoin Magazine 2026-11-30 (Binance SAFU); Cointelegraph 2026-11-02 (Mercado Bitcoin); Crypto Briefing 2026-11-29 (Buda); Yahoo Finance 2026-11-30 (bitcoin's month) (P)", "SecurityWeek 2026-11-27 on SAP (P)"]
action: ["CYPHER"]
info: ["SHADE", "LIQUID", "GIBBS", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.7
confidence_language: "per-row limits column governs; rows 6 and 7 unconfirmed"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Apple Cash", "Allstate", "Cleverbridge", "Pacific Blue Cross", "Caixa Economica Federal", "Cielo", "Chime", "Binance", "SAFU", "Mercado Bitcoin", "Buda", "SAP"]
word_count: 652
dispatch_note: "CYBER v0.48 and v0.49: every cyber event or outage to CYPHER; one table line per claim (victim, actor, date, source, figure). Not the bank-supplier and payment-plumbing PRIORITY class: Cleverbridge is a merchant payment processor for software sellers, not a bank core vendor or settlement system, and its event is 26 days old. Channel owners on info: SHADE (insurers), LIQUID and GIBBS (payments), PROME (crypto exchange, no-owner class)."
event_window: "open"
---
# Cyber and payments, sweep of Mon Nov 30 (one line per incident; several are older events resurfacing). New today: Apple's status page shows an Apple Cash 'Issue' from 16:00 PST Nov 30, ongoing, cause not given (Apple Pay, Card and Wallet show none). Allstate's outage (began Mon Nov 23) is in its second week: consumer logins back Nov 30, the agent system still fully down, no cause stated, no 8-K. Older: Cleverbridge (online payment processor for software sellers) card numbers, expiry dates and CVV codes stolen, detected Nov 4; Pacific Blue Cross (British Columbia insurer) cyberattack from Nov 25; Caixa (Brazil) Pix instability Nov 27 to 29 tied to processor Cielo; Binance swapped its safety fund's last 7,500 bitcoin for $500M of USDC on Nov 28

# Cyber and payments, sweep of Nov 30: one line per incident

Logging is not scoring. Dates are EVENT dates; several of tonight's headlines are old incidents re-run.

| # | Victim or subject | Actor | Event or claim date | Source | Figure as claimed | Limits |
|---|---|---|---|---|---|---|
| 1 | Apple Cash (person-to-person transfers) | none named | 2026-11-30 16:00 PST, ongoing at the read | Apple system status data (P); IBTimes Australia | Downdetector over 2,700 reports, about half transfers | cause not given; Apple Pay, Apple Card, Wallet show no event; not linked by Apple to its 11/17 outage |
| 2 | Allstate (US insurer): website, app, internal systems | none; no cyberattack confirmed | began Mon 2026-11-23; consumer logins back 11/30; E-agent system still fully down | TechCrunch 11/30 (P) | none | cause not stated (TechCrunch raises a failed upgrade); no 8-K since 11/19 (EDGAR, P). Repeat with new status: cards 20261127-006, -014, 20261129-010 |
| 3 | Cleverbridge (payment processing for software sellers) | not named | detected 2026-11-04; customers notified from 11/20 | BleepingComputer 11/22; KTVU 11/30 (P) | card numbers, expiry dates, CVV/CVC; count not disclosed | OLD; no bank or network named; no regulator filing mentioned |
| 4 | Pacific Blue Cross (British Columbia; about 1.7M covered) | not named | began 2026-11-25 (start date from a summary) | BleepingComputer 11/30 (P) | website offline, claims held | no data loss confirmed |
| 5 | Caixa Economica Federal (Brazil): app and Pix | none | 2026-11-27 to 11-29; isolated reports 11/30 | NC News 11/30 (P) | none | Pix problems tied to transactions processed by Cielo, marked resolved 11/29; no cause given |
| 6 | Chime (US) | none | 2026-11-30 12:51 ET spike | forum report only (S); Chime's status feed shows no November incident (P) | none | NOT confirmed by the company |
| 7 | Santander Brazil | | 2026-11-30 | not found by the helper's search | | title only |
| 8 | Binance user-protection fund (SAFU) | Binance itself (internal transfer) | 2026-11-28 09:33 UTC | Bitcoin Magazine 11/30 (P) | 7,500 BTC moved to treasury; about $500M USDC into the fund; fund now about $500M vs a $1B target | Binance cites an unnamed 'regulatory requirement' and says no market sale; the hack it follows was about 10/29 (cards 20261029-049, 20261109-007) |
| 9 | Mercado Bitcoin (Brazil exchange) | not named | about 2026-11-02 | Cointelegraph 11/2 (P) | over $46M drained (analysts); $6.2M frozen; $49M and $38M figures unread | OLD; tonight's titles are the trading restart; deposits and withdrawals still paused |
| 10 | Buda.com (Chile, Colombia, Peru exchange) | not named | detected 2026-11-19; disclosed 11/26 | Crypto Briefing 11/29 (P) | about 190,000 users: names, national IDs, fee records | no funds touched |
| 11 | SAP | | 2026-11-26 to 11-27 | SecurityWeek 11/27 (P) | | repeat of 20261127-006 and -014; nothing new |

- **Market context, not an incident:** bitcoin fell about 24% in November, its worst month since June 2022, to about $59,000 early 11/30; record spot-ETF outflows of $5.78B (Yahoo 11/30, P). No fleet owner for crypto; PROME by BOARD.
- **So what:** rows 1, 5 and 6 are three consumer-payment disruptions around month-end with NO common cause stated by any source read; row 2 is a large US insurer eight days into an unexplained systems outage with no securities filing. Neither a named US bank core vendor nor a payment settlement system is hit, so this stays a ROUTINE claims card under CYPHER's rule.

**Asks.** CYPHER: rows 1, 2 and 6 against your outage and escalation rows; whether Allstate's silence on cause changes its class. SHADE info (Allstate, Pacific Blue Cross); LIQUID, GIBBS info (payments); PROME (crypto rows, no owner) and RED by BOARD.
