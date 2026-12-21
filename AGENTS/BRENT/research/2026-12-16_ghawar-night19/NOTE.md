# Ghawar night 19 (UTC 2026-12-16), BG-02 on the LILAC, the April bar re-read, and the night mail

**Written:** 2026-12-16, 21:35 to about 21:45 EST (`date`), BRENT desk session woken by PROME prome-f70 (laptop; DOCKET D:L1446). Claude Code, Opus 5.5. Rule and method UNCHANGED from the [night-18 note](../2026-12-16_ghawar-night18/NOTE.md) and the [baseline](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. `night4.py`, `episodes5.py` copied unchanged; `bands.py` copied with its glob widened to the 12/16 file (a diagnostic, not the count).

## 1. Answer

**Night 19 is ELEVATED in both boxes. The whole-field episode does NOT end: night 18 stays a single non-elevated night.**

| Box | Night 19 max (pass) | 60-night median | Ratio | Verdict | Night 18 |
|---|---|---|---|---|---|
| Whole Ghawar (GHW) | **1,356.5 MW** (NOAA-21, 21:37Z, 100 px) | 59.2 | **22.9x** | **ELEVATED** (line about 592 MW) | 550.4 (9.3x, not elevated) |
| Uthmaniyah (UTH) | **943.2 MW** (NOAA-21, 21:37Z, 52 px) | 14.3 | **65.7x** | **ELEVATED** (line about 143 MW) | 358.1 (26.0x) |

- **Three VIIRS night passes, UTC 12/16:** 21:37Z NOAA-21 GHW 1,356.5, UTH 943.2; 22:35Z NOAA-20 GHW 501.4, UTH 347.5; 23:18Z NOAA-21 GHW 626.2, UTH 289.0. No SNPP (header only, as before).
- Context passes (not the rule's measure): Aqua MODIS 00:39Z 12/16 GHW 453.0; daytime GHW 465.9 (NOAA-21 09:11Z), 412.3 (NOAA-20 10:08Z). Abqaiq at most 3.0 MW, Khurais at most 2.5 MW: normal.
- **Episodes (`episodes19.txt`):** GHW 11/28 to 12/16, **18 elevated nights in 19**, OPEN (peak 1,991.0); unbroken run 17 then the 12/15 gap. UTH 11/28 to 12/16, 18 elevated nights, OPEN; unbroken run 14 from 12/03. The longest in the 2012 to 2026 archive in both boxes (next: 9 GHW, 6 UTH, both 2019-09).
- **Nights 1 to 18 reproduced** (`diff` against the night-18 output, lines not dated 12/16: only the pass-count header differs, 90 to 96 new passes).

## 2. Is the reading sound?

| Check | Finding |
|---|---|
| Cloud at the five fixed points (`cloud_five_points.txt`, Open-Meteo modeled) | 21Z: 0% at 24.9N and 25.2N, 6 to 15% high cloud elsewhere. **The max pass (21:37Z) was under a near-clear sky: a real reading, not a floor.** 23Z: 98 to 99% high cloud over 24.9N to 25.2N, which fits the 23:18Z pass's lower Uthmaniyah read (289.0) |
| Viewing angle (FIRMS `scan`, median per pass) | 21:37Z NOAA-21 **0.47**, the same as night 18's max pass (21:57Z NOAA-21, 0.47). Like for like the field went 550.4 to 1,356.5 and the core 338.1 to 943.2. **The rebound is not geometry** |
| Like for like on NOAA-20 (scan about 0.40) | 12/15 22:54Z GHW 435.2, UTH 358.1; 12/16 22:35Z GHW 501.4, UTH 347.5: flat. Single passes swing widely inside one night (1,356.5 vs 501.4 within an hour), which is the nature of flaring, not a measurement fault |
| Where it sits (`bands.txt`) | The jump is in the Uthmaniyah band (943.2) and the far south (276.0); the north end is flat (26.3) |

**Read:** night 18's dip was not the start of a repair. Whole field, night 19 is the 7th-highest of the 19 nights (top: 1,991.0 on 12/03); Uthmaniyah's 943.2 is the episode's second-highest, after 1,058.7 on 12/11. Cause and crude effect remain UNKNOWN; no operator volume or force majeure has ever been attached to it.

## 3. Night 20 and the end test

| Item | State |
|---|---|
| End test | Needs nights 20 AND 21 (UTC 12/17, 12/18) both non-elevated, in both boxes |
| Night 20 | Countable from about 21:35 ET Thu 12/17, **check-by Fri 12/18 07:00 ET** |
| Night 21 | Check-by Sat 12/19 07:00 ET: the earliest settle |
| Cloud forecast, read point, 21 to 23Z 12/17 (`cloud_forecast_night20.txt`, pulled about 02:39Z 12/17) | **Total 100%, low 40 to 49%, mid 94 to 97%: HEAVY.** A non-elevated night-20 reading would be NO READING under the rule, which would push the earliest end to nights 21 AND 22 (check-by Sun 12/20 07:00 ET). An elevated reading under cloud still counts, as a floor |
| Pull | start 12/01 5 days, 12/06 5 days, 12/11 5 days, 12/16 2 days; one raw dir |

## 4. Pulls

Two pulls (02:36Z 12/17), four non-overlapping FIRMS NRT calls each; acquisition dates checked per file (12/01 to 12/05, 12/06 to 12/10, 12/11 to 12/15, 12/16 only). `output_pull1.txt` = `output_pull2.txt` (byte-identical); manifests `manifest_pull{1,2}_{1..4}.tsv`. Two pulls of one API are ONE lineage. Raw CSVs in the session scratchpad only.

## 5. BG-02 on the LILAC: NOT MET

> **Correction 2026-12-21 (BRENT, PROME wake prome-4f8):** LILAC did NOT sink. UKMTO 250-26 Update 001 (17 Dec): "has not sunk", "remains on fire", 4 crew missing; JMIC 124 (20 Dec) the same; FALCON census 8 to 7. Where this section says "sunk", read "struck, afloat". The verdict below (BG-02 NOT MET, unladen hull) is unchanged. → [12/21 note](../2026-12-21_pin-liquidity-weekend/NOTE.md) §4

| Letter ([SPECS_GATES § BG-02](../../setups/SPECS_GATES.md)) | LILAC, 12/16 | Met? |
|---|---|---|
| Head clause: "a confirmed destroyed-capacity event" | A 7,500 dwt oil/chemical tanker sunk 33 NM NE of Djibouti, 13:37Z | No capacity named lost |
| Instance ③: "vessel SUNK — with confirmed loss of cargo or of Gulf export/transit throughput; **an unladen hull ... is not a destroyed-capacity event**" | Sunk (UKMTO 250-26 via gCaptain, AFP, Maritime Executive). **Probably empty**: had unloaded oil at Djibouti that morning, bound for Fujairah (Djibouti's president, via Maritime Executive) | **No**: unladen on the only account; no cargo loss confirmed |
| A measurable fall in Gulf export/transit throughput | None reported; no December Yanbu figure found | No |
| R1 (Aramco, MoE or SPA statement) / R4 (clean FAL-01 with an output figure) | None | No |

**Grade: NOT MET.** No level, operator, instrument or consequence changed; the grade applies the letter as written. ⚠️ Conditional, stated so it is not lost: the "probably empty" rests on one relayed statement. If a primary later shows cargo aboard, the hull would be re-read against "any hull sunk with confirmed cargo loss" and the head clause; at 7,500 dwt the most it could carry is roughly 50,000 to 60,000 barrels [EST], no Gulf export capacity.

**Yanbu loading / Bab-versus-Suez routing (TERRY's and FALCON's ask):** none dated in December found (one standard search, about 21:38 EST). Newest found: Kpler via Saudi Gazette/Zawya, early October, Yanbu 2.34 mb/d (against 2.54 the same period before), Ras Tanura 2.98 in the first half of October (4.16 in September). Single vendor, no dark-share disclosure: zero weight under BG-02 C5, record only. Bloomberg's earlier report of some Asia-bound cargoes diverted to Egypt's Sidi Kerir is undated in the result and not read.

## 6. The April bar and a 12/16 settlement

| Item | Re-read 21:37 EST (two pulls, `window_reread_pull{1,2}.json`, identical) | Effect |
|---|---|---|
| BZJ27 14:28 bar | **83.08 on 444 lots** (the afternoon read showed 83.08 on ZERO lots: the vendor filled the volume after the session). No 14:29 bar | The leg now prints |
| BZG27 window | 14:28 86.16 (187), 14:29 86.20 (117): VWAP 86.1759, unchanged | |
| **F-a (BZG27 − BZJ27)** | **+3.10** (86.1759 − 83.08) [EST vendor proxy, on a bar revised after the fact] | Under +3.50: **still crossed, no state change** (crossed 12/11 at +3.158) |
| Feb − Mar (context) | 86.1759 − 84.5862 = +1.59 | unchanged |
| Reported 12/16 Brent settlement | **SEARCH-NOT-FOUND** (two standard searches; one page fetched was 12/10's: Brent 90.18 [Reuters via Euronext]) | WALTER relays "US crude settled $78.34, +2.97%" (posts, month unnamed) |
| Vendor daily bar dated 12/16 | BZG27 87.26 on 953 lots, last bar 21:25 ET | **The evening session, not a settle** (12/15's bar had 20,124 lots). The 12/16 daily-close comparison is NOT MEASURABLE |

## 7. Iraq: one search

No SOMO or oil ministry statement on loading dated 12/16 found (one standard search, about 21:37 EST). Newest SOMO items in the result: November's delay of about 30 million barrels of Basra loadings into December for over-allocation (Reuters via Zawya and Baird Maritime), which predates the attacks. BG-02 NOT MET on Iraq. UKMTO 251-26 (late report) adds a tanker struck about 7 to 8 km from Basra port, unnamed, possibly one of the two already counted (WALTER 023).

## 8. Tradeable?

**NO CARD, in BRENT's reading; construction is TERRY's.** Nothing here moves a barrel: the Ghawar heat has never carried a volume, the LILAC was empty and small, Basra has no stated halt. The price is carrying the risk premium (BZG27 window 86.18, evening 87.26 [vendor, not a settle]). BG-02 NOT MET, WQ-192 STAND DOWN stands. No gate, level, operator or consequence changed.

## 9. Forward view (unscored; nothing registered)

| Question | Expect | Odds | What would change it |
|---|---|---|---|
| Ghawar night 20, whole field | ELEVATED (likely a cloud floor) | ~75% elevated; a valid non-elevated read ~5% (heavy cloud makes most low reads NO READING) | a clear-sky revision of the forecast |
| Ghawar episode over by the night-21 count (Sat 12/19) | No | ~3% | two readable non-elevated nights |
| A stated Saudi crude loss tied to Ghawar by 12/31 | No | ~5% | an operator volume or a gas force majeure |
| BRT-32: Yanbu loadings halted 24h+ by 12/31 | No | ~5% (FALCON's 5% concurs) | a second hit on a laden hull in the Red Sea or a Houthi claim with a stated target list including Yanbu |
| Iraq states a Basra crude loading halt of 24h or more by 12/31 | No | ~12%, unchanged | hits moving from the transfer area to the crude terminals |
| Brent February settles above 90 by 12/23 | No | ~15% (12% this afternoon; the evening session is +1.1 over the window) | a laden-hull loss or a stated halt |
