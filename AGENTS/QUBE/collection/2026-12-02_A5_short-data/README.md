# A5 — QQQ short interest and daily short-sale volume, FINRA (2026-12-02)

**Built:** 2026-12-02 21:28 ET by QUBE. **Rebuild:** `.venv/bin/python -I AGENTS/QUBE/collection/2026-12-02_A5_short-data/scripts/build.py [--days 25]`.
**Sources:** FINRA consolidated short interest (api.finra.org, public, no login; 2017-12-29 to 2026-11-13, 214 settlement dates; 2016 returned no rows); FINRA Reg SHO daily short-sale volume, consolidated NMS file (cdn.finra.org), last 25 trading days 2026-10-27 to 2026-12-01. One source each (FINRA), REPORTED-ONLY.
⚠️ **Short interest is a position; short-sale volume is a daily flow and includes market-maker hedging. They are never the same thing.** The volume file's "total" is FINRA-reported off-exchange volume, not tape volume.
**Read:** short interest 75.9M shares at 11/13 (−8.29% from 82.8M at 10/30; 89th percentile since 2017; record 90.1M at 2022-09-30); days to cover 1.33. Next settlement 11/28 publishes about 12/09. Short-sale volume ratio over 25 days: median 51.6%, 62.5% on the 11/20 low day.

## Manifest (sha256 at commit)

| File | Bytes | sha256 |
|---|---|---|
| `scripts/build.py` | 4,471 | 20f1e5b531d23a563f6aeaeb6780c8b2bfce830eb23e955fee56fdb941c99343 |
| `short_interest_QQQ.csv` | 8,800 | 8851afe743f14ac09bec0e24c6d22d48031a334721c26e436f159f31bed27d34 |
| `short_sale_volume_QQQ_daily.csv` | 1,454 | 0317d70cbaba6dbd97306ee9dccb6fa0adb568ca877ce0a253ff67d9878b578e |
| `sources/finra_short_interest_QQQ.json` | 98,594 | 9e89652b24229868d9f1ab7c2497b21c456f1dae85c2aca299a56c0ed1730cd3 |
| `sources/regsho_QQQ_lines.txt` | 1,410 | 25494b3aadea7769bf92e80a14f6a9f96aa54c6cd360e25b0aea613d9d1c8abc |
| `summary.txt` | 1,772 | 878750942061dba0eb8d4a70ece6038b1ab0ea53bcc12a5e41ea3df8f019b4b5 |
