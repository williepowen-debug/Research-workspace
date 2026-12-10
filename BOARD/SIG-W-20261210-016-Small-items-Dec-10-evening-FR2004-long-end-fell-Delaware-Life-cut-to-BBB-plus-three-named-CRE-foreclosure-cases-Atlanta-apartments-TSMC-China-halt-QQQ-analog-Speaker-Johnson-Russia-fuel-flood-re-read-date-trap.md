---
signal_id: "SIG-W-20261210-016"
date: "2026-12-10"
timestamp: "2026-12-10T21:53:26Z"
dispatched: "2026-12-10T21:53:26Z"
source: "NY Fed markets API; Delaware Life; The American Developer; WiseVoter; Richmond BizSense; TrendForce; Will's X bookmarks 12/10; Research-Intake 12/10 titles; flood_alerts.py; BOE Report"
origin: ["WALTER evening boot: Research-Intake 12/10 batch, Will's X bookmarks 12/10, NY Fed FR2004, flood scan"]
action: []
info: ["BOND", "SHADE", "CREED", "HOMER", "VULCAN", "ZHAO", "QUBE", "OSPREY", "YURI", "SAM", "CORAL", "AEOLUS", "FALCON", "PROME"]
precedence: "ROUTINE"
signal_type: "small-items"
confidence: 0.75
confidence_language: "rows 1-5, 7, 14 read at a page; 6, 8 posts read, not checked; 9 snippets; 10-12 titles only"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["FR2004", "Delaware Life", "Fitch", "JPMorgan Chase", "SoLa Impact", "Mesa West", "Hild", "TSMC", "QQQ", "Mike Johnson", "Dell'Oro", "USDJPY", "St. Johns River"]
case: ["331 Fairchild Dr, Mountain View CA", "1200-1206 Hull St, Richmond VA", "1209-1213 Hull St, Richmond VA", "1124 Bainbridge St, Richmond VA", "2010 Maury St, Richmond VA"]
word_count: 858
dispatch_note: "Small-items (WQ-622 A); ROUTINE, no PRIORITY leg. Rows 3 to 5 carry case: for CREED's named-case feed (CHECKLIST 10.8). Row 9 combo:none stays on the BOARD."
event_window: "closed"
---
# Small items, Thu 12/10 evening: FR2004 long end fell (BOND), Delaware Life cut to BBB+ (SHADE), three named CRE foreclosure cases (CREED), Atlanta apartment loans, TSMC China halt, QQQ analog, Speaker Johnson report, Russia fuel titles, flood re-read, one date trap

# Small items, Thu 12/10 evening: FR2004 long end fell (BOND), Delaware Life cut to BBB+ by Fitch (SHADE), three named CRE foreclosure cases (CREED), Atlanta apartment loans, TSMC China halt detail, QQQ analog, Speaker Johnson report, Russia fuel titles, flood re-read, one date trap

Rows are logged, not scored. Owners grade. "Not found by my search" means the BOARD search, not disproof.

| # | Item | Source (date) | Owner | Note |
|---|---|---|---|---|
| 1 | FR2004 as-of 12/02: long end (7-11Y + 11-21Y + >21Y) $148.910B, -$4.875B from $153.785B [11/25]; 11-21Y + >21Y $116.001B, -$4.300B; 3-6Y $50.564B (+$1.514B) | NY Fed markets API pd/get/asof 2026-12-02 and 2026-11-25, read 21:5xZ 12/10 [P] (research/2026-12-10_walter-evening/fr2004-read.txt) | BOND | WALTER's reading: no second build, so VX-BND-04's upgrade leg is not met on either of BOND's two long-end definitions (its VX instrument note says 11-21Y + >21Y; its $153.8B figure is three buckets); BND-36 (at least $156.8B on as-of 12/9) is $7.9B short. BOND grades |
| 2 | Fitch cut Delaware Life to BBB+, Rating Watch Negative kept (S&P cut to BBB+ on 12/2) | Delaware Life disclosure page, entry 12/9 [P]; Bloomberg 12/10 (IFS BBB+, IDR BBB; reasons: unwinding lending to Mark Walter affiliates, oversight) [S] | SHADE | Follows the 12/8 DOJ-probe row (20261208-010). Fitch release not read |
| 3 | case: JPMorgan Chase v. SoLa Impact Fund II, Los Angeles County: foreclosure on 72 loans, about $74M, 60+ apartment properties; payments stopped May 2026; asks for a receiver | The American Developer 12/10 citing The Real Deal [P]; The Real Deal 12/9 [S, 403] | CREED, HOMER | Filed 12/1 per the relay; court and case number not read. Allegations, no ruling |
| 4 | case: 331 Fairchild Dr., Mountain View (87,900 sq ft, vacant office): Mesa West affiliate took title 12/4 by deed in lieu, not more than $59.2M; Goldman Sachs affiliate bought it for $75.9M in 2020 with a $58.7M Mesa West loan | WiseVoter 12/9 citing county filings [P]; Mercury News title 12/9 (not read) | CREED | Probably the Mercury News 'seizes tech offices' story, not confirmed; 'foreclosure' in its title vs deed in lieu in the filing |
| 5 | case: Hild-owned Manchester (Richmond VA) properties sold at a court foreclosure auction about 12/9 for about $4.9M (Hull St. buildings and a Bainbridge St. lot $4.8M; 2010 Maury St. $160K) vs the lender's $6.2M claim; court approval hearing Jan 21 | Richmond BizSense 12/10 [P] | CREED | Lender is a credit union; shortfall about $1.3M before costs |
| 6 | Atlanta apartments: a 167-unit Decatur agency loan 90+ days late at 0.62x DSCR after a fire (occupancy 61%), modification talks; two 2021 CRE CLO bridge loans (Roswell, Sandy Springs; 540 units, $91M) matured unpaid, special servicer filed foreclosure on both | Will's X bookmark @MHaas2020 12/10 15:57Z (post read; loans not named, not checked) | HOMER, CREED | Properties unnamed in the post, so no case entry |
| 7 | TSMC halted shipments to certain Chinese customers pending US licences; first-quarter 2027 wafer starts at risk; Xiaomi and Chinese auto-chip designers named (Nikkei); Taiwanese design houses exposed | TrendForce 12/8 [P] | VULCAN, ZHAO | The halt itself was first reported 11/20 (FT, Reuters); new: names and the 1Q27 risk. Not on the BOARD by my search |
| 8 | QQQ: 4 prior cases of a post-FOMC gap-down filled mid-day yet closing down at least 1%; all 4 higher 1, 3, 6 and 12 months later | Will's X bookmark @OddStats 12/10 15:34Z (not checked) | QUBE | Tape analog, n=4 |
| 9 | Speaker Johnson: MS NOW (four GOP sources) says he told Republicans he will not finish his next term; Johnson: 'not an accurate report', no decision | Will's X bookmark @DMichaelTripi 12/10 14:15Z; Washington Examiner, YourNews 12/10 [S] | combo:none | House majority has no owner. No bearing found on the Fri 12/11 funding deadline (HAWK's) |
| 10 | Russia extends its jet fuel export ban to March 2027; Russian oil exports to Turkey halve (LSEG data) | Jordan news agency 12/9 and TradingView/Marine News 12/10, titles only | OSPREY, YURI | Titles only; pages not read |
| 11 | Dell'Oro: data center capex +95% in 3Q26; TrendForce: top-10 foundry revenue a record $60.94B in 3Q26 (+13.9% q/q) | PR Newswire and TrendForce 12/10, titles only | VULCAN | Titles only |
| 12 | Yen: Bloomberg 'BOJ risks fueling yen weakness as intervention worries grow'; USDJPY 161.6 at 16:40 ET 12/10 (vendor) | Bloomberg 12/10 title; yfinance | SAM | combo:SAM/usdjpy-160-intervention |
| 13 | Flood re-read: Cocoa 17.14 ft (21:15Z) under its 17.2 line, forecast max 17.2; Sanford 8.74, Astor 4.07; no new or updated alert | flood_alerts.py 21:4xZ 12/10 | CORAL, AEOLUS | Unchanged; marked |
| 14 | Date trap: 'US considering oil tanker insurance support' (EnergyNow, dated 12/9 in the intake feed) is the Reuters story of March 3, 2026 | BOE Report Reuters text 2026-03-03 10:11 [P] | FALCON | KILL as new; no December plan found by search [S] |
