# KURA at BROCK: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is BROCK's own steps. This sheet holds only what is particular to BROCK. Installed 2026-12-23 by DAEDALUS on Will's word; BROCK may change it.

| Item | BROCK |
|---|---|
| Row IDs | `KB-BRK-NNN` |
| Ask prefix | `RQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `workbook/PREDICTIONS.tsv`, `docket/CATALYSTS.tsv`, `workbook/PC_REDEMPTION_REGISTER.tsv`, `trade/TRIGGER_LADDER.md`, the current files in `catchups/`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-/ && ($9 ~ /^(ACTIVE|CONFIRMED|OPEN|UNVERIFIED|PROVISIONAL|WATCH)/)' AGENTS/BROCK/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-/ && ($9 ~ /^(ACTIVE|CONFIRMED|OPEN|UNVERIFIED|PROVISIONAL|WATCH)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/BROCK/workbook/KB.tsv`
- One row: `grep -P '^KB-BRK-NNN\t' AGENTS/BROCK/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-/ && ($9 ~ /^(ACTIVE|CONFIRMED|OPEN|UNVERIFIED|PROVISIONAL|WATCH)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/BROCK/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/BROCK/workbook/KB.tsv | grep -E '^[+-]KB-BRK-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/BROCK/ | sort -u`

**Particular to BROCK:** Live here includes `OPEN`, `UNVERIFIED`, `PROVISIONAL` and `WATCH`, words the schema does not list. A company figure for a named past quarter does not expire; "latest" or "current" does. Do not derive non-accrual, NAV or dividend figures from a summary when the row names a filing. `KB_ARCHIVE_MAR26.tsv` is frozen. **An AUDIT here is two runs, by ID** (first and second half of the live rows): the desk sets `Last AUDIT:` after both.
