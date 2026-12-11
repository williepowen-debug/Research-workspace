---
signal_id: "SIG-W-20261211-001"
date: "2026-12-11"
timestamp: "2026-12-11T03:45:06Z"
dispatched: "2026-12-11T03:45:06Z"
source: "status.mercury.com 19:55 ET [P]; status.exchange.coinbase.com [P]; American Banker 10/30 and 10/20 sidebar [P, partial]; finwire.io (Coincu) 12/10 [P]; thenextweb 12/9 [P]; web search summaries [S]; FORGE fetch"
origin: ["Will-requested night sweep 22:41 ET 12/10"]
action: ["CYPHER"]
info: ["LIQUID", "REGINALD", "SHADE", "VULCAN", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.8
confidence_language: "Mercury, Coinbase Exchange and American Banker pages read (AB overview and sidebar only); Fed and affected-firm claims search summary only"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Mercury", "Choice Financial Group", "Finzly", "n0n", "Coinbase Exchange", "Synovus", "First Citizens", "Federal Reserve"]
word_count: 418
dispatch_note: "ROUTINE follow-up to 014 and 018: partial restoration, no cause named, no new owner decision. Finzly's October client list naming Synovus and First Citizens is context for REGINALD; no link to the outage is established."
event_window: "open"
follows: ["SIG-W-20261210-014", "SIG-W-20261210-018"]
---
# Wire delays follow-up, 12/10 night: Mercury 19:55 ET says outgoing international wires restored, domestic still manual, Dec 8 to 10 wire drawdowns cancelled, next update by 11 am ET 12/11; Finzly's October leak is context, no link established

# Wire delays follow-up, Thu 12/10 night: Mercury 19:55 ET update; Finzly October leak context; cause still not established

Follows SIG-W-20261210-014 (IMMEDIATE) and SIG-W-20261210-018. Swept at Will's request 22:41 ET.

| Item | Status | Source |
|---|---|---|
| Mercury (Choice Financial accounts), status page updated 2026-12-11T00:55:15Z (19:55 ET) | Outgoing international wires: "The fix is in place with processing back to normal" (new since 17:30 ET). Outgoing domestic wires: partners "continuing to work on restoration", processed manually, first in first out, escalated wires first. Incoming wires: "Wires from December 8 are still being processed, and wires from December 9 will follow" (unchanged). Wire drawdowns: "We cancelled any wire drawdowns scheduled for December 8 through 10". Checks: Tuesday's check payments sent for printing. Next update "by 11am ET Dec. 11th". No cause or vendor named | status.mercury.com [P] |
| Coinbase Exchange "USD wire delays" | Resolved 12/10 09:43 PST, as already on card 014; nothing new | status.exchange.coinbase.com [P] |
| Finzly background, October | American Banker 10/30 12:12 ET (updated 13:27 ET), "Extortion group leaks keys to bank vendor's Fed firewall": a Fed spokesperson said Fed payment services "were not impacted". Its AI-written overview says Finzly's 11 listed bank and credit union clients share one connection to ACH, Fedwire and FedNow. Sidebar 10/20: n0n claimed Finzly access secrets; "Finzly, whose clients include Synovus and First Citizens, is investigating". Body text not extracted. CYPHER logged the claim in October (CYB-INC-037, card 20261029-007) | americanbanker.com [P], headline, overview and sidebar only |
| Link between the October leak and the December outage | Not established; no source read makes it | n/a |
| Fed asked whether it paused Finzly's access, spokesperson to respond later; Paxos, Kraken, Blockchain.com and Customers Bank named as affected | reported, page not read; not found on the pages read (finwire.io Coincu 12/10 18:01, thenextweb 12/9) | search summary [S] |
| SoFi "crypto vendor issue" delaying deposits and withdrawals; Revolut disruption | headlines in The Defiant's related list; dates and any link not checked | title only |
| Closes 12/10 (FORGE fetch 03:43Z) | COIN $100.59 (-6.33%), CUBI $71.34 (-1.26%), KRE $63.75 (-2.15%); no move is attributed to the wire event | FORGE [P] |

**Not established:** root cause; any Finzly statement; any Fed action on Finzly's access; whether Synovus, First Citizens or other Finzly clients are affected now. A ransomware report dated 12/11 is on cryptotimes.io, a stop-listed site, not opened.

**Next:** Mercury's update by 11 am ET Fri 12/11.
