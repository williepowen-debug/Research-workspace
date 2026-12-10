---
signal_id: "SIG-W-20261210-014"
date: "2026-12-10"
timestamp: "2026-12-10T21:53:26Z"
dispatched: "2026-12-10T21:53:26Z"
source: "Mercury, Coinbase Exchange and Bullish status pages [P]; The Defiant 12/10 [P]; TNW 12/9 [P]; American Banker 10/30 [P, context]"
origin: ["Research-Intake 12/10 batch (The Defiant title)"]
action: ["CYPHER"]
info: ["LIQUID", "REGINALD", "SHADE", "VULCAN", "RED", "PROME"]
precedence: "IMMEDIATE"
signal_type: "context"
confidence: 0.75
confidence_language: "three status pages read; vendor attribution secondhand; Fedwire status not read"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Finzly", "Choice Financial Group", "Mercury", "Coinbase Exchange", "Bullish", "Fedwire", "Customers Bank"]
word_count: 192
dispatch_note: "IMMEDIATE per ROUTING_TABLE CYBER row v0.49 (Will 10/29): multi-institution payment outage of 1+ business day. CYPHER action; LIQUID info for payments plumbing; REGINALD info for community-bank exposure. Credit-union clients not listed (guardrail)."
event_window: "open"
---
# US wire delays across several institutions since 12/8: Mercury's partner bank Choice on manual domestic wires, Coinbase Exchange Fedwire delays (resolved 12/10), Bullish USD wires delayed; vendor Finzly blamed secondhand; cause not established

# US wire delays across several institutions since Tue 12/8: Mercury's partner bank Choice on manual domestic wires, Coinbase Exchange Fedwire delays 12/8 to 12/10, Bullish USD wires delayed; vendor Finzly blamed secondhand; cause and cyber link not established

| Platform | Status page [P] |
|---|---|
| Mercury (Choice accounts) | opened 12/8 12:24 PM; 12/10 1:59 PM: domestic wires manual, "no confirmed time for full restoration"; incoming backlog; checks affected |
| Coinbase Exchange | 12/8 16:26 PST "Some Fedwire deposits and withdrawals are delayed. Your funds are safe."; resolved 12/10 09:43 PST |
| Bullish | 12/9 10:56 AM: USD wire delay, "Investigating" when read |

The Defiant (12/10 17:21 UTC [P]) relays Jason Mikula: disruption attributed to Finzly (payments middleware); his post not read. Context, not a link: American Banker 10/30 [P] reported an extortion group leaked Finzly keys and firewall map; Finzly clients share one ACH/Fedwire/FedNow connection.

**Not established:** root cause; cyber vs outage; any Fedwire-side failure (Fedwire status page not read); Coinbase and Bullish partner banks; institution count; end times. No customer loss reported.

Precedence: ROUTING_TABLE CYBER row v0.49, multi-institution payment outage of 1+ business day.
