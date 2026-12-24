# KURA at VIOLET: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is VIOLET's own steps. This sheet holds only what is particular to VIOLET. Installed 2026-12-24 by DAEDALUS on Will's word; VIOLET may change it.

| Item | VIOLET |
|---|---|
| Row IDs | `KB-VIO-NNN` |
| Ask prefix | `VIQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `MEMORY.md`, `CALENDAR.md`, `thesis/VIX_THESIS.md`, `thesis/CHANGELOG.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/CATALYSTS.tsv`, `TRADE.md`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-VIO-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)' AGENTS/VIOLET/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-VIO-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/VIOLET/workbook/KB.tsv`
- One row: `grep -P '^KB-VIO-NNN\t' AGENTS/VIOLET/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-VIO-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/VIOLET/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/VIOLET/workbook/KB.tsv | grep -E '^[+-]KB-VIO-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/VIOLET/ | sort -u`

**Particular to VIOLET:** Volatility levels are pulled live by `scripts/boot.py` and logged in the history tables (`VX_DAILY.tsv`, `MOVE.tsv`, and the others): never ask for a KB row to carry a current level. A dated close or a graded result does not expire; a regime call or a "current" reading does. `scripts/validate_workbook.py` enforces the enums at boot: use only words it accepts.
