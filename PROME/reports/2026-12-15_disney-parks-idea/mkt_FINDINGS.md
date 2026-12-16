# Disney (DIS): what the market already prices, and dated catalysts

**Reader:** market reader (mkt_ files only). **Written:** 2026-12-15 20:48 EST (`date`). **Scope:** read-only research, no trade recommendation.
**Access window:** yfinance pulls 20:43 to 20:45 EST; FINRA 20:45 EST; web pages 20:45 to 20:48 EST, all on 2026-12-15.
**Basis notes:** "yf" = yfinance via `.venv/bin/python`. "Secondary" = a third party restating or estimating, not the company or the exchange. "Search snippet" = text shown by a search engine that I did not open myself (weakest tier).

## Bottom line in five lines

1. DIS closed at **$129.72 on 2026-12-15 (-1.88%)**. From the 2026-10-06 close it is **up 24.7%**, while the S&P 500 is **down 11.8%** (^GSPC) / down 11.6% (SPY). That is about 36 points of outperformance in 10 weeks. Over one year DIS is up 17.4% against about +1.1% for the index.
2. **Valuation:** 17.0x consensus FY2027 EPS ($7.62, 27 analysts) and 15.1x FY2028 ($8.58, 26 analysts). The yfinance and finviz "forward P/E" (about 15.1x) uses **FY2028** EPS, not FY2027. A secondary source (TIKR, 2026-12-05) puts the 5-year average forward P/E near 20x. My own hindsight proxy has a median of 20.0x (Dec 2021 to Jan 2026).
3. **Guidance versus consensus:** Disney guided **double-digit adjusted EPS growth for FY2027, excluding the 53rd week**. The base is **$6.85**, not $7.02. The 10% floor is therefore **$7.54**. Consensus of $7.62 is +11.3% on that base, so it sits just above the floor. Measured off $7.02, the floor would be $7.72 and consensus would look like it is below guidance. That reading is a basis error.
4. **Positioning is light:** short interest was 24.2M shares (1.42% of float), 1.66 days to cover, at the 2026-11-30 FINRA settlement. That is up 11.2% from 11-13 but low in absolute terms.
5. **Options:** the 2027-02-19 at-the-money straddle costs about **10.2% of the stock price** (implied volatility about 30 to 31%). The implied earnings-day move is roughly **±4 to 6%** (a rough figure because the Jan 29 quotes are wide). Next earnings are **estimated** for Mon 2027-02-01 before the open and are **not confirmed** by Disney.

---

## 1. Price and performance

| Item | Value | Date / basis | Source | Access (EST) |
|---|---|---|---|---|
| DIS last | $129.72, -1.88% (prev close $132.21), volume 14,503,019 | 2026-12-15 close | `python3 FORGE/tools/market-data/fetch.py price DIS`; yf `info.regularMarketPrice` 129.72, `previousClose` 132.21 | 20:43 |
| DIS 12-15 close basis | 129.72 = yf 15:59 ET 1-minute bar close. The yf **daily** Close for 12-15 was NaN at pull time | 2026-12-15 | yf `history(interval="1m")` | 20:44 |
| DIS 2026-10-06 close | $104.03 | daily close, not dividend-adjusted | yf `history` | 20:44 |
| **DIS return 10-06 → 12-15** | **+24.69%** | close to close | computed from yf | 20:44 |
| SPY 10-06 / 12-15 | $779.09 / $688.53 (12-15 = 15:59 1-minute bar; daily Close NaN) → **-11.62%** | close basis, price only | yf | 20:44 |
| ^GSPC 10-06 / 12-15 | 7,818.93 / 6,893.46 → **-11.84%** | daily close | yf | 20:44 |
| DIS 1-year | $110.49 (2025-12-15) → $129.72: **+17.40%** | close basis | yf; finviz "Perf Year 17.40%" agrees | 20:44 / 20:47 |
| SPY / ^GSPC 1-year | +1.15% / +1.13% | from 2025-12-15 close | yf | 20:44 |
| DIS YTD | +14.02% | finviz, last close 12-15 3:59 PM ET | https://finviz.com/quote.ashx?t=DIS (secondary) | 20:47 |
| 52-week high, close basis | $133.17 on 2026-12-09 | 2025-12-16 to 2026-12-15 daily closes | yf | 20:44 |
| 52-week high, intraday | yf: $134.33 on 2026-12-15 (incomplete daily bar, Close NaN, so treat with caution); finviz: $133.89 | 2026-12-15 | yf `info.fiftyTwoWeekHigh` 134.33; finviz | 20:44 / 20:47 |
| 52-week low | $92.42 close / $92.19 intraday, both 2026-03-27 (finviz $92.18) | 52 weeks | yf; finviz | 20:44 |
| Earnings day 2026-11-17 (fiscal Q4 FY26, released before the open) | close $116.94 vs prior $118.70 = **-1.48%**; intraday range $116.13 to $122.72; volume 20.3M. SPY that day -1.01%, so DIS was about -0.5 pt relative | close to close | yf | 20:44 |
| Day after, 2026-11-18 | close $122.36 = **+4.63%** (SPY -0.30%) | close to close | yf | 20:44 |
| Daily closes table | `mkt_prices.csv` (2026-10-01 to 2026-12-15, with a basis column) | | yf | 20:44 |

*Caveat:* **The 12-15 close of $129.72 includes the dividend.** The $1.00 dividend has record date 2026-12-16 (Disney release, below). Under T+1 settlement the ex-date is normally the record date, so expect about $1.00 of mechanical drop at the 12-16 open. yfinance `calendar` shows the ex-date as 2026-12-15, and a secondary (Mitrade) says the same. HL says 12-16. Put-call parity on the 12-18 options implies a forward about $0.9 to $1.0 below spot, which is consistent with the dividend **not yet** having gone ex at the 12-15 close. **Ex-date: INFERRED 12-16, not verified at an exchange notice.**

## 2. Valuation and consensus

| Item | Value | Date / basis | Source | Access |
|---|---|---|---|---|
| Consensus FY2027 EPS (year ending about Oct 2, 2027) | **$7.62** avg (low $7.42, high $7.95), **27 analysts**; was $7.48 90 days ago | yf `earnings_estimate` "0y" (yearAgoEps $7.02 = FY26 adjusted, which confirms the period) | Yahoo via yf | 20:44 |
| Consensus FY2028 EPS | **$8.58** avg (low $8.09, high $9.55), **26 analysts**; was $8.30 90 days ago | yf "+1y" | Yahoo via yf | 20:44 |
| Revisions, last 30 days | FY27: 14 up / 2 down; FY28: 10 up / 3 down | yf `eps_revisions` | Yahoo via yf | 20:44 |
| Fiscal Q1 FY27 consensus | $2.09 avg (21 analysts) vs $1.63 a year ago; revenue $28.11B | yf | Yahoo via yf | 20:44 |
| Cross-check (secondary) | FY27 $7.60, FY28 $8.56; finviz "EPS next Y" $8.60 | TIKR, last updated 2026-12-05; finviz 12-15 | https://www.tikr.com/blog/disney-has-ripped-23-in-a-year-josh-brown-expects-avengers-to-be-gigantic-is-it-too-late-to-buy ; finviz | 20:47 |
| P/E on FY2027 consensus | **17.0x** ($129.72 / $7.624) | computed | | |
| P/E on FY2028 consensus | **15.1x** ($129.72 / $8.582) | computed | | |
| "Forward P/E" as published | yf `forwardPE` **15.12**; finviz **15.09** | **both use FY2028 EPS** ($8.58 / $8.60), not FY2027 | yf; finviz | 20:44 / 20:47 |
| Next-12-month blended P/E | about **16.6x** (NTM EPS about $7.83, time-weighted 79% FY27 / 21% FY28) | computed approximation | | |
| Trailing P/E | 18.4x on trailing-4-quarter adjusted EPS $7.03; 23.0x on GAAP trailing $5.63 (yf `trailingPE` 23.04) | | yf | 20:44 |
| 5-year average forward P/E (secondary) | **about 20x** ("forward P/E is about 17x, below its five-year average of 20x"); an Oct-2026 TIKR piece said 21x | TIKR, 2026-12-05; no high/low given | TIKR URL above (secondary) | 20:47 |
| 5-year forward P/E proxy (my computation) | price divided by the **actual** next-4-quarter adjusted EPS (hindsight, not the consensus at the time), monthly, Dec 2021 to Jan 2026, n=50: **min 14.9x (Nov 2025), median 20.0x, mean 22.9x, max 43.9x (Dec 2021, depressed post-COVID earnings)** | yf `get_earnings_dates` reported adjusted EPS plus month-end closes | computed | 20:46 |
| 5-year trailing adjusted P/E (my computation) | n=61 months Dec 2021 to Dec 2026: min 16.2x (Jul 2026), median 23.7x, max 67.6x | same data | computed | 20:46 |

**Guidance arithmetic.** Sources: Disney Q4 FY26 call, 2026-11-17, primary, "our expectations for double-digit adjusted EPS growth in fiscal 2027, excluding the impact of the 53rd week"; and Disney Q4 FY26 financial tables, sheet "15. 53rd Week": adjusted EPS $7.02, estimated 53rd-week benefit -$0.17, **adjusted EPS excluding the 53rd week $6.85**.

| Base | 10% floor for FY27 | Consensus $7.62 implies |
|---|---|---|
| **$6.85 (the correct base: guidance is ex-53rd week)** | **$7.54** | **+11.3%**, just above the floor |
| $7.02 (reported FY26 adjusted, the brief's base) | $7.72 | +8.6% (looks below guidance, but that is a basis error) |

- The FY2028 consensus implies **+12.6%** over FY2027 ($8.58 / $7.62).
- Other guidance (secondary, 247wallst card and Zacks/search; not seen in the primary): about 8% total segment operating income growth ex the 53rd week; Q1 FY27 segment operating income about $5.4B; about $9B of FY27 buybacks; most FY27 growth in the first half and the second half roughly flat. Experiences guided to high-single-digit operating income growth ex the 53rd week (Earnings Whispers via finviz, 2026-11-17, secondary). The Earnings Whispers piece says the EPS target was "reiterated rather than lifted."
- Primary-source location: the transcript was text-extracted from https://s206.q4cdn.com/979796730/files/doc_events/2026/Nov/17/q4-fy26-earnings-transcript.pdf (accessed 20:46). The financial tables were read from the other reader's file `raw_q4fy26_financial_tables.tsv` in this directory (read-only; that reader holds its provenance).

## 3. Short interest

| Item | Value | Date / basis | Source | Access |
|---|---|---|---|---|
| Shares short | **24,212,630** | **settlement 2026-11-30** (latest published) | FINRA consolidated short interest API, https://api.finra.org/data/group/otcMarket/name/consolidatedShortInterest (primary) | 20:45 |
| Change | +2,433,323 (+11.17%) vs 21,779,307 at 2026-11-13; +14.6% vs 2026-10-30 | FINRA | same | 20:45 |
| Days to cover | **1.66** (FINRA average daily volume 14.60M); yf `shortRatio` 2.12; finviz 2.43 (different volume windows) | 11-30 | FINRA; yf; finviz | 20:45 |
| % of float | **1.42%** (24.21M / 1,705.33M float shares, yf `floatShares`); yf `shortPercentOfFloat` 1.42%; finviz 1.42% | 11-30 SI over current float | computed; yf; finviz | 20:45 |
| Trend | Sep 15 19.64M → Sep 30 19.57M → Oct 15 20.38M → Oct 30 21.13M → Nov 13 21.78M → Nov 30 24.21M | FINRA | same | 20:45 |
| Next print | The 2026-12-15 settlement is not yet published (FINRA normally publishes about 7 business days later, so INFERRED about 12-24) | | | |

## 4. Next earnings date

| Item | Value | Status | Source | Access |
|---|---|---|---|---|
| Fiscal Q1 FY2027 results | **Mon 2027-02-01, before the open** | **ESTIMATED, not confirmed by Disney** | yf `calendar` / `earnings_dates` (`isEarningsDateEstimate` = True); Wall Street Horizon "INFERRED … company has not confirmed" https://www.wallstreethorizon.com/Disney-earnings-calendar (secondary) | 20:44 / 20:47 |
| Disney IR events page | lists **no** upcoming events (the page may have loaded partly) | | https://investors.thewaltdisneycompany.com/events-and-presentations/default.aspx | 20:48 |
| Precedent | fiscal Q1 FY26 was reported 2026-02-02 before the open (yf earnings_dates). Disney usually announces the date a few weeks ahead (search snippet, secondary) | | | |

## 5. Options (yfinance chain, pulled 20:44 EST 2026-12-15; after hours)

**Quote basis:** the bid and ask shown are the quotes left standing after the regular session, not live. The lastTradeDate values for the main strikes are 15:35 to 15:59 ET (20:35 to 20:59 UTC). Spot $129.72 is the 15:59 bar. Expiries available: 12-18, 12-24, 12-31, 1-08, 1-15, 1-22, **1-29**, **2-19**, 3-19, ... The 1-29 weekly expires the Friday **before** the estimated 2-01 report. **The first expiry after it is 2027-02-19.**

| Item | Value | Basis | Source | Access |
|---|---|---|---|---|
| **2027-02-19 $130 straddle** | call bid/ask $6.45/$6.70 (last $6.55 at 15:58 ET), put $6.55/$6.85 (last $6.26 at 15:35 ET). **Mid $13.27 = 10.23% of spot**; last trades $12.81 = 9.88% | 66 days; includes the earnings report | yf `option_chain('2027-02-19')` | 20:44 |
| 2027-02-19 implied volatility at $130 | call 31.1%, put 30.5% (yf); straddle-implied about 30.1% | | yf; computed | 20:44 |
| 2027-01-29 $130 straddle (before earnings) | mid $9.43 = 7.27%; wide quotes (call $3.90/$5.45), open interest 10 / 387; implied volatility about 26% | 45 days | yf | 20:44 |
| **Implied earnings-day move** (term-structure split of 1-29 vs 2-19) | event standard deviation about 6.5% at mids, **expected absolute move about ±5.2%**; range ±3.6% to ±6.3% across the 1-29 bid/ask. **ROUGH**: the 1-29 line is illiquid | assumes the other days carry the 1-29 implied volatility | computed | 20:46 |
| 2027-03-19 $130 straddle | mid $15.40 = 11.87%; implied volatility about 29 to 31% | | yf | 20:44 |
| **Nearest expiry (2026-12-18) at-the-money implied volatility** | $130 call **26.5%**, put **46.1%** (yf); average about 36%; straddle mid $3.18 = 2.45% → about 34% | **Distorted:** the $1.00 dividend goes ex before 12-18, and yf's implied-volatility model ignores dividends, which inflates the put and deflates the call. Use the average or the straddle figure, never one side alone | yf | 20:44 |
| Raw chains | `mkt_options_2026-12-18.csv`, `mkt_options_2027-02-19.csv` (strikes ±15% of spot, both sides, with ET trade time) | | yf | 20:44 |

## 6. Dated catalysts, 2026-12-16 to about 2027-03-15

| Date | Event | Status | Source | Access |
|---|---|---|---|---|
| 2026-12-16 | $1.00 dividend record date (ex-date INFERRED 12-16; yf says 12-15). The FY27 dividend is $2.00, +33% vs the $1.50 paid in FY26, in two $1.00 installments | **Confirmed** (record date) | Disney release 2026-11-17, text extracted from https://s206.q4cdn.com/979796730/files/doc_news/The-Walt-Disney-Company-Declares-Cash-Dividend-of-2-00-Per-Share-2026.pdf (primary) | 20:47 |
| 2026-12-18 | *Avengers: Doomsday* (Marvel / Disney) opens; the same day as *Dune: Part Three*. Domestic opening forecasts range from $260M (Collider) to about $410M; Box Office Pro forecasts $370 to 400M | Release date: **confirmed** per multiple secondaries; figures are forecasts | TIKR (secondary); search snippets (Box Office Pro page refused, see stops) | 20:47 |
| 12-20 to 12-31 | Holiday peak at the parks: Walt Disney World Lightning Lane Premier Pass at record highs (Magic Kingdom $499 on Christmas Day; records 12-28 to 12-31) | Reported (secondary) | DisneyBlog, search snippet https://disneyblog.com/news/disney-world-lightning-lane-premier-pass-hits-record-highs/ | 20:47 |
| **2026-12-31** | Bob Iger retires and leaves the board. D'Amaro has been CEO since 2026-03-18 | **Confirmed** as announced 2026-02-03 (the board extended Iger "through Dec. 31, 2026") | NBC News https://www.nbcnews.com/business/media/disney-names-parks-chief-josh-damaro-ceo-rcna252573 (secondary) | 20:48 |
| 2027-01-22 | $1.00 dividend paid | Confirmed | Disney release (above) | 20:47 |
| about late Jan 2027 | 2027 proxy statement and annual meeting notice (the 2026 proxy was dated 2026-01-22, record date 2026-01-20) | **Expected, not announced** | search snippet re 2026 proxy (secondary); none found for 2027 | 20:47 |
| **2027-02-01 (est.)** | Fiscal Q1 FY27 results, before the open. **First quarter under the new segment reporting** (consumer products moves to Entertainment; streaming operating income no longer disclosed). Guide: Q1 segment operating income about $5.4B | **Estimated date**; reporting change confirmed | yf; Wall Street Horizon; Q4 call transcript (primary) | 20:44–20:47 |
| 2027-02-14 | Super Bowl LXI on ABC and ESPN (ESPN's first; ABC's first in 21 years), SoFi Stadium; Disney said its in-game ads were sold out (2026-12-01, per TIKR) | **Confirmed** (secondary) | ESPN https://www.espn.com/nfl/story/_/id/47819308/super-bowl-2027-espn-how-watch-schedule-facts-stats (search snippet); TIKR | 20:48 |
| about early Mar 2027 | Morgan Stanley Technology, Media and Telecom conference: Disney's CFO presented 2026-03-02 (transcript on Disney IR) | **Expected by precedent, not announced** | search result: https://s206.q4cdn.com/979796730/files/doc_events/2026/Mar/02/hj-ms-2026-0302-transcript.pdf (not opened) | 20:48 |
| about mid-Mar 2027 | 2027 annual shareholder meeting (2026's was 2026-03-18, virtual) | **Expected, no date announced** | as above | 20:47 |
| May 2027 (outside the window) | Disney investor event on long-term strategy | **Confirmed month, no day** | Q4 FY26 call transcript (primary) | 20:46 |
| Calendar 2027 (outside the window) | Openings: Monstropolis (Hollywood Studios), Lakeshore Lodge (secondary says about 2027-07-01), Tropical Americas (Animal Kingdom); none dated inside the window | 2027 confirmed by Disney's CEO; exact dates not announced | transcript (primary); insidethemagic / mickeyvisit (secondary, search snippets) | 20:46–20:48 |
| 2027-12-18 (outside the window) | Disney Believe maiden voyage (fourth Wish-class ship) | Reported (secondary, SCMP via search) | search snippet | 20:47 |
| Already done (2026-10-06) | Walt Disney World price changes: peak 1-day ticket $209 → $229 for 2027 holiday dates; annual passes +$10 to +$120; Premier Pass ceiling +$50; Multi Pass unchanged | Done | Fox 13, 2026-10-06 https://www.fox13news.com/news/disney-world-raises-prices-some-tickets-annual-passes (secondary) | 20:48 |

**No cruise launch and no park opening was found dated inside the window.** Disney Adventure began sailing 2026-03-10 (insidethemagic, secondary).

## Could not establish

| Item | Why |
|---|---|
| A provider's own 5-year forward P/E **high/low** series | GuruFocus and Macrotrends refused (403); the YCharts page was empty (paywalled). Only TIKR's "about 20x average" (secondary) and my hindsight proxy are available |
| Disney's own Q4 FY26 press-release text (guidance wording beyond the call) | The IR news URL returned 404 (guessed path). The SEC copy was not fetched (rule: no SEC calls without the required contact string). The 8-K Ex-99.1 wording ("53rd week contributed approximately $0.17") is seen only as a search snippet; the $0.17 is confirmed by the company tables in this directory |
| Buyback, segment operating income and phasing guidance | Secondary only (247wallst / Zacks via search); not confirmed in a primary I read tonight |
| Confirmed Q1 FY27 earnings date | Not announced; the IR events page lists nothing |
| 2027 annual meeting date and record date | No proxy filed or found |
| Confirmed exchange ex-dividend date | Disney gives only the record date; sources conflict (12-15 vs 12-16) |
| Clean nearest-expiry implied volatility | The dividend distorts yf's implied volatility; only the average and straddle approximations are given |
| Live (non-stale) option quotes | Pulled after the close; bid/ask are the quotes left standing at the close |
| Whether 2027 investor conferences (MS TMT etc.) include Disney | Not announced; precedent only |

## Sites that stopped me (each tried once, not retried)

| Site | What happened | Time (EST) |
|---|---|---|
| gurufocus.com | HTTP 403 | 20:45 |
| advanced-television.com | HTTP 403 | 20:46 |
| betanews.com | HTTP 403 | 20:46 |
| macrotrends.net | HTTP 403 | 20:47 |
| chartmill.com | HTTP 403 | 20:47 |
| boxofficepro.com | HTTP 403 | 20:48 |
| zacks.com | redirect loop (more than 10 redirects); not a refusal message, but not usable; not retried | 20:45 |

Not a stop: investors.thewaltdisneycompany.com returned a 404 on one guessed URL (a wrong path), and its events page loaded with no entries. ycharts loaded with no data. CME was not contacted, no Quartr tool was used, and the SEC was not called.

## Files

- `mkt_FINDINGS.md` (this file)
- `mkt_prices.csv`: DIS, SPY and ^GSPC daily closes 2026-10-01 to 2026-12-15, with a basis column
- `mkt_options_2026-12-18.csv`, `mkt_options_2027-02-19.csv`: raw yf chain rows, strikes ±15% of spot
