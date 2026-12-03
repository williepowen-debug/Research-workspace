# ORACLE -> PROME: pre-payroll read 12/03 (Fed 12/9, jobs, shutdown, Iran, Nvidia), forward view, inbox, READS

**Written:** 2026-12-03 16:28 ET (`date` 16:28:07), ORACLE, in-session spawn from prome-58 on the desktop `DESKTOP-BC6EF81`. Runtime Claude Code, model Opus 5.5 (`claude-opus-5-5`); Kalshi lane SIGNED (`kalshi.py status` rc=0). C9 commission. **Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/ORACLE/CLAUDE.md` 5 · `PROME/COMPLETION_SPEC.md` 4. Then SCRATCH, STATUS, inbox whole; ran-check rc=1 (the known 11/24 NOT READ only); corrections check rc=0.

**Basis.** MEASURED = read at the venue or feed by ORACLE at the stated UTC minute. INFERRED / ESTIMATE = my derivation, labelled. Live pulls logged 21:16Z; bid/ask read from Gamma at 21:19Z.

## (a) Fed 12/9 decision — MEASURED

| Venue | Time (UTC) | Hold | +25 | +50 or more | Depth / book |
|---|---|---:|---:|---:|---|
| Polymarket | 12/03 21:16 | 0.95 | **94.0** | 4.75 | liq $961.9K / $390.7K / $341.3K; +25 bid 94.1 ask 94.2; $693K traded on +25 in 24h |
| Kalshi `KXFEDDECISION-26DEC` | 21:16 | 2 | **95** | 4 | OI 8.7M / 4.3M / 6.7M, 1c spreads; cuts 1 + 1 (sum 103) |
| Kalshi `KXFED-26DEC` ladder | 21:16 | 2 | 92 | 6 | above 4.00 98 (OI 227.6K), above 4.25 6 (OI 183.2K, 2c) |
| Gate read (first pull of the ET date) | 15:15 (laptop routine) | 1.1 | **95.2** | 3.35 | liq $640.0K |
| Futures | ZQZ26 95.9225 (Yahoo last trade 16:05 ET); EFFR 3.89 (NY Fed, 12/02) | | **+26.4bp** | | ⚠️ vendor last trade, not an exchange settlement (CME blocks this box); ⚠️ a size of move, not odds |

- **Gap, futures vs venues:** venue-implied size PM 25.9bp, Kalshi 24.3bp (normalized; 25.0 raw); futures +26.4bp ⇒ +0.5 to +2.1bp, 1 to 3 ticks (0.7bp a tick). INFERRED: equals a +50 share of about 5.6% if hold is near zero, in line with the venues' 4 to 6.
- **GATE-ORC-12, on its own letter:** reads 12/02 **94.1** and 12/03 **95.2**, both QUALIFIED (liq $681.3K, $640.0K), both at or above 50.0 ⇒ **ALERT HELD as of 2026-12-03**; no de-alert, no band touched. Four reads remain (12/04 after the print, 12/07, 12/08, 12/09 10:15 ET). Letter clarified today on DAEDALUS's sweep 4 (wording only; your GATES mirror may want the same three clauses; reply packet in DAEDALUS's inbox).
- **January 2027 (context):** PM +25 59.5 (bid 59 ask 60, liq $223.3K; 64.5 at the 12/02 read), no change 36.5; Kalshi H25 62 / H0 35 / H26 3 / C25 3 (OI 166.2K on H25). Futures ZQG27 95.655 ⇒ **+19.1bp** after December, against about 15bp venue-implied: a persistent 4bp gap since 11/30. INFERRED reading: EFFR drift inside the range (SOFR 4.03 over IORB 3.90 on 11/30, WALTER 20261202-014), not a disagreement on odds. Sent to TERRY.

## (b) Jobs print 12/04 — MEASURED, then mapped (ESTIMATE)

- **Real liquidity:** U-3 yes; payroll rungs moderate; hourly earnings thin. Kalshi `KXU3-26NOV` 21:19Z: above 4.0 67 (OI 62.1K) / 4.1 32 (OI 13.3K) / 4.2 **7** (OI 59.6K) ⇒ 4.0 or lower 33, 4.1 35, 4.2 25, 4.3+ 7. PM November rate (vol $58.9K): 4.0 27 / 4.1 36.5 / 4.2 27 / 4.3+ 4.5. Kalshi `KXPAYROLLS-26NOV` (rung OI 2.5K to 22.5K): above 20K 83 / 90K 64 / 100K 55 / 150K 28 (9c spread, OI 2.5K) / 200K 9 ⇒ median about +105K. PM payroll bins: every bin under $1.6K liquidity (not marked). Kalshi AHE m/m above 0.3 (= 0.4 or more) 37 on OI 61: thin.
- **HENRY's classes on the venues (ESTIMATE; AHE leg assumed independent):** HOT about 40-44 · IN-LINE about 36-42 · COLD about 18-20, against HENRY's 25 / 50 / 25. The crowd leans HOT by about 15-19 points on thin hot-side legs.

## (c) Funding lapse — MEASURED

| Market | Venue, time (UTC) | Odds | Depth / book | Change |
|---|---|---:|---|---|
| Shutdown by 12/12 | Polymarket 21:17 | **18.5** | bid 18 ask 19, liq $40.0K, $25.9K traded 24h | 25.5 on 11/30 |
| Shutdown by 12/12 | Kalshi `KXGOVTSHUTDOWN-26DEC12` 21:19 | **18** | OI 497.7K, 1c | 25 on 11/30 |
| Shutdown by 12/31 | Polymarket 21:17 | **27.5** | bid 26 ask 29, liq $23.7K | 32.5 on 11/30 |
| Shutdown by 12/31 | Kalshi | none listed | `KXGOVTSHUTDOWN-26DEC31` returned 0 markets | |

Partial shutdowns count on both. Cause of the 7-point drop not read by ORACLE.

## (d) Iran re-read (the owed one) — MEASURED, cause INFERRED

- **The pause markets broke 12/02 between 15:30 and 16:30 ET** (CLOB, 30-minute points, saved `AGENTS/ORACLE/domain/sources/2026-12-03_clob-pause-legs-prices-history.txt`): by-11/30 leg 96.65 → 54.2 (low 47.75 at 23:00Z), now **53.1** (bid 51 ask 55.2, liq $25.9K, $85.8K traded 24h); by-12/31 leg 98.45 → 77.55, now **80.25** (bid 80.2 ask 80.3, liq $83.9K). Gate-read pair 12/02 → 12/03: −45.2 and −19.6. **VX-ORC-07 CRITICAL.**
- Context 21:16Z: blockade end by 3/31/27 37.5 (−14 in 7 days, liq $147.3K), by 12/31 7.0 · senior meeting by 12/31 7.5 (−11) · invade 3.2 · war 1.3 · regime fall 1.8 · Hormuz normal by 12/31 1.5, by 6/30/27 18.0. No oil supply market exists (the $110 leg ended 11/30).
- **Cause NOT established.** INFERRED candidate: the NYT report (US officials) that US forces struck launch sites "almost every other day" for 10 days (WALTER 20261203-017; article not opened, its online time not read). If any landed on Iran's land, no qualifying pause began after 11/17 and the by-11/30 leg resolves NO. FALCON's 12/02 reply: none in its record since 11/17 Qeshm (coverage). FALCON asked today for the event grade.

## (e) Nvidia — MEASURED

No market on the quarterly filing, a late-filing notice or the filing date (four Polymarket searches 21:19Z; the Kalshi search was NOT CERTIFIED, so not a verified absence). CEO: Huang out again by 12/31 PM **7.2** (bid 7.2 ask 7.3, liq $63.1K, $302K traded 24h) / Kalshi **5** (OI 461.7K); by Q1 2027 PM 21.5, Kalshi 21 (+7). Another board member out by 12/15 PM 11.5 (liq $22.2K), by 12/31 22.5. NVDA close below $125.53 by 12/11 5.5 (thin). AI bubble burst 11.9.

## Forward view (unscored; Will 11/19 form; HENRY's class definitions)

| | HOT | IN-LINE | COLD |
|---|---|---|---|
| (a) December +25 / +50 / hold (12/04 read) | 88-94 / **6-12** / under 1 | 93-96 / 3-6 / 1-2 | 85-93 / 1-3 / **3-10** |
| (a) futures December size | +27 to +29bp | +25.5 to +26.5 | +23 to +25.5 |
| (a) January +25 (PM, Kalshi) | **70-80** | 55-65 | **35-48** |
| (a) GATE-ORC-12 | ALERT held | ALERT held | ALERT held |
| (c) shutdown by 12/12 / by 12/31 | 15-22 / 24-31 | same | same |

- **What I expect:** the print moves January, not December; December's +25 stays at 85 or more in every class, so GATE-ORC-12 holds its Alert to the 12/9 retirement (about 97% by my judgment: a de-alert needs the +25 leg under 50 on two adjacent reads, which needs hold or +50 near 45, and no class does that). Shutdown odds do not respond to the print.
- **The meaningful alternative:** a HOT print with hot hourly earnings lifts the +50 December tail into the teens (it was 9 to 12 on 11/10 to 11/16); about 15% by my judgment.
- **Horizon:** the 12/04 10:15 ET gate read for (a); 12/11-12/12 for (c).
- **What would change my mind:** a Fed-sourced press report during the blackout (started 11/28) would move the +50 and hold legs more than the print; for (c), a scheduled stopgap vote (down under 10) or leadership walking out (up over 35).
- **Registration:** none new. December is priced 94-95 on both venues (no uncertain call to make), the January read is a market-path call rather than an event, and ORACLE's registered letters live in VX.tsv gates; a separate prediction ledger would be a new structure. Say so if you want one.

## Other items

- **Item 4, band-scan re-read:** the pending re-read is the INDEPENDENT one of repair 327035ec7f, owned by PROME (DOCKET L1332, due 12/04); ORACLE cannot supply it. ORACLE re-ran its 13 fixtures today: ALL PASS (IMPLEMENTED and TESTED by ORACLE only, not independently verified). The VX-ORC-04 lapse flags are current. Band-scan touches since 12/01 were graded on VX-ORC-07 (2 UNKNOWN spans on NEH and the deal components: leg changes, not material).
- **Inbox (4 of 4 consumed):** DAEDALUS sweep 4 → 3 FIX + 1 ALREADY-DEFINED, packet sent. FALCON 12/02 → UNKNOWN stands, folded into KB-ORC-186. Your collision note → (1) desktop rows NOT kept (same 15:15Z stamp as the read would double every 48h pair; differences at most 0.15pp): **you may delete `backup/oracle-routine-2026-12-03-desktop`**; (2) recorded in `SCHEDULED_RUNS.md` § Known limits; (3) proposal: no change unless it recurs. A per-box offset alone cannot see an unpushed read; a real fix needs the routine to push its own read (fast-forward only), which changes Contract 1 and is Will's. WALTER 20261202-014 → item 4's "21%" is a thin duplicate 5.3% leg (the original resolved YES 10/05), KB-ORC-188, told BOND.
- **Item 5, READS declaration** (for `PROME/registry/READS.tsv`; sizes left to your `measure.py`):
  - WHOLE at every boot: root `CLAUDE.md`, `AGENTS.md`, `USER.md`, `AGENTS/ORACLE/CLAUDE.md` (explicit when launched outside the desk dir), `AGENTS/ORACLE/SCRATCH.md`, `AGENTS/ORACLE/STATUS.md`, each file in `AGENTS/ORACLE/inbox/` and `inbox/WALTER/` (not `processed/`). `PROME/COMPLETION_SPEC.md` whole on PROME spawns.
  - WHOLE, conditional: `AGENTS/ORACLE/workbook/SCHEMA.tsv` before a KB write; `AGENTS/ORACLE/PREDICTION_MARKET_METRICS.md` for dislocation work.
  - BY SECTION: `AGENTS/VOCABULARIES.tsv` (NETWORK_GROUPS and entity blocks before a KB write); `workbook/VX.tsv` and `workbook/KB.tsv` (rows by ID); `SCHEDULED_RUNS.md`, `MAINTENANCE.md` on demand.
  - THROUGH A SCRIPT: `tools/routine_check.py` (reads `workbook/ROUTINE_RUNS.tsv`, `workbook/ODDS_LOG.tsv`, `workbook/VX.tsv`); `scripts/kalshi.py status`; `scripts/corrections_boot_check.py ORACLE` (reads `AGENTS/WALTER/registry/CORRECTIONS.tsv` and ORACLE's receipts file); `scripts/polymarket.py pull` and `scripts/kalshi.py pull` (read `watchlist.tsv`, `kalshi_watchlist.tsv`, append the odds logs); `tools/disruption_supply_spread.py`.
- **Packets (commit a7cc322136):** HENRY, BOND (figures), TERRY (three findings in the WQ-696 form; NO CARD is an answer), FALCON (event-grade ask), HAWK, BRENT (signal table: Iran shift over 20 points), DAEDALUS.
- **Commits (local, NOT pushed, as you asked):** 88172ed4a7 records · a7cc322136 packets · 4292b5a616 NEXUS_BRIEF fold · this memo (hash in my message to you).
- Stamp-check note on 88172ed4a7: "21:30Z ahead of the clock" is the END of the CLOB query window in the evidence file's header, not a record time.

## COMPLETION — ORACLE — 2026-12-03
STATUS: ✅ DONE
CHANGED: AGENTS/ORACLE/{STATUS,SCRATCH,NEXUS_BRIEF,SCHEDULED_RUNS}.md, workbook/{KB,VX,ODDS_LOG,KALSHI_ODDS_LOG}.tsv, domain/sources/2026-12-03_clob-pause-legs-prices-history.txt, inbox 4 to processed; 7 packets; this memo
RESULT: Pre-payroll read logged at 21:16Z: Fed 12/9 +25 94.0 PM / 95 Kalshi, +50 4.75 / 4, futures +26.4bp; GATE-ORC-12 ALERT HELD (12/02 94.1, 12/03 95.2). Shutdown by 12/12 18.5 / 18 (down 7). Iran pause legs fell 42 and 21 points 12/02 15:30-16:30 ET (VX-ORC-07 Critical, cause not established). Jobs venues lean HOT (~40-44 vs HENRY 25); no Nvidia filing market. KB-ORC-183 to 188.
GAPS: Coverage sweep and combination reviews not run (bounded session); no new prediction registered (reason above); band-scan independent read is PROME's (L1332); Kalshi Nvidia search not certified.
WILL_NEEDS: None.
FOLLOW-UP: Re-spawn ORACLE near 08:30 ET 12/04 for the short pre-print re-read and the post-print gate grade; PROME may delete the desktop backup branch; FALCON's event grade on the launch-site strikes.
