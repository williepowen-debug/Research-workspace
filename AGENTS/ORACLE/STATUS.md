# ORACLE STATUS

**Live dashboard: prediction-market probabilities, divergences, alerts.**
**UPDATED 2026-12-05 (Sat) 22:1x ET, desktop `DESKTOP-BC6EF81`, Kalshi SIGNED, catch-up spawn from PROME prome-ba (Claude Code, Opus 5.5):** weekend CONTEXT pull 12/06 03:00Z (PM 51 rows, Kalshi 11); no gate read (weekend). See alert 0; KB-ORC-194 to 198. Tables below stay the 11/26 pull except rows marked. **Prior update 2026-12-04 (Fri) 13:4x ET** (post-payroll read, now alert 0-prior); earlier header history: `git log -p -- AGENTS/ORACLE/STATUS.md`.

> **Prices here are a LOG, not a live quote.** Never cite this file as the current price; re-pull. Every figure carries platform/date/depth. Thin books (<$5K liq) are flagged ⚠️ and never marked on one print. Kalshi depth proxy = open interest. "PM" = Polymarket.

---

## 🔴 Alerts (read first)

**0. 🔴 12/05 SATURDAY CATCH-UP (context pull 12/06 03:00Z = Sat 22:00 ET; weekend books thin, nothing here is a gate read).**
- **Fed 12/9 (ORACLE's dated read, KB-ORC-194):** PM hold 1.5 / +25 **96.7** (liq $1.3M) / +50 1.1; Kalshi `KXFEDDECISION-26DEC` H0 3 / **H25 97** (OI 5.7M) / H26 1. Futures ZQZ26 95.93 (Fri last trade) + EFFR 3.89 (12/03) ⇒ **+25.4bp**, unchanged (⚠️ Yahoo last trade, not a settlement; ⚠️ size of move, not odds). January PM +25 53.5 (55.0), Kalshi 56 (58), futures +16.6bp. Next gate read Mon 12/07 routine row.
- **AI downturn (KB-ORC-195):** PM AI bubble burst **30.9** (liq $32.0K) from 22.0 at 12/04 18:39Z; CLOB 12.45 → peak 34.8 (12/05 06:20Z) = +22.35 in 48h (VX-ORC-07 Critical band); above VX-ORC-06 Watch (>30) on a context read only. Cause INFERRED: Nvidia NT 10-Q (12/04 16:45 ET, export-control review). PM 10-Q-by-12/9 leg 66.5 on $1.3K liq (not a mark). Kalshi Huang out by 12/31 15 (−6).
- **Iran (KB-ORC-196):** new PM ladder "US x Iran effective ceasefire continues through …" (no US strike on Iran's land): through 12/7 **73.0**, 12/15 **42.0**, 12/31 **19.0** ⇒ P(strike) about 27 / 58 / 81. Pause by 11/30 **50.9** (CLOB 76.45 → 26.45 → 50.9 Saturday; thin), by 12/31 75.6. After the US F-16 loss near Hormuz 12/4 (cause disputed). No qualifying strike established since 11/30 (through-12/3 leg 94.3). FALCON owns the event grade.
- **Saudi (KB-ORC-197):** no production or Ghawar market. East-West pipeline military action by 12/31 24.5 (from 41.5 on 12/04; thin).
- **BOJ / yen (KB-ORC-198):** BOJ hike 12/18 PM 95.9, Kalshi 97. No market on a Tokyo yen operation (Kalshi KXJPYINT 0 open events; PM US-announcement market $29 volume).
- Band-scan repair 12/05: a market pin with a blank volume now tags its pairs (MAINTENANCE.md). Packets 12/05: TERRY, PROME memo.

**0-prior. 🔴 12/04 POST-PAYROLL READ (print 08:30 ET: payrolls −6K, U-3 4.0; gate 15:15Z; live 18:39Z).**
- **Fed 12/9 (ORACLE's dated read, KB-ORC-189):** at the print the PM +25 leg went 92.80 → 96.45 in six minutes while +50 fell 5.70 → 1.90: **total hike odds stayed about 98; the cold print removed the half-point tail, not the hike.** Now PM hold 1.65 / +25 **96.0** (bid 96.0 / ask 96.1, liq $245.5K) / +50 **2.15**; Kalshi `KXFEDDECISION-26DEC` 3 / **96** / 2 (OI 5.3M on H25). Futures `ZQZ26` 95.93, EFFR 3.89 (12/03) ⇒ **+25.4bp** (+27.1bp pre-print) (⚠️ Yahoo last trade, not a settlement; ⚠️ a size of move, not odds). Gate reads 12/03 95.2, 12/04 **96.45**, both QUALIFIED ⇒ **GATE-ORC-12 ALERT HELD as of 12/04**. January: PM +25 **55.0** (61.5 pre-print), Kalshi 58 (62), futures +17.1bp (+18.9).
- **Jobs lean graded (KB-ORC-190):** venues leaned HOT (about 40–44) and the print was COLD on HENRY's classes (payrolls ≤ +25K). Kalshi priced payrolls at or below zero about 7 just before the print. HENRY's 25/50/25 beat the venue lean (Brier 0.875 vs 0.985). U-3 4.0 was the venues' second bin (about 33–36).
- **Iran (KB-ORC-192):** pause by 11/30 **63.45** (liq $18.1K; low 43.85 on 12/02), by 12/31 **80.75** (liq $55.8K). FALCON 12/04: the NYT strikes are on land by description but undated, anonymous and disputed by the Pentagon; **cause of the 12/02 fall still not established.** Not resolved at 18:41Z (earliest YES about 15:29 ET today).
- **AI downturn + Nvidia (KB-ORC-193):** AI bubble burst **22.0** (+13.2 in 48h CLOB, liq $30.6K; VX-ORC-07 Alert); Huang out by 3/31/27 31.5 (+16). A PM 10-Q filing-date market opened 15:29Z today but holds under $120 a leg: not a mark.
- **Shutdown (KB-ORC-191):** by 12/12 Kalshi **20** (OI 621.3K) / PM **19.5**; by 12/31 PM 22.5 (−5).
- Packets 12/04: TERRY, BOND, HENRY, VULCAN, BROCK, PROME memo.

**1. 🟠 DECEMBER FOMC (12/8–12/9): A QUARTER-POINT HIKE IS PRICED AT 96; HALF-POINT TAIL 2.** ORACLE owns this figure (WQ-671 A); current read in alert 0. **HENRY's HEN-63 (70%, registered 11/06) has the same letter as Kalshi above-4.00 (98 at 12/04):** the gap is information since registration, not a definition difference. Remaining gate reads 12/07, 12/08, 12/09 10:15 ET; Critical = a hike in the 12/9 statement; the row retires at the decision. History: KB-ORC-143, 163, 167, 173, 178, 183, 189.

**2. 🟠 AI-DOWNTURN MARKET: +13 IN 48H ON THE NVIDIA FILING DAY.** PM "AI bubble burst in 2026?" **22.0** (12/04 18:39Z, liq $30.6K), from 11.75 at 00:10Z. Earlier swings (11/19–11/26) followed equity moves rather than leading them. Cause INFERRED (10-Q delay reports). VX-ORC-06 under Watch; VX-ORC-07 Alert. KB-ORC-144, 193.

**3. 🔴 IRAN: SEE ALERT 0.** Terms: only strikes on Iran's land or internal waters break a pause, with occurrence and TIMING set by a consensus of the resolution sources; 3-day reporting buffer (KB-ORC-179). FALCON 12/04: no on-record US land strike since 11/17 Qeshm (coverage, not a fact).

**4. 🟡 OIL SUPPLY LEG ENDED (12/01).** No $110 December market; VX-ORC-04 LAPSED, option A (PROME C3 12/01; Will may undo). Re-check for a listing by 12/8. Kalshi WTI settle above $115 by 12/31 **3.4** (OI 967.1K) is context only.

**5. 🟠 BANK FAILURE: ANY-BANK 2026 MARKET RESOLVED YES (United Fidelity Bank, 11/27).** Relist by 12/31 32.5 on $168 liq ⚠️ (not marked). F-1 Brier 0.224 (n=6). KB-ORC-162.

**6. 🟡 BOJ DECEMBER (12/18): PM 95.9 (liq $25.1K), thin flow.** Deep read is OIS (SAM's). KB-ORC-181.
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
| Recession 2026 | PM 2.8 / Kalshi 3.0 | RED 4–12% (NBER-dated) | structural definitions | 🟡 |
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
- ⏳ **12/03 roll-watch:** December Fed legs resolve 12/9 (January pinned 11/26); the 10Y ladder event pin surfaces a thin duplicate 5.3% leg as its top (KB-ORC-188): re-pin to the 5.4% market; Hormuz November legs (⏮stale-date) still pull, retire on close. Coverage sweep due (last 11/26): not run 12/03 (bounded session).
- ⚠️ **Band-scan repair (327035ec7f): IMPLEMENTED and TESTED by ORACLE only.** Fixtures re-run 12/03: 13 ALL PASS. The independent re-read is PROME's (DOCKET L1332, due 12/04), not done as of 12/03.
- ⚠️ **Two-box collision 12/03 10:15 ET** (first live case of limit (a), `SCHEDULED_RUNS.md`): desktop rows not kept; PROME may delete `backup/oracle-routine-2026-12-03-desktop`.
- ⚠️ `STATUS.md` read-cap: re-check each closeout (`scripts/read_cap_check.py --agent ORACLE`).

## BOTTOM LINE

Update 12/04 (post-payroll): the cold jobs print (payrolls −6K) did not shake the December hike; it took the half-point tail out (PM +50 5.7 → 1.9 at the print) and pushed the +25 leg to 96, so total hike odds stayed about 98 and GATE-ORC-12 holds ALERT. January fell about 5 to 7 points (PM 55, Kalshi 58). The venues' hot lean on payrolls missed; HENRY's prior scored better. Iran's pause legs recovered part of the 12/02 break (by 11/30 63); FALCON's answer narrows but does not establish the cause. The AI-downturn market jumped 13 points on the Nvidia filing-delay day. Shutdown odds about 20, little changed. Tradeability packet to TERRY (12/04). Prior bottom lines: `git log -p -- AGENTS/ORACLE/STATUS.md`.

---

## Cross-agent tensions

1. 🟠 **ORACLE ↔ HENRY: HEN-63 at 70 against a 96 to 98 market on the same letter (12/04).** Information since registration; HENRY owns whether to re-mark (his PREREG moves it on the print class, COLD printed). Payroll classes: the venues leaned HOT; COLD printed; HENRY's prior scored better (KB-ORC-190).
2. 🔴 **ORACLE ↔ BRENT/HAWK/FALCON: Iran strike odds (KB-ORC-196, 12/05).** The new no-strike ladder prices a US strike on Iran's land at about 27 by 12/7 and about 81 by 12/31, while invasion sits at 3.6: violence priced, escalation not. Pause legs swung 76 → 26 → 51 on thin Saturday books after the F-16 loss. FALCON owns the event grade; the resolution is the market's.
3. 🟠 **ORACLE ↔ BOND/TERRY: 10Y resolution basis.** The ladder resolves on the Treasury par "10 Yr"; gates key on DGS10. Equivalence unconfirmed since 9/17.
4. 🟠 **ORACLE ↔ RED: recession definitions.** Kalshi GDP-rule vs PM GDP-or-NBER is structural (KB-ORC-099).

---

## Forward catalysts (dated)

| Date | Event | Instrument | Note |
|---|---|---|---|
| open | By-11/30 pause leg unresolved (buffer passed; KB-ORC-179) | PM 50.9 (12/06 03:00Z, thin) | FALCON grades the event |
| Mon 12/07 – Tue 12/08 | Ceasefire-through-12/7 leg resolves after its 3-day buffer (by 12/10 IRST) | PM 73.0 (12/06 03:00Z) | KB-ORC-196 |
| by Wed 12/09 | Nvidia 10-Q (NT 10-Q extension) | PM by-12/9 66.5, $1.3K liq ⚠️ | → VULCAN; EDGAR is the truth |
| Mon 12/07 13:00 ET · Tue 12/08 13:00 ET | 3Y note auction · 10Y reopening (BOND's calendar) | — | only scheduled US rates events before the decision; Fed blackout since 11/28 |
| Mon 12/07 – Tue 12/08 | Gate reads; shutdown re-read week | all pins | — |
| by Tue 12/08 | Re-check a December/January $110 oil listing (KB-ORC-180) | — | VX-ORC-04 lapsed |
| Wed 12/09 | FOMC December (statement 14:00 ET, with projections) | PM 1.5 / 96.7 / 1.1; Kalshi 3 / 97 / 1 (12/06 03:00Z, weekend) | VX-ORC-12 Critical = a hike; retires |
| Thu 12/10 | November CPI (BLS) | Kalshi `KXCPIYOY-26NOV` >3.6 68 / >3.7 24 (12/04) | combo:print-miss-direction; → HENRY |
| Fri 12/11 – Sat 12/12 | Federal funding ends 12/11; lapse test 10:00 ET 12/12 (Kalshi) | PM 19.5 / Kalshi 20 (12/04) | → LABOR, HENRY, BOND |
| 2026-12-15 | Kalshi gap-fill quarterly re-check (WQ-305) | KXCREDEFMAX · KXCCDELINQ · KXCCCHGOFF · KXFEDFACILITY | |
| Thu 12/17 – Fri 12/18 | BoJ December decision | PM 95.9 (12/03) | → SAM |
| 2026-12-31 | Bank failure relist, AI downturn, NEH, war/invade, pause by 12/31 legs resolve | — | F-1 row for the open relist instance |
