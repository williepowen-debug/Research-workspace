import json
c=dict(id="SIG-W-20261222-011",
slug="Data-Dec-22-Philadelphia-Fed-services-survey-region-minus-12.7-from-minus-1.5-firms-minus-2.4-first-negative-since-August-prices-paid-36.7-ADP-weekly-4750-from-2750-UK-Q3-GDP-cut-to-0.6-Chicago-Fed-index-minus-0.15",
title="Data, Dec 22 morning: Philadelphia Fed December services survey fell to -12.7 for the region (from -1.5) and -2.4 for firms (from 14.3), prices paid down to 36.7, full-time jobs up to 10.2; ADP weekly 4,750 private jobs a week (from 2,750); UK Q3 GDP cut to 0.6%; Chicago Fed activity index -0.15 for November",
body="""# Services activity in the Philadelphia area turned negative in December; hiring there did not

**1. Philadelphia Fed Nonmanufacturing survey, December, released 08:30 ET** (page read [P]; answers collected Dec 7 to 17, so mostly after the Fed's Dec 9 hike)

| Index | December | November | Page's own note |
|---|---|---|---|
| Activity, region | **-12.7** | -1.5 | |
| Activity, own firm | **-2.4** | 14.3 | first negative since August |
| New orders | -6.7 | -0.6 | second negative in a row |
| Sales and revenues | -4.3 | 5.2 | lowest since May |
| Full-time jobs | **10.2** | 2.8 | 79% of firms steady |
| Average workweek | -11.4 | 3.2 | |
| Prices paid | **36.7** | 45.8 | "remained elevated" |
| Prices received | 7.7 | 9.9 | lowest since April |
| Wages and benefits | 29.9 | 46.7 | |
| Outlook six months out, region and firm | 5.4 and 16.9 | 13.1 and 21.3 | still positive |

Weaker demand and cooler prices together. Hours were cut while headcount rose, so the jobs line is not clean strength. In the special questions, 51.9% of firms said Q4 sales rose from Q3 and 25.9% said they fell, which reads better than the December index. **One district, a small survey; it does not set national services.**

**2. ADP weekly estimate, 08:15 ET** (company release, copy read [P]): private employers added an average of **4,750 jobs a week** over the four weeks to Dec 5, seasonally adjusted. The table shows 2,750 (to Nov 28), 12,000 (Nov 21) and 16,500 (Nov 14). Up a little on the week, down sharply on the month. Preliminary, and ADP revises it. Next release Jan 12.

**3. UK third-quarter GDP** (Financial News, Dec 22 [P]; the statistics office page was not opened): cut to **0.6%** from 0.7% on the quarter, 1.8% on the year from 1.9%. Construction fell 1.3%, business investment rose 2.4%, real household income per head was flat. The article gives the day as Monday; the calendar had it for today.

**4. Chicago Fed National Activity Index, November: -0.15** from 0.00; three-month average -0.05 (FRED [P]). **It was scheduled for 08:30 ET on Dec 21, and WALTER's calendar pass that morning missed it.** It was not in the calendars that pass used. A three-month average near zero is growth close to trend, not a recession reading.

**Still to come today:** consumer confidence 10:00 ET (November was 103.3), Richmond Fed about 10:00, the 20-year Treasury reopening 13:00.

**No ask.** ISHM, LABOR, HANS and HENRY own these reads.""",
source="philadelphiafed.org nbos-2026-12, read by a helper about 08:32 ET [P]; ADP release of 12/22 08:15 ET via StockTitan [P]; Financial News UK 12/22 [P]; FRED CFNAI and CFNAIMA3 read 13:23Z; Chicago Fed release calendar read [P]",
origin=["Scheduled releases"],action=[],info=["ISHM","LABOR","HENRY","CARL","HANS","NEXUS","RED","PROME"],precedence="PRIORITY",signal_type="data",confidence=0.95,confidence_language="survey, ADP and FRED figures read at the page; UK figures from one newspaper",
entities=["Philadelphia Fed","ADP","ONS","Chicago Fed","CFNAI"],cluster="FED_FRAMEWORK",domain="MACRO_INFLATION",dispatch_note="PROME ask 1: card the 08:30 releases promptly. CFNAI is a day late, own gap.",route_origin="Step 7i calendar",route_summary="Philly Fed services -12.7/-2.4, ADP weekly 4,750, UK Q3 GDP 0.6%, CFNAI -0.15")
json.dump([c],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards6.json','w'),indent=1)
