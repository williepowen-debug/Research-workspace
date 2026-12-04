# Q24 — has funding stress led KRE lower? (run 2026-12-03 19:14 ET)

**Rule:** `collection/QUESTIONS.md` § Q24, committed c84b642c00 before any pull. Measure is LIQUID's (SOFR99 minus IORB, IOER before 7/2021; FRED, `source/MANIFEST.tsv`). Output `RESULT.txt`.

| Tier (2 days in a row, month-turn days excluded) | Episodes 2018–2026 | KRE a further 3% lower within 19 sessions | Median 19-session return | Label |
|---|---:|---:|---:|---|
| STRESS, +30 bp (LIQUID's alarm) | 6 | 4 of 6 | | **TOO FEW TO SAY** (p 0.47) |
| MILD, +15 bp | 17 | 10 of 17 (59%) | +1.37% | descriptive |
| All days | 2,163 | 56.3% | +0.62% | base |

**The six STRESS episodes:** 12/2018 (KRE −6.4% over 19 sessions), 7/2019 (+3.2%), 9/2019 repo spike (−3.3%), 10/2019 (+7.2%), 3/2020 Covid (−0.7%), 12/2024 (+5.1%). Three of six lower after 19 sessions (−6.4%, −3.3%, −0.7%; corrected 19:58 ET, CATO KR-A2 noted the contradiction).
**Late 2025, as Will's paste asked:** the 10/31 spike fell on month-end days, which LIQUID's measure excludes, so no STRESS episode fired; MILD fired 10/16 (the Zions and Western Alliance fraud day; KRE +5.8% over the next 19) and 11/13 (KRE fell to its 11/17 low, then +10.9% over 19). The paste's KRE closes (10/10, 10/16, 11/17, 12/4/2025; 11/4 and 11/20/2026) match KREW's file.
**Now (CORRECTED 19:29 ET; the first version called 12/02 a month-turn day, which it is not):** the spread ran +9 to +13 bp 11/20 to 11/25, then +18 and +20 over month-end (11/27, 11/30), +19 on 12/01 and **+17 on 12/02, an ordinary day, the 96th percentile since 2022**. Fed repo facility use (FRED RPONTTLD) was $41.7B on 11/30 and $34.0B on 12/01, the 3rd and 4th largest days since 2021 (only 10/31/2025 $50.4B and 12/31/2025 $74.6B larger), then $2.6B on 12/02 and $1.0B on 12/03. If 12/03's spread (FRED, 12/04 morning) is +15 or more, the MILD tier fires: after the 17 past MILD episodes KRE fell a further 3% in 10 (59% against 56%), no different from any day. This time the squeeze came days BEFORE KRE's 12/02 and 12/03 falls: one case.
**Read:** in this short history, funding stress by LIQUID's measure has not reliably come before KRE falls; the rallies after the 2019 and 2025 episodes are as common as the falls. Eight years is too short to test it. Funding conditions are LIQUID's to judge; this only says what KRE did after the measure fired.

## v2, 19:58 ET (CATO audit KR-A1 and KR-A2; v1 kept as `RESULT_v1_superseded.txt`)
- **Calendar:** month-turn days now come from the business calendar (`collection/scripts/fundcal.py`), not from the dates in the file; 12/02/2026 is an ordinary day, with a regression check. 310 days excluded (v1 314).
- **Timing:** SOFR99 for day d is published the next business day, so each episode now starts at the first KRE close on or after publication. The convention was set after CATO had shown its aggregate effect: disclosed.
- **Result:** STRESS 4 of 6 a further 3% lower (unchanged), TOO FEW TO SAY; 19-session ends −4.9, −2.3, −2.4, +6.4, +3.3, +5.3 (3 of 6 lower). MILD 10 of 17 (unchanged), median 19-session **+0.25%** (v1 +1.37%; the v1 figure is retired, THESIS.md RC-07). The Oct–Dec 2025 and latest lines above are unaffected except 12/02, now unmarked.
