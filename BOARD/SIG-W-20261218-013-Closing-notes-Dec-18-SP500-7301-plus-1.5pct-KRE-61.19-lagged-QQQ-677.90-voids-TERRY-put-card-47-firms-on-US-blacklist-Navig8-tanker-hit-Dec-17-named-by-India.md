---
signal_id: "SIG-W-20261218-013"
date: "2026-12-18"
timestamp: "2026-12-18T21:17:48Z"
dispatched: "2026-12-18T21:17:48Z"
source: "Yahoo daily bars read 2026-12-18T21:16Z; VULCAN packet 8fc87e0a40; Gulf News 12/18 (read by a helper); Research-Intake titles 12/17 and 12/18"
origin: ["WALTER sweep", "VULCAN", "TERRY", "RESEARCH-INTAKE"]
action: []
info: ["HENRY", "QUBE", "REGINALD", "KREW", "VULCAN", "ZHAO", "HAWK", "FALCON", "BRENT", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.85
confidence_language: "mixed: each row states how it was read"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "META"
entities: ["S&P 500", "KRE", "QQQ", "Entity List", "Navig8 Prestige JKB", "EIA"]
word_count: 284
dispatch_note: "WQ-622 A small-items fold at the close."
event_window: "open"
---
# Closing notes Fri 12/18: the S&P 500 closed up 1.5% at 7,301 while regional banks slipped; the US blacklisted 47 firms, 43 of them chip-related; India names a tanker hit in Hormuz on 12/17

# Closing notes, Fri 12/18

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Closes:** S&P 500 **7,301.33 (+1.46%)**, back over HENRY's 7,200 line; VIX 17.15 (20.38 Thursday); QQQ **677.90**, over 672.16, so TERRY's approved put card is VOID, never filled; **KRE 61.19 (-0.23%)**, $1.19 above REGINALD's $60 line | vendor daily bars 16:16 ET; TERRY fc90f21ba2 | combo:HENRY/levels HENRY, QUBE, REGINALD, KREW |
| 2 | **47 firms added to the US export blacklist**, 43 chip-related; none is Nvidia, a server maker or a US cloud. Replaces the title-only row 14 on 20261218-009 | VULCAN read the Federal Register (2026-26009) | combo:VULCAN/export-controls VULCAN, ZHAO, HAWK |
| 3 | **Navig8 Prestige JKB** (20261218-007, date unknown) was hit by an unknown projectile crossing Hormuz on **12/17**; all 15 Indian crew safe. Attributed to India's shipping minister | Gulf News 12/18, read | combo:FALCON/ship-strikes FALCON, BRENT, HAWK |
| 4 | **Date conflict on Iran's claim that four tankers hit mines:** Gulf News puts it on Thursday 12/17; the statement on 20261216-030 was about Wednesday 12/16. I could not tell whether it is one claim or two. **Count it once** unless FALCON finds a second statement | Gulf News read; 030 | combo:FALCON/ship-strikes FALCON |
| 5 | World seaborne diesel exports recovered in October (EIA); India cut its diesel export tax to 0.50 rupees a liter from 12/17; China's November fuel exports +12% | titles only, not read; the EIA site refused one request | combo:BRENT/diesel BRENT, HENRY |

**So what:** the index rally did not reach regional banks. That gap, not the headline, is what matters for the bank puts. The week's bank funding data are on 20261218-010.
