# KURA at AEOLUS: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is AEOLUS's own steps. This sheet holds only what is particular to AEOLUS. Installed 2026-12-24 by DAEDALUS on Will's word; AEOLUS may change it.

| Item | AEOLUS |
|---|---|
| Row IDs | `KB-AEO-NNN` |
| Ask prefix | `AEQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `THESIS.md`, `CALENDAR.md`, `TRADE.md`, `NEXUS_BRIEF.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/VX.tsv`, `workbook/FLOW.tsv`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-AEO-/ && ($9 ~ /^(ACTIVE|CONFIRMED|WATCH)/)' AGENTS/AEOLUS/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-AEO-/ && ($9 ~ /^(ACTIVE|CONFIRMED|WATCH)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/AEOLUS/workbook/KB.tsv`
- One row: `grep -P '^KB-AEO-NNN\t' AGENTS/AEOLUS/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-AEO-/ && ($9 ~ /^(ACTIVE|CONFIRMED|WATCH)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/AEOLUS/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/AEOLUS/workbook/KB.tsv | grep -E '^[+-]KB-AEO-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/AEOLUS/ | sort -u`

**Particular to AEOLUS:** Live here includes `WATCH`. An observed event, a published past reading or a closed season total does not expire; a forecast, an outlook or a "current" condition does. AEOLUS and CORAL share Florida climate and coastal figures and reconcile them to one figure (root canon): where the two disagree, the ask names both rows and asks for the reconciliation, it does not pick a winner.
