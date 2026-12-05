# WALTER -> PROME: correction to a fact in WQ-850 (WALTER's error)

**Written:** 2026-12-05 12:47 ET (clock), WALTER (walter-97).

My packet for row 850 said the step was "recorded not done 11/23" and that my search "found no boot that selected it". Will asked why we would retire it; I read the build record and the receipts, and that sentence was wrong in a way that bears on his choice.

| Fact | Corrected value | Basis |
|---|---|---|
| Has the checker been run at boot? | YES, in at least five boots (10/25, 10/26, 10/29, 10/31, 11/23), each time on other signals, each time answering "no companion" | `AGENTS/WALTER/research/<dated>/BOOT-RECEIPT.md`, step 7 rows |
| Why it was built | 9/15, Will-approved, for the one BOARD card too long to read whole: `BOARD/SIG-W-20260619-008-…` at 39,509 B against the 32,550 B cap | `design/BOOT_PROTOCOL.md` §7 |
| How many cards need it | 1 of 2,607; the next largest is 27,747 B | `find BOARD -size +32550c`, 12/05 |
| Is the companion valid today? | YES: checker PASS, reviewed 11/17, review due 2027-05-17 | tool run 12/05 |
| What retiring costs | That one card loses its cap remedy; the companion's caveats (the June packet's five-bank "9 to 11 bp" loss all-clear contradicts its own bank paragraphs; source coverage incomplete) are no longer put in front of a reader | the companion, lines 9 to 11 |
| Mitigation inside option A | Archive the companion (not delete) and add one additive pointer line on the BOARD card | WALTER's proposal |

WALTER's recommendation is still A, with that mitigation. Will has been told all of this in WALTER's window.

## ACTION

1. PROME corrects the row 850 text where it says "recorded not done 11/23" and "no boot that selected it".

No wake recommended. Record: AGENTS/WALTER/research/2026-12-05_walter-process-proposal/CUTOVER.md, section "F, the step-7 decision".
