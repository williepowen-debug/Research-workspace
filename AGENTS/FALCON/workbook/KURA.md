# KURA at FALCON: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is FALCON's own steps. This sheet holds only what is particular to FALCON. Installed 2026-12-23 by DAEDALUS on Will's word; FALCON may change it.

| Item | FALCON |
|---|---|
| Row IDs | `KB-FALCON-NNN` |
| Ask prefix | `FQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `thesis/CHANGELOG.md`, `thesis/PREDICTIONS.tsv`, `workbook/EXIT_PROTOCOL.md`, `domain/energy-strikes/STRIKES.tsv`, `domain/vessel-incidents/VESSELS.tsv`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-/ && ($9=="ACTIVE"||$9=="CONFIRMED")' AGENTS/FALCON/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-/ && ($9=="ACTIVE"||$9=="CONFIRMED"){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/FALCON/workbook/KB.tsv`
- One row: `grep -P '^KB-FALCON-NNN\t' AGENTS/FALCON/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-/ && ($9=="ACTIVE"||$9=="CONFIRMED")) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/FALCON/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/FALCON/workbook/KB.tsv | grep -E '^[+-]KB-FALCON-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/FALCON/ | sort -u`

**Particular to FALCON:** BRENT owns oil prices, storage and tankers: a FALCON row that carries its own copy of one is an ask to cite BRENT. Rows tagged `combo:<theme>` are append-only watch records: check their review date, do not merge them. An event that happened does not expire; a description of the current situation does.
