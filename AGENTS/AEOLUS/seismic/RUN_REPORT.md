# AEOLUS · SEISMIC — RUN REPORT (most recent run only)

run_date: 2026-12-10T16:52-05:00 · run type: GAP SCAN 2026-10-29 -> 2026-12-10 (full gap, all five triggers)

```
observations_added:  4 rows to SERIES.tsv, 3 to LOG.tsv, 3 to EVENTS.tsv
threshold_state:
  S-1 volcanic climate | GVP RSS HTTP 200; new eruptive: Pelorus Reef (Tonga, submarine, from 11/20, aviation Yellow); no VEI, no stratospheric SO2 reported; no SO2 command registered | NOT-EVIDENCED
  S-2 insured cat      | FDSN 10/29-12/10: M7.0+ = 1 (M7.4 Aleutians 295 km ESE of Attu Station 11/30, PAGER green, no insured urban zone); M6.0+ = 19; PAGER red/orange = 0 | NOT-FIRED (not met on the README OR table reading)
  S-3 aviation >48h    | no closure in GVP; no VAAC command registered | NOT-EVIDENCED (instrument gap)
  S-4 energy infra     | no named asset in pulled USGS content; no registered instrument | NOT-EVIDENCED (instrument gap)
  S-5 US volcano       | Kilauea WATCH/ORANGE since 2026-12-08 23:43:35Z at Very High Threat, still so at 12/10 notice | LETTER MET NOW on both legs (current, not historical); worker does not fire; AEOLUS grades. Log-only for promotion count per WQ-731.
changes:
  - Kilauea ADVISORY/YELLOW -> WATCH/ORANGE 2026-12-08 23:43:35Z (10/29 read was ADVISORY/YELLOW since 10/17). HVO: precursory activity for episode 58 began 12/8; episode likely 12/10-12/12.
  - Shishaldin no longer in elevated list (elevated 4 -> 3). Great Sitkin unchanged WATCH/ORANGE High Threat.
  - usgs_significant_30d 18 -> 24; max 7.7 -> 7.4; gvp_weekly_items 20 -> 23 (edition 12/2).
  - No M7+ onshore near an insured zone; the gap's only M7+ is remote Aleutians.
proposed_findings:
  - P1 (KB candidate): Kilauea S-5 letter met 2026-12-08 23:43:35Z (USGS volcanoApi/elevated + HVO synopsis); second WATCH/ORANGE span at Very High Threat in 3 months; alert-only, log-only under WQ-731. AEOLUS to grade and decide whether to say so in STATUS.
  - P2 (KB candidate, baseline): 10/29-12/10 gap: 1 M7+, 0 PAGER orange/red among 19 M6+, so 'quiet' is the base case again.
  - P3 (instrument): S-1/S-3 have no SO2 or VAAC command registered; Pelorus Reef shows the gap (no way to read stratospheric injection or ash advisories from SOURCES.md). Proposal only.
gaps:
  - GVP RSS carries one edition only (week 11/26-12/2); weeks 10/29-11/25 not visible. HTTP 200 this run (the 10/29 run saw 403).
  - volcanoApi/elevated returns only the latest alert change; Kilauea states between 10/17 and 12/8 beyond prior-state ADVISORY/YELLOW are unobserved.
  - hansApi notice link (from the elevated record) returned HTTP 200 with body [] ; not pursued, no substitute used.
  - No SO2 (NASA) or VAAC pull: not registered in SOURCES.md.
sources_http: USGS significant_month 200 · USGS FDSN query (SOURCES.md API base, M6.0+, 10/29-12/11) 200 · USGS volcanoApi/elevated 200 · GVP WeeklyVolcanoRSS (with -A research-bot/1.0) 200
```
