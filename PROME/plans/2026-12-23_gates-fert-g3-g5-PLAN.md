# GATES.tsv state-cell and terminal-row pass: PLAN (2026-12-23, fert; DOCKET line 1269)

No TSV change until `--apply`. Rules carried: `PROME/GATES_README.md` state-cell contract (WQ-131) and terminal-row archive (WQ-166).

**Invariants the result read checks:** only the `state` cell of the rows named below changes · every lead token (the text before the first ` — `) unchanged · every pre-cut cell byte-identical in the history file (crc32) · each archived row byte-identical in the terminal file (crc32) · every kept row has 12 columns · no row is lost: kept + archived = before.

### GATE-FERT-G5: 216 → 214 characters
OLD (whole cell):
> LIVE — FIRED 2026-11-25; ABOVE the line at the 12/16 read: MAP $1,005, $5 over; DAP $943 (FERT, KB-FERT-191); fire-once rule (WQ-834 A): nothing re-grades; next state read DTN 12/23 · hist→STATE_HISTORY_2026-12-22_s3

NEW:
> LIVE — FIRED 2026-11-25; last state ABOVE at the 12/16 read (MAP $1,005, DAP $943); no DTN article found 12/23, so no new read [FERT]; fire-once rule (WQ-834 A); next read 12/31 · hist→STATE_HISTORY_2026-12-23_fert

### GATE-FERT-G3: 218 → 220 characters
OLD (whole cell):
> LIVE — NOT FIRED both legs, 10th re-read [12/16, FERT, KB-FERT-193; absence rests on free sources]; leg 2 wording still HELD, NOT in force (WQ-834 A); FERT withdrew its revision 12/16 · hist→STATE_HISTORY_2026-12-22_s3

NEW:
> LIVE — NOT FIRED both legs, 11th re-read [12/23, FERT, KB-FERT-198; absence rests on free sources]; China began a fifth export round; leg 2 wording still HELD, NOT in force (WQ-834 A) · hist→STATE_HISTORY_2026-12-23_fert

### After the pass
- state cells cut: 2 · terminal rows archived: 0 · rows kept: 20
- kept rows still over 220 characters: GATE-TERRY-QQQ-BOUNCEPUT-01 (4874), GATE-TERRY-KRE-FOLLOW-01 (3468)
