# BRENT, Wed 2026-12-16 afternoon: settle window, Iraq reconciliation, threshold-table refresh

**Written:** 2026-12-16 14:46 EST (`date`). Second session of the day (PROME wake prome-20e, desktop, on Will's word; D:L1446). Claude Code, Opus 5.5. Morning record: [night-18 note](../2026-12-16_ghawar-night18/NOTE.md). Ghawar night 19 was NOT read.

## 1. The 14:28 to 14:30 ET window, 12/16

Basis: yfinance one-minute bars, volume-weighted over two bars [EST vendor PROXY, not a settlement; no reported settlement found]. Two pulls, 14:43:03 and 14:44:53 ET, the same window values (`window_pull1.json`, `window_pull2.json`).

| Read | 12/16 | 12/15 | Change | Grade |
|---|---|---|---|---|
| BZG27 (Brent February) | **86.1759** (304 lots) | 83.1566 | **+3.02 (+3.6%)** | above 85. `MKT-BZ-F-BELOW-85` stays **FIRED** (12/11): no registered revert, so it neither un-fires nor re-fires |
| F-a, BZG27 − BZJ27 | **NOT MEASURABLE** | not measurable | | BZJ27 printed one bar, 14:28 at 83.08 with ZERO volume. REGISTRY header ⑤ precedent (9/28): a leg with zero window volume is not measurable. F-a stays crossed from 12/11, its only valid read |
| Same minute, context only | 86.16 − 83.08 = +3.08 (14:28) | +2.62 (16:59) | wider, still under +3.50 | no grade |
| BZG27 − BZH27 | +1.59 (84.5862, 250 lots) | +1.37 | +0.22 | context |
| BZG27 − CLG27 | +8.23 (77.9437, 3,712 lots) | +7.46 | +0.77 | context |
| Diesel margin, HOG27×42 − BZG27 | 49.69 | 48.24 | +1.45 | context |
| Gasoline margin, RBG27×42 − CLG27 | 23.10 | 21.36 | +1.74 | context |

**Re-read tonight:** in the vendor's five-day file the last April bar of each day carries zero volume, so the zero may be a vendor artifact that fills in later. If 14:28 shows volume tonight, F-a becomes measurable, at about +3.1: under the line, no change of state.

**Why it rose [Reuters via Korea Times, page read; prices there 12:55 ET]:** a surprise US crude draw (−2.1M barrels against +0.86M expected) and tanker attacks; a forecast 2027 surplus capped it. The share owed to each is unknown. **Read:** about two sessions of the fall came back, led by the front month and by Brent over WTI, with product margins up too. That is a risk premium returning, not a shortage shown: no barrel is reported lost.

## 2. Wednesday routine (WQ-919 A): ran, not re-run

It fired 16:08Z (11:08 ET) today and committed `c9c60882ae` (week ending 12/11). BRENT's morning session read it: complies, one departure (it skipped its weekly log row; filed by BRENT). DOCKET line 1663 was closed at 11:47 ET on that read. Nothing was owed here; a second run would have filed the same week twice. Next: Thursday 12/17 14:15 ET.

## 3. Iraq, reconciled to HAWK

| Point | State at about 14:28 ET |
|---|---|
| Government statement | **Exists** (HAWK had it at 11:59 ET: prime minister's office, via Anadolu and Reuters). Read in full here at 964media, which carries it as a Security Media Cell statement, the commander-in-chief's media office (Attaqa). It calls the hits an attempt to disrupt oil exports, says the ships include ones contracted by the State Oil Marketing Organization (SOMO), names SUMER as carrying Iraqi crude, blames nobody, and is **silent on loading** |
| My morning record | Section 6 already carried 'Iraq calls it an attempt to disrupt oil exports', relayed, without naming a statement. What I searched for and did not find was a statement ON LOADING. That is still so |
| SOMO or oil ministry on loading | **SEARCH-NOT-FOUND**: four searches (English and Arabic), five pages opened in all. The ministry confirmed the 12/15 PurePoint hit; a ministry source told Reuters today's two ships carried PRODUCTS and were hit during loading, in the ship-to-ship transfer area |
| False friend | 'Loading operations are continuing as normal' (ministry spokesman, Bloomberg) is from **16 July 2026**, not this week |
| Size at stake | SUMER is a small ship: about 200,000 barrels [Attaqa, citing the ministry, 2023]. Not reported sunk |
| BG-02 | **NOT MET**: no confirmed loss of cargo, capacity or throughput |
| HAWK's gap | No HAWK or FALCON falsifier names an Iraqi loading loss (KB-HAWK-645). BRENT's BG-02 does cover it: a measured fall in Gulf exports, confirmed by an operator or state with a figure. So the oil side is covered; whether HAWK wants a letter of its own is HAWK's call |

Not in the morning record: Iran's Guards say four tankers are on fire in the Strait, two during ship-to-ship transfer and two on mines. **Claim only**; Reuters could not verify it. FALCON's.

## 4. Mail: 5 of 5

| From | Used for |
|---|---|
| DAEDALUS | NEXUS brief tension (2) brought to the night-18 split. Threshold table refreshed, section 5 |
| FALCON | PortWatch sentinel updated. I have no dated Basra loading read to give back |
| YURI | The US refused the Russian diesel (Lavrov 12/15): logged on the General License 135 row and the diesel-buffer theme. The LPG ban and the ceasefire ORDER logged; the order names no refinery, port or ship |
| WALTER 009 | Rezaei's claimed order: claim only, no act found, logged. FALCON grades |
| WALTER 013 | Shipping count 167 incidents, 27 deaths, logged |

## 5. Threshold table (DAEDALUS C, overdue since 12/09): DONE but three rows

26 live rows in `workbook/REGISTRY.tsv` re-read today and re-dated (COT to its 12/11 grade). Observation only: no level, operator, instrument or state moved.

| Row left past its budget | Dated reason, 2026-12-16 |
|---|---|
| DIESEL-CRACK | Its test is a net change on a construction nobody has recovered (9/8 note). A level read would not verify it. Retire or re-specify: a decision, not a refresh |
| EU-STORAGE | Not pulled today |
| TANKER-LIVENESS | Graded only when a candidate trade is live; none is |

**One line on the wrong side since the 10/02 stamp:** Cheniere 302.12 [vendor, 14:45 ET] is above `MKT-LNG-ABOVE-285`. It is an analyst-target marker with no action attached. Natural gas 3.90 is a dime under its 4.00 line.

## 6. Forward view (unscored) and tradeable or not

| Question | Expect | Odds | Why | What would change it |
|---|---|---|---|---|
| Brent February settles under 83.17 again by Wed 12/23 | Not | ~35% | attacks are daily and stocks drew; against: forecast 2027 surplus, Gulf price cuts | a quiet week at Basra and Hormuz |
| Settles above 90 by 12/23 | No | ~12% | needs a stated loss, not another hull | an Iraqi halt, a Saudi volume |
| Iraq states a Basra crude halt of 24 hours or more by 12/31 | No | ~12% (unchanged) | hits are on product ships in the transfer area, not the crude terminals; July's halt was brief and denied | a hit on a crude terminal; a SOMO statement |

**Tradeable? NO.** The one event with a supply mechanism is a stated Basra halt, and it has not happened; if it does, it is tested against BG-02 the same hour. Today's bounce has no confirmed lost barrel behind it. The STAND DOWN (WQ-192) stands; nothing here lifts it or sizes anything.

## 7. Sites

One request each under `research-bot/1.0`, all HTTP 200: 964media.com, attaqa.net, whbl.com, political.org (14:27 ET), koreatimes.co.kr (14:28 ET). No stopped site tried, no CME.
