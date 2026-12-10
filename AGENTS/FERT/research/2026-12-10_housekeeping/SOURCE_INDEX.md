# Source snapshot — 2026-12-10 housekeeping (FERT)

| file | bytes | sha256 | url | retrieved | result |
|---|---|---|---|---|---|
| sources/ers_farm_20261202.zip | 6,375,518 | 7175f6c8643c438e35550f98975f7bd9b1c776399a59a961bba2e23b5e934c3b | https://www.ers.usda.gov/media/30472/december-2-2026-release.zip | 2026-12-10 10:47 ET | HTTP 200, one member `December-2-2026-release.csv` (110,680,227 B, dated 2026-11-25 in the archive) |
| sources/ers_farm_files_20261210.html | 65,801 | 53716a8d14b75dc43a2fa3d9d9705ba957442e6a701b3448ba9c7ba1c48b578c | https://www.ers.usda.gov/data-products/farm-income-and-wealth-statistics/data-files-us-and-state-level-farm-income-and-wealth-statistics | 2026-12-10 10:47 ET | HTTP 200, lists the "December 2, 2026 release" link |

Client: browser-style client name (root `CLAUDE.md` § Blocked sites default). www.ers.usda.gov is not on `PROME/registry/SITE_STOPS.md`. The product page reads "Updated: 12/2/2026" and "The next forecast is scheduled to be released on February 4, 2027."

Extraction: the same 9 keys × 2023–2026 US rows as `research/2026-10-26_buildout/build_baselines.py` (36 rows, asserted), written to `data/FARM_ECONOMICS.tsv` with vintage 2026-12-02. Revisions against the September 3 vintage: `KB-FERT-180`.
