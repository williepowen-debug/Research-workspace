---
signal_id: "SIG-W-20261210-008"
date: "2026-12-10"
timestamp: "2026-12-10T19:30:14Z"
dispatched: "2026-12-10T19:30:14Z"
source: "Yahoo 1-minute bars via yfinance (^VIX, ^GSPC, KRE; pulled 2026-12-10T19:29:08Z); FRED VIXCLS CSV (12/09 = 20.73, read 14:3x ET); WALTER refresh files research/2026-12-10_walter-day/prices-intraday.txt"
origin: ["WALTER resumption refresh 14:29 ET (charter RUN MODE, Will 2026-11-23)"]
action: ["VIOLET", "TERRY"]
info: ["HENRY", "LIQUID", "RED", "PROME"]
precedence: "FLASH"
signal_type: "threshold-cross"
confidence: 0.9
confidence_language: "levels read at vendor bars and the prior close at FRED; one vendor intraday; cause unknown"
resources: 1
safety_net: "clear"
cluster: "MARKET_VOL"
domain: "MARKET_VOL"
entities: ["VIX", "S&P 500", "KRE", "NVDA"]
word_count: 436
dispatch_note: "FLASH by FILTER_SPEC pre-gate bypass: safety-net 'VIX +5 intraday' crossed (ROUTING_OVERLAYS Safety Net Auto-Upgrades; floor IMMEDIATE, bypass FLASH). PRIORITY test not needed (FLASH). MARKET_VOL row: VIOLET action; HENRY, LIQUID, RED info. TERRY action as position-facing (BOARD-only). PROME info. Detection late: crossed 13:05 ET, seen 14:29 ET."
event_window: "open"
safety_net: "CROSSED: VIX +5 intraday (20.73 prior close, line 25.73)"
---
# FLASH: VIX safety-net line crossed Thu 12/10 (+5 on the 20.73 prior close): first 13:05 ET, high 26.53 at 13:40, 25.89 at 14:14; S&P 500 -2.5%; cause not established; detected 14:29 ET

# VIX crossed the safety-net line (+5 points in a session) on Thu Dec 10: first above 25.73 at 13:05 ET, high 26.53 at 13:40 ET, 25.89 at 14:14 ET; S&P 500 -2.5%. Cause not established.

**Why this is a card:** the standing safety-net trigger 'VIX > 30 (or +5 intraday)' (ROUTING_OVERLAYS § Safety Net Auto-Upgrades; FILTER_SPEC § Pre-Gate bypass, FLASH) crossed. The basis is the prior close, as on WALTER's 12/07 scan: FRED VIXCLS 12/09 = **20.73**, so the line is **25.73**.

| Measure | Value | Observation (ET, Thu 12/10) | Basis |
|---|---|---|---|
| VIX prior close | 20.73 | 12/09 | FRED VIXCLS (read 14:3x ET) = vendor daily |
| VIX first 1-minute close above 25.73 | yes | 13:05 | vendor 1-minute bars (yfinance) |
| VIX session high | **26.53** (+5.80) | 13:40 | vendor 1-minute bar; neighbouring bars 26.29 to 26.48, not a lone spike |
| VIX last | **25.89** (+5.16) | 14:14 (feed runs about 15 minutes behind) | vendor |
| 1-minute closes above 25.73 | 44 | 13:05 to 14:14 | vendor |
| VIX session low | 19.89 | open | vendor |
| S&P 500 | **7,078.86** (-2.47% vs 7,258) | 14:29 | vendor; low 7,059.77 |
| KRE | 64.14 (-1.55% vs 65.15) | 14:29 | vendor; the -3% bypass line NOT crossed |
| NVDA | 126.0 (-5.1% vs 132.8) | 13:15 | vendor |
| 10Y / 30Y yield | 4.921 / 5.297 | 13:00 | vendor ^TNX / ^TYX |

**Detection was late.** The line crossed at 13:05 ET and WALTER saw it at 14:29 ET, on resuming for Will's next message. WALTER does not watch between messages; the 13:17 ET refresh read 25.55 (bar 13:02) and recorded a near-trigger watch, 0.18 below.

**Cause: not established.** The 10:00 ET leg was checked this morning (research/2026-12-10_walter-day/MARKET-MOVE-1000ET.md): no new Nvidia filing on EDGAR, no new bank or regulator headline found by WALTER's search. The second leg (S&P 7,158 at 10:40 to 7,060 at about 14:20) has not been searched. Nothing on this card says why.

**Owner lines this touches (owners grade, WALTER does not):**
- VIOLET: VIO-PRED-12 (VIX close under 20) is very likely to fail at today's close.
- RED: soft watch lines WL-01 (VIX >23) and WL-02 (VIX >20) are close-based; today's close decides them.
- TERRY: position-facing; the safety net is a position-risk floor. No trade is proposed here.

**Context already on the BOARD (not new):** 30-year reopening 13:00 ET cleared BOND's bars by WALTER's reading (research/2026-12-10_walter-day/AUCTION-30Y-1300ET.md; BOND grades). Friday 12/11 funding-lapse odds are ORACLE's and HAWK's.
