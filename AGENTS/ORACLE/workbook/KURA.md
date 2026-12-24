# KURA at ORACLE: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is ORACLE's own steps. This sheet holds only what is particular to ORACLE. Installed 2026-12-24 by DAEDALUS on Will's word; ORACLE may change it.

| Item | ORACLE |
|---|---|
| Row IDs | `KB-ORC-NNN` |
| Ask prefix | `ORQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `SCRATCH.md`, `TRADE.md`, `NEXUS_BRIEF.md`, `workbook/VX.tsv`, the current files in `analysis/` and `domain/`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-ORC-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)' AGENTS/ORACLE/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-ORC-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/ORACLE/workbook/KB.tsv`
- One row: `grep -P '^KB-ORC-NNN\t' AGENTS/ORACLE/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-ORC-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/ORACLE/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/ORACLE/workbook/KB.tsv | grep -E '^[+-]KB-ORC-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/ORACLE/ | sort -u`

**Particular to ORACLE:** Market odds are pulled live and logged in `workbook/ODDS_LOG.tsv` and `KALSHI_ODDS_LOG.tsv`: never ask for a KB row to carry a current price. A resolved market, a dated odds reading or a scored result does not expire; "currently trades at" does. ORACLE has no `PREDICTIONS.tsv`.
