---
signal_id: "SIG-W-20261209-006"
date: "2026-12-09"
timestamp: "2026-12-09T16:25:35Z"
dispatched: "2026-12-09T16:25:35Z"
source: "HOMER STATUS 12/09 (NAR issuer read 10:00 ET, commit 3bb0191cb4); BRENT demand_destruction/data/eia_2026-12-09.md (EIA files, commit 79017d6b1c); vendor yfinance 2026-12-09T16:23:46Z; SEC EDGAR NVDA 16:23:52Z (P); EIA v2 API read by WALTER 16:24Z still showed week ending 11/27"
origin: ["WALTER calendar pass (owner-completed releases)"]
action: []
info: ["HENRY", "REGINALD", "CORAL", "LIQUID", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.85
confidence_language: "figures as the owners read them at the issuer; WALTER did not re-read either release"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MACRO_INFLATION"
entities: ["NAR", "existing-home sales", "HOM-09", "EIA", "Cushing", "SPR", "Nvidia"]
word_count: 208
dispatch_note: "Step 7i, owner-completed: HOMER graded NAR at the issuer at 10:06 ET and BRENT filed the WPSR at 11:1x ET; remaining duty is routing to non-owners. WALTER was idle from about 10:2x ET to 11:23 ET and did not card either at release; Will's 11:23 ET message started this pass. Cushing 24.491M is 22% above the 20M boundary #3 line: not a near-trigger. EIA v2 API still showed week 11/27 at 16:24Z (BRENT used EIA's files; ir.eia.gov returned an 'Access Restricted' page to WALTER, not retried)."
event_window: "open"
---
# Small items, 12/9 late morning: two releases already graded by their owners: NAR November existing-home sales 3.49M a year (-6.2% on October, -14.7% on a year ago, NAR's lowest since July 2010; median $409,400, -0.1% a year; HOMER graded HOM-09 HIT at 10:06 ET); EIA week ending 12/4: Cushing 24.491M bbl (-0.532M, 4.5M above the 20M line), commercial crude +2.362M to 424.555M, distillate +5.894M, refinery use 97.7% (BRENT filed 11:1x ET); nothing fired at 16:23Z

# Small items, 12/9 late morning: owner-graded releases

| # | Item | Theme | Source | Grade |
|---|---|---|---|---|
| 1 | **NAR November existing-home sales 3.49M a year**, -6.2% on October (revised 3.75 to 3.72M), -14.7% on a year ago; all four regions down (West -21.3% a year); inventory 1.50M, 5.2 months; median $409,400, -0.1% a year (second yearly decline; October revised to -0.2%); distressed 3%. NAR: lowest since July 2010 (NAR's first-print superlative). HOMER: HOM-09 HIT | combo:HOMER/resale-volume | NAR via HOMER (issuer, 10:00 ET) | owner-graded |
| 2 | **EIA, week ending 12/4:** Cushing 24.491M bbl (-0.532M; 4.491M above the 20.0M line; year ago 21.604M); commercial crude 424.555M (+2.362M); distillate 112.703M (+5.894M); SPR 267.072M (-3.386M, fifth straight draw near 3M or more; BRENT: likely a new series low, not re-derived); refinery use 97.7% | combo:BRENT/us-balances | EIA files via BRENT | owner-filed; no registered line crossed in a new direction |
| 3 | Re-scan 11:05 to 11:20 ET: VIX 21.16 (day 20.61 to 23.1), S&P 7,262 (day 7,231 to 7,288), KRE 65.60, WAL 65.04, Brent BZG27 90.50, 10-year 4.98%; nothing fired. Nvidia: still no 10-Q on EDGAR at 16:23Z | combo:RED/scan; combo:VULCAN/nvidia-10q | vendor, EDGAR | absence as of the read |
