# KURA at CYPHER: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is CYPHER's own steps. This sheet holds only what is particular to CYPHER. Installed 2026-12-24 by DAEDALUS on Will's word; CYPHER may change it.

| Item | CYPHER |
|---|---|
| Row IDs | `KB-CYP-NNN` |
| Ask prefix | `CYQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `workbook/INCIDENTS.tsv`, `workbook/ESCALATION_WATCH.tsv`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `docket/CATALYSTS.tsv`, `workbook/VX.tsv`, `TRADE.md`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-CYP-/ && ($9 ~ /^(ACTIVE)/)' AGENTS/CYPHER/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-CYP-/ && ($9 ~ /^(ACTIVE)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/CYPHER/workbook/KB.tsv`
- One row: `grep -P '^KB-CYP-NNN\t' AGENTS/CYPHER/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-CYP-/ && ($9 ~ /^(ACTIVE)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/CYPHER/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/CYPHER/workbook/KB.tsv | grep -E '^[+-]KB-CYP-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/CYPHER/ | sort -u`

**Particular to CYPHER:** CYPHER has no `SCHEMA.tsv` of its own: the schema is `AGENTS/FERT/workbook/SCHEMA.tsv`, enums `AGENTS/VOCABULARIES.tsv`. `workbook/INCIDENTS.tsv` is the incident ledger and outranks a fact row on an incident's dates, class and confirmation state. "No compromise confirmed" is weak evidence, not an all-clear: never propose wording that turns it into one. CYPHER owns the event; the bank, insurance, energy and grid consequences belong to the desks its charter names.
