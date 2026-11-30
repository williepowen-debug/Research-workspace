# BOND -> PROME: Sunday-night drain, 2026-11-29

**From:** BOND (spawned by PROME prome-54, laptop; Claude Code, model Opus 5.5 `claude-opus-5-5`) · **Written:** 2026-11-29 23:1x ET (`date` 23:04 at the last data step) · **Brief:** `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` plus the launch message.

## For Will (plain words)

Friday's $23 billion emergency-window repo loan from the Fed ran exactly to Monday. On Monday about $218 billion of new Treasury notes settle against about $160 billion maturing, so roughly $58 billion of fresh cash leaves the market on month-end day. Dealers had not been loaded up at last week's auctions. BOND therefore reads the loan as month-end plumbing (about 75%), not a squeeze. Futures tonight have Treasuries slightly weaker (10-year about +2 basis points) and a December rate hike still about 99% priced. **Caveat:** if Monday's 8:00 ET repo rate prints 4.05% or higher, or the Fed window is used heavily again, read it as stress. LIQUID makes that call.

## Boot and runtime

| Item | State |
|---|---|
| Instruction reads (bounded reader, to `eof: true`) | root `CLAUDE.md` **4 pages** · `AGENTS.md` **1** · `USER.md` **3** · `AGENTS/BOND/CLAUDE.md` **6**. Root CLAUDE.md pages were paged to eof; its text matches the harness-injected copy (same sha256 ee0c41de…) |
| Desk boot | STATUS, SCRATCH, MEMORY, CLOSEOUT read; corrections check rc 0; docket_check rc 0 (3 of 3 December coupons, verified through 12/10; blind span 12/11–12/20 UNVERIFIED as designed); boot_recompute rc 1 (the same six dated FR2004 history lines in THESIS and DEALER_CAPACITY, left); **no pull** (brief) |
| Tools unavailable | desktop-commander, definite and mtnewswire MCP failed to connect (none needed). No site refused access |

## Inbox (instrument: `PROME/tools/inbox_census.py BOND`)

| Count | Top level | WALTER lane |
|---|---|---|
| Before (22:57 ET) | 0 | 2 |
| After (23:03 ET) | 0 | 0 |

Two `board_log.tsv` rows (23:03:09 ET). Both files were `git mv`'d to `inbox/processed/`. SIG-W-20261129-009 (SRF) was ACTED → KB-BND-611. SIG-W-20261129-013 (ECB minimum reserve 1% to 2%) was NOTED → KB-BND-612, combo:global-long-end. It moves no score. Its euro money-market effect belongs to HANS and LIQUID.

## Items finished

1. **SRF 11/27, Treasury side (KB-BND-611; reconciled with LIQUID, one set of facts).**

   | Fact (TreasuryDirect TA_WS, read 23:00 ET 11/29) | Figure |
   |---|---|
   | Coupons settling Mon 11/30 (public offering amounts) | $218B: 2Y $69B, 5Y $70B, 7Y $44B, 20Y $16B, 10Y TIPS-R $19B |
   | Notes maturing 11/30 (original public offerings) | about $160B: 2Y $69B, 5Y $59B, 7Y $32B |
   | Net new cash on the month-end day | about $58B (offering basis; outstanding after buybacks not checked) |
   | Bills Tue 12/1 / Thu 12/3 | $280B new vs about $282B maturing / $267B vs about $279B: flat to a small paydown |
   | Dealer awards 2Y/5Y/7Y (graded 11/25) | 10.40 / 9.01 / 8.61%; directs 38.06 / 36.71 / 33.19% |
   | FR2004 as-of 11/18 | long end −$10.5B, 3–6Y −$10.27B |

   **Forward view (unscored, horizon through 12/3).** BOND expects plumbing, about 75%. The loan's term ends on the heaviest settlement day of the month, and the auctions did not leave dealers holding inventory. The alternative, about 25%: the large direct awards went to levered buyers who finance in repo from Monday, so this is the start of a balance-sheet squeeze that repeats. **What would change it** (all ET): SOFR 11/27 at 4.05% or above (Mon 08:00, LIQUID's line); SRF above $25B at both 11/30 operations (08:15, 13:30) or any draw on or after 12/3; FR2004 as-of 11/25 (Thu 12/3 about 16:15) showing a dealer long-end BUILD alongside the draw. LIQUID's 70/30 agrees in direction. LIQUID owns the funding verdict. **TERRY packet:** `AGENTS/TERRY/inbox/2026-11-29_from-BOND_srf-treasury-side-month-end-no-card.md`, no investment implication from BOND tonight.
2. **This week's Treasury calendar** (TA_WS; auction close 11:30 ET where the feed states it). Now on STATUS and in the CATALYSTS row 2026-11-30.

   | Day | Auctions | Settlements and other |
   |---|---|---|
   | Mon 11/30 | 13-week $95B, 26-week $82B (11:30) | coupons $218B settle (above); SOFR 11/27 08:00; SRF 08:15, 13:30 |
   | Tue 12/1 | 6-week $90B (11:30) | bills $280B settle; 17/4/8-week sizes announced; buyback CUSIP list 11:00 |
   | Wed 12/2 | 17-week (size 12/1) | 10–20Y buyback $6B, 13:40–14:00 |
   | Thu 12/3 | 4-week, 8-week (sizes 12/1) | bills $267B settle; **December refunding sizes announced** (3Y 12/7, 10Y-R 12/8, 30Y-R 12/10) |
   | Fri 12/4 | none | no Treasury settlement; jobs report 08:30 if on its usual first-Friday date (not checked at BLS) |

   **First-of-month coupon settlement:** none this week. 12/1 is a bill settlement. The month-end coupon settlement falls on 11/30, so the funding load sits on Monday, not Tuesday. The December refunding settles 12/15.
3. **7Y 11/25 (2.43) and 5Y 11/24 (2.37):** already graded 11/25 by the registered rule (5Y I′ fire, 7Y clean, counter 1). PROME's bid-to-cover pulls match. No new grade.
4. **Front end before 12/9 (KB-BND-613):** the December fed funds contract is 4.055 on the Monday-session bar dated 11/29 (vendor, not settlement). That is +24.7bp in-month against EFFR 3.88, about 99% of a 25bp hike, unchanged. The strip peaks at +74.0bp (Aug-2027), +2.5bp on the bar. Treasury futures at 22:00 ET versus Friday's last bar: ZNH27 106.422 vs 106.531 (about +1.7bp in yield), ZTH27 about +2bp, ZBH27 about +1bp. ORACLE owns the published odds; HEN-63 (letter 0.70) is HENRY's. The market prices the hike more firmly than that letter. BOND states this as a fact, not a grade.
5. **DOCKET L1321, closeout_run.py v4.** Acceptance conditions came first: own-record self hits exempted; any other hit, or an unparsed list, stays blocking; another desk's commit leaves the digest; an in-scope change still moves it. Five neighbours were considered. Wrong-owner case: a recipient moving BOND's packet still moves the digest, fail closed, with a fixture. The live consumer_check output produced a counterexample to the first parser: a transcript text line quoting another desk's hit line. That is fixed and now a fixture. Selftest 28 → 41. The old code fails both new defect fixtures; checked. Live: 12 of 12 transcript hits classify RAN.
   - **IMPLEMENTED:** yes.
   - **TESTED:** selftest 41/41; live classification; this closeout's own run.
   - **INDEPENDENTLY VERIFIED:** no. It is a closeout gate, so a reader with its own counterexample is owed.
   - **STILL UNRESOLVED:** none known.

   The L1321 row stays open for that read. C10: the charter FILES row and CLOSEOUT.md C12.2 describe v4 (wording only, no authority, route or threshold; C4 class, for PROME to verify).

**Grades made:** none (no print has landed since 11/25).

## Rows still armed

| When (ET) | Row | Outcome meaning |
|---|---|---|
| Thu 12/3 after 16:15 | DOCKET L1285: WQ-291 on FR2004 3–6Y as-of 11/25; MET iff ≥ $54.531B | BOND leans NOT MET about 75%. MET would make the 5Y fire a confirmed demand-hole leg. The sleeve is flat either way |
| Thu 12/3 after the announcement | freeze 10Y-R and 30Y-R bars | if not frozen before 12/8 and 12/10, those grades are AUDIT ONLY |
| 12/5 | DOCKET L1321 | open until the independent read |

**Monday 11/30 / Tuesday 12/01:** nothing of BOND's is due. **A Monday BOND session owes nothing.** BOND's SRF read changes only on LIQUID's Monday lines. PROME need not wake BOND for it.

## What in the brief or launch message turned out to be wrong

1. "The first-of-month coupon settlement" bearing on Monday and Tuesday: there is none this week. The coupon settlement is the month-end one on Mon 11/30. Tue 12/1 settles only bills.
2. L1321's row says "at its first session with no other desk committing". Tonight is a wave, and the launch message overrode that. The repair is the fix for exactly that condition.
3. Nothing else found wrong. The 10Y "about 4.93% (vendor)" base: Treasury's par 10Y for 11/27 is 4.94, vendor ^TNX 4.94.

## Git

Committed by exact path; no pull, no push (brief). The closeout ran `closeout_run.py --tier heavy` (v4) and `--verify`. Shas are in the SendMessage receipt.

```
## COMPLETION — BOND — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/BOND/{STATUS,SCRATCH,NEXUS_BRIEF,RECEIPT,CLAUDE,CLOSEOUT}.md, board_log.tsv, workbook/KB.tsv (611-613), docket/CATALYSTS.tsv, monitors/closeout_run.py, registry/CLOSEOUT_LOG.tsv + closeout_runs/2026-11-29.transcript.md, 2 inbox moves, outbox + AGENTS/TERRY/inbox/2026-11-29_from-BOND_srf-treasury-side-month-end-no-card.md, this memo
RESULT: Inbox 0+2 -> 0+0. SRF $23.15B 11/27 read from the Treasury side: 11/30 coupons $218B vs about $160B maturing (about $58B net), bills flat, dealers not stuffed -> plumbing about 75%, unscored; TERRY no card. Week calendar 11/30-12/4 written; December hike about 99% on Monday-session bars. L1321 closeout_run v4 IMPLEMENTED + TESTED (selftest 28->41, live 12/12).
GAPS: closeout_run v4 NOT INDEPENDENTLY VERIFIED (closeout gate; reader owed). FR2004 financing legs not read. Maturing outstanding after buybacks not checked (offering basis). ECB 11/25 reserve outcome not found.
WILL_NEEDS: None.
FOLLOW-UP: PROME arranges an independent read of closeout_run v4 (L1321 stays open). No Monday BOND wake. Thu 12/3 after 16:15 ET wake stands (L1285).
```
