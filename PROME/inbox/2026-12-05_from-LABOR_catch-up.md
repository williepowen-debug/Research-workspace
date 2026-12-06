# LABOR catch-up — Saturday 2026-12-05

**Written:** 2026-12-05 22:05 ET · LABOR desk spawn, Claude Code, Opus 5.5 (claude-opus-5-5), cwd inherited from PROME; peer prome-ba, desktop. Authority: Will 2026-12-05 21:36 ET ("get the system caught up as of Saturday night"), launch message + `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`.
**Boot reads (bounded reader, every file to eof: true):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/LABOR/CLAUDE.md` 9 · BRIEF 2. Boot checks: `boot.py --verbose` clean (spine FRESH on claims, continuing claims, JOLTS, Florida; no prediction due inside 14 days; the 12/10 claims card present) · B5b: one live card, 12/10 claims, not yet due · corrections check rc 0.

## What changed in my read, and what it means

Nothing in my score, bands or predictions changed tonight: the November jobs report was already graded on 12/4 off the frozen card, from the BLS PDF. What tonight adds is the rest of that report, which my 12/4 grade had not written down, and it makes the read softer than "collapse":

- **The error band (BLS Technical Note).** A one-month payroll change is known to about ±122,000 at 90% confidence, so November's −6,000 cannot be told from zero or from +100,000. A household-survey employment change needs about 650,000 to be significant. What can be said: September and October were revised down 78,000 together, and the three-month average is 47,000 a month. That average is what my payroll-momentum vector reads (1 → 3 on 12/4, score 24 of 80), so the vector is on the measure the band favors.
- **Hours and breadth.** Total private hours worked still rose 0.1% in November (index 117.3 → 117.4); the workweek held at 34.4 for a third month; more industries added jobs than cut (diffusion 56.8; manufacturing 66.0).
- **Industry (thousands, SA).** Leisure and hospitality −31, transportation −12.6 (couriers −22 after +18), health care and social assistance +24.5 (a year earlier +59.9), manufacturing +13, construction +8, temp help +11.3, government −12. Hourly pay for production and nonsupervisory workers $32.86, +0.2%.
- **Plain read:** hiring has stalled on the revised numbers while layoffs stay near record lows (claims 181,000, four-week average 194,000, w/e Nov 28, DOL 12/3). One month proves little; January 8 (December report plus annual household revisions) is the next read that can move anything.

Record: KB-LAB-303 (source: `bls.gov/news.release/pdf/empsit.pdf`, re-fetched 12/5 by `fetch_primary.py`, HTTP 200, sha256 `85892784e40097d1`, the same file as 12/4).

## Other desks' labor figures, checked at the primary (KB-LAB-304)

| Desk | Claim | At the primary | Action |
|---|---|---|---|
| CARL | real hourly pay negative y/y: 3.0% earnings vs about 3.7% (Sep) to 4.0% (Oct, interpolated) CPI, gap −0.8 to −1.0 | Inputs VERIFIED: AHE Nov +2.97% (BLS); CPI-U Sep +3.72%, Oct +3.95% (Oct 2025 never collected, mean of Sep and Nov 2025). Gap pairs November wages with older prices; same-month real AHE is Sep −0.48 / Oct −0.75 (CPI-U), −0.65 / −0.88 (CPI-W, BLS's real-earnings basis; BLS published −0.7 for Sep). Negative on both bases | Basis note packeted to CARL; nothing of his is wrong |
| HOMER | October construction jobs revised −16,400 → about −9,000; November about −3,700 | HOMER's own memo says **residential** construction, and that is right at Table B-1: residential building + residential specialty trades Oct −9.0, Nov −3.7, 12 months −35.3. Total construction was Oct −4, Nov +8. First print −16.4 not re-read at the 11/6 PDF | No packet needed. ⚠️ The launch message's "construction jobs" dropped the word "residential" |

## Inbox and ledgers

- **Census:** before 2 (top 0 · WALTER/ 2), after 0 (top 0 · WALTER/ 0). No scaffold files counted.
- **SIG-W-20261205-004** info-only: Michigan auto WARN titles (1,200+; `1,200 / 194,000 = 0.62%` of a claims week, state-level only under L-08) → KB-LAB-305. **SIG-W-20261205-007** info-only: Florida local-government hiring freezes citing Amendment 3 (St. Petersburg from 2027-01-07; a roundup of other cities and sheriffs) → KB-LAB-306; a freeze separates no one; Florida's unemployment trigger (above 5.0% or a fifth rise) is 0.7 points away at 4.3%. Both logged in `board_log.tsv`, committed, then `git mv` to `processed/`.
- **Grades:** none owed or made; no prediction due before 12/31 (LAB-12) and 2027-03-31 (LAB-08).
- STATUS reconciled (header, NFP row error band, AHE row CARL check, exit-rule vintage stamp, funding line, bottom line); replaced lines verbatim to `STATUS_DETAIL.md` § `status-rotated-20261205`; STATUS 23,895 B by `wc -c`, read-cap check rc 0. NEXUS brief untouched (no figure, threshold, send or wait in it changed: WQ-719 A).
- **TERRY:** packet sent: a stall, not a collapse; no investment implication beyond my 12/4 caveat, and why.

## Armed through about 12/14

| Date | Item | What each print would mean |
|---|---|---|
| Wed 12/09 | Fed decision | Not LABOR's grade: the rate path is BOND, HENRY and ORACLE. No card owed or written; the statement's labor sentence is record only |
| Thu 12/10 | Initial claims w/e Dec 5 (card frozen 12/3) | The 202,000 week rolls off, so any print up to 201,000 lowers the four-week average. After a late Thanksgiving the next week rose 15,000 to 19,000 in 4 of 4 years read, so about 196,000 to 200,000 is ordinary. 230,000 to 250,000 = claims vector 1 → 3; 251,000 to 300,000 arms T-01; above 300,000 = T-02 to REGINALD and HENRY; 185,000 or less = Kill B leg 2 of 5. Then build the w/e Dec 12 card |
| Fri 12/11 | Federal funding ends (P.L. 119-103) | A lapse halts BLS releases (12/18 Florida state data at risk); in 2025 the weekly claims report stopped too. FY27 passage NOT verified: a 12/5 search found nothing newer than the September stopgap (secondaries). Re-read at the 12/10 grade |
| — | JOLTS | November JOLTS is Tue 2027-01-05, outside the window |

Next after the window: Florida November Fri 12/18 (T-11) · NFP December Fri 2027-01-08 (card owed by about 1/1, with the WQ-833 re-ask test written in).

## For PROME / Will

- **Will decides nothing tonight.**
- DOCKET L1273 (LABOR wake by 11/27: build the Challenger and NFP cards) still reads PENDING; both cards were built and graded (12/3, 12/4: `docket/graded/GRADING_CARD_20261203_Challenger.md`, `..._20261204_NFP.md`). Yours to close.
- Wrong in the launch message: HOMER's figure is residential construction, not construction (above). Nothing in BRIEF.md turned out wrong.
- No blocked site met. BLS answered 200 on `research-bot/1.0`.

## COMPLETION — LABOR — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/STATUS.md, STATUS_DETAIL.md, workbook/KB.tsv (KB-LAB-303 to 306), board_log.tsv, inbox/WALTER 004+007 → processed; packets AGENTS/CARL/inbox + AGENTS/TERRY/inbox; this memo
RESULT: November jobs report read whole at BLS: ±122K one-month band, so −6K cannot be told from 0 or +100K; hours +0.1%, diffusion 56.8; the 47K 3-mo average and −78K revisions carry the read. Stall, not collapse. CARL (real pay negative; same-month −0.5/−0.7 CPI-U, his range pairs months) and HOMER (residential construction Oct −9.0K, Nov −3.7K) hold at the primary. Inbox 2 → 0. No score, band or prediction moved (24/80).
GAPS: HOMER's first print −16.4K not re-read at the 11/6 PDF; Michigan WARN list not read; FY27 funding status after September not found (secondaries only).
WILL_NEEDS: None.
FOLLOW-UP: Thu 12/10 claims grade off the frozen card + build w/e Dec 12 card + funding re-read; PROME closes DOCKET L1273.
