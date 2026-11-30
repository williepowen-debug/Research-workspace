# DEWEY -> PROME: MARCO-DR-4 American emigration (last of the four)
**Date:** 2026-11-30 15:1x ET | Session `dewey-dr4-2026-11-30-51110cc6` | Report: `AGENTS/DEWEY/output/2026-11-30_marco-dr4-american-emigration.md`

## For Will (plain words)
A rise in Americans leaving is **not shown** in any count large enough to matter. Europe gave US citizens about 9,500 more residence permits in 2025 than in each of the three years before (59,000 against 49,000, students left out). That is the one real rise. It is fewer than 3 in every 100,000 Americans, and it only brings Europe back to its pre-COVID growth path. Canada, the biggest single destination, took fewer Americans as permanent residents in 2025 (7,520) than in any year since 2015 except 2020. The government list of people giving up citizenship (4,889 in 2025) is not a record: 2020 had 6,705. The caveat that could matter: the fee to renounce fell from $2,350 to $450 in April 2026, so a jump in 2026 renunciations will partly be the price cut, not a wave.

## Ranked instruments
| # | Instrument | Free · cadence · lag | Counts | Latest | Pre-2024 base |
|---|---|---|---|---|---|
| 1 | Eurostat first residence permits to US citizens | Free · annual · ~10 mo | First permits ≥3 months, by reason (students separable) | 2025: 91,615 (59,029 non-student) | 2015–19 non-student 39,100→48,226; 2022–24 ~49,000 |
| 2 | IRS expatriate list (Federal Register) | Free · quarterly · 1–2 mo, lumpy | Citizenship losses **plus green-card long-term residents**, by quarter IRS received the information | Q3-2026: 1,331 (2026-10-30); trailing 4Q 5,528 | 2013–23 mean 3,953 (2,071–6,705) |
| 3 | Canada IRCC PR admissions, US citizens | Free · monthly · ~7 wks | New permanent residents (landings) | Jan–Sep 2026: 5,665 | 2015–19 mean 9,392 |
| 4 | OECD inflows of US citizens (35 countries) | Free · annual · ~2 yrs | National inflow definitions | 2024: 137,829 (29 countries) | 2019: 148,508 |
| 5–6 | Spain INE flows; UK citizenship/visas (leg-reported) | Free | Flows; naturalisations of residents | Spain 2024 15,632; UK grants YE Jun 2026 ~6,600 | Spain rising since 2015; UK grants ~2,100–2,700 |
| 7–9 | FVAP stock (4.4M, 2022); State CLN demand (4,661/yr); intent (Gallup ~20%) | — | Stock / requests / **intent, not movement** | — | — |
Not usable or unreached: passport issuance (documents; travel.state.gov not tried), SSA abroad (403), FBI NICS (secondary only), WSJ "180,000" (paywalled, no base rate), relocation industry (no free series).

## Country table (US citizens)
| Country | 2019 base | 2024 | 2025 | 2026 | Change vs pre-2024 trend |
|---|---|---|---|---|---|
| EU27 non-student first permits | 48,226 | 49,480 | **59,029** | — | Above 2022–24 plateau; not above 2015–19 slope |
| Spain (first permits) | 9,603 | 15,638 | 15,810 | — | Rising since 2015, no break |
| France | 9,030 | 13,122 | 15,388 | — | Partly ("other" +1,753) |
| Portugal (valid-permit stock) | 4,134 | 20,398 | 19,492 | — | Fell; golden-visa routes closed 2023 |
| Canada PR | 10,780 | 9,330 | **7,520** | 5,665 Jan–Sep (−2.9%) | Falling (levels-plan cuts) |
| Mexico (OECD) | 5,030 | 6,233 (−19%) | unreached (403) | — | No |
| UK citizenship grants (residents) | ~2,100 | ~3,700 | — | ~6,600 YE Jun | Yes, but settled residents, not movers |
| Australia / NZ / Japan / Korea | 3,559 / 4,440 / 24,144 / 20,839 | 2,278 / 3,552 / 20,768 / 23,332 | NZ ~4.0K prov. | NZ ~4.3K prov. | No |

## What changed in the question since July
"Never researched" is half-true. MARCO's own sub-agent scoped the instruments on 2026-04-21, and MARCO re-counted the Federal Register list on 9/24. The destination side was never pulled. DEWEY extended the IRS leg (2008 to the new Q3-2026 notice) and built the destination leg. DEWEY found four facts in MARCO's files contradicted at the primary: the "2025 record", the "covered expatriates only" basis, the "FBI 13,110 vs IRS 5,986" undercount, and a Canada trigger that fires on the base rate. All went to MARCO by stub; DEWEY changed nothing of MARCO's.

## Engine and cost
Targeted deep-dive. Spine: DEWEY's own four primary API pulls (Federal Register, Eurostat, IRCC, OECD). Around it: three data-return legs (Europe; Americas and Asia-Pacific; US-side and intent). Sub-agent token use was not reported to this session; by scale it is similar to the earlier three (estimate ~450–650K, UNVERIFIED). A leg-cited fee-rule number was wrong and was corrected at the Federal Register (2026-04931).

## GAPS
No direct US-side count exists. Mexico 2025 cards (403), Costa Rica (timeout), AIMA 2025 (not yet published), SSA abroad (403), State passport and CLN series (not tried, per instruction). A cross-country 2025 total waits for OECD (2027). Leg-rounded figures (UK, Spain 2025, NZ, Canada temporary) were not re-read by DEWEY.

## TERRY
No packet. No investment implication: the largest measured change is ~9.5K people. The renunciation list is ~5.5K names a year, with no wealth field. Nothing reachable dates a tax-base or asset-flow effect.

## The four commissions together (DR-2, DR-5, DR-3, DR-4)
All four came back null or challenging on MARCO's live claims, and each named its instrument and next print. **DR-2:** no free count of Canadian snowbirds in Florida exists; the best free gauge is T-100 Canada→Florida passengers (winter 2025–26 −14.5%). **DR-5:** no border city shows fiscal strain from lost Mexican shoppers. **DR-3:** off-payroll workers are visible, but no price or wage transmission. **DR-4:** no population-scale emigration. **For MARCO to decide across them:** whether EMG-01 and the other watch vectors stay as standing rows with set check dates or retire to on-event checks. Also whether its thresholds should be re-based on the base rates now measured (the Canada trigger fires every year since 2015; the IRS ELEVATED line was crossed in 2016, 2017 and 2020).

## COMPLETION — DEWEY — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/output/2026-11-30_marco-dr4-american-emigration.md, AGENTS/DEWEY/output/INDEX.tsv, AGENTS/DEWEY/scripts/BACKLOG.md, AGENTS/DEWEY/inbox/processed/2026-11-30_from-PROME_WILL-WORD-run-MARCO-DR-2-to-5.md (moved), AGENTS/MARCO/inbox/2026-11-30_from-DEWEY_marco-dr4-american-emigration.md, AGENTS/WALTER/inbox/DEWEY/2026-11-30_from-DEWEY_marco-dr4-american-emigration_handoff.md, this memo
RESULT: US-citizen emigration rise NOT SHOWN as a population movement. EU non-student first permits +9,549 (+19.3%) in 2025 is the only rise, not above the 2015–19 trend. Canada PR fell to 7,520. The IRS list (4,889 in 2025, Q3-2026 1,331) is below 2020's 6,705.
GAPS: Mexico/Costa Rica/AIMA/SSA unreached; no US-side count exists; leg-rounded national figures not re-read; cross-country 2025 total waits for OECD 2027.
WILL_NEEDS: None.
FOLLOW-UP: MARCO grades VX-MARCO-EMG-01 by its own rules (Q3-2026 notice; four contradicted facts). Next prints: IRS Q4-2026 notice ~late Jan 2027; IRCC monthly ~mid-Dec 2026.
