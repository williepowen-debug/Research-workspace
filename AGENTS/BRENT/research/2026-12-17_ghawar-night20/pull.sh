#!/bin/bash
# Night-20 pull: wait until 21:32 ET, then two pulls of four non-overlapping FIRMS calls each.
cd "$(dirname "$0")"
PY=../../../../.venv/bin/python3
until [ "$(TZ=America/New_York date +%H%M)" -ge 2132 ]; do sleep 20; done
for N in 1 2; do
  RAW=/tmp/claude-1000/s/285434353363/scratchpad/firms_raw$N; rm -rf "$RAW"; mkdir -p "$RAW"
  i=0
  for SN in "2026-12-01 5" "2026-12-06 5" "2026-12-11 5" "2026-12-16 2"; do
    i=$((i+1)); set -- $SN
    $PY -I night4.py "$RAW" "$1" "$2" > "out_pull${N}_$i.txt" 2>&1
    mv manifest.tsv "manifest_pull${N}_$i.tsv"
  done
  cp "out_pull${N}_4.txt" "output_pull$N.txt"
  $PY -I episodes5.py "$RAW" > "episodes_pull$N.txt" 2>&1
  echo "pull $N done $(TZ=America/New_York date '+%H:%M:%S %Z')"
done
rm -f out_pull*_[123].txt
cmp output_pull1.txt output_pull2.txt && echo IDENTICAL
cmp episodes_pull1.txt episodes_pull2.txt && echo EP_IDENTICAL
