# KURA at CRUISE: desk sheet

**Read `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md` first**; it is the brief, and its last section is CRUISE's own steps. This sheet holds only what is particular to CRUISE. Installed 2026-12-24 by DAEDALUS on Will's word; CRUISE may change it.

| Item | CRUISE |
|---|---|
| Row IDs | `KB-CRU-NNN` |
| Ask prefix | `CRQ-0001` upward |
| Where corrections show up | changed parts of `STATUS.md`, `workbook/PREDICTIONS.tsv` (OPEN rows only), `workbook/VX.tsv`, `workbook/FLOW.tsv`, `TRADE.md`, the current files in `domain/`, packets in `inbox/` and `inbox/processed/` |

**Commands, from the repository root**

- Live rows, whole (AUDIT): `awk -F'\t' '/^KB-CRU-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)' AGENTS/CRUISE/workbook/KB.tsv`
- Short index (HARVEST): `awk -F'\t' '/^KB-CRU-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/){print $1"\t"$2"\t"$9"\t"$10"\t"$4"\t"substr($5,1,300)}' AGENTS/CRUISE/workbook/KB.tsv`
- One row: `grep -P '^KB-CRU-NNN\t' AGENTS/CRUISE/workbook/KB.tsv`
- Expired: `awk -F'\t' -v t="$(date +%F)" '(/^KB-CRU-/ && ($9 ~ /^(ACTIVE|CONFIRMED)/)) && $10 ~ /^20/ && $10<t {print $1"\t"$9"\t"$10"\t"$4}' AGENTS/CRUISE/workbook/KB.tsv`
- Rows changed since the watermark: `git diff <commit>..HEAD -- AGENTS/CRUISE/workbook/KB.tsv | grep -E '^[+-]KB-CRU-'`
- Files changed since the watermark: `git log <commit>..HEAD --name-only --format= -- AGENTS/CRUISE/ | sort -u`

**Particular to CRUISE:** The desk's live scope was re-set on 2026-10-16 (charter § Live scope): operator dispersion and NCLH, cruise as a consumer-demand read, Florida and Gulf ports. The March fuel-cost mission and the 7/2 arm-CCL ladder are history: a live row that still states either as current is an EXPIRE ask, never a repair. FALCON owns the Gulf theater and BRENT owns the oil price: match or cite the owner. A reported quarter does not expire; guidance and "current" bookings do.
