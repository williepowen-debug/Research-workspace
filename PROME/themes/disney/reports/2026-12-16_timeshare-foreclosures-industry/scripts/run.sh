#!/bin/bash
# N15 rebuild, in order. Paths are arguments; downloads and text extracts (which name private individuals) stay OUTSIDE the repo.
# PDF -> text needs pymupdf (repo .venv). Parsing needs only the Python standard library.
set -e
S=${1:?scratch dir}; R=$(cd "$(dirname "$0")/.." && pwd); H=$(dirname "$0")
mkdir -p $S/pdf $S/txt $S/work
python3 -I $H/fetch.py $S/pdf 2022-01-01 2026-12-11 3          # sequential, 3 s apart, stops on any refusal or challenge
.venv/bin/python -I $H/totxt.py $S/pdf $S/txt                    # run from repo root
python3 -I $H/parse_all.py $S/txt $S/work/rows.json
python3 -I $H/aggregate.py $S/work/rows.json --out $S/work/monthly.csv
python3 -I $H/tables.py $S/work/monthly.csv > $S/work/tables.md
python3 -I $H/make_csv.py $S/work/monthly.csv $S/txt --out $R/timeshare_foreclosure_notices_monthly_by_developer.csv
python3 -I $H/validate_disney.py $S/work/monthly.csv $R/../2026-12-15_vacation-club-foreclosures/dvc_foreclosure_monthly_series.csv
python3 -I $H/check_rows.py $S/txt 061424 082826 111326
