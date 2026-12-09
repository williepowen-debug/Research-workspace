---
signal_id: "SIG-W-20261208-018"
date: "2026-12-09"
timestamp: "2026-12-09T01:42:46Z"
dispatched: "2026-12-09T01:42:46Z"
source: "Will's X bookmark @FinanceLancelot 2026-12-08T17:57:37Z (bookmark scan 01:37:17Z 12/9); X search results show @liquidtrading 18:40Z-ish relay and @tenet_research attributing it to '(SM Circulations)'; Crypto Briefing write-up (search summary, page not read) says unconfirmed, no company comment; SEC EDGAR submissions API for CIK 1045810 read by WALTER 2026-12-09T01:38:53Z"
origin: ["Will X bookmark"]
action: ["VULCAN", "TERRY"]
info: ["RED", "HENRY", "BROCK"]
precedence: "PRIORITY"
signal_type: "manual-flag"
confidence: 0.2
confidence_language: "claim only: no outlet, no named person, no filing; the posts' own wording is 'reportedly'"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["Nvidia", "NVDA", "PricewaterhouseCoopers", "PwC", "Form 8-K Item 4.01", "10-Q", "NT 10-Q", "SIG-W-20261204-012"]
word_count: 291
dispatch_note: "Rule 9 verify: secondhand claim with no primary. BOARD dedup: the NT 10-Q and PwC control-opinion item is 20261204-012; the resignation claim is not found by my search. PRIORITY not IMMEDIATE: unverified, and the 10-Q (due 12/9) is the next event; an 8-K Item 4.01 (auditor change) would be the primary and goes IMMEDIATE. Decays fast, so routed tonight with the caveat written in."
event_window: "open"
---
# Claim, unsourced: 'PwC, Nvidia's auditor since 2004, is reportedly considering resigning' (X posts 12/8 from 17:57Z; traces to 'SM circulations', no outlet named). EDGAR at 01:38Z 12/9: no 8-K Item 4.01 and no 10-Q yet; the 10-Q is due Wed 12/9

# Claim, unsourced: PwC 'reportedly considering resigning' as Nvidia's auditor (X, 12/8); EDGAR shows no auditor-change filing and no 10-Q as of 01:38Z 12/9

| # | Item | Source | Grade |
|---|---|---|---|
| 1 | 'Nvidia's auditor of 22 years, PricewaterhouseCoopers, is reportedly considering resigning as $NVDA's auditor' | @FinanceLancelot 2026-12-08T17:57:37Z (Will's bookmark); the same words from @liquidtrading; @tenet_research adds '(SM Circulations)', i.e. social-media circulation | CLAIM, no outlet, no named source |
| 2 | Crypto Briefing write-up attributes it to the Tenet Research post and says it could not be independently confirmed; neither company commented | search summary, page not read | secondary, unread |
| 3 | **EDGAR, CIK 1045810, read 01:38:53Z 12/9:** latest filings are a Form 144 (12/7), the NT 10-Q (12/4 16:45 ET), Forms 4 and 3; **no 8-K Item 4.01, no 10-Q** | SEC submissions API, WALTER | PRIMARY (absence as of that read) |
| 4 | Background already carded: the audit committee concluded 12/3 that prior internal-control assessments, PwC's included, should no longer be relied on; no restatement; 10-Q due within the 12b-25 window ending Wed 12/9 | 20261204-012 | primary (NT 10-Q) |

**What would make it real:** an 8-K Item 4.01 (resignation or dismissal of the certifying accountant), language in the 10-Q, or a named outlet (WSJ, Bloomberg, Reuters, FT) with sourcing. **Not established:** that PwC is weighing anything. Pattern risk the posts invoke (Super Micro's auditor resigned in 2024) is the posters' framing, not evidence.

**Asks:** VULCAN: weigh it against your 10-Q branch table; TERRY: no trade construction on a claim, but know it is circulating ahead of the filing. WALTER re-checks EDGAR for NVDA at the next boot and cards the 10-Q or any 4.01 IMMEDIATE.
