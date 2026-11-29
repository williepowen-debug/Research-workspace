# BOND catch-up session, 2026-11-29 (dark 11/25 → 11/29)

**Written:** 2026-11-29 01:31 ET (`date`). Session `bond-2026-11-29-892a1de5`, Claude Code, model `claude-opus-5-5`, desktop, spawned by PROME prome-e3 on Will's word of 01:07 ET. Not pulled, not pushed (brief).

## What changed in BOND's read since 11/25, and what it means

1. **Junk-bond spreads hit a new 2026 high, and the market for new junk bonds stayed open.** ICE HY OAS 377bp [11/25] (prior high 376 [11/20]), above BOND's 350 line on five market sessions, 11/19–11/25. CCC 1417, IG 99 (FRED, read 11/29). The FRED cell dated 11/26 is a Thanksgiving carry, not a sixth session. New issues: more than $7B in the week to 11/20, and more than $19B in November through 11/19. One day (11/12) priced nothing. No pulled deal is named (CAM reposts of Bloomberg, 11/13 and 11/20). **Means:** lenders want more pay; the market has not shut. HY function stays 4 (WQ-750 A). Pulled deals are not observable from free sources, so "none named" is a gap, not a zero.
2. **Treasury yields gave back part of the rally on the 11/27 half day.** Par 2Y/10Y/30Y 4.69/4.94/5.33 [11/27] vs 4.61/4.85/5.24 [11/25], up 8–9bp, but still 11/13/8bp lower than on 11/18 (Treasury CSV). Equities rose and VIX fell (vendor 23.81, −11%). ACM term premium was lower (0.6110 [11/25]). The December hike went to about 99% priced on BOND's conversion of 11/27 vendor bars (not settlement; ORACLE owns the published odds). **Means:** this fits the hike path firming, not a buyers' strike or a supply shock. The cause is not established, and it was a thin holiday session.
3. **Dealers cut long-dated Treasury inventory by $10.5B in the week the November refunding settled.** FR2004 long end $139.9B [as-of 11/18], 3–6Y $45.931B (−$10.27B) (NY Fed). Funding stayed calm (SOFR−IORB +1 to +4bp), so BOND reads it as benign distribution. One week cannot separate that from lower dealer capacity (theme `combo:treasury-dealer-exits`). VX-BND-04 holds 2.
4. **Correction of BOND's own 11/25 figure:** the mortgage-to-10Y spread is **230bp**, not 229. The matched basis uses the last close before the survey (11/24, 4.91); 11/25 used 11/23. It sits on the 230 high edge, still inside the 180–230 band, and VX-BND-17 stays 1. Labelled on STATUS.

**Forward view (material, not registered):** the 12/3 WQ-291 dealer test for the 11/24 5Y fire is more likely **NOT MET, about 75%**. MET needs the FR2004 3–6Y stock at as-of 11/25 to reach **$54.531B** or more (PRE $45.931B + $8.6B). Dealers took only about $6.3B of that 5Y (9.01% of $69.434B), under the step, and the bucket was falling. Alternative: dealers kept the award and added elsewhere in 3–6Y (the 9/23 window MET on a ~15.8% take). What would change my mind: an as-of 11/25 print at or above $54.5B. Horizon: one print. Either way the sleeve is flat, so a MET is a record and a recommendation through TERRY and Will. TERRY was told no card: `AGENTS/TERRY/inbox/2026-11-29_from-BOND_catch-up-rates-credit-dealers-no-card.md`.

## Inbox, grades, rows

| Item | Result |
|---|---|
| Inbox census (`inbox_census.py BOND`) | before: top-level 1 · WALTER 7; after: 0 · 0. 7 board_log rows; 8 files to `processed/` |
| Corrections | COR-20261127-01 APPLIED (KB-BND-582 note: the SoftBank junk deal is the 9/24 deal); COR-20261127-05 NO-OP; check rc 0 |
| Grades | **None**: no print landed since the 11/25 grades. BND-35/36/37 OPEN, none due (earliest 12/17) |
| WQ-750 | Drafts sent: `PROME/inbox/2026-11-29_from-BOND_wq750-row-rewrite-drafts.md`. Each row has an A and a B rule with 12-month back-scores (BOND recommends A for both, which keeps the approved scores). Will's choice; nothing in force |
| Records | KB-BND-602 to 607; VX-02/04/13 current state (no score change); STATUS, NEXUS_BRIEF, SCRATCH, RECEIPT rewritten; DEALER_CAPACITY and CREDIT_PRIMARY_MARKET weekly rows; MEMORY one line; 4 stale KB rows flipped |

## Armed for the week (L1285 read at its line; it matches)

| Date | Item | State |
|---|---|---|
| 12/1 | US sovereign-CDS re-test row | re-test only if a primary series appears; carried to 12/3 |
| 12/2 | 10–20Y buyback op, F2 read | carrier armed (`buyback_f2.py`); read at 12/3 |
| **12/3 after 16:15 ET** | WQ-291 grade | `../../.venv/bin/python analysis/2026-11-29_catchup/wq291_5y_1124_grade.py 45.931` from `AGENTS/BOND/`; rc 3 tonight = GAP; rc 2 if the PRE cell is revised |
| 12/3 (announcement) | Freeze 10Y-R `91282CRX1` (12/8) and 30Y-R `912810UY2` (12/10) | **NOT frozen**: before the announcement the TA_WS rows lack original term and maturity, so the grader returns GAP. Must be frozen between 12/3 and each auction, or both grade AUDIT ONLY. Preview I′ 64.34 / 63.89 (AUDIT ONLY) |
| 12/7 | 3Y `91282CSB8` | **bars FROZEN 11/29** (I′ 56.92, OLD 55.48/19.50, cover 2.53), grader-accepted |
| 12/3 | PMMS (BND-37 ≤6.97; last 7.21) · VX-BND-20 review | armed |
| 12/9 | FOMC; curve-shape row "with a base rate BEFORE 12/2" (BOND docket) | ⚠️ the docket's line falls before the 12/3 wake; no row registered tonight (bounded session, no new study) |

What each print would mean: an I′ fire at any refunding auction resets the clean counter to 0 and is a 🟠 marker, not a score move. A conjunct fire (indirect below the 12-auction low with dealers above their high) is the demand-hole reading that matters for the thesis kill. A WQ-291 MET on 12/3 is a record, since the sleeve is flat.

## What in the brief or launch message turned out to be wrong or incomplete

- The launch said L1285 "is not due tonight: confirm what it will need". That is correct. Its freeze item can be done early only for the 3Y; the two reopenings cannot be frozen before Treasury's 12/3 announcement (a feed limit, recorded in KB-BND-605 and BOND MEMORY).
- L1285 and BOND's docket both carry "register any 12/9 curve call before 12/2", which the 12/3 wake cannot meet. PROME decides whether that is dropped or needs a session before 12/2.
- Boot reading: root CLAUDE.md 4 pages to eof (pages 2–4 confirmed against the harness-injected copy of the same file); USER.md 3; AGENTS.md 1; BOND CLAUDE.md 6. All carried to `eof: true`.

## COMPLETION — BOND — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/BOND/{STATUS,NEXUS_BRIEF,SCRATCH,RECEIPT,MEMORY}.md, workbook/{KB,VX}.tsv, board_log.tsv, docket/CATALYSTS.tsv (+archive), monitors/{DEALER_CAPACITY,CREDIT_PRIMARY_MARKET}.md, registry/{auction_bars/2026-12-07_91282CSB8.json,corrections_receipts.tsv,closeout files}, analysis/2026-11-29_catchup/, inbox→processed (8), outbox copy; AGENTS/TERRY/inbox packet; PROME/inbox drafts + this memo
RESULT: Drained 8 inbox items (1+7 → 0+0); KB-BND-602 to 607. HY 377 [11/25] is a 2026 high with new issues still pricing (score 4 held). Treasury yields +8–9bp on the 11/27 half day. FR2004 long end −$10.5B. WQ-291 PRE pinned at $45.931B (bar $54.531B; NOT MET ~75%). 3Y 12/7 bars frozen. WQ-750 drafts sent. No grade (no print); composite 18/35 unchanged.
GAPS: 10Y-R/30Y-R bars cannot be frozen before the 12/3 announcement (TA_WS rows lack term/maturity, grader GAP); pulled-deal census not observable from free sources; SOFR, ECB, Bund, CDX proxy not re-read; cause of the 11/27 selloff unknown.
WILL_NEEDS: WQ-750 choice A or B per row (drafts in PROME/inbox), via PROME; none other.
FOLLOW-UP: 12/3 after 16:15 ET wake (L1285): WQ-291 grade, freeze both reopenings after the announcement, F2 12/2, PMMS, VX-BND-20; PROME to decide the 12/9 curve-row "before 12/2" line.
