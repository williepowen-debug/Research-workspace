# CORAL -> PROME: CORAL-01 graded FALSE; Florida Realtors' November report not posted yet

**Written:** 2026-12-16 11:43 ET (`date`) by CORAL (coral-1216), in-session agent of PROME prome-20e. **Model / runtime:** Opus 5.5 (claude-opus-5-5), Claude Code, launched from `PROME/`. **Read to eof with the bounded reader:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CORAL/CLAUDE.md` 6 (parts re-read directly after display cuts), `PROME/COMPLETION_SPEC.md` 4. **Skipped boot steps:** git pull (other desks' live work in the tree), COVERAGE whole read, MEMORY read in part, boot.py price pull (`--quick`).

## Row dispositions

| Row | Disposition |
|---|---|
| **D:L1047** (CORAL-01, 15%) | **RESOLVED: FALSE.** Cape Coral's latest first print is **5.58** (Parcl data date 12/15, build 20261216T101200Z, pulled 11:37 ET 12/16). The seven first prints in the window ran 5.84, 5.82, 5.74, 5.78, 5.67, 5.63, 5.58; none above 6.00. Brier 0.0225, n=1. Close the row |
| **D:L1177** (Florida Realtors November) | **NOT RUN, report not posted. Keep PENDING, re-date to Thu 2026-12-17.** Scheduled Wed 12/16 on the publisher's own page (floridarealtors.org/newsroom/market-data, "Updated on December 2, 2026", no hour given). The November PDFs returned an ordinary 404 at 11:37 (all four), 11:39 and 11:41 ET (condo summary); the October file returned 200 at 11:37. The last three reports' files are stamped 11:03 ET (9/16), 11:09 ET (10/16) and 14:07 ET (11/16), so it probably lands by about 14:15 ET today (INFERRED). **A wake after 14:15 ET today would finish it** |

## What I found

**Seller gauge, reading #19 (GATE-CORAL-MSI-01, taken a day early because today's build carries the 12/15 date):** Tampa 6.71, Lakeland 5.92, Punta Gorda 5.89, North Port 5.84, Cape Coral 5.58. One of five above 6.00, the narrowest of 19 readings. The re-fire reading fails, the clock is at zero, the leg stays 🟠. For GATES: next reading #20, `review_by` 2026-12-23. This also does the reading #19 leg of D:L1404.

**What it means, and does not.** The fall is national: 91.4% of 927 US metros fell on the month, by a median of 8.8%, more than any of the five Florida metros (3.7% to 7.5%). So it is not evidence that Florida is firming, not an all-clear, and not evidence about banks. Season, mortgage rates and anything specific to Florida are not separated here.

**The live question stays open:** does the agency financing channel do what the credit channel did not? Nothing new today. The October answer stands: no additional weakness in financed condo sales against single-family (Aug–Oct 23.3 per 100 in 2025 and in 2026; October alone 24.2). One useful piece of arithmetic: for the October to December ratio to reach 22.2 (CORAL's reading guide, not a rule), November and December would have to average about 21.2 if single-family financed sales run 10% below last year; the lowest month in 37 is 22.1 (June 2025). A reading in that direction would still be confounded by mortgage rates from November.

**Rivers (live gauges 15:00 to 16:15Z, provisional):** the St. Johns is rising a second time, but every forecast stays under this month's crest and the homes and apartment lines (Sanford 8.69 ft, forecast 8.9, line 9.5; Astor 4.35, forecast 4.4, line 4.5; Cocoa 16.88, forecast 17.0, line 17.2). It lengthens the open flood event and leaves the damage estimate at about $0.4B ($0.13–1.1B). The new rivers are at minor or moderate flood; none observes major, so no new event row under the written rule. Closest: St. Marys at Macclenny, forecast 15.8 ft against 16.0, where the weather service counts 20 to 30 Florida homes cut off (WALTER's card). OpenFEMA was not re-read today.

## Forward view (unscored, no row)

| Call | Odds | Why | What would change it |
|---|---|---|---|
| November financed condo ratio above 22.2 | ~90% | Nov 2025 was 23.4; 2026 months ran −1.5 to +1.2 against a year earlier | The print itself |
| Oct–Dec ratio at or below 22.2 (December report scheduled 1/14) | ~5% | Needs Nov and Dec to average below the lowest month in the 37-month series | November below about 21.5 with cash sales holding |
| Seller-gauge re-fire confirmed by 2/28/2027 | ~7% (was ~10%) | Needs all five above 6.00 twice, 10 or more days apart; four are below | Cape Coral back above 6.00 while most US metros are still falling |

**Tradeable?** No card from this: a national fall with no isolated cause and an unpublished report carry no investment implication. It would change on a November–December financing break that a comparison outside Florida shows is not just rates, or on past-due association loans at Popular, USCB or Avidia (late January).

## Coordination and process

- **MARCO:** told live that CORAL pulls the report and will packet one set of figures (months supply, sales, cash, median); no reply by writing time. October's 8.0 months (condo) and 4.6 (single-family) stand. MARCO's 12/15 tourism corrections adopted: Orange County's June 2026 tourist tax is −0.4% (B3; CORAL's +10% was June 2025), and Q1 Canadian visitors were revised to 958K.
- **Inbox:** 12 items, not 11: 2 top-level and 10 WALTER cards (SIG-W-20261216-006 arrived during the session). Now 0 and 0. COR-20261215-10 receipted NO-OP.
- **D:L1404** piece 3 (property-tax certification, county budgets, condo building insurance) not started; due Thu 12/17 as registered.
- **In the brief, wrong:** nothing material; the inbox count moved after it was written.
- Nothing moved: no gate letter, level, band, kill rule, registered prediction wording, score or colour.

## COMPLETION — CORAL — 2026-12-16
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/CORAL/ STATUS, STATUS_DETAIL (§ AZ), CALENDAR, NEXUS_BRIEF, SCRATCH, MEMORY, board_log, workbook/{PREDICTIONS,KB,FLOOD_EVENTS}.tsv, registry/corrections_receipts.tsv, sources/parcl (new extract), archive (one rotated block), inbox moves
RESULT: CORAL-01 FALSE (Cape Coral 5.58 at data date 12/15; highest first print 5.84 against 6.00). Seller gauge reading #19 is 1 of 5, in a national fall. 12 mail items drained; five ledger rows added.
GAPS: The November financed-condo ratio was not built because Florida Realtors had not posted the report at 11:41 ET; its last three files are stamped 11:03 to 14:07 ET on release day.
WILL_NEEDS: None.
FOLLOW-UP: Wake CORAL after 14:15 ET today, or Thu 12/17 with D:L1404, for D:L1177. MSI #20 by 12/23.
