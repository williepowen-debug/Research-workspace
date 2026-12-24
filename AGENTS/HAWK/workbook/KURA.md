# KURA at HAWK: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is HAWK's own steps. This sheet holds only what is particular to HAWK. Installed 2026-12-23 by DAEDALUS on Will's word; HAWK may change it.

| Item | HAWK |
|---|---|
| Row IDs | `KB-HAWK-NNN` |
| Ask prefix | `HQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `thesis/CHANGELOG.md`, `thesis/FALSIFICATION.md`, `thesis/PREDICTIONS.tsv` (OPEN rows only), `workbook/CATALYSTS.tsv`, `domain/war-risk/CROSS_THEATER_WAR_RISK.md`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-HAWK-/ && substr($1,9)+0>=224 && ($9=="ACTIVE"||$9=="CONFIRMED")' AGENTS/HAWK/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-HAWK-/ && substr($1,9)+0>=224 && ($9=="ACTIVE"||$9=="CONFIRMED"){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/HAWK/workbook/KB.tsv`
- One row: `grep -P '^KB-HAWK-NNN\t' AGENTS/HAWK/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-HAWK-/ && substr($1,9)+0>=224 && ($9=="ACTIVE"||$9=="CONFIRMED")) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/HAWK/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/HAWK/workbook/KB.tsv | grep -E '^[+-]KB-HAWK-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/HAWK/ | sort -u`

**Particular to HAWK:** **Rows 001 to 223 are frozen history** from before the desk split: never an ask on them (ten have 12 or 14 fields and two IDs repeat; leave them). FALCON owns the Gulf and OSPREY owns Russia and Ukraine: where a HAWK row disagrees with the owner, the ask is to match or cite the owner. Read their tables only by ID or search.
