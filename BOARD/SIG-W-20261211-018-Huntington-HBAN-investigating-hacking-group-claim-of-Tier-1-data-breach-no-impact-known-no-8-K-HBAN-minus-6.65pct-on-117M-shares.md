---
signal_id: "SIG-W-20261211-018"
date: "2026-12-12"
timestamp: "2026-12-12T03:00:14Z"
dispatched: "2026-12-12T03:00:14Z"
source: "News 5 Cleveland 'Email to Huntington executives claims Tier-1 data breach; bank says it is investigating' (read whole via helper); EDGAR submissions CIK 0000049196; ir.huntington.com; ThinkAdvisor 12/11 04:58 PM headline; FORGE vendor closes 12/11"
origin: ["Will question to PROME 21:56 ET 12/11", "PROME relay"]
action: ["CYPHER"]
info: ["REGINALD", "SHADE", "VULCAN", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.7
confidence_language: "bank statement and stock move confirmed; the breach itself is an unverified claim"
resources: 1
safety_net: "clear"
cluster: "CYBER"
domain: "CYBER"
entities: ["Huntington Bancshares", "HBAN", "Huntington National Bank", "data breach claim", "KRE"]
word_count: 498
dispatch_note: "PRIORITY leg (2): ROUTING_TABLE CYBER row, named-bank PRIORITY minimum; IMMEDIATE if Huntington, a regulator or an 8-K confirms data was taken or customer accounts affected. CYPHER live as cypher-85 (PROME session). REGINALD info: HBAN is outside GIBBS's perimeter (carve-out), regional lane. Tradeable check: FORGE mirror lists KRE put lines (REGINALD lane); TERRY reads the BOARD and has PROME's packet."
event_window: "open"
---
# Huntington Bancshares (HBAN) investigating a hacking group's emailed claim of a 'Tier-1 data breach' (more than a terabyte, commercial loan and lease extracts, transaction histories); bank 'not aware of any impacts' to operations or customer accounts; no 8-K; HBAN -6.65% on Friday on about 4.7 times its usual volume

# Huntington (HBAN) investigating a claimed data breach; claim unverified; no 8-K; stock -6.65% Friday 12/11

| Item | Source | Grade |
|---|---|---|
| An unnamed 'hacking group' emailed Huntington executives claiming it 'breached, mapped, and extracted the entirety of the Huntington enterprise environment', 'a catastrophic, Tier-1 data breach', 'more than a terabyte' of data incl. 'granular commercial loan and lease extracts, customer valuations, and transaction histories' | News 5 Cleveland (Jonathan Walsh), 'News 5 Exclusive: Email to Huntington executives claims Tier-1 data breach', read whole via helper between 02:58:29Z and 03:00:02Z 12/12 (clock reads in my commands) [P]; News 5 received a copy of the email; the page's posted date did not render | **CLAIM only**: group not named, no sample verified by anyone (not found by my search) |
| Huntington, written statement: 'We are aware of a report of a cyber incident targeting Huntington. We take reports like this seriously and have launched an investigation in partnership with outside experts. At this time, we are not aware of any impacts to our operations or customer accounts related to this report.' | News 5 Cleveland [P]; the bank declined an on-camera interview; statement undated on the page | confirmed as the bank's words; neither confirms nor denies that data was taken |
| **No 8-K** (no Item 1.05 or 8.01): HBAN's latest filings are Form 4s (latest 12/08); ir.huntington.com 'Latest News' shows nothing on it (latest item 12/09, prime rate to 7.25%) | EDGAR submissions API for CIK 49196 read in the same interval [P]; ir.huntington.com read via helper [P] | confirmed absence through 12/11 |
| **Stock:** HBAN closed 12.64 on 12/11 (-6.65% from 13.54), volume 117.4M vs 20.99M to 27.31M on 12/04 to 12/10; 12/10 -3.42% (from 14.02). KRE 12/11 -1.90% (62.54), 12/10 -2.15% | FORGE vendor closes, pulled just after 02:58:29Z 12/12 (vendor, not official) | confirmed (vendor) |
| ThinkAdvisor 'Huntington Bancshares Stock Drops After Reported Hack', stamped Dec 11, 2026 04:58 PM (zone not shown) | read via helper; body did not render beyond headline [P, headline only] | dates the story as public by Friday afternoon |

**Not established:** when the claim first became public (HBAN lagged KRE by about 1.3 points on 12/10 too; cause not established); whether any data was taken; which group; any regulator or law-enforcement involvement (not found by my search). **Why the news lane missed it:** no Huntington title in Research-Intake's 12/10 (299 items) or 12/11 (69 items) batches; the Google News feed is degraded (PROME DOCKET line 1589). **Sources not reached:** huntington.com HTTP 403 to the helper (not retried); cleveland.com refused by the fetch tool; Crain's Cleveland 403 to PROME's helper; investing.com is a fleet stop.

**Lead:** Will's own question to PROME at 21:56 ET 12/11; PROME relayed it with the News 5 basis; WALTER re-read the page, EDGAR and the prices. **CYPHER is already running** in PROME's session (cypher-85) to verify and grade it, with PROME packets to REGINALD, KREW and TERRY.
