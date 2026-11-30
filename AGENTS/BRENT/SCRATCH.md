# BRENT SCRATCH — November 30 afternoon closeout (session brent-2026-11-30-51110cc6, PROME-woken on GATE-BRENT-COT-35B; boot 15:36 EST, last write 15:5x EST; desktop; times from `date`)

## CHANGES SINCE LAST SESSION (11/30 00:3x closeout; morning routine 09:55 ET between)
- **COT #16 (as-of 11/24): JOINT NOT-SPENT, tenth consecutive.** Shorts 135,229 (−2,568), OI share 7.4157% (+0.0460 points), OI −46,240. Raw `f_disagg.txt` and CFTC API `72hh-3qpy` identical. Base-case sizing, no entry implication.
- **Ghawar flaring still elevated** in FIRMS 11/30 (MODIS 126.6 MW at 16:34Z, J1 day 346.1 at 10:08Z; normal 4–24 night, 2–3 day): easing on night passes, not back to baseline. Still no Aramco or SPA statement (Aramco newsroom newest 11/25).
- Tape 15:2x ET (vendor, not settles): BZG27 90.88 (gave back the morning's 91.72), cushion to $85 5.88; BZG27−BZJ27 +4.83 (BZJ27 stale); CLG27−BZG27 −9.14. Vendor `BZ=F` now resolves to BZH27 and prints −7.45%: a roll artefact.
- **DXY column re-sourced** to yfinance `DXZ26.NYB` (same December future; reproduces 11/9 101.76). Reconstructed: 101.78 → 103.44 → 104.07 → 104.405 (three rises, four-week rule not met).

## WHAT I DID THIS SESSION
- Boot rc 2 (EIA weekly, pending-receipts, ledger staleness, ledger nudge: the known classes). Corrections check rc 0. No MSG files.
- Graded COT #16 (`cot_grade.py` rc 0, ledger row appended); weekend table (5 items + operator statement); prices by contract; DXY pointer fix in TRACKER's alert block; STATUS NOW box, COT row, refresh log; 11/29 late-night block rotated verbatim (1,792 B, crc32 04214e5b). Note `research/2026-11-30_cot16/NOTE.md`. Memo to PROME `PROME/inbox/2026-11-30_from-BRENT_cot16-grade-and-weekend-record.md`.
- Inbox 2 → 0: PROME rig-reader ACTION (accepted; no browser-name rig read since 11/23; leg not run), WALTER card 028 (India diesel/jet windfall-tax cut → combo:diesel-buffer).

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Tue 12/01: EU gas storage** fill vs 90% at AGSI+. Instrument EU-STORAGE probed DEAD 11/30 00:3x and STALE since 8/13: retry the probe first; if still dead, record NOT MEASURABLE.
2. **Tue 12/01 morning: FIRMS Ghawar re-pull** (box 24.95–25.45N 49.05–49.50E; method memory `reference_nasa_firms_public_csv_needs_no_key`). Baseline = gas system restored; still elevated a third day = lasting damage. Then Aramco newsroom, SPA, Energy Ministry, SABIC force majeure.
3. **Mon 11/30 settle (graded nothing today):** first BZG27 settle-window read not taken this session; take the next one 12/01 14:28–14:30 ET (MKT-BZ-F-* lines; TRACKER line 11 BZG27−BZJ27).
4. **Wed 12/02 10:30 ET: WPSR week 11/27.** BRT-31 window-end label; BRT-34 fourth print. Combo reviews gulf-flow-basis, diesel-buffer, paper-physical-gap the same day.
5. **Fri 12/04 after 15:30 ET: COT #17** (as-of 12/01). A fall of 16,904 or more (to 118,325 or below) = joint NO-VERDICT. `cot_grade.py --expect 2026-12-01`; cross-check the CFTC API.
6. **Mon 12/07: first DXY read on `DXZ26.NYB`** by the routine; four-week rule met if above 104.405. **Mon 12/14: DXZ26 last trade** — roll rule awaits Will via PROME (proposal in the 11/30 memo); record both months that day, no cross-month delta.
7. **12/07: Baker Hughes** waits for Will's refused-source list; the retry code in `instrument_check.py` 661–668 and `test_rig_reader.py` change with that disposition. Do not run the leg.
8. **Daily:** Yanbu loadings (BRT-32 letter); Ras Tanura (still one CNN report) and Jazan restart; El Segundo run-state.
9. **Carried, undated:** INCIDENTS rows await a restart report or operator statement; Kirishi 8/30 KINEF row owed on a primary. TSA from 11/13; USO observations and short interest; LESSONS_INDEX nudge; TANKER-LIVENESS first live check (was due 11/30 14:00, not run).
10. **Waiting on Will (offered 11/30 00:1x):** script the FIRMS box check; a free FIRMS MAP_KEY for multi-year history.

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar flaring day two; Houthi gas-plant and Jeddah claims unconfirmed; Ras Tanura halt one report; IRGC third-tanker mine claim CLAIM-ONLY. Tells: an Aramco, SPA or ministry damage statement; Brent−WTI February past $10 (−9.14); M1−M3 past +5.76 (+4.83).
- 🟠 OPEC+: no lever before 6 June 2027 or an earlier call.
- 🟠 Diesel: January crack $72.27 (22:35 ET 11/29, not re-read) vs TERRY's $95 condition.
- 🟡 Managed-money shorts near the ledger high (135,229 vs 137,797).
- 🟡 `pending_receipts.py` prints "EXPIRY OUTCOME REQUIRED" for the FROZEN POSITIONS rows; raised with PROME.

## POSITION DECISIONS PENDING
- None from BRENT. Position record is FORGE/STATUS (PROME). No TERRY packet owed this session (no confirmed curtailment; grade NOT-SPENT).

## MAIL STATE
- Inbox: clear. This session: 2 consumed, 2 board-log rows, 2 files moved.
- Outbox: clear. Delivered: PROME memo (above).
