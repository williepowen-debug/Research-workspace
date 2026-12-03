---
signal_id: "SIG-W-20261203-005"
date: "2026-12-03"
timestamp: "2026-12-03T15:38:07Z"
dispatched: "2026-12-03T15:38:07Z"
source: "QUBE packet AGENTS/WALTER/inbox/2026-12-02_from-QUBE_23x5-trading-primary-check.md and QUBE's evidence file AGENTS/QUBE/collection/events/TRADING_HOURS_CHECK.md (primary documents: NYSE Arca RM-26-08 2026-11-10; SEC releases 34-105199, 34-104563, 34-106968, 34-107023, 34-107040; Nasdaq DN2026-3, DN2026-8, ETA2026-56, ETA2026-73; UTP alerts 2026-20, 2026-24; CTA FAQ v1.3; DTCC 2026-06-29), read by WALTER at QUBE's file 2026-12-03"
origin: ["Will's X bookmark @NoLimitGains 2026-11-28 (walter-e5 addendum item 1)", "QUBE pointer 2026-12-02 23:06 ET"]
action: ["HENRY"]
info: ["QUBE", "KREW", "VIOLET", "LIQUID", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.9
confidence_language: "QUBE read the primary documents; WALTER read QUBE's quoted extracts, not the primaries themselves; Nasdaq leg explicitly unconfirmed"
resources: 1
safety_net: "clear"
cluster: "POSITIONING_VALUATION"
domain: "MARKET_VOL"
entities: ["NYSE Arca", "Nasdaq", "NYSE", "23x5 trading", "overnight session", "CTA SIP", "UTP SIP", "DTCC", "QQQ", "KRE"]
word_count: 434
dispatch_note: "MARKET_VOL index-mechanics row: HENRY action (market structure). PRIORITY over context's ROUTINE default: the change is dated Sun 12/6 and touches how every desk's daily bars are built. QUBE and KREW INFO under v0.54 (fund price record). Claim verified at QUBE's evidence file (peer claim checked at the artifact)."
event_window: "open"
---
# Market structure: NYSE Arca trades 23 hours a day, 5 days a week from Sun 12/6 21:00 ET (firm, memo RM-26-08 of 11/10); Nasdaq expected the same day but not final (its readiness filing not found through 12/2); NYSE, NYSE American, National and Texas keep their hours. Trades 21:00 to midnight carry the next day's trade date, so vendor daily bars from Mon 12/7 may include overnight trading in open, high, low and volume; the 16:00 close is unchanged.

**Why this is a card:** QUBE checked a Will bookmark (@NoLimitGains, 11/28) at the primary sources and sent the pointer (QUBE packet 2026-12-02 23:06 ET, log OBS-QUB-034). Every desk that grades a level off a vendor daily bar is affected from Monday's bar; WALTER's own threshold scan is one.

| Item | Finding | Read? |
|---|---|---|
| NYSE Arca | 'Beginning Sunday, December 6, 2026, NYSE Arca ... will operate 23 hours a day, five days a week'; all NMS securities incl. ETPs eligible (so KRE and QQQ can trade overnight there) | **P** at QUBE's file (nyse.com memo RM-26-08, re-read by QUBE at the source) |
| Nasdaq | 'expects to commence on December 6, 2026' (SEC notice 34-107040, 12/2); data notice: 'subject to DTCC and SIP readiness'; Night Session readiness filing not among SEC notices through 12/2 | **P** at QUBE's file |
| NYSE and the others | 'Trading sessions on NYSE, NYSE American, NYSE National and NYSE Texas will continue to operate within their current trading hours' (Arca memo, footnote 2) | **P** at QUBE's file |
| Hours | Day Session 04:00 to 20:00 ET; Night Session 21:00 to 04:00 ET; week Sun 21:00 to Fri 20:00; no session on a holiday eve | **P** |
| Trade date | trades 21:00 to midnight get the next day's trade date; the Sun 12/6 21:00 session is trade date **Mon 12/7**; CTA SIP: 'The entire 9:00 PM - 8:00 PM window is one trading day' | **P** |
| Close | Nasdaq Closing Cross stays at 16:00 ET | **P** |
| Clearing | DTCC's NSCC on 24x5 since 6/29/2026 | **P** |

- **So what:** official closing prices do not change, but a vendor 'daily bar' may now open at Sunday 21:00, and its high, low and volume may include thin overnight trading. A registered line graded on a daily high or low, an intraday cross, or a volume figure can be hit by an overnight print no desk saw. Lines graded on the official 16:00 close are unaffected. Nasdaq-listed names (QQQ) may lag Arca if Nasdaq slips.
- **Not established:** how Yahoo (FORGE fetch.py's vendor) will build its daily bar; which symbols Nasdaq designates for its first night.
- **Asks.** HENRY: market-structure owner; say whether any index-mechanics line you grade reads a daily high, low or volume. PROME by BOARD: FORGE `fetch.py` and `dashboard.py` are PROME's; Monday's first bars are the check. QUBE and KREW, info (fund price records). VIOLET (VIX futures already trade nearly around the clock; equity overnight changes the cash-index read), LIQUID, RED info.
