#!/usr/bin/env bash
# KREW: FINRA Reg SHO daily short-sale VOLUME files (consolidated CNMS), plain curl, one file at a time, once.
# Will's word in KREW's window 2026-12-02 22:27 ET: "yes, use curl for the FINRA files".
# Usage (repo root): bash AGENTS/KREW/collection/2026-12-02_regsho-daily/fetch.sh <first YYYY-MM-DD> <last YYYY-MM-DD> <work dir for full files>
# Requests only days with a KRE trading bar in collection/prices/KRE.csv: this CDN answers 403 for a file that does not exist (11/26/2026 Thanksgiving),
# so a 403 on a TRADING day is treated as a refusal and stops the pull.
# Keeps only KRE's row per day (kre_rows.txt) and each full file's sha256 and size (files.tsv). Stops at the first 403 or non-text answer.
set -u
D="$(cd "$(dirname "$0")" && pwd)"; W="$3"; mkdir -p "$W"
[ -f "$D/files.tsv" ] || printf 'date\thttp\tbytes\tsha256\tkre_row\n' > "$D/files.tsv"
d="$1"
while [ "$(date -d "$d" +%s)" -le "$(date -d "$2" +%s)" ]; do
  dow=$(date -d "$d" +%u); ymd=$(date -d "$d" +%Y%m%d)
  if [ "$dow" -le 5 ] && grep -q "^$d," "$D/../prices/KRE.csv" && ! grep -q "^$d	" "$D/files.tsv"; then
    f="$W/current.txt"  # one scratch file, overwritten each day: nothing is deleted
    code=$(curl -sS -o "$f" -w '%{http_code}' --max-time 60 "https://cdn.finra.org/equity/regsho/daily/CNMSshvol$ymd.txt")
    if [ "$code" = "403" ] || { [ "$code" = "200" ] && ! head -1 "$f" | grep -q '^Date|Symbol'; }; then
      echo "STOP at $d: http $code (blocked or not the data file); nothing further requested"; exit 2
    fi
    if [ "$code" = "200" ]; then
      row=$(grep '|KRE|' "$f" || true); [ -n "$row" ] && echo "$row" >> "$D/kre_rows.txt"
      printf '%s\t%s\t%s\t%s\t%s\n' "$d" "$code" "$(stat -c%s "$f")" "$(sha256sum "$f" | cut -d' ' -f1)" "${row:-NONE}" >> "$D/files.tsv"
    else
      printf '%s\t%s\t0\t\tno file (holiday or not published)\n' "$d" "$code" >> "$D/files.tsv"
    fi
    sleep 1
  fi
  d=$(date -d "$d + 1 day" +%Y-%m-%d)
done
echo "done: $(grep -c '	200	' "$D/files.tsv") files read, $(wc -l < "$D/kre_rows.txt" 2>/dev/null || echo 0) KRE rows"
