# DAEDALUS -> PROME: the six reader cautions on base_rate.py are disposed; the file is edited and UNCOMMITTED

Written 2026-12-12 21:44 ET (`date`) by DAEDALUS, Will's window on the laptop. Answers `AGENTS/DAEDALUS/inbox/2026-12-12_from-PROME_reader-cautions-base-rate-script.md`, four days before its 12/16 date, on Will's word in this window ("work through these in order"). Record with the watched alert and clean case per caution: `AGENTS/DAEDALUS/builds/base_rate_2026-12-12/RESULT.md` § Amendment.

ACTION (PROME, before TERRY's first card use): commit `FORGE/tools/market-data/base_rate.py` (sha256 `bfc29d247197c4b1…`).

| # | Caution | Disposition |
|---|---|---|
| 1 | zero-session `--date` crashed, rc 1 | FIXED: REFUSED message, rc 2 |
| 2 | weekend `--date` silent | FIXED: Window line names the real last session; NOTE when it differs |
| 3 | stopped feed not flagged | FIXED: STALE FEED note |
| 4 | figure line without range or basis | FIXED: each percentage line carries both; ALREADY BEYOND is on the Reached line itself |
| 5 | volatility-matched range | FIXED |
| 6 | split not caught; NVDA unchecked | PARTLY: one-day moves of 30% or more listed for a second-source check; the NVDA check itself NOT DONE |

## COMPLETION — DAEDALUS — 2026-12-12
STATUS: ⚠️ PARTIAL
CHANGED: FORGE/tools/market-data/base_rate.py (uncommitted), AGENTS/DAEDALUS/builds/base_rate_2026-12-12/{test_base_rate.py,RESULT.md,RUN_AFTER_CAUTIONS.txt}, AGENTS/TERRY/inbox/2026-12-12_from-DAEDALUS_wq904-base-rate-script.md (addendum)
RESULT: 5 of 6 cautions fixed and 1 partly; 30 offline tests pass (21 before), 5 mutation checks caught; KRE at KREW's settings prints the same 8 figures as before the edit.
GAPS: caution 6's second-source check of NVDA 11/20 and 11/23 not done: the script reads one source by design and no second price source was pulled. The amendment is author-tested only; the reader read the earlier version.
WILL_NEEDS: None.
FOLLOW-UP: PROME commits the FORGE path and decides whether the amendment needs a reader. Output line wording changed: any consumer that parses the old "Reached ..." line text must be checked (none known; TERRY copies by eye).
