# AEOLUS · HURRICANE — RUN REPORT (most recent run only)

run_date: 2026-12-24 10:42 ET (worker spawn by AEOLUS; loss leg and January 1, 2027 renewal; storms not re-pulled)

**The published evidence SUPPORTS US rates at or below +5%. Every numeric expectation opened is a fall, and the newest is the steepest: 15-20% risk-adjusted (KBW, reported 12/21 and 12/23). No January 2027 result or index was found, so this is expectation, not a print. None of the opened expectations gives a US-only figure.**

observations_added:  0 rows to SERIES.tsv (no loss-leg instrument is in this folder's vocabulary), 6 to LOG.tsv, 0 to STORMS.tsv. DOSSIER.md rewritten as one current account; the prior file is verbatim in hurricane/archive/DOSSIER_2026-12-10_vintage.md.

threshold_state (reported, not graded):
- AEO-03, US ROL at or below +5%: no print. Opened expectations run −10% to −20%, 15 to 25 points below the line, but KBW's is risk-adjusted while the index is not, and none is US-only.
- ROL Yellow +5% / Orange +15% / Red +25%: no print. NOT-FIRED.
- Cat tally Yellow at or above 110% of 10-year average: Swiss Re full-year 2026 preliminary 73.8%, 36.2 points below. NOT-FIRED.
- Single insured event above $10bn: none in 2026 per Swiss Re. NOT-FIRED.
- Gulf/FL system and ACE: season closed; carried from 12/10 (ACE 19.5325), not re-pulled.

changes:
- 1/1/2027 pricing. No separate Florida or US January figure was found.
  - KBW: −15% to −20%, risk-adjusted, region not split; 5-10 points steeper than in September. Artemis 12/21, Royal Gazette 12/23. SECONDARY.
  - Morningstar DBRS: at least −10%. Insurance Business 12/11. SECONDARY.
  - Autonomous: −10% to −15%. Global Re, updated 12/03. SECONDARY.
  - TD Cowen: upper layers −20% or more, 8-15% ROL layers about mid-teens (one participant). Option Beast blog 12/13. SECONDARY, weak.
- Resolving instrument: Guy Carpenter US Property Catastrophe Rate-on-Line Index, raw, not risk-adjusted. All values and briefing dates PRIMARY:
  - 1/1/2024: +5.25%; briefing 12/28/2023; index out in January 2024, exact day not established.
  - 1/1/2025: −6.2%; briefing 12/30/2024; index reported 1/06/2025.
  - 1/1/2026: −12%; briefing 12/29/2025; index reported 12/30/2025.
- Loss tally: Swiss Re full-year 2026 preliminary $90bn, −26% against its $122bn 10-year average. PRIMARY, 12/16. Prior figure was Gallagher Re's nine months at 71.9%. No full-year total found from Aon, Gallagher Re, Munich Re, Verisk or KCC.
- Late losses: no industry insured-loss estimate found for the Panhandle floods, the Seattle snowstorm or the California December storm and tides.
- Evidence against softening (it bears on the size of the fall and later years; none points to a rise now):
  - Few firm quotes and a late renewal; attachment points generally holding (KBW, 12/21).
  - Munich Re has cut capacity on some property-cat programmes (Business Insurance, 9/08).
  - AM Best warned in September of a "breaking point" after a third year of double-digit cuts (Royal Gazette, 12/23).
  - The US index did rise 5.25% at 1/1/2024, above a +5% line.
  - No trapped collateral and no upward repricing of loss-hit programmes was found.

proposed_findings (PROPOSALS only; AEOLUS adjudicates):
- P1: Swiss Re full-year 2026 preliminary: $90bn, 73.8% of its 10-year average, no event above $10bn. Source: Swiss Re press release 12/16. If a series row is wanted, `ytd_global_insured_natcat_pct_10yr` belongs to wildfire/ and is keyed to Gallagher Re, so the publisher change needs a ruling or label.
- P2: 1/1/2027 expectations steepened to −15% to −20% risk-adjusted. Sources: Artemis 12/21, Royal Gazette 12/23. Both report the same KBW note, so count it once.
- P3: AEO-03 grading notes, before the print: (a) Guy Carpenter now trades as Marsh Re, so the index may be renamed; (b) the briefing press release did not carry the US index figure in any of the three years, and in 2025 the figure was reported a week later, so check the report, chart and renewal hub before calling NO-VERDICT; (c) the January figure is labelled preliminary.
- P4: SOURCES.md: change artemis.bm from stopped for good to open (HTTP 200 today, WQ-897 A), and add the Swiss Re and Guy Carpenter primary pages. Not edited by this worker.

gaps:
- Cat-bond spread NOT re-read: this run was capped at one artemis.bm request and it went to the KBW article. Last opened read 4.57% [9/25]. Unopened search text says 4.33% at 10/30, with a slight rise in the last week of November data.
- reinsurancene.ws: HTTP 403, "Just a moment... Enable JavaScript and cookies to continue". Stopped. Two requests went out in one batch, so the second was sent before the first refusal was read. Its report that Hannover Re sees no easing of price cuts at 1/1 is therefore search text only and is not used above.
- theinsurer.com: HTTP 401, "Please enable JS and disable any ad blocker". Stopped.
- preventionweb.net: HTTP 403, "Security check Enable JavaScript and cookies to continue - Managed Challenge". Stopped; the Swiss Re primary replaced it.
- guycarp.com: two guessed addresses returned HTTP 404 (insights/renewal-resource-center.html and a 2026 chart PDF name); the correct links were then taken from the site's own pages.
- KBW, DBRS, Autonomous and TD Cowen notes were read only through press reports. Not found: any 1/1/2027 publication from Gallagher Re, Howden or Aon. The Marsh Re September outlook PDF was keyword-searched, not read in full; it names continued property rate softening.
- Late-loss searches run: "insured loss estimate December 2026 Florida Panhandle flood OR Seattle snowstorm OR California storm KCC Verisk"; "Florida Panhandle flooding December 2026 insured losses estimate"; "Florida Panhandle flash flood Pensacola December 2026 rainfall damage homes flooded insurance claims"; "Seattle snowstorm December 20 2026 insured losses damage estimate"; "Washington state snowstorm OR windstorm December 2026 insured losses Aon OR Gallagher Re OR KCC weekly cat report"; "California king tides storm December 2026 insured loss estimate coastal flooding"; "Verisk OR KCC OR PERILS insured loss estimate December 2026 storm flood winter event".
- NHC, CSU, NOAA and ACE instruments not pulled: outside this run's scope.
