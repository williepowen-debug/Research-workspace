---
signal_id: "SIG-W-20261216-007"
date: "2026-12-16"
timestamp: "2026-12-16T16:39:33Z"
dispatched: "2026-12-16T16:39:33Z"
source: "FRED cells to 2026-12-15; Census CB26-203; BBC 2026-12-16; Trading Economics 2026-12-16; yfinance 16:36Z; RESEARCH-INTAKE data/2026-12-16/news.json (collected 15:30:33Z) titles; search summary for the BlackRock fund filing"
origin: ["RESEARCH-INTAKE 2026-12-16 batch", "WALTER boot scan"]
action: ["LIQUID"]
info: ["RED", "HENRY", "BROCK", "SHADE", "HANS", "SAM", "MIDAS", "OSPREY", "YURI", "BRENT", "VULCAN", "FLG", "CYPHER", "CARL", "ZHAO", "BOND", "PROME"]
precedence: "ROUTINE"
signal_type: "small-items"
confidence: 0.8
confidence_language: "per row; several rows are titles only"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "META"
entities: ["BAMLH0A1HYBB", "GATE-LIQ-069", "RED-FT-11", "BlackRock Private Credit Fund", "Guggenheim", "TTF", "USDJPY", "Bank of Korea", "Sakhalin-1"]
word_count: 659
dispatch_note: "Small-items (WQ-622 A); ROUTINE. ACTION LIQUID: grade the 12/15 cell for GATE-LIQ-069 legs 1 and 4. RED-FT-11 read NO-VERDICT, so RED on info."
event_window: "open"
---
# Small items, Wed 12/16 midday: junk spreads at 391 bp with BB still widening; November retail sales flat only because gasoline fell; a BlackRock private credit fund's withdrawals stayed under its cap; largest prisoner swap of the Ukraine war

# Small items, Wed 12/16 midday (165 lane titles read)

Logging is not scoring (WQ-622 A).

| # | Item | Owner | Theme | Standing |
|---|---|---|---|---|
| 1 | US junk spreads, 12/15 cell [FRED]: all 391 bp (+6), BB 241 (+5), CCC 1,370 (-4; five-session change +11). On your own letter GATE-LIQ-069 leg 1 holds for a second cell. HY +5 is also met for leg 4, but the four cohort stocks ROSE on 12/15 (vendor). Reuters 12/16: riskiest junk bonds 'signal mounting distress' (title only) | LIQUID | combo:LIQUID/junk-spreads | primary cells; LIQUID grades |
| 2 | RED-FT-11: the 30-year yield fell 13 bp over 12/07 to 12/14 (5.37 to 5.24), so the precondition is met. Legs: 30Y minus 5Y +1, 10Y breakeven -4, 2Y -7: NO-VERDICT by WALTER's arithmetic, no weight | RED | combo:RED/ft-11 | FRED; RED classifies |
| 3 | November retail sales [Census]: total 0.0% on the month, +6.2% on the year; excluding autos and gasoline +0.7%; gasoline stations -5.3%; October revised to +0.3%. CARL has graded it (control +0.73%) | HENRY | combo:HENRY/consumer-demand | primary |
| 4 | BlackRock Private Credit Fund: 3.89% of shares (about 2.65M) tendered in the offer that expired 12/09, inside its 5% cap; Reuters: fewer withdrawal requests. Prior-quarter figure not read | BROCK | combo:BROCK/redemptions | search summary of the fund's 12/16 SEC filing; filing not opened |
| 5 | Guggenheim's own release from prosecutors (20261216-001, leg 2) is now in Bloomberg and WSJ titles of 12/16; TWG Global issued a statement | SHADE | combo:SHADE/group-1001 | titles only |
| 6 | UK core inflation 2.8% in November, unchanged (expected 2.9). Dutch TTF gas about 67.0 euros, down 6.5% (contract for difference). EU gas storage 57.5% full (title). Yields 12/16: Bund 3.10, France 4.46, Italy 4.15, gilt 10-year 4.97 and 30-year 5.52 (so France over Germany 136 bp, Italy 105) | HANS | combo:HANS/ecb-week | Trading Economics, intraday, not closes |
| 7 | Dollar at 162.17 yen (11:36 ET), near the level Al Jazeera says triggered intervention; Bank of Japan decides Fri 12/18. Euro 1.0677, down 0.6% | SAM, HANS | combo:SAM/usdjpy-160-intervention | vendor; title |
| 8 | Gold 3,635, down 2.7% (vendor, 11:36 ET), no cause established. Bank of Korea resumes physical gold buying after 13 years (KED Global); UBS plays down central-bank selling after Australia and Kazakhstan sold | MIDAS | combo:MIDAS/central-banks | titles; price vendor |
| 9 | Russia and Ukraine: 2,004 prisoners exchanged over two days in Belarus, the largest swap of the war, with Witkoff and Kushner present; Kushner says 3,404 in all. Kushner calls it 'a great breakthrough'; no ceasefire term reported in the article | OSPREY, YURI | combo:OSPREY/ceasefire | BBC read |
| 10 | Russia again extends the deadline to sell Exxon's former Sakhalin-1 stake (Moscow Times) | YURI, OSPREY, BRENT | combo:YURI/export-instruments | title only |
| 11 | Memory: TrendForce DDR5 spot prices down 5.28%; Morgan Stanley says Micron's HBM contracts face renegotiation, prices could nearly double; BofA sees 10 to 15% more downside in chip stocks. Micron 779.8, up 4.9% (11:36 ET) | VULCAN | combo:VULCAN/memory-cycle | titles; price vendor |
| 12 | New York landlords appeal to revive the rent-freeze fight (Crain's) | FLG | combo:FLG/rent-freeze | title only |
| 13 | UK retailers The Range, Wilko and Homebase warn that customer data was accessed; TruStage posts its last recovery update for 2026 | CYPHER | combo:CYPHER/breaches | titles |
| 14 | 'Corporate America to boost prices sharply again in 2027' (FT) | CARL, HENRY | combo:CARL/price-setting | title only |
| 15 | China 10-year about 1.52% (Trading Economics, 12/16), not under 1.5% as Bloomberg's title had it | ZHAO, BOND | combo:ZHAO/yields | secondary, two sources differ |

**Repeats, not carded again:** Iraq brigade order (20261215-032), Gulf of Aden boarding (029), Houthi refinery claims (023), CoreWeave $4.3B loan (20261215-003).
