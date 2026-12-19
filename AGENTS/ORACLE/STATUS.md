# ORACLE STATUS

**Live dashboard: prediction-market probabilities, divergences, alerts.**
**UPDATED 2026-12-19 16:43 ET (Sat), desktop, live session with Will (Claude Code, Opus 5.5).** Graded reads 12/17 and 12/18; "now" = the Saturday 15:19Z pull, which is context, not a graded read. Whole dashboard rewritten (the tables had stood since 11/26). Earlier text: `git log -p -- AGENTS/ORACLE/STATUS.md`.

**OVERALL COLOUR: 🟡 MONITORING (lowered from 🟠 by ORACLE 2026-12-19).** The 12/16 reasons for 🟠 were BTC under $40K at 60 and a January hike near 78. BTC has fallen back to 31.9 (12/18) and 19.9 (Saturday). A January hike is higher at 82, but that prices Fed policy, not stress. No bank, bailout, recession or downgrade market is over its Watch line on a book deep enough to mark. **Back to 🟠** if BTC under $40K reads over 40 again on a weekday, or no-strike through 12/31 falls 20+ in 48h. **🔴** if a credit or bank leg crosses Alert on a book over $5K.

> **Prices here are a LOG, not a live quote.** Never cite this file as the current price; re-pull. Thin books (under $5K liquidity) carry ⚠️ and are never marked on one print. Kalshi depth = open interest (contracts). "PM" = Polymarket.

---

## Alerts (read first)

**0. 🟡 CRASH FEAR IN BITCOIN HAS FADED (KB-ORC-239).** BTC touching $40K by 12/31: 60.0 (12/16) → 32.75 (12/17) → 31.9 (12/18); Saturday 19.9. Deep book ($92.7K to $105.2K). VX-ORC-07 Critical by the letter (−27.25 in 24h), direction calm. BTC 47,159 at 16:36 ET 12/19 vs 42,835 on 12/16. Cause not established.

**1. 🟠 JANUARY FOMC (1/26-27/2027): A HIKE IS PRICED ABOUT 82 IN 100 (KB-ORC-239, 248).** 12/18: PM 82.5 (liq $931.0K) / Kalshi 81 (OI 898.0K). Futures cross-check: +21.2bp, 85% of a 25bp move (ZQF27 95.835, ZQG27 95.65, Yahoo bar 12/18; EFFR 4.14, NY Fed 12/17). ⚠️ Vendor last trades, not exchange settlements. ⚠️ A size of move, not odds. The futures-over-venues gap is down to about 3 from 6.5 to 7 on 12/14. **HENRY is at 42 (HEN-66 registered 40): a 40-point divergence, sent to RED.** 2027: the new hikes ladder averages about 1.9 hikes. Next movers: December jobs 1/08, December CPI 1/13. No January gate is encoded; a successor gate is a new ask (PROME/Will).

**2. 🟠 IRAN: FEWER US STRIKES PRICED WHILE MORE SHIPS ARE HIT (KB-ORC-239, 243, 244).** No strike through 12/31: 46.5 (12/16) → 62.5 (12/17) → 62.0 (12/18), +16.0 in 24h (Alert). Through 1/31/27 only 31, so a strike by end-January is still priced near 69. Oil tail stays shut: Kalshi WTI over $115 by 12/31 0.6. Diplomacy legs near zero for December. Terms: only strikes on Iran's land or internal waters count; 3-day reporting buffer (KB-ORC-179). Cause not established. FALCON owns the event grade.

**3. 🟡 RUSSIA–UKRAINE: TWO CONTRACTS, DO NOT MIX THEM (KB-ORC-240).** "Ceasefire **agreement** by 12/31" RESOLVED YES 12/11: it pays on an announced, dated agreement. "Ceasefire by 12/31" (in effect and holding 10 days) is 5.5; by 3/31/27 15.5. ⛔ Do not cite the YES as fighting having stopped. ORACLE logged the resolution from 12/14 and read it only on 12/19.

**4. 🟡 YEAR-END FUNDING: 40% THAT SOFR PRINTS OVER 4.25% ON 12/31 (KB-ORC-242).** Up from 10 on 12/04. ⚠️ Small market: 5,095 contracts, 12 traded in 24h. Over 4.50 is 4. LIQUID owns funding.

**5. 🟡 OIL SUPPLY SERIES STAYS ENDED; A DECEMBER $110 MARKET EXISTS ON OTHER TERMS (KB-ORC-246).** Listed 12/12, settled on Pyth's UWTI index instead of ICE WTI, and a jump caused only by the contract roll counts. Its 3.45 mid is not a price (bid 0.1 / ask 6.8, $336 ever traded). Pinned as context; VX-ORC-04 stays LAPSED. Whether a series on the new terms may restart is Will's call; ORACLE recommends ruling once on the January ladder (about 12/25).

**6. ⚪ AI-DOWNTURN CONTRACT: RESOLVED YES 12/16 (KB-ORC-236, 237).** ⛔ Cite it only as a contract that paid on chip share-price falls (NVDA, SOXX, SMCI closes of 12/15), never as independent confirmation of weaker AI demand, capex or credit.

**7. 🟡 BANK FAILURE: crowd under-prices.** The 2026 any-bank market resolved YES on United Fidelity (11/27, priced 49). Relist by 12/31 20.5 on $984 (12/18), by 1/31/27 31.5 on $1.4K: not marked. F-1 Brier 0.224 (n=6). KB-ORC-162.

---

## Signal dashboard (Now = 2026-12-19T15:19Z, Saturday context; 12/16 and 12/18 = graded reads)

### Tier 1
| Market | Venue | 12/16 | 12/18 | Now | Depth | Note |
|---|---|---|---|---|---|---|
| Fed +25 at January FOMC | PM | 77.5 | 82.5 | **82.5** | $1.1M | alert 1 |
| Fed +25 at January FOMC | Kalshi | 79 | 81 | **82** | OI 900.5K | alert 1 |
| Fed no change in January | PM | 20.5 | 15.5 | **15.5** | $1.1M |  |
| Fed hikes in 2027, modal rung = two | PM | — | — | **40.5** | $94.5K | new pin, 21:41Z; none 6, one 29.5, three 20.5 |
| December CPI above 3.4% / prints 1/13 | Kalshi | 11 | 13 | **13** | OI 82.8K |  |
| December unemployment above 3.9 / 4.0 / 4.1% | Kalshi | — | — | **70 / 43 ⚠️ / 4** | OI 1.2K / 0.2K / 4.8K | new pins, 21:41Z; prints 1/08 |
| SOFR above 4.25% at year-end | Kalshi | — | — | **40** | OI 5.1K | new pin, 21:41Z; small market; alert 4 |
| US recession 2026 | PM | 1.1 | 1.2 | **1.2** | $137.8K | ≠ Kalshi definition (KB-ORC-099) |
| US recession 2026 | Kalshi | 1 | 1 | **1** | OI 890.0K |  |
| US recession by end of 2027 | PM | — | — | **31** | $28.9K | new pin, 21:41Z; wider rule than Kalshi |
| US recession 2027 | Kalshi | 28 | 28 | **27** | OI 526.3K |  |
| Any US bank failure by 12/31 | PM | 25 | 20.5 | **17.5** | $1.1K ⚠️ | not marked |
| Major bank bailout before 2027 | PM | 1.3 | 1.1 | **0.7** | $4.1K ⚠️ |  |
| US credit downgrade 2026 | Kalshi | 1 | 1 | **1.3** | OI 33.4K |  |
| 10Y hits 5.4% before 2027 | PM | 3.1 | 1.7 | **1.7** | $32.1K |  |
| Hormuz traffic normal by 12/31 | PM | 0.4 | 0.4 | **0.4** | $435.0K | PortWatch print |
| China invades Taiwan before 2027 | PM | 0.4 | 0.2 | **0.2** | $250.6K |  |

### Tier 2 and 3
| Market | Venue | 12/16 | 12/18 | Now | Depth | Note |
|---|---|---|---|---|---|---|
| No US strike on Iran through 12/31 | PM | 46.5 | 62 | **65.5** | $22.5K | alert 2; 67.5 at 21:41Z |
| No US strike on Iran through 1/31/27 | PM | 27.5 | 31 | **31** | $32.4K |  |
| US–Iran senior meeting by 12/31 | PM | 4.3 | 3.3 | **2.9** | $61.0K |  |
| Iran blockade ended by 12/31 | PM | 3.7 | 3.6 | **3.2** | $147.2K |  |
| US invades Iran before 2027 | PM | 1.7 | 1.2 | **0.9** | $603.7K |  |
| Hormuz normal by 1/31/27 | PM | 2.5 | 2 | **2** | $103.7K |  |
| Hormuz normal by 6/30/27 | PM | 15.5 | 15 | **15.5** | $72.0K |  |
| WTI settles above $115 by 12/31 | Kalshi | 1.2 | 0.8 | **0.6** | OI 968.0K |  |
| Russia–Ukraine ceasefire holding 10 days, by 12/31 / 3/31/27 | PM | — | — | **5.5 / 15.5** | $114.2K / $90.4K | new pins, 21:41Z; alert 3 |
| BTC touches $40K by 12/31 | PM | 60 | 31.9 | **19.9** | $92.7K | alert 0 |
| BTC touches $30K by 12/31 | PM | 7.8 | 2.5 | **2** | $112.7K |  |
| MicroStrategy bankruptcy before 2027 | PM | 0.4 | 0.4 | **0.4** | $17.9K |  |
| BOJ January +25 | PM | — | — | **3.5** | $6.3K | new pin, 21:41Z; no change 95 |
| Corporate bankruptcies 2026 above 750 | Kalshi | 66 | 66 | **66** | OI 6.0K |  |
| Nothing Ever Happens 2026 | PM | 97.5 | 98 | **98** | $36.2K | not a complacency gauge (KB-ORC-150) |
| Best asset 2026 = S&P | PM | 98.2 | 99.1 | **99.2** | $35.0K |  |

**Resolved since 12/16:** BOJ December +25 YES (12/18) · no strike through 12/15 YES (12/18) · Fed end-2026 rate 4.25 upper bound. **Settled and retired 12/19:** the December FOMC legs, Hormuz November legs (records in `watchlist.tsv`).
**Derived series (`DISRUPTION_SUPPLY_SPREAD.tsv`):** ENDED 11/30 at +97.85; see alert 5.

---

## Convergence Matrix (2026-12-19)

| Axis | Crowd says | Our thesis | Gap | State |
|---|---|---|---|---|
| Fed, January | hike 82.5 / 82; futures +21.2bp | HENRY 42 | 40 points | 🟠 KB-ORC-248 |
| Iran | US strike on land by 12/31 about 34; by 1/31 about 69 | HAWK owns; FALCON grades | crowd separates ship attacks from US strikes | 🟠 KB-ORC-243 |
| Oil: premium vs shortage | over $115 by 12/31 0.6 | premium, not shortage | agrees; supply series ended | 🟡 |
| Russia–Ukraine | lasting ceasefire by 12/31 5.5 | OSPREY, HAWK | agrees that holiday truces are not an end | 🟡 KB-ORC-240 |
| Year-end funding | SOFR over 4.25 at 40 | LIQUID | not compared | 🟡 KB-ORC-242 |
| Bank failure | relist thin | REGINALD | crowd under-priced the last one at 49 | 🟡 KB-ORC-162 |
| Recession 2026 / 2027 | 1.2 / 31 PM, 27 Kalshi | RED 2–8% for 2026 | crowd 0.8 under RED's range | 🟢 |
| AI unwind | contract settled | BROCK, VULCAN | share prices only | ⚪ |

---

## Cross-agent tensions

1. 🟠 **ORACLE ↔ HENRY (→ RED): January hike 82 vs 42.** The crowd has risen 26 to 29 points since HEN-66 was registered; HENRY's case is slowing payrolls and core CPI. Graded 1/27/27.
2. 🟠 **ORACLE ↔ FALCON/HAWK/BRENT: strike odds swing 15 to 30 points on small flow.** Direction, not marks. FALCON owns the event grade.
3. 🟠 **ORACLE ↔ BOND/TERRY: 10Y resolution basis** (Treasury par "10 Yr" vs DGS10), unconfirmed since 9/17. Expires with the 12/31 ladder unless a 2027 ladder is pinned.
4. 🟡 **ORACLE ↔ RED: recession definitions** differ by venue (KB-ORC-099); applies to the 2027 legs too.

---

## Forward catalysts (dated)

| Date | Event | Instrument | Note |
|---|---|---|---|
| 12/24 – 1/08 | Three 48-hour Russia–Ukraine truce windows | PM ceasefire by 12/31 5.5 | a window that holds past 10 days would matter |
| about 12/25 | January WTI ladder lists | — | check terms; alert 5 |
| Thu 12/31 | About 20 pins end: BTC, no-strike, bank relist, NEH, best asset, war/invade | — | successors owed at the first January session; F-1 row for the bank relist |
| Mon 1/04/27 | SOFR for 12/31 publishes; themes reviewed | Kalshi T4.25 40 | → LIQUID |
| Fri 1/08 | December jobs | Kalshi >4.0% 43 ⚠️ | → LABOR, HENRY |
| Wed 1/13 | December CPI | Kalshi >3.4% 13 | → HENRY |
| Wed 1/27/27 | FOMC January | 82.5 / 82 | HEN-66 grades |

---

## Maintenance flags

*Structural detail → `MAINTENANCE.md`; findings → `workbook/KB.tsv`.*

- ✅ **12/19:** `polymarket.py history` repaired (broken since 12/11); routine check shows every box's receipt (CATO RC14-5); 2027 NYSE holidays added; 12 resolved pins retired, 8 Polymarket and 4 Kalshi pins added; coverage sweep run (next 12/28); Kalshi credit re-check done (next 2027-03-15).
- ⚠️ **Laptop, at its next session (D:L1508):** crontab to minute 45 (WQ-859 A); pull the script and `.gitattributes`.
- ⚠️ **The routine pulls and never grades.** 12/17 and 12/18 were graded 12/19. WQ-599 (daily-grading owner) is unowned by Will's WQ-599 C ruling.
- ⚠️ **Read the PIN RESOLVED block of every pull.** The Ukraine YES sat in it unread for a week.
- ⚠️ **Kalshi lane is per box:** laptop UNSIGNED, desktop signed. Kalshi `pull` has no double-log guard. Never `pull --log --force` to log new pins; the 12/19 pins log from Monday.
- ⚠️ `TRADE.md` is a 11/26 snapshot; refresh with `tools/trade_marks.py` before citing.

## BOTTOM LINE

The crowd expects another Fed hike in January (82) and has stopped pricing a Bitcoin crash by year-end (60 to 20 in three days). It prices fewer US strikes on Iran this month even as tanker attacks rise, and almost no oil-supply shock. Nothing in the bank, credit or recession markets signals stress. The sharpest disagreement with our own desks is HENRY's 42 on January.
