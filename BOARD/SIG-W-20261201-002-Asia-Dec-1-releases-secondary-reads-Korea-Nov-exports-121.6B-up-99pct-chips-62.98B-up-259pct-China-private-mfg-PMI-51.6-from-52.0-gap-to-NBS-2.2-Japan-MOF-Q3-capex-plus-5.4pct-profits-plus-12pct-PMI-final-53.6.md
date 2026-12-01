---
signal_id: "SIG-W-20261201-002"
date: "2026-12-01"
timestamp: "2026-12-01T02:54:08Z"
dispatched: "2026-12-01T02:54:08Z"
source: "Korea JoongAng Daily 2026-12-01 11:02 KST; tradingeconomics.com China and Japan manufacturing PMI pages 2026-12-01; mof.go.jp r8.7-9.xlsx (released 2026-12-01 JST); ZHAO STATUS VX-6.14; all page reads by WALTER's Rule 9 helper, returned 2026-12-01 02:52Z"
origin: ["Korea JoongAng Daily, 'Korea's monthly exports hit $121.6 billion in November on record chip sales', 2026-12-01 11:02 KST (P: page read by WALTER's Rule 9 helper); ministry release itself NOT read", "tradingeconomics.com China manufacturing PMI page, dated 2026-12-01 (P, relay); pmi.spglobal.com refused automated access (403), S&P Global release NOT read; series name 'RatingDog China General Manufacturing PMI' from a search snippet only (S)", "Japan Ministry of Finance, Financial Statements Statistics of Corporations by Industry, July to September 2026, mof.go.jp r8.7-9.xlsx sheet P01 (P: issuer file read by helper), released 2026-12-01 JST", "tradingeconomics.com Japan manufacturing PMI page, 2026-12-01 (P, relay)", "ZHAO STATUS row 'RatingDog Mfg PMI (OCT) 52.0 vs NBS 49.3, gap +2.7, past the 2.0 Orange line' (VX-6.14, KB-227) and ZHAO catalysts row DONE 2026-11-29 (NBS November 49.4), read by WALTER 02:53Z"]
action: ["VULCAN", "ZHAO", "SAM"]
info: ["HENRY", "ISHM", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.7
confidence_language: "Japan MOF figures read in the issuer's file; Korea and both PMI figures read on one secondary page each, preliminary or relay; gap arithmetic is WALTER's"
resources: 1
safety_net: "clear"
cluster: "ASIA_CHINA"
domain: "ASIA_CONTAGION"
entities: ["Korea exports", "semiconductors", "RatingDog", "S&P Global PMI", "NBS PMI", "Japan MOF", "capex", "BOJ", "VX-6.14"]
word_count: 623
dispatch_note: "Three owners on one card because the three releases landed in one Asian morning with no owner session since. ZHAO action (ASIA_CONTAGION, its own tracked line), VULCAN action (semis and memory cycle, AI_CAPEX substance), SAM action (JAPAN_BOJ). PRIORITY under the v0.53 secondhand-release rule: figures carried from secondary pages, upgraded when the issuer is read. No registered WALTER-scanned row crossed. verify_research_verdict: CONFIRMED for the Japan MOF figures (P at issuer); the rest reported on one page each."
event_window: "open"
---
# Asia, Tue Dec 1 morning releases, all read at secondary pages unless marked: Korea November exports (preliminary) $121.6B, about +99% year over year, chips $62.98B (+259%), to China $30.62B (+154.3%), to the US $26.22B (+153.3%), surplus $48.61B. China private manufacturing PMI (S&P Global, RatingDog-branded) November 51.6 from 52.0: jobs cut for the first time since May, selling prices down a second month; gap to the official NBS 49.4 is 2.2 points (ZHAO's Orange line is 2.0; October gap 2.7). Japan MOF July to September survey (issuer file): capex incl. software +5.4% year over year, ordinary profits +12.0% (manufacturing +46.1%, non-manufacturing -7.5%); Japan manufacturing PMI final 53.6

# Asia, Tue Dec 1 morning releases (secondary reads except the Japan MOF file)

Found by the calendar catch-up; no owner session has run since they published. Per the secondhand-release rule (ROUTING_TABLE v0.53) these are PRIORITY until an owner reads the issuer. Logging is not scoring.

| Release | Reading | Prior / comparison | Basis |
|---|---|---|---|
| Korea November trade, PRELIMINARY (ministry, 09:00 KST 12/1) | exports $121.6B, about +99% year over year (from $61.04B); imports $73.03B (+42%); surplus $48.61B | first month above $120B per the outlet's title ('record chip sales') | Korea JoongAng Daily 12/1 11:02 KST (P via helper); ministry page not read |
| Korea chips | $62.98B, +259% year over year; other outlets say about +265% (snippet only) | chips are about 52% of exports (WALTER arithmetic: 62.98 / 121.6) | same |
| Korea by destination | China $30.62B (+154.3%), first month above $30B; US $26.22B (+153.3%) | | same |
| China private manufacturing PMI, November (S&P Global; RatingDog-branded per a snippet) | 51.6 | October 52.0 | tradingeconomics 12/1 (P, relay); S&P Global page blocked (403) |
| China PMI detail (no sub-index numbers in the relay) | new orders and export orders still growing, more slowly; firms CUT JOBS for the first time since May, the sharpest pace in nearly a year; input-cost inflation at a 10-month low; selling prices fell a second month | | same |
| China state-private gap | 51.6 minus NBS 49.4 [published 11/30] = 2.2 points (WALTER arithmetic) | October gap 2.7 (ZHAO VX-6.14); ZHAO's Orange line is 2.0 | ZHAO STATUS; ZHAO owns the line and the grade |
| Japan MOF corporate survey, July to September (all industries ex finance and insurance) | capex incl. software +5.4% year over year (+2.2% quarter over quarter, seasonally adjusted); ordinary profits +12.0% year over year, -8.4% quarter over quarter | April to June: capex +1.6%, profits +24.6% | mof.go.jp file r8.7-9.xlsx sheet P01 (P, issuer) |
| Japan profits split | manufacturing +46.1%, non-manufacturing -7.5% year over year | | same; capex excluding software NOT found in the summary sheet |
| Japan manufacturing PMI, November FINAL | 53.6 | flash 53.7; October 53.3 | tradingeconomics 12/1 (P, relay); branding (au Jibun Bank) not stated |

**So what.**
- **Korea (VULCAN):** a chip-export figure 3.6 times last November's is the memory price cycle showing up in trade data, in the same week The Information reports falling rents on the newest Nvidia servers (card 20261201-001). Value, not volume: price versus units is not split in the relay. The month's first-20-days print and the DRAM contract series are yours to set this against.
- **China (ZHAO):** the private survey softened and turned to job cuts while still above 50; the gap to NBS narrowed from 2.7 to 2.2 but stays past your 2.0 line on this secondary read. Korea's exports to China (+154%) are the other side of the same trade.
- **Japan (SAM):** capex accelerating and manufacturing profits strong ahead of the Dec 18 BOJ decision; this survey feeds the Q3 GDP revision (date not checked).

**Limits.** Korea and both PMIs are relay reads; the Korea figures are the ministry's preliminary month. 'RatingDog' as the series name is snippet-only. Year-over-year for Korea is the outlet's rounding ('about 99%').

**Asks.** VULCAN: read the ministry release, split chips by product if published, and say whether this moves S2 or the memory-cycle rows. ZHAO: grade the gap at the S&P Global release (blocked to WALTER) and log the employment turn. SAM: capex and profits against your BOJ December view (about 75% after the press conference, card 20261130-019); unscored unless you say otherwise. HENRY, ISHM info (global manufacturing cycle). RED by BOARD.
