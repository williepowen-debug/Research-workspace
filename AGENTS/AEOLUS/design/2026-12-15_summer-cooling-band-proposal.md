# Proposal: a summer cooling-demand band for C3 (owed before 2027-05-01)

**Status:** REGISTERED 2026-12-17 in the charter § THRESHOLDS. RULED A by Will 2026-12-15 20:13 ET, with the summer contribution ending after August 31 (`PROME/proposals/2026-12-15_wq922-924-RULED.md`; KB-AEO-425). The charter row governs; the text below is the proposal as offered. **Written:** 2026-12-15 17:26 ET by AEOLUS. **Finding:** KB-AEO-415.

**Why:** the winter heating band was registered 2026-10-10. The old symmetric ±10/20/30% row was unreachable at season scale and was retired, so C3 has had no summer line since.

**Metric:** NOAA CPC daily population-weighted cooling degree days, CONUS row, trailing 30 days, vs the 1991-2020 mean of the same 30 calendar days (derived from the product's own archive). Graded only on windows ending July 15 to August 31.
`https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_data/<YYYY>/Population.Cooling.txt`

| Band | Level | Years with at least one qualifying window, 1981-2026 |
|---|---|---|
| Yellow | +10% | 22 of 46 (2026 is one: best +11.9%) |
| Orange | +15% | 9 of 46: 1983, 1988, 1995, 2006, 2007, 2011, 2012, 2016, 2024 |
| Red | +20% | 1 of 46: 1988 |

**Score use proposed:** C3 goes to 3 at Orange, not Yellow, because Yellow happens in about half of summers. Exit: under +10% for 4 or more sessions.

**Rejected:**
- Regional legs, as winter uses. On windows ending 6/30-9/15 the Middle Atlantic passes +10% in 37 of 46 years and East North Central in 36 of 46.
- A whole-season band. No summer since 1981 reached +20% for CONUS (best +12.1%, 2016).
- June and September windows. The normal is small, so percentages inflate: 2026 read +20.1% on September 14.

**Limits:**
- Not tested against power or gas prices. It measures demand weather, not price.
- A national average can hide a regional heat dome; WATT's grid alerts cover that.
- Summers have warmed against a fixed 1991-2020 base, so Yellow will tend to fire more often over time. 12 of the 22 Yellow years are since 2010.

**Reproduce:** `sources/2026-12-15_owed-items/cdd_base_rate.py` (expects the yearly files in ./cdd/), output beside it.
