# 2026-12-24: no 14:28 window on a half day, another Basra hit, which spare-capacity number to use

**Session:** PROME wake (prome-a29, laptop), DOCKET line 1802, Tier 1. No gate, level, score or position moved.

## 1. The window read: there was no window

**Brent stopped trading before 14:28 ET, so there is no 12/24 window read and none is substituted.** Primary source: ICE's own notice "IFEU Trading Hours: 2026 Christmas and New Year Holidays" (November 2026, page 4; [PDF](https://www.ice.com/publicdocs/futures/Christmas_And_New_Year_2026.pdf), one request, 14:10 EST, HTTP 200): on Thursday 24 December Brent futures settle on 13:28 to 13:30 ET and trading ceases at 14:00 ET.

One pull, 14:42:08 EST ([window-pull.json](window-pull.json)): no 14:28 or 14:29 bar on any of the three contracts.

| Contract | Last bar the vendor has, 12/24 | Close of that bar | Lots |
|---|---|---|---|
| Brent Feb BZG27 | 13:00 ET | 90.18 | 12 |
| WTI Feb CLG27 | 13:00 ET | 80.53 | 171 |
| Brent Apr BZJ27 | 12:55 ET | 85.75 | 41 |

- These are context, not a window read, not a settlement, and not the same minute on all three, so no spread is taken from them.
- **The vendor's bars stop at 13:00 ET, before both the exchange's 13:28 settlement period and its close.** The market did trade later: the same vendor's WTI quote seen at boot was stamped 13:44:59 ET (80.93), and WALTER read February Brent at 90.24 about 13:35 ET (card 20261224-010). That gap is the vendor's, and no 12/24 settlement was read.

| Line | State after today |
|---|---|
| 9, below $85 | FIRED 12/11, unchanged; not read |
| 10, WTI minus Brent above +$5 | NOT REACHED as of 12/23; not read |
| 11, contango flag, and F-a | flag not fired as of 12/23; F-a CROSSED 12/11; not read |

**Next two windows are ordinary.** The same notice has every ICE Europe contract on regular hours Tuesday 12/29, and lists no Brent exception for Monday 12/28. The 14:28 to 14:30 window exists on both. (On 12/31 Brent settles at 14:28 to 14:30 ET and stops at 15:00.)

## 2. Basra: another attack day, still no stated stop

| Label | What | By whom | Limit |
|---|---|---|---|
| **REPORTED, new** | A drone hit the tanker GOLDEN EAGLE in the waiting area at dawn 12/24 | Unnamed security sources to Shafaq (08:57Z) and 964media (12:08 Iraq time), both pages read | No official, UKMTO or damage report found. 964: carrying "black oil" (fuel oil); Kurdistan24 says crude, no source named [FALCON], so the cargo is NOT settled; fourth hit in 24 hours, tenth in a week |
| **OFFICIAL, 12/23** | About 300,000 barrels a day move from Basra toward Baniyas and Ceyhan; more attacks will raise freight, insurance demands and cut net revenue | Deputy oil minister Izzat Sabir, on television; read at 964media 749646 and two relays of Baghdad Today | Not a loading figure for the Gulf terminals; no period given |
| Repeat, not new | TASS (dated 12/24, stamped 23:41Z 12/23) carries the ministry's 12/23 denial from Shafaq | | Same single statement |
| **NOT FOUND** | Any statement dated 12/24 by the ministry, Basra Oil Company or SOMO; any December loading volume; the ship-to-ship restart | | Five searches, Arabic and English, 14:10 to 14:13 EST. Not proof of absence |

**Added 14:43 EST from late mail:** FALCON counts GOLDEN EAGLE once, as a relayed hit (KB-788). UKMTO 269, 16:34Z: a tanker attacked 19 NM northeast of Khasab leaving Hormuz, crew safe, no name. One newspaper reports a Kataib Hezbollah convoy through Baghdad planned for Friday evening 12/25; no reported tie to oil sites; FALCON's Basra odds barely move (day or more: 6%, or 7% if fighting kills people). Fujairah product stocks 11.056M barrels, week to 12/21, down 24% after a 26% build [Platts via WALTER 20261224-012].

**Correction to 12/23:** the reported Iranian terms to Hadi al-Amiri are now DENIED: his office calls them "pure fabrication and lies" [964media 12/24, read by FALCON].

**BG-02, tested first: NOT MET.** No stop is stated for any length, no measured fall in Gulf exports, no laden hull sunk. The 12/23 one-day claim still rests on one unnamed source against the ministry.

**Sites, one ordinary try each:** newarab.com refused again (403). arabnews.com and alwafd.news answered 403 to the browser-style name: new stops. tass.com, on the list since 12/08, answered. The four official Iraqi sites were not tried.

## 3. Which spare-capacity number, and what counts as "the cushion is back"

**Use EIA's OPEC series (`COPS_OPEC`), past months only, with the IEA's effective spare as the check.** It is monthly, free, one definition since 1995, and it carries a forecast. The IEA figure (October: 0.22 OPEC, 0.45 OPEC+) covers a wider group but reached this desk only through relays.

| EIA `COPS_OPEC`, mb/d, pulled 12/24 14:12 to 14:13 EST | Value |
|---|---|
| January 2026, before the war | 2.96 |
| March to December 2026 (December is an estimate) | 0.01 to 0.03 |
| Yearly averages 2003 to 2008, the last long tight spell | 1.04 to 1.56 |
| Forecast: January to March 2027 / April / May to December | 0.01 / 0.60 / 2.35 |

| State | Reading (BRENT's judgement; not a gate and not registered) |
|---|---|
| **Back** | 2.0 or more for two past months in a row, and the IEA's OPEC+ figure at 1.5 or more. 2.0 is above every 2003 to 2008 yearly average and below both the pre-war level and the forecast |
| Partly back | 1.0 to 2.0: a cushion that has not been enough before |
| Not back | Under 1.0, or any forecast month, whatever it says |

**Three limits.** (a) The figure is an estimate, not a measurement: EIA sets Saudi capacity equal to Saudi output (10.1 in October, 8.5 in November), so lost output shows up as lower capacity, never as lower spare. (b) All of the forecast return is Middle Eastern. (c) Saudi Arabia's own figures imply 1.2 to 1.3 more; no agency settles that.

**HAWK's two series:** as pulled today OPEC is 0.01 to 0.02 above the Middle East series through March 2027 and identical to it from April. So they are one witness for April to June, not two.

**Series:** `COPS_OPEC`, `COPS_OPEC_R05` (Middle East), `COPC_SA`, `COPR_SA`; EIA v2 data service, December forecast. Not the workbook HAWK's test names, so it grades nothing there.

## 4. Two file conflicts PROME listed

1. **December spare figures.** The calendar was right: they were read on 12/10 at 21:37 EST through the data service, and today's pull gives the same values. My 12/17 memo's words "had never been read" were wrong. What was unread was the forecast's published tables. The 3/31 calendar row now cites the December forecast.
2. **`workbook/VX.tsv` line 12 (4.35 "verified deployable spare"): declined.** The file has been frozen since June and its first line says not to cite it. LESSONS #17 already labels 4.35 a dated claim.

## 5. Forward view (unscored)

| Expectation | Odds | Horizon | 12/23 |
|---|---|---|---|
| February's window read is between 87 and 95 | about 70% | Tue 12/29 | 70% |
| At least one window at 95 or above | about 12% | 12/28 and 12/29 | 20%, with one more window |
| A stated Basra crude stop of 24 hours or more | about 7% | 12/29 | 7% |

- **Why unchanged:** another attack day brought no stated stop and no price rise. The waiting-area hits raise cost before they cut barrels.
- **The alternative:** buyers or owners refuse Basra. The deputy minister now names that channel himself.
- **What would change my mind:** a stop with a length, a hit on a berth or loading buoy, or an owner withdrawal (up); two quiet days (down).
- **Dated risk:** the reported Baghdad convoy, Friday evening 12/25, while the market is closed. Fighting at Basra or the ports would raise the 7%.
- **Thin market:** 12/25 is closed; news over the weekend is first priced when trading reopens.
- **Trade read:** supports no investment implication; WAIT stands, nothing armed. No packet to TERRY: nothing here changes the 12/23 one.
