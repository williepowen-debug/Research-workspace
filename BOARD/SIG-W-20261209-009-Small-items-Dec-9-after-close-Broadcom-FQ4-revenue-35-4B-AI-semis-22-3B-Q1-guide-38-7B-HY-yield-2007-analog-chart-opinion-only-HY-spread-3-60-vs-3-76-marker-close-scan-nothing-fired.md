---
signal_id: "SIG-W-20261209-009"
date: "2026-12-09"
timestamp: "2026-12-09T22:01:07Z"
dispatched: "2026-12-09T22:01:07Z"
source: "SEC EDGAR Broadcom 8-K accession 0001730168-26-000089 Ex. 99.1, accepted 21:17:56Z (P); chart image supplied by Will 14:37 ET; FRED BAMLH0A0HYM2EY, BAMLH0A0HYM2, DGS5 through 12/08 read 19:4xZ; vendor yfinance 21:59:30Z"
origin: ["WALTER EDGAR watch", "Will-supplied image, 14:37 ET"]
action: []
info: ["VULCAN", "LIQUID", "BROCK", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.85
confidence_language: "Broadcom figures from its own release; chart claim is a third-party opinion; 2007 spread levels are WALTER's recollection, not checked (FRED keeps about three years of ICE data)"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "AI_INFRA"
entities: ["Broadcom", "great_martis", "ICE BofA US High Yield Index", "BAMLH0A0HYM2EY"]
word_count: 254
dispatch_note: "Small items. Broadcom is ROUTINE: results, no registered line. The chart is logged as opinion per Will's 14:37 ET question, not as evidence. Close scan against boot thresholds: VIX 20.73 (day high 23.33); KRE 65.15 close (-0.7%, day low 64.26); EURUSD 1.090 about 3.8% above HANS-T-11 1.05, watch carried; nothing fired."
event_window: "open"
---
# Small items, 12/9 after the close: Broadcom FQ4 revenue $35.4B (+97% y/y), AI semiconductor revenue $22.3B (+245%), Q1 FY27 guide $38.7B with AI $26.0B (8-K 16:17 ET); a public chart (great_martis, 02:25Z 12/9) overlays the 2026 junk-bond yield on 2007's pre-crisis path, an opinion with one analog, while the risk premium was 3.60 points on 12/8 against LIQUID's 3.76 marker; close scan nothing fired

# Small items, 12/9 after the close

| # | Item | Theme | Source | Grade |
|---|---|---|---|---|
| 1 | **Broadcom FQ4 (to 11/1/2026):** revenue $35.4B (+97% y/y); AI semiconductor revenue $22.3B (+245%); non-GAAP EPS $3.91; free cash flow $13.3B; dividend +11% to $0.72. **Q1 FY27 guide:** revenue about $38.7B (+100%), AI semiconductors $26.0B, non-GAAP operating margin about 66% | combo:VULCAN/ai-capex | Broadcom 8-K Ex. 99.1, 16:17 ET | owner's to grade |
| 2 | **Public chart, junk-bond yield 2026 vs 2007** (great_martis, TradingView, 02:25Z 12/9): ICE BofA US High Yield effective yield, Aug-Dec 2026 (about 7% to 8.47%) drawn against Jan 2007-Jul 2008; claims the same spike, triangle, breakout and pause as late 2007 before the crisis surge past 11%. WALTER's check: from 9/1 to 12/8 the yield rose 1.29 points, the risk premium (OAS) 0.95 (2.65 to 3.60), the 5-year Treasury 0.29, so most of the rise is spread. Caveats: one analog; different axis scales; in late 2007 the premium was roughly 5-6 points (recollection, unchecked), so the same yield carries less stress today; the Fed was cutting then and is hiking now. Relevant line: LIQUID's 3.76 HY marker, 3.60 on 12/8 | combo:LIQUID/hy-spread | image via Will; FRED | opinion, not evidence |
| 3 | Close scan (vendor 16:00-16:55 ET): S&P 7,258 (flat, day low 7,157 after the Fed); VIX 20.73 (day high 23.33); KRE 65.15; WAL 64.25; OZK 45.26; 10-year 4.94%; Brent BZG27 90.12; EURUSD 1.090. Nothing fired | combo:RED/scan | vendor | read only |
