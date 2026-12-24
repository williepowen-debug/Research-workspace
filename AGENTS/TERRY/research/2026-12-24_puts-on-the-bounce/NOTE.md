# Puts on the 12/24 bounce (QUICK LOOK, about two hours to the 13:00 ET close)
Written 2026-12-24 11:02 ET. Question (Will, 10:59 ET): has anything risen enough today to consider puts? No card, no order, no approval sought.

**Basis.** Prices about 11:01 ET 12/24, vendor chain, open market; natural = buy at ask, sell at bid, plus $1.30. Ranking basis: driftless lognormal at each name's own 60-session realized volatility (`screen.py`, `screen_output.txt`). ⚠️ That basis carries November's shock and flatters nearly every put. Check: each name's own overlapping history since 2016, 38 sessions (71 separate windows; CRWV 10; 15 sessions for January).

| Idea | Cost, max gain | Rank basis: worth / cost | History: worth / cost | Sort |
|---|---|---|---|---|
| QQQ Jan-15 660/640P | $221, $1,779 | 2.65 | 1.05 | PROMISING BUT UNCERTAIN: fair price; QUBE leans up |
| CRWV Feb-19 50/40P | $277, $723 | 1.43 | 1.19 (10 windows) | PROMISING BUT UNCERTAIN: +34% in 20 sessions; VULCAN withdrew its mechanism 12/13 (KB-VULCAN-590); issuer earnings date unread |
| IWM Feb-19 255/245P | $118, $882 | 1.90 | 1.01 | UNATTRACTIVE: has not risen (-0.2% in 20 sessions); no desk view |
| AVGO Feb-19 370/360P | $291, $709 | 1.39 | 0.42 | UNATTRACTIVE: +33%, but no desk downside view and poor history |
| ORCL Feb-19 110/100P | $278, $722 | 1.33 | 0.39 | UNATTRACTIVE: swaps narrowed; the listed idea stays WAIT |
| SMH Feb-19 420/400P | $596 | 1.34 | 0.36 | UNATTRACTIVE: over $500; VULCAN no direction |
| NVDA Feb-19 130/120P | $239, $761 | 1.68 | 0.46 | UNATTRACTIVE: 14.6% under its 50-day average; no desk view |
| VST Feb-19 140/130P | $286, $714 | 1.42 | 0.54 | UNATTRACTIVE: against WATT's view |
| KRE Feb-19 60/55P | $115, $385 | 0.93 | 0.86 | UNATTRACTIVE: has not bounced (-12.2% in 20 sessions); KREW no direction |
| HYG Feb-19 75/65P | $25, $975 | 0.36 | 1.12 | UNATTRACTIVE: max gain needs a 2008-size fall; spread condition not met |
| NCLH 18/16P, XLF 54/51P | $63, $54 | 1.15, 1.15 | 0.89, 0.61 | UNATTRACTIVE: payoff |

**QQQ, the apparent gap.** QUBE puts a 1/15 close under 650 at about 20%, set from $677.26; the options said about 11% from $682.37. Most of the gap closes on checking (`qqq_check.py`): history gives 10.7% to 11.6%; after VXN falls of 30% or more in 20 sessions 10.6% (45 separate windows), or 14.5% with VXN at 17 to 25 (29); when realized volatility ran 10 or more points over VXN, as now, 2.2% (12). So: about fair, not cheap.

**Now against waiting.** Both are green today (root rule #6 met) and volatility is low (VIX 15.08, partly the holiday). Waiting risks a gap down on 12/28 and dearer options. Entering now buys a fair price with no desk calling a fall.
**What would change it.** QQQ: high yield at 365 bp or higher on an up day for stocks, or QUBE dropping its lean, before payrolls 1/08. CRWV: a dated downside call from VULCAN or LIQUID, plus the issuer's earnings date.
**Not compared:** calendars, single puts, March and later, CRWV shares short, WULF and TLN (quoted, not tested), foreign markets, the 12/23 high-yield cell (not read).
