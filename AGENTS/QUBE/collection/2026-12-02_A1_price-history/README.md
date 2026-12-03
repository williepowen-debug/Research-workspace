# A1 — QQQ full price and volume history, with the Nasdaq-100 and comparators (2026-12-02)

**Built:** 2026-12-02 21:22 ET by QUBE (PROME assignment edc69afc71, on Will's word 21:18 ET). **Rebuild:** `.venv/bin/python -I AGENTS/QUBE/collection/2026-12-02_A1_price-history/scripts/build.py` (writes into this folder; use `--out <new dated folder>` for a refresh, never overwrite a study).
**Sources:** Yahoo Finance via `yfinance`, daily, unadjusted with Adj Close column, regular session: QQQ, ^NDX, SPY, RSP, SMH, IWM, QQEW (First Trust Nasdaq-100 Equal Weighted). FRED `NASDAQ100` (current vintage) as the second source for the index. **Observation date:** through 2026-12-02 (the ETFs' 12/02 daily bars were blank at the vendor at 21:22 ET; the index's 12/02 bar was present and matches Nasdaq's own page, 27,367.56 vs 27,367.55).

| Output | Basis | Sources |
|---|---|---|
| `derived/drawdowns_10pct_QQQ.csv`, `_NDX.csv` | every close-to-close fall of 10%+ from a running peak: peak, the day −10% was crossed, trough, recovery, 63-session returns from the cross (knowable then) and from the trough (hindsight); `bubble_era` flag 1999–2003 | QQQ: one vendor. NDX: two sources, see below |
| `derived/rv20_*.csv` | 20-day realized volatility, annualized, ex-1999–2003 | one vendor |
| `derived/relative_performance.csv` | price-only change since 10/06, 11/20, 8/04 and year-end, all at the last COMMON date (2026-12-01) | one vendor |
| `summary.txt` | the run transcript | — |

**Two sources for the index, and where they disagree:** Yahoo ^NDX vs FRED NASDAQ100 closes, 10,307 shared days: identical in 2016–2026 (0 days over 0.1%, max 0.085%); 233 days over 0.1% in 2004–2015 (max 1.51%); 178 in 1999–2003; 22 in 1986–1998. **Treat pre-2016 index figures as one-vendor-plus-a-disputed-second.** The 1999–2003 QQQ-vs-index caveat (`collection/RESEARCH.md` § 1) applies to every row flagged `bubble_era`.

**Read (2026-12-02):** QQQ falls of 10%+: 20 since 1999, 13 outside 1999–2003. 63 sessions after the −10% cross (ex-bubble, n=12 completed): median +10.5%, 83% up; for the index since 1985 (n=27): median +8.9%, 70% up. The current fall (peak 759.66 10/06, crossed 11/02, trough 608.45 11/20, −19.90%) is NOT YET recovered. QQQ RV20 48.3% [12/01] = 98th percentile since 2004 ex-bubble. Since 10/06 to 12/01: QQQ −11.80%, SPY −5.14%, RSP +2.95%, SMH −26.15%, QQEW −11.45%.

## Manifest (sha256 at commit)

| File | Bytes | sha256 |
|---|---|---|
| `derived/drawdowns_10pct_NDX.csv` | 3,357 | 4379772def4d8159f8e7b27c9b023e0d870c909bdcf3dbfdf080a61ab3692a5d |
| `derived/drawdowns_10pct_QQQ.csv` | 1,934 | b369681e88c17b70a84c9c929df63b29a517be042b98a2287682fd1a90ae5719 |
| `derived/relative_performance.csv` | 398 | a22fd384f8d41866b761ca25ba28ea852b865593ead08a3ccc6f73fe0c9c1f02 |
| `derived/rv20_NDX.csv` | 148,077 | 37b4117a047c01a7a2d1182013dd51c00a986628b71e47560fbfa1968bf847ee |
| `derived/rv20_QQQ.csv` | 96,892 | b3f33bd7356c30636d7f22af1aa293c7102d1b09289ce9a44d023758f1f23bc0 |
| `scripts/build.py` | 6,814 | 3c6950fb8e30c3ac94826a826478bedffce6b562f9a6aaef6c034492d3162316 |
| `sources/fred_NASDAQ100.csv` | 193,477 | a47ac33b66ffc9b9528b3f72ca5019e24c25c64cd5d8f353ba54f499b5bf77c7 |
| `sources/yahoo_IWM.csv` | 798,055 | e1bd9a4327e5671a73633c43c146c991d4539d6092e81c458e39d3a54e38fefc |
| `sources/yahoo_NDX.csv` | 1,188,622 | f66b23f7262f044bb3e567796563d1aa4bf8c5008daf5220f1a1a02ec12f29fb |
| `sources/yahoo_QQEW.csv` | 616,680 | 0a1e36c758c2639f21f224ef194b4a685ae1835d414d1e2bd3a14661c893c90e |
| `sources/yahoo_QQQ.csv` | 826,914 | 3fa034d861f33bdbbec8092d838ce5f3d7163ac404c253f100cbd78fc5fb7267 |
| `sources/yahoo_RSP.csv` | 709,897 | 196020dc501b5efa5b61695ed90be507a7b3fbe12f3c19983b1f3fe330dbc469 |
| `sources/yahoo_SMH.csv` | 802,404 | 765b0c7c6696ca40d51e2863e8375b490a57b7fe6b8605f156be03d0d75b0e0d |
| `sources/yahoo_SPY.csv` | 958,825 | 041ffb8955ed14105eafbb0293e83fac4932dd37cfe9824dbb703ba0f6226026 |
| `summary.txt` | 7,213 | 29b44f4a1fa71cc4ce23a55e823814c796257abe3a8e08e247eae85ed54f89d8 |
