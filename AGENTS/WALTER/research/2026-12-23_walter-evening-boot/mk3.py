import json
D='AGENTS/WALTER/research/2026-12-23_walter-evening-boot/'
b="""Follow-up checks Will asked for at 17:00 ET Dec 23. River levels are National Weather Service gauges, last observations 15:30 to 16:30 ET (Mossy Head's is from 11:30 ET).

| # | Item | Basis | Owner |
|---|---|---|---|
| 1 | **Choctawhatchee near Bruce-Ebro (Walton, Washington): forecast 17.7 ft Monday Dec 28, moderate**; 9.78 ft now. Not on card 016. I saw no Weather Service warning for this gauge and have not read what floods at that level | NWS gauge page data, read | combo:CORAL/panhandle-flood CORAL, AEOLUS |
| 2 | **Forecasts unchanged on card 016's rivers.** Chipola near Altha 14.31 ft, crest 25.8 ft Friday morning (houses from 23.0). Blackwater near Baker 11.85 ft and already in minor flood, crest 16.5 ft about 01:00 ET Thursday (homes from 16.0). Shoal near Crestview 6.77 ft, crest 10.3 ft Friday. Caryville 7.54 ft, crest 16.0 ft Sunday | same | combo:CORAL/panhandle-flood CORAL, AEOLUS |
| 3 | **Flash flood warnings still live** at 17:01 ET, tagged considerable, for Fort Walton Beach, Destin and Niceville (to 18:30 ET), Walton, and Holmes, Jackson and Washington. No flash flood emergency. No state or county declaration, rescue or count of flooded homes found in three searches | NWS alerts, read; searches, pages not read | combo:CORAL/panhandle-flood CORAL, AEOLUS |
| 4 | **Fermi (FRMI): Toby Neugebauer's trust and company sold 1,000,000 shares on Dec 17 at an average $2.20** ($2.035 to $2.365). This is the sale the Form 144 on 20261221-008 announced. No tenant lease, 8-K or Texas Tech extension on EDGAR since Dec 7; the deadline is Dec 31 | Form 4 filed Dec 21, read at SEC | combo:VULCAN/fermi VULCAN |

**Checked, nothing new:** no Moody's or Fitch move on Nvidia found after S&P's cut (search; Moody's last known: Aa1, stable, Nov 18). No UKMTO email after 266-26. No report found of a new hit on the Jazan refinery; the Houthis' Dec 22 claims on Uthmaniyah, Riyadh and Jazan port are already in FALCON's record (KB-768), and I found no Saudi confirmation of the first two."""
json.dump([dict(id="SIG-W-20261223-022",slug="Small-items-6-Dec-23-evening-Choctawhatchee-near-Bruce-forecast-17.7-ft-Dec-28-Panhandle-river-forecasts-unchanged-Fermi-Neugebauer-sold-1M-shares-at-2.20-Dec-17",
title="Small items 6, Dec 23 evening: Choctawhatchee near Bruce forecast 17.7 ft Dec 28, other Panhandle river forecasts unchanged, Fermi insider sale completed",
source="NWS gauges and alerts, SEC Form 4, read 2026-12-23 about 22:01Z",origin=["NWS","SEC EDGAR"],action=[],info=["CORAL","AEOLUS","VULCAN","PROME"],
precedence="ROUTINE",signal_type="event",confidence=0.9,confidence_language="confirmed: gauges, alerts and Form 4 read at source; absences are from searches",
cluster="MISC",domain="MULTI",entities=["National Weather Service","Choctawhatchee River","Fermi Inc."],
dispatch_note="Small items (WQ-622 A). Follow-up to 20261223-016 and 20261221-008.",route_origin="WILL-REQUEST",
route_summary="Choctawhatchee at Bruce fcst 17.7 ft 12/28; Chipola, Blackwater, Shoal unchanged; Fermi Neugebauer sold 1M shares at 2.20",body=b)],open(D+'cards3.json','w'),indent=1)
