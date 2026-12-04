# MIDAS-21 grade inputs, 2026-12-04

- `deafut.txt`: CFTC legacy futures-only current-week file, https://www.cftc.gov/dea/newcot/deafut.txt, client `research-bot/1.0`, HTTP 200, retrieved 2026-12-04 15:32:29 ET (`date`). sha256 in the grading memo (`sha256sum deafut.txt`).
- `cot_metals_report.txt`, `cot_metals_rows.tsv`: `cot_metals.py --expect 2026-12-01` at 15:32:15 ET, rc 0, all reconciliation guards passed; re-run on the saved `deafut.txt` gives the same rows.
- `annual_2026_metals_oct_dec.tsv`: extract of https://www.cftc.gov/files/dea/history/deacot2026.zip (HTTP 200, 15:32 ET; zip hash in `deacot2026_zip.sha256`), gold/silver/platinum/palladium, as-of 2026-10-20 to 2026-12-01. It supplies the 11/24 vintage the desk had not read; its 12/01 and 11/17 rows equal the current-week file and the consumed ledger.
