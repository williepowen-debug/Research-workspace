# ORACLE STATUS

**Live dashboard: prediction-market probabilities, divergences, alerts.**
**UPDATED 2026-12-16 11:57 ET (Wed), desktop, PROME-spawned due-row session (prome-20e; Claude Code, Opus 5.5; D:L1680):** the AI-downturn contract RESOLVED YES at 00:33 ET 12/16, and ORACLE's earlier reading of its rule is corrected (alert 0). Bands graded from the 12/15 and 12/16 routine reads. Tables below stay the 11/26 pull except rows marked. Earlier header history: `git log -p -- AGENTS/ORACLE/STATUS.md`.

**OVERALL COLOUR: 🟠 ELEVATED (held by ORACLE 2026-12-16).** Not 🔴: every core-stress market (bank failure, bailout, recession, US default, downgrade) sits below its Watch line, except the any-bank relist at 25.0 on $280 of liquidity (not marked). Not 🟢: BTC under $40K by 12/31 is 60.0 on a deep book (+31.2 in 48h) and a January hike is priced 77.5 / 79. The AI-downturn contract no longer feeds this colour: it has settled. 🔴 returns if a credit or bank leg crosses Alert, or an Iran strike leg moves 20+ toward a strike.

> **Prices here are a LOG, not a live quote.** Never cite this file as the current price; re-pull. Every figure carries platform/date/depth. Thin books (<$5K liq) are flagged ⚠️ and never marked on one print. Kalshi depth proxy = open interest. "PM" = Polymarket.

---

## 🔴 Alerts (read first)

**0. ⚪ AI-DOWNTURN CONTRACT RESOLVED YES, 00:33 ET WED 12/16 (KB-ORC-236); ORACLE'S EARLIER RULE READING CORRECTED (KB-ORC-237).**
- **Rule:** six conditions, any three inside one 90-day window. Stock peak = Nasdaq's highest daily HIGH; comparison = Nasdaq's CLOSE (venue clarification published 11:01 ET 12/11). The five hardware suppliers are ONE condition. A condition counts even if first met before the market opened.
- **Met, all at the Tue 12/15 close (Nasdaq dated rows):** NVDA 119.22 vs 121.685 · SOXX 128.40 vs 131.19 · SMCI 21.09 vs 61.45.
- **Wrong before:** "three of eight"; the 119.62 NVDA line; "if SMCI counts" after 12/11; 12/10 as SOXX's first qualifying close (it was 11/20, 123.40).
- ⛔ **Cite it only as a contract that paid on chip share-price falls. It is not independent confirmation of weaker AI fundamentals.** VX-ORC-06 RETIRED with its instrument; no successor market found.

**0a. 🟠 GRADED READS 12/15 AND 12/16 (KB-ORC-238).**
- **BTC under $40K by 12/31: 60.0** (28.8 on 12/14, 44.45 on 12/15; liq $101.5K): VX-ORC-07 CRITICAL. BTC 42,835 at 11:55 ET 12/16. Cause not established.
- **January hike: PM 77.5 (liq $436.4K) / Kalshi 79 (OI 762.5K)**, 12.5 / 14 above TERRY's 65 line; 80.5 / 80 on 12/14.
- **Iran:** no-strike through 12/15 96.8, through 12/31 46.5, through 1/31/27 27.5. Both 2-week-pause legs RESOLVED YES (12/15 to 12/16, UTC). FALCON owns the event grade.
- **Central banks:** ECB December +25 99.8, BOJ 99.65, Bank of England 77.5 (12/16).

**0-prior-b. 12/14 graded read** (January 80 / 80.5, AI 47.75, Iran no-strike 75.5): KB-ORC-233, 234; full text `git show 164813a1f5:AGENTS/ORACLE/STATUS.md`.

**0-prior. SUN 12/13 CONTEXT: shutdown markets GRADED NO (KB-ORC-231); January 74 / 77.5 (futures 12/11 bar 80); AI downturn 47.85 (KB-ORC-232).** Full text: `git show 22a05b685b:AGENTS/ORACLE/STATUS.md`.

**1. 🟠 JANUARY FOMC (1/26-27/2027) IS THE LIVE FED QUESTION: A HIKE PRICED ABOUT 4 IN 5 ON THE VENUES, ABOUT 87% ON FUTURES (12/14 GRADED, KB-ORC-233).** Kalshi 66 / PM 67.5 / futures 76 at the 12/11 dated read (KB-ORC-227); Sunday context 74 / 77.5 / futures 80 (KB-ORC-232). EFFR 4.14 ruled out drift; the futures-over-venues gap (8.5 to 10 on 12/11, about 2.5 to 6 on Sunday) is premium, frictions or the venues reacting to equities. No gate is encoded on January; a successor gate is a new ask (PROME/Will). Next movers: December jobs 1/08, December CPI mid-January, credit spreads. December history: KB-ORC-143 to 220.

**2. ⚪ AI-DOWNTURN MARKET: SETTLED, see alert 0.** The earlier alert here ("driven by a measured rule crossing", "if SMCI counts", 119.62) is withdrawn (KB-ORC-237).

**3. 🟠 IRAN: NO-STRIKE LEGS UP 12 TO 14 IN 24H (12/11, toward fewer strikes; through 12/15 82.0, through 12/31 53.5, through 1/31/27 25.0; thin $13.8K to $29.1K).** Cause not established; FALCON owns the event. Terms: only strikes on Iran's land or internal waters break a pause, with occurrence and TIMING set by a consensus of the resolution sources; 3-day reporting buffer (KB-ORC-179). FALCON 12/04: no on-record US land strike since 11/17 Qeshm (coverage, not a fact).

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
| 2-week pause begins by 11/30 | PM | 72.0 → **RESOLVED YES 12/16** | — | — | — | KB-ORC-238 |
| Blockade end by 3/31/27 (top) | PM | 52.5 | +2.0 | +3.0 | $122.5K liq | |
| **WTI $110 Nov (v5 supply leg)** | PM | **0.7** | −0.5 | −1.8 | $66.5K liq | ends 11/30, no successor |
| China invade Taiwan <2027 | PM | 1.5 | — | −0.2 | $193.8K liq | |
| China GDP 2026 (top) | PM | 97.2 | −0.1 | −0.2 | $4.6K liq ⚠️ | → ZHAO |
| 10Y / 30Y Nov ladders | PM | — | — | — | all <$3K liq ⚠️ | not marked; end 12/01 |

### Tier 2 — catalyst / theater
| Market | Plat | Now | Δ7d | Depth | Note |
|---|---|---|---|---|---|
| AI bubble burst 2026 | PM | 16.0 → **RESOLVED YES 12/16** | — | — | alert 0; KB-ORC-236 |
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
| AI unwind | contract RESOLVED YES 12/16 on NVDA, SOXX, SMCI closes | BROCK, VULCAN | share prices only; no separate evidence on AI demand, capex or credit | ⚪ KB-ORC-236 |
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
- ⚠️ **12/11: Polymarket CLOB `/prices-history` RETIRED (HTTP 410).** Replacement `data-api.polymarket.com/v2/prices-history?tokenId=&start=&end=` works but refuses spans over 15 days (measured 12/13); `polymarket.py history` is broken until a chunked repair is built (MAINTENANCE.md 2026-12-13 design, owed).
- ✅ **12/13: band-scan 12/05 repair INDEPENDENTLY VERIFIED** (PROME reader 12/11, 0 blocking); residue 1 ('nan' cells) fixed, 21/21 fixtures pass, real-log output unchanged (MAINTENANCE.md 2026-12-13). Retired finalized Kalshi pins KXFED-26DEC-T4.25/T4.00 and KXU3-26NOV-T4.1/T4.2 with resolution records; December U3 roll owed.
- ⚠️ `STATUS.md` read-cap: re-check each closeout (`scripts/read_cap_check.py --agent ORACLE`).

## BOTTOM LINE

Update 12/16: the AI-downturn contract paid YES because Nvidia, the chip ETF and Super Micro closed far enough under their highs on 12/15. It says nothing further about AI demand or credit, and ORACLE's earlier reading of its rule was wrong in four places, now corrected. The live crowd signals are BTC under $40K by year-end at 60 and a January hike at 77.5 to 79. Prior bottom lines: `git log -p -- AGENTS/ORACLE/STATUS.md`.

---

## Cross-agent tensions

1. 🟠 **ORACLE ↔ HENRY: HEN-63 at 70 against a 96 to 98 market on the same letter (12/04).** Information since registration; HENRY owns whether to re-mark (his PREREG moves it on the print class, COLD printed). Payroll classes: the venues leaned HOT; COLD printed; HENRY's prior scored better (KB-ORC-190).
2. 🟠 **ORACLE ↔ BRENT/HAWK/FALCON: Iran strike odds (KB-ORC-219; 12/09; 12/11 the no-strike legs rose 12 to 14, see alert 3).** The no-strike ladder swung back up at the 12/09 read: through 12/15 78.5, through 12/31 51.0, through 1/31/27 34.0 (48h +21.5 / +33.5 / +28.0 on $5K to $8K of flow), the second 20 to 30 point round trip in a week; invasion 3.35, Kalshi WTI >$115 2.3. Cause not established. FALCON's unscored view of 12/07 (about 20% strike by 12/15) now sits near the crowd's 21.5. FALCON owns the event grade; the resolution is the market's. Packets HAWK, BRENT, FALCON (a166f47682).
3. 🟠 **ORACLE ↔ BOND/TERRY: 10Y resolution basis.** The ladder resolves on the Treasury par "10 Yr"; gates key on DGS10. Equivalence unconfirmed since 9/17.
5. ✅ **CLOSED 12/13: ORACLE ↔ HAWK/RED shutdown lapse.** Both venues resolved NO (KB-ORC-231); the venues (8 / 6.1) were closer than HAWK's about 20. Next cliff 3/19 (PM by 3/20 31.5, thin flow): context for HAWK, no tension.
4. 🟠 **ORACLE ↔ RED: recession definitions.** Kalshi GDP-rule vs PM GDP-or-NBER is structural (KB-ORC-099).

---

## Forward catalysts (dated)

| Date | Event | Instrument | Note |
|---|---|---|---|
| by Thu 12/10 | No-strike through-12/7 leg resolves after its 3-day buffer (IRST) | PM 92.0 (12/07, liq $5.9K) | KB-ORC-200 |
| ✅ 12/09 16:41 ET | Nvidia 10-Q (NT 10-Q extension) | FILED, accepted 21:41:29Z 12/09, inside the window (KB-ORC-224) | → VULCAN; done |
| about 12/25 | January WTI ladder lists (re-check $110) | — | VX-ORC-04 lapsed |
| ✅ Wed 12/09 | FOMC December: HIKED 25bp to 4 to 4-1/4, 12-0 | Kalshi H25 settled YES; PM proposed YES | GATE-ORC-12 Critical TRUE; VX-ORC-12 retired (KB-ORC-220) |
| ✅ Thu 12/10 | November CPI (BLS) | printed 3.7; Kalshi finalized 3.7, on the mode (KB-ORC-223) | combo:print-miss-direction: no miss |
| ✅ Fri 12/11 | EFFR for 12/10 vs IORB 4.15 (NY Fed) | printed 4.14: no drift (KB-ORC-227) | → TERRY done |
| ✅ Sat 12/12 | Shutdown-by-12/12 markets | Kalshi NO (settled 15:32Z 12/12) / PM NO (UMA resolved) | graded KB-ORC-231; next cliff 3/19/27, PM by 3/20 31.5 (thin) |
| 2026-12-18 | No-strike through-12/15 leg (96.8 on 12/16) resolves after its 3-day buffer. OWED since 12/15: Kalshi gap-fill quarterly re-check (WQ-305) | KXCREDEFMAX · KXCCDELINQ · KXCCCHGOFF · KXFEDFACILITY | |
| Thu 12/17 – Fri 12/18 | BoJ December decision | PM 99.65 (12/16) | → SAM |
| 2026-12-31 | Bank failure relist, NEH, war/invade, no-strike 12/31, BTC dip ladder resolve | — | F-1 row for the open relist instance |
| Wed 1/27/27 | FOMC January | Kalshi H25 79 / PM 77.5 (12/16) | TERRY rework WQ-870 (packet fb30747242); no gate encoded |
