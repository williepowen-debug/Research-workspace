# MARCO-DR-4: is there measurable evidence that more US citizens emigrated in 2025–2026, and what are the best instruments?
**Date:** 2026-11-30 (research 14:56–15:2x ET) | **Mode:** Thesis | **Commission:** MARCO-DR-4 (MARCO prompt 4, `AGENTS/MARCO/research/DEWEY_PROMPTS_2026-07-31.md`), run on Will's word 2026-11-30 13:52 ET (WILL_QUEUE 780; DOCKET row dated 2026-12-04). Session `dewey-dr4-2026-11-30-51110cc6`. | **Confidence:** High on the four series DEWEY counted or pulled itself (Federal Register list, Eurostat, OECD, IRCC). Medium-to-low on leg-reported national figures (marked). No instrument counts US citizens leaving the US.

## Key finding
**A population-scale rise is NOT SHOWN.** One series shows a real 2025 step up, and it is small and Europe-only. The step up does not stand out from the pre-2020 trend.

1. **The renunciation list is not at a record.** The IRS quarterly list (the expatriate names the Federal Register publishes) carried 4,889 names in 2025. Three earlier years were higher: 2020 at 6,705, 2016 at 5,409 and 2017 at 5,132 (DEWEY name-row count of every notice, 2008 to Q3 2026). The new Q3-2026 notice (2026-10-30) brings January to September 2026 to 4,574 names, +16.2% on the same months of 2025. That rise comes on top of a fee cut from $2,350 to $450 on 2026-04-13.
2. **Europe's first residence permits to US citizens rose in 2025.** Eurostat counts 91,615 for 2025 against 80,424 in 2024. Excluding students, the count is **59,029, against a flat 48,226 to 49,545 in 2019 and 2022 to 2024 (+9,549, +19.3% on 2024)**. On the 2015–2019 slope it is still slightly **below** trend (projected about 61,900). The stock of valid permits grew +16,040 (+4.5%), slower than 2024's +19,418.
3. **The largest single non-European destination fell.** Canada admitted 7,520 US citizens as permanent residents in 2025, the lowest of 2015–2025 apart from COVID 2020. January to September 2026 is 5,665 (−2.9% YoY), and OECD's 29-country inflow of US citizens was 137,829 in 2024 against 148,508 in 2019.
4. **Scale.** Even taken entirely as emigration, the 2025 European excess (about 9,500 to 11,200 people) is **0.003% of the US population (about 341 million)**. It is 0.1% to 0.25% of the estimated 4.4 million (FVAP 2022) to 9 million (State Department) Americans already abroad.

**Verdict by series:** EU first permits **SHOWN** for 2025 against the 2022–2024 plateau, **not distinguishable** from the 2015–2019 trend. IRS list **NOT SHOWN** (within its 2013–2023 range; 2026 rise confounded by the fee cut). Canada, Mexico, Australia, New Zealand, Japan and Korea **NOT SHOWN** (flat or falling). Overall: **NOT SHOWN as a population movement. A cross-country 2025 total is CANNOT TELL until OECD's 2025 inflow data (2027).**

## What changed in the question since July (read against MARCO's files, 2026-11-30)
| # | Change | Why |
|---|---|---|
| 1 | **"Never researched" is no longer true.** MARCO's own sub-agent wrote `domain/sources/EMG/EMG_DATA_STREAMS.md` and `EMG_WSJ_VALIDATION.md` on 2026-04-21 (commit aee781d53f). MARCO re-counted the Federal Register notices on 2026-09-24 (VX-MARCO-EMG-01, KB-MARCO-EMG-02, FIGURES.md line 181). **It stays true for the destination side:** the Canada, Portugal and Spain streams recommended in April were never pulled into the workbook (no value carried). | DR-4 therefore ADDS to the IRS leg and BUILDS the destination leg, not the reverse |
| 2 | The IRS leg is extended back to 2008 and forward to the **Q3-2026 notice of 2026-10-30**. MARCO's VX row is still waiting for that notice ("STALE BY DESIGN — NEXT PRINT: IRS Q3-2026"). | Base rate and the newest quarter |
| 3 | **Europe-wide instrument added**: Eurostat `migr_resfirst` / `migr_resvalid` (2025 already published). It replaces seven national portals for the base-rate question. | One harmonised series, by reason, back to 2008 |
| 4 | **Bias direction of the IRS list corrected** (see §IRS list weaknesses). MARCO's band text says the list "captures covered expatriates, not emigrants". The notice text says otherwise. | A fact in MARCO's band basis |
| 5 | Prompt items answered as **UNREACHED or not a flow**: State Department passport counts (travel.state.gov 403, per standing instruction), Mexico's residence-card bulletins (403), and relocation-industry data (no free series found). | Listed, not inferred |

## Ranked instruments (by usability for "did US-citizen emigration change?")
| Rank | Instrument | Free? | Cadence · lag | Counts exactly | Back to | Citizens vs residents · movers vs stayers | Latest observation | Pre-2024 base rate |
|---|---|---|---|---|---|---|---|---|
| 1 | **Eurostat first residence permits to US citizens** (`migr_resfirst`, by reason) [PRIMARY] | Free API | Annual · ~10 months | First permit (≥3 months' validity) issued to a US **citizen**, by EU state and reason | 2008 | Citizens. Separates students (EDUC); excludes short visits; family/work/other include temporary stays | **2025: 91,615 total; 59,029 excl. students** (published by 2026-11-30) | 2015–2019 total 60,840→75,765; non-student 39,100→48,226; 2022–2024 plateau ~49,000 |
| 2 | **IRS quarterly expatriate list** (Federal Register, IRC 6039G) [PRIMARY] | Free (FR API, govinfo) | Quarterly · 1–2 months after quarter; lumpy | Names of people losing citizenship **plus long-term green-card residents ending residency**, by quarter IRS *received* the information | 1997 (counted here 2008→) | Mixes citizens and LTRs; renunciants usually already live abroad, so it times a legal act, not a move | **Q3-2026: 1,331** (FR 2026-22229, 2026-10-30); trailing 4Q 5,528 | 2013–2023 mean 3,953/yr (range 2,071–6,705) |
| 3 | **Canada IRCC PR admissions, US citizenship** [PRIMARY] | Free (open.canada.ca XLSX, monthly) | Monthly · ~6–8 weeks | New permanent residents (landings) holding US citizenship; rounded to 5 | 2015 | Citizens. Landing, not arrival: many already in Canada on permits; 12–24 month application lag; set by Canada's levels plan | **Jan–Sep 2026: 5,665** (file "January 2015 – September 2026", updated 2026-11-17) | 2015–2019 mean 9,392/yr; 2021–2023 mean 11,003 |
| 4 | **OECD International Migration Database, inflows of US citizens** (B11) [PRIMARY] | Free SDMX | Annual · ~2 years | National inflow definitions (permits or registers) of US **citizens**, 35 countries | 2000 | Citizens; definitions differ by country (students in some) | **2024** (29-country set: 137,829) | 2015–2019: 142,273→148,508 |
| 5 | Spain INE flows / population by nationality (leg A) [PRIMARY per leg; not re-read] | Free | Annual + half-year | Immigration of US nationals; resident US nationals | 2008 | Citizens | 2024: 15,632 (matches OECD); 2025 ~16.4K (leg-reported) | 2015 5,625 → 2019 9,114 (continuous rise) |
| 6 | UK Home Office citizenship grants / visas to US nationals (leg A) [PRIMARY per leg; rounded, not re-read] | Free | Quarterly | Naturalisations of US nationals **already resident**; entry visas by route | 2005 | Citizens; grants measure settled residents deciding, not arrivals | YE Jun 2026: grants ~6,600; work visas ~8K (flat) | Grants ~2,100–2,700/yr 2015–2023 |
| 7 | FVAP Overseas Citizen Population Analysis (leg C) [secondary via leg] | Free | Biennial · ~1 year | Modelled stock of US citizens abroad | 2016 | Stock, model-driven | 2022: 4.4M (2.8M voting-age) | 2018: 4.8M; 2020: 4.4M |
| 8 | State CLN demand stated in fee rules [PRIMARY] | Free (FR) | Irregular | Requests for a certificate of loss of nationality by renunciation | 2010 | Citizens only | 4,661/yr (FY2021-based; repeated unchanged in the 2026 rule) | 956 (2010) → 3,436 (2014) |
| 9 | Intent: Gallup desire-to-emigrate; search interest; consultancy surveys (leg C) | Free / paywalled | Annual / daily | **Intent, not movement** | 2007 | — | Gallup ~20–21% of US adults (2024–25, NEWS) | ~10–16% (2011–2019, NEWS) |
| — | Not usable: SSA beneficiaries abroad (stock; ssa.gov 403); FBI NICS "renounced" (cumulative stock, secondary only); passport issuance (travel documents, not moves; unreached); WSJ "180,000 in 15 countries" (paywalled, not reproducible); relocation-industry (no free series) | | | | | | | |

## DEWEY primary pulls (2026-11-30; free; recipes, no scratch paths)
### P1. IRS expatriate list, every notice 2008 → Q3-2026
Recipe: Federal Register API `documents.json?conditions[term]="chosen to expatriate"&conditions[agencies][]=internal-revenue-service`, then each notice's `full_text_xml_url`. Count `<ROW>` elements in the name table and assign each to the quarter-end date in its preamble. The 2024-01-29 notice misstated its quarter and was corrected to Q4-2023 by FR 2024-20543. The three corrections (2024-20543, 2026-01095, 2026-23747) fix a date or a spelling and change no count. Method identical to MARCO's 9/24 count: MARCO's 2024 (4,819) and 2025 (4,889) reproduce exactly.

| Year (receipt quarter) | Q1 | Q2 | Q3 | Q4 | Total |
|---|---|---|---|---|---|
| 2008 | 123 | 23 | 22 | 63 | 231 |
| 2010 | 179 | 560 | 397 | 398 | 1,534 |
| 2012 | 460 | 189 | 238 | 45 | 932 |
| 2013 | 679 | 1,130 | 560 | 631 | 3,000 |
| 2014 | 1,001 | 576 | 776 | 1,062 | 3,415 |
| 2015 | 1,335 | 460 | 1,426 | 1,058 | 4,279 |
| 2016 | 1,158 | 508 | 1,379 | 2,364 | 5,409 |
| 2017 | 1,313 | 1,758 | 1,376 | 685 | 5,132 |
| 2018 | 1,099 | 1,086 | 1,104 | 685 | 3,974 |
| 2019 | 1,018 | 609 | 183 | 261 | 2,071 |
| 2020 | 2,907 | 2,406 | 732 | 660 | **6,705** |
| 2021 | 228 | 733 | 977 | 488 | 2,426 |
| 2022 | 568 | 1,473 | 750 | 1,024 | 3,815 |
| 2023 | 536 | 830 | 749 | 1,145 | 3,260 |
| 2024 | 344 | 1,717 | 2,123 | 635 | 4,819 |
| 2025 | 1,285 | 1,057 | 1,593 | 954 | 4,889 |
| 2026 | 1,462 | 1,781 | **1,331** | due ~late Jan 2027 | 4,574 (Q1–Q3) |
*(2009 742; 2011 1,781.)*

- **Base rate:** 2013–2023 mean 3,953, standard deviation 1,370. 2025 is +0.7 standard deviations; the trailing 4 quarters to Q3-2026 (5,528) are +1.1. 2025 ranks 4th of 13 years (2013–2025).
- **Pre-2024 trend:** the step up came in **2013–2016**, from about 1,000–1,800 a year in 2010–2012 to 3,000–5,400. That rise tracks a known administrative cause: FATCA reporting phasing in from 2014 (enacted 2010) [INFERRED from timing; widely attributed in tax-practitioner reporting]. There is no upward trend from 2016 to 2023.
- **2026 so far:** Q1–Q3 4,574 vs 3,935 (+16.2%) and vs 4,184 in 2024 (+9.3%). Q3 alone was 1,331 vs 1,593 (−16.4%). The 2026 calendar total needs Q4 ≥ 2,132 to beat 2020's 6,705.

### P2. Eurostat permits to US citizens (EU27_2020; API `migr_resfirst`, `migr_resvalid`, `citizen=US`, `unit=PER`, read 2026-11-30)
| Year | First permits total | Education | Family | Employment | Other | Non-student | Valid permits (stock, 31 Dec) |
|---|---|---|---|---|---|---|---|
| 2015 | 60,840 | 21,740 | 16,782 | 13,258 | 9,060 | 39,100 | 265,773 |
| 2019 | 75,765 | 27,539 | 18,436 | 20,138 | 9,652 | 48,226 | 299,569 |
| 2020 | 45,168 | 13,246 | 13,978 | 12,190 | 5,754 | 31,922 | 279,710 |
| 2022 | 75,044 | 26,818 | 18,225 | 18,120 | 11,881 | 48,226 | 316,518 |
| 2023 | 78,911 | 29,366 | 18,348 | 18,415 | 12,782 | 49,545 | 334,395 |
| 2024 | 80,424 | 30,944 | 18,700 | 16,617 | 14,163 | 49,480 | 353,813 |
| **2025** | **91,615** | 32,586 | **23,177** | 18,876 | **16,976** | **59,029** | **369,853** |

By country, 2024→2025 first permits: Spain 15,638→15,810 (Family 4,012→5,248), France 13,122→15,388 (Other 2,471→4,224), Germany 8,507→10,188, Italy 5,049→6,858, Portugal 4,345→4,448, Netherlands 6,732→7,339, Ireland 4,773→3,644. **Portugal's valid-permit stock fell** (20,398→19,492). "Other" covers residence without work (e.g. Spain's non-lucrative, France's *visiteur*) and is the closest EU proxy for retiree and remote-income movers. It rose every year from 2021 (9,306) to 2025 (16,976), so its rise began **before** 2024.

### P3. Canada IRCC PR admissions, US citizenship (EN_ODP-PR-Citz.xlsx; rounded)
2015 7,655 · 2016 8,485 · 2017 9,140 · 2018 10,900 · 2019 10,780 · 2020 6,380 · 2021 11,955 · 2022 10,415 · 2023 10,640 · 2024 9,330 · **2025 7,520** · 2026 Jan–Sep **5,665** (Q1 1,720, Q2 1,795, Q3 2,150; same months 2025: 5,835).
Distortion: Canada's 2025–2027 levels plan cut PR targets (leg B; Canada-side policy). So a fall says little about US demand, and Canada's PR count **cannot show** a US-side surge while targets fall.

### P4. OECD IMD inflows of US citizens (B11; 29 countries with complete 2015–2024 data)
2015 142,273 · 2016 141,225 · 2017 144,097 · 2018 145,084 · 2019 148,508 · 2020 90,120 · 2021 108,237 · 2022 133,859 · 2023 138,589 · **2024 137,829**. Selected: Mexico 7,656 (2023) → **6,233 (2024)**; Spain 9,114 (2019) → 15,632; UK 17,000 (2019) → 10,286; Japan 24,144 → 20,768; Korea 20,839 → 23,332; Australia 3,559 → 2,278; Portugal 1,115 → 4,823 (2023).

## Country table (US citizens; base rate, pre-2024 trend, 2024–26, distortions)
| Country | Series | 2019 (base) | Pre-2024 trend | 2024 | 2025 | 2026 | Distortions | Change distinguishable? |
|---|---|---|---|---|---|---|---|---|
| EU27 | First permits, non-student (P2) | 48,226 | +2,282/yr 2015–19, then flat 2022–24 | 49,480 | **59,029** | Eurostat ~autumn 2027 | COVID 2020–21; reason mix | **Yes vs plateau (+9,549); no vs 2015–19 trend** |
| Spain | First permits / INE flows | 9,603 / 9,114 | Rising every year since 2015 | 15,638 / 15,632 | 15,810 / ~16.4K (leg) | — | Golden visa ended 2025-04-03 (Ley 1/2025, leg A); RD 1155/2024 | No: continuous since 2015 |
| France | First permits | 9,030 | Rising from 2021 | 13,122 | **15,388** | — | Students 7,303 of it | Partly: "Other" +1,753 in 2025 |
| Portugal | First permits / valid stock | 1,115 / 4,134 | Steep rise 2019–2023 | 4,345 / 20,398 | 4,448 / **19,492** | AIMA 2025 report not yet out | Golden visa routes closed 2023-10-07; AIMA backlog task force 2024–25 | No: flat since 2023; stock fell |
| Germany / Netherlands / Italy | First permits | 13,557 / 7,418 / 7,840 | Flat or falling | 8,507 / 6,732 / 5,049 | 10,188 / 7,339 / 6,858 | — | Italy descent law: Decree-Law 36/2025, Law 74/2025 | Small rebound, below 2019 |
| Ireland | First permits | 5,753 | Volatile (students) | 4,773 | 3,644 | — | Passports by descent ≠ moves | No (fell) |
| UK | Citizenship grants / work visas (leg A, rounded) | ~2,100 / ~10K | Flat | ~3,700 / ~8K | YE Jun 2025 ~5,100 | YE Jun 2026 ~6,600 / ~8K | Grants are settled residents naturalising | Grants yes (residents' choice); arrivals no |
| Canada | PR admissions (P3) | 10,780 | Rising to 2018, then ~10–12K | 9,330 | **7,520** | 5,665 (Jan–Sep, −2.9%) | Levels-plan cuts; Bill C-3 descent law in force ~2025-12-15 (document, not move) | **No — falling** |
| Canada | Study / work permits, US citizens (leg B, rounded, not re-read) | ~6.5K / ~24K | Flat | ~5.9K / ~21K | ~5.4K / ~19K | Jan–Sep ~4.5K / ~14K | TR caps 2024–25 | No — falling |
| Mexico | OECD inflows (= new residence documents, per leg B) | 5,030 | Fell 2013–19, rose 2021–23 | **6,233** | UNREACHED (politicamigratoria.gob.mx 403) | — | ~797K "US-born" in 2020 census are mostly children of Mexican parents (leg B) | No (2024 fell 19%) |
| Costa Rica | DGME grants | — | — | — | UNREACHED (timeout) | — | — | Cannot tell |
| Australia | OECD / ABS (leg B) | 3,559 | Flat | 2,278 | FY2025 ~7.0K NOM arrivals by birth (leg) | — | — | No |
| New Zealand | Stats NZ arrivals (OECD + leg B) | 4,440 | Volatile 3–4.4K | 3,552 | YE Sep 2025 ~4.0K (provisional) | YE Sep 2026 ~4.3K (provisional) | 12/16-month rule revises | No (at 2019 level) |
| Japan / Korea | OECD inflows | 24,144 / 20,839 | Flat | 20,768 / 23,332 | — | — | Teachers, students, postings | No |

## IRS list: known weaknesses (MARCO's leg; what DEWEY adds)
- **It is not limited to covered expatriates, and it is not citizens only.** Every notice (e.g. FR 2026-22229) says: *"This listing contains the name of each individual losing United States citizenship (within the meaning of section 877(a) or 877A) with respect to whom the Secretary received information during the quarter… long-term residents, as defined in section 877(e)(2), are treated as if they were citizens of the United States who lost citizenship."* [PRIMARY]. So the list **over-counts citizens** by including green-card holders and **under-counts** renunciants whose information never reaches the IRS. The net bias has no known sign. MARCO's VX band text ("captures covered expatriates") and its WSJ file ("covers only covered expatriates… net worth >$2M") are contradicted by the notice.
- **Receipt quarter, not renunciation date:** batches swing from 183 (Q3-2019) to 2,907 (Q1-2020), so use annual or trailing-4-quarter sums [PRIMARY; MARCO already notes this].
- **The fee.** $450 was introduced in 2010, raised to $2,350 by interim rule in 2014 (79 FR 51247, effective 2014-09-06; finalised 2015) and cut back to $450 by final rule **FR 2026-04931, 91 FR 12296, published 2026-03-13, effective 2026-04-13** [PRIMARY]. The rule's own words: *"the demand for CLNs jumped from 956 in 2010 to 3,436 in 2014"* under the $450 fee (proposed rule FR 2023-21559) [PRIMARY]. So a lower fee has raised demand before, and any Q2-2026-onward rise is confounded with it.
- **"IRS undercounts ~2x (FBI 13,110 vs IRS 5,986, 2025)"** (MARCO VX row) is **not reproducible**. 5,986 matches no annual total on the list (2025 = 4,889), and the NICS "renounced" figure is a cumulative stock seen only in secondaries (leg C) [UNVERIFIED]. Do not carry it.
- **State's own CLN figure:** 4,661 requests a year (FY2021-based in the 2023 proposal; repeated unchanged as "estimated FY2024 demand" in the 2026 rule, so not a 2024 observation) [PRIMARY].

## Scale
| Anchor | Value | Source |
|---|---|---|
| US population | ~341M (Census Vintage 2025, 1 Jul 2025) | leg C, [PRIMARY context] |
| Americans abroad | 4.4M (FVAP OCPA 2022; 2.8M voting-age) to ~9M (State Department, undisclosed method) | leg C [secondary] |
| US-born living abroad | ~3.0–3.2M (UN DESA 2024) | leg C [secondary; file not opened] |
| Annual flows measured above | IRS list ~5,500; EU first permits ~92K (59K non-student); OECD-29 inflows ~138K (2024) | P1–P4 |
| 2025 change at its largest | EU +11,191 total / +9,549 non-student ≈ **0.003% of US population** | P2 |
Census does not measure native-born emigration in its population estimates; it is a modelled component (leg C) [PRIMARY context, V2025 figure not read]. That is why no official US-side count exists.

## Counter-Evidence (to any "rise" reading)
- **Canada**, the largest single destination with monthly data, **fell** to its lowest non-COVID year of 2015–2025 (7,520). Temporary permits to US citizens fell too (leg B).
- **OECD-29 inflows in 2024 (137,829) were 7% below 2019**; Mexico 2024 −19%; UK arrivals, Japan, Australia and New Zealand flat or below 2019.
- **The IRS list's 2025 "record" is false** on its own counts (2020, 2016 and 2017 were higher). The 2026 rise coincides with an 80% fee cut.
- **Spain's and Portugal's rises began 2015–2019**, before the 2024 election. Portugal's permit stock fell in 2025.
- **Rises that are documents, not moves:** UK naturalisations of existing residents, Irish passports by descent (~40K 2025 per DFA press, leg A), Italian and Canadian descent claims. These measure hedging by people who mostly stay.
- **Intent is not movement.** Gallup's ~20% "would like to move" (NEWS) has been high since 2023–24, with no proportional realised flow. Search-interest percentages in MARCO's April file ("+1,514%") are secondaries; Google Trends cannot be pulled here.
- **Overstatement in circulation:** the WSJ 2026-02-27 "at least 180,000 Americans" (paywalled; countries and method not disclosed; does not appear to separate first permits from renewals or citizens from US-born) is comparable in size to ordinary annual EU-plus-Canada inflows (~100K) **without any rise at all**. A level without its base rate is not evidence of change.

**What argues FOR a real 2025 change:** EU non-student first permits +9,549 (+19.3%) after four flat years, spread across Spain (family), France ("other"), Germany and Italy. And the IRS list's Q1–Q2 2026 (3,243) ran +38.5% on H1 2025 (MARCO's figure, reproduced), partly before the fee cut took effect. Those are the two facts to watch.

## What would settle it, and when
| Observation | Settles | Next print |
|---|---|---|
| IRS Q4-2026 notice | 2026 calendar total; >6,705 = highest on the list (fee-cut caveat stays) | ~late Jan 2027 (Q4 notices: 2025-02-03, 2026-01-23) |
| Canada IRCC monthly PR | Whether the fall continues | Monthly; next update ~mid-Dec 2026 |
| Eurostat first permits 2026 | Whether 2025's +9.5K persists or was one year | ~autumn 2027 |
| Spain INE half-year 2026 flows; AIMA 2025 report | Two largest European corridors | INE ~Dec 2026 (leg A, unverified); AIMA "expected late 2026" (leg A) |
| OECD IMD 2025 inflows | Cross-country 2025 total | ~2027 |

## Source Quality Assessment
The four load-bearing series (P1–P4) were pulled by DEWEY at the primary and are free and repeatable. Leg-reported national figures marked "~" are rounded readings or provisional and were **not re-read by DEWEY**. One leg cited a wrong Federal Register document number for the fee rule (2026-04889 is an unrelated notice). DEWEY found and verified the correct rule (2026-04931), so other leg citations should be treated as unverified until checked. The question's object, US citizens leaving the US, has no direct measure anywhere: every series here is a destination's count or a legal act.

## References (accessed 2026-11-30)
- Federal Register API, IRS "Quarterly Publication of Individuals, Who Have Chosen To Expatriate": https://www.federalregister.gov/api/v1/documents.json (notices 2008–2026, incl. 2026-22229 of 2026-10-30, corrections 2024-20543, 2026-01095, 2026-23747)
- FR 2026-04931 (final rule, CLN fee $2,350→$450, effective 2026-04-13), 91 FR 12296; FR 2026-07601 (correcting amendment); FR 2023-21559 (proposed rule, 88 FR 67687): https://www.federalregister.gov/d/2026-04931 · /d/2023-21559
- Eurostat `migr_resfirst`, `migr_resvalid`, `migr_imm1ctz`: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/migr_resfirst?citizen=US
- IRCC open data, "Permanent Residents – Monthly IRCC Updates" (modified 2026-11-17): https://open.canada.ca/data/en/dataset/f7e5498e-0ad8-4417-85c9-9b8aff9b9eda ; file https://www.ircc.canada.ca/opendata-donneesouvertes/data/EN_ODP-PR-Citz.xlsx
- OECD International Migration Database, `OECD.ELS.IMD,DSD_MIG@DF_MIG,1.0`: https://sdmx.oecd.org/public/rest/data/OECD.ELS.IMD,DSD_MIG@DF_MIG,1.0/all
- Leg sources (secondary to this report): INE Tempus3; UK Home Office immigration statistics (Cit_D01, Vis_D02); CBS StatLine 03742; Gazzetta Ufficiale (DL 36/2025, L 74/2025); FVAP OCPA; Gallup; WSJ 2026-02-27 (paywalled).

## Process Report
**Searches run:** 4 DEWEY primary API pulls (~125 FR notices parsed, 3 Eurostat datasets, 1 IRCC workbook, 1 OECD extract of ~145 MB filtered locally) + 3 Federal Register rule look-ups; 3 data-return legs (Europe; Americas and Asia-Pacific; US-side and intent).
**Data gaps:** US-side emigration count (none exists); State passport and CLN annual series (travel.state.gov not tried, per instruction); Mexico 2025 cards; Costa Rica; AIMA 2025; SSA Table 5.J; a cross-country 2025 total.
**Source frustrations (stopped at first refusal, never evaded):** politicamigratoria.gob.mx 403; aima.gov.pt 403; ssa.gov 403; dgme.go.cr timeout; istat.it timeout; Stats NZ data API needs a key (not obtained).
**Confidence in findings:** High on P1–P4 and on "not a population movement"; Medium on the European 2025 step (one year, mixed reasons); Low on leg-rounded national figures.
**If I had more time/tools:** read INE's 2025 definitive flows and the UK tables at the primary; Stats NZ by key (Will's decision, not needed).
**Suggestions:** Eurostat `migr_resfirst` and IRCC PR-by-citizenship are free, one-call series. If MARCO keeps EMG-01, a small `emigration_pull.py` could refresh both plus the FR count each quarter (build is Will-greenlit only; 1st hit).
