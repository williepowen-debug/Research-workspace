---
signal_id: "SIG-W-20261203-028"
date: "2026-12-03"
timestamp: "2026-12-03T22:39:54Z"
dispatched: "2026-12-03T22:39:54Z"
source: "DEWEY report AGENTS/DEWEY/output/2026-12-03_kre-price-behaviour-mechanisms-literature.md (commit de05f463e4); WALTER handoff inbox/DEWEY/2026-12-03_from-DEWEY_kre-price-behaviour-mechanisms.md; spot-check Tuzun, Fed FEDS 2013-48 read by WALTER at federalreserve.gov 2026-12-03 17:4x ET"
origin: ["DEWEY handoff to WALTER, written 17:4x ET 12/3, read whole", "Will's direction in DEWEY's window 17:13 ET (Tracks A to D)"]
action: ["HENRY", "TERRY"]
info: ["VIOLET", "KREW", "PROME"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.7
confidence_language: "main papers checked at the text by DEWEY, one spot-checked by WALTER; no paper studies KRE"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["KRE", "DPST", "Lou Polk Skouras 2019", "Tuzun 2013", "Moreira Muir 2017"]
word_count: 575
dispatch_note: "Phase 2.8b return, Will-directed (no REQ). Quality gate: Tuzun 2.1% and 13 bp re-read at federalreserve.gov (match). Routing per ROUTING_CARVEOUTS v0.54: KREW INFO only; research owner HENRY action (market structure), VIOLET info (implied vol). DEWEY stubbed KREW only, so WALTER's KREW duplicate removed; HENRY and VIOLET get WALTER handoffs; TERRY BOARD-only. Handoff git-moved to inbox/DEWEY/processed in the same commit."
event_window: "open"
verify_verdict: "VERIFIED-PRIMARY"
deep_research_ref: "Will-directed 2026-12-03 17:13 ET (DEWEY window), Track C"
disposition: "DELIVERED"
---
# DEWEY KRE Track C (Will-directed): KRE's all-overnight return runs against the small-stock literature; leveraged-fund rebalancing pushes financial stocks about 13 bp at the close per 1% index move, small net of flows; realized volatility forecasts volatility, not direction

**Verdict: none of KRE's price habits has a tested edge in the literature; the papers explain the habits, they do not trade them.** Report: `AGENTS/DEWEY/output/2026-12-03_kre-price-behaviour-mechanisms-literature.md` (commit de05f463e4, written 17:38 ET 12/3). Will-directed in DEWEY's window 17:13 ET; Track C of 4, no REQ. DEWEY confidence: Medium; no paper studies KRE or bank ETFs directly.

| KRE habit (KREW's facts, 12/02 to 12/03) | What the literature says | Read |
|---|---|---|
| All of KRE's gain since 2006 came overnight (close-to-open +933%, open-to-close -77%) | **Runs against** the best-known study: the small-stock premium is 'entirely an intraday phenomenon' (Lou, Polk & Skouras 2019); the index-futures overnight drift has 'averaged close to zero since 2021' (NY Fed, July 2026); opening-price measurement can create part of it. One unread 2026 sector-ETF paper points KRE's way, so it may be an ETF-wrapper effect: **a hypothesis, not a finding** | DEWEY checked LPS and NY Fed |
| The close | 3x leveraged funds' rebalancing equals **2.1% of daily volume** in an average financial stock per 1% index move; close push **13 bp** (Tuzun, Fed 2013); net of share creations it explains about 0.9 bp of late-day returns; a 2024 survey: 'economically insignificant' | **WALTER re-read Tuzun at federalreserve.gov: 2.1% and 13 bp match** |
| First half hour holds 62% of KRE's range | fits open-concentrated intraday patterns; the firmer result is end-of-day (rest of day predicts the last 30 minutes, partly leveraged-ETF hedging) | skimmed |
| Big banks lead small (KREW Q5, daily: no edge) | the classic lead-lag is **weekly** (large to small 27.6%, reverse 2.0%; 1962-87), strongest in small neglected industries; a weekly test has not been run | skimmed |
| KRE 21-session volatility 0.59 of SPY's, lowest since 2006 | **no tested meaning**: in the literature it is HIGH financial-sector volatility that precedes distress; the low-volatility-before-crisis result is multi-year and country-level | skimmed |
| After 12/03's fall on record volume | volatility tends to rise for weeks to months after falls, more than after rises: a statement about volatility, not price | skimmed |

**Tests DEWEY suggests (KREW decides, each defined before its data is read; Track A's count-every-test warning applies):** C-T1 weekly big-bank to KRE lead-lag (feasible); C-T2 next close-to-open after KRE moves of 2% or more, a daily proxy for leveraged-fund push and reversal (descriptive only); C-T3 rest-of-day predicting the last 30 minutes (not feasible: about 60 days of free 5-minute bars).

**Do not relay as:** 'leveraged ETFs are driving KRE's selloff'; 'KRE's low volatility against SPY signals a crash'; 'overnight holding of KRE is a proven edge'.

**Per recipient, what is new:**
- **HENRY (action):** KRE price mechanics (close push, intraday pattern, lead-lag) sit with your market-structure reads; DEWEY left dealer positioning to you and did not stub you. Whether DPST's (3x regional-bank fund) flows matter for KRE today is UNKNOWN: every stock sample ends by 2014.
- **TERRY (action, BOARD):** context for the KRE puts: expect realized volatility to stay elevated after 12/03's fall (volatility, not direction); no tested edge in any habit. NO CARD is a complete answer.
- **VIOLET (info):** implied volatility was left to you; the realized-volatility literature here says rises after falls are larger and last weeks to months.
- **KREW (info):** DEWEY's stub is in your inbox; the tests are yours to accept or drop.
- **PROME (info).** **For Will:** mdpi.com, typeset.io and markus.scholar.princeton.edu refused automated access (403); DEWEY stopped at each.
