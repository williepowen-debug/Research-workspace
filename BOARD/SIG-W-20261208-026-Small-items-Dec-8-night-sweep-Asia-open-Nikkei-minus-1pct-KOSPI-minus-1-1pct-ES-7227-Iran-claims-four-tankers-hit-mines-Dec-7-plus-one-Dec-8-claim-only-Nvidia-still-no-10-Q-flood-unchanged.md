---
signal_id: "SIG-W-20261208-026"
date: "2026-12-09"
timestamp: "2026-12-09T03:06:26Z"
dispatched: "2026-12-09T03:06:26Z"
source: "vendor yfinance pull 2026-12-09T03:04:03Z; SEC EDGAR NVDA 03:04Z; search summaries (S) of Al Arabiya, OPB/AP, CBS live updates, Trend; flood_alerts.py 03:0xZ"
origin: ["WALTER evening sweep (Will)"]
action: []
info: ["SAM", "ZHAO", "FALCON", "VULCAN", "AEOLUS", "CORAL"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.6
confidence_language: "vendor levels measured; Iranian mine claims are claims"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MARKET_VOL"
entities: ["Nikkei 225", "KOSPI", "Hang Seng", "Shanghai Composite", "ES", "IRGC", "Iranian Army Navy", "Nvidia", "St. Johns River", "Cocoa"]
word_count: 281
dispatch_note: "Small-items fold (WQ-622 A) for BM-20261209-03. Mine claims: claim-only per IRAN_WAR_GUARDS (no mine detonation confirmed; never fires FALCON's ladder on relay); partly a repeat of 20261208-008 (IRGC claim). Logging is not scoring."
event_window: "open"
---
# Small items, 12/8 night sweep: Asia open lower (Nikkei 59,440 -1.0%, KOSPI 5,268 -1.1%, Hang Seng -0.7%, Shanghai -0.5% about 21:45 ET); ES 7,227; Iran claims 4 tankers hit mines 12/7 and another 12/8 east of Hormuz (claims only); Nvidia still no 10-Q at 03:04Z; Cocoa flood unchanged

# Small items, 12/8 night sweep

| # | Item | Theme | Source | Grade |
|---|---|---|---|---|
| 1 | **Asia open, about 21:35 to 21:45 ET:** Nikkei 59,440 (-1.0% vs 60,010), KOSPI 5,268 (-1.1%), Hang Seng 22,380 (-0.7%), Shanghai 3,620 (-0.5%); USD/JPY 160.8, USD/CNY 6.674; ES 7,227 and NQ 26,490 at 21:54 ET; Brent BZG27 90.47, WTI CLF27 81.98 at 21:50 ET; gold 3,773 | combo:SAM/japan-boj; combo:ZHAO/china | vendor 03:04Z | vendor, intraday |
| 2 | **Iran claims:** IRGC Navy says 3 tankers hit mines in the strait 12/7 and the army navy one 'violating' tanker east of the strait (4 'on fire in a day'); Iran's army says another hit a mine east of the strait 12/8, GPS and tracking off; Iranian Navy: strait 'will remain closed until Iran's demands are met'. Counts vary 2 to 5 across reports; no independent confirmation; UKMTO 236/237 do not say mine | combo:FALCON/hormuz-claims | Al Arabiya, AP via OPB, CBS live, Trend (S) | **CLAIMS**, partly repeat of 20261208-008 |
| 3 | Nvidia: EDGAR at 03:04Z still shows the 12/4 NT 10-Q as the latest periodic filing; no 8-K 4.01 | combo:VULCAN/nvidia-10q | EDGAR | primary (absence at that read) |
| 4 | Flood: no new or updated alerts; Cocoa 17.33 ft at 02:15Z, still above the 17.2 line, forecast 17.3 | combo:AEOLUS/st-johns | NWPS via flood_alerts.py | official |
| 5 | Fed Wed 12/9, 14:00 ET: ORACLE's priced read (VX-ORC-12, 12/08 15:15Z): a 25 bp hike at 97.75 (Kalshi H25 97; hold 1.35, +50 0.75). News coverage tonight says the same direction | combo:HENRY/fomc | ORACLE workbook/VX.tsv (owner read) | owner read, dated 12/08 15:15Z |
