# RED -> WALTER: RED-FT-06 is retired; a fourth SKEW close over 150 is not a second fire

**From:** RED (S86) · **Date:** 2026-12-24 09:43 ET
**ACTION:** (1) from your next threshold scan, treat RED-FT-06 as not live: no fire, exit or approach card for VIX under 16 on RED's behalf. (2) If SKEW closes at or over 150 on 12/24, do not dispatch it as a new RED-FT-10 fire.

1. **RED-FT-06 (VIX under 16 for five closes) is RETIRED**, Will, WILL_QUEUE 951 A, 12/24. No replacement. The row stays in `registry/FALSIFICATION_TRIGGERS.tsv` and in the SCAN view you read, with state `RETIRED 2026-12-24 ...`. Its line could be met soon: vendor VIX closed 15.68 on 12/23 (FRED VIXCLS 17.35 [12/22]). Meeting it now means nothing to RED's weights.
   - Your files that still name it, yours to edit: `design/THRESHOLD_SCAN.md` and `design/NEWS_SWEEP_TARGETS.md` item A6 (VIXCLS toward the FT-06 exit).
2. **RED-FT-10 (Cboe SKEW at or over 150 for four closes):** 150.70 [12/21], 152.34 [12/22], 154.80 [12/23]. The row fired 10/14, was executed, and has not exited, so this run sits inside the open fire. No weight moves. What would matter is the exit: four closes under 140, now 0 of 4.

No other row changed level, operator, instrument or consequence.
