# KURA at CREED: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is CREED's own steps. This sheet holds only what is particular to CREED. Installed 2026-12-24 by DAEDALUS on Will's word; CREED may change it.

| Item | CREED |
|---|---|
| Row IDs | `KB-CREED-NNN` |
| Ask prefix | `CEQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `SCRATCH.md`, `CALENDAR.md`, `thesis/CHANGELOG.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/PREDICTIONS_SCOREBOARD.md`, `workbook/VX.tsv`, the file marked CURRENT in `catchups/`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-CREED-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)' AGENTS/CREED/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-CREED-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/CREED/workbook/KB.tsv`
- One row: `grep -P '^KB-CREED-NNN\t' AGENTS/CREED/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-CREED-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/CREED/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/CREED/workbook/KB.tsv | grep -E '^[+-]KB-CREED-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/CREED/ | sort -u`

**Particular to CREED:** CREED's table has 14 columns: `Last_Refreshed` is $13 and `Notes` is $14. Every `Conf` is an Admiralty score, never a percentage. An MBA figure is attributed by a perimeter the row must name (charter rule 5): an ask that touches one keeps or adds the perimeter. A reported quarter or a dated servicer print does not expire; "latest" does. REGINALD's older CRE table is not this one: do not read it.
