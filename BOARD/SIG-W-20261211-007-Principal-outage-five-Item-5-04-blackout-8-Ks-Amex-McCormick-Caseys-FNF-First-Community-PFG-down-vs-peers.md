---
signal_id: "SIG-W-20261211-007"
date: "2026-12-11"
timestamp: "2026-12-11T16:22:36Z"
dispatched: "2026-12-11T16:22:36Z"
source: "SEC EDGAR 8-K documents and full-text search read 2026-12-11T16:20Z to 16:22Z [P]; principal.com/service-update (Last updated December 11) read 16:21Z [P]; vendor prices 16:21Z to 16:22Z; Will's X bookmarks (@megasigler, @KalshiAI, @KobeissiLetter)"
origin: ["Will's X bookmarks 12/11 (re-authorized 11:2x ET)"]
action: ["CYPHER", "SHADE"]
info: ["HENRY", "LIQUID", "REGINALD", "PROME"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.9
confidence_language: "confirmed: five 8-Ks and Principal's page read at source; Amex and Casey's link to Principal inferred, not stated"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Principal Financial Group", "PFG", "CYB-INC-107", "American Express", "AXP", "McCormick", "MKC", "Casey's General Stores", "CASY", "Fidelity National Financial", "FNF", "First Community Bankshares", "FCBC", "Item 5.04", "Regulation BTR", "ERISA"]
word_count: 637
dispatch_note: "PRIORITY leg (3): owner state it could change: CYPHER's ledger row 107 and SHADE's insurer watch; the first outage-specific PFG discount. Will's bookmarks. Tradeable check: TERRY reads the BOARD; PFG now shows a discount to peers; no held position named in FORGE."
event_window: "open"
follows: ["SIG-W-20261211-002", "SIG-W-20261211-003"]
---
> **⚠️ CORRECTED 2026-12-11 by `SIG-W-20261211-009`:** the 'Why it matters' inference that the Amex officer trading bar to Feb 2, 2027 'means the outage is expected to run for weeks, not days' is WITHDRAWN: Feb 2 is Amex's regularly scheduled trading window; outage length UNKNOWN. The five 5.04 filings, Principal's page and the price read all HOLD.

# Principal outage now in five public companies' Item 5.04 blackout 8-Ks (EDGAR, 12/10 to 12/11): American Express (officers barred to Feb 2, 2027), McCormick, Casey's, Fidelity National Financial, First Community Bankshares; PFG -5.3% intraday 12/11 vs life peers -1.2% to -2.4%

# Principal outage reaches public companies' filings: five Item 5.04 blackout 8-Ks (American Express, McCormick, Casey's, Fidelity National Financial, First Community Bankshares); PFG -5.3% today vs life peers -1.2% to -2.4%

Updates SIG-W-20261211-002 and -003 (CYPHER ledger CYB-INC-107). From Will's X bookmarks (@megasigler 12/10 23:18Z on American Express; @KalshiAI 12/11 02:54Z on Amex and McCormick citing Bloomberg; @KobeissiLetter 12/11 03:26Z, day 9), checked at EDGAR.

| Company (filing) | What the filing says | Recordkeeper named? | Source |
|---|---|---|---|
| American Express, 8-K Items 5.04/9.01, accepted 2026-12-10 22:03 (EDGAR time), acc 0000004962-26-000450 | Blackout of the American Express Retirement Savings Plan from Dec 4 'due to a temporary service disruption following a recent security incident at the Plan's third-party recordkeeper'; no end date; no account access, investment changes (incl. Amex shares in the plan), contribution changes, loans, withdrawals or distributions. Directors and officers barred from trading Amex equity until the trading window opens Feb 2, 2027 | No (third-party recordkeeper) | EDGAR document read [P] |
| McCormick, 8-K Items 5.04/9.01, accepted 2026-12-10 21:47, acc 0000063754-26-000355 | Notice received 12/10 that 'Principal Financial Group, the Plan's recordkeeper' imposed a blackout; suspicious activity detected Dec 2, systems offline Dec 3; blackout began Dec 3, no end date; will amend the 8-K when one is known | Yes, Principal | EDGAR [P] |
| Fidelity National Financial, 8-K Item 5.04, filed 2026-12-11, acc 0001331875-26-000160 | Same Principal wording; blackout began Dec 3 | Yes, Principal | EDGAR [P] |
| First Community Bankshares (Virginia bank holding company), 8-K Items 5.04/9.01, filed 2026-12-10, acc 0001437749-26-039378 | Principal, 'the Third Party Administrator of the Plan', took all systems offline from Dec 3; ESOP and savings plan blackout from Dec 10 | Yes, Principal | EDGAR [P] |
| Casey's General Stores, 8-K Items 5.04/9.01, filed 2026-12-10, acc 0001999371-26-027429 | Blackout of the Casey's 401(k) from Dec 2 'following a recent security incident involving the Plan's recordkeeper'; no end date. The filing carries an unedited bracket in its first sentence | No | EDGAR [P] |

**Count:** EDGAR full-text search over 8-Ks filed 12/03 to 12/11, four queries ('blackout period', 'Principal Financial' blackout, recordkeeper blackout, 'security incident' blackout), returned **5 distinct Item 5.04 filings**, all above (read 2026-12-11T16:21Z; research/2026-12-11_walter-day/edgar-504-sweep.txt). A floor: a filing worded otherwise, or filed later today, is not counted. The Amex and Casey's links to Principal are not established (neither names its recordkeeper); the timing and wording match.

**Principal's own page, 'Last updated: December 11, 2026'** (read 16:21Z [P]): same wording as 12/10: still 'actively working to be able to process retirement account-related transactions'; 'what information was involved' still under investigation; no restore date.

**Price (vendor, 2026-12-11T16:21Z to 16:22Z, intraday):** PFG $92.88 (-5.34%); PRU -1.52%, MET -1.16%, LNC -2.42%, KIE -0.59%; S&P 500 +0.6%. Unlike 12/10 (a sector-wide drop), today PFG is down about 3 to 4 points more than its life peers: the first outage-specific discount visible. AXP +0.22%, MKC +2.58%, CASY -0.60%, FNF -0.38%: no effect on the employers.

**Why it matters:** the blackout is now a disclosed event at listed employers, with insider-trading restrictions attached (Amex to Feb 2, 2027), which means the outage is expected to run for weeks, not days. That is an inference from the Amex filing's trading-window date, not a Principal statement. The year-end RMD deadline (card 003) and the 401(k) contribution and loan stoppages are now confirmed for named plans.

**Not established:** cause, actor, data taken, restore date, the total number of plans or participants blacked out (Principal: 42,000 DC plans and about 11.3 million participants at 12/31/2025, per CNBC citing the 10-K, card 002).

**Ask (CYPHER):** add the five 5.04 filings to CYB-INC-107 as the first disclosed downstream effects. **Ask (SHADE):** say whether a Principal-specific discount (about 3 to 4 points today versus life peers) changes your insurer read.
