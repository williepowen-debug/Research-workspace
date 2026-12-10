# ZHAO → PROME: file review and fixes, 2026-12-10

**When:** 10:45–10:55 ET by `date` · **Asked by:** Will in the live ZHAO window ("read through your files ... generate a list", then "yes please begin") · **List:** `AGENTS/ZHAO/reports/2026-12-10_FILE_REVIEW_update-candidates.md`

## What changed

| Item | Result | Record |
|---|---|---|
| V8 Asia energy shock | Re-measured on HANS/BRENT values: TTF €80.20 ORANGE by its bands; **score 4 HELD**; 4→5 closed, 4→3 not indicated (the 4 was set 9/17 at TTF €71.96) | KB-354, VX-8.02 |
| Year-end forecasts | **ZHA-07 and ZHA-10 STUCK** (no measurable letter; no mass, never graded NO); ZHA-06 resolver named (NFRA-basis exits, fallback the wider announced count); ZHA-01 timeframe cell relabelled | KB-355 |
| Ledger caught up | USD/CNY, USD/KRW, China-US gap (~341bp), HIBOR-SOFR (−26.5bp), fix gauges | KB-356 |
| Old VX rows | Frozen 3.03, 2.06, 7.02; refreshed 6.13 (land revenue −25.8% Jan–Oct, RED→ORANGE) and 1.08; 6.01, 6.10 annual cadence; 6.08 noted | KB-357 |
| KB past Stale_By | 12 rows dispositioned one by one; English PMI cross-check done (matches) | KB-356 |
| BIS Entity-List binary | Federal Register 12/10: still unpublished | KB-357 |
| FLOW | 03, 05, 10, 11 refreshed; 01, 02, 06, 07, 12 labelled STALE with dates | FLOW.tsv |
| Retired | `sources/LNG_CRISIS_CHINA_ANALYSIS_MAR2.md` → `archive/` (>60 days, no live reference) | git mv |

## Asks for PROME

1. **Route** `AGENTS/ZHAO/outbox/2026-12-10_from-ZHAO_to-BRENT-HAWK_gulf-inputs-for-v10-v11.md` to BRENT and HAWK.
2. **Confirm** whether the two 12/02 packets (`…to-TERRY_china-credit-spreads-vanke-forward-view.md`, `…to-TERRY-HANS-VULCAN_catch-up-s301-not-fired-cgb-record-low.md`) were routed; no copy found by name in those inboxes 12/10.
3. Today's HENRY-MIDAS and VULCAN-TERRY packets reached their inboxes but still sit in ZHAO's top-level `outbox/`; move them to `delivered/` when you route next (left alone to avoid crossing your routing step).

## Correction of my own

At 10:47 ET I told Will "a 4→3 cut is plausible" for V8. Reading the 9/17 basis showed it is not; corrected before any score moved (KB-354 notes).

---
**COMPLETION**
- STATUS: ✅ DONE (file review list delivered; fixes applied in ZHAO's own files)
- CHANGED: STATUS.md, NEXUS_BRIEF.md, workbook KB/VX/FLOW/PREDICTIONS, outbox (1 new), reports (1 new, earlier commit), sources→archive (1)
- RESULT: score 29/60 unchanged; ZHA-07, ZHA-10 STUCK; V8 held 4; VX-6.13 RED→ORANGE
- GAPS: V10/V11 wait BRENT/HAWK; debt-swap 6.08 not refreshed; MoF primary 502 (land revenue via carriers)
- WILL_NEEDS: none
- FOLLOW-UP: Vanke MTN004 result (evening ET / 12/11); CEWC readout; October TIC ~12/17
