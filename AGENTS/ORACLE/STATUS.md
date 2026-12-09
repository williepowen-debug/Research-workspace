# ORACLE STATUS

**Live dashboard: prediction-market probabilities, divergences, alerts.**
**UPDATED 2026-12-09 (Wed) 14:2x ET, desktop `DESKTOP-BC6EF81`, Kalshi SIGNED, PROME-spawned session (Claude Code, Opus 5.5; D:L1496 two touches, D:L1508):** the 12/09 read of record is the 10:15 ET routine pull (15:15Z, PM 55 rows, Kalshi 12; cbf2ad6d08, the routine's first own push), graded at touch 1 (c2017cba03); the 14:00 ET statement graded at touch 2. See alert 0; KB-ORC-216 to 220. Tables below stay the 11/26 pull except rows marked. **Prior update 2026-12-08 (Tue) 19:3x ET** (now alert 0-prior); earlier header history: `git log -p -- AGENTS/ORACLE/STATUS.md`.

> **Prices here are a LOG, not a live quote.** Never cite this file as the current price; re-pull. Every figure carries platform/date/depth. Thin books (<$5K liq) are flagged ⚠️ and never marked on one print. Kalshi depth proxy = open interest. "PM" = Polymarket.

---

## 🔴 Alerts (read first)

**0. 🔴 12/09 WEDNESDAY: FED HIKED; JANUARY REPRICED; GATE-ORC-12 CRITICAL TRUE (read 15:15Z routine; statement graded 19:07Z to 19:14Z).**
- **Fed decision (federalreserve.gov, read 19:07Z; KB-ORC-220):** +25bp to 4 to 4-1/4 percent, 12-0; no further-firming sentence; 2027 median dot 4.625 (September 4.125; 8 at 4.875, 9 at 4.625, 1 at 3.625); core PCE 2027 2.7. Venues just before: PM +25 98.35 (18:59Z), Kalshi H25 0.98 (close 13:59 ET). **GATE-ORC-12 Critical TRUE; VX-ORC-12 RETIRED.** Kalshi settled H25 YES; PM proposed YES (99.95).
- **January 26-27 (ORACLE's figure; KB-ORC-220):** after the statement Kalshi H25 **69** (0.69/0.70, OI 301.6K; 0.60 the minute before 14:00 ET, 0.69 the minute ending 14:02 ET), PM **64.5** (0.62/0.64, liq $70.7K; touched 65.5). Morning read (10:15 ET): PM 54.5 / Kalshi 58. Futures (ZQF27 + ZQG27 solved together, Yahoo last trades): +17.8bp (71%) before, +19.5bp (78%) after. **TERRY's card (WQ-870, REWORK by Will 11:09 ET) voids above 65 on ORACLE's dated read; Kalshi is above 65 since 14:02 ET, PM is not**; which read counts is TERRY's and Will's (packet 12/09 14:15 ET). Will trades on no prediction venue (row 869).
- **Fees:** kalshi.com fee page = **STOP** (Vercel Security Checkpoint, HTTP 429, 19:08:51Z; WQ-847 B; flagged to PROME). Kalshi's own CFTC filing of 10/14/26 confirms the base taker fee 0.07 x P x (1-P); rounding and maker terms unverified.
- **Morning read (touch 1, KB-ORC-216 to 219):** BTC $40K 22.4 (48h -23.85; premium gone, spot 50,516); AI-downturn 33.85 (Watch touched) after a one-wallet overnight spike to 55.9; Iran no-strike legs +21 to +34 in 48h on $5K to $8K flow. Nvidia 10-Q **NOT on EDGAR at 19:14:45Z** (deadline 17:30 ET). **WQ-859 A:** the routine's first real push observed, PUSHED cbf2ad6d08 at 10:15:18 ET (SCHEDULED_RUNS.md).
- **Rulings 12/09 (Will 11:09 ET, PROME packet c844a9bac6):** WQ-864 no new crypto owner, the pinned BTC reads stay the watch; WQ-870 REWORK; WQ-869 no venue.

**0-prior. 12/08 TUESDAY GATE READ (15:15Z routine).** Fed PM +25 97.75 / Kalshi 97 / +25.4bp, ALERT held; January 53.5 / 54; AI 26.3 after a 45.95 CLOB high; BTC $40K 36 to 45; Iran four Critical CLOB moves. KB-ORC-208 to 215. Full text: `git show 02e748917b:AGENTS/ORACLE/STATUS.md`.

**1. 🟠 JANUARY FOMC (1/26-27/2027) IS THE LIVE FED QUESTION: A HIKE IS NOW MORE LIKELY THAN NOT ON ALL THREE MEASURES.** Kalshi 69 / PM 64.5 / futures about 78 (12/09 after the statement; KB-ORC-220). No gate is encoded on January; a successor gate is a new ask (PROME/Will). The futures-venue gap narrowed from about 12-15 to 9-13 points; its split among rate drift, risk premium and venue frictions is not measured. Next mover: November CPI 12/10 08:30 ET. December history: KB-ORC-143 to 220; VX-ORC-12 retired 12/09.

**2. 🟠 AI-DOWNTURN MARKET: A THIN RULES BOOK SET BY SINGLE WALLETS (12/09).** PM 'AI bubble burst in 2026?' 33.85 at the 12/09 read (liq $24.5K), Watch touched; overnight 32.6 -> 55.9 -> 33.9 on about $5K each way, one wallet 65 to 67% of each, no news found (KB-ORC-217). Rules: 3 of 8 events within 90 days of the timeframe; stock legs on closing prices from an unstated all-time high (KB-ORC-214, 215). VX-ORC-06: >30 Watch, >40 Alert -> BROCK.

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

Update 12/09 (Fed day, two touches): the Fed hiked 25bp to 4 to 4-1/4 percent with a 2027 median dot of 4.625, and January repriced from a coin flip to a likely hike (Kalshi 69, Polymarket 64.5, futures about 78); TERRY's card line (above 65) is crossed on Kalshi only. GATE-ORC-12 graded Critical TRUE and retired. The crypto crash premium faded with Bitcoin back above $50K; the AI-downturn market is moved by single wallets of $3K to $4K; Iran no-strike odds swung up 21 to 34 points on small flow. Nvidia's 10-Q was still not filed at 14:14 ET. Prior bottom lines: `git log -p -- AGENTS/ORACLE/STATUS.md`.

---

## Cross-agent tensions

1. 🟠 **ORACLE ↔ HENRY: HEN-63 at 70 against a 96 to 98 market on the same letter (12/04).** Information since registration; HENRY owns whether to re-mark (his PREREG moves it on the print class, COLD printed). Payroll classes: the venues leaned HOT; COLD printed; HENRY's prior scored better (KB-ORC-190).
2. 🔴 **ORACLE ↔ BRENT/HAWK/FALCON: Iran strike odds (KB-ORC-219; 12/09).** The no-strike ladder swung back up at the 12/09 read: through 12/15 78.5, through 12/31 51.0, through 1/31/27 34.0 (48h +21.5 / +33.5 / +28.0 on $5K to $8K of flow), the second 20 to 30 point round trip in a week; invasion 3.35, Kalshi WTI >$115 2.3. Cause not established. FALCON's unscored view of 12/07 (about 20% strike by 12/15) now sits near the crowd's 21.5. FALCON owns the event grade; the resolution is the market's. Packets HAWK, BRENT, FALCON (a166f47682).
3. 🟠 **ORACLE ↔ BOND/TERRY: 10Y resolution basis.** The ladder resolves on the Treasury par "10 Yr"; gates key on DGS10. Equivalence unconfirmed since 9/17.
4. 🟠 **ORACLE ↔ RED: recession definitions.** Kalshi GDP-rule vs PM GDP-or-NBER is structural (KB-ORC-099).

---

## Forward catalysts (dated)

| Date | Event | Instrument | Note |
|---|---|---|---|
| open | By-11/30 pause leg unresolved (buffer passed; KB-ORC-179); through-12/3 no-strike leg DISPUTED at UMA | PM 77.1 / 97.2 (12/07) | FALCON grades the event; the dispute shows how the resolver treats the early-December reports |
| by Thu 12/10 | No-strike through-12/7 leg resolves after its 3-day buffer (IRST) | PM 92.0 (12/07, liq $5.9K) | KB-ORC-200 |
| by Wed 12/09 17:30 ET | Nvidia 10-Q (NT 10-Q extension) | NOT filed at 19:14:45Z 12/09 (EDGAR) | → VULCAN; EDGAR is the truth; next ORACLE check 12/10 |
| about 12/25 | January WTI ladder lists (re-check $110) | — | VX-ORC-04 lapsed |
| ✅ Wed 12/09 | FOMC December: HIKED 25bp to 4 to 4-1/4, 12-0 | Kalshi H25 settled YES; PM proposed YES | GATE-ORC-12 Critical TRUE; VX-ORC-12 retired (KB-ORC-220) |
| Thu 12/10 | November CPI (BLS) | Kalshi `KXCPIYOY-26NOV` >3.6 65 / >3.7 21 (12/07) | combo:print-miss-direction; → HENRY |
| Fri 12/11 – Sat 12/12 | Federal funding ends 12/11; lapse test 10:00 ET 12/12 (Kalshi) | PM 30.5 / Kalshi 29 (12/08) | → LABOR, HENRY, BOND |
| 2026-12-14 | Weekly coverage sweep (last 12/07) | `polymarket.py coverage` | |
| 2026-12-15 | No-strike through-12/15 leg date; Kalshi gap-fill quarterly re-check (WQ-305) | KXCREDEFMAX · KXCCDELINQ · KXCCCHGOFF · KXFEDFACILITY | |
| Thu 12/17 – Fri 12/18 | BoJ December decision | PM 95.9 (12/03) | → SAM |
| 2026-12-31 | Bank failure relist, AI downturn, NEH, war/invade, pause by 12/31 legs, BTC dip ladder resolve | — | F-1 row for the open relist instance; AI downturn resolves on its rules reading (KB-ORC-214) |
| Wed 1/27/27 | FOMC January | Kalshi H25 69 / PM 64.5 / futures about 78 (12/09 after the statement) | TERRY rework WQ-870 (packet 12/09 14:15 ET); no gate encoded |
