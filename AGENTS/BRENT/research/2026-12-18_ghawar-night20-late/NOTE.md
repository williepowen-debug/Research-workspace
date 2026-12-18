# Ghawar night 20 (UTC 2026-12-17), counted LATE: NO READING; 12/18 settle window; LILAC; Basra

**Written:** 2026-12-18, 15:58 EST (`date`), BRENT, PROME wake prome-f62 (desktop; DOCKET line 1446). **LATE COUNT:** the check-by was 07:00 ET today. The session was interrupted once by a dropped connection and resumed; nothing had been written before the break. Rule and method unchanged from the [night-19 note](../2026-12-16_ghawar-night19/NOTE.md) and the [baseline](../2026-12-01_ghawar-firms-baseline/NOTE.md).

## 1. Answer

**Night 20 = NO READING in both boxes.** The satellites flew, their data is posted, and they recorded no heat at all anywhere in the fetch area, under heavy modeled cloud. The baseline rule treats such a pass as "unknown, not zero".

| Box | Night 20 largest pass | Grade | Night 19 (re-pull unchanged) |
|---|---|---|---|
| Whole Ghawar (GHW) | no detection on any pass | **NO READING** | 1,356.5 MW, 22.9x, ELEVATED |
| Uthmaniyah (UTH) | no detection on any pass | **NO READING** | 943.2 MW, 65.7x, ELEVATED |

| Night pass 12/17 (wide box 12 to 42N, 30 to 62E; `wide.txt`) | Detections in the swath segment | In the Ghawar fetch area | Nearest to Uthmaniyah |
|---|---|---|---|
| NOAA-21 21:20Z | 88 | 0 | 234 km |
| NOAA-20 22:16Z | 363 | 0 | 117 km |
| NOAA-21 22:58 to 23:01Z | 343 and 58 | 0 | 208 km |

- **Cloud at pass hours (Open-Meteo, modeled, re-pulled today, unchanged):** total 100% at 25.2N, 25.6N, 26.0N at 21Z to 23Z (mid 88 to 100%); 77 to 99% at 24.9N; 12 to 52% at 24.2N (`cloud_five_points.txt`).
- **Not a sign the flaring stopped.** A night with no detection anywhere in the area is rare but happens in ordinary times: 11 of 1,062 nights, 2024-01-01 to 2026-11-27 (`checks.txt`).
- **Correction to last night's label.** The 12/17 note said NOT POSTED. FIRMS lists detections only, so an empty Ghawar box cannot tell "not posted" from "posted, nothing seen". Last night's test looked only at the small box. The passes were 16:20 to 18:01 ET, hours before the 21:32 ET look, so they were PROBABLY already posted [INFERRED; not checkable now]. The wide-box check (`wide.py`) is now part of the count.

**Episode: OPEN, 18 elevated nights in 19 observed (11/28 to 12/16).** The end test now needs **nights 21 AND 22 (UTC 12/18 and 12/19) both non-elevated and observed**. Night 21 is countable from about 21:30 ET tonight, check-by Sat 12/19 07:00 ET; night 22 check-by Sun 12/20 07:00 ET, the earliest possible end.

## 2. Night 21 sky, and the daytime passes
- **Forecast at 21Z to 23Z 12/18: 0% cloud at four of the five points; 24.2N 50% at 21Z, 2% at 22Z** (`cloud_day_and_night21.txt`). A low reading tonight would COUNT. Night 22 forecast: 0% at all five.
- Daytime passes have been low: 12/17 GHW 175.7 and 59.5 MW under 20 to 58% thin high cloud; 12/18 GHW 15.6 and 10.4 MW under 50 to 91% mid cloud over the core. Day passes are not the rule's measure, and a 14.0 MW day pass on 12/09 was followed by 1,824.7 MW that night. They lower my odds a little; they grade nothing.

## 3. Settle window 12/18 (yfinance one-minute bars, 14:28 to 14:30 ET, volume-weighted closes; two identical pulls 15:53 EST) [EST vendor proxy]

| Measure | 12/18 | 12/17 |
|---|---|---|
| BZG27 window proxy | **90.0094** (387 lots) | 89.6635 |
| Brent reported settlement | **90.01 [Reuters, February named, via WALTER SIG-W-20261218-007] or 90.02 [CNBC], +0.36**; one cent apart, not an ICE page | 89.66 |
| WTI January | window 81.2298; reported settlement **81.25, −0.26** [CNBC] | 81.51 |
| Feb − Mar (BZH27 87.7737, 534 lots) | **+2.24** | +1.96 |
| Brent − WTI February (CLG27 80.6783, 5,569 lots) | **+9.33** | +8.75 |
| **Feb − Apr (F-a)** | **NOT MEASURABLE**: BZJ27 had no bar in the window. Indicative only, same-minute bars at 14:26 ET: 89.97 − 85.71 = **+4.26** (April 389 lots) | NOT MEASURABLE |

- MKT-BZ-F-BELOW-85 stays FIRED (no registered revert). F-a stays CROSSED from 12/11. The indicative +4.26 is back above the +3.50 line and under the +4.61 episode base; it is outside the registered window and changes no state.
- **Cause: reported, not established.** CNBC: "several attacks on tankers renewed concerns about supply disruptions in the Persian Gulf." Brent up while WTI fell, and a wider Feb − Mar, fit a Gulf-side premium [INFERRED]. January WTI is close to expiry, so its own fall is weak evidence.
- **No lost barrel, no loading halt** in CNBC, The National or Iraq Oil Report (read 12/18).

## 4. BG-02 on the LILAC: NOT MET
No claim and no official attribution found (one search, 15:51 EST; newest reports 12/16 to 12/17). Djibouti called speculation premature; a security firm told AFP the Houthis were "likely" [secondary]. The cargo had been discharged at Djibouti. The test turns on capacity or a laden hull lost, not on who fired, so an attribution alone would not meet it. No report found of a laden tanker sunk elsewhere.

### 4a. New claim on Saudi energy sites (12/18): CLAIM ONLY, BG-02 still NOT MET
The Houthis claimed on 12/18 to have hit an unnamed Eastern Province gas facility (one outlet names the Hawiyah gas plant, which lies in the Ghawar area), refineries at Riyadh and Jizan, and two power stations [Reuters and AFP via WALTER SIG-W-20261218-004; the Hawiyah name from a search summary, page not opened]. The Saudi-led coalition confirms only an attack on a Jazan electricity station. No damage, fire or lost output is reported by anyone found. FIRMS day passes on 12/18 (09:32Z, 10:13Z) show 15.6 and 10.4 MW in the Ghawar box and nothing at the Riyadh or Jizan boxes checked; the time of the claimed attack is unknown, so this neither confirms nor refutes it. **Consequence for tonight:** an elevated night 21 could be a new strike rather than the old episode, and heat alone cannot tell them apart. FALCON grades the claim.

## 5. Basra
- **First word on loading:** an unnamed SOMO official says the terminal "was not damaged" and "loading is proceeding normally" [Iraq Oil Report, article dated 12/18, on the 12/15 and 12/16 strikes; the statement's own date is not given]. No oil ministry statement found.
- **The 72-hour order** (12/15, three Kataib Hezbollah brigades) runs out today. Reports have fighters leaving Jurf al-Sakhar without clashes; sources differ on whether it is complete. The group rejects the order and has called for restraint [New Arab, Al Jazeera 12/17, secondary]. **No statement links the order to Basra loading.** Militia facts are FALCON's.

## 6. Forward view (unscored; no row registered)

| Call | Odds | Meaningful alternative | What would change it |
|---|---|---|---|
| Night 21 whole field ELEVATED | about 65% (was 70 to 75% for night 20) | a clear-sky low read: the first real sign of easing | the reading itself, tonight |
| Episode over at the night-22 count | about 12% | flares on at a lower level | two clear low nights |
| Brent February settles above 93 by 12/30 | about 25% | premium fades to under 85, about 22% | a laden hull lost, or a stated loading halt |
| A stated loading halt of 24 hours or more at any Gulf crude terminal by 12/31 | about 12% | hits continue without a halt | a ministry, SOMO or Aramco statement |

Why: the rise is a price for risk. Hits have not stopped a terminal, and before the attacks Gulf sellers were cutting prices. The 12/17 unscored call "above 90 on a settle by 12/23, about 45%" has come true by one or two cents, on relayed settlements.

**Investment read:** none supported. BG-02 is NOT MET, no barrel is shown lost, and energy is on stand-down (WILL_QUEUE 192).

## 7. Sources and stops
- FIRMS: two pulls 20:51Z 12/18, byte-identical, sixteen NRT calls each (four periods, four products); plus one wide-box pull. One API, one lineage.
- **Stop: www.cftc.gov**, HTTP 403 with a Cloudflare challenge at 15:46 EST, not retried ([COT note](../2026-12-18_cot19-20/NOTE.md)). World Grain and Crypto Briefing refused (403), not retried. Riviera timed out. IEA not tried. CME not contacted. Quartr not called.
