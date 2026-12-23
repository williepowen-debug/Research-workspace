# GATES.tsv state-cell and terminal-row pass: PLAN (2026-12-23, msi20; DOCKET line 1727)

No TSV change until `--apply`. Rules carried: `PROME/GATES_README.md` state-cell contract (WQ-131) and terminal-row archive (WQ-166).

**Invariants the result read checks:** only the `state` cell of the rows named below changes · every lead token (the text before the first ` — `) unchanged · every pre-cut cell byte-identical in the history file (crc32) · each archived row byte-identical in the terminal file (crc32) · every kept row has 12 columns · no row is lost: kept + archived = before.

### GATE-CORAL-MSI-01: 214 → 220 characters
OLD (whole cell):
> LIVE — Reading #19 (Parcl data date 12/15): 1-of-5 over 6.00 (Tampa 6.71), re-fire reading FAILS, clock at zero, leg 🟠; the fall is national: not Florida firming, not an all-clear · hist→STATE_HISTORY_2026-12-22_s3

NEW:
> LIVE — Reading #20 (Parcl data 12/22): 1-of-5 over 6.00 (Tampa 6.64), re-fire FAILS, clock at zero, leg 🟠; 96.0% of 927 US metros fell on the month: not Florida firming, no all-clear · hist→STATE_HISTORY_2026-12-23_msi20

### After the pass
- state cells cut: 1 · terminal rows archived: 0 · rows kept: 20
- kept rows still over 220 characters: GATE-TERRY-QQQ-BOUNCEPUT-01 (4874), GATE-TERRY-KRE-FOLLOW-01 (3468)
