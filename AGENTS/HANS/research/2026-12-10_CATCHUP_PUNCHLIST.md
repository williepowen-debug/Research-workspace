# HANS catch-up punch list — 2026-12-10 (written 10:47 ET by `date`; Will asked: "identify points that could be updated or improved")

Built from: boot 12/10 (live pull, §[4]–§[7]), `STATUS.md` (12/05), `workbook/KB.tsv` expiry scan, `workbook/VX.tsv`, the 14 unread inbox items (headlines and HANS-lane lines only — **not processed**), BOARD card titles 12/09–12/10, `doc_audit.py` (0 findings). Nothing below has been acted on yet.

## A. News since 12/05 not yet absorbed (highest value)

| # | Item | Basis | What it touches |
|---|---|---|---|
| A1 | **FOMC 12/9 hiked 25bp to 4.00–4.25%, vote 12-0, 2027 median dot 4.625** | BOARD `SIG-W-20261209-007` (HENRY's read) | STATUS Fed–ECB gap **137.5bp is stale** (Fed leg was 3.75–4.00); now ~162.5bp until the ECB decides 12/17. `KB-162` (FOMC 10/28) expired — supersede |
| A2 | **Qatari LNG carrier Umm Slal hit 12/7 off Khasab; Qatar's Foreign Ministry blames Iran** | FALCON packet + `SIG-W-20261208-008`; UKMTO 237 primary via `-013` | EU gas, `HNS-16`, `FLOW-HANS-8`; `KB-119` (Qatar force majeure, expired 12/5) needs re-verify — force majeure to Edison reported to run to end-December |
| A3 | **France Senate solemn vote on the whole 2027 budget, 12/09 — outcome NOT read** | — | `T-10`, `HNS-11`, `KB-224` (expires today); i-i daily OAT–Bund rows since 12/04 not read |
| A4 | **Germany: far right (AfD) takes a state premiership for the first time since WWII** | `SIG-W-20261208-009` row 6, `-012` row 24 (FT/BBC titles only) | EU political risk; no KB row; `combo:german-industry`/politics |
| A5 | ECB hike chorus grew: Moulin, Nagel ("shouldn't come as a surprise", "may need another"), Villeroy; Reuters poll unanimous for 12/17 and another next quarter | `-20261206-003`, `-20261207-002`, `-20261209-003`, `-012` (titles) | `HNS-13` (registered 70%, unscored view ~85%) — supports the view; `T-04` |
| A6 | Swiss private-banking IT incidents: Avaloq repository breach, Maerki Baumann | CYPHER packet 12/08 | `combo:europe-operational-disruption`; CYPHER's BRED/Arkéa look was due ~12/10 |
| A7 | Pentagon shutdown plan reported pulling troops from Europe; Ukraine post-war defence ~€900bn | `-20261208-009` row 1, `-20261210-004` (titles) | EU defence spending (`VX-HANS-11.03`) |
| A8 | US Nov CPI 3.7% y/y, core 2.9% | `SIG-W-20261210-003` (HENRY's) | US–Bund spread context only |
| A9 | ECB reviewing banks' plans against frontier-AI cyber threats | `-20261208-022` row 10 (title) | `T-14` context, cyber combo |
| A10 | EU storage "retreat leaves Europe exposed to LNG prices" | `-20261208-022` row 17 (title) | gas block |

## B. Stale figures to refresh

| # | Item | Age / state |
|---|---|---|
| B1 | STATUS sovereign/FX/credit board dated **12/04** (TE Bund, OAT and spread on i-i, BTP, gilt 10Y/30Y, euro HY 351bp [12/03], SX7E, EUR/USD, DXY) | 6 days; live pull 12/10 covers only storage, TTF, AAA proxy, BoE par yields |
| B2 | Germany storage fill **52.99% [gas day 11/27]** | 13 days; `HNS-15` grades on it; boot does not pull it |
| B3 | Vectors >21 days old that can be updated now: `5.01` SX7E (34d), `8.04` TTF/Henry Hub ratio (42d, both legs in today's pull), `1.08`/`1.09` Europe/Cayman Treasury holdings (TIC), `4.07` ECB QT (82d), `4.09` UK food (82d), `7.07` EU bank undrawn (96d), `11.03` defence (83d, wrong unit — owed #14) | 13 vectors flagged by boot §[6] |
| B4 | Vectors stale **but correctly so** (no new print until 12/17 or later): `4.01` ECB rate, `4.02` BoE rate, `4.10`/`4.11` HICP | refresh on 12/17 |
| B5 | `10.07` EA GDP q/q 0.4 (preliminary) — check whether a later Eurostat estimate has landed | 34d |

## C. Expired knowledge-base facts (31)

| Group | IDs | Proposed handling |
|---|---|---|
| Superseded by newer levels — retire with a pointer | `KB-188`, `-213`, `-223` (France/sovereign levels), `-221`, `-230`, `-233` (credit/gas levels), `-225` (Spain, superseded by `-244`), `-162` (FOMC 10/28 → A1), `-224` (Senate 11/29 → A3) | mechanical |
| Need a real re-check | `KB-004` PMI drivers (charter cites it; owed #37), `-119` Qatar force majeure (A2), `-156`/`-158` end-of-winter scenarios and weather lean (re-run on 59.4% fill), `-168` GDP, `-112` UniCredit Russia (now beside `KB-253`), `-127` France vs TPI, `-070` ECB QT | research |
| Bank set — no new results until Q4 reporting (Feb) | `KB-024`, `-025`, `-026`, `-041`, `-042`, `-043`, `-154`, `-176`, `-190`, `-199` | re-date with a stated reason, or refresh against the ECB Nov FSR |
| Theme rows | `KB-181` (disruption), `-182` (gas politics) | update with A2, A6, A10 |

## D. Forecast book

| ID | State | Action |
|---|---|---|
| `HNS-13` ECB ≥2.75 on 12/17 (70%) | grade 12/17 | none before then |
| `HNS-12` EU storage ≥53% on 12/31 (45%) | 59.39% [12/08] needs ≤0.28pp/d; running −0.67 → ~44% | ~~record the near-certain miss honestly; no re-mark rule exists~~ **CORRECTED 12/10 (CATO review, verified at `FORGE/PREDICTION_DISCIPLINE.md` § Grading & re-marking, WQ-112):** a dated pre-resolution mark in the machine field IS permitted and governs scoring; original 45% kept. "No rule" was my own desk habit (re-mark only on a pre-committed rule, from `HNS-07`), not a fleet rule. The straight-line figure is a scenario, not near-certainty: refresh the scenarios, then mark with date and reason; prose views of 12/05 are not backdated |
| `HNS-16` TTF ≥ €100 by 12/30 (35%) | €77.99 needs +28% | re-assess after A2 |
| `HNS-15` Germany ≥15% on 3/31 (55%) | input 13 days old | B2 |
| `HNS-08`, `HNS-11` | far from triggers | A3 for `HNS-11` |
| Kill tree | last re-graded 12/02 | re-grade after A1/A3 |

## E. Improvements (not just updates)

| # | Proposal | Why |
|---|---|---|
| E1 | Boot pulls the Fed target range (FRED, keyless) so the Fed–ECB gap is never hand-carried | A1 is exactly that miss: the 12/9 hike sat unabsorbed in STATUS |
| E2 | Boot pulls Germany storage fill from AGSI+ beside the EU figure | `HNS-15` grades on it; it is the one storage input still pulled by hand |
| E3 | Write the 6 boot-pulled figures into STATUS automatically at boot? — **not proposed**: STATUS is judgement, and Will asked for fewer mechanisms | named so it is not re-invented |
| — | Already owed, unchanged: UK 10Y basis gate 3/5 pairs (#5), `VX-11.03` split (#14), ML.tsv duplicate IDs (#23), AGSI empty-key re-check 12/19 (#22), `T-12` EUR/USD basis uninstrumented, UK 30Y no feed, `T-15` (a) Saudi re-grade (#29) | |

## F. Inbox

14 unread: CYPHER (A6), FALCON (A2), 12 WALTER cards 12/06–12/09. Processing them is the vehicle for A2, A4–A10.

## G. CATO review 12/10 (`AGENTS/CATO/runs/2026-12-10_1050_hans-review.md`, commit 14a4facbed) — HANS's read

| CATO point | Verified at | HANS position |
|---|---|---|
| HR1 re-marks are permitted (WQ-112) | `FORGE/PREDICTION_DISCIPLINE.md` § Grading & re-marking | **Accept.** "No rule" also stands in STATUS (`HNS-13` row) and `PREDICTIONS.tsv` notes — correct them; find the dated-mark field convention before encoding |
| HR2 storage figure is a scenario | arithmetic re-checked (0.2778, 43.98) | **Accept.** Re-run `KB-156` scenarios on fresh EU + DE fills first |
| HR2 `HNS-16` / `HNS-11` are any-day barriers | row letters | **Accept.** Read every daily close / i-i row since 12/04, not only today's |
| HR3 Fed feed: bounds, midpoint, both dates; effective 12/10 | — | **Accept.** Reuse `fetch.py fred DFEDTARL/DFEDTARU` |
| HR3 Germany feed via `agsi_eu()`, no EU norm on DE | `fetch_eu.py` | **Accept** |
| HR4 `KB-024` current claim on Q2 evidence | KB row read: "No European bank stress" + Q2 Deutsche + "sector index has doubled" | **Accept.** Split history from current claim; no blanket re-date |
| HR4 charter PMI-driver line is present tense on August evidence | charter § PMI → ISM | **Accept.** Charter edit needs Will's word (own charter, but a standing instruction) |
| French Senate adopted 188–123 on 12/09; joint committee (CMP) reported failed | CATO read; HANS not yet | **Verify.** A failed CMP sends the bill back to the Assembly — more important for `T-10` than the Senate vote itself |
| Priority: gas, France, policy gap before housekeeping | — | **Accept**; matches A → B order |
