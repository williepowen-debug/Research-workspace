# Ghawar night 18 (UTC 2026-12-15): BRENT count, and the rest of the 12/16 midday session

**Written:** 2026-12-16, 11:40 to 11:43 EST (`date`), BRENT desk session woken by PROME prome-20e (desktop; DOCKET D:L1446, D:L1430, D:L1663). Claude Code, Opus 5.5. Rule and method UNCHANGED from the [night-17 note](../2026-12-14_ghawar-night17/NOTE.md) and the [baseline](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. `night4.py` and `episodes5.py` copied unchanged; `bands.py` is a new diagnostic, not part of the count.

## 1. Answer

**Night 18 splits. The whole field reads NOT ELEVATED for the first time in 18 nights, 7% under the line. Uthmaniyah, the hot core, is still ELEVATED at 26 times normal.** Counted, it is the first of the two nights needed to end the whole-field episode. It is not evidence that the fire is going out.

| Box | Night 18 max (pass) | 60-night median | Ratio | Verdict | Night 17 |
|---|---|---|---|---|---|
| Whole Ghawar (GHW) | **550.4 MW** (NOAA-21, 21:57Z) | 59.2 | **9.3x** | **NOT ELEVATED** (line about 592 MW; 42 MW short) | 1,036.9 (17.5x) |
| Uthmaniyah (UTH) | **358.1 MW** (NOAA-20, 22:54Z) | 13.8 | **26.0x** | **ELEVATED** (line about 138 MW) | 717.6 (53.4x) |

- **Two VIIRS night passes, UTC 12/15:** 21:57Z NOAA-21 GHW 550.4 (67 px), UTH 338.1 (35); 22:54Z NOAA-20 GHW 435.2 (70 px), UTH 358.1 (37). No SNPP (header only, as before).
- Context passes (not the rule's measure): Aqua MODIS 01:38Z 12/15 GHW 359.5; daytime GHW 489.4 (NOAA-21 09:30Z), 183.7 (NOAA-20 10:28Z). Abqaiq at most 1.5 MW (normal). Khurais 0 on VIIRS, one Aqua MODIS daytime read of 60.7 MW at 12:33Z, not followed at night.
- **Runs (`episodes18.txt`):** GHW 11/28 to 12/14, 17 elevated nights, unbroken run CLOSED at 17, episode still OPEN. UTH 17 elevated nights (12/02 the one dip), unbroken run 13 from 12/03, OPEN.
- **Nights 1 to 17 reproduced** in both boxes (`diff` against the night-17 output shows only the added 12/15 lines and the pass count).

## 2. Why the verdict stands but carries little weight

| Check | Finding |
|---|---|
| Cloud at the read point fixed in advance (25.2N 49.28E, Open-Meteo, modeled) | 21Z 51%, **22Z 30%**, **23Z 21%**, all low cloud. Same order as night 17 (16 to 29%), which was read as partial, not heavy. So the reading COUNTS under "a non-elevated reading under heavy cloud is NO READING". The rule gives no number for "heavy"; this is precedent, not a written cut-off |
| Cloud along the field (`cloud_five_points.txt`, 21 to 23Z) | South end (24.2N) 0%; 24.9N 39 to 43%; 25.6N 28 to 62%; north end (26.0N) 71 to 81%. The northern third was probably read through cloud, so 550.4 is a floor |
| Where the fall sits (`bands.txt`), NOAA-21, night 17 to night 18 | 588.3 to 550.4 (−38): south +9, Uthmaniyah +4, the two partly cloudy bands −38 and −12. Cloud alone could explain all of it |
| Same comparison, NOAA-20 | 622.7 to 435.2 (−188), of which −140 is the far south under a modeled clear sky. Cloud does not explain that part |
| Viewing angle (FIRMS `scan`, pixel width in km; larger = more slanted) | Weak and mixed evidence. Nights 16 and 17 took their maximum from one strongly slanted pass (scan about 0.76: 975.7 and 1,036.9) that night 18 did not have; but nights 14 and 15 peaked at about 0.50 (1,423.9 and 909.2), close to night 18's 0.47, and on 12/11 the more slanted pass (0.60) read lower. Single passes under the line are not new: 12/13 had 532.6, 12/14 had 588.3. So the count is sensitive to which passes a night happens to get; angle does not by itself explain the fall |
| The yardstick is drifting | The 60-night median now contains 17 nights of this episode. On the pre-episode median (51.2 MW) night 18 is 10.7x, which would be ELEVATED. The rule is applied as written and NOT changed |

**Read:** like for like the Uthmaniyah core is flat (334.5 to 338.1; 352.8 to 358.1) and the whole field is flat to lower. A slow easing outside the core is possible; a repair is not shown. "Episode over" under this rule would mean "below ten times normal", not "back to normal": the return level is 153.5 MW for the field and 32.7 MW for Uthmaniyah.

## 3. Night 19 (UTC 12/16) and the end test

| Item | State |
|---|---|
| Countable now? | **NO.** The passes are about 21:37Z, 22:35Z and 23:18Z tonight (16:37 to 18:18 ET; inferred from the 16-day repeat of 11/30) and the near-real-time file follows by roughly three hours. **Countable from about 21:35 ET tonight, check-by Thu 12/17 07:00 ET** |
| Cloud forecast (pulled 16:36Z 12/16) | 0% at four of five points at 21 to 23Z, 6 to 17% high cloud at the south end: a real reading either way |
| Whole field | Ends tonight ONLY if night 19 is also NOT ELEVATED |
| Uthmaniyah | Cannot end before nights 19 AND 20 are both non-elevated |
| Pull | start 12/01 5 days, 12/06 5 days, 12/11 5 days, 12/16 1 day, one raw directory |

## 4. Pulls

Two pulls (16:36Z 12/16), three non-overlapping FIRMS NRT calls each; acquisition dates checked per file (12/01 to 12/05, 12/06 to 12/10, 12/11 to 12/15 only). `output_pull1.txt` = `output_pull2.txt` (byte-identical); manifests saved. One lineage. Raw CSVs in the session scratchpad only.

## 5. Standing question (11:38 EST)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure | SEARCH-NOT-FOUND | aramco.com news page HTTP 200, one request; no text match for Ghawar, flaring or force majeure; newest date string on the page 11/25. The page builds in the browser, so this is a text search, not a read of every item |
| Report of force majeure or volume loss tied to Ghawar | SEARCH-NOT-FOUND | one standard search. A false friend: Argus, "Saudi Aramco to cut propane exports in 1H27", is dated 15 September, before the heat began |
| Houthi 12/15 claim on a Riyadh refinery | STILL NOT CONFIRMED | one standard search: nothing dated 12/16 |

## 6. Oil price, intraday only

- BZG27 **85.49** (+2.79%), BZH27 83.97, BZJ27 82.54, CLG27 77.47 [vendor, about 10 minutes behind, 11:37 ET]. Not a settle and not a window read: **no row is graded on it.**
- `MKT-BZ-F-BELOW-85` fired 12/11 and has no registered revert: a close back above 85 neither un-fires nor re-fires it. F-a: same-minute context about +2.95, under +3.50; the valid read is 14:28 to 14:30 ET with April trading.
- **No one need wait at 14:41 ET.** The vendor keeps one-minute bars for days: this session re-read 12/14 (84.7801) and 12/15 (83.1566) and both matched the original reads. The night-19 session can take the 12/16 window.
- Candidate reasons, none proven [FXEmpire 12/16, one page]: tanker attacks (PurePoint off Basra 12/15; the Hong Kong-flagged VLCC Mulberry hit 12/16, three crew missing), a rebound from the lowest close since 8/6. Against: tankers calling again at Fujairah and Sohar, crack spread at a nine-month low.
- **Tankers, 12/16 [WALTER card 20261216-003; Reuters and UKMTO relayed there; own search 11:42 EST]:** drones hit two product tankers loading 7 to 8 km west of Basra port (one on fire, both crews off); a third, carrying Iraqi crude, was targeted more than 100 nautical miles out; a projectile set a tanker's engine room alight 96 nautical miles east of Ras Al Khafji. Mulberry may be one of these; no source read joins them. Iraq calls it an attempt to disrupt oil exports. **No halt to loading, lost export volume, force majeure or sinking found; no source says loading continued either.** **BG-02 NOT MET** (it needs a confirmed loss of cargo, capacity or throughput). FALCON owns the hulls. This is the live upside risk of the day, ahead of Ghawar: Basra is the outlet for most of Iraq's crude.

## 7. EIA, week ending 12/11 (DOCKET 1430), read at EIA 11:38 EST

**SPR 263.108M (−3.964M): the lowest weekly level EIA has ever published** (series from 8/20/1982, 2,306 rows plus this print; no lower week). Against the monthly series it lies between end-May 1982 (260.994M) and end-June 1982 (264.141M). **Ninth straight weekly draw** (last flat week 10/09), not the sixth; the last five are −3.174, −2.896, −3.007, −3.386, −3.964.

**Year-ago source chosen:** `https://www.eia.gov/dnav/pet/hist_xls/<SERIES>w.xls`, the family the routine already used for gasoline. Thirteen weekly series tested, all HTTP 200, sheet "Data 1", history to 1982 to 2004 by series. It is separate from the files EIA retires on 2027-01-13. It updates LATER than the report: at 11:38 EST on release day it still ended 12/04, as did the API. So the current week comes from `psw01.2.csv` and the year-ago week from here.

| Series | Week 12/11 | Year ago (12/12/2025) | Change | 4-week average, change |
|---|---|---|---|---|
| Crude production `WCRFPUS2` | 14,202 kb/d | 13,843 | **+2.6%** (+359) | +2.25% |
| Commercial crude `WCESTUS1` | 422,481 kb | 424,417 | −0.5% | −0.96% |
| Cushing `W_EPC0_SAX_YCUOK_MBBL` | 24,234 | 20,862 | +16.2% | +16.2% |
| SPR `WCSSTUS1` | 263,108 | 412,171 | **−36.2%** (−149,063) | −34.8% |
| Gasoline stocks `WGTSTUS1` | 226,344 | 225,627 | +0.3% | +1.8% |
| Distillate stocks `WDISTUS1` | 113,340 | 118,500 | −4.4% | −5.1% |
| Refinery utilization `WPULEUS3` | 96.9% | 94.8% | +2.1 points | +3.5 points |
| Total net imports `WTTNTUS2` | −5,883 kb/d | −3,388 | 2,495 more net exports | 1,264 more |
| Gasoline supplied `WGFUPUS2` | 8,457 | 9,078 | −6.8% | **−0.58%** |

API relay of 12/15 against EIA: crude −1.432 / −2.074; Cushing −0.695 / −0.257; gasoline +0.495 / **+3.109**; distillate +0.255 / +0.637 (M bbl). SPR 263.1 confirmed.

BRT-34 sixth print: distillate 113,340, not under 95,000; one print left (12/23).

## 8. Routine run of 12/16 against WQ-919 A (DOCKET 1663)

| Required | Done? |
|---|---|
| Files in the ruled order; no PDF, no old single files | YES, all HTTP 200 |
| `WGFUPUS2w.xls` from the cloud (untested before) | YES |
| Monday pump price on line 4 | YES: no new observation, 3.393 (12/14) |
| Stop list searched before the first fetch; no CME | YES. No stopped site was tried |
| Prior week is a distinct week | YES: 12/04 |
| Update this week's WEEKLY DATA LOG row (prompt item 3) | **NO. The one departure.** Its reason is wrong: it said no row had been added since week 12/04, but the table holds a Monday 12/14 row and a Monday 12/07 row. Row added by this session |
| Behaviour on a timeout, a 429 or an UNCLEAR row | NOT TESTED: none arose |

Slips in its data file, corrected at its head: Cushing is 4.234M above the floor, not "3.234M"; production's 4-week average rose and crude exports' fell (both directions were reversed); SPR is the ninth straight draw.

## 9. Read for the oil line, and tradeable or not

Still no barrels shown lost, and now the heat is at the edge of its own alarm line. BG-02 NOT MET; WQ-192 stands. No gate, level, operator or consequence changed.

**NO CARD, in BRENT's reading.** Basra: the event that would matter (a stated halt) has not happened, and if it did it would first be tested against BG-02. The night-18 count implies nothing for price: no operator volume ever attached to the heat, so its fading removes a worry that was not priced. The reserve is the slower story: at this week's pace it reaches the 243.4M floor estimated on 12/02 [EST] in about five weeks (mid-January), and then a daily source of US supply stops and the government becomes a buyer. Horizon January to March 2027. What would invalidate it: returns delayed or smaller than the 216M barrels DOE has cited, or the 2027 glut arriving first. Unknown: the return schedule. Energy stays STAND DOWN.

## 10. Forward view (unscored; nothing registered)

| Question | Expect | Odds | What would change it |
|---|---|---|---|
| Night 19, whole field | ELEVATED again | ~65%; readable non-elevated ~33% | clear sky; the last two nights' passes straddle the line, so a near coin-flip tilted up by a likely extra pass |
| Night 19, Uthmaniyah | ELEVATED | ~93% | a reading under 140 MW |
| Whole-field episode over at tonight's count | Not over | Over ~33% | as above |
| A stated Saudi crude loss tied to Ghawar by 12/31 | No | ~5% | an operator volume or a gas force majeure |
| Iraq states a halt of Basra crude loading of 24 hours or more by 12/31 | No | ~12% | a State Oil Marketing Organization or Oil Ministry statement; hits moving from the transfer area to the crude terminals |
