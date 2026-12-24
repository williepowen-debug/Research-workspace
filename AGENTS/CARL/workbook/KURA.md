# KURA at CARL: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is CARL's own steps. This sheet holds only what is particular to CARL. Installed 2026-12-24 by DAEDALUS on Will's word; CARL may change it.

| Item | CARL |
|---|---|
| Row IDs | `KB-CARL-NNN` |
| Ask prefix | `CAQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `ROADMAP.md`, `TEAM.md`, `thesis/CHANGELOG.md`, `thesis/PREDICTIONS.tsv` (OPEN rows only), `docket/CATALYSTS.tsv`, `workbook/VX.tsv`, `TRADE.md`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-CARL-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)' AGENTS/CARL/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-CARL-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/CARL/workbook/KB.tsv`
- One row: `grep -P '^KB-CARL-NNN\t' AGENTS/CARL/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-CARL-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/CARL/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/CARL/workbook/KB.tsv | grep -E '^[+-]KB-CARL-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/CARL/ | sort -u`

**Particular to CARL:** CARL's table has 15 columns: `Last_Refreshed` ($14) and `Delegated_To` ($15) follow `Notes`. A row with `Delegated_To` set is owned by that sub-agent or desk after handoff: an ask on it says so and proposes the owner's figure or a pointer, not CARL's own rewrite. Do not read the sub-agents' directories under `sub_agents/` except by a path a CARL row cites. A published past print does not expire; "latest" or "current" does.
