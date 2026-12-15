---
signal_id: "SIG-W-20261215-009"
date: "2026-12-15"
timestamp: "2026-12-15T14:01:29Z"
dispatched: "2026-12-15T14:01:29Z"
source: "RESEARCH-INTAKE data/2026-12-15/news.json; seven X bookmarks staged 2026-12-15T13:52:50Z; helper page reads 12/15; FRED LNFACBW027SBOG, TLAACBW027SBOG, LTDACBM027SBOG, LTDACBW027SBOG; QQQ vendor closes"
origin: ["RESEARCH-INTAKE 2026-12-15 batch", "Will X bookmarks 2026-12-14"]
action: []
info: ["YURI", "OSPREY", "ZHAO", "HANS", "HOMER", "BROCK", "GIBBS", "REGINALD", "LIQUID", "QUBE", "WATT", "VULCAN", "SAM", "CREED", "BRENT", "HAWK", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.6
confidence_language: "graded row by row"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Russia LPG", "PBOC", "HIBOR", "G20", "Vietnam", "India", "FCA", "Redfin", "Federal Reserve H.8", "QQQ", "State Street", "UBS", "Partners Group", "AIX Investment Group", "ERCOT", "SanDisk", "Bank of Korea"]
word_count: 821
dispatch_note: "Small-items fold (step 10.6). No row asks for anything. Rows 10 to 12 check Will's bookmarks against primary or own data."
event_window: "open"
---
# Small items, Tue 12/15 morning: Russia bans LPG exports by non-producers to April 30; China's November new loans CNY 220bn; UK real pay flat and the £9.1bn car-finance redress scheme dropped; Redfin gap widens to 72.6%; Fed data behind two of Will's bank bookmarks; the 'only 2000' QQQ claim needs a size condition

# Small items, Tue 12/15 morning (153 lane titles, 7 of Will's bookmarks)

| # | Item | Owner | Theme | Grade |
|---|---|---|---|---|
| 1 | **Russia** bars non-producers from exporting LPG until 2027-04-30; takes effect the day after publication. Exempt: transit, humanitarian aid, reserves. Reason given: domestic fuel stability, with Ukrainian drone strikes straining refineries. Non-producers are about 2% of rail LPG exports, so the volume is small. Decree number not found | YURI, OSPREY, BRENT | combo:YURI/export-instruments | [P] Moscow Times, Xinhua 12/15 |
| 2 | **China, November credit:** new yuan loans CNY 220bn (poll 145bn); household loans fell 340bn; M1 +4.2% (October 4.4%), M2 +7.1%; total credit stock +7.0% (7.2%) | ZHAO | combo:ZHAO/credit-demand | [P] Reuters copy 12/14, BigGo |
| 3 | 'PBOC injects CNY 900bn in a day; regulator deploys national team' (BigGo title) | ZHAO | combo:ZHAO/policy-support | **claim**: amount net of maturities and the regulator's words not found |
| 4 | 1-month HIBOR 3.74%, seventh daily rise (was 3.71% on 12/14); Chinese borrowing costs at record lows (FT) | ZHAO | combo:ZHAO/hibor | titles only |
| 5 | **G20 Miami:** Vietnam deal signed 12/14 (Boeing purchases, near-zero tariffs on US goods). India: BBC title says signed; the page read had Trump saying he would sign. No rates or text found. **Trump and Xi meet this evening;** the truce runs to 2027-01-10 | ZHAO, HAWK | combo:ZHAO/truce | [P] France 24, CNBC |
| 6 | **UK, three months to October:** regular pay +3.4%, level with inflation; unemployment 4.7% (4.6%). ONS page not read | HANS | combo:HANS/uk-labour | [P] secondary page |
| 7 | **UK car finance:** the regulator dropped its £9.1bn redress scheme; about 19 million complaints go to lenders one by one, which it says could add £6bn of cost | HANS | combo:HANS/uk-lenders | [P] Carwow 12/15 |
| 8 | **Redfin, November:** 1,548,366 sellers, 897,035 buyers, 72.6% more sellers (October 69.5%, a year ago 46.4%) | HOMER | combo:HOMER/supply | [P] release copy dated 12/9 |
| 9 | 'A housing recession is taking hold' (Bloomberg 12/14) rests on November existing-home sales, 3.49M, already carded (20261209-006) | HOMER | combo:HOMER/supply | repeat |
| 10 | **Bank loans to nonbank lenders** (bookmark: 8.2% of assets, a record). Fed H.8 via FRED: $2,137.9B of $26,283B on 12/2 = **8.13%**. The chart's jump at the start of 2025 looks like a reporting reclassification, so 'record' is not all growth | BROCK, GIBBS, REGINALD | combo:BROCK/ndfi | [P] FRED; reclassification is WALTER's inference |
| 11 | **Large time deposits** (bookmark: record $2.63T in November, +$16B). FRED seasonally adjusted: November average $2,653.0B, +$15.8B; but the weekly series has slipped from $2,647.4B (11/18) to **$2,638.6B (12/2)** | REGINALD, GIBBS, LIQUID | combo:REGINALD/deposit-cost | [P] FRED |
| 12 | **QQQ** (bookmark: three falling months, October to December, seen only in 2000). Price basis: October -6.7%, November -4.7%, December -4.0% to 12/14. **2018 also fell in all three (-8.6, -0.3, -8.9).** The claim holds only if each month must fall about 4% or more | QUBE | combo:QUBE/base-rates | own vendor pull 14:02Z |
| 13 | **State Street** explores joint ventures or deals for parts of UBS (early, no approach). **Partners Group** says a State Street error put a false $32M loss on a data-center sale into a filing for its roughly $14B US retail fund | GIBBS, BROCK | combo:GIBBS/custody-banks | [P] Swissinfo (FT), Private Equity Wire 12/15 |
| 14 | 'Winning streak for US banks fades as threats to lenders' profits mount' (FT 12/15) | REGINALD | combo:REGINALD/bank-tape | title only |
| 15 | Dubai: 'investment group failures leave thousands chasing their savings' (FT 12/15); probably AIX Investment Group, whose Cayman issuer entered liquidation 10/30 | BROCK | combo:none | title and search summary only, page not read |
| 16 | Fed bans two former bank employees for embezzlement (Bank of Hawaii, Frost), 12/11; no amounts | REGINALD | combo:none | [P] Fed |
| 17 | Texas grid audit clears 344 large-load projects, disqualifies 18 | WATT | combo:WATT/ercot-large-loads | title only |
| 18 | SanDisk flags softer consumer demand over two to three months; flat to lower 2027 bit demand (TrendForce) | VULCAN | combo:VULCAN/memory | title only |
| 19 | Bank of Korea minutes: inflation above target before easing next year; split on hike pace | SAM | combo:SAM/asia-rates | title only |
| 20 | Unnamed downtown Honolulu office building awaits auction after foreclosure (Pacific Business News) | CREED | combo:CREED/named-cases | title only; building not found by my search, so no case entry |

**Repeats, not new:** Royal Caribbean's two ships, CoreWeave loan, China property -22.1%, Car-Mart sale talks, Principal outage (now on 20261215-007), Toll Brothers, Micron and copper price titles. **Stale:** 'Houthis attacked Yanbu' is September 24; Bloomberg on Yanbu tankers is August 3.
