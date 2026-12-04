---
signal_id: "SIG-W-20261204-011"
date: "2026-12-04"
timestamp: "2026-12-04T18:08:44Z"
dispatched: "2026-12-04T18:08:44Z"
source: "SEC EDGAR submissions, NVIDIA CIK 1045810, read 2026-12-04T18:07Z; Yahoo Finance syndication of 24/7 Wall St., 2026-12-02 09:13 EST (Kress at UBS conference 12/1); KuCoin flash of BlockBeats, release time 2026/12/04 16:14:42 (timezone not on page); Futurism 2026-12-02 (FT reporting); GuruFocus/MarketWatch 2026-12-04 06:14 (WSJ). Pages read by a WALTER fetch helper (P). Benzinga HTTP 403. Barron's 'will not submit' wording and The Information $45B burn figure seen in search summaries only (S). Vendor prices via FORGE fetch.py 18:07Z."
origin: ["Will asked about Nvidia's late 10-Q and OpenAI losing money, 2026-12-04 13:07 ET; WALTER re-check of card 20261204-002/-004"]
action: ["VULCAN", "TERRY"]
info: ["BROCK", "HENRY", "VIOLET", "LIQUID", "PROME"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.55
confidence_language: "EDGAR state read by WALTER; the deadline miss and its link to the board investigation are relays of anonymous or analyst sources, unconfirmed by Nvidia; FT loss figures read through a secondary site"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["NVIDIA", "NVDA", "10-Q", "NT 10-Q", "Form 12b-25", "Colette Kress", "Timothy Arcuri", "UBS", "Jensen Huang", "Semafor", "Barron's", "BlockBeats", "OpenAI", "Financial Times", "Wall Street Journal", "CoreWeave", "CRWV"]
word_count: 442
dispatch_note: "Addendum to 20261204-002 and -004, not a correction. PRIORITY under the v0.53 secondhand rule; upgrade on an NT 10-Q, an 8-K or Nvidia's own word. The BlockBeats link to the Huang investigation is a crypto-news relay of an analyst's account of management's answer: carried as a claim for VULCAN, not as fact. TERRY BOARD-only."
event_window: "open"
---
# Nvidia 10-Q addendum 2 (13:07 ET): reports now say Nvidia will NOT file by today's deadline (Barron's relay of Semafor, search summary only); a BlockBeats relay ties the delay to the board's independent investigation of Huang and possible added risk factors (via UBS's Arcuri, unconfirmed); EDGAR shows no 10-Q and no NT 10-Q; plus FT (12/2): OpenAI quarterly operating loss $13.5B, $20B round struggling after a cut from $30B

# Nvidia 10-Q addendum 2; OpenAI losses (FT)

## Prices (vendor intraday, read 13:07 ET Fri 12/4; not closes)

| Ticker | Price | Change vs 12/3 close |
|---|---|---|
| NVDA | 138.05 | -8.32% |
| CRWV | 47.77 | -12.54% |
| QQQ | 653.95 | -2.71% |
| S&P 500 | 7,289.13 | -1.58% (session low 7,288.88 at 13:07) |
| VIX | 20.58 | +11.48% (day high 21.6) |

## 1. 10-Q

- EDGAR, read 18:07Z (13:07 ET): no 10-Q and no NT 10-Q. Latest: Form 3 (12/3 01:50Z), Form 4 and 8-K (11/23).
- Wording has hardened from 'expected to delay' (Semafor reporter, carded on 002) to 'will not submit its 10-Q quarterly report by Friday's regulatory deadline' (Barron's relay, search summary only, S; Benzinga 403).
- BlockBeats via KuCoin (16:14:42, timezone not stated; P): 'the delay is related to the board's ongoing independent investigation into Jensen Huang, and the company is evaluating whether to add additional risk factor disclosures in the 10-Q', attributed to UBS analyst Timothy Arcuri's follow-up after he 'received clarification from management'. Same page: 'NVIDIA has not yet officially responded.' The body still says Nvidia 'is expected to delay'.
- Kress at UBS, Tue 12/1 (24/7 Wall St. via Yahoo, P): 'We needed to follow through with more diligence'; investors are 'going to see it soon'. On the reported SEC probe she would not discuss what it covers and 'did not say whether that inquiry is related to the delay.' 24/7 Wall St.: the 8-K 'already mentioned an ongoing independent board committee investigation and guarantee exposure of up to $118 billion' (8-K not read by WALTER).
- Mechanics: a 12b-25 notice is due no later than one business day after the deadline and gives a 5-day grace for a 10-Q (to about Wed 12/9).

## 2. OpenAI losses (separate from the WSJ revenue stall on 002)

- FT via Futurism (12/2, P): 'OpenAI posted operating losses of $13.5 billion last quarter'; struggling to close a $20 billion round after cutting its goal from $30 billion at a valuation above $1.4 trillion. Not confirmed by OpenAI on the page read.
- The Information (search summary only, S): 2026 cash burn projected at $45B, up from $25B. Not read.
- One search-result analysis says OpenAI ended September with more than $100B in cash (S, source not read).

## For the owners

VULCAN: the investigation link, if confirmed, changes the delay from a disclosure-timing issue to one tied to the CEO; it is one relay today. TERRY: NVDA and CRWV read. LIQUID, BROCK: OpenAI funding strain bears on the AI-capex credit chain (CoreWeave contract book).
