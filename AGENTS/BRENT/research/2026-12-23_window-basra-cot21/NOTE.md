# 2026-12-23: February Brent window, Basra exports, EIA week 12/18, ICE last trade, COT #21

**Session:** PROME wake brent-window-ebe (desktop), DOCKET lines 1802 and 994, Tier 1. Record and grade by letter only: no gate, level, score or position moved. §6 is written after the 15:30 ET release.

## 1. The 14:28–14:30 ET window

One pull, 14:42:25 EST, vendor yfinance one-minute typical-price VWAP over the 14:28 and 14:29 bars (`window-vwap-1430.json`, same script as 12/01). NOT a settlement; bars can be revised.

| Contract | 12/23 window | Lots | 12/22 window | Change |
|---|---|---|---|---|
| Brent Feb BZG27 | **90.6488** | 348 | 93.8988 | −3.25 |
| WTI Feb CLG27 | 81.2847 | 5,617 | 84.3400 | −3.06 |
| Brent Apr BZJ27 | 86.4133 | 157 | 89.0679 | −2.65 |

| Line | Letter | Read | State |
|---|---|---|---|
| 9 `MKT-BZ-F-BELOW-85` | below 85; FIRED 12/11 | 90.6488 | **STAYS FIRED** (no registered revert) |
| 10 WTI−Brent, February | above +$5 | **−9.3641** | NOT REACHED |
| 11 Feb−Apr | flip to contango | **+4.2355** | flag NOT FIRED |
| 11 F-a | under +3.50; MET 12/11 | +4.2355 | **STAYS CROSSED** (no revert) |

April traded only in the 14:28 bar (157 lots); its 14:29 bar printed with zero volume. The leg is measurable but thinner than on 12/22. R-CURVE-VETO not engaged.

**Path:** the whole 12/22 rise (+3.30) is nearly gone (−3.25) on a day with three more ships hit. Reuters (Arab News copy, read by WALTER, card 20261223-001) gives three causes: Trump's "no immediate plans" on Iran, a firmer dollar, an unexpected US crude build, in thin holiday trade.

## 2. BRT-34 graded: FAILED (NO)

| Data week | Distillate, thousand barrels | Against 95,000 |
|---|---|---|
| 12/18 (last window print) | **115,001** (+1,661) | 20,001 above |
| Seven prints, 11/6 to 12/18 | lowest 103,330 (11/6) | none below |

Source: EIA's own data service (v2 API, series WDISTUS1), 14:34 and 14:35 EST, and EIA's release files `psw01.2.csv` and `psw02.2.csv`, 14:49 EST, digit match on every series; both files carry release date 2026-12-23. **Schedule:** EIA's schedule page refused this box (www.eia.gov, HTTP 403, 14:34 EST, one try); the 12/16 routine read it live and found no holiday exception for week 12/18. **Correction:** a first request to ir.eia.gov used a retired file name and got EIA's own 403 notice. That is not a stop, and the current files answered. Brier at 45%: 0.2025.

**Lesson:** the seasonal base rate (11 of 22 years) said 50%; the build mechanism named at registration (runs above 95%, a falling crack) was right and deserved more than a 5-point discount.

| Other EIA, week 12/18 | Level | Change |
|---|---|---|
| Commercial crude | 423.309M | +0.828M |
| US reserve (SPR) | **259.447M** | −3.661M, tenth straight draw, new series low |
| Cushing | 25.452M | +1.218M |
| Gasoline | 227.221M | +0.877M |
| Refinery use | 98.2% | +1.2 points (EIA's own change; +1.3 on rounded levels) |
| Crude exports | 3.961 mb/d | −0.323 |
| Distillate exports | 1.429 mb/d | −0.322 |
| Pump price, 12/21 | $3.324 | −6.9 cents |
| Gasoline demand, four-week, on the year | −0.796% | record only |

Against five-year averages: crude level, gasoline 1% above, distillate **3% below** (5% a week earlier), so stocks are rebuilding from a thin base [EIA summary.txt].

SPR series low: the 12/16 check put week 12/11 lowest since 8/20/1982; this print is lower still.

## 3. ICE last-trade date: CONFIRMED 12/30

ICE's own Brent expiry page (ice.com/products/219, one ordinary request, 14:34 EST, HTTP 200): **Feb27 last trade 12/30/2026**, final settlement 12/31. Mar27 last trade 1/29/2027; Apr27 2/26/2027. Matches the vendor and `brent_pin.py`. The pin moves to BZH27 after 12/30.

## 4. Basra: are exports running?

| Label | What | By whom | Limit |
|---|---|---|---|
| **ESTABLISHED: an official on-record denial of any stop** | "No stoppage in oil exports" from today's attacks; exports continuing; more attacks "will certainly" hurt exports later | Oil Ministry spokesman Salim al-Rikabi to Shafaq News, stamped 12/23 18:18Z (13:18 ET), page read | An interested party's statement, not a measurement. No volume. One outlet read |
| Same direction | Southern exports continue | Oil and port sources, Reuters, seen only as a Newsquawk headline (on its feed 18:22Z) | Reuters page not found |
| Same direction | Affected "to a limited degree", continuing | Defence Ministry spokesman, Sky News Arabia (FALCON 12/23) | Not an oil official; terminal or ship-to-ship not stated |
| **ONE-SOURCE, contradicted** | Iraq "was not able to export oil today" | One unnamed security source to Al Jazeera, read at two relays (964media 16:55Z; Iraqi News 17:17Z, headline "halts oil exports") | No length, no terminal named; earlier than the ministry's denial |
| **ONE-SOURCE** | Observed loadings about 2.2 mb/d over two weeks | BigMint 12/21 (FALCON 12/22) | Provider, dates, cause not stated; my searches did not find it |
| Reported | The attacks affected the ship-to-ship loading area | Basra province security head (dpa 12/23, read) | No length or volume |
| **UNKNOWN** | Barrels actually loaded today or this month; when ship-to-ship work restarts; any Basra Oil Company or SOMO statement on 12/23 | | SEARCH-NOT-FOUND, 14:34 to 14:43 EST |

**Added 14:48 EST, ONE-SOURCE (Shafaq News, unnamed sources, 12/23 19:16Z, page read):** Iranian officials told Hadi al-Amiri the attacks would stop only if Baghdad ends its pressure on border crossings, airports and Iran-aligned militias; the prime minister rejected that. If true, more attacks follow and the "down" case in §5 is less likely. HAWK and FALCON grade attribution. The ministry's denial was re-read in Shafaq's English edition (19:07Z).

**BG-02: NOT MET.** Tested first, by the desk rule. The Al Jazeera line is a claim of a stop for one day, states no 24 hours, comes from one unnamed source, and the ministry denies it. No measured fall in Gulf exports, no laden hull lost.

**FALCON's two questions.** (a) *Second source for a December fall:* **none held.** What I hold points the other way or explains noise: SOMO rolled about 30M barrels from November into early December, with congestion and delays of up to two weeks expected (Reuters via Baird 11/30, read); November was 3.292 mb/d (Kpler, provisional); early counts are revised up. (b) *Does my loading assumption carry a reduction?* **No.** Iraqi loadings stay at the November level, flagged UNVERIFIED for December. A "limited" effect with no figure is not a number.

**Sites, one ordinary browser-name try each, 14:34 EST, not retried:** oil.gov.iq, boc.oil.gov.iq (security-check page), somooil.gov.iq, ina.iq (403 challenge), seatrade-maritime.com (403 block page), sabq.org (403), alhurra.com (429), www.eia.gov (403).

## 5. Forward view (unscored)

| Expectation | Odds | Horizon |
|---|---|---|
| February's window read is between 87 and 95 | about 70% | Tue 12/29 window |
| At least one window at 95 or above | about 20% (12/22: 55%) | 12/24 to 12/29 |
| A stated Basra crude stop of 24 hours or more | about 7% (FALCON: 6%) | 12/29 |

- **Why:** the price gave back the ship premium in one session on a sentence about US intent. The market is pricing intent and stocks, not hulls.
- **The alternative:** a hit on a loading berth or a laden crude tanker, or owners refusing Basra. Iraq's own ministry now warns that repeated attacks will cost exports.
- **What would change my mind:** a stop stated by the Basra Oil Company or ministry with a length (up); the Amiri visit to Tehran producing an exemption for Iraqi oil (down).
- **What I got wrong on 12/22:** 55% for a 95 print leaned on one day's momentum.

## 6. COT #21, as-of Monday 12/21 (GATE-BRENT-COT-35B)

Raw CFTC file `f_disagg.txt`, first print, one request at 15:31:00 EST 12/23, HTTP answered, in-row report date 2026-12-21, code 067651. Instrument output: [cot_grade.txt](cot_grade.txt).

| Item | #21 (12/21) | #20 (12/16) | Change |
|---|---|---|---|
| Managed-money gross shorts | 140,520 | 143,632 | −3,112 |
| Managed-money gross longs | 150,200 | 142,987 | +7,213 |
| Net | +9,680 | −645 | +10,325 |
| Open interest | 1,826,935 | 1,832,155 | −5,220 |
| Shorts as share of open interest | 7.6916% | 7.8395% | −0.1479 point |

| Leg | Test (frozen base 122,904.5) | Read | Result |
|---|---|---|---|
| A | ≤109,164 SPENT · 109,165 to 118,325 NO-VERDICT · ≥118,326 NOT-SPENT | 140,520 | NOT-SPENT, 22,194 above the floor |
| B (gating) | ≤4.909% SPENT, unrounded | 7.691570855% | NOT-SPENT |

**Joint verdict: NOT-SPENT**, fifteenth in a row (twice-weekly since 12/16, so the count is not comparable with the weekly ones). Consequence as registered: base-case sizing within cap; nothing changes. The band describes positioning and has never been shown to predict price. The positions predate Wednesday's price fall.

**Next:** no Friday 12/25 release is on the CFTC list; the next listed is Wednesday 12/30. Which as-of date it carries was not read.
