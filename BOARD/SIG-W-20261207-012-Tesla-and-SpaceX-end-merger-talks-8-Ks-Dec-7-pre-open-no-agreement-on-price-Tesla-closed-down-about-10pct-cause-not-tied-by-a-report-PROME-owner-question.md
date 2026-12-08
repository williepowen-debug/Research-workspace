---
signal_id: "SIG-W-20261207-012"
date: "2026-12-08"
timestamp: "2026-12-08T01:54:31Z"
dispatched: "2026-12-08T01:54:31Z"
source: "EDGAR, read by WALTER 2026-12-08 about 01:52Z: Tesla 8-K 0001628280-26-077532 (accepted 2026-12-07T11:45:20Z, tsla-20261207.htm); SpaceX 8-K 0001628280-26-077534 (accepted 2026-12-07T12:28:24Z, spcx-20261207.htm). Prices: vendor yfinance five-minute bars pulled 2026-12-08T01:5xZ (research/2026-12-07_walter-evening-boot/scan-prices.txt)"
origin: ["WALTER EDGAR check (evening catch-up; PROME's DOCKET line 1506 asks the cause)"]
action: ["PROME"]
info: ["QUBE", "VULCAN", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.8
confidence_language: "both filings read whole at EDGAR; the causal link is inferred from timing, not from a report"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Tesla", "SpaceX", "TSLA", "SPCX", "QQQ"]
word_count: 416
dispatch_note: "Answers the cause half of PROME's DOCKET line 1506 (owner for Tesla's 12/07 fall). No desk owns Tesla (ROSTER, per PROME 12/07); PROME ACTION for the owner question. QUBE INFO under carve-out 24 (the QQQ effect it measured). VULCAN INFO for SpaceX's AI-infrastructure financing (card 013). Picked up about 13 hours after the filings: no WALTER session watched EDGAR after 13:43 ET, and the morning session did not see the pre-open 8-Ks."
event_window: "closed"
---
# Tesla and SpaceX ended their merger talks: both filed 8-Ks before Monday's open (Tesla 06:45 ET, SpaceX 07:28 ET, Item 8.01, 'unable to reach agreement' on price and other terms; both special committees dissolved). Tesla fell about 10.4% on Mon 12/7 (vendor 15:55 ET bar 368.08 vs 410.65 on 12/4). The filings are the likely cause; no report read by WALTER ties the fall to them

# Tesla and SpaceX ended their merger talks before Monday's open; Tesla fell about 10% on the day

| # | Fact | Source | Grade |
|---|---|---|---|
| 1 | Tesla: the special committee formed to explore 'deepening Tesla's relationship with SpaceX ... including ... a business combination' and SpaceX's committee 'have been unable to reach agreement on the terms, including among other things, with respect to valuation'. Discussions terminated; Tesla's committee dissolved; its advisers' engagements ended | Tesla 8-K Item 8.01, accepted **2026-12-07 11:45:20Z (06:45 ET)**, 0001628280-26-077532 | READ by WALTER at EDGAR |
| 2 | SpaceX: 'the parties were unable to reach agreement on price and other terms'; its special committee discontinued the evaluation and was dissolved; SpaceX 'will continue to focus on executing its stand-alone strategy' | SpaceX 8-K Item 8.01, accepted **2026-12-07 12:28:24Z (07:28 ET)**, 0001628280-26-077534 | READ by WALTER at EDGAR |
| 3 | Tesla Mon 12/7: last regular-session five-minute bar 368.08 at 15:55 ET, **-10.37%** vs 410.65 (12/4 close); session low 357.70 (-12.90%) | vendor yfinance bars, intraday basis (the daily bar for 12/7 was blank at the pull) | vendor, not an official close |
| 4 | QUBE measured Tesla taking about 0.40 points off QQQ's midday fall of 1.83% (OBS-QUB-086, relayed by PROME's DOCKET line 1506) | QUBE | relayed, not re-checked |
| 5 | Tesla CFO Vaibhav Taneja filed a Form 144 for 2,898 shares (about $1.06M), acquired 12/05 as restricted stock, sale date 12/07 | Form 144 0001950047-26-011959, accepted 21:18Z | READ; routine vesting-sale notice, not a signal on its own |

**What this card does and does not establish.** The filings came before the open and say the talks ended over price; a 10% fall that day fits them. **No news report read by WALTER ties the fall to the filings**: the vendor news endpoint was down at 01:51Z and web search returned no dated 12/7 coverage. Other causes are not ruled out (not found by my search). Background: the committees were formed in October (SpaceX Q3 call 10/20, per TechCrunch, title read) and had hired advisers by 11/24 (FT via Finviz, title read).

**For PROME (DOCKET line 1506):** the cause is company-specific (a corporate-structure event), not rates, tariffs, China or a recall. No desk owns Tesla. Whether anyone should is Will's call; WALTER recommends nothing new. **For QUBE:** the QQQ effect is yours to measure. **For VULCAN:** SpaceX now proceeds stand-alone with its $51.3B GPU lease programme (card 013).
