# Disney: who is buying the stock (N2), and why the hotels are fuller than the parks (N1)

**Written:** 2026-12-15, about 23:05 to 23:10 ET (`date`), by a research reader for PROME. Threads N1 and N2 on `../../THREADS.md` ("New threads found along the way"). Research only: no trade recommendation, no trade structure.

> ⚠️ **CORRECTIONS after the independent check (2026-12-15 23:20 ET, PROME session prome-737; findings in `CHECK.md` beside this file). The body is unchanged; both threads hold with these corrections.**
> 1. **WRONG: "21 of 24 points are Disney's own move."** That figure is the leftover of a fit made on the same window. Fitted on earlier data with old-media peers added, Disney's own part is about 14 to 16 points. Disney's +27.1% matches the old-media peer basket's +27.7%.
> 2. **WRONG: the profit sensitivity.** The report's own inputs give $143 million to $446 million for each 5% fall in off-site visitors, not $0.2 billion to $0.4 billion. At the low end it does not exceed the $185 million gap to Disney's guidance floor.
> 3. **WRONG: when the hotel gap opened.** Most likely July to September 2025, not April to June 2025.
> 4. **WRONG: "discounting, partly, fiscal 2025 only".** The finance chief's quote behind it is from the 2026-02-02 call and describes fiscal 2026; in fiscal 2025 spending per room rose 3% and one quarter's filing credits higher room rates.
> 5. **MISSING: Disney's own buyback.** At an even pace of the $9 billion target that is about 14 million shares in the window: the largest buyer anyone can name.
> 6. **The index funds did not sell Disney in particular.** Every holding in the sector fund fell exactly 6.68%: the fund shrank.
> 7. Confirmed: the fall in hotel occupancy from 92% to 89% in January to March 2026 is not a rounding or Easter effect; every management quote is verbatim and in context.

## The whole story first

**N2, crowding.** The positioning I can measure is not crowded. Short sellers hold 24.2 million shares, 1.42% of the shares that trade (FINRA, settlement 2026-11-30). That figure rose 24% into the rally instead of collapsing, so short covering did not drive it. Options are a small, call-leaning book. Trading volume during the rise was ordinary. Opinion, though, is crowded: 28 of 33 analysts rate Disney a buy, and their targets have been chasing the price. About 21 of the rally's 24 log points (log points add up day by day; 24 is about a 27% price rise) are Disney's own move, not explained by the broad market or the technology selloff. Disney rose with a recognisable group: old media and cable (Comcast, Charter, Fox, Omnicom, TKO), consumer staples and restaurants (McDonald's, Procter and Gamble, Walmart), and home improvement. The internet platforms in its own sector fund fell. Who bought it since October cannot be seen until the fourth-quarter 13F filings (fund holdings reports) arrive by about 2027-02-16. The two big index funds I could check (SPY and the sector fund XLC) held fewer Disney shares on 12-14 than on 10-31, so passive money was not the buyer.

**N1, hotels.** Neither simple story fits. Disney did not shrink its room base: rooms available were flat from fiscal 2022 to 2026. It also did not fill rooms by cutting hotel prices in fiscal 2026. In the one soft quarter, January to March 2026, it gave up 3 points of occupancy (92% to 89%) and pushed spending per room up 7%: price over volume, the thesis's own mechanism, at the hotels. The gap between fuller hotels and flat attendance is concentrated in one year, fiscal 2025, mostly April to June 2025. Disney's management names the soft group as **international visitors, who stay off-site more**, not locals. It says local residents were growing in April to June 2026, helped by targeted resident, passholder and Disney+ offers. So the weak part is not "the local". The local is being bought with discounts. Fiscal 2025 already had the off-site visitor falling (my estimate: 2% to 5%), and US parks profit still rose 8%.

---

## Thread N2: who has been buying Disney since October 2026, and how crowded is it?

### N2.1 Short interest: rising into the rally, still small

Source: FINRA's public consolidated short interest dataset (no account), pulled 2026-12-15 22:55 ET; file `raw_n2_finra_short_interest.csv`; script `n2_short_interest.py`. "Days to cover" is shares short divided by average daily volume, so it shows how many days of normal trading it would take short sellers to buy back.

| Settlement date | Shares short (millions) | Change | Days to cover |
|---|---|---|---|
| 2025-11-14 | 19.50 | | 1.43 |
| 2025-12-15 | 21.79 | +17.6% | 1.88 |
| 2026-01-15 | 23.47 | | 2.55 |
| 2026-03-13 | 20.09 | | 1.87 |
| 2026-05-29 (12-month high) | 26.51 | | 3.30 |
| 2026-08-14 (12-month low) | 18.94 | | 1.70 |
| 2026-09-30 | 19.57 | | 2.03 |
| 2026-10-15 | 20.38 | +4.2% | 2.37 |
| 2026-10-30 | 21.13 | +3.7% | 3.04 |
| 2026-11-13 | 21.78 | +3.1% | 2.50 |
| **2026-11-30** | **24.21** | **+11.2%** | **1.66** |

- **Percent of float:** 24.21M over 1,705.33M float shares = **1.42%** (yfinance float, 2026-12-15; matches the first-pass report).
- **Reading:** short interest rose 23.7% from 2026-09-30 to 2026-11-30 while the price rose. **The rally was not short covering.** At 1.42% of float and under 2 days to cover, there is no fuel for a squeeze and no crowd of shorts. The 12-month range is 18.9M to 26.5M, so today sits in the upper middle of the range, not at an extreme.
- **Next prints:** the 2026-12-15 settlement, published about 2026-12-24 (INFERRED from FINRA's usual lag), and the 2026-12-31 settlement, about 2027-01-09.

### N2.2 Options: a small, call-leaning book. Snapshot only

Source: yfinance option chains, pulled 2026-12-15 22:57 ET, after the close. Open interest is the count of contracts outstanding as of the prior clearing. **This is one snapshot: yfinance keeps no history of open interest or implied volatility, so I cannot say whether either is high or low against Disney's own past.** Files: `raw_n2_option_chain_snapshot.csv`, `raw_n2_options_output.txt`; script `n2_options.py`.

| Measure | Value | Note |
|---|---|---|
| Total open interest | 371,741 calls, 248,061 puts | all 16 expiries |
| Put-to-call ratio (open interest) | 0.67 | more calls than puts |
| Shares controlled by all open contracts | 62.0M = 3.6% of float | small |
| Largest single line | Jan 2028 $150 call, 35,879 contracts (3.6M shares) | the direction, bought or sold, cannot be seen |
| Puts below $110 (about 15% below the price) | 148,519 contracts, 60% of all put open interest | far-out-of-the-money protection or put selling; cannot tell which |
| Option volume on 12-15 | 394,562 calls, 29,545 puts | **mostly deep-in-the-money calls** (Jan $110: 60,915; Dec $120: 54,270) a day before the $1.00 dividend record date (2026-12-16). That pattern fits dividend-capture trading, not bullish bets (INFERRED) |
| At-the-money implied volatility (the market's priced yearly swing) | about 24% to 31% from January to July 2027 expiries; 2027-02-19 (first after the estimated 2027-02-01 report) about 31% | December expiries distorted by the dividend |
| Realized volatility, last 21 sessions | 25.2%, higher than 63% of days since 2014 (median 20.9%) | from daily closes to 2026-12-14 |
| Realized volatility, last 63 sessions | 23.2%, the 49th percentile since 2014 | |

- **Reading:** implied volatility sits roughly at what the stock has actually been doing, about 23% to 25%. Neither complacent nor fearful, on this one snapshot. There is no sign of a crowded speculative call position. The heavy 12-15 call volume is most likely dividend trading.

### N2.3 Ownership: who held it before the rally, and what the index funds did since

**Who held it, as of 2026-09-30, BEFORE the rally began on 10-06.** Source: yfinance (Yahoo's compilation of 13F filings, secondary), pulled 2026-12-15 22:55 ET; file `raw_n2_yf_institutional_holders.csv`. Institutions hold 79.5% of shares across 3,931 holders; insiders 0.16%.

| Holder | Shares (M) | % of Disney | Change in the quarter to 2026-09-30 |
|---|---|---|---|
| BlackRock | 138.6 | 8.12% | +1.3% |
| Vanguard Capital Management | 113.0 | 6.62% | −0.3% |
| State Street | 82.9 | 4.86% | −0.7% |
| JPMorgan Chase | 51.6 | 3.02% | **−32.0%** |
| Geode Capital | 41.5 | 2.43% | +0.5% |
| Morgan Stanley | 38.3 | 2.24% | +11.0% |
| Vanguard Portfolio Management | 36.7 | 2.15% | −0.2% |
| Wellington Management | 29.0 | 1.70% | −9.2% |
| **Capital World Investors** | 21.2 | 1.24% | **+46.8%** |
| Norges Bank (as of 2026-06-30) | 20.2 | 1.19% | −3.5% |

- The index-fund complexes (BlackRock, Vanguard, State Street, Geode) hold about 24% between them and barely moved. The active moves before the rally ran both ways: Capital World added 6.8M shares and American Balanced Fund (a Capital Group fund) added 12.7%. JPMorgan cut 24M shares and Wellington cut 3M. **These are September positions. They say nothing about who bought in October to December.** The fourth-quarter 13Fs are due by about 2027-02-16 (45 days after quarter end; INFERRED from the filing rule).

**What two index funds did since (primary: State Street holdings files, as of 2026-12-14; prior figure: Yahoo, as of 2026-10-31):**

| Fund | Disney shares 2026-10-31 | Disney shares 2026-12-14 | Change | Disney's weight 12-14 |
|---|---|---|---|---|
| SPY (S&P 500 fund) | 21,210,480 | 20,793,666 | −2.0% | 0.378% (rank 45) |
| XLC (Communication Services sector fund) | 10,769,341 | 10,049,878 | **−6.7%** | **6.02% (rank 5 of 22 stocks)** |

- Between rebalances an index fund's shares per fund unit stay fixed, so a fall in shares held means the fund itself shrank: investors redeemed (INFERRED). **The sector fund that holds Disney with Alphabet, Meta and Netflix lost about 7% of its units while Disney rose.** XLC sold about 0.72M Disney shares over six weeks, about 0.2% of Disney's volume in that time. Passive flows were too small to set the price either way.
- **What a rotation inside the sector fund means for Disney.** Inside XLC, Meta (−10.7%), Alphabet (−23.3%), Netflix (−13.5%) and Reddit (−36.8%) fell from 10-06 to 12-14. Charter (+60.7%), Comcast (+23.0%), Disney (+27.1%), TKO (+24.1%), Omnicom (+19.5%), Live Nation (+12.7%) and Fox (+12.1%) rose (yfinance closes; `raw_n2_xlc_members.csv`). A fund like XLC cannot rotate: it buys and sells all members in proportion. Any rotation from platforms to old media was done by active managers picking stocks inside the sector. If that preference reverses, Disney is the largest old-media name such managers would sell. If money instead leaves XLC as a whole, Disney is sold in proportion to its 6% weight. That is mechanical and, on the evidence above, small.
- **Low-volatility, quality and dividend-growth funds:** Disney is not among the top 25 holdings of USMV, SPLV, QUAL, VIG, SCHD or DGRO (stockanalysis.com, holdings dated 2026-10-31 to 2026-12-14, secondary). The rest of each list is behind a paid subscription, so **membership is UNKNOWN**. The issuers' own full files did not download at the addresses I tried (wrong addresses, not refusals). How these funds moved from 10-06 to 12-14 (yfinance): SPLV +4.2%, NOBL +6.4%, SCHD +3.2%, DGRO +0.8%, VIG −0.6%, USMV −0.1%, QUAL −8.5%. Disney's daily correlation with each since 10-06 is 0.46 to 0.61, about the same as with the equal-weight S&P 500 fund (0.62). **Disney did not move like a "defensive fund" stock specifically.**
- **Fund flows since October:** no free source found that gives them. UNKNOWN.

### N2.4 Analysts: nearly unanimous, targets chasing the price

| Measure | Value | Source and date |
|---|---|---|
| Ratings | strong buy 7, buy 21, hold 4, sell 1, strong sell 0 (33). A month earlier: 6 / 21 / 4 / 1 | yfinance, 2026-12-15 22:55 ET |
| Mean target | $137.55 (median $135.50; high $195, low $86), against the 12-15 close of $129.72: **+6.0%** | yfinance |
| Mean target, second source | $133 to $134 | TIKR blog pages "last updated 2026-12-15" (secondary). **Sources differ, shown both** |
| Morgan Stanley | Overweight; target $125 → $133 (11-04) → $138 (11-19) → **$153 (12-11)**: three raises in six weeks | TIKR, secondary |
| Tigress Financial | Buy; $136 → **$170** (12-10) | TIKR, secondary |
| TD Cowen | Hold, $123, reiterated early December | TIKR, secondary |
| Forecast for fiscal 2027 earnings per share | $7.62 now; $7.49 thirty days ago (before the 11-17 results): **+1.8%**. 14 analysts raised, 2 cut in 30 days | yfinance `eps_trend`, `eps_revisions` |
| Fiscal 2028 forecast | $8.58 now; $8.37 thirty days ago: +2.5% | yfinance |
| Oct to Dec 2026 quarter forecast | $2.09 now; $1.97 thirty days ago: +6.2% | yfinance |

- **Reading:** the price rose 27% while next year's forecast rose 1.8%. The rise is almost all a higher multiple, as the thesis says. Almost every analyst already rates it a buy, so few upgrades are left to give. The likely next move in opinion is a downgrade on valuation. That is a crowding of opinion, not of positions.
- yfinance's upgrade and downgrade feed shows no Disney action after 2026-10-16, while the secondary sources show several. **That feed is incomplete; do not read it as "no changes since results".** The search results mixed November 2024 and November 2025 articles with 2026 ones, and I dropped every item whose date I could not confirm.

### N2.5 Insiders since October: sellers of expiring options, no buyers seen

Source: the EDGAR company page listing 28 Form 4s (insider trade reports) filed 2026-10-02 to 2026-12-08, read by WebFetch at 22:58 ET. Ten of them were filed on 10-02 and cover 2026-09-30 director stock awards (per yfinance's list). I read six filings in full and one index page. File: `raw_n2_form4_read.tsv`. The remaining filings appear in yfinance's insider list (secondary).

| Date | Who | What | Shares | Price |
|---|---|---|---|---|
| 2026-11-18 | Robert Iger, director (former chief executive) | exercised options expiring 2026-12-21 and sold the shares | 321,694 | $122.82 average |
| 2026-11-18 | Paul Roeder, chief communications officer | same, options expiring 2026-12-21 | 4,854 | $123.16 |
| 2026-11-18 | Horacio Gutierrez, chief legal officer | sale under a pre-set trading plan adopted 2025-12-11 | 2,568 | $120.00 |
| 2026-11-30 | Hugh Johnston (finance chief) and Gutierrez (two of seven filings dated 12-02; the other five not read in full) | performance share awards from fiscal 2024 vested; not purchases | 58,695 and 39,410 | $0 |
| 2026-10-16 to 12-07 | Brent Woodford, controller | five exercise-and-sell lots of 2,400 to 6,474 | about 18,900 in total | $111.68 to $132.30 |

- **No open-market purchase by any insider since October** in the filings I read or in yfinance's list (yfinance's "purchases" count of 35 is award grants, not buys). The sales are small and mostly forced by expiring options. **They say nothing about insiders' view.** Absence of buying at 17 times earnings is equally uninformative.

### N2.6 What Disney was bought with, and how heavily it traded

Source: yfinance adjusted daily closes for the 503 stocks in SPY's 2026-12-14 holdings file, plus 25 style and sector funds, 2026-10-06 to 2026-12-14 (one vendor). Files: `raw_n2_basket_returns.csv`, `raw_n2_style_etfs.csv`, `raw_n2_dis_daily_path.csv`, `raw_n2_dis_volume.csv`; scripts `n2_basket.py`, `n2_path.py`.

**Disney ranked 14th of 503 S&P 500 stocks** (+27.1%). The median stock rose 1.5% and 53% rose; SPY fell 10.5%, XLK (technology) 24.2%, MTUM (momentum) 22.0%.

| Large companies (SPY weight 0.25% or more) that rose most, 10-06 to 12-14 | Return | Daily correlation with Disney |
|---|---|---|
| Disney | +27.1% | 1.00 |
| McDonald's | +24.6% | 0.39 |
| IBM | +23.2% | 0.19 |
| Home Depot | +19.2% | 0.54 |
| Amgen | +18.6% | 0.27 |
| Eli Lilly | +17.9% | 0.29 |
| Procter and Gamble | +17.2% | 0.38 |
| Mastercard / Visa | +16.1% / +15.9% | 0.64 / 0.61 |
| Walmart / Costco | +14.6% / +14.1% | 0.30 / 0.14 |

Smaller names that rose with it: Charter +60.7%, Clorox +35.1%, Hasbro +30.1%, Lowe's +23.3%, Comcast +23.0%, Yum +22.5%, TKO +24.1%, Omnicom +19.5% (the stock most correlated with Disney day to day, 0.73).

- **The basket:** large companies outside technology with steady consumer or media cash flows: old media and cable, restaurants and staples, home improvement, payments, big pharma. This is a "not-technology" trade, consistent with thread 8. Yet Disney's day-to-day moves tracked the equal-weight fund only loosely (correlation 0.62).
- **How much is Disney's own:** regressing Disney's 48 daily returns on the equal-weight S&P 500 fund (RSP) and technology (XLK) gives a beta of 1.06 to RSP and −0.15 to XLK, explaining 44% of daily variation. **Market and technology moves account for about 3 of the 24 log points. About 21 are Disney's own** (estimate; few days; fitted on the window it explains). This agrees with thread 8's finding that only about 10 of 35 points fit the rotation pattern.
- **The path:** 10-06 to 11-13 +14.4% (RSP +4.2%, XLK −15.7%); results week 11-13 to 11-20 −0.8% while SPY fell 8.6%; 11-20 to 12-14 **+12.1% while technology recovered** (XLK +2.8%, Meta +17.6%). Disney kept rising after technology turned, so the latest leg is not "flight from technology". Biggest day: 11-18, the day after results, +4.6% while RSP fell 0.2%.
- **Volume:** average 10.27M shares a day from 10-06 against 10.25M from January to early October 2026: **unchanged**. The first leg (+14.4%) came on light volume, 8.1M a day, 21% below normal. Results week ran 15.6M; since 11-23, 12.4M (+21%). Up days and down days averaged the same volume (10.37M against 10.32M). **No sign of heavy accumulation or of distribution (heavy selling on down days).** A rise on light volume is what a market with few sellers looks like. It is not proof of strong buying.

### N2.7 Verdict on N2

**NOT CROWDED on every positioning measure I can see (short interest, options, volume, index-fund holdings). CROWDED in opinion (85% buy ratings, targets chasing price). Ownership flows since October: UNKNOWN.**

- **The marginal buyer appears to be active long-only managers** (funds that only buy, never short) choosing non-technology large companies with steady cash flows, and then Disney's own story after results. It is not short sellers covering, not index funds (both checked funds shrank) and not options speculators. This is INFERRED from what is absent; the 13Fs will show it.
- **What would show them leaving, in the order it would appear:**
  1. Disney falling on days the market or technology rises, several times (daily, free).
  2. Heavy volume on down days: down-day volume running well above up-day volume, from today's parity.
  3. A valuation downgrade from one of the 28 buy-rated analysts. With 85% bullish, the first downgrade is information.
  4. Short interest rising again at the 12-15 and 12-31 settlements (about 2026-12-24 and 2027-01-09). A rise would be new sellers, not leaving holders, but it adds supply.
  5. The fourth-quarter 13Fs (by about 2027-02-16): who bought October to December, and how concentrated. Capital Group (Capital World, American Balanced) is the one to read first.
- **Bearing on the short idea:** **leaves it open, slightly weakens the "crowded exit" version.** Without short-sale or option crowding, there is no forced selling to accelerate a fall. A fall would need holders to change their minds, which is slower. The near-unanimous analyst view is the one crowded thing, and it reverses only on news.
- **Size:** not sizeable from this material. Thread 8's estimate of about 9 to 10 points given back if technology's relative loss fully reversed stands as the nearest figure, and this thread suggests that loss reversing would not by itself undo Disney's own 21 points.
- **Shows first:** daily prices and volume. Then short interest about 2026-12-24. Then the Disney report about 2027-02-01 (estimated). Then the 13Fs by about 2027-02-16.
- **What would close the thread:** the fourth-quarter 13Fs naming the buyers, plus one quarter of daily relative-strength data through a technology rebound.

---

## Thread N1: fuller hotels, flat parks. Discounting, or a strong on-site guest and a weak day visitor?

Sources: Disney's 10-K filings for fiscal 2022 to 2025 and 10-Q filings for nine quarters, downloaded from SEC EDGAR filing pages (public, with the contact string the SEC requires, supplied by the local setting) at 23:01 to 23:04 ET; fiscal 2026 from the 10-K on disk (`../2026-12-15_first-pass/raw_fy26_10k.txt`). Text extracts: `raw_n1_fy2022_10k.txt` to `raw_n1_fy2025_10k.txt`, `raw_n1_10q_hotel_metrics_extract.txt`. Arithmetic: `n1_hotel_mix.py`, tables `raw_n1_annual_hotels_vs_parks.csv` and `raw_n1_quarterly_hotels_vs_parks.csv`. "Domestic" is Disney's word for its US parks and resorts.

**Disney's definitions matter (10-K footnotes):** occupancy = room nights occupied ÷ room nights available. Available room nights cover Disney hotels **and Vacation Club (timeshare) units at the parks that owners are not using**, and **include rooms temporarily out of service**. So refurbishment does not shrink the base. Heavier owner use of Vacation Club units does shrink it. Attendance counts unique daily entries, so a person visiting two parks in one day counts once. Per-room spending = room revenue plus hotel food, drink and merchandise ÷ occupied room nights.

### N1.1 The annual record

| Fiscal year (ends about 1 Oct) | Occupancy | Rooms available (thousand nights) | Occupied, estimate (thousand nights) | Occupied change, 52-week basis (range from rounding) | US attendance | Spending per visitor | Spending per room | US parks and experiences profit |
|---|---|---|---|---|---|---|---|---|
| 2021 | 42% | 10,451 | 4,389 | | | | | −$1,139M |
| 2022 | 82% | 10,073 | 8,260 | | not meaningful (pandemic reopening) | +13% | +19% | $5,332M |
| 2023 | 85% | 10,096 | 8,582 | +3.9% (+2.7 to +5.2) | +6% | +3% | 0% | $5,876M |
| 2024 | 85% | 10,193 | 8,664 | +1.0% (−0.2 to +2.2) | +1% | +3% | +3% | $5,878M |
| **2025** | **87%** | 10,236 | 8,905 | **+2.8% (+1.6 to +4.0)** | **−1%** | **+5%** | +3% | $6,375M (+8%) |
| 2026 (53 weeks) | 88% | 10,434 (10,237 on 52 weeks) | 9,182 (9,009 on 52 weeks) | +1.2% (0.0 to +2.3) | +3% with the extra week (about +1% without; the 10-K credits 1 point of ticket revenue to attendance and 2 to the extra week) | +4% | +4% | **$7,398M (+16%)** |

- **The room base did not shrink.** On a 52-week basis it went from 10,073 to about 10,237 thousand nights, +1.6% over four years. Occupancy gains are real extra occupied nights, not a smaller denominator. Closures, conversions to Vacation Club and refurbishment do not explain it. One caveat stays open: if Vacation Club owners used more of their own units, the base would shrink, and new club towers would grow it; the two may offset. I could not separate them.
- **From fiscal 2023 to 2026 (52-week basis), occupied room nights grew about 5% while attendance grew about 1%** (+1%, −1%, about +1%). People staying in Disney hotels became a larger share of park visitors. Nearly all of that gap opened in **fiscal 2025**.
- **What the 10-Ks credit hotel revenue to** (growth in the whole "resorts and vacations" line, which includes cruise and Vacation Club):

| Fiscal year | From more occupied room nights | From higher average room rates |
|---|---|---|
| 2023 | 4 points | not named |
| 2024 | 1 point | 1 point |
| 2025 | **2 points** | **not named** |
| 2026 | not named (2 points from the extra week) | **2 points** |

  In fiscal 2025, the year hotels outran the parks, the 10-K credits growth to filling rooms and names no room-rate gain. In fiscal 2026 it is the reverse. A rate gain too small to round to a point would go unnamed, so fiscal 2025 rates may have risen a little. But **fiscal 2025 is the year that fits "filling rooms", and fiscal 2026 does not.**

### N1.2 Quarter by quarter: where the gap actually opened

Occupied room night change against the same quarter a year earlier, against attendance change (10-Qs; occupancy rounded to a whole point, so each occupied figure carries about ±1.2 points):

| Quarter | Occupancy (prior year) | Occupied nights | Attendance | Gap, hotels minus parks | Spending per visitor | Spending per room |
|---|---|---|---|---|---|---|
| Oct to Dec 2023 | 85% (88%) | −2.4% | 0% | −2.4 | +4% | +1% |
| Jan to Mar 2024 | 90% (89%) | +2.4% | +2% | +0.4 | +5% | +3% |
| Apr to Jun 2024 | 83% (84%) | −0.6% | 0% | −0.6 | +1% | +4% |
| Oct to Dec 2024 (hurricanes) | 85% (85%) | −0.3% | −2% | +1.7 | +4% | +5% |
| Jan to Mar 2025 | 92% (90%) | +2.1% | +2% | +0.1 | +5% | +5% |
| **Apr to Jun 2025** (Epic Universe opened 2025-05-22; Easter moved into this quarter) | **86% (83%)** | **+4.6%** | **0%** | **+4.6** | **+8%** | +2% |
| Oct to Dec 2025 | 87% (85%) | +2.8% | +1% | +1.8 | +4% | +4% |
| **Jan to Mar 2026 (the soft quarter)** | **89% (92%)** | **−3.0%** | **−1%** | **−2.0** | +5% | **+7%** |
| Apr to Jun 2026 | 91% (86%) | +5.8% | +3% | +2.8 | +4% | +3% |
| Jul to Sep, each year (derived: annual minus three quarters) | about 82% (2024), 85% (2025), 85% (2026) | | | | | ±2 points from rounding alone |

- **The gap is not a steady trend.** It has gone both ways: negative in late 2023 and in January to March 2026. It has been large once: April to June 2025, with hotels +4.6% on flat attendance and spending per visitor +8%. Two named events sit in that quarter, both candidate causes: Universal's Epic Universe opening on 2025-05-22, and Easter moving into the quarter. Neither has been tested here.
- **In the soft quarter Disney chose price over occupancy.** January to March 2026: occupancy fell 3 points, occupied nights about −3%, spending per room +7%. That quarter's 10-Q credits resort revenue to "an increase in average daily hotel room rates" and names no room-night gain. **This is the opposite of filling rooms by discounting.** It is the thesis's price-over-volume mechanism, seen at the hotels.

### N1.3 Who is the weak visitor? What management said (transcripts on disk)

| Date | Speaker | Words |
|---|---|---|
| 2026-02-02 (Q1 FY26 call) | Hugh Johnston, finance chief | "because international visitors do tend to stay in Disney hotels less, we do have a bit less visibility on that front … we pivoted our marketing and sales efforts, promotional as well as marketing efforts, to a more domestic audience. And we're able to keep attendance rates high from that perspective." |
| 2026-08-05 (Q3 FY26 call) | Analyst question | names "after 2 p.m. pricing at Walt Disney World, Anaheim resident pricing at Disneyland, and a new evening access option" |
| 2026-08-05 | Josh D'Amaro, chief executive | promotions target "a value consumer, maybe … a local resident … a guest who's looking for some flexibility"; "we did see strong domestic tourist and local resident growth, and that growth helped offset continued international attendance softness, although we've seen some moderation in that regard"; "with 4% per cap growth we're certainly not discounting our way to volume growth" |
| 2026-11-17 (Q4 FY26 call) | D'Amaro | "we're being really smart with targeted promotions and programs for Florida residents or our Annual Passholder base. We're even doing that with Disney+ members"; "Q1 forward resort bookings at Walt Disney World they're pacing up compared to the prior year" |

- **Management names the off-site soft group as international visitors**, and says it replaced them with domestic guests through promotions. It says local residents were **growing** in April to June 2026. Disney gives no split by guest type (SEARCH-NOT-FOUND in the 10-Ks and the three transcripts). These are management's words, not measurements, and management has a reason to say them.

### N1.4 So which is true?

| Version | Verdict | Evidence |
|---|---|---|
| Disney fills rooms by discounting | **Partly, fiscal 2025 only** | Fiscal 2025 hotel growth credited to room nights, with no rate named. The finance chief describes a promotional pivot to domestic guests. Fiscal 2026 is rate-led, and in its soft quarter Disney let occupancy fall to hold rate (+7% per room) |
| The on-site guest is strong, the day visitor and local weak | **Half right.** The off-site visitor did weaken in fiscal 2025 | My estimate: off-site attendance fell 2% to 5% in fiscal 2025 (table below). But management names international visitors as the cause, and says locals grew in 2026 with help from offers |
| A third reading the evidence fits better | **Mix shift plus targeted offers** | International (mostly off-site) visitors fell. Disney replaced them with US tourists who stay on-site and with locals bought through resident, passholder and Disney+ offers. Spending per visitor still grew 4% to 5% a year |

**How far did off-site visitors fall in fiscal 2025?** This is my estimate. It assumes people per room and park days per room night did not change; both are UNKNOWN. Disney does not publish how many park visitors stay on-site, so I bracket it. For scale, the published industry estimate of calendar-2024 visits to Disney's six US parks is 17.8M + 12.1M + 10.3M + 8.8M + 17.3M + 10.0M = 76.3M (TEA via Park Lore, secondary). That counts a park-hopper twice, unlike Disney's count.

| Share of visitors staying in Disney hotels | Attendance −0.5% | −1.0% | −1.5% |
|---|---|---|---|
| 25% | −1.6% | −2.3% | −2.9% |
| 35% | −2.3% | −3.0% | −3.8% |
| 45% | −3.2% | −4.1% | −5.0% |

- **Evidence against the short idea from this episode:** fiscal 2025 already had an off-site decline of roughly this size. US parks and experiences profit still rose 8% ($5,878M to $6,375M), because spending per visitor rose 5% and hotels filled. A soft day visitor on its own has been absorbed once.

### N1.5 If locals and day visitors become the soft part: which lines, how big, what shows first

- **Lines that carry it:** ticket revenue (theme park admissions, $12,709M across all Disney parks in fiscal 2026, 10-K) and in-park food, drink and merchandise (part of $9,124M, which also includes hotel and international sales). Annual pass revenue sits in ticket revenue. Disney does not report it separately (SEARCH-NOT-FOUND), nor the number of passholders.
- **Rough size, estimate:** I assume US in-park revenue of about $13B to $17B (my estimate from the lines above, assuming about 80% is US, as US parks are 80% of parks revenue: $27,917M of $34,873M). I assume 55% to 75% of visitors are off-site, and that 40% to 70% of lost revenue is lost profit (costs only partly flex; CATO's point). Then **a 5% fall in off-site visitors at unchanged spending per head costs about $0.2B to $0.4B of profit, 2.5% to 5.5% of the $7.40B US parks profit.** That exceeds CATO's $185M gap to the guidance floor. Locals and passholders spend less per visit than the average, so the real number is likely at the low end.
- **Leading signs before Disney reports:**
  1. **Florida-resident and Southern California-resident ticket offers:** how deep, which dates, and whether they extend into peak weeks or start earlier than last year. Resident offers sit behind a sign-in on Disney's site (MARCO's watch, 12-15), so only the public announcement and press coverage can be read.
  2. **Annual pass terms:** a sales pause, or a pause lifted; blockout dates removed; down-payment offers enlarged. Thread 3 found prices +4.4% on 2026-10-06 and the $99 down payment unchanged.
  3. **Offers aimed at the off-peak day guest:** after-2 p.m. tickets, evening access, Disney+ member offers. More of these, or richer ones, means the day guest needs more help.
  4. **Weekday against weekend crowds:** the wait-time trackers that would show it challenged readers tonight and are on the stop list. Not readable.
- **Shows first in Disney's own numbers:** the Oct to Dec 2026 10-Q (about 2027-02-01, estimated). The test: occupancy against 87% a year earlier and attendance against +1%. Then the Jan to Mar 2027 10-Q (about May 2027) against 89%. **If occupancy falls while spending per room rises sharply again, that is price over volume. If attendance falls while occupancy holds, the off-site visitor is going.**

### N1.6 Verdict on N1

- **Bearing on the short idea:** **leaves it open, and moves where to look.** It weakens "Disney is discounting its hotels to look full": in fiscal 2026 the hotels led on price. It supports the thesis's mechanism directly: in the one soft quarter, Disney gave up 3 points of hotel occupancy to raise spending per room 7%. It weakens "the local is the weak link": management says locals grew, though with help from offers.
- **Size:** about $0.2B to $0.4B of US parks profit for each 5% fall in off-site visitors (estimate, wide). Fiscal 2025 showed a fall of that order being absorbed.
- **Shows first:** the 10-Q due about 2027-02-01 (estimated), quarter by quarter on the table above.
- **What would close the thread:** two more quarters (to May 2027) of occupancy, attendance and spending per room. Or a disclosure of the on-site share of attendance or passholder counts; Disney has never given one.

---

## Other threads I noticed (not pursued)

1. **Old media and cable re-rated together.** Charter +60.7%, Comcast +23.0%, Disney +27.1%, Fox +12.1%, TKO +24.1% while the internet platforms fell, 10-06 to 12-14. If one common cause drove the group (a deal, a regulatory change, a theme), Disney's own 21 points may be partly a group re-rating that can reverse as a group.
2. **Capital Group's position.** Capital World Investors +46.8% (to 21.2M shares) and American Balanced Fund +12.7% in the quarter to 2026-09-30. A concentrated active holder that was adding before the rally is the holder whose exit would matter most. Read its 13F by about 2027-02-16 first.
3. **July to September 2026: hotels flat, parks up.** Derived occupancy was about 85% against 85% while attendance rose 3% (excluding the extra week). If right, off-site and local visits grew that quarter. That fits the "bought with offers" reading and would show in per-visitor spending by type. The rounding error (±2 points) is too large to say yet.
4. **Analyst targets chasing the price.** Morgan Stanley raised its target three times in six weeks ($125 to $153) and Tigress to $170. A count of target raises that follow price moves, against those that follow estimate changes, would test whether opinion is momentum.
5. **The Jan 2028 $150 calls: 35,879 contracts, the largest open line.** Whether these were bought or written by holders (covered calls) changes how they behave on a fall. The daily change in open interest at that strike, from a free source, could show when the position was built.

## What I could not establish

- **Fund flows** into the defensive, quality, dividend and sector funds since October: no free source found. UNKNOWN.
- **Whether Disney is held at all by USMV, SPLV, QUAL, VIG, SCHD or DGRO**: the free lists stop at the top 25. UNKNOWN.
- **Who bought Disney from October to December**: 13Fs not yet filed (by about 2027-02-16).
- **Implied volatility and open interest history**: yfinance gives a snapshot only.
- **Analyst actions in full since 11-17**: yfinance's feed stops at 10-16. The secondary pages I read give three firms' actions; the rest were from search summaries whose dates did not check out, and were dropped.
- **Form 4s**: read 6 in full and 1 index page of the 28 filed 2026-10-02 to 2026-12-08; the rest from yfinance (secondary).
- **N1**: the share of park visitors staying on-site, people per room, passholder counts, and resident-offer terms (behind a sign-in). Disney discloses none of them. The Vacation Club owner-use effect on available room nights. The Jul to Sep quarters are derived, ±2 points.
- **The 12-15 close in daily price files**: yfinance's daily download ended at 12-14 for most stocks, so all returns are to 12-14. The 12-15 close of $129.72 is from yfinance's quote.

## Sites that stopped me

| Site | What happened | What I did |
|---|---|---|
| benzinga.com | HTTP 403 with no message, on the first request | Not retried (the rule allows one logged retry under the browser-style name; I took the article from other sources instead) |
| nasdaq.com | No data in 30 seconds (no answer, not a refusal) | Not retried |
| aol.com | HTTP 404 (page missing, not a stop) | Used Park Lore for the same figures |
| ishares.com, invesco.com | My guessed download addresses returned ordinary web pages, not files (wrong addresses, not refusals) | Used stockanalysis.com's top-25 lists |
| stockanalysis.com | Full holdings behind a subscription (not a stop; no sign-in attempted) | Reported top 25 only |

No CAPTCHA, challenge or block page was met. No sign-ins. No site on the stop list was contacted. No SEC API was called: insider filings were read by WebFetch from EDGAR pages, and 10-K and 10-Q documents were downloaded from EDGAR's public filing archive with the contact string the SEC requires (supplied by the local setting, not written anywhere).

## Sources (accessed 2026-12-15, ET)

| Source | URL | Time |
|---|---|---|
| FINRA consolidated short interest (public dataset) | https://api.finra.org/data/group/otcMarket/name/consolidatedShortInterest | 22:55 |
| yfinance (Yahoo): holders, ratings, targets, estimates, insiders, option chains, daily prices | via `/home/willi/Research-workspace/.venv/bin/python` | 22:55 to 23:05 |
| State Street SPY holdings, as of 2026-12-14 | https://www.ssga.com/us/en/intermediary/library-content/products/fund-data/etfs/us/holdings-daily-us-en-spy.xlsx | 22:56 |
| State Street XLC holdings, as of 2026-12-14 | https://www.ssga.com/us/en/intermediary/library-content/products/fund-data/etfs/us/holdings-daily-us-en-xlc.xlsx | 22:56 |
| EDGAR Form 4 list, Disney | https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001744489&type=4&dateb=&owner=include&count=40 | 22:58 |
| Form 4s read (see `raw_n2_form4_read.tsv`) | https://www.sec.gov/Archives/edgar/data/1744489/000162828026075328/0001628280-26-075328.txt and the five others listed there | 22:58 to 23:01 |
| TIKR, Morgan Stanley note (secondary) | https://www.tikr.com/blog/disney-is-up-18-in-a-year-morgan-stanley-sees-more-upside | 23:00 |
| TIKR, Tigress note (secondary) | https://www.tikr.com/blog/disney-is-up-23-in-a-year-tigress-financial-sees-another-28 | 23:00 |
| stockanalysis.com ETF holdings (secondary) | https://stockanalysis.com/etf/usmv/holdings/ (and /splv/, /qual/, /vig/, /schd/, /dgro/) | 23:01 |
| Disney 10-K fiscal 2025 | https://www.sec.gov/Archives/edgar/data/1744489/000174448925000155/dis-20250927.htm | 23:01 |
| Disney 10-K fiscal 2024 | https://www.sec.gov/Archives/edgar/data/1744489/000174448924000276/dis-20240928.htm | 23:01 |
| Disney 10-K fiscal 2023 | https://www.sec.gov/Archives/edgar/data/1744489/000174448923000216/dis-20230930.htm | 23:01 |
| Disney 10-K fiscal 2022 | https://www.sec.gov/Archives/edgar/data/1744489/000174448922000213/dis-20221001.htm | 23:01 |
| Disney 10-Qs, nine quarters (all nine addresses in `raw_n1_10q_sources.txt`; e.g. Jan to Mar 2026) | https://www.sec.gov/Archives/edgar/data/1744489/000174448926000037/dis-20260328.htm | 23:03 to 23:04 |
| Disney 10-K fiscal 2026 and call transcripts (on disk) | `../2026-12-15_first-pass/` | read 22:55 |
| TEA 2024 attendance via Park Lore (secondary) | https://parklore.com/vault/peek-extras/attendance-2024/ | 23:02 |

## Files in this directory

- Scripts: `n2_short_interest.py`, `n2_yf_snapshot.py`, `n2_fetch_holdings.py`, `n2_options.py`, `n2_basket.py`, `n2_path.py`, `n1_fetch_10k.py`, `n1_fetch_10q.py`, `n1_hotel_mix.py`.
- N2 tables: `raw_n2_finra_short_interest.csv`, `raw_n2_option_chain_snapshot.csv`, `raw_n2_options_output.txt`, `raw_n2_dis_realized_vol.csv`, `raw_n2_yf_*.csv/json`, `raw_n2_yf_snapshot_output.txt`, `raw_n2_form4_read.tsv`, `raw_n2_basket_returns.csv`, `raw_n2_basket_output.txt`, `raw_n2_style_etfs.csv`, `raw_n2_xlc_members.csv`, `raw_n2_dis_daily_path.csv`, `raw_n2_path_output.txt`, `raw_n2_dis_volume.csv`, `raw_n2_closes_2026.csv`, `dl/spy.xlsx`, `dl/xlc.xlsx`.
- N1 tables: `raw_n1_annual_hotels_vs_parks.csv`, `raw_n1_quarterly_hotels_vs_parks.csv`, `raw_n1_10q_hotel_metrics_extract.txt`, `raw_n1_fy2022_10k.txt` to `raw_n1_fy2025_10k.txt` (text of the filings). The downloaded HTML (49 MB) was moved out of the repository to the session scratchpad. The fetch scripts re-create it.
