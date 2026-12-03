# KRE daily short-sale volume, FINRA Reg SHO consolidated files, 2025-12-01 to 2026-12-02

**Pulled 2026-12-02 22:2x to 22:34 ET by KREW** with plain curl, one file at a time, 1 s apart, on Will's word in KREW's window 22:27 ET: *"yes, use curl for the FINRA files"* (Python's default client had been refused earlier tonight; KREW had held for his word). Script `fetch.sh`; table `build.py`; result `SUMMARY.txt`, `kre_short_volume_daily.csv`.

- **Kept:** KRE's row from each day's file (`kre_rows.txt`) and every full file's size and sha256 (`files.tsv`). The full files (about 550 KB each, all symbols) are not kept.
- **Days requested:** only days with a KRE bar in `collection/prices/KRE.csv`. This CDN answers 403 for a file that does not exist (11/26/2026, Thanksgiving, stopped the first test), so a 403 on a trading day is treated as a refusal and stops the pull. None occurred: 253 of 253 trading days returned 200.
- **What it is:** shares sold short on FINRA-reported venues (dark pools and other off-exchange trades), about 28% of KRE's consolidated volume. Exchange trades are not in it.
- **What it is not:** short interest (positions held, `../2026-12-02_short-interest/`), or a count of bearish bets: market makers selling short to fill buyers make up most ETF short volume.
- **One source** (FINRA); consolidated volume from Yahoo for the share column.
