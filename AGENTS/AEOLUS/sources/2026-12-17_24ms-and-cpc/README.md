# 2026-12-17 sources: December 24-Month Study, December-vintage error, CPC outlook, cooling-band exit unit
- `24ms_dec2026_mead_tables.txt`: Mead tables from Reclamation's December study, both release scenarios, with file hashes.
- `dec_vintage_error.py` + output: December studies 2010 to 2025 against realised month-end Mead. Needs `DECyy.pdf` from `usbr.gov/lc/region/g4000/24mo/YYYY/` converted with `pdftotext -layout`, and the 921/49 csv saved as `mead.csv`.
- `cpc_city_odds.py` + output: point-in-polygon on CPC `seastemp_` / `seasprcp_` shapefiles, 202611 and 202612. New York falls outside the polygons (coastline), so it prints None.
- `cdd_exit_unit.py` + output: the nine Orange summers, consecutive against cumulative reading of the four-session exit. Needs the yearly CPC files in `./cdd/`.
- Column order in `cpc_city_odds_output.txt`: November issue JFM temperature, December issue JFM temperature, November JFM rain, December JFM rain, January temperature, January rain.
