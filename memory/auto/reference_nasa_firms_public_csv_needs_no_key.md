---
name: reference_nasa_firms_public_csv_needs_no_key
description: NASA FIRMS 7-day global fire CSVs download with plain curl and no key; deeper history needs a MAP_KEY Will must register; heat is not cause
metadata:
  type: reference
symptoms: an X post claims a plant is flaring or burning; "satellite shows fires at the refinery"; need to check a facility strike without operator word; FIRMS API asks for a MAP_KEY; "never in 3 years" claim
---

NASA FIRMS active-fire data can be pulled from this box with no key: `https://firms.modaps.eosdis.nasa.gov/data/active_fire/<sensor>/csv/<FILE>_Global_7d.csv`, where the sensor/file pairs are `noaa-20-viirs-c2` / `J1_VIIRS_C2`, `noaa-21-viirs-c2` / `J2_VIIRS_C2` and `modis-c6.1` / `MODIS_C6_1`. Each file is about 5–30 MB. Filter by lat/lon box and sum `frp` (fire radiative power, MW) per `acq_date`+`acq_time` pass, then compare the event passes with the same box's prior-week passes. On 2026-11-30 the Suomi-NPP file returned a header only.

**Limits.** The window is 7 days. Multi-year history ("never in 3 years") and the area API need a free MAP_KEY registered with an email address. That is Will's to register; never sign up in his name. FIRMS shows heat, not imagery, damage or cause. Day passes detect less than night passes, so compare day with day and night with night. Sentinel imagery needs a Copernicus account.

**Worked instance (BRENT, 2026-11-29).** Will pasted an X post claiming over 900 MW of flaring at Uthmaniyah. FIRMS confirmed it and showed it was wider: zero-baseline cells from 24.1N to 25.4N along Ghawar lit up in the same hour (Uthmaniyah box 593 MW against 4–24 MW per pass all week). That pattern reads as a gas-system trip, with associated gas flared so that crude keeps flowing, so it is evidence of disruption, not of crude loss. Note: `AGENTS/BRENT/research/2026-11-29_ghawar-flaring/NOTE.md`. FALCON uses the same data for heat sources at sea.
