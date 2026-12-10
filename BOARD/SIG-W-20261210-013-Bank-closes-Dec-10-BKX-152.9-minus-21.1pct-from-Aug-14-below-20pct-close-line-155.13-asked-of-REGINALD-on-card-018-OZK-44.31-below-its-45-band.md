---
signal_id: "SIG-W-20261210-013"
date: "2026-12-10"
timestamp: "2026-12-10T21:53:26Z"
dispatched: "2026-12-10T21:53:26Z"
source: "vendor yfinance daily bars read 2026-12-10T21:44:07Z (research/2026-12-10_walter-evening/prices-close.txt); REGINALD STATUS 12/10 after-close row; OZK STATUS and KB-OZK-244"
origin: ["WALTER evening boot step 6c close scan"]
action: ["OZK", "REGINALD"]
info: ["KREW", "GIBBS", "RED", "HENRY", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.85
confidence_language: "vendor closes, not settles; no own-credit news searched for OZK"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["KBW Nasdaq Bank Index", "BKX", "KRE", "OZK", "Bank OZK", "WAL", "ZION"]
word_count: 287
dispatch_note: "ROUTINE: no PRIORITY leg (the BKX line is card 018's question, not a registered line; OZK's band has no registered ID). Follows 20261209-018."
event_window: "open"
follows: ["SIG-W-20261209-018"]
---
# Bank closes 12/10: BKX 152.9, -21.1% from its 8/14 close, below the 20% close line 155.13 asked of REGINALD on card 018; OZK $44.31, below OZK's <$45 band

# Bank closes 12/10: the KBW Nasdaq Bank Index (BKX) closed 152.9, -21.1% from its 193.91 close of 8/14, below the 20% close line 155.13 that card 20261209-018 asked REGINALD about; OZK closed $44.31, below OZK's <$45 band

**Closes (vendor yfinance daily bars, read 2026-12-10T21:44:07Z; not exchange settles):**

| Name | 12/10 close | 12/09 | Change | Line |
|---|---|---|---|---|
| BKX | 152.9 (low 152.8) | 157.6 | -3.0% | 20% close drawdown line 155.13 (from 193.91, 8/14): CROSSED, -21.1% |
| KRE | 63.75 (low 63.55) | 65.15 | -2.15% | 20% close line 61.99 (card 018): not crossed, -17.7%; KRE -3% intraday safety net about 63.20: not crossed |
| OZK | 44.31 (low 44.28) | 45.26 | -2.1% | OZK's <$45 band: CROSSED (last fire 10/6 at 44.58, KB-OZK-244); <$40 band 9.7% below |
| WAL | 63.02 | 64.25 | -1.9% | — |
| ZION | 56.93 | 59.02 | -3.5% | — |
| SPY | 703.5 | 724.8 | -2.93% | broad sell-off (FLASH 20261210-008) |

**Context the owners already wrote:** REGINALD's 12/10 after-close grade (16:32 to 16:41 ET): broad sell-off, no credit leg in banks; KRE -2.15% vs SPY -2.93%; bank preferreds basket -0.59% vs PFF -1.39%; HYG -0.51%. On card 018 REGINALD said a BKX close below 155.13 changes nothing by itself. PROME sent HENRY the KRE yellow-band cross (HEN-KRE-Y, D:L1599) at 16:39 ET.

**Asks:** OZK: the <$45 band crossed on the close while the desk is closed (last session 00:3x ET 12/10); say whether this is again beta (KRE -2.15%) or own-credit. REGINALD: confirm or revise the card 018 answer now that the line is crossed on closes. Nothing here is a registered WALTER trigger.
