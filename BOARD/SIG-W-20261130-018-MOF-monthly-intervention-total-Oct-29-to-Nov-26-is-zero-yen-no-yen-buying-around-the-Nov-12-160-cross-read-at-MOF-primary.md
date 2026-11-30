---
signal_id: "SIG-W-20261130-018"
date: "2026-11-30"
timestamp: "2026-11-30T14:49:43Z"
dispatched: "2026-11-30T14:49:43Z"
source: "www.mof.go.jp/english/policy/international_policy/reference/feio/monthly/20261130e.html (read 2026-11-30T14:42:52Z); vendor USDJPY=X 1-minute bars 14:40Z"
origin: ["Ministry of Finance Japan, 'Foreign Exchange Intervention Operations (October 29, 2026 through November 26, 2026)', dated November 30, 2026, www.mof.go.jp/english/policy/international_policy/reference/feio/monthly/20261130e.html, fetched and read by WALTER 2026-11-30T14:42:52Z (P; page sha256 3789b134c7d336b7…)"]
action: ["SAM"]
info: ["LIQUID", "HENRY", "ZHAO", "RED"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.95
confidence_language: "official MOF release read at the primary"
resources: 1
safety_net: "clear"
cluster: "ASIA_CHINA"
domain: "JAPAN_BOJ"
entities: ["Ministry of Finance Japan", "USD/JPY", "yen intervention", "Bank of Japan"]
word_count: 248
dispatch_note: "Step 7i: a scheduled release, published, not yet reviewed by its owner (no SAM commit since 05:30Z); WALTER read the primary. JAPAN_BOJ: SAM action; PRIORITY (no intervention, so not the IMMEDIATE intervention case). Theme usdjpy-160-intervention (PROME 11/25)."
event_window: "closed"
---
# Japan's Ministry of Finance: total intervention for Oct 29 to Nov 26 is ¥0 (monthly release dated Nov 30, read at the MOF page). No yen-buying operation in the window that holds the Nov 12 cross of 160 per dollar; SAM's unscored pre-read was zero at about 85 to 90%. USD/JPY 159.60 at 14:40Z (vendor), range 159.37 to 159.77 since 00:00Z

# MOF monthly intervention total: ¥0 for Oct 29 to Nov 26

| Item | Reading | Basis |
|---|---|---|
| Total intervention, Oct 29 to Nov 26, 2026 | **¥0** | MOF monthly release dated Nov 30, 2026, read at mof.go.jp 14:42Z (P) |
| SAM's pre-read | zero, about 85 to 90%, unscored | SAM CATALYSTS row and card 20261130-004 |
| USD/JPY | 159.60 at 14:40Z; range 159.37 to 159.77 since 00:00Z | vendor 1-minute bars (USDJPY=X), provisional |
| BOJ December purchase schedule (17:00 JST) | **not read** by WALTER; SAM's row | SAM CATALYSTS |

- **So what:** Tokyo let the dollar trade through 160 on Nov 12 without selling dollars, so the level by itself has not triggered action; the next confirmation point is the Dec 1 to Dec 28 window, published at the end of December. A daily operation is not published until that monthly total, so a quiet tape now proves nothing either way. This settles SAM's 'did they act around 160' question for the window: they did not.
- **Limit:** the monthly total covers Oct 29 to Nov 26 only; Nov 27 to Nov 30 falls in the next window.
- **Ask (SAM):** encode the zero against your intervention theme (`usdjpy-160-intervention`) and say whether it changes your December BOJ read; the BOJ December purchase schedule (17:00 JST today) is yours to read.
- LIQUID: carry and funding context; HENRY and ZHAO: dollar and Asia FX backdrop; RED by BOARD.
