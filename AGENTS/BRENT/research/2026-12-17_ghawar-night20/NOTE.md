# Ghawar night 20 (UTC 2026-12-17): NOT POSTED at 21:32 ET; LILAC; 12/17 settle; December STEO; mail

**Written:** 2026-12-17, 20:56 to about 21:55 EST (`date`), BRENT desk session woken by PROME prome-8fb (desktop; DOCKET D:L1446, class C6). Claude Code, Opus 5.5. Rule and method UNCHANGED from the [night-19 note](../2026-12-16_ghawar-night19/NOTE.md) §3 and the [baseline](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. `night4.py` and `episodes5.py` copied unchanged; `pull.sh` runs the four calls (12/01 5 days, 12/06 5 days, 12/11 5 days, 12/16 2 days) into one raw dir, twice, gated to start no earlier than 21:32 ET.

## 1. Answer

**Night 20 is NOT POSTED.** At 21:32 ET (02:32Z 12/18) FIRMS NRT carried no VIIRS night pass dated 12/17 anywhere in the fetch area: the newest 12/17 rows are daytime (NOAA-21 08:52Z, NOAA-20 09:49Z; Aqua MODIS night 01:17Z, day 12:12Z). Second look: see §2a. **Not counted. Check-by Fri 12/18 07:00 ET (unchanged); the count is left for the next wake.**

| Box | Night 20 | Night 19 (unchanged on re-pull) | Night 18 |
|---|---|---|---|
| Whole Ghawar (GHW) | **NOT POSTED** | 1,356.5 MW, 22.9x, ELEVATED (NOAA-21 21:37Z) | 550.4 MW, 9.3x, NOT ELEVATED |
| Uthmaniyah (UTH) | **NOT POSTED** | 943.2 MW, 65.7x, ELEVATED | 358.1 MW, 26.0x, ELEVATED |

- **Episode state:** GHW 11/28 to 12/16, **18 elevated nights in 19, OPEN**; UTH 18 elevated nights, OPEN (`episodes_pull1.txt`). End test still needs nights 20 AND 21 (UTC 12/17, 12/18) both non-elevated; earliest end is the night-21 count, check-by Sat 12/19 07:00 ET.
- **Daytime context only (not the rule's measure):** 12/17 day passes are low: GHW 175.7 (NOAA-21 08:52Z), 59.5 (NOAA-20 09:49Z); Aqua MODIS night 01:17Z GHW 70.7. Against 465.9 and 412.3 in the 12/16 daytime passes. Under the modeled cloud below this may be cloud, not a fall; it grades nothing.
- **Nights 1 to 19 reproduced:** the re-pull gives the same 12/15 and 12/16 values as the night-19 note.

## 2. Cloud at pass hours (Open-Meteo modeled, five fixed points, pulled 01:58Z 12/18; `cloud_five_points.txt`)

| Point | 21Z total (low / mid / high) | 23Z total |
|---|---|---|
| 24.2N (south) | 12 (0/0/12) | 52 |
| 24.9N | 77 (0/78/18) | 99 |
| 25.2N (Uthmaniyah) | 100 (7/88/100) | 100 |
| 25.6N | 100 (0/100/100) | 100 |
| 26.0N (north) | 100 (0/99/90) | 100 |

**HEAVY mid and high cloud over the core and the north at every pass hour.** When the passes post, a non-elevated reading would be **NO READING** under the rule (pushing the earliest end to nights 21 AND 22, check-by Sun 12/20 07:00 ET); an elevated reading still counts, as a floor.

## 2a. Second look

**21:50:01 ET (02:50Z 12/18), one 2-day call from 12/16 into a copy of pull 1's earlier files (`output_look2.txt`, `manifest_look2.tsv`): still NO VIIRS night pass dated 12/17**; the newest 12/17 rows are the same four (MODIS 01:17Z, VIIRS day 08:52Z and 09:49Z, MODIS day 12:12Z). **NOT POSTED. Count left for the next wake, check-by Fri 12/18 07:00 ET.** Earlier nights posted by about 21:35 ET; why tonight's are late is UNKNOWN (feed latency; not investigated).

## 3. Pulls

Two pulls, 02:32:21Z and 02:32:3xZ 12/18, four non-overlapping NRT calls each; acquisition dates checked per file (12/01 to 12/05, 12/06 to 12/10, 12/11 to 12/15, 12/16 to 12/17; SNPP header only, as before). `output_pull1.txt` = `output_pull2.txt` and `episodes_pull1.txt` = `episodes_pull2.txt` (byte-identical, `cmp`). Manifests `manifest_pull{1,2}_{1..4}.tsv`. Two pulls of one API are ONE lineage. Raw CSVs in the session scratchpad only.

## 4. BG-02 on the LILAC: still NOT MET; attacker not established

| Item | Finding | Source |
|---|---|---|
| Cargo | Djibouti's economy minister: the LILAC had **unloaded all its petroleum cargo at Djibouti** and was bound for Fujairah. An official statement now supports "unladen" (last night's grade rested on one relayed statement) | Al Jazeera 12/16, gCaptain, US News (AP) 12/17, secondary of an official statement |
| Hull | Dominica flag, 2009-built, 5,581 gt, operator Red Sea Marine Services (Dubai), owner reportedly linked to the Bakri Group (Saudi), per Orbital Risk's chief | gCaptain, DefenceWeb 12/16-17 |
| Attacker | **Not established.** No claim; security sources suspect the Houthis; no official attribution | Reuters 12/17 via WALTER SIG-W-20261217-003; search 20:57 EST |
| Missing | Four (Indian minister) or seven (Djibouti presidency); 19 of 26 rescued | Al Jazeera, US News |
| Yanbu loading, Bab vs Suez routing | **No dated December figure found** (one search, 20:57 EST; newest found is late September, about 2 mb/d at Yanbu, trade sources) | Seatrade, Marine Insight (September) |

**Grade:** BG-02 NOT MET. An unladen hull of about 7,500 dwt removes no barrels; no throughput loss, no named major capacity loss, no measured fall in Gulf exports. Nothing dated since last night changes it. The new fact (an official saying the cargo was discharged) strengthens the NOT MET.

## 5. Settle window, 12/17 (the 14:15 routine did not read it)

Basis: yfinance one-minute bars, 14:28 to 14:30 ET, volume-weighted [EST vendor proxy]; two pulls 20:57 EST, window values identical (`window_pull1.json`, `window_pull2.json`).

| Measure | 12/17 | 12/16 | Read |
|---|---|---|---|
| BZG27 window proxy | **89.6635** (417 lots) | 86.1759 | +3.49 |
| BZG27 reported settlement | **89.66, +3.48 (+4.04%)** | **86.18** (now found) | Reuters via bbc.bm and Matrix News (12/17); 12/16 Reuters via Euronext. Two relays, one lineage; not an ICE page |
| MKT-BZ-F-BELOW-85 | stays **FIRED** (12/11) | FIRED | no registered revert; 89.66 does not un-fire it |
| F-a (BZG27 − BZJ27) | **NOT MEASURABLE**: BZJ27 printed no bar in the window (last bar 18:28 ET, 85.31) | +3.10 (revised bar) | stays CROSSED from 12/11, its only valid read |
| Feb − Mar (BZG27 − BZH27) | **+1.96** (87.70, 342 lots) | +1.59 | wider |
| Brent − WTI February (CLG27 80.9153, 5,577 lots) | **+8.75** | +8.23 | under the $10 tell |
| WTI January reported settlement | 81.51 | 78.34 | Reuters relay |

Two days: 83.17 (12/15) to 89.66 (12/17), +7.8%, on tanker hits; **no barrel reported lost, no loading halt**. A risk premium, not a measured supply loss. Stance unchanged (WAIT; WQ-192 stands).

## 6. EIA December STEO (record duty; energy is on stand-down, not a trade input)

Read at `eia.gov/outlooks/steo/` 20:57 EST (HTTP 200): released 12/8, inputs frozen **12/3**, next release 1/12/2027. EIA estimates **global stocks building by more than 1 mb/d in 4Q26** despite Middle East outages, builds persisting through 2027 as Middle East production recovers, **Brent averaging $85 in 2027**; world consumption −2.3 mb/d in 2026, +1.9 mb/d in 2027. **Bears on the gates:** none moves. It is a forecast, not a destroyed-capacity event (BG-02 untouched); its surplus view sits with F-a's crossing and the paper-physical-gap combo, which it does not grade. Its inputs predate most of the Ghawar episode (11/28 onward) and all of the December tanker hits. Tables (Saudi production, spare capacity) NOT read this session.

## 7. Mail (7 in, 7 logged and filed)

| Item | Disposition |
|---|---|
| AEOLUS CPC January-March warmer | info-only (distillate demand context) |
| OSPREY Ryazan runs and crude exports | noted (products story; EXPORT-SIGN WARNING) |
| SIG-W-20261216-030 IRGC four-tanker claim | noted, combo:gulf-access-cost |
| SIG-W-20261217-001 ECB 2.75% | info-only |
| SIG-W-20261217-003 eight tankers, LILAC unclaimed | acted (LILAC grade, February read), combo rows |
| SIG-W-20261217-004 Jurf al-Sakhar | info-only |
| SIG-W-20261217-009 Cushing 24.234M | noted (matches TRACKER) |

## 8. Sites

IEA December OMR page: ONE ordinary logged try, 20:58:41 EST, **HTTP 403 with a bot challenge ("Just a moment...")**: a stop for this session, not retried, no client-name change. CME not contacted. Quartr not called.
