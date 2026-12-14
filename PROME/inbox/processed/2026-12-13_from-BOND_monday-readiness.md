# BOND → PROME: Monday readiness, Sunday 2026-12-13 evening

**Runtime:** Claude Code, model `claude-opus-5-5` (Claude Opus 5.5), Linux/WSL, in-session agent bond-d2f spawned by PROME prome-d2f (desktop). **Missing:** no direct WebFetch tool (pages read by one `curl` each); three MCP servers failed to connect (Indeed, definite, mtnewswire), none used by BOND. Quartr not called. **Boot reads (bounded reader, to eof):** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/BOND/CLAUDE.md 7. **Boot steps skipped:** 0 `git pull` (brief: shared tree, PROME pulled 20:06 ET). All other boot steps ran (STATUS, SCRATCH, MEMORY, PREDICTIONS scan, docket_check rc 0, boot_recompute rc 1 fixed, corrections rc 0).

## A. State in five lines

| | |
|---|---|
| Read | 🟠 Composite 18/35, unchanged. Long end 5 (30Y 5.26 [12/11], 109 straight closes at or above 5.00 through 12/10); HY function 4 (HY 376bp [12/10]); auction health 3 (December refunding three of three clean). Position FLAT. |
| Changed since 12/12 | Friday 12/11 the curve rallied 4 to 5bp (10Y 4.93 → 4.88, 30Y 5.30 → 5.26, Treasury par), real 10Y flat 2.79, breakeven 2.13 → 2.09: a nominal, policy-path move, not term premium (KB-BND-686). |
| New fact | HY primary, week to 12/11: nearly $8B in five deals, December to date just over $12B (CAM/Bloomberg 12/11, read 21:01 ET 12/13; KB-BND-685). The market priced through the 12/10 equity fall: no freeze, VX-BND-02's 5 is not met. |
| Unchanged | No prediction, gate, score, token or position moved. Funding lapse closed 12/12 (KB-BND-684). |
| Next trigger | Thu 12/17: FR2004 as-of 12/9 (BND-36), PMMS (BND-37), H.4.1 custody, the 20Y-R announcement and bar freeze. |

## B. Drained

| Lane | Before | After |
|---|---:|---:|
| top-level | 0 | 0 |
| WALTER/ | 0 | 0 |

`python3 PROME/tools/inbox_census.py BOND` at 21:00 ET: `top-level 0 · WALTER/ 0`. Nothing to drain; no ACTION or ASK outstanding. Workbook upkeep: six KB rows past Stale_By flipped (616, 659, 680, 646 SUPERSEDED; 645, 649 STALE).

## C. Monday and the week (BOND's lane)

| When (ET) | Event | Source | What would matter, and which way |
|---|---|---|---|
| Mon 12/14, about 16:00+ | FRED ICE HY/CCC/IG cells for 12/11 | FRED BAMLH0A0HYM2 | Above 377 = a new 2026 high (credit still widening after stocks steadied). At or below 350 twice in a row = VX-BND-02 steps 4 → 3 (WQ-832 B); 26bp away, unlikely in a day. |
| Mon 12/14 | H.15 12/11; NY Fed bill purchases begin | FRED / NY Fed | LIQUID owns the purchases; BOND reads only the bill-to-coupon spill. |
| Tue 12/15 | Corporate tax date; mid-month coupon settlement | Treasury / NY Fed | LIQUID owns the funding verdict; a squeeze large enough to reach the 12/17 announcement sizes or the 20Y-R matters to BOND. |
| Thu 12/17 11:00 | Announcement: 20Y-R `912810UZ9` (12/22), 5Y TIPS-R `91282CRR4` and 2Y FRN-R (12/23) | TreasuryDirect | Freeze bars the same day (grade_auction returns GAP until then; tested tonight). A size change from the schedule is information. |
| Thu 12/17 12:00 | Freddie Mac PMMS | Freddie Mac | 6.97% or lower resolves BND-37 TRUE early (7.23 [12/10], 26bp away). |
| Thu 12/17 about 16:15 | FR2004 as-of 12/9 | NY Fed API (fr2004_fetch, tested tonight) | $156.8B or more (three-bucket long end) = BND-36 TRUE; under = FALSE (148.9 [as-of 12/02], needs +$7.9B). A build after the 12/02 fall is not yet a second consecutive build for VX-BND-04. |
| Thu 12/17 16:30 | H.4.1 custody as-of 12/16 | FRED WMTSECL1 | Against $2,522.420B [12/09]; a third straight weekly fall over $5B would be worth a line to SAM (no BOND line keys on it). |
| Thu 12/17 | ECB decision; BOJ 12/17 to 18 | HANS / SAM own | BOND reads the bund leg and any JGB-led long-end move. |
| Fri 12/18 | HY weekly count | CAM | Under $3B this week and next = VX-BND-02 5 (issuance route). |

## D. Closest lines (all existing; nothing new created)

| Line | Instrument, basis | Level now | Distance | Consequence already written |
|---|---|---|---|---|
| BND-35 | Treasury 10Y par, 12/31 row | 4.88 [12/11] | needs +9bp to 4.97 | TRUE/FALSE on 12/31 (registered 42%) |
| BND-36 | FR2004 long end, 7Y and longer, as-of 12/9 | $148.9B [as-of 12/02] | +$7.9B to $156.8B | resolves Thu 12/17 (registered 40%) |
| BND-37 | PMMS 30Y, any print by 12/31 | 7.23 [12/10] | −26bp to 6.97 | TRUE on first print at or below (registered 40%) |
| VX-BND-02 step-down | ICE HY OAS, FRED first published | 376 [12/10] | −26bp to 350, two closes | 4 → 3 (WQ-832 B) |
| VX-BND-02 to 5 | HY weekly issuance or pulled-deal cluster | $6.4B, ~$8B last two weeks | two weeks under $3B | 4 → 5, composite 19 |
| T5YIFR red | FRED T5YIFR | 2.09 [12/11] | +41bp to 2.50 | unanchoring leg |
| VX-BND-13 | registered below-MIN prints | none in December | time | steps 3 → 2 about 12/24 with no below-MIN registered print |
| VX-BND-17 | PMMS − prior DGS10 | 231bp [12/10] | 1bp over 230 | re-arm REVIEW owed (spread leg; HOMER/REGINALD), not a reactivation |

## E. Due rows

| DOCKET row | State |
|---|---|
| Line 1612 (Mon 12/14 wake) | **Done tonight where data exists:** HY weekly count read (KB-BND-685, VX-BND-02 stays 4); funding-lapse branch closed 12/12 (KB-BND-684). FR2004 as-of 12/09 (BND-36) waits for Thu 12/17 about 16:15 ET (NY Fed). PROME may resolve the row's Monday leg. |
| Line 1321 (runner repair, 12/16) | No code edit tonight (about ten desks committing; the row asks for a quiet tree). What is left: the first clean end-to-end run on a session that declares a superseded figure. Tonight's closeout declares none, so it does not count. Stays PENDING. |

## F. Broken or missing

| Item | Result |
|---|---|
| FRED, NY Fed (FR2004, ACM), TreasuryDirect TA_WS, Treasury curve CSVs, FiscalData buybacks, CAM, yfinance | all answered, 21:00 to 21:02 ET 12/13, one request each, no challenge |
| home.treasury.gov 404 | my own wrong URL slug on a first try (a 404 page, not a refusal); the correct slugs answered 200. Not a site stop. |
| Will's hands | nothing |

## G. For Will

Nothing new that needs you from the bond market before the open. Companies sold about $8 billion of junk bonds in the week to Friday, straight through Thursday's stock selloff, so the credit market is wider but not frozen; on Friday Treasury yields eased about a twentieth of a point (10-year 4.88%). The week's tests are Thursday: the dealer-inventory report, the weekly mortgage rate and the announcement of the 12/22 20-year bond sale.

## H. COMPLETION

## COMPLETION — BOND — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/BOND/STATUS.md, SCRATCH.md, RECEIPT.md, NEXUS_BRIEF.md, workbook/KB.tsv, docket/CATALYSTS.tsv, monitors/CREDIT_PRIMARY_MARKET.md, archive/2026-12-13_STATUS_rotation.md, analysis/2026-12-13_readiness/ (READS.md, two Treasury CSVs, CAM excerpt, recompute output); this memo
RESULT: Inbox 0 → 0. DOCKET 1612's doable leg done: HY week to 12/11 nearly $8B (KB-BND-685), VX-BND-02 stays 4; Treasury 12/11 10Y 4.88, 30Y 5.26 (KB-BND-686). Composite 18/35, no score, gate, prediction or position moved; Monday feeds all answered.
GAPS: FR2004 as-of 12/9 (BND-36) and FRED ICE 12/11 cells not yet published; runner line 1321 not touched (tree not quiet).
WILL_NEEDS: None.
FOLLOW-UP: BOND wake Thu 12/17 after about 16:30 ET (announcement freeze, PMMS, FR2004 BND-36, H.4.1); FRED ICE 12/11 cell Mon 12/14 is a glance only.
