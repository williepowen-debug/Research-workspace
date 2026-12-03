# KRE refresh, 2026-12-02 (KREW's first session)

**Written 2026-12-02 21:12 ET (`date`) by KREW.** What happened to KRE after the collection's data ended (prices 2026-10-30, official flows 2026-11-02). Nothing earlier in the collection is overwritten; this folder adds to it.

## Sources (hashes in `MANIFEST.tsv`)

| File | What | Observed | Basis |
|---|---|---|---|
| `source/kre_navhist.xlsx` | State Street official KRE NAV, shares outstanding, total net assets, 2006-06-19 to 2026-12-01 | downloaded 2026-12-02 21:09 ET from `https://www.ssga.com/library-content/products/fund-data/etfs/us/navhist-us-en-kre.xlsx` | official issuer data |
| `source/yahoo_daily_...csv` | Yahoo daily Close, Adj Close, Volume for KRE, KBWB, SPY, IWM, XLF, ^TNX, 2026-07-01 to 2026-12-01 | read 2026-12-02 21:11 ET | one vendor; the 12/02 daily bar was not yet published |
| 12/02 closes | KRE 68.45, KBWB 85.25, SPY 738.86, IWM 276.97, XLF 57.21 | `fetch.py price`, 21:08 to 21:10 ET; KRE `regularMarketTime` 2026-12-02 16:00 ET | settled regular-session close, Yahoo only |

`flows.py` reproduces every flow figure below offline from the saved workbook and writes `kre_shares_2026-10-30_to_2026-12-01.csv`.

## 1. Price, 10/30 close to 12/02 close (no distribution in the window, so price return = total return)

| Fund | 10/30 | 12/02 | Change |
|---|---:|---:|---:|
| KRE | 72.01 | 68.45 | −4.94% |
| KBWB | 88.42 | 85.25 | −3.59% |
| SPY | 755.72 | 738.86 | −2.23% |
| IWM | 279.33 | 276.97 | −0.84% |
| XLF | 56.51 | 57.21 | +1.24% |

KRE's lowest close since 2026-06-03 was $68.32 on 2026-11-20; 12/02 is $0.13 above it. 2026 range of closes: $62.62 (3/18) to $77.93 (8/14). Vendor 50-day average 70.92, 200-day 71.12 (Yahoo, read 12/02): KRE is under both. **Reproduced** from vendor data; one vendor.

## 2. The decoupling has faded (daily co-movement, not returns)

KRE–KBWB correlation of daily adjusted returns, Yahoo. The 8/4–10/30 value reproduces the collection's 0.719 exactly on today's pull.

| Window | Correlation |
|---|---:|
| 63 sessions 8/4–10/30 (collection) | 0.719 |
| 21 sessions to 10/30 | 0.672 |
| 22 sessions 11/02–12/01 | 0.906 |
| 21 sessions to 12/01 | 0.906 (33rd percentile of all 21-session windows since 2012; median 0.934) |
| 63 sessions 9/2–12/01 | 0.797 (still carries September; median since 2012 is 0.940) |

**Reproduced**, same vendor as the collection, so not independent validation. Reading: in November KRE moved with other bank stocks about as usual. The summer anomaly has not been shown to return; whether it is over is one month of data.

## 3. Rates days since 10/30 (interpretive, small sample)

On the 10 sessions ^TNX rose (vendor), KRE averaged +0.12% against SPY +1.04%; on the 11 sessions it fell, KRE −0.50% against SPY −1.11%. KRE lags the market when yields rise and holds up better when they fall. ^TNX 4.929 (10/30) to 5.054 (12/01), vendor bars. Consistent with REGINALD's 12/01 10Y re-run (`AGENTS/REGINALD/reports/2026-12-01_10Y-vs-banks/REPORT.md`), which is REGINALD's.

## 4. Flows: the largest five-session share contraction in the series since 2015, reversed in two sessions

Official State Street shares outstanding:

| Window | Shares | NAV | Total net assets |
|---|---:|---:|---:|
| 11/13 → 11/20 (5 sessions) | −20.60M (−31.99%) | −6.02% | −36.08% |
| 11/20 → 11/24 (2 sessions) | +15.20M (+34.70%) | +2.10% | +37.53% |
| 10/30 → 12/01 | +1.00M (+1.80%) | −4.38% | −2.66% |
| 2025-12-31 → 12/01 | −3.05M (−5.11%) | +6.24% | +0.81% |

- The 11/13–11/20 contraction, about **$1.44B** of redemptions at each day's NAV, is the most negative five-session change in the series since 2015, ahead of 2023-03-24 (−30.89%, the SVB week) and 2020-04-20 (−25.30%). Shares 43.80M on 11/20, the lowest count since 2023-03-13 (42.05M).
- Shares and NAV fell **together** that week, the pattern the collection called more informative than divergence (`REDEMPTIONS.md` § Monthly patterns). It then reversed: +5.20M on 11/23 and +10.00M on 11/24 (the third-largest daily percentage change by size since 2024, of 732).
- Shares on 12/01: 56.60M, 1.8% above 10/30.

**What this does not show:** who redeemed or why; that bank deposits, capital or credit changed; a direction for KRE. A wrapper drop of a third that refills within two sessions is more consistent with an authorized participant's inventory or a large holder moving in and out in kind than with a sustained exit; that reading is **interpretive**. A sustained exit would look like the count staying down while price and comparable funds also fell.

## 5. Vendor field caution

Yahoo `totalAssets` read 2026-12-02 = 4,005,288,448, which equals State Street's **10/30** total net assets to the dollar, while Yahoo `navPrice` = 68.87751, State Street's **12/01** NAV. Dividing one by the other (as a vendor-derived share count does) mixes a 10/30 figure with a 12/01 figure and gives 58.15M shares against the official 56.60M, and it could not have seen the 11/13–11/24 swing. Use the State Street workbook for shares.
