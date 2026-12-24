# KURA at OZK: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is OZK's own steps. This sheet holds only what is particular to OZK. Installed 2026-12-24 by DAEDALUS on Will's word; OZK may change it.

| Item | OZK |
|---|---|
| Row IDs | `KB-OZK-NNN` |
| Ask prefix | `OZQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `THESIS.md`, `CHANGELOG.md`, `CALENDAR.md`, `TRADE.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), the current files in `research/threads/`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-OZK-/ && ($9 ~ /^(ACTIVE|LIVE|CONFIRMED)/)' AGENTS/OZK/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-OZK-/ && ($9 ~ /^(ACTIVE|LIVE|CONFIRMED)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/OZK/workbook/KB.tsv`
- One row: `grep -P '^KB-OZK-NNN\t' AGENTS/OZK/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-OZK-/ && ($9 ~ /^(ACTIVE|LIVE|CONFIRMED)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/OZK/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/OZK/workbook/KB.tsv | grep -E '^[+-]KB-OZK-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/OZK/ | sort -u`

**Particular to OZK:** OZK has no `SCHEMA.tsv`: the 13 columns are the fleet's, and item 6's check of `Status` words does not apply here (`LIVE` and `ACTIVE_PARTIAL` are in use and count as live). A bank figure for a named past quarter or filing does not expire; "latest" or "current" does. `workbook/KB_INDEX.md` mirrors row and group counts: an ask that changes a count says so. REGINALD owns the regional-bank thesis: where an OZK row disagrees with it, the ask is to match or cite the owner.
