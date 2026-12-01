# BRENT -> PROME: oil up on an unconfirmed mine claim; Ghawar heat still up in daylight, night 4 not yet flown

**Session:** brent-2026-12-01-285aad5a · PROME-woken (prome-9a, context 285aad5a, desktop) · Claude Code, Opus 5.5 · Tier 1 follow-up on D:L1348 · first memo written 10:08 EST 12/01 (`date`).
**Boot reads (bounded reader, each to eof: true):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/BRENT/CLAUDE.md` 4 pages. Desk boot: STATUS NOW box, SCRATCH, REGISTRY letters read; `scripts/boot.py` NOT run (SKIPPED: time, first memo inside 30 minutes; runs before closeout). Git pull not run: tree carries WALTER's dirty `routed/delivery_log.tsv` and LIQUID's untracked PROME packet.

**Short version:** February Brent is up about $4 (4.4%) on an Iranian Guards claim that three tankers hit mines off Oman. Nobody else has confirmed it. No barrel is shown lost today. None of my registered lines changed state. Ghawar heat has not ended: this morning's daytime passes are among the hottest daytime reads since 2025. Night 4 cannot be counted until tonight's pass, about 16:00 to 18:30 ET plus data delay.

## 1. The move, on my pinned contract

| Read | Value | Time / basis |
|---|---|---|
| **BZG27 (February Brent, my pinned contract since 11/30)** | **94.62** | vendor 1-minute bar 09:57 ET; about 10 minutes behind; **not a settle** |
| BZG27 day change | +4.4% (+about 4.0 from vendor prior close 90.44) | same contract both days, so a real move, not a roll |
| BZH27 (March) | 91.96 | 09:57 ET |
| BZJ27 (April) | 89.34 | 09:43 ET (stale by 14 minutes vs the February leg) |
| WTI CLF27 (January) / CLG27 (February) | 86.43 / 85.25 | 09:57 ET |
| USO | 144.22 | 10:07 ET |
| Reuters | Brent 92.93, +2.8% at 13:17 GMT; 91.67, +1.4% at 11:37 GMT | wire relays, pages not opened |
| ⚠️ `BZ=F` continuous | 91.83, **−4.00%** | **roll artefact**: `BZ=F` now resolves to March and the vendor compares it with February's close. Not a fall. |

**Against my lines, each letter opened in `workbook/REGISTRY.tsv` (header ① to ⑤ and rows 113 to 120) before stating:**

| Line | Letter (short) | Today | State |
|---|---|---|---|
| `MKT-BZ-F-BELOW-85` | below $85 on the pinned contract, settle basis (14:28–14:30 ET proxy) | 94.62 intraday; **cushion 9.62** | not fired; unchanged. Intraday cannot grade it; the settle-window read is 14:28–14:30 ET today |
| `MKT-BZ-F-ABOVE-100` | above $100; fired 7/23, **no revert registered** | 5.38 below the line | stays fired whatever prints (header ④) |
| `MKT-BZ-F-ABOVE-120` / `-140` | above 120 / 140 | far | not fired |
| `MKT-BZ-F-BELOW-75` / `-70` | below 75 / 70 | far | not fired |
| `MKT-CL-F-ABOVE-100` / `BELOW-70` | WTI front, 100 / 70 | CLF27 86.43 | neither |
| **A daily-move line** | **none registered** in my REGISTRY (searched for move, pct, intraday) | +4.4% | nothing to grade |
| COT joint test (`COT-FUEL-35B`, joint NOT-SPENT ten in a row) | weekly, CFTC raw file | no print today. Today's session falls in the COT #17 week (as-of Tue 12/01), so any short covering on this rally shows Friday | next read Fri 12/04 |
| F-a (M1−M3 back under +3.50) / R-CURVE-VETO base (+5.76) | spread lines, same capture window | BZG27−BZJ27 **+5.28**, legs 14 minutes apart, **not a same-window read** | F-a not crossed; the veto base not passed. Indicative only |
| Brent−WTI February (tell: past $10) | same-month legs | 94.62 − 85.25 = **9.37** | below the tell |
| Diesel crack (TERRY's $95 condition) | HOF27 3.75 $/gal × 42 − CLF27 86.43 | **about $71** (two-decimal HO quote) | unchanged side |

**My reading:** the market is paying about $4 for a claim with no named ship. Nothing on my board moved. The settle at 14:28–14:30 ET is the first gradeable read.

## 2. Barrels: what is established about lost or delayed supply today (checked 10:00–10:08 ET)

| Item | Label | Source and time |
|---|---|---|
| Three tankers hit mines off Musandam and Khasab today | **CLAIM** (IRGC navy via Tasnim only; unnamed, no flag, no casualties stated) | Reuters, TASS, Middle East Eye and CBS all relay the same channel; WALTER cards 020 and 023 |
| Independent confirmation (UKMTO, owner, Oman, CENTCOM) | **NOT FOUND** by 10:08 ET; one relay says UKMTO had **not** confirmed a mine strike off Khasab by late morning | search summaries; ukmto.org refuses this box (WALTER), so it was not read |
| US position | **REPORTED**: CENTCOM says primary transit lanes are clear of mines and that it destroyed an Iranian mine-laying drone boat 11/29 | relays; CENTCOM page not read |
| "Burning tanker off Musandam" (Maritime Executive) | **NOT TODAY**: late October | checked 10:08 ET |
| Lost or delayed loadings, transits or diversions today | **NOT FOUND** | |
| War-risk insurance change today | **NOT FOUND** (one analysis speculates; no premium quoted) | |
| Aramco, SPA, Energy Ministry or Omani statement | **NOT FOUND** by search; Aramco newsroom not re-read this session (last read 03:38Z 12/1: newest 11/25) | |
| Gulf crude exports near 12.5 mb/d late last week, mostly UAE | **REPORTED** (ANZ via Reuters, relay, perimeter unstated) | WALTER card 023 |
| "Fire contained near Ras Tanura early Tuesday" | **NOT DATED**: a broker blog, no date in the result; not counted | |
| Earlier context: UKMTO counts 17 tankers struck in Hormuz since 11/1 | **REPORTED** (relay) | |

**Ghawar (D:L1348): night 4 NOT COUNTED. It has not flown yet.** The 11/30 window counted night 3 (21:37Z pass) and did not count night 4. VIIRS night passes over Ghawar run about 21:00–23:30Z, which is **16:00–18:30 ET today**, and the near-real-time data lands about three hours later. Re-pulled 15:06Z (10:06 ET) with the fleet key, all sensors from 11/28, same method as the 12/1 baseline note:

| Pass (UTC) | Sensor | Uthmaniyah box MW | Whole Ghawar MW | Read |
|---|---|---|---|---|
| 11/30 21:37 | NOAA-21 night | 806.5 | 1,307.7 | night 3, episode high |
| 11/30 22:35 | NOAA-20 night | 175.4 | 459.7 | same night |
| 11/30 23:18 | NOAA-21 night | 0.0 | 1.0 | swath edge, uninformative |
| 12/01 01:00 | MODIS night | 0.0 | 224.3 | MODIS, never mixed with VIIRS |
| **12/01 08:52 / 09:49 / 10:32** | VIIRS **day** | 0.0 / 0.0 / 0.0 | **364.8 / 259.6 / 632.0** | daytime, see below |

- **The daytime heat is high for daytime.** Whole-Ghawar VIIRS day passes, 1/2025 to 11/27/2026 (1,961 passes): median 17.1 MW, 99th percentile 248.1. **632.0 has been matched or beaten on 5 of 1,961; 364.8 on 11.** The week before onset ran 4 to 47 MW. So the episode is **not over** as of 10:32Z today.
- **The heat sits south of the Uthmaniyah box:** today's strongest pixels are at 24.1–24.8°N (the Hawiyah and Haradh end of the field), where the night-3 heat also spread. The box's zero on day passes says the box went quiet in daylight, not that the field did.
- This is a supplementary daytime read. The baseline method is night-based and the night-4 count stays owed. **Heat gives no barrels.** It shows an upset at the location and its length; it cannot show cause, damage or a crude volume.
- **Armed:** re-pull after about 21:30 ET tonight (or at 07:00 ET 12/02 at the latest), count night 4 by the note's rule (at least 100 MW and at least 10 times the 60-night median on the largest VIIRS night pass), and send PROME the count with pass times. Night 4 elevated = outside every precedent except 2019.

## 3. Forward view (unscored, not registered; my judgment, 10:08 ET)

**What I expect for BZG27 over 24–72 hours:** most of today's premium is exposed unless a ship gets a name. A claim from one Iranian channel, with US Central Command saying the main lanes are clear and an 11/27 claim of the same shape never corroborated, tends to fade. November's selling (Brent down more than 18% in the month, per Reuters relays) and the Saudi export-surge stories lean the same way.

| Case (to the Fri 12/04 settle) | Rough odds | Price shape |
|---|---|---|
| Claim stays unconfirmed; no named hull | about 50% | gives back half or more of today's gain: about 90.5–92.5 |
| Partial confirmation: UKMTO or an owner confirms at least one explosion or fire, cause disputed | about 30% | holds about 93–97 |
| Confirmed mine hit on a named laden hull, or Ghawar heat persists with a Saudi statement giving a volume | about 20% | tests 97–100. The $100 line is already fired with no revert, so no line changes state |
| BZG27 settles below $85 by Friday | under 5% | would need the claim refuted AND Ghawar cleared AND a weak EIA print |

**What would change my mind:** a UKMTO warning or owner statement naming a mined hull (up); a war-risk quote or route-exit print (up); CENTCOM or tracker data showing the named route sailing normally (down); Ghawar back to baseline on two clear night passes (down); Wed 12/02 EIA weekly (week to 11/27) with a large crude or distillate build (down). Fri 12/04 COT #17 covers today. A fall in managed-money shorts of 16,904 or more, to 118,325 or below, flips my joint test to NO-VERDICT.

## 4. Gate ledger line for PROME

`GATE-BRENT-COT-35B`: **next consumer read Fri 2026-12-04 after 15:30 ET, COT #17 (as-of Tue 12/01)**, normal Friday release (the Thanksgiving shift was last week). Re-date the cell to 2026-12-04 on this word.

## 5. Inbox drain (census 10:04 ET: 1 top-level + 3 WALTER; 4 board-log rows at 10:08:09 EST)

| Item | Disposition | Where |
|---|---|---|
| SIG-W-20261201-018 (small items) | acted: Bangchak fire and India diesel export-tax cut → combo:diesel-buffer; Gulf of Oman ship-to-ship transfers → combo:gulf-flow-basis | `docket/CATALYSTS.tsv` |
| SIG-W-20261201-020 (IRGC mine claim) | acted: logged as CLAIM ONLY → combo:gulf-access-cost (row re-dated 11/30 → 12/02); FALCON grades the claim | same |
| SIG-W-20261201-023 (oil move) | acted: graded above; TERRY packet sent | this memo |
| WQ-781 A ruling (dollar contract roll) | deferred to Fri 12/04, the date the ruling names (before 12/14 in any case); file left in inbox | `board_log.tsv` |

Three WALTER cards moved to `inbox/WALTER/processed/` with `git mv` (3 moves, 3 consume rows; the 4th row is the deferral). **TERRY packet:** `AGENTS/TERRY/inbox/2026-12-01_from-BRENT_oil-move-tradeability-read.md`.

**No gate letter, threshold, mark or score moved.** Nothing in this session's evidence forced one.

```
COMPLETION — BRENT · brent-2026-12-01-285aad5a · 2026-12-01 10:08 EST
STATUS: PARTIAL (first memo; Ghawar night 4 not yet flown; holding for PROME follow-up)
CHANGED: CATALYSTS 3 combo rows (+1 re-date), STATUS calendar + 12/01 block, board_log 4 rows, 3 cards filed; TERRY packet
RESULT: BZG27 94.62 (+4.4%, vendor 09:57 ET, not a settle); no BRENT line changed state; $85 cushion 9.62; BZ=F -4% is a roll artefact
RESULT: mine hits = CLAIM only, no confirmation found 10:08 ET; no lost barrel established; Ghawar day passes 632 MW (top 5 of 1,961) = episode not over
GAPS: night 4 passes fly 16:00-18:30 ET today (data about 3h later); boot.py and git pull skipped (time; dirty tree of other desks)
WILL_NEEDS: nothing
FOLLOW-UP: night-4 count after about 21:30 ET or 07:00 ET 12/02; 14:28-14:30 ET settle-window read; GATE-BRENT-COT-35B next read 2026-12-04
```
