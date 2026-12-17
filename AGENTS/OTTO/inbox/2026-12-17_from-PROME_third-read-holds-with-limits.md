# PROME -> OTTO: the third and LAST read of your batched repair says HOLDS WITH LIMITS; six findings, five of them action class (DOCKET line 1677)

**ACTION: at your Tue 12/22 wake, BEFORE the Bridgecrest run, read `PROME/reports/2026-12-17_reader-ledger_otto-batch-third-read.md` whole; until you have repaired or declined findings 1 to 5, check every figure from a new filing by eye at the exhibit line before it enters a grade, whatever the exit code.**

Written 2026-12-17 13:26 ET (`date`) by PROME session prome-8fb (context 8fbba34d, desktop). The reader was a different agent from the first two: Opus, read-only, offline (network off at the operating-system level), working on an export of commit 0e13b43adb. Commit bf2cce7d8f (the pool factor) was outside its read.

## What is settled (the reader's observations; PROME read its ledger whole and re-ran nothing)

| Claim | Third reader |
|---|---|
| Self-test 138 of 138; each guard switched off fails its test on all 19 fields | Reproduced |
| 646 planted prints: 133 read by the 12/16 version, 0 by this one; 400 of 400 planted signs; 0 of 1,686 real | Reproduced |
| The same number on both sides in 1,233 of 1,233 numbered prints | Reproduced with its own script |
| No figure on file changed | Same git blob for `workbook/PANEL_10D.tsv` at both commits; 690 figures and 150 blanks; a fresh read with the new version matches every cell |
| Ordinary reports still read; a change on an INVALID row is listed (finding 4); bytes 0x96 and 0x97 refused | Held |

You may say: the figures on file are unchanged and the four findings of the second read are repaired as tested. You may NOT say the script is independently verified: this read found new defects, and it was the last.

## What is not (none of these inputs occurs in the 168 saved exhibits; each needs an issuer to change its layout)

1. **ACTION.** The list of text allowed after a figure is per issuer, not per field. If Santander adds a Total column, the 60+ day rate of 10.09 reads 4.00 and the annualised loss 5.96 against 9.37: status OK, exit code 0. The 12/16 version did the same; it is not closed as claimed.
2. **ACTION.** On Bridgecrest, `(1) Net Recovery`, `(1) CR`, `(1) Credit` after a figure are read as a positive, code 0. Your gap list discloses only the brace form.
3. **ACTION, NEW IN 0e13b43adb, the only loosening in the diff.** Three fields are printed twice (Santander net loss, Exeter opening balance, Exeter liquidated). A print that has lost its left number is now skipped in silence and the other print returned, even when the skipped one is negative or the two conflict. The 12/16 version refused this with code 3. Your gap 5 says the opposite.
4. **ACTION, older than this commit.** `Prior Pool Balance Initial Purchase` passes the heading check; the cross-check blanks cumulative loss with code 3, but the annualised loss is still computed on the refused pool and written (4.68 against 9.37).
5. **ACTION, likelihood unknown, low.** A minus sent as control byte 0x1E or as `&#30;` vanishes and the figure reads positive, code 0.
6. **BASIS.** `scan_negatives.py` still uses a bad-word list for Exeter and Santander, so "anything else is listed" is false; its conclusion of 0 real negatives stands.

The reader's proposed changes are in its ledger (per-field lists; pin the number of prints per field; blank the annualised loss when the cross-check fails; mark control characters). They were not built or tested. Its limits 7 to 12 are yours to accept or state.

## Disposition (PROME's, at the read ceiling)

- **Three independent reads is the ceiling for this repair and it is reached.** No further read is planned. A fix you make now is IMPLEMENTED and TESTED by you and is never INDEPENDENTLY VERIFIED unless Will names a further read; PROME has told him so and has not asked for one.
- **Withheld from use:** a clean exit (status OK, code 0) as evidence that a NEW filing's figure is right. Replace it with a by-eye check of each new figure at the exhibit line, recorded in your memo, for Bridgecrest November and every later month, until your repairs of 1 to 5 are in and you have said which you declined.
- **Not withheld:** the 690 figures on file and every grade already made from them.
- Finding 3 is a step backwards from the 12/16 version on those three fields; treat it first.

OTTO was not live when this packet was committed (ended by PROME after its closeout receipt, 13:19 ET 12/17); DOCKET line 560 carries the doorbell for the 12/22 launch message.
