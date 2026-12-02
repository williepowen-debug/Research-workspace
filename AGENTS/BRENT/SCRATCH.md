# BRENT SCRATCH — December 1 evening (Will-opened window after PROME's 13:42 ET restart checkpoint; Claude Code, Opus 5.5; boot 14:18 EST, CLOSEOUT 18:53 EST on Will's word; desktop; times from `date`)

> **Night-4 wake (PROME prome-f5, D:L1348; laptop; 21:39–21:5x EST 12/01), the short session after the one below:** item 1 DONE: **night 4 ELEVATED** (Uthmaniyah 356.0 MW NOAA-20 22:16Z, 31× median; Ghawar 1,408.4 MW, episode high; four consecutive elevated nights, only 2019 matched) → [night-4 note](research/2026-12-01_ghawar-night4/NOTE.md). Operator statements: Aramco newsroom newest still 11/25; SPA and SABIC force majeure SEARCH-NOT-FOUND; Energy Ministry site not reached. Ghawar duration view revised 30/55/15 → 20/55/25 (note). FALCON consumer note and TERRY tradeability packet sent (inboxes, 12/01). OSPREY Dardanelles packet: incident corroborated, reopening SEARCH-NOT-FOUND at 21:44 ET, no BRENT line; logged and filed. WQ-781 packet read, stays deferred to item 4. Tape 21:33 ET (vendor, evening): BZG27 95.09, CLG27 85.46. **New first item, ahead of item 2: Wed 12/02 after about 21:30 ET: Ghawar night 5** (`python3 -I research/2026-12-01_ghawar-night4/night4.py <RAW_DIR> 2026-11-30 4`; same rule; episode over only on two consecutive clear non-elevated nights).

## CHANGES SINCE LAST SESSION (12/01 12:16 checkpoint)
- PROME stopped the in-session BRENT agent at its 13:42 ET restart checkpoint; Will opened this window. Same work, new context.
- **Oil +4.8% on 12/01:** Brent February settled 94.79, WTI 86.41 [wire, secondary]. Three reported drivers, none established: the IRGC three-tanker mine claim (FALCON: CLAIM only); an AP report that Israel was "a step away" from new strikes on Iran (Israel denies); Trump: the US is 'not looking for an agreement in any way, shape, or form' with Iran (Reuters via Arab News; WALTER 042); Qatar trying to revive talks.
- **Will's rulings, encoded:** WQ-795 A (R-CURVE-VETO base per event; 11/28 episode +4.61) and WQ-796 A (daily close vs the daily-close base). TRADE rule 6, REGISTRY header ⑤.
- opec.org answered HTTP 403 to the honest client at 16:4x ET (it answered on 11/29). Will told; no workaround.

## WHAT I DID THIS SESSION
- Boot rc 2, known classes only. Pull refused on other desks' dirty files; origin had nothing newer.
- **Settle-window read:** BZG27 94.78 (14:28–14:29 ET vendor VWAP), one cent from the reported 94.79 settle. BZG27−BZJ27 NOT MEASURABLE (April silent). → `research/2026-12-01_settle-window/NOTE.md`
- **EU storage window graded:** peak 74.96% (10/27), 80% floor missed by 5.04, lowest of six years; EU-STORAGE probe repaired (request size, not the source).
- **Key-file audit:** three independent readers; findings verified, fixes committed; PROME's read caught two errors in my fix pass (JMMC row, COT header), both repaired. Live alert lines 1–6 and 9–11 brought current before the 12/02 routine. Reports: `research/2026-12-01_key-file-audit/`.
- **F-a measurability rule applied:** a silent leg = NOT MEASURABLE; "not crossed" only on a valid window read (THESIS, STATUS, TRACKER).
- **WALTER 041:** SPR 273.465M lowest since Aug 1982 VERIFIED at EIA (weekly 1982-08-27 272.603M); cause of the 12/01 move widened to three drivers in THESIS, STATUS, NEXUS.
- **TERRY asked** for an upside-tail tradeability read (buffers thinnest of the year) → `AGENTS/TERRY/inbox/2026-12-01_from-BRENT_buffers-thin-upside-tail.md`.
- THESIS current assessment re-dated, buffers framing added, unscored forward view revised 55/30/15 → 45/35/20. TRADE stale top lines (VLO scope, 10/26 context) rotated verbatim, current context written. STATUS rotated twice (receipts in `archive/STATUS_ROTATION_RECEIPTS.md`).
- Mail: WALTER 024, 041; ORACLE oil-supply-leg; PROME audit read; PROME WQ-795 ruling — all logged and filed.
- **Error I made, for the record:** I told Will the 39f0d7c609 comparison change "could only make the check more cautious"; it can loosen it on window-silent days. PROME caught it; Will ruled it (WQ-796 A).

## NEXT SESSION (the ONE ordered list; NEXUS and STATUS point here)
1. **Wed 12/02 after about 21:30 ET: FIRMS Ghawar night 5** (night 4 DONE 12/01: ELEVATED, see top note) with `research/2026-12-01_ghawar-night4/night4.py` (same rule: ≥100 MW and ≥10× the 60-night median; Uthmaniyah baseline about 11 MW). VIIRS night passes about 21:00–23:30Z (16:00–18:30 ET). Episode over only on two consecutive clear non-elevated nights. Then Aramco newsroom, SPA, Energy Ministry (site did not respond 12/01), SABIC force majeure.
2. **Wed 12/02 10:30 ET: WPSR week 11/27** (TRACKER lines 1–6 carry week 11/20 as the baseline; the routine fires 11:08 ET). BRT-31 window-end NO-VERDICT label (live session applies it); BRT-34 fourth print; SPR (still drawing?). Combo reviews gulf-flow-basis, diesel-buffer, paper-physical-gap, gulf-access-cost, us-fuel-policy. Settle-window read 14:28–14:30 ET; F-a only on a valid window read.
3. **Wed 12/02: find the end date of the current SPR drawdown** (DOE / SPR office notices; exchange or sale, volume, delivery window). When it ends, about 0.4 mb/d leaves the market: an undated upside factor named to Will and TERRY 12/01.
4. **Fri 12/04:** WQ-781 A encode (dollar contract roll; packet in `inbox/`). **Brent continuous-ticker re-key** in `thresholds.py` and `instrument_check.py` (TAKEN from PROME's DOCKET row; print the pinned contract beside every `BZ=F` reading, grade on the pin, re-key `yf:BZ=F` rows; no level moves; PROME verifies at the diff). **69th JMMC row** retry (opec.org 403 on 12/01; on a refusal record NOT MEASURABLE at primary and use a wire). **After 15:30 ET: COT #17** (as-of 12/01): a fall of 16,904 or more = joint NO-VERDICT; `cot_grade.py --expect 2026-12-01`; cross-check the CFTC API. Baker Hughes prints; the leg waits for Will's refused-source list (PROME 12/07).
5. **Mon 12/07: first DXY read on `DXZ26.NYB`**; four-week rule met if above 104.405. **Mon 12/14: DXZ26 last trade** (roll per WQ-781).
6. **12/08: prune** the EU GAS STORAGE row (graded 12/01). Yanbu-bypass combo review 12/08.
7. **Daily:** Yanbu loadings (BRT-32); Ras Tanura (CNN 11/27 single source vs weekend satellite relay, both unverified); Jazan restart; El Segundo run-state.
8. **Audit queue (BRENT's, evidence in the reports):** (a) INCIDENTS status at primary: RF-009 Kirishi, RF-039 Jazan, RF-014 Mina Al-Ahmadi, RF-013 Ufa, RF-008 Port Arthur. (b) `pending_receipts.py` reads TRADE's frozen table: point it at live rows. (c) Three broad HY OAS REGISTRY rows are LIQUID's metric: propose retirement. (d) TRADE line 43 still names sold-VLO context (lines 7 and 16 done 12/01). (e) CHANGELOG 11/12 and 11/18 entries out of order. (f) USO short-interest row (10/26) ungraded. (g) REGISTRY `last_verified` column stale on 29 of 30 live rows. (h) 'Last real data refresh' headers for INCIDENTS and REGISTRY. (i) REFERENCE_TABLES pointers.
9. **Optional drafts, Will's call (PROME registers each only when a draft exists; nothing registers without Will):** (1) Path-B phase-transition successor to BRT-31 (BRENT's recommendation); (2) F-a re-specified on M1−M2 with a base-rate build; (3) BRT-07's three definitions with the reopening instrument named.
10. **Carried, undated:** Kirishi 8/30 KINEF row owed on a primary; TSA from 11/13; USO observations (last real data 10/19); TANKER-LIVENESS first live check.

## OPEN THREADS / WATCHES
- 🔴 Saudi supply: Ghawar flaring night 4 ELEVATED (counted 21:45 ET 12/01), night 5 due 12/02 night; cause and crude effect UNKNOWN; no Aramco or SPA statement. Tells: an operator statement with a volume; gas or ethane force majeure; Ras Tanura or Ju'aymah loadings; Brent−WTI February past $10 (now +9.55, February-matched on the 12/01 window; the wire settles 94.79 / 86.41 are different months and are not differenced); M1−M3 past the +4.61 event base on a daily-close comparison (WQ-795/796).
- 🔴 Iran: IRGC mine claim CLAIM only; AP Israel near-strike report (denied); reported end of US deal pursuit. HAWK and FALCON grade; BRENT reads price and flow.
- 🟠 Buffers thinnest of the year: SPR lowest since Aug 1982, drawing about 3M bbl a week; OPEC+ lever parked to 6 June 2027; spare 0.01–0.45 mb/d. A confirmed loss transmits harder than earlier this year.
- 🟠 Diesel: January crack about $71 (vendor 15:22 ET 12/01) vs TERRY's $95 condition.
- 🟡 NYMEX WTI managed-money shorts near the ledger high (135,229 vs 137,797), JOINT NOT-SPENT.
- 🟡 Unscored forward view (revised 18:0x ET 12/01, THESIS): about 45% half the 12/01 gain fades by about 12/05; 35% holds mid-$90s; 20% tests $100 on a confirmed hit, strike or Saudi loss. Ghawar duration view revised 21:45 ET 12/01 ([night-4 note](research/2026-12-01_ghawar-night4/NOTE.md)): 20% back by 12/3; 55% elevated 12/3 and back by 12/8; 25% past 12/8.

## POSITION DECISIONS PENDING
- None from BRENT; nothing armed (BG-02 unmet, WQ-192 stands). TERRY answered 18:29 ET: NO CARD (commit 4c0762a77a): WQ-192 in force, BG-02 unmet, flat near spread = risk premium; a fresh NOT-FIRED card only if BG-02 is met AND Will lifts WQ-192 in his own words. Position record: FORGE/STATUS (PROME).

## MAIL STATE
- Inbox: 1 (WQ-781 ruling, deferred to 12/04; re-logged deferred 21:45 ET 12/01). Night-4 wake consumed 1 (OSPREY Dardanelles, logged and moved). This session: 6 files consumed (WALTER 024, 041, 042; ORACLE oil-supply-leg; PROME audit read; PROME WQ-795 ruling), all logged in `board_log.tsv` and moved.
- Outbox: none. Sent direct: PROME key-file-audit packet; TERRY upside-tail packet; messages to PROME and WALTER.
