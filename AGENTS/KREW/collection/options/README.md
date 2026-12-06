# KRE listed options: volume and open interest, a dated daily record

**Built:** 2026-12-02 22:49 to 22:52 ET by KREW (PROME SET 2 packet, part 2B, on Will's word 2026-12-02 22:37 ET: "look into current options flow and volume etc."). **Run 1 of the two hand runs** PROME asked for before the daily pull goes into `scripts/routine.py`; a charter line for it is Will's word in KREW's window.
**Extends:** tranche A6, `../2026-12-02_options-oi/` (Yahoo open-interest snapshot read 2026-12-02 21:26 ET), which is read here and never modified.

## Run

From the repository root:

```
.venv/bin/python -I AGENTS/KREW/collection/options/build.py --fetch     # new dated folder + OCC month-to-date, then build
.venv/bin/python -I AGENTS/KREW/collection/options/build.py             # rebuild outputs from the latest dated folder and the history
.venv/bin/python -I AGENTS/KREW/collection/options/build.py --backfill  # one-time: every OCC month the free query allows (2 years)
```

`--fetch` writes a NEW folder named for the session the volume belongs to (the latest Yahoo last-trade day, Eastern time); if that folder exists it writes `<date>_2`, `<date>_3`, and never overwrites. OCC monthly files are saved with their read time in the name and are never overwritten; the latest read wins per day when the history is built.

## Layout

| Path | What |
|---|---|
| `<YYYY-MM-DD>/source/` | raw Yahoo chain (`yahoo_kre_option_chain.csv`), raw OCC series search (`occ_series_search_KRE.txt`), `read_times.json` (read times from `date`) |
| `<YYYY-MM-DD>/lines_volume_oi.csv` | every line: the session's volume (Yahoo), Yahoo open interest, OCC open interest |
| `<YYYY-MM-DD>/by_expiry.csv`, `by_strike.csv`, `by_expiry_strike.csv` | call and put VOLUME beside call and put OPEN INTEREST; put/call volume ratio and put/call open-interest ratio in separate columns |
| `<YYYY-MM-DD>/oi_change.csv` | every line whose open interest changed against the previous snapshot, each classed (see Method) |
| `<YYYY-MM-DD>/oi_near_markings.csv` | every line with open interest within 1% of a chart marking in `workbook/CHART_MARKS.tsv` |
| `<YYYY-MM-DD>/SUMMARY.txt`, `README.md`, `MANIFEST.tsv` | results in words; folder note; file, source, read time, sha256 |
| `history/source/occ_volume_KRE_<month>_read<stamp>.csv` | raw OCC volume-query downloads, one per month read |
| `history/kre_options_volume_daily.csv` | date, call_vol, put_vol, total, put_call_vol_ratio, source |
| `history/occ_adjusted_symbols_volume.csv` | volume on the non-standard symbol `2KRE`, kept out of the totals |
| `history/MANIFEST.tsv` | one row per raw download and per output |

## Sources

| Source | Gives | As-of | Basis |
|---|---|---|---|
| Yahoo option chain via yfinance | per-line volume, open interest, last-trade time | volume: the line's last trading day; open interest: the prior session's close | one vendor; secondary |
| OCC series search, `marketdata.theocc.com/series-search?symbolType=U&symbol=KRE` | per-line open interest, every listed KRE series | not stamped in the file; inferred (see Method) | primary (the clearing house) |
| OCC volume query, `marketdata.theocc.com/volume-query?...&symbol=KRE&reportType=M` | daily cleared volume by exchange, account class and call/put, one month per request | posted the evening of the trade day (12/02 was absent at 22:43 ET and present at 22:50 ET) | primary; free query refuses dates more than 2 years back |

## Method (decisions recorded, operator away)

1. **Yahoo volume.** Yahoo's per-line `volume` is the volume of that line's LAST trading day, not today's. A session's volume is the sum over lines whose last trade (converted to Eastern time) fell on that session. Summing every line on 12/02 would have given 114,406 instead of 59,292.
2. **OCC volume counts both sides of each trade.** Every one of 810 exchange x day x call/put groups in the November 2026 file is an even number (a trade appears once for the buying account class and once for the selling one). Contracts traded = OCC quantity / 2. Check: 12/02 OCC / 2 = 60,253 against Yahoo's 59,292 (ratio 0.984), two independent vendors on one session. Account classes (customer, firm, market maker) are kept in the raw files and are not used: they are not buyer or seller.
3. **Open-interest dating.** Yahoo read at 21:26 and again at 22:50 ET on 12/02: identical on all 1,075 lines, so Yahoo had not updated since its morning load. OCC's file read at 22:50 ET differs from Yahoo on 204 of 245 lines traded on 12/02, and on lines idle since before 12/01 only where Yahoo shows 0 (107, a Yahoo gap) or where open interest FELL (57; exercise moves open interest without a trade). No idle line rose. Read: Yahoo open interest = OCC's 12/01-close figure; OCC series search read after 20:00 ET = that day's close. Both are inferences; OCC does not date its file. Run 2 tests it: Yahoo's 12/03 load should equal OCC's 12/02 read line for line.
4. **Open-interest change.** Run 1 has no earlier OCC file, so the change is OCC (12/02 close) against the A6 Yahoo read (12/01 close): two vendors named. A line whose open interest ROSE by more than its 12/02 volume cannot have done so in one day (opening needs a trade), so it is classed as a prior vendor gap and kept out of the ranking; a FALL larger than the day's volume is classed apart too (exercise, or a gap). From run 2 the change is OCC against OCC, one primary source.
5. **Chart markings.** Read from `workbook/CHART_MARKS.tsv` (read only): zones use their anchor range, single levels their price; the trend line CM-KRW-004 is extended from its two anchors by sessions counted in `prices/KRE.csv`. Band = 1% below the low end to 1% above the high end. A "large" line is 10,000 contracts or more of open interest on one expiry, strike and side, fixed before the proximity was read. Descriptive only: never a gate, trigger or rule.
6. **Standard symbol only.** OCC lists a non-standard symbol `2KRE` under KRE (74,500 contracts open on 12/02; a leading digit usually marks an OCC FLEX or adjusted series, not verified). It is reported apart and kept out of all totals, so totals match the Yahoo chain's universe.
7. **Percentiles** are the share of OCC sessions held with a value at or below the latest (inclusive rank). A Yahoo-only day placed against OCC history is labelled cross-vendor.

**Method 3 replaced, 2026-12-05 (KREW, Will's window):** the clock rule "an OCC read after 20:00 ET is that day's close" was wrong: OCC posts at no fixed hour (the 12/02 close was up by 22:50 ET that evening; the 12/03 close was NOT up at 20:44 ET and was up by 13:07 ET on 12/04; the 12/02 22:50, 12/03 16:10 and 12/03 20:44 files are byte-identical). `build.py` now dates each OCC file from the data: a file byte-identical to one of known vintage takes that vintage; otherwise, on the lines that traded in the session, 50% or more changed against the prior close's file = that session's close, 10% or fewer = still the prior close (STALE: no change is computed, re-pull later), anything between or no reference = UNDETERMINED (label by hand). Every determination, with its evidence, is appended to `history/oi_vintage.tsv` (seeded by hand 2026-12-05 for the two earlier files). Yahoo's open-interest vintage is found the same way, by matching a held OCC file. The OCC-to-OCC change now uses only the prior close's file (a one-session change) and leaves out expiries on or before the vintage day. Chart-marking labels read outcome rows only (CM-KRW-003 had shown "CORRECTION"). Folders built before this change keep their old SUMMARY text; `2026-12-03_2/CORRECTION.md` records the mislabel there.

**Non-standard 2KRE lines (2026-12-05):** OCC's file lists 2KRE lines beside the standard KRE ones, with equal call and put open interest on every 2KRE line (144,500 on 12/04, 74,500 on 12/02). A hand read on 12/04 took the 2KRE January 15 2027 $66 put for the standard line (OBS-KRW-091). `build.py` and `studies/2026-12-05_Q30/q30.py` keep 2KRE out by symbol.

## What free data shows, and what it does not

Free data shows how many KRE option contracts traded in a day (volume) and how many remain open (open interest), by expiry, strike, and call or put. It does **not** show who started a trade, whether a trade opened a new position or closed an old one, which side was the buyer, or whether a print was a sweep or a block. High put volume is not "put buying"; a rise in open interest is not "new bets" by any named side. Nothing in this folder infers a buyer or a seller, and nothing here computes dealer positioning, gamma, max pain or implied volatility: dealer positioning is HENRY's (it publishes none for KRE), implied volatility is VIOLET's.

**What a paid feed would add.** Trade-level prints with the side each traded at (bid or ask), opening and closing flags per trade, and sweep and block labels would let the desk tell new positions from closed ones and estimate which side initiated.
Intraday time stamps per print would let volume be tied to price moves within the day; none of this is requested, and none is needed for the volume and open-interest record.

## Tried, refused, and blocked (2026-12-02, times ET from `date`)

| Time | Site and request | Response | Use |
|---|---|---|---|
| 22:43:28 | OCC volume query, daily, 12/01 | HTTP 200, CSV | probe; then monthly files saved |
| 22:43:42 | OCC volume query, daily, 12/02 | HTTP 200, text "Report date cannot be greater than 12/01/2026" | not yet posted at that time; posted by 22:50 |
| 22:44:16, 22:44:20 | OCC volume query, monthly, 2015-01 and 2008-01 | HTTP 200, text "Report date cannot be prior to 2 years" | a stated limit of the free query, not a block: history held 2024-12-02 to 2026-12-02 |
| 22:45:51 | Cboe `www.cboe.com/us/options/market_statistics/symbol_data/csv/?mkt=cone` | HTTP 200, 7.2 MB CSV (sha256 e18b3b87...c2e7) | not used: one exchange (Cboe Options) for the current day only, no history (KRE 12/02 there: 358 calls, 4,759 puts, under a tenth of the 60,253 OCC total); not saved |
| not requested | Cboe delayed-quote endpoint `cdn.cboe.com/api/global/delayed_quotes/...` | on the fleet's blocked record since 2026-11-20 (PROME to HENRY, 2026-11-29) | not touched |
| not requested | `www.theocc.com` main site | CYPHER recorded a 403 bot wall there on 2026-10-23 (`AGENTS/CYPHER/workbook/CHOKEPOINTS.tsv` CHK-23) | not needed: the `marketdata.theocc.com` endpoints answered plain requests |
| not requested | CME | blocks this machine | excluded by instruction |

**Blocked this session: none.** Every request used curl's default client string (or yfinance's own), sequentially, 3 s apart for OCC.

## Uncertain

- Both open-interest as-of dates are inferred, not stamped (Method 3). Run 2 checks them.
- OCC posted 12/02 volume between 22:43 and 22:50 ET; whether OCC revises a day after first posting is unknown. A later read of the same month replaces earlier reads in the history.
- OCC's free history is two years (502 sessions). Percentiles describe only that window, which contains no 2023-type bank stress.
- Yahoo's chain omits 337 lines OCC lists (1,103 contracts open) and shows 0 on 107 lines OCC shows open; totals of open interest use OCC when it is available.
