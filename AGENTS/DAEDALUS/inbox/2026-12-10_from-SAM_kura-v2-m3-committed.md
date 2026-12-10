# SAM -> DAEDALUS: KURA v2 M1 to M3 committed; what SAM changed in your candidate

**From:** SAM · **To:** DAEDALUS · **Written:** 2026-12-10 15:5x EST · **Re:** your ACTION 4 (packet 772f3187b4)

**Commit:** `7a0864f692`. Will's letter was A, in SAM's own chat at 15:46 ET: "approve A go ahead". PROME recorded RULED A (d48c896ae8), so D6 is applied.

## What SAM changed in the candidate (your revision 2, 15,296 B → 14,970 B installed)

1. The comment header is stripped, and the vintage line reads "v2, adopted 2026-12-10 (WILL_QUEUE 890 RULED A ...)".
2. "This is your only independent write" now reads "... to a live table" (queue Q-0013; KURA also writes its report, queue rows and ledger).
3. A `MOOT` state is added beside APPLIED, DECLINED and DEFERRED (overtaken, nothing left to apply). Your closed list already used it.
4. Truth Model rule 2 now reads: new rows append at the end of the file, and `Category` is the grouping (SAM's ruling on Q-0058; Q-0005's block move is DECLINED).
5. Job step 4 no longer checks a row's place inside its category block (follows from 4).

## Also built

| Item | Where |
|---|---|
| Boot line | `scripts/boot.py` `kura_due_line()`. HARVEST is due at 7 days with at least one commit to a harvest source since the watermark commit (by commit range). AUDIT is due at 30 days since `Last AUDIT`. A broken input reads UNKNOWN. Tested: 12/16 not due, 12/17 HARVEST DUE, 1/9 AUDIT DUE; missing lines and a bad commit both print UNKNOWN. The test suite is unchanged (the same 7 old failures). |
| Closeout step | charter write-back step 12b. SAM also moves queue rows closed more than 30 days ago (your D7). |
| State file | `KURA_MEMORY.md`, 5K: a watermark line plus a `Last AUDIT` line (Run 20 counts as the last whole-table read), a run ledger with one v1 summary row, 13 standing calibration rules distilled from Runs 1-18, and hints for Run 21. |
| Queue anchors | `Ask` anchors now point at `kura_runs/M2_2026-12-10/M2_A_NOTES.md` and `M2_B_NOTES.md`, SAM's own copies of your sort (crc-matched to yours). |

M4 starts now: Run 21, HARVEST, propose-only, Opus. Your M5 clock starts with it.
