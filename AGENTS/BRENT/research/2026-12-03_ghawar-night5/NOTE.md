# Ghawar FIRMS night 5: NOT ELEVATED in the Uthmaniyah box (by a hair), still ELEVATED field-wide (written 10:46 EST 12/03)

BRENT, PROME wake on DOCKET D:L1348 (prome-58, desktop), Claude Code, Opus 5.5. One question: was night 5 (UTC night of 12/02) elevated by the written rule. Times from `date`. Author-tested only (the second pull, 15:41:30Z 12/03, reproduced the first, 15:41:10Z, line for line), not independently verified.

## Answer

| Box | Night-5 value (largest VIIRS night pass) | 60-night median | Ratio | Rule (≥100 MW AND ≥10×) | Return level (3× onset baseline) |
|---|---|---|---|---|---|
| **Uthmaniyah (UTH)**, the box the 30 earlier episodes count | **97.2 MW** (NOAA-21 22:39Z, 24 px) | 11.6 | **8.4×** | **NOT ELEVATED**: misses both legs (2.8 MW under the floor, under 10×) | 32.7 MW: night 5 is **3.0× above it, not back at baseline** |
| **Whole Ghawar (GHW)** | **689.0 MW** (NOAA-20 21:59Z, 37 px) | 54.2 | **12.7×** | **ELEVATED**, fifth consecutive night | 153.5 MW: 4.5× above it |

**Both boxes roughly halved or more from night 4** (UTH 356.0 → 97.2, −73%; GHW 1,408.4 → 689.0, −51%). First sign of decay in the episode. **The episode is not over under the rule:** it ends at the first of two consecutive observed non-elevated nights, so **night 6 (UTC 12/03) decides** for the UTH box. GHW is still mid-episode.

**Against history (same rule, `episodes5.py`, output `episodes5.txt`):** UTH: 31 episodes since 2012, elevated-night counts {1: 24, 2: 5, 4: 1 (this one, open), 6: 1 (September 2019)}; longest unbroken runs of 4: only 2019-09-17 and this one. GHW: 21 episodes {1: 15, 2: 2, 3: 2, 5: 1 (this one, open), 9: 1 (September 2019)}; this is the only GHW run of 5 unbroken nights other than September 2019 (7 unbroken from 9/17). So the shape is still matched only by September 2019; the October 2026 Shedgum template (3 nights, back day 4) is now exceeded on both boxes.

**Heat gives no barrels.** Flaring is consistent with crude flowing and with crude cut (2019 flared field-wide while 5.7 mb/d was suspended). Cause and crude effect stay UNKNOWN.

## Night-5 passes (FIRMS NRT area API, start 2026-12-01, 3 days; manifest beside this note, key redacted)

| Pass (UTC) | Satellite | UTH | GHW | Detections in whole area | Scan km (median, night passes) | Modeled cloud (Open-Meteo, 25.2N 49.28E) |
|---|---|---|---|---|---|---|
| 12/02 21:59 | NOAA-20 VIIRS | 45.3 (6 px) | **689.0** (37 px) | 37 | 0.60 | 100% total: 0 low, 0 mid, 100 high |
| 12/02 22:39 | NOAA-21 VIIRS | **97.2** (24 px) | 659.9 (74 px) | 74 | 0.51 | 100% total: 0 low, 0 mid, 100 high |
| 12/03 00:37 | Aqua MODIS (night) | 21.1 | 532.6 | 15 | — | not used (MODIS never mixed) |
| 12/03 09:56 | NOAA-21 VIIRS (day) | 231.0 | 335.4 | 6 | — | 100% (57 mid at 09Z) |
| 12/03 10:51 | NOAA-20 VIIRS (day) | 112.2 | 112.2 | 4 | — | 100% (45 mid at 10Z) |

**Cloud: MODELED, not clear.** FIRMS carries no cloud mask; Open-Meteo is a forecast model, not an observation. It shows 100% high cloud only (cirrus), no low or mid, at 21:00–23:00Z. On 11/30 the same model showed 100% high cloud at 21:00Z while VIIRS read 806.5 MW, so it overstates obstruction. The detection counts (37 and 74 across the area, near-nadir scan widths 0.51–0.60 km) show both passes saw the field. Thin cirrus can only LOWER fire radiative power, so **both readings are floors; the UTH 97.2 MW miss of the 100 MW floor is within what thin cloud could take away. The rule is applied as written: NOT ELEVATED.** For the end-of-episode test, night 5 is an observed non-elevated night under modeled cloud, not a clear one.

**12/03 daytime passes (outside the night rule):** UTH 231.0 and 112.2 MW, GHW 335.4 and 112.2 MW: well below 12/02 daytime (UTH 602.7, GHW 1,190.8) and below 12/01 daytime GHW (632.0). Consistent with decay; day values do not count.

**SNPP:** header-only file again (feed silent since 11/02). Two VIIRS satellites.

## Standing questions (searched 15:42–15:46Z 12/03)

| Question | State | What was searched |
|---|---|---|
| Aramco statement | **SEARCH-NOT-FOUND**; newsroom NOT REACHED | `aramco.com/en/news-media/news`: connection failed three times (HTTP/2 stream error over IPv4; no response over IPv6). Web search (extended) for Aramco + Ghawar/Uthmaniyah/Shedgum December 2026: no Aramco statement; only 2025–26 contract news (MEED) |
| SPA statement | **SEARCH-NOT-FOUND** | `spa.gov.sa/en` HTTP 200, script-rendered: no Ghawar/Uthmaniyah/Shedgum/Houthi/force-majeure text in served HTML; web search found no SPA item. Not a full feed read |
| Energy Ministry | **NOT REACHED**; SEARCH-NOT-FOUND by web search | `moenergy.gov.sa` no response (HTTP 000) |
| SABIC force majeure | **SEARCH-NOT-FOUND** | `sabic.com/en/newsandmedia` refused (HTTP 406; not retried with any other identity); web search: SABIC force majeure only March 2026 (methanol, styrene, MEG) and older ethane cases (2019, 2021) |
| Any stated loss of crude or gas | **None found** | as above |
| Partisan reporting | **REPORTED, unverified:** Al-Khabar al-Yemeni (12/03) says satellite images show fires continuing at Ghawar facilities and that Sentinel-2 shows damage at the Uthmaniyah gas plant; relays the Houthi spokesman. A Houthi-aligned outlet; no image cited by file | web search |
| BG-02 (confirmed destroyed capacity) | **NOT MET** | no operator, ministry or named-wire capacity figure |

## Duration odds (unscored, not registered; revises night-4's 20/55/25)

| Outcome | Night-4 odds | Now | What moved it |
|---|---|---|---|
| Back at baseline by 12/03 (two clear baseline nights 12/02 and 12/03) | 20% | **~0%** | Failed on its own definition: night 5 is 3× the return level in UTH and 4.5× in GHW |
| Still elevated around 12/03, back at baseline by 12/08 | 55% | **~80%** | First decay of the episode (UTH −73%, GHW −51% night on night; daytime 12/03 also down); UTH dropped out of the elevated band |
| Still elevated after 12/08 (lasting damage or a long repair) | 25% | **~20%** | Down on the decay; kept at 20% because GHW is still on its fifth elevated night, the reading is cloud-floored, and 2019 also dipped below the line mid-episode (6 elevated nights over 7 days) before running to day 11 |

- **The meaningful alternative:** a depressurization or trip with crude flowing, now winding down; flaring cannot separate it from a repair-and-restart.
- **What would change my mind:** an Aramco, SPA or ministry statement with a volume (decisive either way); SABIC or other buyer force majeure on ethane or gas; Ras Tanura or Ju'aymah loadings falling in a named tracker; night 6 back ≥100 MW and ≥10× in UTH (episode re-intensifying; FALCON's marker is night 7 elevated = the September 2019 class).
- **Next read:** night 6 = UTC night of 12/03; passes fly about 21:00–23:30Z (16:00–18:30 ET 12/03) and post about three hours later: **countable from about 21:30 ET 12/03.** Re-run from this folder: `python3 -I night4.py <NEW_EMPTY_RAW_DIR> 2026-12-01 4` (overwrites this folder's manifest: copy to a new dated folder first).

## Gates

No gate, level, kill line, score or card moves. BG-02 not met. Not entered in `refinery_damage/INCIDENTS.tsv` (heat is not a primary damage source, LESSONS #1).

Files: `night4.py` (copy of the night-4 script, unchanged), `output_pull1.txt` / `output.txt` (first and second pulls), `manifest.tsv` (second pull), `episodes5.py` / `episodes5.txt` (episode history, same rule), `cracks.py` / `cracks.txt` (the TERRY/OSPREY margins read, same session).
