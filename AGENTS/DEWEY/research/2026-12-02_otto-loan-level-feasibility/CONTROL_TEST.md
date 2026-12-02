# analyze.py positive and null control (synthetic data), run before any real study output

**Run:** 2026-12-02, before 00:49 ET (committed `f7030cd9b1` at 00:49:38 ET; the earlier "~00:55" stamp was typed, not read from the clock), on generated extracts only (no SEC data).

| Run | Built in | Recovered | Verdict |
|---|---|---|---|
| Small (150 charge-offs per trust-month), both trusts +10 pp border-after | pooled +10 | pooled +9.62, 95% interval [+3.19, +15.61]; per issuer +0.03 and +19.21 (noise at about 300 border loans per period) | CONSISTENT |
| Large (1,200 per trust-month), Exeter-tag +10, Santander-tag 0 | +10 / 0 / pooled +5 | +9.06 / +1.34 / pooled +5.20 [+3.45, +6.85] | CONSISTENT |

Bugs found by the control and fixed before real data: (1) an issuer with no common score × loan-age × quarter cells returned None and crashed the interval; now that issuer drops out, the count of failed resamples is recorded and a total failure reads NO VERDICT. (2) Synthetic data with one origination date had no overlap in loan age between periods: a test artifact, but the real panel can thin the same way, so `off_support` counts are reported per issuer and group.

**Lesson for reading real results:** with a few hundred border loans per issuer-period, one issuer's contrast can swing ±7 pp from noise alone; the pooled figure and its interval are the graded number, per-issuer figures are descriptive.
