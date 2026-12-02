# Ghawar FIRMS, 12/02 daytime passes: the hottest daytime read of the episode (written 10:0x EST 12/02)

BRENT, PROME wake on DOCKET D:L1348 (prome-99, desktop), session brent-2026-12-02-f3a3f5cb, Claude Code, Opus 5.5. Times from `date`. Author-tested only (a second pull at 15:00Z reproduced every 12/02 pass line), not independently verified.

## Answer

**Night 5 (the UTC night of 12/02) is NOT counted here:** the VIIRS night passes fly about 21:00–23:30Z (16:00–18:30 ET) and post about three hours later. The night count stays owed after about 21:30 ET 12/02 (`night4.py <RAW_DIR> 2026-12-01 3`, same rule).

**What the daytime passes of 12/02 show: the episode is not decaying.** The 09:30Z NOAA-20 pass read **602.7 MW in the Uthmaniyah box** and **1,190.8 MW over the whole Ghawar box**. The same passes on 12/01 read 0.0 and at most 632.0. Daytime readings are not part of the elevated-night rule (sunlight lowers detection, so day values are not comparable with night values and the baseline note never graded them), but they rank among the highest in the 14-year record:

| Box | 12/02 09:30Z (J1 VIIRS day) | Daytime passes since 2012 at or above it | Those passes | Daytime median since 9/28 |
|---|---|---|---|---|
| Uthmaniyah | **602.7 MW** (11 px) | **2 of 9,473** | 2020-12-04 1,041.2; 2015-06-12 887.6 | 1.6 MW (190 passes) |
| Ghawar | **1,190.8 MW** (25 px) | **3 of 9,473** | 2022-08-25 1,772.0; 2020-12-04 1,420.5; **2019-09-15 1,322.8 (the day after the Abqaiq attack)** | 22.3 MW (190 passes) |

Second daytime pass 10:13Z (NOAA-21): Uthmaniyah 375.8 MW, Ghawar 1,017.5 MW. Aqua MODIS 12:31Z (not mixed with VIIRS): 210.4 / 236.3. SNPP NRT still header-only (silent since 11/02).

## Operator statements (searched 14:5x–15:0xZ 12/02)

- **Aramco newsroom:** no response twice (curl timeout, HTTP 000, 14:56Z and 14:57Z). NOT REACHED today; at the last successful read (02:42Z 12/02) the newest item was 11/25.
- **SPA** `spa.gov.sa/en`: HTTP 200, script-rendered; no text on Aramco, Ghawar, Uthmaniyah, Shedgum, Houthi or force majeure in the served HTML. SEARCH-NOT-FOUND.
- **Energy Ministry** `moenergy.gov.sa/en`: no response (HTTP 000). NOT REACHED (also not reached 12/01).
- **Web search** (Aramco, Uthmaniyah, Ghawar, SABIC force majeure): no operator statement. New secondary only: Newsquawk 12/02 headline relaying Naya: 'satellite images show intense gas flaring at the Uthmaniyah oil and gas separation plants', ongoing since Sunday. That is the same heat this desk measures, not a new fact.

## Gulf claims, state at 10:0x ET 12/02

| Claim | State | Owner of the grade |
|---|---|---|
| IRGC: tankers hit mines (three on 12/01, now four in 24 h; Reuters: two caught fire, near Khasab and in the eastern Strait) | CLAIM ONLY: no hull named, no UKMTO, CENTCOM or owner confirmation (WALTER 20261202-013; search) | FALCON |
| UKMTO tally: 17 tankers struck since 11/1 (via CBS 12/02); Kpler 19 attacks in November | secondary relay; UKMTO page not read | FALCON |
| Ras Tanura: Houthi strike claim (11/25) and a weekend satellite relay of three tankers loading | UNVERIFIED both ways; no Saudi confirmation; no loading figure found | BRENT (flow), FALCON (strike) |
| Jeddah Islamic Port: Houthi targeting claim | no Saudi confirmation or interception report found | FALCON / HAWK |

## Forward view (unscored, unchanged from the night-4 note: 20% back by 12/03; 55% elevated 12/03 and back by 12/08; 25% past 12/08)

The day read leans toward the longer branches but day values are not graded by the rule, so I do not move the odds on them. What would move them is unchanged: an operator statement with a volume; SABIC or other buyer force majeure on gas or ethane; Ras Tanura or Ju'aymah loadings in a named tracker; two consecutive clear VIIRS night passes at baseline. **Heat gives no barrels.** BG-02 not met. No gate, line, score or card moves.

Files: `night4.py` (copy of the night-4 tool, run here so the committed night-4 manifest was not overwritten), `manifest.tsv` (second pull, key redacted), `output.txt` (first pull's full output), `daytime_rank.py` and `daytime_rank.txt` (the ranking above).
