# Disney: is part of the rise a group re-rating of old media and cable?

**Written:** 2026-12-15, about 23:18 to 23:23 ET (`date`); §6 added at 23:20 to 23:23 on leads PROME relayed, by a research reader for PROME. Board: `../../THREADS.md` (raised as "Other threads I noticed" no. 1 in `../2026-12-15_crowding-and-hotel-mix/REPORT.md`). Research only: no trade recommendation, no trade structure.

> ⚠️ **CORRECTIONS after the independent check (2026-12-15 23:32 ET, PROME session prome-737; findings in `CHECK.md` beside this file). The body is unchanged. Every return and single-day move reproduced; the headline split did not survive.**
> 1. **WRONG: "mostly Disney's own, about 40% to 75%".** That depends on a model fitted over January to October 2026, across the mid-2026 change in Disney's link to old media that this report itself shows. Fitted from July or August 2026, Disney's own part is only 2 to 10 of its 24 log points (8% to 40%), and technology is 28% to 42%, outside the stated 0% to 20%. Disney's "own" part also swings about plus or minus 11 log points in ordinary 48-session windows. **The honest reading: the split between Disney's own, old media and the move out of technology cannot be pinned down from prices.**
> 2. **WRONG: "one day truly shared" and "Disney barely moved" on the cable days.** On 2026-12-07 Disney rose 2.2% while the equal-weighted fund fell 0.9%: its second-largest day against that fund, and more shared with old media than 11-04 was.
> 3. The summary's "14.7 to 17.7" and "5 to 7.5" mix in figures from a fit made on the same window.
> 4. The ending of the OpenAI agreement in March 2026 is secondary press only. Disney's own words cover only the investment cash going to buybacks.
> 5. Stands: several old-media names fell, so it was not a sector-wide re-rating; the cable names' largest days carried their own news; consumer staples fell in the last leg while Disney rose.

## The whole story first

Old media did rise as a group from 2026-10-06 to 2026-12-14, but on the evidence I could gather tonight the "group" is mostly two things that are not one common cause. The first half of the rise (10-06 to 11-13) was a move out of technology and artificial-intelligence stocks into anything with steady cash flow and little AI exposure: old media rose about as much as consumer staples (basket +12.5%, Disney +14.4%, staples fund XLP +12.9%). The second half (11-20 to 12-14) was not "anything but technology": staples fell 1.6% while Disney rose 12.1%, but the typical old-media stock rose only about 5%, and the basket's +10.9% came mostly from Charter (+35.6%) and TKO (+23.0%) on their own news. The cable names' biggest days were their own: Charter's $2 billion cost plan (11-10, +10.6%) and the UBS conference days (12-07 and 12-08: Charter +6.5% and +11.5%, Comcast +2.9% and +8.5%) when AT&T said its fiber sales were slowing. Disney barely moved on those days. One day was truly shared: 11-04, the day after Democrats won both houses of Congress in the 2026-11-03 midterms, when every media name rose, the losers included (Disney +4.2%, Comcast +5.0%, Netflix +4.7%, Skydance +3.8%), against +1.9% for the equal-weighted fund and +3.4% for staples. The press credits the whole market's rally to "gridlock" and less uncertainty; I found no source that gives a media-specific reason (§6). Several old-media names fell (the newly merged Paramount and Warner, now Skydance, −18.8%; Netflix −13.5%; AMC Networks −16.6%; News Corp −9.1%), so this was not a sector-wide re-rating. The AI-licensing idea does not hold for Disney: its OpenAI licence and $1 billion investment were reported cancelled in March 2026 and its annual report does not mention OpenAI. My estimate, labelled as such: about 40% to 75% of Disney's rise is its own, 15% to 45% moved with old media, and 0% to 20% is the general move out of technology. The tightest out-of-sample version, the crowding checker's model with a peer basket added, puts Disney's own part at 14.7 to 17.7 of its 24 log points (about 60% to 75%) and the peer part at 5 to 7.5 (§6). Disney's own $9 billion buyback is a buyer inside the "own" share: about 14 million shares over the window at an even pace, and the share count to 11-11 is consistent with that pace. A fit on the same window it explains over-reads, and every share here is a range.

---

## 1. The group move, measured

**Data:** yfinance 1.4.1 adjusted daily closes, pulled 2026-12-15 23:10 to 23:16 ET, 2024-01-02 to 2026-12-14 (the 12-15 bar was empty in the daily history at pull time). Script `g1_prices.py`; prices `raw_g1_closes.csv`; vendor coverage `raw_g1_vendor_coverage.csv`. Analysis `g2_analysis.py` (pre-declared, see §4) and `g3_extra.py` (post hoc, labelled). Output `raw_g2_output.txt`, `raw_g3_output.txt`.

**Vendor gaps (say so):**
- **WBD:** one row only, 2026-10-05 at $30.95. Warner Bros. Discovery stopped trading on 2026-10-06, when Paramount Skydance's purchase closed at $31.02 in cash per share (Paramount 8-K exhibit 99.1, read on EDGAR 23:13 ET).
- **PSKY:** one row only. The company renamed itself Skydance Corporation, ticker **SKYD** on the New York Stock Exchange, on 2026-10-06 (same 8-K). The vendor carries the old Paramount Skydance history under SKYD; I used SKYD.
- **PARA:** now an unrelated company at this vendor (Parabolic Technologies). Not used.
- Also not available: ROKU (one row, 2026-11-06), TGNA (none; Nexstar completed its purchase of Tegna in March 2026, Reuters via investing.com, secondary), IPG (none). Added for context: Versant (VSNT, Comcast's cable-network spin-off), Omnicom, Sinclair, Gray, Warner Music, Spotify, Verizon, AT&T.

**Measures:** "log points" add up day by day (24 log points is a 27.1% price rise). "Top-5 share of movement" is the size of the five largest daily moves divided by the size of all 48 daily moves. For a stock with no event days this is about 26% (normal days) to 31% (fat-tailed days); Disney's own median over 14 earlier 48-session windows since 2024 was 31.5%, range 25.3% to 44.2% (`g4_benchmark.py`, `raw_g4_benchmark.txt`). Much higher means a few events did the work.

| Name | 10-06 to 12-14 | 07-01 to 10-06 (before) | Up days of 48 | Top-5 share of movement | Excess over SPY, log points | Top-5 days' share of that excess | Largest days (price change) |
|---|---|---|---|---|---|---|---|
| **Disney (DIS)** | **+27.1%** | +8.7% | **32** | **28.4%** | +35.0 | 32% | 11-18 +4.6; 11-04 +4.2; 11-25 +2.5; 12-07 +2.2; 10-08 +2.2 |
| Charter (CHTR) | +60.7% | −22.3% | 27 | 27.0% | +58.5 | **78%** | 12-08 +11.5; 11-10 +10.6; 11-25 +8.4; 11-06 −6.2; 12-07 +6.5 |
| Comcast (CMCSA) | +23.0% | −9.1% | 25 | 29.8% | +31.8 | 56% | 12-08 +8.6; 11-04 +5.0; 10-30 +4.3; 10-22 +3.4; 10-15 +3.4 |
| Fox (FOXA) | +12.1% | +15.2% | 22 | 26.1% | +22.5 | 71% | 11-03 +6.9; 11-13 +4.1; 11-04 +3.8; 10-22 +3.7; 11-12 −3.3 |
| News Corp (NWSA) | **−9.1%** | +11.1% | 24 | 36.6% | +1.6 | n/m | 11-05 −13.3 (results); 11-04 +3.7 |
| Skydance (SKYD, Paramount + Warner) | **−18.8%** | −5.9% | | | | | 10-14 −23.8; 10-21 +10.8; 12-14 +9.6 |
| Versant (VSNT) | +15.9% | −12.4% | | | | | 12-10 +5.4; 11-20 −5.3; 11-04 +3.9 |
| Netflix (NFLX) | **−13.5%** | −7.4% | 24 | 24.2% | −3.4 | n/m | 10-21 −5.3; 11-04 +4.7 |
| TKO | +24.1% | −12.5% | 31 | 24.2% | +32.7 | 48% | 11-19 −4.5; 11-09 +4.5; 11-23 +4.0 |
| Live Nation (LYV) | +12.7% | −6.6% | 25 | 30.3% | +23.0 | 41% | |
| AMC Networks (AMCX) | **−16.6%** | +4.5% | 19 | 36.0% | −7.1 | n/m | 10-26 −13.5; 11-11 +11.4 |
| Nexstar (NXST) | +30.1% | −12.4% | 29 | 25.8% | +37.4 | 40% | 11-09 +5.9; 12-11 −4.5; 12-07 +4.1 |
| Sirius XM (SIRI) | +21.8% | −11.2% | 27 | 35.3% | +30.8 | 74% | 11-04 +8.4; 10-29 +4.9; 11-03 +4.2 |
| Alphabet (GOOGL) | −23.3% | −3.7% | 21 | 37.6% | −15.4 | | 10-29 −12.6 |
| Meta (META) | −10.7% | +20.6% | 18 | 28.5% | −0.3 | | 10-22 −7.0 |
| S&P 500 fund (SPY) | −10.5% | +4.7% | 21 | 38.3% | | | 11-23 +4.7; 11-05 −4.4 |
| Equal-weighted S&P 500 (RSP) | −1.0% | −0.1% | 24 | 32.6% | +10.1 | | |
| Communication services (XLC) | −2.5% | +2.1% | 23 | 24.1% | +8.5 | | |
| Technology (XLK) | −24.2% | +9.0% | 20 | 32.5% | −16.6 | | 11-23 +9.0; 11-05 −8.0 |
| Consumer staples (XLP) | +8.9% | −1.2% | 24 | 27.7% | +19.6 | | 11-04 +3.4; 10-22 +3.3 |

Full table with all columns: `raw_g2_returns_concentration.csv`; each name's five largest days with SPY's move: `raw_g2_top_days.csv`.

**Reading:**
- **Disney's rise was spread, not event-driven.** 32 up days of 48; its five biggest days were 28.4% of its movement, below its own usual 31.5%. A slow re-rating, not a few jumps.
- **The cable names were event-driven against the market.** 78% of Charter's lead over SPY came on five days, all its own news (§2). Comcast 56%, Fox 71%, Sirius 74%.
- **Only one date recurs across the group:** 2026-11-04 was a top-five day for 16 of the 26 names and funds tabulated (DIS, CMCSA, FOXA, NWSA, NFLX, TKO, NXST, SIRI, OMC, SBGI, GTN, WMG, SPOT, XLC, XLP, FOX). No other date is shared by more than 9, and those (11-23, 11-20, 11-05) are market-wide technology days.
- **Two legs, two different stories** (`g3_extra.py`):

| Leg | Disney | Old-media basket (8, equal weight) | Basket median member | Staples (XLP) | Equal-weight (RSP) | Technology (XLK) | Skydance | Netflix |
|---|---|---|---|---|---|---|---|---|
| 10-06 to 11-13 | +14.4% | +12.5% | about +14.6% | **+12.9%** | +4.2% | −15.7% | −21.1% | −9.5% |
| 11-13 to 11-20 (Disney results week) | −0.8% | −6.1% | | −2.0% | −6.2% | −12.5% | −17.6% | −8.7% |
| 11-20 to 12-14 | **+12.1%** | +10.9% | **about +4.8%** | **−1.6%** | +1.3% | +2.8% | +24.8% | +4.7% |
| Whole | +27.1% | +17.3% | about +22.4% | +8.9% | −1.0% | −24.2% | −18.8% | −13.5% |

  In the first leg old media and staples moved together: the "not technology" trade. In the last leg, Disney's +12.1% is well above the typical old-media name (+4.8%) and the basket average is pulled up by Charter (+35.6%) and TKO (+23.0%).

## 2. What happened on the concentrated dates

Primary sources first; secondary ones labelled. "Search summary" means I read only the search engine's summary of the page, not the page.

| Date | Who moved | What happened | Source |
|---|---|---|---|
| 2026-10-06 (episode start) | WBD stops trading | Paramount Skydance completed its purchase of Warner Bros. Discovery at $31.02 a share in cash, renamed itself Skydance, ticker SKYD; $47B of new equity at $12.00 a share | Paramount 8-K exhibit 99.1, EDGAR (primary) |
| 2026-10-14 | SKYD −23.8% | Trading blogs cite debt exchanges and a court fight over CNN's White House access. **Unreliable sources, figures conflict; cause UNKNOWN** | timothysykes.com, stockstotrade.com (search summary, low quality) |
| 2026-10-22 | CMCSA +3.4% (SPY −1.2%) | Comcast third-quarter results: revenue $29.3B (−6.1%; +0.5% pro forma), adjusted EPS $1.07 (−4.0%), broadband −144,000 customers, wireless +368,000 lines, **buyback suspended until the NBCUniversal spin-off**, spin-off "remains on track" | Comcast 8-K exhibit 99.1, EDGAR (primary) |
| 2026-11-03 | FOXA +6.9% | Day after Fox's quarter results (released 2026-11-02 before the open; adjusted EPS $2.54 vs $2.06 expected). Also US election day. Trefis ties the move to the results (§6) | Fox 8-K on EDGAR (listed by search, not opened); Investing.com (search summary) |
| **2026-11-04** | **Basket +4.8%, DIS +4.2%, CMCSA +5.0%, SIRI +8.4%, NFLX +4.7%, XLP +3.4%, RSP +1.9%, XLK 0.0%** | Day after the midterm elections. CNBC's live page: Democrats flipped both houses (projected at least 250 House and 54 Senate seats); Dow +1,500 points; oil −8%; JPMorgan Asset Management: the result "removes uncertainty"; AI infrastructure stocks fell on fears Democrats favour data-centre limits. **The page gives no reason for media in particular.** Morgan Stanley also raised its Disney target $125 to $133 that day | CNBC live page, 2026-11-04 (secondary, read 23:14 ET); Morgan Stanley date from Yahoo/TIKR (secondary) |
| 2026-11-05 | NWSA −13.3% | Day after News Corp's results (call 2026-11-04 at 5 p.m.) | News Corp 8-K (search listing only) |
| 2026-11-05 | XLK −8.0%, DIS −1.5% | CNBC: "The rotation out of tech is becoming a risk for the broader market"; Barclays: "a rotation into areas with limited AI exposure"; Goldman traders: a Democratic Congress could make data-centre building "more expensive, complicated and slower" | CNBC, Fred Imbert, 2026-11-05 09:39 (secondary) |
| 2026-11-06 | CHTR −6.2% | Charter third-quarter results: legacy Charter lost 156,000 internet customers and legacy Cox 77,000; free cash flow $674M (−$947M); $6.3B non-cash franchise write-down; **new operating model with $2B of yearly savings within 18 months**, on top of over $1B of Cox savings | Charter newsroom and SEC exhibit (search summary); Yahoo, Motley Fool (secondary) |
| 2026-11-10 | CHTR +10.6% | Market took up the savings plan; Wells Fargo raised its target $101 to $103, still Underweight | MarketBeat, Yahoo (search summary) |
| 2026-11-17 and 11-18 | DIS −1.5%, then +4.6% | Disney results (§3) and about ten target raises on 11-18 | §3 |
| 2026-11-25 | CHTR +8.4%, DIS +2.5% | Unusual Whales: no specific catalyst named for Charter. Disney hit a 52-week high (invezz headline; page refused, see stops) | unusualwhales.com (secondary) |
| 2026-12-07 | CHTR +6.5%, CMCSA +2.9%, DIS +2.2% | UBS Global Media and Communications Conference, New York, 12-07 and 12-08. Comcast's finance chief outlined a 2027 "reset", over $1B of fourth-quarter charges, record wireless additions. Charter: no material Starlink effect, $1B Cox benefits plus $2B savings. **No Disney presentation found** | Motley Fool via Yahoo; 24/7 Wall St. (secondary); Skydance and others' event listings |
| 2026-12-08 | **CHTR +11.5%, CMCSA +8.5%; DIS +0.1%** | AT&T's chief executive at UBS, 08:15 ET: "the fourth quarter is typically just not a great broadband quarter"; AT&T guided to more than 250,000 fiber additions against 381,000 expected: less fiber competition for cable. Wolfe Research upgraded Comcast to Outperform, citing the NBCUniversal spin-off | 24/7 Wall St., 2026-12-09; Motley Fool via Yahoo, 2026-12-08 (secondary) |

**Deals and regulation in the sector (none on a Disney move date):**
- **Charter and Cox** closed on 2026-08-19, before the episode (Charter 8-K and 10-Q, search summary).
- **Comcast's NBCUniversal and Sky spin-off** was announced 2026-06-29, expected in about a year; Comcast keeps up to 19.9% for a limited time (Comcast 8-K exhibit 99.1, EDGAR, primary). Versant, the cable-network spin-off, already trades.
- **FCC (the broadcast regulator):** voted 2-1 in August 2026 to rescind the 39% national ownership cap; will vote on **2026-12-17** on lifting local station-ownership limits; is NOT changing the rule that bars mergers among ABC, CBS, NBC and Fox (Reuters via Investing.com, 2026-11-23, secondary). Nexstar's $3.54B purchase of Tegna was approved in March 2026; a preliminary injunction limits integration and an antitrust trial is set for July 2027 (TVREV column reprinted by Capitol Communicator, 2026-11-05, secondary). Disney and its stations allege the FCC's accelerated licence reviews are retaliation; Democrats take committee control in January 2027 (same column). This matters most for the station groups (Nexstar +30.1%, Sinclair +31.3%, Gray +53.8%), little for Disney.

**Artificial-intelligence licensing income:**
- **What it was:** announced 2025-12-11, a three-year licence letting OpenAI's Sora and ChatGPT Images use about 200 to 250 Disney, Marvel, Pixar and Star Wars characters, without human faces or voices, plus a $1B Disney equity investment in OpenAI with warrants (CNN, CNBC, Yahoo, 2025-12-11, secondary; Disney's Bob Iger on the 2026-02-02 call: "a three-year agreement that we are getting paid for", transcript on disk, primary). **Size of the licence fee: never disclosed (UNKNOWN).**
- **What happened to it:** OpenAI shut Sora down on 2026-03-24 and Disney withdrew from the investment and licence (Consequence, CineD, Yahoo, March 2026, all secondary; The Hollywood Reporter is quoted but was not contacted). Consistent with that, Disney's finance chief said on 2026-08-05 that the buyback was raised to $9B "largely to utilize the cash that had been set aside previously for the OpenAI deal" (Q3 transcript, primary), and the fiscal 2026 annual report on disk contains no mention of OpenAI (SEARCH-NOT-FOUND by `grep -i openai`).
- **Does the market treat content libraries as AI winners?** Not on what I found. The money moved INTO "areas with limited AI exposure" (Barclays via CNBC, 2026-11-05) and OUT on AI-spending doubts. Old media was bought as AI-free, not as an AI beneficiary. Other licensing (Lionsgate with Runway) is small and undisclosed in price (search summaries). I found no 2026 content-licensing deal by Comcast, Charter, Fox or Disney that dates to a move.

## 3. Disney's own move, split

Log points, base 2026-10-06 close, to 2026-12-14 (`g3_extra.py`):

| Part | Disney | Disney over SPY | Disney over RSP |
|---|---|---|---|
| Results days, 11-17 (−1.5%) and 11-18 (+4.6%) | +3.0 | +4.4 | +4.6 |
| Other days over 3%: only 11-04 (+4.2%) | +4.1 | +2.5 | +2.3 |
| The other 45 days | **+16.8** | **+28.2** | **+18.1** |
| Whole (= +27.1%) | +24.0 | +35.0 | +25.0 |

No day fell more than 2%. Days over +2%: 10-08 +2.2, 11-04 +4.2, 11-09 +2.0, 11-18 +4.6, 11-25 +2.5, 12-07 +2.2. **About 70% of Disney's rise came on ordinary days.**

**What the 2026-11-17 release said** (released before the open; the reaction session is 11-17):
- Fourth-quarter adjusted EPS $1.77 against $1.68 expected; revenue $25.9B against $25.2B (Yahoo Finance, 2026-11-17, secondary).
- "double-digit adjusted EPS growth in fiscal 2027, excluding the impact of the 53rd week" (call transcript line 252, primary, on disk); high-single-digit operating income growth in Experiences, Entertainment and Sports (Yahoo, secondary).
- About **$3B of yearly run-rate savings by fiscal 2029**, "most of those savings will be used to fund future growth" (transcript lines 424 to 426).
- Dividend $2.00 a share for fiscal 2027, **+33%**, $1.00 on 2027-01-22 and on 2027-07-13; buybacks "targeting a total of $9 billion" (10-K lines 5342 to 5344, checked in `../2026-12-15_stock-story-threads/CHECK.md`).
- The stock rose about 2% early on 11-17 (Yahoo) and closed −1.5%; it rose 4.6% on 11-18.

**Analysts since** (all secondary; reasons are rarely reported):

| Date | Firm | Target | Reason given |
|---|---|---|---|
| 11-04 | Morgan Stanley | $125 → $133 | not reported |
| 11-18 | JPMorgan $137 → $140; Wells Fargo $132 → $140; Barclays $115 → $135; Bank of America $125 → $135; Guggenheim $120 → $135; Rosenblatt $126 → $141; Goldman Sachs $140 → $143; StoneX $120 → $130 | | TIKR: the results beat and the $3B savings plan; Disney at 16 times forward earnings against a five-year average of 21 |
| 11-19 | Morgan Stanley | $133 → $138 | not reported |
| 12-10 | Tigress Financial | $136 → $170 | (earlier reader, TIKR) |
| 12-11 | Morgan Stanley | $138 → $153 | "adjusted estimates" only (Yahoo, citing TheFly) |
| about 12-15 | Jefferies | to $155 | headline only |

Sources: search summary listing JPMorgan, Wells Fargo, Barclays, BofA, Guggenheim, Rosenblatt; TIKR page "last updated 2026-11-18" (Goldman, StoneX); Yahoo article 2026-12-12 (Morgan Stanley path, Jefferies headline). **No analyst I could read cited old-media peers, sector rotation or AI as a reason.** They cite Disney's own results, savings and valuation.

## 4. The group test

**Definitions were written before any regression was computed:** `g_DEFINITIONS.md`, stamped 2026-12-15 23:11 EST, after only the price pull had run. One correction: the definitions say 47 episode sessions; there are 48 (2026-10-07 to 2026-12-14). Nothing else was changed after the first run.

- **Basket B1 (primary):** Comcast, Charter, Fox (A), News Corp (A), Nexstar, Sirius XM, AMC Networks, TKO; equal weight, excluding Disney. **B2 (robustness):** Comcast, Charter, Fox, News Corp, TKO. Skydance and Versant were added only after results, as context, not to the test.
- **Excess return:** a stock's daily return minus SPY's (or minus RSP's, which removes the "not technology" effect a cap-weighted SPY builds in).
- **Model:** Disney's daily excess = a + b × basket's daily excess, ordinary least squares (`g2_analysis.py`, function `ols`; results `raw_g2_regressions.csv`).

| Basket | Measured against | Window | Days | Slope b (standard error) | Share of Disney's daily moves explained (R²) | Correlation |
|---|---|---|---|---|---|---|
| B1 | SPY | 2024-01 to 2026-10-06 | 692 | 0.41 (0.04) | 11% | 0.34 |
| B1 | SPY | 2026-07-02 to 10-06 (before) | 67 | 0.80 (0.10) | 50% | 0.71 |
| B1 | SPY | **2026-10-07 to 12-14 (episode)** | 48 | 0.68 (0.09) | 58% | 0.76 |
| B1 | RSP | 2024-01 to 2026-10-06 | 692 | 0.29 (0.05) | 5% | 0.21 |
| B1 | RSP | before | 67 | 0.70 (0.12) | 36% | 0.60 |
| B1 | RSP | **episode** | 48 | 0.50 (0.11) | 32% | 0.56 |
| B1 + technology (XLK) | SPY | episode | 48 | basket 0.48 (0.11), XLK −0.32 (0.12) | 64% | |
| B2 | RSP | episode | 48 | 0.31 (0.10) | 16% | 0.40 |

**How much of Disney's excess the basket accounts for** (`raw_g2_share_accounted.csv`): slope times the basket's summed excess, divided by Disney's summed excess. Over the episode Disney's excess summed +35.1 points over SPY and +25.2 over RSP; the basket's summed +27.2 over SPY and +17.4 over RSP.

| Slope taken from | Over SPY | Over RSP | Over RSP, Disney results days removed |
|---|---|---|---|
| Long history 2024 to 10-06 (out of sample) | 11.2 pts, **32%** | 5.0 pts, **20%** | 24% |
| July to 10-06 (out of sample) | 21.9 pts, 62% | 12.2 pts, **48%** | 58% |
| **The episode itself (IN SAMPLE: over-reads)** | 18.5 pts, 53% | 8.7 pts, 34% | 41% |
| Slope of 1 | 27.2 pts, 78% | 17.4 pts, 69% | 83% |

**This over-reads, plainly:** a slope fitted on the same 48 days it then "explains" is built to divide those days' sum, so the in-sample row is not an independent finding. The out-of-sample rows are more honest and they disagree by a factor of two, because the relationship changed in mid-2026.

**Post-hoc check (labelled, not pre-declared):** removing, member by member, the company-event days found in §2 (Comcast 10-22, 12-07, 12-08; Charter 11-06, 11-10, 12-07, 12-08; Fox 11-02, 11-03; News Corp 11-05) cuts the basket's excess over RSP from +17.4 to +13.1 points; also removing 11-04 leaves +10.2. Times the two out-of-sample slopes (0.29 to 0.70), the part of Disney's excess that moved with an old-media factor free of known company news is about **3 to 9 points of Disney's 25 over RSP** (12% to 36%).

**Is the relationship new? Partly, and it started before the episode.**
- Rolling 60-session correlation of Disney's excess with the basket's excess over SPY (`raw_g2_rolling_corr.csv`): median before the episode 0.33 (10th to 90th percentile 0.13 to 0.58); end of June 2026 0.38, July 0.53, August 0.62, September 0.73; **0.72 on 2026-10-06**; 0.74 on 2026-12-14 (95th percentile of all days since 2024). Over RSP: 0.31 in June, 0.63 in September, 0.56 now.
- Average pairwise correlation among the eight basket members (excess over RSP): 0.15 over 2024 to 10-06, 0.27 in July to 10-06, **0.21 in the episode**. The members did not move more tightly together during the rise; Disney's correlation with them averaged 0.12, then 0.37, then 0.33.
- So the tighter link between Disney and old media formed in July to September 2026, when Disney rose 8.7% while most of the basket fell (Charter −22.3%, Comcast −9.1%, Nexstar −12.4%). The same daily link carried very different totals. That argues against "one common cause lifted them all in October".

## 5. Evidence against a group explanation

- **Names in the group that did not rise:** Skydance (Paramount plus Warner) −18.8%, AMC Networks −16.6%, Netflix −13.5%, News Corp −9.1%, AT&T −6.7%. The one company that had just done the sector's biggest deal fell most.
- **Each riser has reasons of its own:**
  - Charter: a $2B savings plan, then AT&T's fiber warning, after falling 22% in July to October (a rebound from a low).
  - Comcast: results with a buyback pause, the spin-off narrative, a Wolfe upgrade, AT&T's comments.
  - Fox: results beat.
  - Nexstar, Sinclair, Gray: FCC deregulation and the Tegna deal.
  - TKO: own conference and sports-rights story (not worked).
  - Disney: results, $3B savings, +33% dividend, ten target raises.
- **"Anything that is not technology":** in the first leg, yes. Old media and staples rose about 13% each, and Disney's daily correlation with staples was 0.62 before the episode. In the last leg, no: staples fell 1.6% and the equal-weight fund rose 1.3% while Disney rose 12.1%. The previous checker already found Disney's own technology sensitivity, measured over RSP, worth about 4 of its 25 points (`../2026-12-15_stock-story-threads/CHECK.md`, finding 3).
- **Disney did not move on the cable names' biggest days** (12-08: Disney +0.1% while Charter rose 11.5% and Comcast 8.5%), and on its own results day the basket was flat (11-18: +0.2%).

## 6. Three leads relayed by PROME at about 23:20 ET, tested

The leads come from the independent check of the crowding report (`../2026-12-15_crowding-and-hotel-mix/CHECK.md`, CC2 and CC4). I tested them; I did not take them as established. Everything in this section was added after §1 to §5 were computed, so it is post hoc.

**Lead 1: with an equal-weight old-media peer basket in a fit made before the episode, Disney's own part falls to about 14 to 16 of 24 log points.** **REPRODUCED, and it holds across baskets** (`g5_checker_lead.py`, `raw_g5_checker_lead.txt`). Model: Disney's daily log return on RSP, XLK and the peer basket, fitted 2026-01-05 to 10-05 and applied to 10-07 to 12-14.

| Peer basket | Basket price change, 10-06 to 12-14 | Peer slope | Peer part (log points) | Technology part | Disney's own (of 24.0) |
|---|---|---|---|---|---|
| None (RSP and XLK only) | | | | +7.0 | 18.3 |
| Checker's: Charter, Comcast, Fox, TKO, Omnicom | +27.7% | 0.29 | +6.8 | +3.5 | **14.7** (checker: 14.4) |
| This report's B1 (8 names) | +17.3% | 0.38 | +5.6 | +3.3 | 15.9 |
| This report's B2 (5 names) | +21.1% | 0.34 | +6.1 | +3.0 | 15.8 |
| Checker's basket, fitted IN SAMPLE (over-reads) | | 0.32 | +7.5 | +0.8 | 16.1 |

- The checker's "+27.7%, against Disney's +27.1%" is lifted by Charter: Charter alone adds about 12 of the 27.7 points at equal weight. The basket's median member rose 23.0% (Comcast). Omnicom is an advertising agency, not media, though it is the stock most correlated with Disney day to day (0.73, earlier report).
- **Reading:** the peer part is about 5 to 7.5 of 24 points (22% to 31%), inside this report's 15% to 45%, and it narrows it. It includes the cable names' own event days. With those removed (§4, post hoc), the peer part would be smaller. The checker's 14 to 16 is the upper bound for the group part, not a central estimate of a common cause.

**Lead 2: what happened on 2026-11-03 and 11-04.**

| Date | What | Source |
|---|---|---|
| 2026-11-02 | Fox released quarterly results before the open: adjusted EPS $2.54 against $2.06 expected. Political advertising passed $350 million, which management called a record for a midterm cycle | Investing.com and Trefis (search summaries, secondary) |
| 2026-11-03 (election day) | Fox +6.9%, Sirius +4.2%, Disney +0.9%, Comcast −0.8%. Trefis ties Fox's move to its results, one session later | Trefis, 2026-11-04 (search summary); prices yfinance |
| Night of 11-03 | **Democrats won both houses of Congress:** CNBC's election desk projected at least 250 House and at least 54 Senate seats. The President said he would accept the results | CNBC live page, 2026-11-04 (secondary, read 23:14 ET) |
| **2026-11-04** | Dow +1,500 points, its best day since April 2025; oil −8%; AI-infrastructure stocks fell while Apple, Microsoft and Amazon rose at least 6%. **All media rose, losers included:** Charter +5.68%, Omnicom +5.22%, Comcast +4.99%, Netflix +4.68%, Disney +4.18%, Versant +3.95%, Skydance +3.84%, Fox +3.80%, TKO +3.35%; communication services fund +3.47%, staples +3.36%, RSP +1.86%, XLK −0.01% | CNBC live page; prices yfinance |
| Reason given | "the Democrats' win cleared away political uncertainty"; investors "bullish on the likely gridlock in D.C. keeping policies unchanged" (Jay Woods, Freedom Capital Markets). Media gains are listed with no reason given | Todd Spangler, Variety, republished on Yahoo Finance, 2026-11-04 (secondary). ⚠️ Variety is on the do-not-contact list: I read Yahoo's republished copy and did not contact variety.com |

- **Media regulation:** the FCC keeps its 2-1 Republican majority, so the ownership rules do not change with Congress. Democrats gain committee oversight, including over the FCC's licence reviews of Disney's ABC stations, from January (TVREV column, 2026-11-05, secondary). That is a possible route to a lower political-risk discount for networks. **No source ties the stock moves to it.**
- **Political advertising:** it ended with the election and helps fourth-quarter station revenue. It does not explain a jump the day after, and it does not reach Netflix or Omnicom.
- **Something else entirely:** the pattern on 11-04 fits a broad rally in everything except AI infrastructure. Media sat at the top of that rally, staples close behind.
- **Verdict:** the election result is established as the event of 11-04. A media-specific mechanism is NOT established; it stays a candidate. Its size for Disney is about 2.3 to 2.5 points over RSP and SPY, one day.

**Lead 3: Disney's own buyback as a buyer.**

| Item | Figure | Source |
|---|---|---|
| Fiscal 2027 target | "targeting a total of $9 billion" | 10-K lines 5342 to 5344 (primary, on disk) |
| Pace in the last reported quarter, 2026-06-28 to 10-03 | 16,868,109 shares at an average $102.25 (about $1.72B): July 7.07M, August 4.40M, September to 10-03 5.39M | 10-K Item 5 repurchase table (primary, on disk) |
| Shares outstanding | 1,716M at 2026-10-03 (rounded); 1,708,029,668 at 2026-11-11 | 10-K equity statement and cover |
| Implied since October | about 8M fewer shares in 27 sessions, 10-06 to 11-11. Net of shares issued to staff, so purchases were at least about that (INFERRED). At about $112, roughly $0.9B. An even $9B-a-year pace over those sessions is about 8M shares | arithmetic |
| Even pace over the whole window | $9B × 48 / 252 sessions ≈ $1.7B ≈ **14M shares** at the window's average close of $118.56; about 2.8% of the window's volume (48 × 10.27M a day) | arithmetic; volume from the earlier report |
| After 11-11 | **UNKNOWN** until the next 10-Q, about 2027-02-01 (estimated) | |

- **Reading:** the buyback is a real and steady buyer, about three times the 4.6M-share rise in short interest and about 13 times the 1.1M shares SPY and XLC sold (CHECK.md finding 5). It is Disney's own, not a group factor: Comcast suspended its buyback on 10-22 and still rose 23%. It supports the "own" share, and it is the one part of Disney's buying that is scheduled to continue. A trimmed target would remove it (earlier reader: about 10% odds before September 2027, unscored).

## Conclusions

### Candidate causes, ranked (each a candidate, not an explanation)

| Rank | Candidate | For | Against | Size for Disney (estimate) |
|---|---|---|---|---|
| 1 | **Move out of AI and technology into steady-cash-flow, low-AI stocks** | First leg: old media equal to staples; CNBC and Barclays (11-05) describe exactly this; XLK −24% | Last leg: Disney and cable up while staples fell and technology steadied; Netflix and Skydance fell | 0 to 5 points over RSP; larger against SPY |
| 2 | **Each company's own restructuring and cash story**, a shared theme with separate dates: Disney's $3B savings and +33% dividend, Charter's $2B savings, Comcast's 2027 reset and spin-off | Every big cable day traces to company news; analysts cite company items only | Not a common cause. It could still reverse together if the fourth-quarter reports disappoint on the same theme | Disney's own results days: about 4.6 points over RSP; the rest of its own story is spread over ordinary days |
| 3 | **The 2026-11-03 election result** (Democratic Congress) | The one truly shared day: basket +4.8%, Disney +4.2%. Plausible routes: less political pressure on broadcasters, oil −8%, AI-building limits | No source tied media's rise to it; staples rose 3.4% the same day; one day only | About 2 to 3 points |
| 4 | Consolidation premium after Paramount-Warner closed 10-06 | Sector deal flow (Charter-Cox, Comcast spin, Nexstar-Tegna, FCC cap) | Skydance fell 18.8%; no new bid for any old-media company found from October to December | Not visible |
| 5 | AI licensing income for content libraries | Disney did sign an OpenAI licence in December 2025 | Cancelled March 2026 (secondary); no OpenAI in the annual report; the market bought old media as AI-free | None found |

### How much of Disney's rise is whose (labelled estimates, ranges)

Of Disney's 24 log points (+27.1%), 2026-10-06 to 12-14:

| Part | Share | Basis |
|---|---|---|
| Disney's own | **about 40% to 75%** | Results days alone about 4.6 points over RSP. Disney beat the typical old-media name by about 7 points in the last leg. After removing the basket's out-of-sample share, 13 to 22 of the 25 points over RSP remain |
| Moved with old media | **about 15% to 45%** | 3 to 12 points over RSP, depending on the slope (0.29 to 0.70) and whether company-event days are removed |
| Market-wide and the move out of technology | **about 0% to 20%** | RSP −1.0%; Disney's extra technology sensitivity over RSP is about 4 points (earlier checker); overlaps with the group row |

Cross-check (§6, lead 1): the out-of-sample model with a peer basket gives Disney's own part as 14.7 to 15.9 of 24 log points (61% to 66%), peers 5.6 to 6.8 (23% to 28%) and technology about 3.0 to 3.5 (13% to 15%). All three sit inside the ranges above. Disney's buyback (about 14M shares at an even pace) sits inside "own". The rows overlap and do not add exactly. The earlier reader's "about 21 of 24 points are Disney's own" was measured against the market and technology only. Taking out the old-media factor too lowers Disney's own share to the range above.

### What dated event could reverse the group part

- **2026-12-17, FCC vote on local station ownership:** mostly the station groups. Small for Disney.
- **Early January 2027, the new Congress with Democratic committee control:** the direction for media is unclear.
- **Fourth-quarter reports, late January to early February 2027:** Comcast and Charter (dates UNKNOWN, not checked) on broadband losses and the savings; Disney about 2027-02-01 (estimated). This is the shared-theme test: whether the cost cuts show up while revenue holds.
- **The fourth-quarter 13F filings, by about 2027-02-16:** whether the same managers bought Disney and cable.
- **A lasting technology recovery** (no single date): the first-leg part of the group move is exposed to it.

### Leading signs

1. **The old-media median against RSP on days technology rises.** If it falls, the "not technology" part is unwinding.
2. **Disney on old-media down days.** Today it falls less: 12-10, basket −1.3%, Disney −0.6%.
3. **The 60-session correlation of Disney's excess with the basket**, now 0.74. A drop back toward its 0.33 median means the group link is fading.
4. **Staples against old media.** They split in the last leg; if they rejoin on the way down, it is a defensive unwind.
5. **The first analyst who cites peers or rotation, not Disney's own results,** in a downgrade.

### What would close the thread

A technology rebound of several weeks during which the old-media basket gives back its lead over RSP. If Disney holds while the basket falls, the rise is confirmed as mostly Disney's own. If Disney falls with it, the group share is the upper end of the range. The fourth-quarter 13Fs would add who held both.

## Other threads I noticed (not pursued)

1. **Disney's link to old media tightened in July to September 2026, before the rise** (correlation 0.38 in June to 0.73 in September). What changed then (the Comcast spin-off announcement of 06-29, the FCC cap repeal in August, the Charter-Cox close of 08-19) is untested.
2. **Skydance −18.8% while Disney rose 27.1%.** The direct competitor that just bought Warner is the group's weakest member. Whether its debt or integration troubles are a read-across risk for Disney, or Disney's gain, is untested.
3. **Comcast suspended its buyback until the spin-off** (10-22) while Disney raised its dividend 33% and kept $9B of buybacks. If investors are rewarding cash returns, Disney's $1.4B fiscal 2027 cash-return gap (earlier reader) is the item that would reverse it.

## What I could not establish

- **Why media rose on 2026-11-04:** the election result and the market-wide "gridlock" reading are sourced. No source read tonight names a media-specific reason; the Variety piece (via Yahoo) lists the moves without one, and the Always Be Watching newsletter was paywalled past its preview. UNKNOWN.
- **Disney's buyback after 2026-11-11:** UNKNOWN until the next 10-Q.
- **The size of Disney's OpenAI licence fee:** never disclosed. Whether any cash changed hands before the March 2026 exit: sources conflict. The cancellation itself rests on secondary sources, plus Disney's own remark of 2026-08-05.
- **Skydance's 10-14 fall:** only low-quality trading blogs. UNKNOWN.
- **Charter's 11-25 +8.4%:** no catalyst named in the one source read.
- **Reasons for most analyst target raises:** not reported in the pages I could read.
- **TKO, Nexstar, Sirius and AMC Networks event days:** not researched (time).
- **Comcast's and Charter's fourth-quarter report dates:** not checked.
- **Fed and interest-rate effects:** one low-quality source says the Fed raised rates in September 2026 and was expected to raise again on 12-09. Not verified, not used.
- **Price history for WBD after 10-05 and for Roku:** the vendor has one row each.
- **The 12-15 close in daily history:** empty at pull time, so all returns run to 12-14.

## Sites that stopped me

| Site | What happened | What I did |
|---|---|---|
| wjtv.com (AP story on the election-day market) | HTTP 403 with no message, first request | Stopped; no second request. Used CNBC's live page instead |
| invezz.com (Disney 52-week high, 11-25) | HTTP 403 with no message, first request | Stopped; no second request |
| reuters.com | Refused by the search tool's own domain policy before any request was sent (I had listed it in an allowed-domains search) | Not contacted. Read the Reuters FCC story as republished by investing.com |
| alwaysbewatching.com | Paywall after a preview (not a refusal; no sign-in) | Used the preview only |

No CAPTCHA or challenge page was met. No sign-ins. No site on the do-not-contact list was contacted. SEC: only public EDGAR filing pages, by WebFetch (Paramount 8-K exhibit 99.1; Comcast 8-K exhibits of 2026-06-29 and 2026-10-22). No SEC API was called. No contact string was used.

## Sources (accessed 2026-12-15, ET)

| Source | URL | Time |
|---|---|---|
| yfinance 1.4.1 (Yahoo), daily adjusted closes and ticker information | via `/home/willi/Research-workspace/.venv/bin/python` | 23:10 to 23:16 |
| Paramount 8-K ex. 99.1, completion of the WBD purchase, 2026-10-06 (primary) | https://www.sec.gov/Archives/edgar/data/0002041610/000110465926113913/tm2626659d7_ex99-1.htm | 23:13 |
| Comcast 8-K ex. 99.1, separation announcement, 2026-06-29 (primary) | https://www.sec.gov/Archives/edgar/data/0001166691/000095010326009591/dp249094_ex9901.htm | 23:16 |
| Comcast 8-K ex. 99.1, third-quarter results, 2026-10-22 (primary) | https://www.sec.gov/Archives/edgar/data/0001166691/000162828026066783/ex991-9302026.htm | 23:16 |
| Disney call transcripts, 2026-02-02, 08-05, 11-17; fiscal 2026 10-K (primary, on disk) | `../2026-12-15_first-pass/raw_q1fy26_call_transcript.txt`, `raw_q3fy26_call_transcript.txt`, `raw_q4fy26_call_transcript.txt`, `raw_fy26_10k.txt` | 23:14 |
| CNBC live page, midterm results and markets, 2026-11-04 (secondary) | https://www.cnbc.com/2026/11/04/2026-midterm-election-results-live-updates.html | 23:14 |
| CNBC, "The rotation out of tech is becoming a risk", 2026-11-05 (secondary) | https://www.cnbc.com/2026/11/05/the-rotation-out-of-tech-is-becoming-a-risk-for-the-broader-market.html | 23:15 |
| Motley Fool via Yahoo, "Comcast jumps on Wolfe upgrade", 2026-12-08 (secondary) | https://finance.yahoo.com/markets/stocks/articles/stock-market-today-dec-8-225829160.html | 23:14 |
| 24/7 Wall St., "AT&T's CEO just sparked a rally in Comcast and Charter", 2026-12-09 (secondary) | https://247wallst.com/investing/2026/12/09/atts-ceo-just-sparked-a-rally-in-comcast-and-charter-stock | 23:14 |
| Unusual Whales, Charter 2026-11-25 (secondary) | https://unusualwhales.com/news/charter-communications-stock-rises-afternoon-trading-2026-11-25 | 23:15 |
| Charter third quarter and operating model (search summary of Charter newsroom, SEC exhibit, Yahoo, Motley Fool) | https://corporate.charter.com/newsroom/charter-announces-third-quarter-2026-results-and-launches-new-operating-model ; https://www.sec.gov/Archives/edgar/data/1091667/000109166726000072/chtrex991earningsrelease93.htm | 23:15 (not opened) |
| Charter and Cox close, 2026-08-19 (search summary of Charter 8-K) | https://www.sec.gov/Archives/edgar/data/0001091667/000114036126033909/ef20080687_8k.htm | 23:14 (not opened) |
| Yahoo Finance, Disney fourth quarter, 2026-11-17 (secondary) | https://finance.yahoo.com/markets/stocks/article/disney-stock-rises-after-q4-earnings-beat-estimates-company-sets-3-billion-cost-savings-target-152507234.html | 23:15 |
| TIKR, "Disney rises 5% as 10 analysts raise targets", updated 2026-11-18 (secondary) | https://www.tikr.com/blog/disney-rises-5-as-10-analysts-raise-targets-on-earnings-beat-and-3-billion-savings-plan | 23:15 |
| Yahoo, "Disney is up 21% in a year. Morgan Stanley sees more upside", 2026-12-12 (secondary) | https://finance.yahoo.com/markets/stocks/articles/disney-21-morgan-stanley-sees-173629498.html | 23:17 |
| Reuters via Investing.com, FCC vote on local ownership, 2026-11-23 (secondary) | https://www.investing.com/news/stock-market-news/us-agency-to-vote-to-ease-ownership-limits-on-local-tv-radio-stations-5046494 | 23:18 |
| TVREV column via Capitol Communicator, 2026-11-05 (secondary, opinion) | https://capitolcommunicator.com/the-midterms-changed-the-calculus-for-broadcast-consolidation/ | 23:16 |
| Disney and OpenAI announcement, 2025-12-11 (secondary) | https://www.cnbc.com/2025/12/11/disney-openai-sora-characters-video.html ; https://www.cnn.com/2025/12/11/tech/disney-openai-sora-google | 23:13 (search summary) |
| Disney exits OpenAI deal, March 2026 (secondary) | https://consequence.net/2026/03/disney-ends-openai-deal-sora/ ; https://www.cined.com/openai-shuts-down-sora-as-disney-exits-1-billion-ai-video-deal/ | 23:15 (search summary) |
| Skydance 10-14 fall (low-quality secondary) | https://www.timothysykes.com/news/skydancecorporationclassb-skyd-news-2026_10_16/ | 23:17 (search summary) |
| Variety (Todd Spangler) via Yahoo Finance, "Stocks rally higher after Democrats flip Congress", 2026-11-04 (secondary; variety.com not contacted) | https://finance.yahoo.com/markets/stocks/articles/stocks-rally-higher-democrats-flip-150132326.html | 23:21 |
| Trefis, Fox move, 2026-11-04 (secondary) | https://www.trefis.com/stock/foxa/articles/622659/what-is-behind-the-move-in-fox-stock/2026-11-04 | 23:21 (search summary) |
| Disney fiscal 2026 10-K, Item 5 repurchase table and cover share count (primary, on disk) | `../2026-12-15_first-pass/raw_fy26_10k.txt` lines about 2660 to 2720 and 105 | 23:20 |
| Crowding checker, CC2 and CC4 (PROME's relay) | `../2026-12-15_crowding-and-hotel-mix/CHECK.md` | 23:19 |
| UBS conference participants (event listings) | https://ir.skydance.com/events/event-details/ubs-global-media-and-communications-conference-2 | 23:17 (search summary) |

## Files in this directory

| File | What |
|---|---|
| `REPORT.md` | this report |
| `g_DEFINITIONS.md` | test definitions, stamped before computation |
| `g1_prices.py` | price pull (`.venv/bin/python g1_prices.py <dir>`) |
| `g2_analysis.py` | pre-declared analysis: returns, concentration, regressions, shares, rolling correlation |
| `g3_extra.py` | post-hoc: Skydance and Versant, Disney split, pairwise correlations, event-day removal, legs against staples |
| `g4_benchmark.py` | benchmark for top-five-day concentration |
| `g5_checker_lead.py`, `raw_g5_checker_lead.txt` | post-hoc test of the crowding checker's peer-basket decomposition (§6) |
| `raw_g1_closes.csv`, `raw_g1_vendor_coverage.csv` | prices 2024-01-02 to 2026-12-14; what the vendor had |
| `raw_g2_returns_concentration.csv`, `raw_g2_top_days.csv`, `raw_g2_regressions.csv`, `raw_g2_share_accounted.csv`, `raw_g2_rolling_corr.csv`, `raw_g2_daily_returns_episode.csv`, `raw_g2_output.txt` | outputs of `g2_analysis.py` |
| `raw_g3_output.txt`, `raw_g4_benchmark.txt` | outputs of `g3_extra.py` and `g4_benchmark.py` |
