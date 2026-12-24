# AEOLUS · HURRICANE — live dossier

> **Last real data refresh: 2026-12-24**  ·  **Dossier written: 2026-12-24 10:42 ET**
> *Two-clock header (PAT-044): `scripts/ledger_staleness.py` reads the first line. It is the data date, not the edit date.*
> Observations → `hurricane/workbook/` · findings → central `workbook/KB.tsv` · synthesis → `STATUS.md`. Flow is one-way. **Feeds:** C1. A worker does not score; C1's score lives in `STATUS.md`.
> The 12/24 refresh covers the LOSS leg only. The basin section carries the 12/10 read and was not re-pulled.

## 1. Where things stand
The 2026 season closed 11/30 and was one of the quietest on record. The live question is the January 1, 2027 property-catastrophe reinsurance renewal, which decides AEO-03 (line: US rate-on-line at or below +5% year on year; resolves 1/15). **No January 2027 renewal result was found as of 12/24.** Every numeric expectation opened points to a fall, and the latest one is steeper than those published in the autumn. These are expectations, not transacted prices.

## 2. January 1, 2027 renewal pricing
**Rate-on-line (ROL) is dollars paid per dollar of cover. A risk-adjusted change also corrects for changes in modelled risk. They are not interchangeable.**

| Scope | Expectation for 1/1/2027 | Basis | Source, date, class |
|---|---|---|---|
| Cat excess-of-loss, region not split | **−15% to −20%** (Bermuda executives, via KBW); 5-10 points steeper than in September; few firm quotes, late renewal | risk-adjusted | Artemis 12/21; Royal Gazette 12/23. SECONDARY |
| Property cat, region not split | **at least −10%**, back to about 2022 levels (Morningstar DBRS) | not stated | Insurance Business 12/11. SECONDARY |
| Property cat, region not split | −10% to −15% (Autonomous) | not stated | Global Re commentary, updated 12/03. SECONDARY |
| Upper layers (4-8% ROL) / 8-15% ROL layers | −20% or more / about mid-teens (one participant, via TD Cowen) | not stated | Option Beast blog 12/13. SECONDARY, weak: a blog relaying a broker note |
| **US only** | **no separate figure found** | | |
| **Florida only** | **no January figure found**; Florida homeowner specialists mostly renew June 1 | | Business Model Analyst (undated in our read). SECONDARY |

**AEO-03's resolving instrument:** Guy Carpenter US Property Catastrophe Rate-on-Line Index. It measures dollars paid on a consistent programme base and is NOT risk-adjusted. **Guy Carpenter now trades as Marsh Re**, so the January 2027 index may carry the Marsh Re name.

| Renewal | Briefing (PRIMARY press release) | US index change | When the index figure was out |
|---|---|---|---|
| 1/1/2024 | 12/28/2023 | **+5.25%** (PRIMARY chart page) | January 2024; exact day not established |
| 1/1/2025 | 12/30/2024 | **−6.2%** (PRIMARY PDF) | reported 1/06/2025 (Insurance Journal); PDF created 1/07 |
| 1/1/2026 | 12/29/2025 | **−12%** (PRIMARY PDF) | PDF created 12/26/2025; reported 12/30 (Carrier Management) |

- The three press releases as read do not print the US index change. It sits in the renewal report and the chart. In 2025 the index was reported about a week after the briefing, so a briefing without it is not proof that it will be missing.
- The 2025 and 2026 PDFs call the figure "Preliminary January analysis, subject to updates".
- Where to look: `guycarp.com/insights/renewal-hub.html` (HTTP 200 on 12/24, still headed by the September outlook).

## 3. Evidence against the soft-market view
None of it points to a rise at 1/1/2027. It bears on how far prices fall and on what comes after.
- **Quotes are late and thin** (KBW, 12/21): few firm data points, so the −15% to −20% is itself lightly tested. KBW names significant late-December market disruption as the one downside for buyers who wait.
- **Terms are holding:** per-event attachment points are generally steady in nominal terms at January 2023 levels (KBW, 12/21).
- **Some capacity has been pulled:** Munich Re's Golling said there are segments where it may "walk away from business", citing US liability and some property-cat programmes where it has cut capacity (Business Insurance, 9/08, SECONDARY; three months old).
- **Adequacy is thinning:** AM Best's Hofmeister warned in September that a third year of double-digit cuts could near a "breaking point"; several executives put a $100bn+ insured loss year in 2027 as enough to stop the falls at the FOLLOWING January (Royal Gazette, 12/23, SECONDARY).
- **Precedent for a miss:** the same US index rose 5.25% at 1/1/2024, which would have been above a +5% line, after far harder 2023 pricing.
- **Not found:** trapped collateral, or loss-hit programmes repricing upward at this renewal. Cat-bond spreads: last opened read is 4.57% [2026-09-25], stale. Search-result text, not opened, says 4.33% at 10/30 and a slight rise in the last week of November data. A cat-bond spread is not ROL.

## 4. Loss tally (PERIL is not LOSS)
| Publisher | Period | Global insured nat-cat | Against its own 10-year average | Class |
|---|---|---|---|---|
| **Swiss Re Institute** | **full-year 2026, preliminary** | **$90bn** (2025: $112bn, inflation-adjusted) | **−26% vs $122bn (2016-2025) = 73.8%** | PRIMARY, 12/16 |
| Gallagher Re | nine months | about $92bn | 71.9% of $128bn | SECONDARY, carried |
| Aon | nine months | $91bn | none given | SECONDARY, carried |

Swiss Re: first year under $100bn in seven; no single event above $10bn; severe thunderstorms at least $53bn, of which about $43bn US. Its $102bn / $133bn / −23% line adds man-made losses, so do not mix it with the nat-cat line. Swiss Re's full year is below the two brokers' nine-month totals: the perimeters differ, so never subtract one from another. No full-year 2026 total from Aon, Gallagher Re, Munich Re, Verisk or KCC was found.

**Isaias (10/10 landfall):** industry estimates $1-4.5bn (carried, KB-AEO-276); KCC's is $3bn privately insured (Insurance Business 12/11, SECONDARY). Florida regulator count is CORAL's number.

**Late events: no industry insured-loss estimate found for any of the three.**
| Event | State on 12/24 |
|---|---|
| Florida Panhandle floods (12/22-23 on) | none found; the event is days old |
| Seattle snowstorm (12/20-21) | none; Beinsure 12/21 states no verified estimate was available |
| California storm (11/30-12/02) and December tides | none; Beinsure 12/08 says no industry estimate; Marsh Re 12/03 gives no loss figure, flood-insurance take-up below 2%. AccuWeather's $8-12bn is total economic damage, NOT insured. Pacifica's $88m (12/12) is one city's damage estimate, NOT insured |

## 5. Basin (12/10 read, season closed)
- Final ACE **19.5325** = 15.93% of the 1991-2020 mean 122.5842. 10 named storms, 1 hurricane, 1 major. Isaias landfall 90 kt operational, 6 kt short of major.
- CSU 12/10 special note: "a high likelihood of an above-normal season next year" (qualitative, about 8 months ahead of the peak).
- NHC storm reports not yet posted on 12/10: Edouard, Fay, Gonzalo, Hanna, Isaias.
- TSR's 2027 outlook is unread (HTTP 403); AEOLUS declined the retry (KB-AEO-393).

## 6. Threshold state (reported, not graded)
| Line | Value | Margin |
|---|---|---|
| AEO-03: US ROL at or below +5% | no print yet | not measurable; opened expectations sit 15 to 25 points below the line, on a mostly different basis |
| ROL Yellow +5% / Orange +15% / Red +25% | no print yet | not measurable |
| Cat tally Yellow at or above 110% of 10-year average | 73.8% (Swiss Re, full year, preliminary) | 36.2 points below |
| Single insured event above $10bn | none in 2026 (Swiss Re) | not met |
| ACE Yellow 134.8 | 19.5325 final | 115.27 below, season closed |

## 7. Dated clocks
Late December to about 1/09: broker renewal reports · 1/15 AEO-03 resolves · January: Munich Re, Aon and Gallagher Re full-year tallies usually appear · 4/08 CSU first numeric 2027 forecast · 5/15 routine NHC outlooks resume.

## 8. Open items for AEOLUS
1. `SOURCES.md` still marks artemis.bm as stopped for good. It answered one ordinary request on 12/24 (HTTP 200), so WQ-897 A applies. The cat-bond page was not re-read because this run was capped at one request.
2. `SOURCES.md` has no primary commands for the loss leg. Candidates that worked: Swiss Re press release, Guy Carpenter chart PDFs, renewal hub.
3. NOAA quotes ACE against the median 129.25; AEOLUS uses the mean 122.58. Never read the percentages across.
4. `STORMS.tsv` 2026-09-01 row: a secondary's "40 mph" against the b-deck's 40 knots. Still uncorrected.

## Archive
2026-12-10 vintage of this file: `archive/DOSSIER_2026-12-10_vintage.md`. Older: `../archive/HURRICANE_DOSSIER_ARCHIVE_2026-12-10_sections-0929-to-1029.md`, `../archive/HURRICANE_DOSSIER_ARCHIVE_2026-10-10_sec0-6.md`.
