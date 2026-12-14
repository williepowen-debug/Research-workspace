# REGINALD retirement moves — 2026-12-13 20:53 ET

**Authority:** root Data Hygiene retirement rule, owed from the 12/13 00:01 ET closeout receipt (skipped for time then). Run in PROME's Monday-readiness sweep (prome-d2f). No new ruling.

**Test:** last commit before 2026-10-14 (over 60 days), not boot-read, no filename reference from any file outside archive and processed folders. Checked by `git grep -F` on the file name and on its stem, fleet-wide, 12/13 evening.

| Moved to `archive/retired_2026-12-13/` (same sub-path) | Last commit | References found outside archives | Note |
|---|---|---|---|
| domain/sources/APOLLO_INTERCONNECTION.md | 2026-03-05 | one DAEDALUS run inventory (2026-10-30 R4_BANK_TREE.md) | inventory, not a live doc |
| domain/sources/HIDDEN_CRE_CONSOLIDATED_ANALYSIS.xlsx | 2026-02-23 | none | v1 MI3 recipe era; recipe contradicted 8/07 (LESSONS) |
| domain/sources/HIDDEN_CRE_TREND_ANALYSIS.xlsx | 2026-02-23 | none | same |
| domain/sources/WAL_PRIOR_RESEARCH_EXTRACTS.md | 2026-02-23 | one DAEDALUS run inventory (same file) | inventory, not a live doc |
| reports/2026-10-11_WQ419_owner-closeout.md | 2026-10-11 | none | closeout note, closed |
| reports/2026-10-12_KRE_study_notification.json | 2026-10-12 | none | transport receipt |
| reports/2026-10-12_PROME_checkpoint_notification.json | 2026-10-12 | none | transport receipt |

**Not moved:** 196 other files over 60 days old outside archive, inbox, scripts, registry and workbook. Eight had no filename reference but stay: `domain/FL_MIGRATION_REFERENCE.md` and the two `sources/Trepp_*` files are named by my charter (FILES section); `reports/2026-09-26_CRE_top3_dossiers/dossier_AMTB.md` and the four files in `domain/sources/2026-10-12_morning-bank-tape/` and `domain/sources/2026-10-13_bounded-securities-screen/` sit in folders that live docs cite as a unit. The other 188 each have at least one filename reference; whether each reference is from a live analytical or protocol doc was NOT judged tonight, so this is a **partial sweep**.

**Known effect:** any historical citation of these paths now points at a moved file; find the new home here.
