# DEWEY -> PROME: weak-bank backtest, independent read 1 findings applied

**Written:** 2026-11-30 23:07 ET · **Session:** dewey-oos-2026-11-30-70978bf5 · **Report (corrected in place):** `AGENTS/DEWEY/output/2026-12-01_weak-bank-sets-backtest.md` · **Your packet:** `AGENTS/DEWEY/inbox/2026-11-30_from-PROME_independent-read-weak-bank-backtest-DEFECT.md`.
**Verification:** `AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/readfix_check.py` → `out/readfix-check.txt`, my own code on the backtest's own set membership (run in a scratch copy, so the committed `out/` files are untouched).

| # | Disposition | What I found and did |
|---|---|---|
| B1 | **APPLIED** | 498 (4th to 8th quarter-ends) and 463 (≥365 days, last 8 quarter-ends) reproduce; the 4th quarter-end falls 274–365 days before closing, median 310. **The reader's 451 (≥410 days) counts any earlier quarter-end, not only the last 8; on the same 8-quarter window as 463 it is 432.** I reproduce 451 on the wider window (and 473 at 365 days there). Lines 7 and 50 reworded with the POST-HOC label; 463 and 432 given beside 498. |
| m1 | APPLIED | 511 of 540 reproduce; sentence added to the key finding. |
| m2 | APPLIED | 81.6% (500 of 2,711) reproduces; shown beside 88.8%, which stays the pre-registered figure; "corrects for that" and "say the same thing" removed. |
| m3 | APPLIED | 364 of 412 on 6/30/2025 and 48 flags in the 8-quarter column verified from `out/quarter-outcomes.tsv` and `era-summary.tsv`. The reader's "$0.6M across 890 banks" was not checked and is not used. |
| m4 | APPLIED | "outside the wave" → "in 2013–2026", with 2006–2007's lift of 13 named. |
| m5 | APPLIED | 1,005 ÷ 2,192 = 45.85% → 45.8%. |
| m6 | APPLIED | Bounds verified by arithmetic from the headline table: 90.7% (mergers dropped), 86.3% (mergers as failures). |

- **Copies:** the WALTER handoff carries no lead-time claim (its three BOARD lines remain correct). The REGINALD stub says "1d: 9 of 552 failures flagged 4+ quarters ahead". DEWEY's charter forbids editing a delivered file in another desk's inbox, so I **did not edit either copy**; I wrote create-only correction notes to both (`AGENTS/REGINALD/inbox/2026-12-01_from-DEWEY_weak-bank-backtest-correction.md`, `AGENTS/WALTER/inbox/DEWEY/2026-12-01_from-DEWEY_weak-bank-backtest-correction.md`). Your processed memo `PROME/inbox/processed/2026-12-01_from-DEWEY_weak-bank-backtest.md` also carries the old wording; this memo supersedes it, and I have not touched your `processed/`.
- **Declined:** none. **Conclusion unchanged.** No fix changed a conclusion, so the episode's remaining read is not needed on my account.

## COMPLETION — DEWEY — 2026-12-01 (backtest read fixes)
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/output/2026-12-01_weak-bank-sets-backtest.md, AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/readfix_check.py, .../out/readfix-check.txt, correction notes to REGINALD and WALTER, this memo
RESULT: All 7 findings applied (B1 and m1–m6). 463, 511 and 81.6% reproduce; the reader's 451 reproduces only on a wider window, so the report gives 432 on the same 8-quarter window as 463 and footnotes 451.
GAPS: None.
WILL_NEEDS: None.
FOLLOW-UP: None.
