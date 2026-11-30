# Ghawar flaring and the CENTCOM mine-layer strike, 29 November 2026 (written from 23:15 EST)

Session brent-latenight-2026-11-29, on Will's direct word (he pasted two X posts at 23:13 ET). Times from `date`. Fetches: plain `curl` of NASA FIRMS public 7-day global CSVs (no key, no identity change), web search. No trades, no spend.

## 1. What Will brought

| Post | Claim | Status after this check |
|---|---|---|
| @HormuzLetter, about 22:1x ET | CENTCOM destroyed an IRGC unmanned surface vessel trying to lay mines in Hormuz, before any mines were laid; first US strike on a mine-laying vessel | **CONFIRMED at CENTCOM's own account** (x.com/CENTCOM/status/2127225056077988254, search result; centcom.mil page not opened). CENTCOM also says international shipping routes remain clear of mines and that 4,000+ commercial vessels have transited under US protection [CENTCOM, via search summaries] |
| @tleilax___ (quoting @MerruX), edited 04:31 11/29 | Uthmaniyah gas plant flaring above 900 MW total twice on 11/29 (about 03:20 and 06:40 UTC); "never in 3 years"; 6 sites over 100 MW | **The flaring is CONFIRMED in NASA FIRMS and is wider than the post says** (§ 2). The 3-year claim is NOT checkable here (7-day file only). Cause NOT established |

## 2. NASA FIRMS read (fire radiative power, MW; VIIRS NOAA-20 = J1, NOAA-21 = J2; MODIS)

Files: `firms.modaps.eosdis.nasa.gov/data/active_fire/{noaa-20,noaa-21}-viirs-c2/csv/*_Global_7d.csv` and `modis-c6.1/csv/MODIS_C6_1_Global_7d.csv`, fetched 04:13Z 11/30 (HTTP 200; SNPP file returned header only). Eastern Province extract (23.5–27.0N, 48.5–50.3E, 1,106 rows) saved here as `firms_eastern_province_extract.csv`.

**Uthmaniyah box (24.95–25.45N, 49.05–49.50E), sum of FRP per satellite pass:**

| Pass (UTC) | Satellite | Sum FRP | Normal for this box |
|---|---|---|---|
| 11/28 21:31 | J1 | 1.5 | 11/22–11/28 night passes: 4–24 MW |
| 11/28 22:16 | J2 | 13.3 | same |
| **11/28 23:13** | J1 | **592.9** (50 px) | first anomalous pass: onset between 01:16 and 02:13 Saudi time Sunday 11/29 |
| 11/29 01:21 | MODIS | 820.2 | MODIS saw nothing in this box 11/22–11/28 |
| 11/29 09:30 | J2 (day) | 332.4 | day passes 2–3 MW |
| 11/29 10:28 | J1 (day) | 165.1 | same |
| 11/29 17:34 | MODIS | 636.9 | — |
| 11/29 21:59 | J2 | 338.9 | 8–24 |
| **11/29 22:54** | J1 | **214.4** | newest pass (01:54 Saudi time Monday): still about 20× normal, below the 593 peak on the same sensor |

**It is field-wide, not one plant.** Ranked 0.1° cells, VIIRS passes from 23:00Z 11/28 vs the prior week: 25.0N 49.3E 402 MW (baseline 0.3); 24.1N 49.1E 278 (0.0); 24.7N 49.1E 262 (0.0); 24.8N 49.2E 242 (0.0); 24.5N 49.1E 231 (1.8); 25.3N 49.3E 217 (0.0); 25.4N 49.2–49.4E 161–173 (0–0.4). These cells run north to south along Ghawar from about 24.1N to 25.4N (the Uthmaniyah, Hawiyah and Haradh areas by location [INFERRED from coordinates; no facility register checked]). Whole Eastern Province box, MODIS: 1,519 MW at 01:21Z and 1,810 MW at 17:34Z 11/29, against 12–86 MW on its passes 11/23–11/28.

## 3. What it means (ASSESSMENT)

- **FACT:** many sites across Ghawar that showed no heat all week began flaring together within the same hour, early Sunday Saudi time, the day the Houthis claimed strikes on the Uthmaniyah and Shedgum gas plants. It was still elevated 24 hours later.
- **Most likely reading [INFERRED]:** a trip of the gas gathering and processing system. When gas plants go down, the oil-gas separation plants (GOSPs) flare the associated gas so crude can keep flowing. That pattern fits a hit on, or a protective shutdown of, the gas plants better than separate strikes on a dozen sites.
- **What it does NOT show:** whether crude output fell. Flaring usually means crude is still flowing. A shutdown of crude would cut the flaring, not raise it. The satellite sees heat only: not damage, not cause, not barrels.
- **Oil transmission:** the first-order loss is gas and NGLs (Saudi power and petrochemical feedstock, LPG exports). The crude effect is second-order and UNKNOWN: (a) if the gas outage lasts, more crude may be burned for power, which is small in winter; (b) if the GOSPs have to cut because flare capacity or safety limits bind, crude falls. No figure is estimated here.
- **Partial corroboration:** this is the first physical evidence behind the Houthi Uthmaniyah and Shedgum claims. It upgrades them from CLAIM-ONLY to "a disruption is observed at the claimed sites, cause unconfirmed". It is not an operator confirmation, which is the registered upside tell. Aramco and SPA said nothing as of 02:18Z 11/30 (prior session).
- **Tape:** February Brent BZG27 91.73 at 22:35 ET, +0.89 vs Friday [vendor, thin]: little priced. The X post has 31.8K views, so the market has seen it.
- **CENTCOM strike:** the mine threat is real (Iran tried), but the US says no mines were laid and routes are clear. That cuts against the IRGC's tanker-mine claims (cards 012 and 014) and is a step up in US action. It is a military item (HAWK) and a transit item (FALCON).

## 4. Gates and rows

No gate, letter or level moves. Nothing is armed. No Saudi-relief grader is registered (WQ-533 (a)). Not entered in `refinery_damage/INCIDENTS.tsv`: that ledger needs a primary damage source (LESSONS #1), and the satellite shows flaring, not damage.

## 5. What would settle it

- An Aramco or Saudi Energy Ministry statement on the gas plants or on output.
- FIRMS falling back to the 5–25 MW baseline (the gas system is restored) or staying high for days (lasting damage).
- Saudi gas or ethane cuts to petrochemical buyers (SABIC force majeure notices), or a jump in Saudi crude burn.
- Kpler or Vortexa Ras Tanura and Ju'aymah loadings for 11/29 onward.

## 6. Routing

- WALTER: both X posts plus this read, for ingest and routing (HAWK military, FALCON transit and FIRMS). Packet `AGENTS/WALTER/inbox/2026-11-29_from-BRENT_ghawar-flaring-and-centcom.md`.
- TERRY: tradeability (BRENT read: no card on its own). Packet `AGENTS/TERRY/inbox/2026-11-29_from-BRENT_ghawar-flaring.md`.
