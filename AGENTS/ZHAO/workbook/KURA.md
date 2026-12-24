# KURA at ZHAO: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is ZHAO's own steps. This sheet holds only what is particular to ZHAO. Installed 2026-12-24 by DAEDALUS on Will's word; ZHAO may change it.

| Item | ZHAO |
|---|---|
| Row IDs | `KB-ZHAO-NNN` |
| Ask prefix | `ZHQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `docket/CATALYSTS.tsv`, `workbook/VX.tsv`, `workbook/FLOW.tsv`, `TRADE.md`, `NEXUS_BRIEF.md`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-ZHAO-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)' AGENTS/ZHAO/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-ZHAO-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/ZHAO/workbook/KB.tsv`
- One row: `grep -P '^KB-ZHAO-NNN\t' AGENTS/ZHAO/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-ZHAO-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/ZHAO/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/ZHAO/workbook/KB.tsv | grep -E '^[+-]KB-ZHAO-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/ZHAO/ | sort -u`

**Particular to ZHAO:** A published official figure for a named month (TIC, SAFE, PBoC, GACC) does not expire; when it was later revised, the ask adds the revision and its vintage. "Latest" or "current" does expire. Before an ask touches a row an OPEN prediction reads, check `PREDICTIONS.tsv` for a ruling on that prediction and cite it. SAM owns Japan and BOND owns Treasury auctions: where a ZHAO row disagrees, the ask is to match or cite the owner.
