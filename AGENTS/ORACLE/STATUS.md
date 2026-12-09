# ORACLE STATUS

**Live dashboard: prediction-market probabilities, divergences, alerts.**
**UPDATED 2026-12-08 (Tue) 19:3x ET, desktop `DESKTOP-BC6EF81`, Kalshi SIGNED, live session with Will (Claude Code, Opus 5.5):** the 12/08 read of record is the 10:15 ET routine pull (15:15Z, PM 54 rows, Kalshi 11; c0ceb2aecb), graded in session (3a14771fce); a context pull about 19:25Z followed for Will's movement report. See alert 0; KB-ORC-208 to 215. Tables below stay the 11/26 pull except rows marked. **Prior update 2026-12-07 (Mon) 10:3x ET** (now alert 0-prior); earlier header history: `git log -p -- AGENTS/ORACLE/STATUS.md`.

> **Prices here are a LOG, not a live quote.** Never cite this file as the current price; re-pull. Every figure carries platform/date/depth. Thin books (<$5K liq) are flagged ⚠️ and never marked on one print. Kalshi depth proxy = open interest. "PM" = Polymarket.

---

## 🔴 Alerts (read first)

**0. 🔴 12/08 TUESDAY GATE READ (15:15Z routine = 10:15 ET, first pull of the ET date; graded in session).**
- **Fed 12/9 (ORACLE's dated read, KB-ORC-208):** PM hold 1.35 / +25 **97.75** (liq $1.36M) / +50 0.75; Kalshi `KXFEDDECISION-26DEC` H25 **97** (OI 7.3M) / H0 2 / H26 1; futures ZQZ26 95.93 + EFFR 3.89 (12/07) ⇒ **+25.4bp** (⚠️ Yahoo last trade, not a settlement; ⚠️ size of move, not odds). **GATE-ORC-12 ALERT HELD as of 12/08**; one read left (12/09 10:15 ET). January: PM +25 53.5 / Kalshi H25 54 / futures +17.1bp; at 15:58 ET (context) PM 0.52/0.53, Kalshi 0.55/0.56, "no hike" basket PM 0.452 / Kalshi 0.47. January rules, books and fees went to TERRY for WQ-868 angle A (c0ce14a3bc); no trade view.
- **AI downturn (KB-ORC-209, 214, 215):** PM AI bubble burst **26.3** at the read (liq $30.1K): **back under Watch**. CLOB high 45.95 (12/07 14:40Z, in the Nvidia open hour) was above the >40 line on the CLOB only, never on a read. Context 33.2 at 21:12Z. **The market is a rules bet:** it needs 3 of 8 conditions "within 90 days of" the timeframe; stock legs use a closing price down X% from an unspecified "all-time high". SOXX closed 130.95 against a line of 131.00 (as-traded closing high 218.34): **AMBIGUOUS, leaning MET** (not met only on the dividend-adjusted high, by 3¢). NVDA closed 129.86, 10.24 above its 119.62 line. UMA decides. TERRY packet 66f75da1a9. ⚠️ Polymarket trades endpoint returned HTTP 410, so wallet concentration is unknown.
- **Iran (KB-ORC-210):** four **Critical** 48h moves on CLOB pairs: AI +29.10; no-strike through 12/31 −26.0 (now 35.0); through 12/22 −22.5 (now 59.0); pause by 11/30 +24.4 (now 84.6). Alert class: pause by 12/31 +16.45 (90.85); no-strike 12/15 +15.0 (67.5); 1/31/27 +12.0. Flow on the no-strike legs is small ($2.5K to $8.2K in 48h). Cause not established (no anchor trigger in WALTER's sweep). Packets HAWK, BRENT, FALCON, TERRY, RED (6d37f8e9d9).
- **Shutdown (KB-ORC-211):** Kalshi by 12/12 **29** (OI 1.0M) vs 20 at 12/04; PM by 12/12 30.5, by 12/31 34.5.
- **Crypto (KB-ORC-212):** BTC dip ladder re-pinned: $40K by 12/31 36 to 45 through the day (touch model about 39); $30K 10 (model about 2: a fat-tail premium). Crash priced, no contagion priced (MSTR bankruptcy, stablecoin legs flat). **No desk owns crypto price stress: Will's decision, WQ-864** (PROME recommends a bounded LIQUID session). TERRY: NO CARD on the BTC price leg.
- **Other 12/08:** 2027 recession pinned (Kalshi `KXRECSSNBER-27` 27 / PM 32.5; PM's rule is wider: KB-ORC-213). Recession 2026 line refreshed to RED's 2 to 8% span (KB-RED-092). HENRY answered: Kalshi November CPI settles on the BLS one-decimal NSA all-items 12-month change; ">3.7" needs a published 3.8 or higher (60f70a19c1). **WQ-859 A installed** (801a7caae6): the routine pushes its own commit only when it is the single commit ahead. Will's movement report: `analysis/2026-12-08_prediction-market-movement-report.md` (8558730eeb).

**0-prior. 12/07 MONDAY GATE READ (15:25Z live; O3 read of record is the laptop's 15:15Z rows).** Fed PM +25 97.15 / Kalshi 97 / +25.4bp, held; AI bubble 34.3 (Watch touched); no-strike ladder pinned 59.0 / 29.5 / 21.0; through-12/3 leg disputed at UMA. KB-ORC-199 to 207. Full text: `git show 40f859de3a:AGENTS/ORACLE/STATUS.md`.

**1. 🟠 DECEMBER FOMC (12/8–12/9): A QUARTER-POINT HIKE IS PRICED AT 97; HALF-POINT TAIL UNDER 2.** ORACLE owns this figure (WQ-671 A); current read in alert 0. **HENRY's HEN-63 (70%, registered 11/06) has the same letter as Kalshi above-4.00 (98 at 12/04):** the gap is information since registration, not a definition difference. Remaining gate read 12/09 10:15 ET (12/08 read 97.75, held); Critical = a hike in the 12/9 statement; the row retires at the decision. History: KB-ORC-143, 163, 167, 173, 178, 183, 189.

**2. 🟠 AI-DOWNTURN MARKET: A RULES BET (12/08).** PM "AI bubble burst in 2026?" 26.3 at the 12/08 read (liq $30.1K), after a CLOB high of 45.95 on 12/07. Follows Nvidia news, has not led it (n=5). Whether it pays turns on how the resolver reads "all-time high" and "within 90 days" (KB-ORC-214, 215). VX-ORC-06: >30 Watch, >40 Alert → BROCK.

**3. 🔴 IRAN: SEE ALERT 0.** Terms: only strikes on Iran's land or internal waters break a pause, with occurrence and TIMING set by a consensus of the resolution sources; 3-day reporting buffer (KB-ORC-179). FALCON 12/04: no on-record US land strike since 11/17 Qeshm (coverage, not a fact).

**4. 🟡 OIL SUPPLY LEG ENDED (12/01).** No $110 December market; VX-ORC-04 LAPSED, option A (PROME C3 12/01; Will may undo). Relist check answered 12/07: no December $110 market (KB-ORC-201); next look at the January ladder from about 12/25. Kalshi WTI max above $115 by 12/31 **3.9** (OI 970.0K, 12/07) is context only.

**5. 🟠 BANK FAILURE: ANY-BANK 2026 MARKET RESOLVED YES (United Fidelity Bank, 11/27).** Relist by 12/31 32.5 on $168 liq ⚠️ (not marked). F-1 Brier 0.224 (n=6). KB-ORC-162.

**6. 🟡 BOJ DECEMBER (12/18): PM 98.5 (12/07, liq $12.6K), thin flow.** Deep read is OIS (SAM's). KB-ORC-181.
---

## Signal Dashboard — 2026-11-26T16:40Z (Thanksgiving, context pull)

### Tier 1 — direct thesis relevance
| Market | Plat | Now | Δ1d | Δ7d | Depth | Note |
|---|---|---|---|---|---|---|
| Fed: HIKE 25 at Dec mtg | PM | **93.5** | +2.0 | +2.0 | $993.2K liq | VX-ORC-12 trigger leg |
| Fed: NO change at Dec mtg | PM | 3.5 | −2.1 | +1.1 | $468.1K liq | |
| Fed: HIKE 50+ at Dec mtg | PM | 2.2 | −0.1 | −3.9 | $471.5K liq | |
| Fed ≥1 more hike by Dec (`>4.00`) | Kalshi | 96 | 0 | — | OI 206.1K | 1¢ book |
| Fed 2 more by Dec (`>4.25`) | Kalshi | 4 | +1 | — | OI 179.5K | 1¢ book |
| Fed: ANOTHER hike 2026 | PM | 95.3 | +1.0 | −2.2 | $69.6K liq | |
| Fed hike count (top leg) | PM | 92.5 | +1.0 | +0.5 | $23.3K liq | |
| End-2026 funds rate (top leg) | PM | 92.8 | +1.6 | +3.0 | $7.3K liq | |
| Fed: NO cuts 2026 | PM | 98.2 | −0.2 | −0.1 | $138.8K liq | carries little information |
| US recession 2026 (GDP or NBER) | PM | 2.8 | −0.3 | +0.4 | $61.8K liq | ≠ Kalshi definition (KB-ORC-099) |
| Recession 2025-26 (GDP rule) | Kalshi | 3.0 | 0 | — | OI 902.4K | |
| US inflation >5% 2026 | PM | 2.7 | +0.1 | −1.8 | $12.0K liq | |
| Nov U3 `>4.1%` / `>4.2%` | Kalshi | 52 (⚠mid 50) / 16 | +8 / +5 | — | OI 2.5K / 49.2K | prints 12/04 |
| US credit downgrade 2026 | Kalshi | 2.3 | 0 | — | OI 33.3K | |
| US bank failure by 12/31 (any) | PM | 48.5 → **RESOLVED YES** | — | — | $2.8K liq ⚠️ | United Fidelity 11/27; relist 30.0 (11/29, $1.3K ⚠️) |
| Which banks fail EOY (top) | PM | 3.0 | +2.0 | +0.6 | $508 liq ⚠️ | |
| Major bank bailout <2027 | PM | 3.6 | −0.1 | −0.3 | $1.2K liq ⚠️ | |
| Hormuz traffic normal by 11/30 | PM | 0.2 | — | −0.2 | $131.6K liq | resolves 11/30 |
| Hormuz traffic normal by 12/31 | PM | 2.8 | — | −0.7 | $249.8K liq | PortWatch PRINT |
| 2-week pause begins by 11/30 | PM | **72.0** | −1.5 | +26.5 | $51.3K liq | resolves ~12/1 |
| Blockade end by 3/31/27 (top) | PM | 52.5 | +2.0 | +3.0 | $122.5K liq | |
| **WTI $110 Nov (v5 supply leg)** | PM | **0.7** | −0.5 | −1.8 | $66.5K liq | ends 11/30, no successor |
| China invade Taiwan <2027 | PM | 1.5 | — | −0.2 | $193.8K liq | |
| China GDP 2026 (top) | PM | 97.2 | −0.1 | −0.2 | $4.6K liq ⚠️ | → ZHAO |
| 10Y / 30Y Nov ladders | PM | — | — | — | all <$3K liq ⚠️ | not marked; end 12/01 |

### Tier 2 — catalyst / theater
| Market | Plat | Now | Δ7d | Depth | Note |
|---|---|---|---|---|---|
| AI bubble burst 2026 | PM | **16.0** | +8.1 | $26.8K liq | Δ1d −18.9; alert 2 |
| US invade Iran <2027 | PM | 5.5 | −2.0 | $251.3K liq | |
| Iranian regime fall <2027 | PM | 2.1 | −0.6 | $367.3K liq | |
| US declares war on Iran | PM | 1.8 | +0.2 | $92.9K liq | |
| Iran ends enrichment by 12/31 | PM | 2.7 | +0.2 | $57.6K liq | |
| US–Iran deal 2026 (top component) | PM | 5.5 | — | $26.6K liq | |
| US–Iran senior meeting by 12/31 (11/29) | PM | 13.5 | −3.0 | $29.1K liq | re-pinned 11/26 from the drained by-date leg |
| Bab el-Mandeb closed (top) | PM | 3.9 | −1.6 | $78.0K liq | |
| Hormuz avg daily end-Nov (top) | PM | 94.0 | +7.5 | $2.9K liq ⚠️ | |
| Hormuz any-day by 11/30 (top) | PM | 6.0 | −3.5 | $1.2K liq ⚠️ | |
| Hormuz weekly (wk of 11/23, 11/29) | PM | 4.5 | −39.5 | $174 liq ⚠️ | rolled 11/26; ends 11/30 |
| Brent >$95.99 / >$97.99 @ 11/30 | Kalshi | 13 / 9 | — | OI 7.4K / 11.9K | day after OPEC+ |
| OPEC: another exit 2026 | PM | 5.5 | +1.1 | $1.1K liq ⚠️ | |
| BOJ Dec: hike 25bp | PM | 78.0 → **87.5 (11/30 04:02Z)** | +1.5 | $7.9K liq | after Ueda's Nagoya text; Kalshi H25 89 (OI 14.7K); tiny flow; KB-ORC-170 → SAM |
| Russia–Ukraine ceasefire by 12/31 | PM | 8.5 | −1.0 | $77.6K liq | |
| Venezuela: Delcy out by 12/31 | PM | 4.4 | +0.1 | $16.5K liq | |
| Clarity Act signed 2026 | PM | 0.5 | −1.1 | $170.0K liq | |
| MicroStrategy bankruptcy <2027 | PM | 2.5 | +0.1 | $19.1K liq | |
| US debt default <2027 | PM | 0.6 | −0.1 | $6.6K liq | |
| Corporate bankruptcies >750 | Kalshi | 69 (⚠mid 75.5) | — | OI 6.0K, 5¢ book | |

### Tier 3 — sentiment
| Market | Plat | Now | Δ7d | Note |
|---|---|---|---|---|
| Nothing Ever Happens 2026 | PM | 92.5 | — | 13 extreme events; full rules PDF read 11/26 (KB-ORC-150); not a complacency gauge |
| Best asset 2026 (top = S&P) | PM | 94.5 | +1.0 | $16.4K liq |
| FL Cat-4 / Cat-5 by 2027 | PM | 2.1 / 1.2 | −1.4 / −0.7 | ⚠️ $3.4K / $2.9K liq |

**Derived series (`DISRUPTION_SUPPLY_SPREAD.tsv`, regime v5-nov26-icewti110):** +87.0 (11/13) · +92.6 · +92.65 · +92.8 · +94.1 · +94.25 (11/20) · +95.2 · +96.15 (11/25) · +96.6 (11/26, holiday). Widening = the oil leg falling, not disruption rising. The segment ends 11/30.

---

## Convergence Matrix (2026-11-26T16:40Z)

| Axis | Crowd says | Our thesis | Gap | State |
|---|---|---|---|---|
| Fed path | Dec hold 3.5 / +25 93.5 / +50 2.2 (PM); Kalshi 4 / 92 / 4; futures +24.7bp (⚠️ Yahoo, ⚠️ size not odds) | ORACLE owns the priced path (WQ-671 A); HENRY's HEN-63 at 70 | 26 points, same letter; stale fleet row, not a market error | 🟠 KB-ORC-143 |
| Iran | pause by 11/30 72; invade 5.5; war 1.8 | HAWK owns; FALCON grades events | crowd separates Gulf violence from US strikes on Iran | 🟠 KB-ORC-145 |
| Oil: premium vs shortage | WTI $110 Nov 0.7; Hormuz disruption ~97 | premium ≠ shortage | spread +96.6: disruption priced, supply loss not | 🟡 |
| AI unwind | AI bubble burst 16.0 after 39.6 / 55–70 / 35.4 swings | BROCK, VULCAN | thin, news-following; not a crowd view | 🟠 KB-ORC-144 |
| Bank failure | 12/31 market RESOLVED YES (United Fidelity 11/27); relist 30.0 (⚠️ $1.3K) | REGINALD | crowd priced 49 before the failure; F-1 n=6, still one-way under-pricing | 🟠 KB-ORC-162 |
| Recession 2026 | PM 1.9 / Kalshi 1.0 (12/08 context pull) | RED 2–8% (NBER-dated, re-derived 12/08, KB-RED-092) | structural definitions; crowd inside RED's span | 🟢 |
| Rates (10Y) | Nov rungs thin | BOND/TERRY own | par==DGS10 unconfirmed | 🟡 |
| Tail sentiment | NEH 92.5; S&P best asset 94.5 | — | — | 🟡 |

---

## Maintenance flags

*Structural detail → `MAINTENANCE.md`; findings → `workbook/KB.tsv` (KB-ORC-143 to 151, 11/26).*

- ⏳ **Rolls owed (re-search Wed 12/2):** Kalshi Brent December (not listed) · 10Y/30Y December ladders and Hormuz December legs (not listed 12/01; November's listed 11/03). ✅ **December WTI $110 settled 12/01:** still not listed 12/01 19:2xZ, so VX-ORC-04 went UNKNOWN and then LAPSED, option A (PROME class C3, 12/01; Will may undo); re-check for a listing by 12/8 (KB-ORC-160, 180; Kalshi $115 settle-max pinned as context). ✅ **Rolled 11/26:** senior meeting → 12/31 market (17.5) · pause 12/31 leg added (85.5) · blockade end 12/31 leg added (13.8) · Hormuz normal 1/31/27 and 6/30/27 added · Hormuz weekly → week of 11/23 (thin) · January 2027 FOMC pinned on both venues (KB-ORC-152, 154).
- ✅ **October CPI pin retired 11/26:** resolved 3.7% 11/20 22:41Z on its fallback rule (KB-ORC-151).
- ✅ **NEH full-rules PDF read 11/26** (KB-ORC-150). ✅ **F-1 Brier built 11/26** (`workbook/F1_BRIER.tsv`).
- ✅ **Band scan repaired 12/01** (commit 327035ec7f; PROME independent read 11/30 + DAEDALUS residue): gaps with no 48h log pair print UNKNOWN; `Updated` read as UTC; leg or end-date changes are not differenced; CANNOT-EVALUATE/UNKNOWN counted apart from touches; 13 fixtures ALL PASS. PROME's independent re-read is registered (DOCKET L1332) but NOT yet done (desktop short of memory, as of 12/01 18:41 ET): until it returns, the repair is implemented and tested by ORACLE only. ✅ **Spread tool refuses an ended supply leg** (same commit), and since 4a5a136d4d a `SERIES_ENDED` switch makes it print SERIES ENDED and write no row, so the routine logs OK, not PARTIAL (MAINTENANCE.md). ✅ Retired 12/01: 10Y/30Y November ladders, Hormuz weekly, WTI $110 November, Kalshi Brent 11/30 rungs (resolution records in the watchlists).
- ✅ **Boot check prints band touches** (`tools/routine_check.py`, 11/26; read-only). DAEDALUS reviewed it 11/29; findings 1-3 fixed that night (the summary names its ODDS_LOG-only perimeter, so 0 is not a clean VX-ORC-07 state; opposite-sign pairs inside an episode now print; 2027 dates print CANNOT-EVALUATE until the 2027 holidays are added). ⚠️ **The routine still pulls and never grades.** Reads 11/13 to 11/25 were graded only on 11/26, and the 11/27 read only on 11/29; the Iran −23.0 pair (11/16 → 11/18) and the AI +31.8 pair (11/19 → 11/20) were Critical when they happened and nobody saw them. WQ-599 (daily-grading owner) is still unowned: open by Will's WQ-599 C ruling of 11/06 (`PROME/WILL_QUEUE.md` row 599, "Unowned items stay open: ORACLE's launcher and alert reader"); assigning an owner is Will's and PROME's, not ORACLE's (reader-sweep row 3, 11/29: not a defect at ORACLE).
- ⚠️ **11/24 not read:** the laptop was awake, all five slots failed on a network outage (`Could not resolve host: github.com`), not sleep (`SCHEDULED_RUNS.md`).
- ✅ **Coverage sweep run 11/26** (KB-ORC-153); nominations to HAWK, BRENT, VULCAN; next due 12/03. Russian diesel nomination: never actually sent on 11/04; sent 11/26 to BRENT and OSPREY (KB-ORC-161). Kalshi November CPI rungs 3.6 and 3.7 pinned 11/26 (mode 3.7, prints 12/10; KB-ORC-159). Nvidia successor markets resolved after Huang's 11/23 reinstatement: nothing to pin (KB-ORC-155).
- ⚠️ **Kalshi lane is per-box:** laptop = UNSIGNED (public data only); signed lane is desktop-only.
- ✅ **Hormuz 0-ships closure `⛔` is a false flag:** context column only (diagnosed 8/27).
- ⚠️ **Kalshi `pull` has no double-log guard** and logs FINALIZED markets' last trades as `yes_prob`. Never `pull --log --force` to log new pins.
- ✅ **`TRADE.md` regenerated 11/26** from `TRADE_MARKS.tsv` (624 rows).
- ✅ **12/07:** coverage sweep run (KB-ORC-202; next 12/14); December re-searches done, nothing listed (KB-ORC-201); 10Y re-pinned to the 5.4% rung; no-strike ladder pinned (12/15, 12/31, 1/31/27). VX `Updated` cells for 06/07 had prose from 12/05 that crashed the boot band scan (`Invalid isoformat`); restored to stamps 12/07, scan runs. Routine skipped 12/07 10:15 ET (behind + dirty shared tree, limit (b)); the session took the read.
- ⏳ **12/03 roll-watch (superseded 12/07 for the 10Y and coverage items):** December Fed legs resolve 12/9 (January pinned 11/26); the 10Y ladder event pin surfaces a thin duplicate 5.3% leg as its top (KB-ORC-188): re-pin to the 5.4% market; Hormuz November legs (⏮stale-date) still pull, retire on close. Coverage sweep due (last 11/26): not run 12/03 (bounded session).
- ⚠️ **Band-scan repair (327035ec7f): IMPLEMENTED and TESTED by ORACLE only.** Fixtures re-run 12/03: 13 ALL PASS. The independent re-read is PROME's (DOCKET L1332, due 12/04), not done as of 12/03.
- ⚠️ **Two-box collision 12/03 10:15 ET** (first live case of limit (a), `SCHEDULED_RUNS.md`): desktop rows not kept; PROME may delete `backup/oracle-routine-2026-12-03-desktop`.
- ✅ **12/08:** WQ-859 A installed (801a7caae6; the routine pushes its own single commit, never forced). ⚠️ **Laptop crontab move to minute 45 is OWED at the next laptop session** (`SCHEDULED_RUNS.md`). BTC $40K/$30K legs and Kalshi 2027 recession pinned (6d1432b187). Coverage sweep run 12/08 (next 12/15).
- ⚠️ `STATUS.md` read-cap: re-check each closeout (`scripts/read_cap_check.py --agent ORACLE`).

## BOTTOM LINE

Update 12/08 (Tuesday gate read, plus Will's sweep and movement report): the December hike is fully priced (PM 97.75, Kalshi 97, futures +25.4bp); GATE-ORC-12 holds ALERT with one read left; January is a coin flip (53.5 to 56). The pattern across venues: a crash is priced in AI and crypto (AI downturn 26 to 33, BTC to $40K about 40), no credit accident is priced, and no Fed rescue is priced. The AI-downturn market is a bet on how its rules are read: the chip fund sits on its 40% line within cents. Iran strike odds round-tripped 20 to 26 points in 48 hours on small flow. Crypto price stress has no owning desk (WQ-864, Will's). Prior bottom lines: `git log -p -- AGENTS/ORACLE/STATUS.md`.

---

## Cross-agent tensions

1. 🟠 **ORACLE ↔ HENRY: HEN-63 at 70 against a 96 to 98 market on the same letter (12/04).** Information since registration; HENRY owns whether to re-mark (his PREREG moves it on the print class, COLD printed). Payroll classes: the venues leaned HOT; COLD printed; HENRY's prior scored better (KB-ORC-190).
2. 🔴 **ORACLE ↔ BRENT/HAWK/FALCON: Iran strike odds (KB-ORC-200, 203, 210; 12/08).** The no-strike ladder prices a US strike on Iran's land at about 32.5 by 12/15 and 65 by 12/31 at the 12/08 read (41 / 70 on 12/07, after a 20 to 26 point round trip on small flow), while invasion sits at 4.05 and the oil tail at 3.9 (Kalshi WTI >$115): violence priced, escalation and supply loss not. Pause legs swung about 50 points down and back 12/04 to 12/07. The through-12/3 leg is DISPUTED at UMA. **FALCON's unscored view: about 20% by 12/15 against the crowd's about 41%** (21pp; CENTCOM 12/06: the F-16 was friendly fire; no land strike found 12/04-12/07); routed RED (KB-ORC-207). FALCON owns the event grade; the resolution is the market's.
3. 🟠 **ORACLE ↔ BOND/TERRY: 10Y resolution basis.** The ladder resolves on the Treasury par "10 Yr"; gates key on DGS10. Equivalence unconfirmed since 9/17.
4. 🟠 **ORACLE ↔ RED: recession definitions.** Kalshi GDP-rule vs PM GDP-or-NBER is structural (KB-ORC-099).

---

## Forward catalysts (dated)

| Date | Event | Instrument | Note |
|---|---|---|---|
| open | By-11/30 pause leg unresolved (buffer passed; KB-ORC-179); through-12/3 no-strike leg DISPUTED at UMA | PM 77.1 / 97.2 (12/07) | FALCON grades the event; the dispute shows how the resolver treats the early-December reports |
| by Thu 12/10 | No-strike through-12/7 leg resolves after its 3-day buffer (IRST) | PM 92.0 (12/07, liq $5.9K) | KB-ORC-200 |
| by Wed 12/09 | Nvidia 10-Q (NT 10-Q extension) | PM by-12/9 66.5, $1.3K liq ⚠️ | → VULCAN; EDGAR is the truth |
| about 12/25 | January WTI ladder lists (re-check $110) | — | VX-ORC-04 lapsed |
| Wed 12/09 | FOMC December (read 10:15 ET; statement 14:00 ET, with projections) | PM 1.35 / 97.75 / 0.75; Kalshi 2 / 97 / 1 (12/08 15:15Z) | VX-ORC-12 Critical = a hike; retires |
| Thu 12/10 | November CPI (BLS) | Kalshi `KXCPIYOY-26NOV` >3.6 65 / >3.7 21 (12/07) | combo:print-miss-direction; → HENRY |
| Fri 12/11 – Sat 12/12 | Federal funding ends 12/11; lapse test 10:00 ET 12/12 (Kalshi) | PM 30.5 / Kalshi 29 (12/08) | → LABOR, HENRY, BOND |
| 2026-12-14 | Weekly coverage sweep (last 12/07) | `polymarket.py coverage` | |
| 2026-12-15 | No-strike through-12/15 leg date; Kalshi gap-fill quarterly re-check (WQ-305) | KXCREDEFMAX · KXCCDELINQ · KXCCCHGOFF · KXFEDFACILITY | |
| Thu 12/17 – Fri 12/18 | BoJ December decision | PM 95.9 (12/03) | → SAM |
| 2026-12-31 | Bank failure relist, AI downturn, NEH, war/invade, pause by 12/31 legs, BTC dip ladder resolve | — | F-1 row for the open relist instance; AI downturn resolves on its rules reading (KB-ORC-214) |
| Wed 1/27/27 | FOMC January | PM +25 53.5; Kalshi H25 54 (12/08) | TERRY has the rules and books (c0ce14a3bc) |
