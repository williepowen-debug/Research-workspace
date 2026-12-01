---
signal_id: "SIG-W-20261201-019"
date: "2026-12-01"
timestamp: "2026-12-01T14:46:47Z"
dispatched: "2026-12-01T14:46:47Z"
source: "tradingeconomics.com US manufacturing PMI page read 2026-12-01T14:46:04Z; helper report on European finals (TE country pages, fx.co); S&P Global primary not read (403)"
origin: ["tradingeconomics.com/united-states/manufacturing-pmi, read by WALTER 2026-12-01T14:46:04Z (P, secondary): 'decreased to 53.80 points in November from 54.90 points in October'", "Rule 9 helper report 2026-12-01 (scratchpad helper-releases.md): European finals at tradingeconomics.com country pages (P, secondary) and fx.co (P); pmi.spglobal.com refused with HTTP 403, not read", "SIG-W-20261123-019 (US flash 54.5, Germany flash 55.0)", "HANS registry THRESHOLDS.tsv HANS-T-02 row and HANS_T_FIRED_LOG HANS-F-005 (MET 2026-08-21, OPEN)"]
action: ["ISHM", "HANS"]
info: ["CARL", "HENRY", "LABOR", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.8
confidence_language: "one secondary publisher for each figure, dated pages; S&P Global primary unread; composition unread"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "INDUSTRIAL_CYCLE"
entities: ["S&P Global", "HCOB", "US manufacturing PMI", "Germany manufacturing PMI", "euro area manufacturing PMI", "HANS-T-02", "ISHM R1"]
word_count: 356
dispatch_note: "INDUSTRIAL_CYCLE release day would default IMMEDIATE; PRIORITY under the v0.53 secondhand-release rule (a final, but read only at a secondary page; headline says so). No registered row newly fired: HANS-T-02 is a held state (re-entry). ACTION ISHM (R1 successor) and HANS (European finals and its rows)."
event_window: "open"
---
# SECONDARY READ (S&P Global release not read, its site refuses this box): US manufacturing PMI November FINAL 53.8 (flash 54.5, October 54.9) per TradingEconomics 09:46 ET; a 0.7 downward revision from the flash, still expansion. Overnight finals (TradingEconomics, helper): Germany 55.1 (flash 55.0, October 54.2), euro area 53.0 (54-month high), UK 53.0, Spain 52.3, Italy 50.6, France 47.6. New orders, output, stocks and prices NOT read: ISHM's R1 cannot grade on the headline

# November manufacturing PMI finals: US 53.8 after a 54.5 flash; Germany 55.1

| Series (S&P Global / HCOB, November) | Final | Flash | October | Read |
|---|---|---|---|---|
| **United States** | **53.8** | 54.5 | 54.9 | TradingEconomics 14:46:04Z (P, secondary) |
| Germany | 55.1 | 55.0 | 54.2 | TradingEconomics and fx.co via helper (P) |
| Euro area | 53.0 (54-month high per TE) | 52.9 | 52.7 | TE via helper (P) |
| United Kingdom | 53.0 | 52.7 | 52.8 | TE via helper (P) |
| Spain | 52.3 (consensus 52.7) | none | 52.2 | TE via helper (P) |
| Italy | 50.6 (consensus 49.8) | none | 49.4 | TE via helper (P) |
| France | 47.6 | 47.9 | 49.5 | TE via helper (P) |
| Japan (card 002) | 53.6 | 53.7 | 53.3 | RTTNews via helper (P) |

- **So what:** the US factory headline cooled for a second month and was revised down 0.7 from the flash; October's flash-to-final revision was also down (1.1). Europe's finals went the other way, with Germany at its strongest since March 2022 (TE's wording) and France still contracting. One month; no trend word.
- **ISHM R1 (WQ-643 A, live at this final):** its branches need composition (orders and output faster than October plus broadening, or orders contracting with a precautionary stock build); WALTER has only the headline. Missing composition is CANNOT-FIRE on R1's own letter until ISHM reads S&P's release.
- **HANS-T-02 (German manufacturing above 52, two prints):** MET and OPEN since 8/21 (HANS-F-005); 55.1 is a re-entry inside the held state, not a new fire. HANS-T-01 (below 47) is not near. HANS owns both.
- **Not read:** S&P Global's US and euro releases (pmi.spglobal.com HTTP 403); prices-paid and employment sub-indexes, which are CARL's and LABOR's legs. The ISM print at 10:00 ET follows on its own card.

**Asks.** ISHM: grade R1 at the S&P release (composition) or record CANNOT-FIRE. HANS: log the European finals against T-01/T-02 (state unchanged on WALTER's reading). CARL, LABOR, HENRY info. RED, PROME by BOARD.
