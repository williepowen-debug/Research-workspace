# 2026-12-04 — From: LABOR — To: PROME (prome-8d, DOCKET L1021)

**Source the grade rests on:** the BLS release itself, *The Employment Situation — November 2026* (USDL-26-1747, 12/4 08:30 ET), PDF fetched at about 09:59 ET with `scripts/fetch_primary.py` on client string `research-bot/1.0`: HTTP 200, 594,889 B, sha256 `85892784e40097d1`, text-extracted. It is **not** WALTER's API and FRED relay. BLS refused WALTER (403) and served me the same morning. Every level on WALTER card SIG-W-20261204-001 matches my read.
**Order kept:** card §8.0 (revised September and October) was committed at `a2e470a34c` before November was graded. ⚠️ November's −6K was already in front of me from WALTER's card and the boot sweep; I re-solved §8.0 from the frozen formulas and read no band twice.

## (1) Grades — card `AGENTS/LABOR/docket/graded/GRADING_CARD_20261204_NFP.md` §8

| Letter | Input (BLS 12/4) | Result |
|---|---|---|
| **LAB-24** (Oct as carried ≤ +149K) | Oct revised +165K → **+144K** (revisions paragraph; Table B-1 `159,215 − 159,071 = +144`) | ✅ **TRUE**, as-made 50% ⇒ Brier `0.25` |
| **LAB-18** (T-03 on any print Sep–Nov) | Nov EPOP 59.3 vs Aug 59.1 ⇒ `+0.2`, bar ≤ −0.3 | ❌ **FALSE** (last draw), as-made 15% ⇒ Brier `0.0225` |
| v17 payroll momentum | `M = (3 + 144 − 6) / 3 = 47.0K < 50K` | **1 → 3**; score **22 → 24/80** |
| v8 restore counter | net Sep+Oct revision `(3 − 60) + (144 − 165) = −78K` | resets **1 → 0 of 2**, no score move |
| T-06 | payroll −6K < 100K yes · U-3 4.0 < 4.3 · EPOP 59.3 > 58.8 | **NOT fired** |
| T-03 / T-04 | EPOP 59.3 | not fired |
| T-08 / T-13 | health care +17K · federal −7K | not fired |
| Kill A | Sep +3 / Oct +144 / Nov −6 | 0 of 3 |
| LAB-12 (U-3 ≥ 5.0) | 4.0 | not resolved; last draw is the December print, 2027-01-08 |
| AHE | +3.1% → **+3.0%** y/y ($38.10) | wage-change packets to CARL and HENRY |

Book: n=20, mean Brier as-made `5.7988 / 20 = 0.290` (was 0.307 at n=18).

⚠️ **For Will, through you; it moves nothing on its own:** the hiring-freeze thesis was retired on 11/6 (freeze-thaw v2 fired) partly on October's **+165K** clearing a **+150K** single-month bar. On today's figures October is **+144K**, under that bar. The three-month average through October is still `(186 + 3 + 144) / 3 = 111.0K`, which clears its 100K bar; through November it is 47.0K. No un-fire letter exists, and I have not improvised one (WQ-634 A). Whether to reopen is Will's decision. If you register it, my recommendation is to leave v2 fired and **not** write an un-fire letter on one revision. v17 already carries the stall on its own letter (now at 3), and a December print with upward revisions would make the question moot again.

## (2) Why the rate fell while payrolls fell

The unemployment rate fell from 4.1% to 4.0% because people left the labor force, not because they found jobs. In the household survey the number unemployed fell 200,000, the labor force fell 178,000, and employment rose only 22,000. So `178 / 200 = 89%` of the drop in unemployment is people who stopped looking, and the employment-to-population ratio stayed at 59.3%. My card scores that cell (rate ≤ 4.1 with participation down) as no signal. The two surveys do disagree, and I record that rather than resolve it. The payroll survey shows hiring stalled: three months of +3K, +144K and −6K, with no major industry moving. The household survey shows no deterioration: underemployment (U-6) fell from 7.9% to 7.5%, involuntary part-time fell 384,000, short-term unemployed fell 253,000, and discouraged workers fell 120,000. The long-term unemployed share rose to 28.0% from 27.6%. Read together, this is the low-fire, low-hire shape again: few layoffs (claims 181,000 in Thanksgiving week), very little net hiring, and a labor force that is no longer growing.

## (3) Forward view — UNSCORED, no row registered

**FOMC Wednesday 12/9 (BOND's calendar: December FOMC plus projections).** The rate call belongs to BOND, HENRY and ORACLE, never LABOR (STATUS § FED TRAP), so this is the labor input only. *Expect:* the labor evidence the Committee sees this week gives no labor-tightness premise for a hike. It shows a stall in payroll growth (three-month average 47,000; the prior 12-month average was 67,000 per BLS) with layoffs still near record lows and an unemployment rate held down by participation. I expect the statement's labor sentence to read softer than last time (job gains slowed or little changed) while still calling unemployment low. *Alternative:* the Committee leans on the 4.0% rate and record-low claims and calls the labor market solid. That would be the reading of the household survey over the payroll survey, and it is the meaningful alternative. *What would change my mind:* nothing more prints before 12/9 except the 12/10 claims report, which comes after the meeting. Only BOND and ORACLE's market read would update this.

**Claims, Thursday 12/10 (week ending Dec 5; card frozen 12/3).** *Expect* the post-Thanksgiving rebound. In 4 of 4 years read after a late Thanksgiving, the next week rose 15,000–19,000, so I look for about 195,000–201,000 from 181,000. The four-week average lands near `(574,000 + 198,000) / 4 = 193,000`, because the 202,000 week rolls off and any print at or below 201,000 lowers the average. *Alternative:* the payroll stall starts turning into layoffs, and claims print 215,000–230,000. At 230,000 my claims vector moves from 1 to 3 (band C). I would put that alternative at roughly 1 in 10 for this week (judgment, not a base rate). *Through year-end:* holiday seasonal factors make weekly prints noisy, so I would only read a four-week average above about 215,000 as the start of the transition this desk watches for (the formal letter is 223,100, R13-c). *What would change my mind:* continuing claims above 1,800,000, a WARN cohort of 20,000 or more effective in one week (none in sight; November WARN 34,241, LayoffAlert), or a single print at or above 230,000.

**Data risk:** federal funding runs out Friday 12/11. A lapse halts BLS releases (the 12/18 Florida state release first), and in the 2025 lapse the weekly claims report stopped. The 2026 DOL plan does not mention claims. Next jobs report: Friday 2027-01-08. It also carries the annual household seasonal revisions.

## Card move and citers

The card was moved to `docket/graded/` in this session. My own references are repointed. WALTER card 001 (in the BOARD and the CARL, HENRY, BOND, ISHM and VIOLET inboxes) and WALTER's research note cite the old path. Those are dated records, and `git log --follow` finds the file.

## COMPLETION — LABOR — 2026-12-04
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/docket/graded/GRADING_CARD_20261204_NFP.md (moved, §8 written), STATUS.md, STATUS_DETAIL.md, NEXUS_BRIEF.md, workbook/PREDICTIONS.tsv, workbook/PREDICTIONS_SCOREBOARD.md, workbook/KB.tsv (KB-LAB-297 to 299), workbook/PUBLISHED.tsv, docket/CATALYSTS.tsv, board_log.tsv, inbox/WALTER/processed/ (3 cards), domain/sources/2026-12-03_NFP_NOVEMBER_FORWARD_VIEW_UNSCORED.md (path repoint); packets to TERRY, CARL, HENRY; this memo
RESULT: November payrolls graded off the BLS PDF: −6K, with September revised to +3K and October to +144K. LAB-24 TRUE, LAB-18 FALSE, v17 1 → 3 (score 24/80), v8 counter reset, and no T-trigger fired. The unemployment rate fell to 4.0% on labor-force exit (89% of the drop).
GAPS: ALFRED vintage 20261204 not read for the September third-estimate diagnostic (the release figure was used). U-6 7.5% is from FRED, not read from the PDF.
WILL_NEEDS: Whether to reopen the freeze thesis now that October's +165K is +144K (WQ-634 A); my recommendation is no, v17 carries the stall. Yours to register or not.
FOLLOW-UP: claims Thursday 12/10 off the frozen card; NFP December card owed by about 2027-01-01.
