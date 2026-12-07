---
signal_id: "SIG-W-20261207-011"
date: "2026-12-07"
timestamp: "2026-12-07T18:36:22Z"
dispatched: "2026-12-07T18:36:22Z"
source: "flood_alerts.py run 2026-12-07 about 18:35Z (NWS/NWPS); fetch.py FRED pull 18:35Z; yfinance five-minute bars 18:35Z; SEC EDGAR submissions JSON 18:36Z"
origin: ["WALTER 7j flood check before closeout", "WALTER session-end threshold scan", "WALTER EDGAR check"]
action: []
info: ["AEOLUS", "CORAL", "VULCAN", "LIQUID", "HANS", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "gauge and FRED values read from source; market levels are vendor intraday quotes"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["COCF1", "SNFF1", "ASTF1", "St. Johns River", "BAMLH0A0HYM2", "VIX", "KRE", "EURUSD", "HANS-T-11", "Nvidia", "NT 10-Q"]
word_count: 317
dispatch_note: "Small-items fold; flood rows unchanged in kind fold here per 7j."
event_window: "closed"
---
# Small items Mon 12/7 closeout: flood re-read (Cocoa 17.44 ft still above its 17.2 homes line, falling slowly; Sanford 9.02 and Astor 4.15 under lines); session-end scan: no fire, 12/04 HY OAS posted 3.55 (+7 bp); Nvidia 10-Q still not filed at 18:36Z

# Small items, Mon 12/7 closeout (about 13:36 ET): flood re-read unchanged in kind; session-end threshold scan: nothing fired, the 12/04 HY OAS posted at 3.55 (+7 bp); Nvidia 10-Q still not filed

| # | Item | Tag | Status |
|---|---|---|---|
| 1 | **Flood re-read (flood_alerts.py 18:3xZ):** five Florida Flood Warning UPDATEs (Lake/Volusia, Brevard, Seminole), RECORD word matches only. Lines: **Cocoa (COCF1) 17.44 ft at 17:15Z, above the AEOLUS 17.2 homes line where it has been since registration (17.84 on 12/02, 17.66 on 12/04), forecast 17.4 by 12/8 00Z, falling slowly**; Sanford (SNFF1) 9.02 at 17:30Z, forecast max 9.0, under the 9.5 wake line; Astor (ASTF1) 4.15, forecast max 4.2, under 4.5. No new Florida warning, no flash flood emergency, no observed or forecast record level read; nothing new in California | combo:AEOLUS/florida-flood | Re-read, unchanged in kind (cards 20261204-013, 20261206-003) |
| 2 | **Session-end threshold scan (18:35Z):** HY OAS **3.55 for 12/04** (FRED, posted since boot; +7 bp from 3.48: the +25 bp single-session net NOT reached; 12/04 UNKNOWN is now resolved); CCC 13.58 (12/04; RED-FT-07 fired-banked, no new event); VIX 23.84 at 12:20 ET, high 24.71 (+3.04 vs 21.67 [12/04]; lines >30 or +5: not reached); S&P 500 7,224 (-1.00%); KRE 65.99 (-1.17%, low -1.35%; >3% line not reached); WAL 64.83 (-1.92%), ZION 59.53 (-0.82%); EURUSD 1.088 (HANS-T-11 <1.05: about 3.5% above, near-trigger watch carried); Brent BZG27 90.80 (-0.91%), WTI 82.31; TTF 75.57 (-5.78%; HANS-T-07 L3 >100 not near); SOFR 3.91 [12/04] minus IORB 3.90 = 1 bp; T5YIFR 2.10 [12/04]; claims 181K [w/e 11/28]. Vendor intraday quotes, not closes | combo:none | No fire; raw in research/2026-12-07_walter-desktop-boot/scan-end-*.txt |
| 3 | **Nvidia 10-Q:** EDGAR submissions at 18:36Z show the NT 10-Q (12/04 21:45Z) still newest; no 10-Q, no 8-K. Due Wed 12/9. WALTER is closing out, so nothing watches EDGAR until the next session | combo:VULCAN/nvda-10q | Not filed |
