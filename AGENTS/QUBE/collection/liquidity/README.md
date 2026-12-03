# 4D — QQQ liquidity and trading cost (SET 4, topic 6)

**Status:** RULES ONLY. Committed before any table; the commit is the timing receipt.

## Rule
- **Dollar volume:** daily close x volume, QQQ, 1999 on (Yahoo daily bars, unadjusted close, one vendor). Reported: the 20-session and 252-session averages now, by calendar year (median daily), and the trend as the ratio of each year's median to the prior year's. The 12/02 bar and any overnight-session bar from 12/07 are labelled with their basis.
- **Premium or discount to net asset value:** Invesco's own published history for QQQ (the issuer's premium/discount file or page), dated as read. Reported: the full span the file gives, its median, 5th and 95th percentile (in basis points), the count of days beyond ±25 bp, and the values on the trough dates of `collection/episodes/EPISODES.tsv` that fall inside the file's span (QQQ rows). If Invesco refuses automated access, that is a stop: named, and the substitute (if any) labelled as not the issuer's.
- **Bid-ask spread:** the median bid-ask spread Invesco publishes for QQQ and QQQM (its stated window, dated). No spread is computed from quotes by QUBE: free data has no full quote history.
- **Turnover:** daily volume as a multiple of shares outstanding (the fund's published shares outstanding where it can be read for the date, otherwise the nearest published figure, named), 20-session average now and its percentile since the earliest date both are known.
- **QQQ against QQQM:** expense ratio, net assets, median spread, 20-session average dollar volume, and the premium/discount median for each, from the issuer, dated.
- **For TERRY, one descriptive paragraph:** what a retail-size QQQ order (1 to 100 shares, or 1 to 10 option contracts' worth of shares) should expect for spread cost and market depth, from the figures above. No structure, no size, no rule.
- **Reading:** descriptive; no test, no label beyond REPORTED-ONLY / REPRODUCED for each figure.

## RESULTS

**Run:** pull Thu Dec 3 09:32:38 EST 2026 (pull stamp `20261203T1432Z`, every request 14:32:38 to 14:32:54 UTC); study run Thu Dec 3 09:34:55 EST 2026 (both times from system `date`). Built by a QUBE-spawned session; nothing committed.
**Rebuild (repository root):** `.venv/bin/python -I AGENTS/QUBE/collection/liquidity/scripts/pull.py` (writes a new stamped set into `sources/`), then `.venv/bin/python -I AGENTS/QUBE/collection/liquidity/scripts/run.py [--stamp 20261203T1432Z]`. The full printed output is `out/run.txt`; the tables are the CSV files in `out/`.

### Sources

| Source | What | Date of the data | Label |
|---|---|---|---|
| Invesco (the issuer), `dng-api.invesco.com`: the same endpoints the issuer's own QQQ and QQQM product pages call | prices file (NAV, closing price, closing bid/ask midpoint, shares outstanding, 30-day average volume, median bid-ask spread); fund details (net assets); daily premium/discount history; premium/discount frequency table; NAV history | effective 2026-12-02; premium/discount history 2025-01-01 to 2026-09-30; NAV history 2016-10-25 to 2026-12-02 | issuer |
| Invesco product pages for QQQ and QQQM (`invesco.com/us/en/financial-products/etfs/...`) | expense ratio; the issuer's definition of the median spread | read 2026-12-03 14:32 UTC; the expense field carries no effective date | issuer |
| `collection/prices/QQQ.csv` | QQQ daily bars, 1999-03-10 to 2026-12-02, close not adjusted for dividends | to 2026-12-02 | Yahoo, one vendor |
| `sources/20261203T1432Z_yahoo_QQQM_daily.csv` | QQQM daily bars, 2020-10-13 to 2026-12-02 | to 2026-12-02 | Yahoo, one vendor |
| `collection/2026-12-02_A4_flows/net_assets_nport.csv` | the fund's quarter-end net assets, 2019-09-30 to 2026-09-30 | per quarter | the fund's SEC N-PORT filings |
| `collection/episodes/EPISODES.tsv` | QQQ trough dates | as filed | QUBE |

**Access:** Invesco answered every request with HTTP 200 to the plain client string "QUBE research script" (13 files, sha256 for each in `sources/20261203T1432Z_MANIFEST.json`). No refusal, no challenge page, no identity change. This differs from the HTTP 406 recorded on 2026-12-02 in `collection/DATA_MAP.md` and in A4; that line was not edited here (outside this folder). `scripts/pull.py` was edited once after the pull ran (only the path printed for the manifest), so its present sha256 is not the one that ran.
**Saved sources:** `sources/`, 1.9 MB in all (two product pages are 0.64 MB each), so nothing is kept in the scratchpad.

### 1. Basis of the last bar

The 2026-12-02 bar in `QQQ.csv` closes at 666.26, which equals Invesco's published closing price for 2026-12-02: a **settled regular-session close**. Its volume, 37,118,600 (Yahoo), is 53,098 shares (+0.14%) above Invesco's 37,065,502 for the same day. No overnight-session bar is in the data, which ends 2026-12-02. REPRODUCED (comparison); both figures REPORTED-ONLY.

### 2. Dollar volume (close x volume, Yahoo)

| Fund | 20-session average (2026-11-04 to 2026-12-02) | 252-session average (2025-12-02 to 2026-12-02) | 20-session average shares a day |
|---|---|---|---|
| QQQ | $40.25B | $32.19B | 61.5M |
| QQQM | $1.71B | $1.15B | 6.4M |

REPRODUCED, one vendor. The last 20 sessions run 25% above the 252-session average; they include the 2026-10-06 to 2026-11-20 fall and the rebound after it.

**QQQ median daily dollar volume by calendar year** (`out/dollar_volume_by_year.csv`; REPRODUCED; 1999 starts 03-10, 2026 ends 12-02; 1999 to 2003 carries the collection's QQQ against `^NDX` integrity caveat):

| Year | Sessions | Median $B | Ratio to prior year |
|---|---|---|---|
| 1999 | 207 | 0.76 | |
| 2000 | 252 | 2.49 | 3.28 |
| 2001 | 248 | 3.02 | 1.21 |
| 2002 | 252 | 2.47 | 0.82 |
| 2003 | 252 | 2.26 | 0.92 |
| 2004 | 252 | 3.50 | 1.55 |
| 2005 | 252 | 3.36 | 0.96 |
| 2006 | 251 | 4.12 | 1.23 |
| 2007 | 251 | 5.53 | 1.34 |
| 2008 | 253 | 6.95 | 1.26 |
| 2009 | 252 | 4.26 | 0.61 |
| 2010 | 252 | 3.74 | 0.88 |
| 2011 | 252 | 3.41 | 0.91 |
| 2012 | 250 | 2.73 | 0.80 |
| 2013 | 252 | 2.13 | 0.78 |
| 2014 | 252 | 3.14 | 1.47 |
| 2015 | 252 | 3.24 | 1.03 |
| 2016 | 252 | 2.66 | 0.82 |
| 2017 | 251 | 3.39 | 1.28 |
| 2018 | 251 | 6.65 | 1.96 |
| 2019 | 252 | 5.07 | 0.76 |
| 2020 | 253 | 9.48 | 1.87 |
| 2021 | 252 | 13.31 | 1.40 |
| 2022 | 251 | 19.20 | 1.44 |
| 2023 | 250 | 17.49 | 0.91 |
| 2024 | 252 | 16.01 | 0.92 |
| 2025 | 250 | 25.08 | 1.57 |
| 2026 (to 12-02) | 231 | 29.97 | 1.20 |

In plain words: the median day in 2026 traded about $30B of QQQ, about 12 times the 2000 median and 6 times 2019's. The trend is not smooth: since 2018, years up 40% or more (2018, 2020, 2021, 2022, 2025) alternate with years down 8% to 24% (2019, 2023, 2024); over the whole record the falls run from 4% (2005) to 39% (2009).

Cross-check: Invesco's published 30-day average volume is 61,537,923 shares (REPORTED-ONLY; the file does not define the window). Yahoo gives 60,375,100 over the last 30 calendar days and 55,597,660 over the last 30 sessions (REPRODUCED).

### 3. Premium or discount to NAV (Invesco's daily history)

Invesco publishes, for each day, the closing bid/ask midpoint against that day's NAV. The file fills weekends and holidays forward with the prior day's value; only trading days are used here (437 of 638 calendar rows). Daily values REPORTED-ONLY; statistics REPRODUCED. Basis points (bp): 1 bp = 0.01%.

| Fund | Span (trading days) | Median | 5th percentile | 95th percentile | Lowest | Highest | Days beyond ±25 bp |
|---|---|---|---|---|---|---|---|
| QQQ | 2025-01-02 to 2026-09-30 (437) | −0.19 bp | −5.22 bp | +3.48 bp | −33.97 bp (2026-06-26) | +10.57 bp (2025-04-08) | 1 (1 below, 0 above) |
| QQQM | 2025-01-02 to 2026-09-30 (437) | −0.10 bp | −5.02 bp | +3.63 bp | −32.04 bp (2026-06-26) | +9.14 bp (2025-04-08) | 1 (1 below, 0 above) |

The file covers 2025 and the first three quarters of 2026 only; the fourth quarter of 2026, including the present fall, is not yet in it. The latest single day the issuer publishes (prices file, 2026-12-02): QQQ +1.39 bp (midpoint 666.22, NAV 666.127629); QQQM +1.94 bp. REPORTED-ONLY.

**QQQ on the episode trough dates** (`EPISODES.tsv`, QQQ rows; `out/premium_discount_troughs.csv`):

| Trough | Premium or discount |
|---|---|
| 2024-08-07 | outside the published span |
| 2025-04-08 | +10.57 bp, the highest close-to-NAV premium of the whole span |
| 2026-03-30 | +0.18 bp |
| 2026-07-29 | +1.33 bp |
| 2026-11-20 | outside the published span (the fourth quarter of 2026 is not yet published) |

All earlier QQQ troughs (1999 to 2022) fall before the span.

**Invesco's frequency table against its own daily values** (`out/frequency_table_check.csv`). Days above and below NAV match in three periods. In the first quarter of 2026 and the year 2025 the issuer counts one more day above NAV than its daily file shows, and in those two periods its above and below days add to one more than its own day count (62 against 61; 251 against 250). The extra day is very likely New Year's Day: the file carries a positive value on 2025-01-01 (+2.79 bp) and 2026-01-01 (+1.60 bp), both holidays. INTERPRETIVE. The table's only day beyond 0.25% is one day at a 0.26% to 0.50% discount in the second quarter of 2026, which is the −33.97 bp day on 2026-06-26. This is one issuer's data counted two ways, not an independent validation.

### 4. Median bid-ask spread (Invesco's published figure)

| Fund | Published median spread | Effective | What the rounding allows | One cent at the 12/02 close |
|---|---|---|---|---|
| QQQ | 0.00% | 2026-12-02 | under 0.005% (0.5 bp), i.e. under about $0.033 a share at $666.26 | 0.150 bp |
| QQQM | 0.01% | 2026-12-02 | 0.005% to 0.015% (0.5 to 1.5 bp), i.e. about $0.014 to $0.041 a share at $274.35 | 0.364 bp |

Published values REPORTED-ONLY; the rounding and one-cent arithmetic REPRODUCED. The window, in Invesco's words: the national best bid and offer at the end of each 10-second interval of each trading day over **the last 30 calendar days**, the difference divided by the midpoint, the median of those values, posted each business day. QQQM's 0.01% is above what a one-cent spread on QQQM would round to (0.00%), so its median spread is likely more than one cent; this is an inference from the rounding (INTERPRETIVE). The figure covers the regular session's quotes only; nothing here describes pre-market, after-hours or the overnight session.

### 5. Turnover (daily volume / shares outstanding)

Invesco's files give shares outstanding for one day only: **691,600,000 on 2026-12-02** (REPORTED-ONLY; net assets / NAV gives the same number). For earlier dates, shares are derived at each quarter end from the fund's N-PORT net assets divided by Invesco's NAV on that date (29 points, 2019-09-30 to 2026-09-30; REPRODUCED; `out/shares_outstanding_points.csv`). Each trading day uses the nearest point in time. Recent points: 663.8M (2025-12-31), 645.1M (2026-03-31), 665.5M (2026-06-30), 674.6M (2026-09-30), 691.6M (2026-12-02, published).

| Reading | Value |
|---|---|
| 20-session average turnover to 2026-12-02 | **8.89% of shares a day** (all 20 sessions use the published 12/02 figure) |
| Its percentile among the 1,785 20-session averages, 2019-10-25 to 2026-12-02 | **56.1** (share of readings at or below it) |
| Median of those averages | 8.37% |
| Low | 4.06% (2024-12-16) |
| High | 25.21% (2020-03-25) |

REPRODUCED (volume Yahoo; shares issuer-derived). Caveat: shares change daily with creations and redemptions, so between quarter ends a day's turnover can be off by the change since the nearest point. The earliest date both are known is set by the first N-PORT net-asset figure (2019-09-30).

### 6. QQQ against QQQM

| | QQQ | QQQM | Source and label |
|---|---|---|---|
| Net expense ratio | 0.18% | 0.15% | product pages read 2026-12-03 14:32 UTC; REPORTED-ONLY |
| Net assets | $460.69B (2026-12-02) | $109.37B (2026-12-02) | issuer fund details; REPORTED-ONLY |
| Shares outstanding | 691,600,000 | 398,760,001 | issuer prices file, 2026-12-02; REPORTED-ONLY |
| Median bid-ask spread (30 calendar days) | 0.00% | 0.01% | issuer, 2026-12-02; REPORTED-ONLY |
| 20-session average dollar volume to 2026-12-02 | $40.25B | $1.71B | Yahoo; REPRODUCED |
| Premium/discount median [5th, 95th percentile], 2025-01-02 to 2026-09-30 | −0.19 bp [−5.22, +3.48] | −0.10 bp [−5.02, +3.63] | issuer daily values; REPRODUCED |

QQQ holds 4.2 times QQQM's assets and trades 23.5 times its dollar volume. The expense difference is 0.03% a year, $3 a year on $10,000 held. Their premium/discount behaviour over the span is nearly the same, and both had their widest day on 2026-06-26.

### For TERRY (descriptive; no structure, no size, no rule)

A retail-size QQQ order, 1 to 100 shares ($666 to about $66,600 at the 2026-12-02 close of $666.26) or the 100 to 1,000 shares that 1 to 10 option contracts represent (about $66,600 to $666,000), meets a market where Invesco's published median quoted spread over the 30 calendar days to 2026-12-02 rounds to 0.00%, that is under 0.5 bp. The smallest possible spread, one cent, is 0.15 bp of the price; crossing half of a one-cent spread costs about $0.50 per 100 shares and $5 per 1,000. Size against the market is very small: 1,000 shares is about 0.0016% of the 61.5M shares that traded on an average day over the last 20 sessions (about $40B a day), and about 0.6% of an average minute's volume if volume were spread evenly over the session, which it is not. At the close, the price an order gets has sat within −5.2 to +3.5 bp of the fund's NAV on 90% of days in 2025 to September 2026 (about −$0.35 to +$0.23 a share at $666), with one day beyond 25 bp (−34 bp on 2026-06-26). What these figures do not show: the depth of the order book (free data has no quote history or book), spreads in fast markets inside the session (a 30-day median hides them), the fourth quarter of 2026 including the October–November fall (not yet in the issuer's premium/discount history), and anything about pre-market, after-hours or the overnight session that may start in December. QQQM, the same index at 0.03% a year less, publishes a wider median spread (0.01%) and trades about one twenty-third of QQQ's dollar volume.

### Not done or not available

- No spread was computed from quotes (rule). No order-book depth figure exists in free data.
- Invesco publishes daily premium/discount only for 2025 to 2026-09-30, so troughs before 2025 and the 2026-11-20 trough have no value.
- No daily history of shares outstanding from the issuer; quarter-end figures are derived from SEC net assets and the issuer's NAV.
- Invesco does not define the window of its "30-day average trading volume".
