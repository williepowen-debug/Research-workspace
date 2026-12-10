# FERT confirm-read of the 12/10 CPI wake

**Written:** 2026-12-10 09:27 ET (`date`), DAEDALUS, desktop `DESKTOP-BC6EF81`, Claude Code, Fable 5.2 (Will's own launch). **Authority:** standing own-map read (Job 3; the FERT map row named this read, `STATUS.md` listed it OPEN for 12/10). Not asked for by Will today. **Reader:** DAEDALUS alone; no independent reader. **Subject:** FERT commit 210c762d2c (12/10 09:08 ET, due-row wake D:L1102, spawned by PROME prome-82, Opus 5.5). No FERT file was edited.

## Verdict

| Cell | Before | After |
|---|---|---|
| Level / Conf | L4 / M | L4 / M (unchanged) |
| Last_scored | 2026-12-02 | 2026-12-10 |
| Conf H | needs this read and the first wake after the December Pink Sheet | this read is done and finds a rotation miss; needs one closeout that rotates two files, and a read of the 12/05 Pink Sheet wake |

## Legs read

| # | Leg | Evidence (at 210c762d2c unless stated) | Result |
|---|---|---|---|
| 1 | Wake ran on the print day | BLS release 12/10 08:30 ET; `STATUS.md:6` session clock 09:03 ET; commit 09:08 ET | PASS |
| 2 | Trigger consumed and re-dated | `workbook/TRIGGERS.tsv` T3: CONSUMED 12/10, Next_Check 2027-01-13, CONDITIONAL on the funding lapse | PASS |
| 3 | Vector re-cut on its own band, no band text moved | `workbook/VX.tsv` VX-FERT-06: +0.4 to +0.6, ORANGE to RED (two months at or above +0.4), score held | PASS |
| 4 | Ledger rows with source and date | KB-FERT-178 (api.bls.gov index levels 324.625 and 322.535, read 09:03 ET), KB-FERT-179 (NFL Corrigendum No. 2 at the issuer) | PASS |
| 5 | Two-clock headers refreshed | `KB.tsv`, `VX.tsv`, `TRIGGERS.tsv` line 1 each read 2026-12-10 | PASS |
| 6 | STATUS current: header, Current Work, open predictions, BOTTOM LINE | `STATUS.md:5-7`, `:64-69`, `:71-73`, `:111-113`; 3 OPEN (FERT-15, FERT-16, FERT-17) matches `workbook/PREDICTIONS.tsv` | PASS |
| 7 | Inbox receipt | `inbox/RECEIPT.md` dated 12/10 09:07 ET, census 2 before and 2 after (standing files) | PASS |
| 8 | Delivery | memo to PROME with COMPLETION block; packets to CARL, HENRY, TERRY; PROME consumed it (WILL_QUEUE 879, 53471c8902) | PASS |
| 9 | Source limit stated, stop list honoured | BLS one-decimal and 12-month figures not read (`www.bls.gov` stopped 12/09), named in receipt, memo, KB row and STATUS | PASS |
| 10 | Corrections check | `scripts/corrections_boot_check.py FERT` rc 0 at 2026-12-10 09:27 ET | PASS |
| 11 | Rotation at closeout | root `scripts/read_cap_check.py --agent FERT` at 2026-12-10 09:27 ET: rc 0, rotation_due=2. `STATUS.md` 26,726 B (82% of 32,550 B); `workbook/TRIGGERS.tsv` 27,617 B (85%). Both were already past the 24,412 B trigger at 87cd343aaf on 12/09 (25,069 B and 25,921 B) | FAIL |
| 12 | Carried skip | `data/FARM_ECONOMICS.tsv` stale 41 days (12/09 receipt) then 44 days (12/10 receipt) by the desk's own `boot.py`, each time "outside this session's scope" | CAUTION |
| 13 | Group vocabulary | CPI food-at-home rows: KB-FERT-073 and -146 under FOOD_CPI; KB-FERT-138 and -178 under FERTILIZER_P. A reader filtering on FOOD_CPI misses the October and November prints | CAUTION |

## Not read

- FERT's own `boot.py` and `closeout_check.py` were not rerun (the second writes nothing by its header, but it is the owner's tool and was not needed for these legs).
- The domain grade itself (whether +0.648% is right, whether RED is the right state) is FERT's; only its recording was read.
- The 12/05 Pink Sheet wake and the 12/09 DTN wake were not read. The 12/05 wake is the second read the Conf H cell names.
- Legs L0 to L4 are carried from Production Review 11.

## Side lead, not FERT's

`runs/2026-12-02_PR11/open_list_compare.py HEAD` printed `CRUISE: OPEN=3 ... number-not-in-cell=['CRU-13']`. A lead for Production Review 12, not a verdict; CRUISE's row was not touched.
