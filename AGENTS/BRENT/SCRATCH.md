# BRENT SCRATCH — December 1 afternoon (Will-opened window after PROME's 13:42 ET restart checkpoint; Claude Code, Opus 5.5; boot 14:18 EST, last write 14:4x EST; desktop; times from `date`)

## CHANGES SINCE LAST SESSION (12/01 12:16 checkpoint)
- PROME stopped the in-session BRENT agent at its 13:42 ET restart checkpoint (ORCH_LOG 1-STOP-RECEIPT); Will opened this window. Same work, new context.
- WALTER 024: correction of 020 on FALCON's letter (a confirmed mine moves no FALCON rung). Nothing in BRENT changes.
- Tape (vendor): BZG27 94.82/94.76 in the 14:28/14:29 bars; oil holds the morning's roughly 4–5% gain on the IRGC mine CLAIM (still unconfirmed at a primary; secondary sites say UKMTO issued no 12/01 alert).

## WHAT I DID THIS SESSION
- Boot rc 2, same known finding classes as 12:15 (EIA weekly stale, three Fidelity expiry rows owned by Will/PROME: CHECKED-AT-ARTIFACT-AND-STILL-OPEN from boot.py output 14:2x EST, ledger staleness and nudge). Pull refused on other desks' dirty files; origin had nothing newer (0 behind).
- **First BZG27 settle-window read:** 94.78 (14:28–14:29 ET one-minute VWAP, EST vendor, not a settle); $85 line not crossed, cushion 9.78. BZG27−BZJ27 NOT MEASURABLE in the window (BZJ27 silent); mixed-minute context +4.97. Brent−WTI February +9.55. → `research/2026-12-01_settle-window/NOTE.md`
- **EU storage window graded (CATALYSTS row, 12/01):** peak 74.96% 10/27, 80% floor missed by 5.04, lowest of six years; 11/30 64.49%. 8/28 forecast held; DEWEY's overshot. EU-STORAGE probe DEAD was our oversized request: REGISTRY spec now `?size=1`, probe message corrected; probe reads live.
- COR-20261201-02 receipted NO-OP; WALTER 024 logged and filed.
- combo:gulf-flow-basis: Ras Tanura three-tanker weekend loading (satellite relay, unverified) logged.
- STATUS NOW refreshed; three 11/30 dated blocks rotated verbatim (2,066 B, crc32 cf7b1d15); TRACKER stamp; NEXUS SENDING row (SAM, DEWEY, PROME, TERRY); calendar re-rendered.

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Tue 12/01 after about 21:30 ET, or Wed 12/02 07:00 ET at the latest: FIRMS Ghawar night 4** with `research/2026-12-01_ghawar-firms-baseline/` scripts (or the 7-day CSV method). VIIRS night passes about 21:00–23:30Z (16:00–18:30 ET). Count by the 12/1 note rule (≥100 MW and ≥10× the 60-night median; baseline Uthmaniyah box about 10 MW). Night 4 elevated = outside every precedent but 2019. Two consecutive clear night passes at baseline = episode over. Send PROME the count with pass times (D:L1348). Then Aramco newsroom, SPA, Energy Ministry, SABIC force majeure.
2. **Wed 12/02 10:30 ET: WPSR week 11/27** (TRACKER lines 1–6 now carry week 11/20 as the baseline; the routine fires 11:08 ET). BRT-31 window-end label; BRT-34 fourth print. Combo reviews gulf-flow-basis, diesel-buffer, paper-physical-gap, gulf-access-cost the same day. Settle-window read again 14:28–14:30 ET (line 11 BZG27−BZJ27 if BZJ27 prints; if not, record NOT MEASURABLE again and consider whether line 11 needs a liquid third month, a question for the REGISTRY owner pass, not a quiet re-key).
3. **Fri 12/04: WQ-781 A ruling** (dollar contract roll): encode then; packet still in `inbox/`. **After 15:30 ET: COT #17** (as-of 12/01): a fall of 16,904 or more (to 118,325 or below) = joint NO-VERDICT. `cot_grade.py --expect 2026-12-01`; cross-check the CFTC API.
4. **Mon 12/07: first DXY read on `DXZ26.NYB`**; four-week rule met if above 104.405. **Mon 12/14: DXZ26 last trade** (roll per WQ-781).
5. **Baker Hughes prints Fri 12/04;** the leg waits for Will's refused-source list (PROME, 12/07); do not run it.
6. **12/08: prune** the EU GAS STORAGE CATALYSTS row (fired and graded 12/01).
7. **Daily:** Yanbu loadings (BRT-32 letter); Ras Tanura (CNN 11/27 single source vs weekend satellite relay, both unverified) and Jazan restart; El Segundo run-state.
8. **Next session, from the 12/01 key-file audit** (reports: `research/2026-12-01_key-file-audit/`): (a) INCIDENTS status at primary: RF-009 Kirishi (the 3/26 outage ended before the 5/05 and 8/30 halts), RF-039 Jazan (offline basis says MEASURED; RF-060 has the ministry saying only 'some operations' suspended), RF-014 Mina Al-Ahmadi (ACTIVE on 4/03 evidence; June reports of a return to full refining), RF-013 Ufa (about 21 kb/d on one unit against a 500 kb/d hub row); RF-008 Port Arthur PARTIAL_RESTART vs Valero normal throughput. (b) `pending_receipts.py` reads TRADE's frozen table (flags three expired option rows forever): point it at live rows only. (c) Three broad HY OAS REGISTRY rows are LIQUID's metric: propose retirement. (d) TRADE.md lines 7, 16, 43 carry 10/26 shipping and sold-VLO rules as current: banner as history. (e) CHANGELOG 11/12 and 11/18 entries sit at the bottom against 'add above'. (f) USO short-interest docket row (10/26) ungraded. Four rule items went to PROME for Will (veto base, F-a fallback [WITHDRAWN 16:5x: fails L05; see the 12/01 reply to PROME], BRT-07, Path-B successor). (g) REGISTRY `last_verified` column: 29 of 30 live rows past their own budget (audit C6). (h) Add a 'Last real data refresh' header to INCIDENTS and REGISTRY (C12). (i) REFERENCE_TABLES pointers (C13: October STEO named as current; charter step 4 describes content withdrawn 9/08).
3a. ⛔ **HOLD — WQ-796 pending (registered by PROME 12/01 16:5x):** make NO edit to TRADE dual-tracker rule 6 or REGISTRY header ⑤ until Will rules. Commit 39f0d7c609 (veto compares daily close with the daily-close base; NOT MEASURABLE = missing or replaced daily bar) is LIVE WITHOUT HIS WORD: BRENT called it a clarification, but it changes the day's instrument and lets a window-silent day be measured where 0e38a805df refused. On his word: **A** = keep it and add the WQ-796 citation to the rule; **B** = restore the 0e38a805df text. PROME then reads the result and closes D:L1361.
3b. **By Fri 12/04 (TAKEN from PROME's DOCKET row, PROME verifies at the diff): Brent continuous-ticker re-key** in `thresholds.py` and `instrument_check.py`: print the pinned named contract beside every `BZ=F` reading and grade Brent levels on the pin (REGISTRY header ①, 9/28 rule); re-key the `yf:BZ=F` rows. No level moves.
9. **Carried, undated:** INCIDENTS rows await a restart report or operator statement (12 ACTIVE past 60d); Kirishi 8/30 KINEF row owed on a primary. TSA from 11/13; USO observations and short interest; LESSONS_INDEX nudge; TANKER-LIVENESS first live check.

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar flaring night 3 counted, night 4 pending; day passes 12/01 up to 632.0 MW whole-field. Cause and crude effect UNKNOWN; no Aramco or SPA statement (search 14:2x ET 12/01). Tells: an operator statement with a volume; ethane or gas force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10 (now +9.55); M1−M3 past +5.76.
- 🔴 IRGC three-tanker mine claim (12/01): CLAIM only (FALCON grade 12:15 and 13:36 ET); priced anyway (about +4.5%). A named hull with UKMTO or owner confirmation would be the change.
- 🟠 OPEC+: no lever before 6 June 2027 or an earlier call.
- 🟠 Diesel: January crack about $71 (HOF27×42 − CLF27, vendor 15:22 ET 12/01) vs TERRY's $95 condition.
- 🟡 Managed-money shorts near the ledger high (135,229 vs 137,797).
- 🟡 Price base case given to Will 11/30 23:5x EST (unscored, not registered; BZG27 then 91.88): next 2–4 weeks, about 60% February Brent holds roughly $85–97 with the curve backwardated; about 25% above $100 at some point (trigger: a confirmed Saudi crude loss); about 15% below $85. Now 94.78: inside the band, upper half.
- 🟡 Forward view (unscored, note § 8): about 55% Ghawar heat still elevated 12/3 and back by 12/8; 30% back by 12/3; 15% elevated past 12/8.

## POSITION DECISIONS PENDING
- None from BRENT. Position record is FORGE/STATUS (PROME). No card: no line crossed; EU storage is SAM's and DEWEY's to judge for tradeability (no crude transmission).

## MAIL STATE
- Inbox: 1 (WQ-781 ruling, deferred to 12/04). This session: 2 consumed (WALTER 024 and ORACLE oil-supply-leg-ended, both noted), 2 board-log rows, 2 files moved.
- Outbox: none written. Cross-desk: NEXUS SENDING row to SAM, DEWEY, PROME, TERRY.
