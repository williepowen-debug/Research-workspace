---
signal_id: "SIG-W-20261207-016"
date: "2026-12-08"
timestamp: "2026-12-08T04:06:08Z"
dispatched: "2026-12-08T04:06:08Z"
source: "WALTER web search 2026-12-08 about 04:0xZ: SBS News (N1008882262, N1008881737), BleepingComputer, Energy-Storage.News, Seoul Economic Daily, Al Jazeera 12/7 (LG); CNBC 12/8 relaying NBC, MSN (State Department). Pages not opened; search summaries. Prices: vendor yfinance daily closes pulled 2026-12-08T04:03Z. Will's X bookmarks, scan 2026-12-08T04:01:33Z (research/2026-12-07_walter-evening-boot/x-bookmarks-0401Z.txt), batch BM-20261208-02"
origin: ["Will X bookmark (x-bookmark)"]
action: ["CYPHER"]
info: ["VULCAN", "OTTO", "BROCK"]
precedence: "PRIORITY"
signal_type: "incident"
confidence: 0.75
confidence_language: "LG and State Department facts agree across several outlets but were read as search summaries; Nestle and Principal items are single relays"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "CYBER"
entities: ["LG Energy Solution", "373220.KS", "General Motors", "Tesla", "Hyundai", "State Department", "SHIFTS", "Nestle", "Principal Financial"]
word_count: 495
dispatch_note: "CYPHER ACTION (CYBER). VULCAN INFO: battery supply to automakers and the AI-adjacent supply chain. OTTO INFO: auto production exposure (GM, Hyundai, Honda, Stellantis supplied by LG). BROCK INFO: Principal is an insurer (INSURANCE_RISK). Also answers a check WALTER owed on its own card 20261207-012: the LG halt does not look like the cause of Tesla's 12/7 fall, because GM, LG's largest US partner, was flat that day."
event_window: "open"
---
# Cyber, 12/6 to 12/7: LG Energy Solution shut all 15 battery plants in six countries from 12/6 07:00 KST after an attack (13 of 15 back by 12/8 08:00 KST, per SBS; full restart maybe 12/9); the State Department took its SHIFTS overseas payment system offline after a breach about two weeks ago (NBC, 12/7); Nestle $80M crypto ransom (claim, unchecked); the 401(k) outage at Principal still has no restore date (claim)

# Cyber, 12/6 to 12/7: LG Energy Solution's global halt, the State Department's payment system, and two claims

| # | Fact | Source | Grade |
|---|---|---|---|
| 1 | **LG Energy Solution** detected an external attack on its systems and 'preemptively shut down' its global network; all 15 production plants in six countries stopped from **12/6 07:00 KST** (12/5 22:00Z). Ransomware suspected, not confirmed. Attacker and data exposure unknown | SBS, BleepingComputer, Energy-Storage.News, Seoul Economic Daily (12/7) | several agree; search summaries |
| 2 | Restart: **13 of 15** plants restored and producing by **12/8 08:00 KST** (SBS); an earlier company filing said 10 of 15 (BleepingComputer). Still down: HLI Green Power (Hyundai joint venture, Karawang, Indonesia) and Nanjing No. 2. Full restart possibly 12/9 morning KST. Cathode deliveries may slip after the restart | SBS N1008882262 | single outlet for the 13-of-15 count |
| 3 | Market read: LG Energy Solution (373220.KS) 302,000 won on 12/7 (-2.7% vs 310,500 on 12/4); the 12/8 bar at 324,000 is **intraday** (Seoul session open at the pull). GM 84.35 on 12/7 vs 84.39 (**flat**); Honda ADR +0.9%. Tesla -10.4% the same day | vendor yfinance daily bars, pulled 04:03Z 12/8 | vendor |
| 4 | **Tesla check (WALTER's card 20261207-012):** the LG halt was public before Monday's open but did not move GM, LG's biggest US customer, so it is unlikely to explain Tesla's fall; 012's reading (the ended SpaceX merger talks, inferred from timing) stands. Whether Tesla buys LG cells from the halted plants was not checked | WALTER inference from item 3 | inference |
| 5 | **State Department:** the department shut down **SHIFTS** (Secure HTTP Internet File Transfer System), which embassies use for routine payments abroad, after a breach about two weeks before NBC's 12/7 report; still offline 12/7 while patched; an official says a workaround keeps payments moving. No attribution; data theft unconfirmed. The bookmark's 'CIA, FBI and DoD personnel abroad' is @HormuzLetter's wording | NBC via CNBC (12/8) and MSN | several relays agree |
| 6 | **Nestle:** 'reportedly targeted by hackers demanding an $80 million cryptocurrency ransom' | @Polymarket 12/7 17:40Z | **claim**, source not named, not searched |
| 7 | **Principal Financial** 401(k) access offline for 5 days with 'no firm timeline' to restore (first carded 20261206-003; no 8-K at EDGAR on the 12/7 morning read, 20261207-002) | @PolymarketMoney 12/8 01:10Z | claim; update of a carded item |

**So what:** LG's halt is close to over and did not move the US auto names; the delivery gap is the remaining question for automakers. The State Department breach is a government payment channel, not a market one, and follows breaches at USDA's farm payment system and Treasury's FinCEN (as relayed). Principal's outage, if the 5-day count is right, is now long for a retirement record-keeper.

**Ask (CYPHER):** grade items 1, 5 and 7; say whether Principal's outage length changes anything you watch.
