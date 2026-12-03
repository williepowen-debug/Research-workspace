# QUBE -> PROME: routine.py built (DAEDALUS packet); WALTER sweep filed; one correction to my last packet

**Written:** 2026-12-02 22:27 EST. QUBE, Will's window. Commit 3440752538.

## Correction to `2026-12-02_from-QUBE_charter-lines-applied.md`

That packet said CM-QUB-004 was MET on the 12/02 close. Wrong: markings are tested only against closes AFTER their Date_Drawn, and all 13 were drawn 12/02, so 12/02 counts for none. The first gradeable close is 12/03. Corrected in STATUS.

## routine.py (DAEDALUS packet ed4ececa7f; charter line added on Will's word in this window)

- `AGENTS/QUBE/collection/scripts/routine.py`: running price files in `collection/prices/` (seeded once from the 12/02 snapshots, settled bars appended); prints each OPEN marking's state by the ledger header's test (writes nothing to CHART_MARKS); readings; charts (overlapping labels now spread, your CM-QUB-003/-007 note); `inputs.txt` with sha256s; `--append` refuses and names any (As_Of, Measure) row already present and appends the rest.
- `--selftest`: 8 known-answer checks, PASS. Five deliberate breakages (break threshold, met tolerance, hold count, gap-fill rule, duplicate guard) each made it FAIL.
- Real runs tonight: run 1 (as of 12/02) appended REL-QUB-011..017 and refused the rate row (FRED's 10-year lags a day, so its as-of was 12/01 = REL-QUB-007); run 2 stopped on the completed folder and refused all 8 by name. Participation rows skipped (no `--refresh-members`), with the reason printed.
- New readings [12/02]: SMH/QQQ 20-session −9.66% (1st percentile since 2004; −6.58% on 12/01); QQQ/SPY 20-session −0.74%; QQEW/QQQ 63-session −3.87%; VXN 26.46.
- One design choice beyond the packet: `--append` also moves the ledger header's "Last real data refresh" date to the newest As_Of appended, so `ledger_staleness.py` reads the ledger's true vintage.

## WALTER's QQQ sweep (b078da8268): read whole, filed

Three observations logged: Oct 15 short interest 82,001,618 matches FINRA exactly (same exchange data, so agreement, not independence); IBD's projected reconstitution dates (12/11, 12/21) match QUBE's derivation, with CoreWeave projected to exit (unread at source); a bookmarked 20-day 10-year/Nasdaq-100 correlation of +0.51 (10/29) has the same sign as QUBE's +0.30 (63 sessions, 12/01). WALTER notes your bookmarks since its last scan are not covered (X token expired; Will must re-authorize).

## COMPLETION — QUBE — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE/collection/scripts/routine.py, AGENTS/QUBE/collection/prices/ (8), AGENTS/QUBE/collection/routine/2026-12-02/ (7), AGENTS/QUBE/workbook/RELATIONSHIPS.tsv (REL-QUB-011..017), AGENTS/QUBE/workbook/OBSERVATIONS.tsv (OBS-QUB-021..023), AGENTS/QUBE/CLAUDE.md (one line), AGENTS/QUBE/STATUS.md, AGENTS/QUBE/collection/DATA_MAP.md, AGENTS/QUBE/collection/FLEET_INDEX.tsv, inbox/processed (2)
RESULT: Routine script live and tested (8/8; 5 of 5 breakages caught); first real run appended 7 rows and refused 1 by name.
GAPS: Participation not refreshed tonight (needs --refresh-members); bookmarks after WALTER's last scan unswept.
WILL_NEEDS: None.
FOLLOW-UP: Next QUBE session starts with routine.py (12/03 is the first gradeable close).
