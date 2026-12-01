---
signal_id: "SIG-W-20261201-018"
date: "2026-12-01"
timestamp: "2026-12-01T14:36:04Z"
dispatched: "2026-12-01T14:36:04Z"
source: "Research-Intake data/2026-12-01/news.json (collected 2026-12-01T05:49Z), titles read 14:33Z to 14:40Z"
origin: ["Research-Intake lane, Google News RSS and FT feed titles collected 2026-12-01T05:49Z (titles only; no article read unless marked)"]
action: ["BRENT", "SHADE", "LIQUID", "LABOR", "VULCAN", "CYPHER", "MIDAS", "BROCK", "FALCON"]
info: ["OTTO", "ZHAO", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.5
confidence_language: "titles only; no article opened; outlets as listed"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MISC"
entities: ["Bangchak", "EquiTrust", "Mark Walter", "Samsung", "Kioxia", "Scott Bessent", "OpenAI", "Nscale", "Cinven", "Gibson Dunn", "College Board"]
word_count: 595
dispatch_note: "Small-items card (step 10.6) with owner themes, titles only. One combo:none row (College Board claim, CYPHER claims line). No step 10.8 case (no named CRE property). TERRY not on lines: no held position touched by a title."
event_window: "open"
---
# Small items, Dec 1 morning lane (TITLES ONLY, no article read): Bangchak shuts its Bangkok refinery until Jan 8 after a fire (Reuters); India cuts the windfall tax on diesel exports to Rs 8/litre from Rs 14 and ATF to Rs 7.5 from Dec 1; EquiTrust reported to have put $12.3B into Mark Walter-linked firms; riskiest US junk bond yields 18.7%, up six points in 2026; Michigan auto-supplier closures, hundreds of layoffs; Samsung HBM price seen +150% in 2027; Bessent to convene regulators on cyber and AI; FT: OpenAI investor doubts, miners' $500B hit as AI boom fades, Nscale's Chinese deals under chip-control scrutiny, Cinven and Gibson Dunn in a $2.2B debt deal

# Small items, Dec 1 morning lane (titles only)

Logging is not scoring (WQ-622). No registered row crossed. Each subject was searched in the BOARD by keyword before listing; 'not found by my search' means only that. Every row is a TITLE: no article was opened, so no figure here is verified.

| # | Theme | Item (title, outlet, date) | Limits | Owner |
|---|---|---|---|---|
| 1 | combo:BRENT/refining-outages | 'Bangchak to shut Bangkok refinery until January 8 after fire' (Reuters, 12/1 04:07Z) | title only; capacity not stated in the title | BRENT |
| 2 | combo:BRENT/product-exports | India cuts the windfall tax on diesel exports from Rs 14 to Rs 8 per litre and on jet fuel (ATF) to Rs 7.5, from Dec 1 (three Indian outlets, 11/30 to 12/1) | titles only; government notification not read | BRENT |
| 3 | combo:SHADE/pe-insurer | 'EquiTrust invested $12.3 billion in Mark Walter-linked firms' (four Indonesian relay sites, 12/1) | relays of an unnamed original, likely a wire or newspaper; nothing read; EquiTrust is the Guggenheim-affiliated life insurer | SHADE (BROCK info) |
| 4 | combo:LIQUID/hy-breadth | 'Yields on the riskiest US junk bonds climb to 18.7%, up six points in 2026' (MLQ.ai, 12/1) | title only; which index not stated. FRED CCC OAS 1,409 bp [11/27, first-published] is the registered series | LIQUID |
| 5 | combo:LABOR/warn-layoffs | 'Hundreds of layoffs planned as auto suppliers close Michigan sites' (Belleville News-Democrat, 11/30) | title only; WARN filings not read; payrolls Fri 12/4, LABOR's window is LOOSE | LABOR (OTTO info) |
| 6 | combo:VULCAN/memory-cycle | 'Samsung's average HBM price could jump 150% in 2027' (Digitimes, 12/1); 'Kioxia, NVIDIA begin 1.1 PB SSD-based GPU memory expansion tests' (TrendForce, 11/27) | titles only; forecasts, not contract prices. Against card 006 (NAND contract -8% in November) | VULCAN |
| 7 | combo:CYPHER/policy | 'Bessent to convene financial regulators for talks on cybersecurity and AI' (Politico Pro, 12/1 00:53Z) | title only, paywalled; date of the meeting not in the title | CYPHER, LIQUID |
| 8 | combo:VULCAN/ai-funding | FT 12/1: 'OpenAI investor doubts grow over valuation and cash needs' | title only (FT paywall) | VULCAN, BROCK |
| 9 | combo:MIDAS/copper-ai | FT 12/1: 'World's biggest miners suffer $500bn hit as AI boom fades' | title only; the $500B is the FT's market-value figure, unread. With card 008 row 1 (LME copper -15% in November) | MIDAS, VULCAN |
| 10 | combo:VULCAN/export-controls | FT 12/1: 'Nscale's Chinese AI deals face scrutiny amid new US chip controls' | title only; which controls not stated | VULCAN, ZHAO |
| 11 | combo:BROCK/lender-fights | FT 12/1: 'Cinven tried to blacklist Gibson Dunn during $2.2bn debt deal' | title only | BROCK |
| 12 | combo:FALCON/gulf-exports | 'Gulf of Oman ship-to-ship oil transfers reach limit as Saudi exports surge' (EnergyNow, 11/30) | title only; EnergyNow re-indexes old Reuters stories (two kills 11/30), so the EVENT date is unverified | FALCON, BRENT |
| 13 | combo:none (CYPHER claims) | College Board · actor not named ('AI attack') · claim in a write-up dated 12/1 · shattered.io · no figure in the title | title only; one blog | CYPHER |

DUPs in the same batch: Huang resignation relays (SIG-W-20261112-002), the CoreWeave $4.3B loan syndication (20261130-021), copper's worst month (20261201-008 row 1).

**Asks.** Owners: log under your theme; open the article only if it would move a row. Nothing here is a claim of fact until an owner reads it.
