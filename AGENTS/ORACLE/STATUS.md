# ORACLE STATUS

**Live dashboard: prediction-market probabilities, divergences, alerts.**
**UPDATED 2026-12-01 (Tue) 14:2x ET, desktop `DESKTOP-BC6EF81`, Kalshi SIGNED, live session (Claude Code, Opus 5.5, session 2be30797; boot 14:14 ET):** gate read = the 12/01 15:15Z routine row; live pull 19:15Z (PM 56 rows, Kalshi 13). See alert 0; KB-ORC-178 to 182. Band scan repaired (`tools/routine_check.py`, commit 327035ec7f). Tables below stay the 11/26 pull except rows marked. **Prior update 2026-11-30 (Mon) 17:5x ET** (evening read, KB-ORC-173 to 177); earlier header history: `git log -p -- AGENTS/ORACLE/STATUS.md`.

> **Prices here are a LOG, not a live quote.** Never cite this file as the current price; re-pull. Every figure carries platform/date/depth. Thin books (<$5K liq) are flagged ⚠️ and never marked on one print. Kalshi depth proxy = open interest. "PM" = Polymarket.

---

## 🔴 Alerts (read first)

**0. 🔴 12/01 READ (gate 15:15Z; live 19:15Z).**
- **Iran pause by 11/30: RECOVERED.** CLOB 58.0 (11/30 17:30Z) → **91.5** (12/01 10:30Z) = +33.5; 90.5 at 19:15Z (liq $15.8K, about $32.8K traded in 24h). By 12/31 **94.5** (liq $62.4K). **VX-ORC-07 CRITICAL held** (drop and recovery both inside 48h). Cause of Monday's drop still not established. **Terms read (KB-ORC-179):** only Iran's land and internal waters count, not its territorial sea or airspace, so the 11/29 mine-layer strike in the Strait and the Sirik boat claim qualify only if placed inside internal waters (no position given: UNKNOWN). Day 14 ends 15:29 ET 12/1; the 3-day reporting buffer means **no YES resolution before about 15:29 ET Fri 12/4** (the earlier "resolves 12/1" was wrong on timing). → FALCON (ask), HAWK, BRENT, PROME.
- **Fed 12/9 (ORACLE's dated read, KB-ORC-178):** gate read PM +25 **95.05** (liq $631.5K) ⇒ GATE-ORC-12 **ALERT HELD as of 12/01**. 19:15Z: PM +25 94.5, hold 1.4, +50 **4.2** (2.1 last night); Kalshi `KXFED-26DEC` ⇒ hold 2 / +25 94 / +50 4; futures ZQZ26 95.925, EFFR 3.89 ⇒ **+26.1bp** (⚠️ Yahoo intraday last trade, not a settlement; ⚠️ a size of move, not odds). January: PM 53.5, Kalshi 55, futures about +17bp.
- **BoJ 12/18:** PM **97.0** (liq $16.7K, but about $1.1K traded in 24h); Kalshi H25 **97** (OI 15.5K). +16.6 in 43h = VX-ORC-07 Alert, thin flow; re-check through 12/3; deep read stays OIS (SAM's). TERRY filed NO CARD on the 11/30 packet. KB-ORC-181
- **Oil supply leg ENDED (KB-ORC-180):** WTI $110 November resolved NO (12/01 00:02Z); no December ladder listed (12/01 19:2xZ). **VX-ORC-04 UNKNOWN**; spread regime v5-nov26-icewti110 closed at +97.85 (11/30 22:46Z). Leg LAPSED, option A (PROME C3 12/01). Spread tool prints SERIES ENDED, writes no row.
- Blockade end by 3/31/27 **39.5** (52.5 on 11/26; Δ7d −9.0, liq $140.6K): combo:diplomacy-drift, below bands (KB-ORC-182). Shutdown 12/12 and CoreWeave not re-read in depth today (pull rows only).
- *11/30 evening (prior alert 0, KB-ORC-173 to 177):* Fed +25 95.05, BoJ 96, shutdown 25.5 / 26, CoreWeave 2027 17.0, Iran pause break 89.5 → 58.0 → 79.5.

**1. 🟠 DECEMBER FOMC (12/8–12/9): A QUARTER-POINT HIKE IS PRICED AT ABOUT 96; THE HALF-POINT TAIL IS NEARLY GONE.** ORACLE owns this figure (WQ-671 A). PM hold **3.5** (liq $468.1K) · +25 **93.5** (liq $993.2K, vol $13.7M) · +50 or more **2.2** (9.25 on 11/16). Kalshi `KXFED-26DEC` above 4.00 **96** (OI 206.1K) · above 4.25 **4** (OI 179.5K) ⇒ hold 4 / +25 92 / +50 4. Futures `ZQZ26` 95.945, EFFR 3.88 (11/24) ⇒ **+24.7bp** (⚠️ Yahoo last trade on a holiday-dated bar, not a settlement; ⚠️ a size of move, not odds). **HENRY's HEN-63 (70%, registered 11/06) has the same letter as Kalshi above-4.00, so the 26-point gap is real, not a definition difference;** it is news since registration (Kalshi 78 → 96). Hawkish Fed speakers since 11/18 (Williams 11/23, Cook's October dissent) did not move the venues much. VX-ORC-12 Alert held, all reads ≥50. → HENRY, LIQUID, BOND, CARL · KB-ORC-143. **11/27 read (graded 11/29): PM +25 94.5 (liq $1.09M), hold 3.85, +50 1.95; Kalshi 6 / 91 / 3; futures ZQZ26 95.945 ⇒ +24.7bp (same two caveats). GATE-ORC-12: ALERT HELD as of 2026-11-27. Next read Mon 11/30.** KB-ORC-163. **11/30 04:02Z context (Sunday night, not a read): PM +25 95.5 (liq $1.6M), hold 3.0, +50 1.7; Kalshi 5 / 92 / 3; futures +24.7bp (same caveats). January: PM +25 53.5, Kalshi 54, futures about +17bp.** KB-ORC-167

**2. 🔴 AI-DOWNTURN MARKET WHIPSAWED ON A THINNED BOOK (VX-ORC-07 Critical).** PM "AI bubble burst in 2026?" 7.85 (11/19) → 39.6 (11/20 read) → CLOB 55 to 70 over the weekend → 11.7 (11/23) → 35.4 (11/25) → **16.0** (liq $26.8K; was $215.7K on 11/19). About $47K traded 11/24–11/26. The swings FOLLOWED the 11/20 AI and chip selloff (WALTER FLASH 20261120-001); they did not lead it. YES needs 3 of 6 named events by 12/31 (NVDA −50% from high, SOXX −40%, OpenAI or Anthropic bankruptcy, OpenAI acquired, H100 rental ≤$1, a big supplier −50%); distance to each not checked (VULCAN, BROCK own the equities). Not marked as a signal; logged. → BROCK, VULCAN, PROME · KB-ORC-144

**3. 🟠 IRAN: THE CROWD NOW EXPECTS A TWO-WEEK PAUSE IN US STRIKES; THE OIL WAR PREMIUM IS GONE.** PM 2-week pause by 11/30 **72.0** (42.0 on 11/18; liq $51.3K, book 71/73). With the last confirmed US strike on 11/17 (Qeshm), the run completes about 12/1, so 72 ≈ 28% on a qualifying US strike before then (INFERRED from the rule). Blockade end by 3/31/27 52.5 · invade 5.5 · war 1.8 · Hormuz normal by 12/31 **2.8** (liq $249.8K) · WTI $110 Nov **0.7** · Kalshi Brent above $95.99 / $97.99 at 11/30 13 / 9. Meanwhile the Gulf war widened (Iranian strike on Bahrain 11/21, Houthi strikes on Riyadh, coalition strike on Hodeidah 11/25, Hormuz tanker claims 11/24; no acknowledged US strike, WALTER sweep 20261123-022). Spread +96.6pp. → HAWK, BRENT, FALCON · KB-ORC-145. **11/27 read 76.5; CLOB 73.5 (11/27 19Z) → 85.5 (11/29 08Z) = +12.0 on a $29K to $33K book: VX-ORC-07 ALERT (48h pair), mostly the rule clock as the 14-day run nears completion about 12/1; 87.5 at the 11/29 context pull. → PROME triage · KB-ORC-166** **11/30 04:02Z: 88.5 (liq $35.1K); by 12/31 95.5; invade 3.8; WTI $110 Nov 0.2; spread +97.7. CLOB 74.5 (11/28 21Z) → 88.5 (11/30 04Z) = +14.0: VX-ORC-07 Alert held, now reproducible from `domain/sources/2026-11-30_clob-pause-by-1130_prices-history.tsv` (KB-ORC-172). The run completes about 15:29 ET Tue 12/1 (INFERRED). Re-read against WALTER's 11/30 sweep: the crowd matches the facts (no US strike on Iranian land since 11/17; Houthi claims on Saudi energy unconfirmed), KB-ORC-168.**

**4. 🟡 OIL SUPPLY LEG ENDED (12/01).** November $110 resolved NO; no December market listed at 12/01 19:2xZ. VX-ORC-04 UNKNOWN; spread series ended (last +97.85). LAPSED, option A (PROME class C3 12/01; no substitute; Will may undo). Re-check for a listing by 12/8.

**5. 🟡 OPEC+ MEETS SUN 11/29; NO VENUE PRICES THE DECISION.** Nearest read: Kalshi Brent month-end rungs above (price outcomes, not a meeting outcome). BRENT owns OPEC+. KB-ORC-148

**6. 🟠 BANK FAILURE: THE ANY-BANK MARKET RESOLVED YES ON UNITED FIDELITY BANK (FDIC closing date 11/27).** United Fidelity Bank, fsb, Evansville IN (cert 29566; 9/30/26 assets $5.92B, deposits $5.37B; acquirer First-Citizens) is on the FDIC Failed Bank List; the market closed 2026-11-28T02:23Z. The crowd's last read was 49.0 on a $3.1K book (11/27 15:15Z), never marked under the thin rule. F-1 Brier now 0.224 (n=6) vs 0.250 for a coin flip; all five YES instances were priced 18 to 70 (`workbook/F1_BRIER.tsv`). Relist (created 11/28) prices the next failure by 12/31 at 30.0, by 1/31/27 at 42.0, on $1.3K ⚠️; pinned as the VX-ORC-01 leg. The failure itself is REGINALD/CORAL/CREED work (WQ-759 A). → REGINALD, CORAL, PROME, TERRY · KB-ORC-162 · 11/30 04:02Z relist by 12/31 27.5 (⚠️ $1.4K, not marked)

**7. 🟡 US FUNDING LAPSE (money runs out 12/11): THE CROWD PUTS ABOUT ONE IN FOUR ON A SHUTDOWN.** PM shutdown by 12/12 **25.5** (liq $52.4K, Δ7d +7.0), by 12/31 32.5 (liq $25.4K); Kalshi `KXGOVTSHUTDOWN-26DEC12` **25** (OI 359.2K, book 25/27), 11/30 04:0xZ. Partial shutdowns count on both. Not pinned (no owner asked). The registered prints (jobs 12/4, FOMC 12/9, CPI 12/10) come before the date. → LABOR, HENRY, BOND, TERRY · KB-ORC-169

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
- ⚠️ `STATUS.md` read-cap: re-check each closeout (`scripts/read_cap_check.py --agent ORACLE`).

## BOTTOM LINE

Update 12/01: Monday's break in the Iran pause markets has fully reversed (90.5, by 12/31 94.5); the rule counts only strikes on Iran's land or internal waters and cannot resolve YES before Friday afternoon. The December Fed hike stays all but settled (about 95; +26bp in futures, same caveats). BoJ December is 97 on very little money. The $110 oil leg is gone with no successor, so ORACLE has no crowd read on an oil spike; the last one was under 1%. Nothing here suggests a new trade (TERRY: NO CARD on yesterday's packets). Update 11/29 night (11/30 04:02Z context): nothing in the deep markets moved in a way that changes the picture; December hike 95.5, Iran pause converging on its rule clock, oil tail 0.2; new reads: a US shutdown when funding ends 12/11 at about 25 on two venues, and the BoJ December hike up to 87.5 to 89 on thin flow after Ueda's text. Update 11/29: a US bank failed on 11/27 (United Fidelity Bank, $5.92B assets at 9/30) and the any-bank market resolved YES after pricing it at 49; the December hike read held at 94.5 (11/27), Alert unchanged. The crowd's picture on 11/26: **a December quarter-point hike is all but settled (about 96)**; **the US is expected to hold off striking Iran for two weeks even as the wider Gulf war heats up, and the oil war premium has gone to under 1%**; **the AI-downturn market is noise on a thin book that followed the equity selloff**. Nothing here differs from what is already priced in a way that suggests a trade (no TERRY packet). The fleet's biggest gap to the crowd is a stale registered forecast (HEN-63), not a crowd error.

---

## Cross-agent tensions

1. 🟠 **ORACLE ↔ HENRY: HEN-63 at 70 against a 96 market on the same letter.** Information since registration; HENRY owns whether to re-mark. The gap was 27 on 11/18 (WQ-704) and is 26 now: unchanged in substance.
2. 🟠 **ORACLE ↔ BRENT/HAWK/FALCON: pause priced, oil premium gone, Gulf violence up.** The crowd prices no US strike on Iran and no supply loss while Iranian and Houthi strikes hit Gulf states and shipping (KB-ORC-145).
3. 🟠 **ORACLE ↔ BOND/TERRY: 10Y resolution basis.** The ladder resolves on the Treasury par "10 Yr"; gates key on DGS10. Equivalence unconfirmed since 9/17.
4. 🟠 **ORACLE ↔ RED: recession definitions.** Kalshi GDP-rule vs PM GDP-or-NBER is structural (KB-ORC-099).

---

## Forward catalysts (dated)

| Date | Event | Instrument | Note |
|---|---|---|---|
| Wed 12/2 | Next gate read (routine 10:15 ET) | all pins | — |
| Thu 12/3 | Coverage sweep due; BoJ thin-print re-check ends | — | → SAM |
| Tue 12/1 ~15:29 ET | Pause run's day 14 ends (23:59 IRST, INFERRED) if no qualifying US strike since 11/17 | PM pause by 11/30 90.5 (12/01) | not yet resolvable |
| Fri 12/4 ~15:29 ET | Reporting buffer ends: earliest YES resolution of the by-11/30 pause leg (KB-ORC-179) | PM 90.5 | → FALCON, HAWK |
| Fri 12/04 | November jobs | Kalshi `KXU3-26NOV` >4.1 37 / >4.2 8 (12/01) | → LABOR, HENRY |
| Wed 12/09 | FOMC December | hold 3.5 / +25 93.5 / +50 2.2 (PM); Kalshi 4 / 92 / 4 | VX-ORC-12 Critical = a hike |
| Thu 12/10 | November CPI (BLS) | Kalshi `KXCPIYOY-26NOV` >3.6 68 / >3.7 20 (12/01) | combo:print-miss-direction point; → HENRY |
| Fri 12/11 – Sat 12/12 | Federal funding ends 12/11 (per LABOR); lapse test 10:00 ET 12/12 (Kalshi) | PM 25.5 / Kalshi 25 (11/30) | → LABOR, HENRY, BOND |
| 2026-12-15 | Kalshi gap-fill quarterly re-check (WQ-305) | KXCREDEFMAX · KXCCDELINQ · KXCCCHGOFF · KXFEDFACILITY | |
| Thu 12/17 – Fri 12/18 | BoJ December decision | PM +25 87.5; Kalshi H25 89 (11/30) | → SAM |
| 2026-12-31 | Bank failure relist (11/28 instance), AI downturn, NEH, war/invade legs resolve | — | F-1 row for the open relist instance |
