# BRENT — EIA Weekly Petroleum Status Report, week ending 11/27 (released Wed 12/02 10:30 ET): the BRT-31 window closes NO-VERDICT

Session brent-2026-12-02-f3a3f5cb, PROME wake on DOCKET D:L1348 (prome-99, desktop), Claude Code, Opus 5.5. Times from `date`. Own release-day capture from `ir.eia.gov/wpsr/` with the honest client name `research-bot/1.0` (WQ-735): release seen 10:30:12 EST, files saved 10:30:14 EST (`wpsr/capture.txt`; sha256 of every file in `wpsr/evaluation.json`). Before 10:30 the server answered 403 (the embargo page, not a client refusal); `wpsr.csv` answered 403 after release too, as on 11/25 (not published this week). Arithmetic: `wpsr/evaluate.py` (the 11/25 script, re-dated). Author-tested only.

## What changed and what did not

**Nothing changed state.** No alert line crossed or un-crossed; BRT-31's window closed on its letter at NO-VERDICT (decided since 11/25, now written); BRT-34 is further from YES. The one record: **the SPR is 3,000 barrels above the first week of EIA's weekly series** (August 1982); one more draw of the recent size takes it below every weekly reading on record.

## The numbers (week ending 11/27, first published 12/02) [CONF EIA, own capture]

| Line / series | This week | Change | Prior week | Read |
|---|---|---|---|---|
| **Line 1 Cushing (floor 20.0M)** | **25.023M bbl** | **−0.590M** | 25.613M | NOT breached, 5.023M above the floor. Year ago 21.296M. Second straight draw. |
| **Line 2 weekly crude draw > 5.0M** | commercial **422.194M** | **+3.288M BUILD** | 418.906M | NOT breached (a build). 2% below the five-year average (EIA). |
| **Line 3 refinery utilization > 95%** | **97.8%** | +0.2 pt | 97.5% | STAYS CROSSED, fourth straight print above 95% (record and flag; no trade authority). Crude runs 17.405 mb/d. |
| **Line 5 SPR** | **270.458M bbl** | **−3.007M** | 273.465M | Record only. Fourth straight draw of about 3M. **Lowest weekly level since the series began: the only lower-or-equal week is the first, 1982-08-20, 270.455M** (psw01 `WCSSTUS1`, own capture). |
| **Line 6 / BRT-31 gasoline 4-week YoY** | **+0.9188626907%** exact (8,731.5 vs 8,652.0 kb/d) | — | −0.2190% | Week eight NON-QUALIFYING. Current 8,655, 8,714, 8,790, 8,767; base 2025-11-28 8,326, 11-21 8,726, 11-14 8,528, 11-07 9,028. No revisions to prior inputs against the 11/25 capture. The low 2025 Thanksgiving week (8,326) entered the base. |
| BRT-31 price leg | retail regular **$3.505** (11/30) vs **$2.985** (2025-12-01) = **+17.42%** | — | +18.98% | Below +20%: counter **2 of 3** (EIA retail workbook, letter fallback). Not terminal. |
| **BRT-34 distillate (strictly below 95,000)** | **106,809** kb | **+1,193** | 105,616 | Not below; **11,809 above the line**. Three prints left (12/04, 12/11, 12/18 data weeks); YES now needs about 3,936 thousand barrels a week of draws. |
| Gasoline stocks | 218.820M | +1.138M | 217.682M | 2% above the five-year average (EIA). |
| Distillate product supplied | 4.151 mb/d | +0.234 | 3.917 | 4-week +3.9% YoY (EIA). Production 5.527 mb/d (+0.308). |
| **Crude exports** | **3.722 mb/d** | **+0.453** | 3.269 | 4-week average 3.734 mb/d. EXPORT-SIGN rule: no causal attribution. |
| Crude production | 14.088 mb/d | +0.023 | 14.065 | |
| Crude imports | about 5.7 mb/d | −0.546 | | 4-week 6.1 mb/d, +2.7% YoY (EIA text). |

## BRT-31 window end (letter applied)

Evaluation order, data-week order, first terminal event wins: (1) price precondition: week eight is the second window week under +20% (11/20 +18.98%, 11/27 +17.42%), so NOT-FIRED-PRECONDITION is not reached; the window has no ninth week. (2) MET needs this week and the previous both at or under −1.5%: 11/20 −0.2190% and 11/27 +0.9189%, so no. **At window end with no terminal event:** NOT MET needs every print above −1.0%; weeks 11/6 (−1.0346%) and 11/13 (−1.7848%) were not, so **NO-VERDICT**. Contamination check: the 10/20 bounded review found no federal gasoline-excise cut and no new in-window state cuts reaching 10% of US gasoline (North Carolina from 10/10 is 3.75%; Georgia 9/29, Ohio 10/4 and Indiana 8/7 began before the window); a 12/02 search found extensions of those same suspensions and a Massachusetts proposal not confirmed enacted, nothing new. Even counting Ohio (data week ending 10/9 began 10/3) the total stays under 10%. So the label is **NO-VERDICT, not NO-VERDICT-CONTAMINATED.** Both are excluded from calibration. Label meaning: the window gave no clean answer on whether volume weakened under the price shock: one qualifying week (11/13), produced by last year's high base, and volume of 8.65–8.8 mb/d through November while retail fell from $4.15 to $3.51.

## What it means (assessment)

- **US crude balance is loose at the margin, the product side is tight.** Crude built for a second week (+3.3M after +1.1M) with refiners at 97.8%; distillate demand jumped (4.15 mb/d) while distillate stocks still rose because output jumped too. No line moved.
- **The SPR is the buffer that is running out.** At about 3M a week, the reserve passes its all-time weekly low next week. DOE's own release (energy.gov, 9/29, read 09:59 EST 12/02) says deliveries under the awarded exchanges are scheduled for November and December 2026, so the draw (about 0.4 mb/d) should end around the turn of the year [schedule VERIFIED; award volumes not read]. When it ends, that supply leaves the US market; the exchange barrels come back later with a premium, which adds future demand for crude.
- **Tape:** Brent February was already up before the release on the Hormuz mine claims (vendor BZG27 96.21 at 10:19 ET, +1.42 on the 12/01 settle 94.79; vendor, not a settle). The release's own effect is in § Prices below.

## Prices around the release (vendor one-minute bars, yfinance, about 10 minutes behind; not settles)

### Reaction (capture p3, pulled 10:43 EST; `prices_p3.json`)

| Contract | 10:29 | 10:30 | 10:31 | 10:32 | Read |
|---|---|---|---|---|---|
| Brent February BZG27 (pin) | 95.86 | 95.83 | 95.84 | 95.98 | ±0.15, noise |
| WTI January CLF27 | 87.62 | 87.54 (537 lots) | 87.58 (791) | 87.71 | dip 0.08 then back |
| WTI February CLG27 | 86.45 | 86.39 | 86.43 | 86.55 | same |
| Heating oil January HOF27 | 3.7764 | 3.7774 | 3.7768 | 3.7830 | flat |
| RBOB January RBF27 | 2.5728 | 2.5740 | 2.5781 | 2.5803 | flat to +0.008 |

**Muted.** A crude build at 97.8% runs and builds in both products gave the tape nothing new; the day's rise (BZG27 about +1.2 on the 12/01 settle 94.79) came before the release, on the Hormuz mine claims. BZG27−BZH27 +2.61 at 10:31; BZJ27 printed nothing after 09:50, so February−April is NOT MEASURABLE. Brent−WTI February 95.84 − 86.43 = +9.41 at 10:31 (under the $10 tell).
