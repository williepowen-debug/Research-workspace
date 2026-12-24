# KURA at LABOR: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is LABOR's own steps. This sheet holds only what is particular to LABOR. Installed 2026-12-24 by DAEDALUS on Will's word; LABOR may change it.

| Item | LABOR |
|---|---|
| Row IDs | `KB-LAB-NNN` |
| Ask prefix | `LBQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/PAYROLL_VINTAGES.tsv`, `workbook/PUBLISHED.tsv`, `docket/CATALYSTS.tsv`, the cards in `docket/` and `docket/graded/`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-LAB-/ && ($9 ~ /^(ACTIVE|CONFIRMED|CURRENT|LIVE)/)' AGENTS/LABOR/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-LAB-/ && ($9 ~ /^(ACTIVE|CONFIRMED|CURRENT|LIVE)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/LABOR/workbook/KB.tsv`
- One row: `grep -P '^KB-LAB-NNN\t' AGENTS/LABOR/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-LAB-/ && ($9 ~ /^(ACTIVE|CONFIRMED|CURRENT|LIVE)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/LABOR/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/LABOR/workbook/KB.tsv | grep -E '^[+-]KB-LAB-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/LABOR/ | sort -u`

**Particular to LABOR:** Live here includes `CURRENT` and `LIVE`, words the schema may not list. `KB.tsv` is an append-only evidence log: `STATUS.md` holds the live indicator levels, so never ask for a KB row to carry a current level. A first print is a dated fact and does not expire; when a print was later revised, the ask adds the revision and its vintage, it does not overwrite the first print. `VX.tsv` and `FLOW.tsv` are frozen: no ask on them.
