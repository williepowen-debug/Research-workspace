#!/bin/bash
# Night-22 count (UTC 2026-12-19). Run at or after 21:30 ET 12/19. Usage: pull_night22.sh <SCRATCH_DIR> <OUT_DIR>
# Two pulls of the Ghawar boxes, the wide-box "did the satellites fly" check, modeled cloud, angle, bands and plant heat.
set -u; mkdir -p "$1" "$2"; S="$(realpath "$1")"; O="$(realpath "$2")"; cd "$(dirname "$0")"; N=../2026-12-18_ghawar-night20-late; PY=../../../../.venv/bin/python3
for K in 1 2; do RAW="$S/n22_raw$K"; mkdir -p "$RAW"; i=0
  for SN in "2026-12-01 5" "2026-12-06 5" "2026-12-11 5" "2026-12-16 4"; do i=$((i+1)); set -- $SN
    $PY -I $N/night4.py "$RAW" "$1" "$2" > "$O/output_pull$K.txt" 2>&1; mv $N/manifest.tsv "$O/manifest_pull${K}_$i.tsv"; done
  $PY -I $N/episodes5.py "$RAW" > "$O/episodes_pull$K.txt" 2>&1; done
cmp "$O/output_pull1.txt" "$O/output_pull2.txt" && echo IDENTICAL
mkdir -p "$S/n22_wide"; $PY -I wide.py "$S/n22_wide" 2026-12-17 > "$O/wide.txt" 2>&1
$PY -I cloud.py 2026-12-19 > "$O/cloud.txt" 2>&1
$PY -I geometry_hawiyah.py "$S/n22_raw1" "$S/n22_wide" > "$O/geometry_hawiyah.txt" 2>&1
$PY -I plants_baserate.py "$S/n22_raw1" > "$O/plants_baserate.txt" 2>&1
grep WARN "$O"/output_pull*.txt; grep -E "^2026-12-1[89]" "$O/output_pull1.txt"; grep "2026-12-19" "$O/wide.txt"; cat "$O/cloud.txt"; grep -E "^2026-12-19" "$O/plants_baserate.txt"
