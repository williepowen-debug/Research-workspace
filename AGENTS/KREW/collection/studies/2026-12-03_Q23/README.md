# Q23 — after a high-volume down day, did KRE fall further? (run 2026-12-03 19:14 ET)

**Rule:** `collection/QUESTIONS.md` § Q23, committed c84b642c00 before any outcome. Output `RESULT.txt`, `episodes_hv.csv`. Data: Yahoo KRE closes and volume, 2006-09 to 2026-11 (complete windows).

| Within 19 sessions | High-volume down days (31) | Ordinary-volume down days (157) | All days | Label |
|---|---:|---:|---:|---|
| A: a further 3% fall (primary) | 51.6% | 53.5% | 53.1% | **NO EDGE** (z −0.19) |
| B: a further 10.5% fall | 6.5% | 12.1% | 11.8% | NO EDGE (z −0.91) |
| C: a 1.9% rise | 71.0% | 68.8% | 67.2% | NO EDGE (z +0.24) |
| Median 19-session return | +0.51% | +0.96% | +0.62% | descriptive |

**Read:** on KRE's own record, a down day on two and a half times normal volume or more told you nothing about the next 19 sessions that an ordinary down day did not. Both halves (2006–16, 18 episodes; 2017–26, 13) agree. 12/03 qualifies (volume 3.06 times its 50-day mean), its window is open. **For THESIS.md:** rung 3 (positioning) keeps weight 0, now with a test behind it for volume.
