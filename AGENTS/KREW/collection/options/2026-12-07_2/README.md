# KRE options, volume and open interest: 2026-12-07_2

Session the volume belongs to: **2026-12-07** (end of day). Yahoo open interest = 2026-12-04 close (18 of 1026 nonzero lines differ from 2026-12-07_2); OCC open interest = 2026-12-04 close (data test, `../history/oi_vintage.tsv`). Method, caveats and what free data cannot show: `../README.md`. Results: `SUMMARY.txt`.

| File | What |
|---|---|
| source/ | raw Yahoo chain, raw OCC series search, read times from `date` |
| lines_volume_oi.csv | every line: session volume (Yahoo), Yahoo OI, OCC OI |
| by_expiry.csv, by_strike.csv, by_expiry_strike.csv | call/put volume beside call/put open interest; ratios kept separate |
| oi_change.csv | every line whose open interest changed, classed |
| oi_near_markings.csv | open interest within 1% of each chart marking |
| SUMMARY.txt | all of the above in words and tables |
| MANIFEST.tsv | file, source, read time, sha256 |
