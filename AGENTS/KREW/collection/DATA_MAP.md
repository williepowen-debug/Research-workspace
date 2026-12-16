# KRE data map

**Written 2026-12-02 21:28 ET (`date`) by KREW**, tranche A of PROME's packet `inbox/processed/2026-12-02_from-PROME_data-buildout-assignment.md` (Will's word, 21:18 ET). One row per dataset held. Commands run from the repository root. Basis: **R** reproduced (KREW's script regenerates it from saved sources) · **RO** reported-only (a source's figure, not recomputed) · **I** interpretive.

## New tonight (tranche A)

| Dataset | Folder | Source | Observed | Sources | Rebuild | Basis |
|---|---|---|---|---|---|---|
| A1 Daily price and volume, KRE with KBWB, KBE, XLF, IWM, SPY, 2006-06-22 → 12/01 | `2026-12-02_price-history/` | Yahoo (yfinance); State Street NAV as second source for KRE | read 2026-12-02 21:2x ET | **two for KRE's price path** (Yahoo close vs State Street NAV: median gap 0.000%, 99% of days within 0.75%); one for peers and volume | `.venv/bin/python -I AGENTS/KREW/collection/2026-12-02_price-history/build.py [--fetch]` | R |
| A1 Drawdowns: peak-to-recovery (6 of 10%+ on price; 10 on total return) and swing declines of 10%+ (64 Yahoo, 65 NAV; 57 with identical dates) | same | as above | to 12/01 | two | same | R |
| A1 Volatility regimes (21-session realized) | same, `kre_vol21.csv` | Yahoo adj close | to 12/01 | one | same | R |
| A2 Shares outstanding, NAV, assets, full history; five-session moves past ±15% (125 clusters) with NAV next 5/21/63 sessions | `2026-12-02_flows-history/` | State Street `navhist-us-en-kre.xlsx` (saved in `refresh_2026-12-02/source/`) | through 12/01 | one (official) | `.venv/bin/python -I AGENTS/KREW/collection/2026-12-02_flows-history/build.py` | R |
| A3 Holdings 12/01 (169 lines: 167 banks, 2 cash); change vs 10/09 and 6/30 | `2026-12-02_holdings/` | State Street daily holdings; REGINALD's 10/09 file and 6/30 N-PORT, read in place | as of 12/01, pulled 21:22 ET | one per date (issuer; SEC N-PORT for 6/30) | `.venv/bin/python -I AGENTS/KREW/collection/2026-12-02_holdings/build.py [--fetch]` | R |
| A4 Fund and index mechanics (rebalance rule, expense, turnover, distributions, creation unit) | `2026-12-02_fund-index-mechanics/` | SEC prospectus 485BPOS 10/26/2026; State Street fund page and factsheet; Yahoo distributions | 2026-12-02 | mixed, per row in its README | `bash AGENTS/KREW/collection/2026-12-02_fund-index-mechanics/build.sh <new folder>` | RO, creation unit I |
| A5 Short interest, twice monthly, 2017-12-29 → 11/30 (215 dates), against official shares | `2026-12-09_short-interest/` (newest; the routine reads the newest `*_short-interest/`); first pull `2026-12-02_short-interest/` (to 11/13) | FINRA consolidated short interest API; State Street shares | settlement 11/30 (pulled 2026-12-09 20:02 ET); next 12/15, publishes about 12/23–24 | one (FINRA) | `.venv/bin/python -I AGENTS/KREW/collection/2026-12-09_short-interest/build.py --fetch --no-daily` (copy to a new dated folder first) | R |
| A5 Daily short-sale VOLUME (not short interest), FINRA facilities only | same, `regsho_daily_short_volume_KRE.csv` | FINRA Reg SHO daily file | **12/01 only** (see gaps) | one | same | R |
| A6 Options open interest, plain, 18 expiries | `2026-12-02_options-oi/` | Yahoo option chain | read 21:26 ET (OI as of the prior OCC report) | one | `.venv/bin/python -I AGENTS/KREW/collection/2026-12-02_options-oi/build.py [--fetch]` | R |
| A7 Fleet index of KRE material (27 pointers) | `FLEET_INDEX.tsv` | other desks' files, read in place | 2026-12-02 | — | by hand | pointers only |
| Files from Will (drop folder, empty) | `from-will/` | Will | — | — | — | — |

## Held before tonight

| Dataset | Folder | Observed | Basis |
|---|---|---|---|
| Refresh: State Street NAV history workbook, Yahoo dailies 7/01 → 12/01, share windows | `refresh_2026-12-02/` | 2026-12-02 | R (`flows.py`) |
| Studies 3, 4, 6, stress tests, redemption history, prospective draft (to 10/30 prices, 11/02 flows) | `reports/`, `SYNTHESIS.md`, `REDEMPTIONS.md` | 2026-11-02/03 | per study: R, RO and I as marked there |
| KRE/QQQ transition signature (shared with QUBE on request) | `reports/2026-10-23_kre-qqq-transition-signature/` | 2026-10-23 | R (`build.py`) |
| REGINALD's 10/12 KRE studies and sources (51 files, copied) | `reginald_2026-10-12/` | 2026-10-12 | as REGINALD marked |
| Will's screenshots | `screenshots/` | before 11/02 | source images |

## What the new data says (detail in each folder's `SUMMARY.txt` or `README.md`)

1. **Where KRE sits:** 12.6% under its all-time closing high ($78.78, 1/14/2022) at the 12/01 close; the current swing from $77.93 (8/14) is −12.2% and still open. Since the index change (10/24/2011), 29 swing declines reached −12% and 17 of them (59%) went on to −15% or deeper ($66.24 on this leg) before a 10% rally; no time limit on that count. Realized volatility 20.8%, the 39th percentile since 2006: calm, not stressed.
2. **Flows carry no direction:** across the full history, after a five-session share drop past 15% (46 clusters), NAV over the next 21 sessions had a median of +0.6% and rose 51% of the time, against +0.9% and 55% for all windows. The count typically refills (median +14.6% in the next five sessions). The 11/20 drop is the 18th most negative five-session change since 12/2006, not a record; it was the largest since 2015.
3. **Short interest exceeds the share count:** 72.6M shares short on 11/13 against 64.4M outstanding (112.7%); 159.1% on 10/15, the highest in FINRA's file since 2017; 31 settlement dates at or above 100% since 2019. For an ETF this is possible because shares are lent on and new ones can be created; it is not by itself a squeeze signal.
4. **Options are mostly puts:** 1.71M put contracts against 0.47M calls open (ratio 3.64). Biggest lines: Jan-15-2027 puts at 62, 65, 58; Dec-18-2026 puts at 69 and 65. Plain open interest only; what it means for dealer positioning is HENRY's to say, and implied volatility is VIOLET's.
5. **December mechanics:** index rebalance Fri 12/18 (verified from the prospectus rule), the same day as the quarterly options expiry; secondary reweighting Tue 12/29; next distribution ex-date Mon 12/21 (CONFIRMED on State Street's 2026 schedule, read 2026-12-16: `2026-12-16_distribution/`; amount not declared).

## Gaps

- **S&P methodology PDF: 403 to automated access** (2026-12-02 21:23 ET). Stopped; rule taken from the SEC prospectus instead.
- **FINRA daily short-sale volume history:** CLOSED 2026-12-02 22:34 ET. Will's word in KREW's window (22:27 ET) allowed plain curl; one year is held in `2026-12-02_regsho-daily/` (253 trading days). The A5 row's single 12/01 file stays as it was pulled.
- Creation unit size is inferred (50,000), not read in a document. Distribution dates are one vendor. Index count (159 at 7/31) and fund line count (167 on 12/01) not reconciled.

## SET 1 (added 2026-12-02, PROME packet 2d80aedde8)

| Dataset | Where | Source | Observed | Sources | Rebuild | Basis |
|---|---|---|---|---|---|---|
| Chart markings (append-only) | `../workbook/CHART_MARKS.tsv` | A1 closes | drawn 2026-12-02 | one | by rule in its header | I (hindsight until tested) |
| Charts, weekly 5y and daily 1y | `charts/2026-12-02/` | A1 + ledger | bars to 12/01, 12/02 quote | one | `.venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-02/draw.py` | R |
| Relationship readings | `../workbook/RELATIONSHIPS.tsv` | A1, A2, A5, A6, FRED DGS10/DGS2, constituents | as of 12/01 (short interest 11/13) | per row | `.venv/bin/python -I AGENTS/KREW/collection/relationships/2026-12-02/build.py [--append]` | R |
| Constituent daily closes, 170 tickers since 2016 | `relationships/2026-12-02/constituents/` | Yahoo, one ticker at a time | read 2026-12-02 21:3x ET | one | `pull_constituents.py` (skips files present) | source |
| FRED 10-year and 2-year | `relationships/2026-12-02/source/` | FRED fredgraph CSV | observations to 12/01 | one (official) | curl per `MANIFEST.tsv` | source |
| Q1 study | `studies/2026-12-02_Q1/` | as defined in `QUESTIONS.md` (5ac027a5a5) | bars to 12/01 | one + FINRA | `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_Q1/run.py` | R |

## Per-session routine (from 2026-12-02 22:2x ET, DAEDALUS packet 4fef62a1f8 on Will's word 22:18 ET)

| Dataset | Where | Source | Observed | Sources | Rebuild | Basis |
|---|---|---|---|---|---|---|
| Routine: running prices, marking states, relationship rows, charts | `scripts/routine.py`; output `routine/<asof>/`; running price files `prices/<TICKER>.csv` (seeded once from A1, 2026-12-02, then append-only, except that from 2026-12-10 the re-pull check patches a Dividends cell stored as 0 when the vendor shows a dividend, and prints every other High, Low or Close difference without rewriting it); other desks' levels `scripts/owner_levels.tsv` (re-dated each session) | Yahoo daily bars and dividends; FRED API; State Street workbook (fresh each run); newest held short-interest folder (not refreshed); options open interest from the newest OCC file of known vintage in `options/history/oi_vintage.tsv` (from 2026-12-05; before, the 12/01 Yahoo snapshot every run; refresh with `options/build.py --fetch`); constituents only with `--refresh-members` | per run, printed first | per row | `.venv/bin/python -I AGENTS/KREW/collection/scripts/routine.py [--append] [--refresh-members]`; `--selftest` (9 known answers); `--append-only` re-tries a completed run's readings | R; returns = close plus dividend over previous close (12/01 reproduced: KRE/SPY 63-session −1.90% vs −1.91% on Yahoo adj; KRE–KBWB 0.906 both) |
| FINRA daily short-sale volume, KRE, 253 trading days 2025-12-01 to 12-02 | `2026-12-02_regsho-daily/` | FINRA Reg SHO consolidated daily files, plain curl (Will 22:27 ET) | to 12/02 | one | `bash AGENTS/KREW/collection/2026-12-02_regsho-daily/fetch.sh <first> <last> <scratch dir>` then `build.py` | R |

## SET 2 (added 2026-12-02, PROME packet SET 2 on Will's word 22:37 ET)

| Dataset | Where | Source | Observed | Sources | Rebuild | Basis |
|---|---|---|---|---|---|---|
| Q2 study (support retest, participation) | `studies/2026-12-02_Q2/` | prices/KRE.csv, constituents, 12/01 membership | bars to 12/02 | one | `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_Q2/run.py` | R |
| 2B options: volume beside open interest by expiry and strike; OI change; OI near markings | `options/<date>/` | Yahoo chain (volume 12/02 session; OI 12/01) and OCC per-line OI (12/02) | read 2026-12-02 22:50 ET | two for OI change (Yahoo vs OCC) | `.venv/bin/python -I AGENTS/KREW/collection/options/build.py [--fetch]`; each OCC file's as-of close is set by a data test and recorded in `options/history/oi_vintage.tsv` (2026-12-05) | R (run 1 of 2 before routine.py) |
| 2B options: daily KRE volume and put/call volume ratio | `options/history/kre_options_volume_daily.csv` | OCC volume query, monthly files (free query limit: 2 years) | 2024-12-02 to 12/02 (502 sessions) | one (OCC, halved: both sides counted); 12/02 agrees with Yahoo within 2% | `build.py --backfill` | R |
| 2C sources: JPM, BAC, WFC, C, USB, PNC, COF, FITB, KEY, IWN, KRE, SPY (Yahoo); DGS2, DGS10, DTWEXBGS, BAMLH0A0HYM2 (FRED) | `studies/2026-12-02_SET2C/source/` | Yahoo; FRED fredgraph | read 22:44 ET; bars to 12/02, FRED to 12/01 (dollar 11/27) | per row | `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_SET2C/pull.py` (skips files present) | source |
| 2C studies Q4 (holdings), Q5 (big banks not held), Q6 (macro by year) | `studies/2026-12-02_SET2C/` | as above, plus constituents | to 12/02 (Q6 to 11/27) | one vendor + FRED | `q4.py`, `q5.py`, `q6.py` | R |
| 2C Q7: HENRY's KRE/QQQ transition signature re-run | `studies/2026-12-02_Q7_kre-qqq-rerun/` | Yahoo, FRED, VIOLET's frozen HY archive | to 12/02 | one + FRED | `build.py --cache <its source> --asof 2026-12-02` | R |
| 2A literature | `literature/` | papers, free copies | 2026-12-02 | per row in `SOURCES.tsv` | by hand | I |

## SET 3 and SET 4 (added 2026-12-02, PROME packets on Will's word 22:40 ET)

| Dataset | Where | Source | Observed | Sources | Rebuild | Basis |
|---|---|---|---|---|---|---|
| 3A episode ledger (64 swing declines), events at lows | `episodes/` | A1 closes, Yahoo adjusted, FRED, State Street shares, constituents; events from fetched news pages | to 12/02 | one vendor + FRED + official | `.venv/bin/python -I AGENTS/KREW/collection/episodes/build.py` | R (events I) |
| 3B event days 2015–2026 | `events/` | Yahoo adjusted; FRED release calendar; Fed calendar; SEC 8-K 2.02 | to 12/02 | per class | `events/build_dates.py` (network) then `events/build.py` | R |
| 3C rate beta by year and regime | `rates/` | Yahoo adjusted; FRED DGS2, DGS10 | to 12/01 | one vendor + FRED | `rates/build.py` | R |
| 4A calendar effects | `calendar/` | Yahoo adjusted | to 12/02 | one | `calendar/build.py` | R |
| 4B 13F holders, 2026-06-30 and 2026-09-30 | `holders/` | SEC EDGAR 13F-HR | filings to 12/02 | one (SEC) | `holders/pull.py` (network) then `holders/build.py` | R |
| 4C liquidity | `liquidity/` | Yahoo close and volume; State Street NAV, shares, fund page (spread) | to 12/01 | vendor + official | `liquidity/build.py` | R (spread RO) |

## SET 5 (added 2026-12-03, PROME packet SET 5 on Will's word 09:13 ET)

| Dataset | Where | Source | Observed | Sources | Rebuild | Basis |
|---|---|---|---|---|---|---|
| 5A KRE N-PORT holdings, 9 quarter-ends 2024-09-30 to 2026-09-30; member prices and volume 2024-06 to 12/02 (186 names, 14 missing); current holdings 12/02; Model L past test and frozen 12/18 preview | `rebalance/2026-12-18/` | SEC EDGAR N-PORT-P (series S000012325, declared contact); Yahoo; State Street holdings file | read 2026-12-03 09:18–09:22 ET | SEC + one vendor + issuer | `fetch_nport.py`, `parse.py`, `pull_prices.py`, `build.py [--sens]` (README § Rebuild) | R (model: MODELLED) |
| 5B Q4 2026 earnings calendar, KRE top 30 + JPM BAC WFC C USB PNC | `earnings/` (helper-built, KREW-reviewed) | SEC EDGAR submissions (declared contact); company release pages; three IR sites refused (Wells Fargo, U.S. Bancorp, Regions) | read 2026-12-03 | per row | `fetch.py`, `build.py` | R (dates CONFIRMED or ESTIMATED per row) |
| 5C volatility profile; KRE and SPY daily OHLC 2006-06-22 to 12/02 | `volatility/` | Yahoo; option chain twice, both UNUSABLE | read 2026-12-03 09:27–09:38 ET | one vendor | `pull.py`, `build.py` | R |
| 5D sister funds (KBE, IAT, KBWB, QABA, DPST; KBWR now FDIQ) | `sisters/` (helper-built, KREW-reviewed, review note 9738518b9a) | issuer pages and holdings files; Yahoo; direxion.com refused | read 2026-12-03 | issuer + one vendor | `fetch.py`, `pull.py`, `build.py` | R |
| 5E intraday shape; Yahoo 5-minute bars from 2026-09-10, hourly from 2024-01-08 | `intraday/` (helper-built, KREW-reviewed) | Yahoo; 5C daily OHLC | read 2026-12-03 | one vendor | `pull.py`, `build.py` | R |
