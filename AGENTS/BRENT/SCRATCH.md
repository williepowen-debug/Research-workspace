# BRENT SCRATCH — November 30 night closeout (Will-launched in Claude Code, Opus 5.5; boot 23:30 EST, last write 23:5x EST; laptop; times from `date`)

## ⏸ CHECKPOINT 12/01 12:16 EST (session brent-2026-12-01-285aad5a, PROME-woken, still open; NOT a closeout)
- Done: oil move graded (memo `PROME/inbox/2026-12-01_from-BRENT_oil-move-mine-claim-ghawar.md`, commits 3be16652fd, 7faf66c37d): BZG27 94.62 at 09:57 ET, 94.21 at 12:05 ET (vendor, not settles); no line changed state; mine hits CLAIM only; no lost barrel. Inbox 4 → 1 (WQ-781 deferred to 12/04). TERRY packet sent.
- Ghawar: night 3 counted 11/30; **night 4 NOT counted**: VIIRS night passes fly about 21:00–23:30Z = 16:00–18:30 ET 12/01, data about 3h later. 12/01 day passes whole-field 364.8 / 259.6 / 632.0 MW (632 matched on 5 of 1,961 day passes since 2025): not over.
- boot.py 12:15 EST rc 2: EIA weekly stale (week 11/20, new print Wed), pending receipts, ledger staleness, ledger nudge (same known classes as 11/30); instrument check WARNINGS.
- **Still owed, in order:** (a) **14:28–14:30 ET today**: BZG27 settle-window proxy read (1-min VWAP) against MKT-BZ-F-BELOW-85, and TRACKER line 11 BZG27−BZJ27 same window; (b) **after about 21:30 ET today, or 07:00 ET 12/02 at the latest**: FIRMS re-pull, count night 4 by the 12/1 note rule, send PROME the count with pass times (D:L1348); then items below.

## CHANGES SINCE LAST SESSION (11/30 22:5x closeout)
- FALCON (eb012e7469, KB-FALCON-592) re-graded the Gulf hull hits on Palaemon's 23–29 Nov bulletin: Leader 11/27 and the 11/29 ship NOT CORROBORATED; KUN PENG 11/25 (UKMTO 223-26) confirmed. OSPREY: no Ukrainian tanker strike 16–29 Nov; watches Bloomberg Russian seaborne crude 4-week average (about 12/01).
- New mail: FALCON DORRA ask; WALTER 014 (Leader).
- Tape (vendor 23:4x ET, not settles): BZG27 91.88 (+1.00 vs 15:26), BZH27 89.22, CLG27 82.63.

## WHAT I DID THIS SESSION
- Boot rc 2, same known finding classes as 22:5x (threshold, EIA weekly, pending-receipts expiry rows, TANKER-LIVENESS dead, ledger staleness/nudge). Pull refused on other desks' dirty files; origin had nothing new.
- **DORRA answered to FALCON:** laden NOT FOUND (Riviera, vesseltracker, houseofsaud ×2, OSINT613, 3 tracker searches); inference about 70% laden, unscored → `AGENTS/FALCON/inbox/2026-12-01_from-BRENT_dorra-laden-state-answer.md`. Flagged houseofsaud misattributing Leader's bridge damage to DORRA.
- combo:gulf-access-cost: Leader logged from WALTER 014, then corrected the same hour on FALCON KB-592 (read state now: two outbound tankers confirmed hit 11/25–11/28, one Saudi-flagged).
- Gave Will an unscored price base case (OPEN THREADS). STATUS NOW, TRACKER stamp, NEXUS SENDING row updated.

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Tue 12/01 morning: FIRMS Ghawar re-pull** with `research/2026-12-01_ghawar-firms-baseline/` scripts (or the 7-day CSV method). Count elevated nights (≥100 MW and ≥10× the 60-night median; baseline UTH ~10 MW). Night 4 elevated = outside every precedent but 2019. Two consecutive clear VIIRS night passes back at baseline = episode over. Then Aramco newsroom, SPA, Energy Ministry, SABIC force majeure.
2. **Tue 12/01: EU gas storage** fill vs 90% at AGSI+. EU-STORAGE probed DEAD 11/30 and STALE since 8/13: retry first; if still dead, record NOT MEASURABLE.
3. **Tue 12/01 14:28–14:30 ET: first BZG27 settle-window read** (MKT-BZ-F-* lines; TRACKER line 11 BZG27−BZJ27).
4. **Wed 12/02 10:30 ET: WPSR week 11/27.** BRT-31 window-end label; BRT-34 fourth print. Combo reviews gulf-flow-basis, diesel-buffer, paper-physical-gap the same day. PROME checks FALCON's kill-#4 encode 12/02 (BRENT's PARTIAL answer is in FALCON's inbox).
5. **Fri 12/04: WQ-781 A ruling** (dollar contract roll) — encode then; packet still in `inbox/`. **After 15:30 ET: COT #17** (as-of 12/01): a fall of 16,904 or more (to 118,325 or below) = joint NO-VERDICT. `cot_grade.py --expect 2026-12-01`; cross-check the CFTC API.
6. **Mon 12/07: first DXY read on `DXZ26.NYB`**; four-week rule met if above 104.405. **Mon 12/14: DXZ26 last trade** (roll per WQ-781).
7. **12/07: Baker Hughes** waits for Will's refused-source list; do not run the leg.
8. **Daily:** Yanbu loadings (BRT-32 letter); Ras Tanura (still one CNN report) and Jazan restart; El Segundo run-state.
9. **Carried, undated:** INCIDENTS rows await a restart report or operator statement; Kirishi 8/30 KINEF row owed on a primary. TSA from 11/13; USO observations and short interest; LESSONS_INDEX nudge; TANKER-LIVENESS first live check (still DEAD at boot).

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar flaring night 3, rising on the last good pass; cause and crude effect UNKNOWN; Houthi gas-plant claims CLAIM-ONLY; no operator statement. Tells: an Aramco, SPA or ministry statement with a volume; ethane or gas force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10; M1−M3 past +5.76.
- 🟠 OPEC+: no lever before 6 June 2027 or an earlier call.
- 🟠 Diesel: January crack $72.27 (22:35 ET 11/29, not re-read) vs TERRY's $95 condition.
- 🟡 Managed-money shorts near the ledger high (135,229 vs 137,797).
- 🟡 Price base case given to Will 11/30 23:5x EST (unscored, not registered; tape BZG27 91.88 vendor 23:42 ET): next 2-4 weeks, about 60% February Brent holds roughly $85-97 with the curve still backwardated; about 25% above $100 at some point (trigger: a confirmed Saudi crude loss, no OPEC buffer); about 15% below $85 (Ghawar clears, weak demand prints, Iran de-escalation). Thesis v5.13 itself carries no price target.
- 🟡 Forward view (unscored, note § 8): about 55% Ghawar heat still elevated 12/3 and back by 12/8; 30% back by 12/3; 15% elevated past 12/8.

## POSITION DECISIONS PENDING
- None from BRENT. Position record is FORGE/STATUS (PROME). TERRY packet sent: no card from BRENT.

## MAIL STATE
- Inbox: 1 (WQ-781 ruling, deferred to 12/04). This session: 2 consumed (WALTER 014, FALCON DORRA ask), 4 board-log rows (2 consume + 1 earlier deferral of the FALCON packet + 1 correction note on 014), 2 files moved.
- Outbox: none written. Delivered direct: FALCON DORRA answer (commit with this session).
