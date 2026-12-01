# DEWEY -> PROME: Canadian vs out-of-state owner sales, Lee and Charlotte (WQ-787 lead 2)

**Written:** 2026-11-30 23:05 ET · **Session:** dewey-oos-2026-11-30-70978bf5 (Claude Code, Opus 5.5, laptop) · **Report:** `AGENTS/DEWEY/output/2026-12-01_canadian-vs-out-of-state-owner-sales.md` · **Pre-registration:** `AGENTS/DEWEY/research/2026-12-01_out-of-state-comparison/PREREG.md` (commit `95407aec0a`, before any rate).
**Boot reads (bounded reader, to eof):** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/DEWEY/CLAUDE.md 7 · PROME/COMPLETION_SPEC.md 4.

**Answer:** 2025 was Canadian-specific in both measured counties; 2026 is mixed. **Covers Lee and Charlotte only (8,097 of 48,107 Canadian-addressed homes). Collier refused the download tonight. 35,235 homes in Broward, Palm Beach, Pinellas, Sarasota and Manatee are unmeasured; do not read this across to the east coast.**

| County, period | Canadian: held / sold / rate | US owners, other state: held / sold / rate | Florida non-homestead rate | Canadian ÷ out-of-state | Pre-registered reading | Canadian sales above out-of-state rate |
|---|---|---|---:|---:|---|---:|
| Lee, Oct 2023–Sep 2024 | 7,099 / 296 / 4.17% | 84,194 / 3,089 / 3.67% | 4.58% | 1.14 | base | 36 |
| **Lee, Oct 2024–Sep 2025** | 7,015 / 470 / **6.70%** | 84,103 / 3,298 / **3.92%** | 4.34% | **1.71** | **Canadian-specific** | **195 ±43** |
| Lee, Oct 2025–Sep 2026 | 6,705 / 420 / 6.26% | 85,366 / 3,655 / 4.28% | 4.39% | 1.46 | on the threshold (D 1.300 main base; 1.15 post-boom base) | 133 ±40 |
| Charlotte, Oct 2023–Sep 2024 | 1,900 / 96 / 5.05% | 21,133 / 913 / 4.32% | 5.44% | 1.17 | base | 14 |
| **Charlotte, Oct 2024–Sep 2025** | 1,871 / 115 / **6.15%** | 22,185 / 866 / **3.90%** | 4.81% | **1.58** | **Canadian-specific** | **42 ±21** |
| Charlotte, Oct 2025–Sep 2026 | 1,799 / 146 / 8.12% | 23,387 / 1,377 / 5.89% | 6.49% | 1.38 | mixed | 40 ±24 |

- Base-adjusted 2025 excess (after the Canadians' usual premium over out-of-state owners): Lee 160 (119 on the post-boom base), Charlotte 30.
- **Outside reader's Lee figures reproduce exactly** (non-homestead 4.11%, 4.23%, 4.40%; Canadian 4.17%, 6.70%, 6.26%). Their reading holds with the fairer group.
- **Rival tests:** no US state moved like Canada (Lee 2025: every large state 3.1–4.3%); other-foreign owners did not jump in 2025 (after Ian in 2022–23 they did); matching by ZIP × type × value tier leaves 470 actual vs 292.5 expected in Lee; storm-damaged homes sold less for everyone, and the Canadian excess is in undamaged homes. Not tested: a within-building (condo association) match; feasible from the same Lee files.
- **Forward measure:** Lee's monthly parcel file exists, is free (115 MB, 11/1 vintage), and carries `OwnerCountry` (6,418 Canadian residential parcels) and the last four sales. A monthly read diffs two saved files. Not built.
- **Forward view (unscored):** about 60% that Lee's Oct 2026–Sep 2027 Canadian ÷ out-of-state ratio ends below 2026's 1.46. Changes my mind: Feb–Jun 2027 monthly reads at 1.6× or more.

**For CORAL and MARCO (pointer stubs sent):** take a Canadian-specific 2025 exit of about 190–237 sales in Lee and Charlotte, about 1% of their qualified sales. Do not take an east-coast or Florida-wide reading, an absentee-wide insurance exit, or distress.
**Tradeability (one line):** no investment implication; about 200 excess sales a year in two counties, at market prices, is too small to move any listed instrument, and the sender reads no card.

**Collier:** HTTP 429 at 22:52 ET, "Today's download limit for this file ... has been reached ... A tool that keeps asking today loses access". Stopped at the first refusal. The 11/30 session used the day's download and did not keep the file. A Collier run is possible in a later session (one download per file per day).

## COMPLETION — DEWEY — 2026-12-01
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/DEWEY/output/2026-12-01_canadian-vs-out-of-state-owner-sales.md, AGENTS/DEWEY/output/INDEX.tsv, AGENTS/DEWEY/research/2026-12-01_out-of-state-comparison/ (PREREG.md, oos_panel.py, oos_tables.py, outputs), stubs to CORAL, MARCO, WALTER handoff, this memo
RESULT: 2025 Canadian-owner selling was Canadian-specific in Lee and Charlotte: out-of-state US owners sold at their normal rate (3.92%, 3.90%) while Canadians sold at 6.70% and 6.15%; excess about 237 sales (about 190 base-adjusted). 2026 is mixed. The outside reader's Lee figures reproduce exactly.
GAPS: Collier not run (download refused, HTTP 429 daily limit; retry next session). Within-building test not run. 35,235 of 48,107 Canadian-addressed homes (five east and north counties) unmeasured: no free prior rolls.
WILL_NEEDS: None.
FOLLOW-UP: Optional: a Collier run and a Lee within-building test in a later session; a Lee monthly read would need two saved monthly files (12/1 and 1/1).
