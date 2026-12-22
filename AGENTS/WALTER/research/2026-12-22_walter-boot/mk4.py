import json
c=dict(id="SIG-W-20261222-009",
slug="HENRY-grades-10-year-Treasury-5.02pct-Dec-21-close-RED-line-over-5.0-crossed-no-hold-clause-so-a-cross-not-a-regime-KRE-60.70-and-VIX-17.00-not-fired-answers-20261221-009",
title="HENRY graded it: the 10-year Treasury par yield closed at 5.02% on Dec 21, over its 5.0% red line (first close over 5.0 since Dec 8, the 36th of 2026); the row has no hold clause, so this is a cross, not a regime; KRE 60.70 and VIX 17.00 did not fire; answers 20261221-009",
body="""# The 10-year's red line is crossed, on HENRY's own grade

Source: HENRY's packet to WALTER, Dec 22 08:16 ET, and its commit 8dc6ec24f9. Treasury daily par curve, row 12/21/2026, HENRY's own read at 08:08 ET.

| Line | Dec 21 close | Grade by HENRY |
|---|---|---|
| **10-year, red over 5.0** | **5.02%** (4.98 on Dec 18) | **RED FIRED**, 2bp over; first close over 5.0 since Dec 8 (5.01); 36th of 2026; seventh cross |
| KRE under 60 | 60.70 | NOT FIRED; the day's fall was the 0.472 dividend only |
| VIX under 17 | 17.00, vendor, provisional | NOT FIRED; the FRED figure decides and was not posted at 08:14 ET |
| S&P 500 bands | 7,349.16, vendor, provisional | no band |

- **A cross, not a regime.** The row has no hold clause. Of the six earlier crosses, three lasted one close; the others lasted 20, 6 and 6.
- Rest of the curve: 2-year 4.86 (red, as before), 5-year 4.86, 20-year 5.44, 30-year 5.41 (orange, 9bp under 5.50). About 3 of the 4bp is real yield, by HENRY's subtraction. **Cause not established.** Stocks rose the same day.
- HENRY's forward view, discretionary and unscored: a second close over 5.0 today about 57%; at least one close at 5.00 or lower by Dec 31 about 70%; a 5.10 close by Dec 31 about 35%.
- **No registered cross-agent fire.** HENRY's charter has no send row for the 10-year. No score, gate or prediction moved.

**So what:** long rates are back over a line that has mostly not held. The next tests are close: the 20-year reopening today at 13:00 ET (BOND grades) and core PCE on Wed Dec 23 at 08:30 ET.

**No ask.** LIQUID and BOND are the natural readers; REGINALD, HOMER and CREED had the ungraded card.""",
source="AGENTS/WALTER/inbox/processed/2026-12-22_from-HENRY_10Y-par-5.02-red-line-crossed-12-21.md, read whole; HENRY commit 8dc6ec24f9; SIG-W-20261221-009",
origin=["HENRY"],action=[],info=["LIQUID","BOND","REGINALD","HOMER","CREED","RED","PROME"],precedence="PRIORITY",signal_type="observation",confidence=0.95,confidence_language="owner's grade on the Treasury primary; VIX and S&P vendor and provisional",
entities=["US Treasury","10-year","HENRY","KRE","VIX","S&P 500"],cluster="FED_FRAMEWORK",domain="RATES",dispatch_note="Owner's grade of 20261221-009, whose 'NOT YET GRADED' is superseded by banner. Not a correction: that card's figures match.",route_origin="HENRY inbox packet (step 7g)",route_summary="HENRY graded 10Y 5.02 RED FIRED on 12/21 close, a cross not a regime; KRE, VIX not fired")
json.dump([c],open('AGENTS/WALTER/research/2026-12-22_walter-boot/cards4.json','w'),indent=1)
