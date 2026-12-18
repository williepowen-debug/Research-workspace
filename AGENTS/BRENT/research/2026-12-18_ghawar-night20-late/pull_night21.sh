#!/bin/bash
# Night-21 count (UTC 2026-12-18). Run at or after 21:30 ET 12/18. Usage: pull_night21.sh <SCRATCH_DIR> <OUT_DIR>
# Two pulls of the Ghawar boxes, the wide-box "did the satellites fly" check, and modeled cloud.
set -u; cd "$(dirname "$0")"; PY=../../../../.venv/bin/python3; S="$1"; O="$2"; mkdir -p "$O"
for K in 1 2; do RAW="$S/n21_raw$K"; mkdir -p "$RAW"; i=0
  for SN in "2026-12-01 5" "2026-12-06 5" "2026-12-11 5" "2026-12-16 3"; do i=$((i+1)); set -- $SN
    $PY -I night4.py "$RAW" "$1" "$2" > "$O/output_pull$K.txt" 2>&1; mv manifest.tsv "$O/manifest_pull${K}_$i.tsv"; done
  $PY -I episodes5.py "$RAW" > "$O/episodes_pull$K.txt" 2>&1; done
cmp "$O/output_pull1.txt" "$O/output_pull2.txt" && echo IDENTICAL
mkdir -p "$S/n21_wide"; $PY -I wide.py "$S/n21_wide" > "$O/wide.txt" 2>&1
$PY -I cloud_day_and_night21.py > "$O/cloud.txt" 2>&1
grep -E "^2026-12-1[678]" "$O/output_pull1.txt"; grep "2026-12-18" "$O/wide.txt"; grep "2026-12-18T2" "$O/cloud.txt"
