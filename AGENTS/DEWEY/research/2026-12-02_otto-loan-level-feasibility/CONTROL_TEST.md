# analyze.py positive and null control (synthetic data), run before any real study output

**Run:** 2026-12-02, before 00:49 ET (committed `f7030cd9b1` at 00:49:38 ET; the earlier "~00:55" stamp was typed, not read from the clock), on generated extracts only (no SEC data).

| Run | Built in | Recovered | Verdict |
|---|---|---|---|
| Small (150 charge-offs per trust-month), both trusts +10 pp border-after | pooled +10 | pooled +9.62, 95% interval [+3.19, +15.61]; per issuer +0.03 and +19.21 (noise at about 300 border loans per period) | CONSISTENT |
| Large (1,200 per trust-month), Exeter-tag +10, Santander-tag 0 | +10 / 0 / pooled +5 | +9.06 / +1.34 / pooled +5.20 [+3.45, +6.85] | CONSISTENT |

Bugs found by the control and fixed before real data: (1) an issuer with no common score × loan-age × quarter cells returned None and crashed the interval; now that issuer drops out, the count of failed resamples is recorded and a total failure reads NO VERDICT. (2) Synthetic data with one origination date had no overlap in loan age between periods: a test artifact, but the real panel can thin the same way, so `off_support` counts are reported per issuer and group.

**Lesson for reading real results:** with a few hundred border loans per issuer-period, one issuer's contrast can swing ±7 pp from noise alone; the pooled figure and its interval are the graded number, per-issuer figures are descriptive.

## Bug found on the first real run, fixed 2026-12-02 01:15 ET (`date`), before any outcome
- **What happened:** the first real run (01:15 ET) read every charged-off loan as missing 6 months later (Gate G1: 2,548 of 2,548 April 2026 charge-offs missing in the October files), so the graded step returned NO VERDICT with almost empty cells. No not-repossessed share was computed.
- **Cause:** the code looked a loan up at follow-up only if its charged-off amount was above 0. In the real files that amount appears only in the charge-off month and reads 0 afterwards. The design's measure (§ Measure: the flag "read from the file for that later month") never required the amount; the code did. The synthetic control had the amount filled in every month, so it shared the wrong assumption: **a control built from the analyst's model of the data cannot catch an error in that model.**
- **Fix:** follow-up lookup keys on zero-balance code 4 alone; the charge-off event still requires the amount above 0 in its own month. No threshold, group, period, trust or reweighting changed.
- **Regression test:** the large synthetic set was rewritten so the amount appears only in the charge-off month. Old code: NO VERDICT, all cells empty. Fixed code: +9.06 / +1.34 / pooled +5.20, zero missing at follow-up (same as before the rewrite).
