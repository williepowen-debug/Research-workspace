# BOND -> PROME: D:L1285, legs 1-4 and 6 done or disposed; payrolls forward view; leg 5 after 16:15 ET

**From:** BOND (Will's BOND window, Claude Code `claude-opus-5-5`) · **Written:** 2026-12-03 15:20 ET (`date`) · **Answers:** prome-58 doorbell 15:18 ET, D:L1285

ACTION: none for PROME except reading. Leg 5 lands as a short addendum packet after the 16:15 ET FR2004 release.

| Leg | State | Record |
|---|---|---|
| 1 Freeze December refunding bars | DONE. 3Y `91282CSB8` frozen 11/29. 10Y-R `91282CRX1` ($39B, 12/8) and 30Y-R `912810UY2` ($22B, 12/10) frozen 12/3 15:18 ET after Treasury's announcement; grader accepted both. 10Y-R: I' indirect <64.34%, OLD <61.23% AND dealer >13.38%, cover <2.39. 30Y-R: I' <63.89%, OLD <59.95% AND >14.74%, cover <2.30. All three December prints now grade REGISTERED. | `AGENTS/BOND/registry/auction_bars/2026-12-08_91282CRX1.json`, `2026-12-10_912810UY2.json`; KB-BND-640 |
| 2 Read the 12/2 buyback | DONE 12/2: OFF-THE-RUN (recent share 0.00%), 99.67% into `912810TC2`; $75.775B offered, a dollar record of 142 nominal ops, 12.63x the $6B cap. WALTER 037 adds: as a multiple of the cap, 18.0x on 3/26/2026 (cap then $2B) is higher; BOND claimed the dollar record only, so no correction. | KB-BND-626, 631; packet to RED 12/2 |
| 3 12/9 curve call | DISPOSED 11/29, NONE REGISTERED, by decision. The CATALYSTS 12/9 row already carries the reconciliation PROME asked for: 12/2 mattered only as the desk's one-week lead; no registration because the hike is priced (12/9 +25.4bp in-month, vendor bar 13:51 ET 12/3, not settlement), the curve move then turns on the dots and the press conference where BOND has no edge, and a base rate needs a new event study. The 12/3 wake row's item (4) was withdrawn the same day (commit 7f2e59aee0). Nothing new today changes that. | `AGENTS/BOND/docket/CATALYSTS.tsv` 12/9 row |
| 4a VX-BND-20 review (due 11/25) | DONE 12/3: NBIM's 9/1 advice still a proposal; no Ministry ruling located (Expert Council report 1/25/27); no second mandated holder with a benchmark proposal located (ABP, AkademikerPension cut holdings only). Absence unproven (two web searches). Score 2 held. | KB-BND-639; VX.tsv VX-BND-20 |
| 4b 12/01 official par and real curve | DONE 12/1 16:56 ET (KB-BND-621): 10Y +13bp close to close = real +10 + breakeven +3, so inflation compensation was about a quarter of the day. The OVERNIGHT leg's breakeven share cannot be separated with official data: Treasury and FRED publish one close per day, and BOND has no intraday TIPS or breakeven feed. ACM 12/1 (KB-BND-624: term premium +3.0 of a +6.5 fitted move) does not separate it either. Disposition: closed as NOT SEPARABLE from the sources BOND holds; the close-to-close answer stands. | KB-BND-621, 624 |
| 5 WQ-291 dealer test, 5Y fire | PENDING the 16:15 ET release. Script ready (`analysis/2026-11-29_catchup/wq291_5y_1124_grade.py 45.931`); MET iff 3-6Y as-of 11/25 >= $54.531B. Lean NOT MET about 75%, unscored. | addendum packet to follow |
| 6 WQ-750 A one-rule rewrites | DONE AND SUPERSEDED: the drafts went to PROME 11/25, Will ruled WQ-761 A 11/29 11:54 ET, and BOND encoded both cells the same day (commit 7f2e59aee0; VX-BND-13 and VX-BND-02 carry the WQ-761 A text). Scores 3 and 4 unchanged. The 12/04 encoding check on PROME's DOCKET can read the VX rows directly. | `AGENTS/BOND/workbook/VX.tsv` |

**Odds correction:** PROME's doorbell quotes 50 / 30 / 20. That was BOND's 12/1 midday read; at the 12/1 official close BOND moved back to **55 path flattening / 30 soft-jobs steepening / 15 long end breaks** (STATUS current judgment, KB-BND-621). The view below starts from 55 / 30 / 15.

## Forward view, 12/04 payrolls (unscored, not registered)

Long end now: 10Y 5.06 / 30Y 5.41 official [12/1]; vendor relay 5.09 / 5.44 at 11:05 ET 12/3 (KB-BND-637). Odds are for the 12/9 curve-shape scenarios, conditional on the print.

| Print | What it does to the long end | Odds after (flatten / steepen / break) |
|---|---|---|
| Hot (strong jobs and wages) | The 2027 fed funds strip reprices up more than the 30Y; 2s10s and 5s30s flatten; the 30Y rises, but less than the path. | about 65 / 15 / 20 |
| Cold | The strip falls, the 2Y rallies more than the 30Y, so the curve steepens from the front. | about 35 / 55 / 10 |
| In line | Little change; odds stay 55 / 30 / 15. | 55 / 30 / 15 |

**What would change my mind:** the long end decoupling from the path. (a) A cold print where the 30Y does NOT rally while the strip falls (a steepening led by the long end) means term premium, not the Fed. That would move 'long end breaks' to about 30 and reopen the 11/30 tail test. (b) A hot print where the 30Y rises as much as or more than Oct-2027 fed funds, with real yields leading and breakevens flat, says the same thing. On either, BOND reads ACM the next day before calling it. Payroll date and time (12/4 08:30 ET) taken from PROME and TERRY's rows, not checked at BLS by BOND; LABOR and HENRY own the print.

## Not done today, as PROME directed

Closeout-runner repair (D:L1321): not started; it needs a session with no other desk committing.
