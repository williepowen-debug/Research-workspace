"""N1: Disney US (domestic) hotels against park attendance. Inputs typed from the 10-K and 10-Q key-metrics tables
(extracts in raw_n1_fy20xx_10k.txt and raw_n1_10q_hotel_metrics_extract.txt; FY2026 from ../2026-12-15_first-pass/raw_fy26_10k.txt).
Occupancy is published rounded to a whole percent, so occupied room nights carry +/- 0.5 point of occupancy."""
import pandas as pd
# fiscal year: occupancy %, available room nights (thousands), attendance change %, per capita change %, per room change %, weeks
A = {2021: (42, 10451, None, None, None, 52), 2022: (82, 10073, None, 13, 19, 52), 2023: (85, 10096, 6, 3, 0, 52),
     2024: (85, 10193, 1, 3, 3, 52), 2025: (87, 10236, -1, 5, 3, 52), 2026: (88, 10434, 3, 4, 4, 53)}
rows = []
for y, (o, av, att, pc, pr, wk) in A.items():
    occ = o / 100 * av; lo = (o - .5) / 100 * av; hi = (o + .5) / 100 * av
    rows.append(dict(fiscal_year=y, weeks=wk, occupancy_pct=o, available_k=av, available_52wk_k=round(av * 52 / wk),
                     occupied_k=round(occ), occupied_low_k=round(lo), occupied_high_k=round(hi), occupied_52wk_k=round(occ * 52 / wk),
                     attendance_chg_pct=att, per_capita_chg_pct=pc, per_room_chg_pct=pr))
a = pd.DataFrame(rows).set_index("fiscal_year")
a["occupied_52wk_chg_pct"] = (a["occupied_52wk_k"].pct_change() * 100).round(1)
a["occupied_chg_low_pct"] = ((a["occupied_low_k"] / a["occupied_high_k"].shift() * a["available_52wk_k"] / a["available_k"]) - 1).mul(100).round(1)
a["occupied_chg_high_pct"] = ((a["occupied_high_k"] / a["occupied_low_k"].shift() * a["available_52wk_k"] / a["available_k"]) - 1).mul(100).round(1)
a.to_csv("raw_n1_annual_hotels_vs_parks.csv"); print(a.to_string())
# quarterly: (occupancy now, occupancy prior-year, available now, available prior, attendance chg, per capita chg, per room chg)
Q = {"FY24 Q1 Oct-Dec 2023": (85, 88, 2547, 2520, 0, 4, 1), "FY24 Q2 Jan-Mar 2024": (90, 89, 2550, 2518, 2, 5, 3),
     "FY24 Q3 Apr-Jun 2024": (83, 84, 2543, 2527, 0, 1, 4), "FY25 Q1 Oct-Dec 2024": (85, 85, 2540, 2547, -2, 4, 5),
     "FY25 Q2 Jan-Mar 2025": (92, 90, 2546, 2550, 2, 5, 5), "FY25 Q3 Apr-Jun 2025": (86, 83, 2566, 2543, 0, 8, 2),
     "FY26 Q1 Oct-Dec 2025": (87, 85, 2550, 2540, 1, 4, 4), "FY26 Q2 Jan-Mar 2026": (89, 92, 2552, 2546, -1, 5, 7),
     "FY26 Q3 Apr-Jun 2026": (91, 86, 2565, 2566, 3, 4, 3)}
q = []
for k, (o, op, av, avp, att, pc, pr) in Q.items():
    g = (o * av) / (op * avp) * 100 - 100
    glo = ((o - .5) * av) / ((op + .5) * avp) * 100 - 100; ghi = ((o + .5) * av) / ((op - .5) * avp) * 100 - 100
    q.append(dict(quarter=k, occupancy_pct=o, occupancy_prior_pct=op, available_k=av, available_prior_k=avp,
                  occupied_chg_pct=round(g, 1), occupied_chg_range=f"{glo:.1f} to {ghi:.1f}", attendance_chg_pct=att,
                  hotel_minus_attendance_pts=round(g - att, 1), per_capita_chg_pct=pc, per_room_chg_pct=pr))
# derived fourth quarters (annual minus the three quarters; wide error from rounding)
for fy, (Ao, Aav), qs in [(2024, (85, 10193), [(85, 2547), (90, 2550), (83, 2543)]), (2025, (87, 10236), [(85, 2540), (92, 2546), (86, 2566)]),
                          (2026, (88, 10434), [(87, 2550), (89, 2552), (91, 2565)])]:
    av4 = Aav - sum(x[1] for x in qs); oc4 = Ao / 100 * Aav - sum(x[0] / 100 * x[1] for x in qs)
    q.append(dict(quarter=f"FY{fy-2000} Q4 Jul-Sep (DERIVED)", occupancy_pct=round(oc4 / av4 * 100, 1), available_k=round(av4),
                  occupied_chg_pct=None, occupied_chg_range=f"+/- about {0.5 * Aav / av4:.1f} points of occupancy from annual rounding alone"))
q = pd.DataFrame(q).set_index("quarter"); q.to_csv("raw_n1_quarterly_hotels_vs_parks.csv"); print(q.to_string())
# implied change in visitors NOT staying in Disney hotels, for an assumed on-site share s of attendance,
# assuming people per occupied room and park days per room night are unchanged (both UNKNOWN)
print("\nImplied change in attendance by guests not in Disney hotels, fiscal 2025 (hotel +%.1f%%, attendance -1%%):" % a.loc[2025, "occupied_52wk_chg_pct"])
for s in (0.25, 0.35, 0.45):
    for att in (-1.5, -1.0, -0.5):
        h = a.loc[2025, "occupied_52wk_chg_pct"]
        print(f"  on-site share {s:.0%}, attendance {att:+.1f}%: off-site {(att - s * h) / (1 - s):+.1f}%")
