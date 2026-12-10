---
signal_id: "SIG-W-20261210-009"
date: "2026-12-10"
timestamp: "2026-12-10T19:34:41Z"
dispatched: "2026-12-10T19:34:41Z"
source: "yfinance 5-minute bars 19:32:51Z; Yahoo Finance (Blikre) 2026-12-10 13:52 ET [P]; Pomegra 'Dow Falls 2% on AI Funding, Rate Fears' [P, low weight]; search summaries 14:3x ET [S]; Invezz 403"
origin: ["PROME coordination ask 14:32 ET (Prome pickup session), follow-up to SIG-W-20261210-008"]
action: ["VIOLET", "TERRY"]
info: ["HENRY", "LIQUID", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "follow-up"
confidence: 0.6
confidence_language: "bars read; two articles read; one claim reported only; no wire story read; absence is 'not found by my search'"
resources: 1
safety_net: "clear"
cluster: "MARKET_VOL"
domain: "MARKET_VOL"
entities: ["S&P 500", "VIX", "Nvidia", "SMH", "Nscale", "Rosenblatt", "Federal Reserve", "bitcoin"]
word_count: 839
dispatch_note: "ROUTINE: no PRIORITY leg met (no new event; no held position or registered line changes on this card beyond FLASH 008). Same recipients as 008 so the answer reaches everyone who got the question. Follow-up, not a correction."
event_window: "open"
follows: ["SIG-W-20261210-008"]
---
# Cause of the Dec 10 sell-off (follow-up to FLASH 008): no new event found after 10:40 ET; steady all-session slide led by chips; reported explanations (Fed, CPI, Nvidia 10-Q, Nscale) are all already carded

# Cause of the Dec 10 sell-off, follow-up to FLASH 008: no new event found; a steady all-session slide led by chips, with every reported explanation already on the BOARD

**Why this is a card:** PROME asked at 14:32 ET for the cause of the afternoon drop, including the second leg. This card answers it and is a follow-up to SIG-W-20261210-008, not a correction.

**Answer in one line:** WALTER found no new event after 10:40 ET that explains the second leg. The tape shows a steady slide through the whole session, with chips leading, the dollar up, gold down and bitcoin down from before the open. The explanations the press gives are all previously carded events. That is "not found by my search", not proof there was none.

## The shape of the day (vendor 5-minute bars, change vs the 12/09 close, read 14:32 ET)

| ET | 09:30 | 10:00 | 10:40 | 11:30 | 12:30 | 13:00 | 13:40 | 14:25 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | -0.50 | -0.86 | -1.25 | -1.77 | -2.05 | -2.52 | -2.60 | -2.49 |
| QQQ | -0.41 | -0.47 | -1.17 | -1.79 | -2.09 | -2.69 | -2.87 | -2.77 |
| SMH (chips) | -1.27 | -0.99 | -2.20 | -2.92 | -3.18 | -3.97 | -4.34 | -4.03 |
| NVDA | -0.92 | -2.06 | -3.43 | -4.02 | -4.38 | -5.10 | -5.02 | -4.74 |
| XLF | -0.56 | -0.97 | -1.23 | -1.77 | -2.05 | -2.34 | -2.29 | -2.21 |
| KRE | -0.95 | -0.64 | -1.11 | -1.28 | -1.34 | -1.66 | -1.90 | -1.55 |
| IWM | -1.08 | -1.68 | -1.70 | -2.08 | -2.17 | -2.47 | -2.69 | -2.68 |
| TLT | +0.01 | +0.14 | +0.27 | +0.46 | +0.60 | +0.55 | +0.46 | +0.46 |
| Dollar index | +0.54 | +0.77 | +0.72 | +0.77 | +0.79 | +0.82 | +0.82 | +0.92 |
| Gold | -0.09 | -0.87 | -0.82 | -1.13 | -1.53 | -1.54 | -1.50 | -1.92 |
| WTI | +1.09 | +0.50 | -0.28 | -0.41 | +0.29 | +0.02 | -0.07 | -0.13 |
| Bitcoin | -4.50 | -5.60 | -5.44 | -5.62 | -5.62 | -5.93 | -5.85 | -5.92 |
| VIX | +0.53 | +4.00 | +7.86 | +14.09 | +17.85 | +23.06 | +26.53 | +25.66 |

Source: yfinance 5-minute bars pulled 2026-12-10T19:32:51Z, saved research/2026-12-10_walter-day/afternoon-legs.txt. One vendor.

Read of the table (WALTER's): no single step. The largest 30-minute step is 12:30 to 13:00 ET (S&P -0.47 points of percent). That half-hour holds the 30-year auction, which cleared strong with yields lower (research/2026-12-10_walter-day/AUCTION-30Y-1300ET.md), so the auction is not a candidate. Treasuries rallied all day (TLT up), which argues against a rates scare today. The dollar up with gold and bitcoin down fits a broad de-risking; that is an inference, not a finding.

## What the press says, and what was read

| Explanation given | Read or reported | Already on the BOARD |
|---|---|---|
| Fed hiked 12/09 and signalled more in 2027 | **Read:** Yahoo Finance, Jared Blikre, 13:52 ET ("A day after the Federal Reserve raised rates again, Wall Street is selling almost everything") | SIG-W-20261209-007 |
| November CPI, core 2.9% | **Read:** same Yahoo piece | SIG-W-20261210-003 |
| Nvidia leads AI lower; Huang testifying behind closed doors | **Read:** same Yahoo piece. The hearing was set for 14:00 ET, after most of the fall; the article names no content from it | 10-Q: SIG-W-20261209-008; hearing news check due about 15:30 ET |
| Nscale paused its West Virginia Monarch campus for financing; IPO delayed | **Read:** Pomegra (PomiNews; byline not a person, no absolute time; it also says yields rose, which the bars contradict, so low weight) | SIG-W-20261209-016, corrected by SIG-W-20261210-005 |
| Rosenblatt cut its Nvidia target to 250 from 300 | **Reported, page not read** (search summary only) | not found by my search |
| Tesla down about 15% in December after SpaceX merger talks ended | **Read:** Yahoo, as background | SIG-W-20261207-012 |

Figures read in the Yahoo article: S&P 500 'on track for its worst day since Nov. 20', more than $1.5 trillion of market value lost, Nvidia down more than $150 billion, 'only about 20 S&P 500 stocks are rising'. The page's ticker widget (no stamp; about 14:33 ET by its 'close in 1h 27m') showed S&P 500 7,079.30 (-2.46%), VIX 26.05, 10-year 4.919, bitcoin 47,426, NVDA 126.48 (-4.77%).

**Not read:** Invezz 'Why Nvidia shares are down over 4% on Thursday' answered HTTP 403 with no message to the fetch tool (one try, not retried). CNBC's live page was not opened.

**Gaps:** no wire story (Reuters, Bloomberg, AP) was read; one vendor for all bars; no news check of the Huang hearing yet (due about 15:30 ET). If a wire names a specific afternoon headline, this card is superseded.
