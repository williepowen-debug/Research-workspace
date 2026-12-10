# KRE short interest, refresh of 2026-12-09 (settlement 2026-11-30)

Pulled 2026-12-09 20:02 ET from FINRA's consolidated short interest API (one POST, symbol KRE), on Will's word in KREW's window ("yes see if you can pull it", 20:01 ET). A new dated folder per the collection's rule; the 2026-12-02 study is untouched.

- `build.py`: copied from `2026-12-02_short-interest/`. One change: a `--no-daily` flag that skips the Reg SHO daily-file loop (that history is held in `2026-12-02_regsho-daily/`). Run: `.venv/bin/python -I AGENTS/KREW/collection/2026-12-09_short-interest/build.py --fetch --no-daily`
- Shares outstanding: State Street, from `refresh_2026-12-02/source/kre_navhist.xlsx` (11/30: 57,802,585).
- Outputs: `short_interest_vs_shares.csv` (215 settlement dates, 2017-12-29 to 2026-11-30), `SUMMARY.txt`.

**Result (REPRODUCED, one vendor: FINRA):** 89,801,762 shares short at 11/30, the largest in the file; +17,223,934 (+23.7%) from 11/13, the third-largest two-week rise since 2017 (after 2023-03-15 +21.3M and 2025-04-15 +17.4M). 155.4% of shares outstanding, second to 10/15's 159.1%; percentile 99.1 of 215. Days to cover 5.11 (FINRA's average daily volume 17.6M). Of the ratio's rise from 112.7%: on the 11/13 share count it would read 139.4%, so most of it is more shares short, the rest a smaller fund.

**Limits:** the settlement is 11/30, so it does NOT include the 12/03 break; the count that does (settlement 12/15) publishes about 12/23–24. Short interest in an ETF can exceed shares outstanding (shares lent and re-lent; creation by authorized participants). KRE closed $69.42 on 11/30, 10.9% under its 252-session high: as at every earlier high reading, short interest follows falls (OBS-KRW-083). Positioning is rung 3: weight 0 on the odds. Q29 (high short interest across 15 funds) was INCONCLUSIVE, direction BETTER returns after high readings.
