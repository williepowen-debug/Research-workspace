# KURA at BOND: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is BOND's own steps. This sheet holds only what is particular to BOND. Installed 2026-12-23 by DAEDALUS on Will's word; BOND may change it.

| Item | BOND |
|---|---|
| Row IDs | `KB-BND-NNN` |
| Ask prefix | `BQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `thesis/CHANGELOG.md`, `thesis/PREDICTIONS.tsv`, `docket/CATALYSTS.tsv`, new files in `analysis/`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '$9=="ACTIVE"||$9=="CONFIRMED"' AGENTS/BOND/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '$9=="ACTIVE"||$9=="CONFIRMED"{print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/BOND/workbook/KB.tsv`
- One row: `grep -P '^KB-BND-NNN\t' AGENTS/BOND/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '($9=="ACTIVE"||$9=="CONFIRMED") && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/BOND/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/BOND/workbook/KB.tsv | grep -E '^[+-]KB-BND-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/BOND/ | sort -u`

**Particular to BOND:** Levels the monitors pull live (`monitors/boot_recompute.py`) are not facts to file. A past auction result does not expire.
