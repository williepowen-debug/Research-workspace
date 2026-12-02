# Manual Verita export (Will's own browser, WQ-801 route A)

**Received:** 2026-12-01 20:33 EST (copied by OTTO from Will's Downloads folder; PROME prome-f5 relayed that Will exported it at 20:31 ET).
**File:** `CourtDocs1.xlsx`, 135,324 B, sha256 `63d908687c47bbf95f72f34e00860a3ee30b63fef75f83946b7522054cb0a59e`. One sheet; columns Date Filed, Court Docket #, Document Name, Related Documents, File Size; Dkt 0001 (2025-09-10) to Dkt 1515 (2026-12-01). Read with `python -I` + openpyxl, read-only. It is the docket LIST only, no PDFs.

## What the list settles (OTTO, ML-OTTO-413)
- **Vehicle Sales Deadline 11/30 (Dkt 1467):** no motion to extend it again appears after Dkt 1467 (10/16). The entries after OTTO's last read (Dkt 1514, 11/25) are a single one, Dkt 1515 (12/01, transcript of the 11/17 Vervent hearing, under the usual 90-day restriction). So the deadline passed with **no extension sought on the docket through 12/01**. Whether all vehicles sold, or what happens to the unsold tail (including no-title vehicles, Dkt 1484), is **not** on the list.
- **Holman November application:** not yet filed (due by 12/10 under Dkt 1494 ¶12/13 practice: 1462 on 10/09, 1492/1494 on 11/06).

## PDFs asked of Will
- **Dkt 1484** (2026-10-29, Notice of No-Title Vehicles): how the trustee treats the vehicles that cannot be sold with title, which is the post-deadline tail.
- **Holman's Twelfth Interim Compensation Application** (November 2026), once it appears, about 12/07 to 12/10: vehicles sold and net proceeds for November.
- Optional, lower priority: Dkt 1504 (11/19, joint objection to Chu's Old Republic D&O motion; for the 12/16 hearing).

## Received s054 (Will's own browser, 12/01 23:09 ET)
- `Dkt1484_notice-of-no-title-vehicles.pdf`, 1,243,384 B, sha256 `ddb17bc187b7c897f9f6aa3b41bd0b453cf3eaa19e771f1fda233517c092ca30`: 3-page notice plus 14-page Exhibit A, **531 no-title VINs** (ML-OTTO-423).
- A second docket-list export (23:01 ET) was identical to `CourtDocs1.xlsx` (1,512 entries, newest Dkt 1515): not kept.
- Still owed: Holman's twelfth application (~12/07–12/10); Superior Risk amended complaint (NYSCEF 650228/2026, before 12/31).
- `NYSCEF_650228-2026_document-list_2026-12-01.pdf` (Will, 23:21 ET): the case's document LIST, 83 entries, not the complaint. Amended complaint = "COMPLAINT (AMENDED) *Corrected*" (filed 8/21, corrected copy received 9/14, Adams), also attached as Ex. 1 to Wilmington Trust's 10/02 motion to dismiss the amended complaint. Caption amended 10/05; plaintiffs' combined opposition to both motions to dismiss filed 11/16.
- `NYSCEF_650228-2026_Doc44_amended-complaint.pdf` (Will, 23:23 ET), 500,788 B, sha256 `e7dd01463c0ef9bbdc1dbe1291cc40d57289168754c03755f4398b7e16454288`: the amended complaint, 64 pp (ML-OTTO-424; OTTO-33 note). Next ask: the original complaint, Doc 2 (1/12/2026), to settle whether Superior Risk was new on 8/21.
- `NYSCEF_650228-2026_Doc2_original-complaint.pdf` (Will, 23:25 ET), 378,068 B, sha256 `6386651f710783f76c6d7c5883572bcb5ec094c534b0b7a0ae967b9acc3426ae`: the January complaint. Superior Risk is already a plaintiff there (ML-OTTO-425). Next ask: the plaintiff list of 1:26-cv-01622-JSR (S.D.N.Y.) for Frost and St. Bernard.
