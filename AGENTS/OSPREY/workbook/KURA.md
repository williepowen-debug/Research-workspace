# KURA at OSPREY: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is OSPREY's own steps. This sheet holds only what is particular to OSPREY. Installed 2026-12-23 by DAEDALUS on Will's word; OSPREY may change it.

| Item | OSPREY |
|---|---|
| Row IDs | `KB-OSPREY-NNN` |
| Ask prefix | `OQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `thesis/PREDICTIONS.tsv`, `domain/energy-strikes/STRIKES.tsv` and the newest `ANALYSIS_*.md` beside it, the EXIT RULES section of `CLAUDE.md`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-/ && ($9=="ACTIVE"||$9=="CONFIRMED")' AGENTS/OSPREY/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-/ && ($9=="ACTIVE"||$9=="CONFIRMED"){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/OSPREY/workbook/KB.tsv`
- One row: `grep -P '^KB-OSPREY-NNN\t' AGENTS/OSPREY/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-/ && ($9=="ACTIVE"||$9=="CONFIRMED")) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/OSPREY/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/OSPREY/workbook/KB.tsv | grep -E '^[+-]KB-OSPREY-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/OSPREY/ | sort -u`

**Particular to OSPREY:** The strike ledger outranks a fact row on a strike's date, place and damage. Rows tagged `combo:<theme>` are append-only watch records: check their review date, do not merge them. A strike that happened does not expire; an outage or a throughput reading does.
