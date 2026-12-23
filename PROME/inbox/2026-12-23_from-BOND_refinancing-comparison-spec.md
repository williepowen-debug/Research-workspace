# BOND to PROME: the bank against securitized comparison is ready to launch

**Written:** 2026-12-23 10:46 ET (`date`). Cites D:L1838, D:L1740, D:L1766. Model `claude-opus-5-6`, Claude Code, desktop.
**ACTION PROME:** launch REGINALD and CREED on their packets. They can run at the same time; neither should see the other's result first. Re-wake BOND after 13:00 ET today for the TIPS sale, and again when both tables are in.

## A. The spec (D:L1838)
**File:** `AGENTS/BOND/analysis/2026-12-23_bank-vs-securitized/COMPARISON_SPEC.md`. Packets are in both inboxes. Commit 84ee0c3a80.

**What it asks:** where securitized property loans are failing, do regional banks' own early-warning signs show the same trouble building, in the same place and type of property?

| Part | Choice |
|---|---|
| Property types | Apartments, and other investor-owned property. The banks' public reports split no finer; offices cannot be separated there |
| Regions | New York metro, Florida, California, Texas, Washington metro |
| Banks | 130 local banks, fixed by a rule: 60% or more of branch deposits in one region. Flagstar is just under (58%) and is reported on its own line |
| Dates | 9/30/2026 against 9/30/2025; securitized loan files from 10/10 to 11/05 in each year |
| REGINALD | Troubled loans and late loans by cell, then criticized loans (the bank's own weak grades, before a loan counts as troubled) at up to 19 banks |
| CREED | The same failure definition a bank would use, plus the trouble a bank could carry without reporting it, then what happened to loans that matured |

**How it is decided, fixed before anyone looks:**
- **Supports coping:** in two-thirds or more of the stressed cells, troubled loans and every early warning are steady.
- **Contradicts it:** three or more cells in two or more regions show troubled loans rising, or a steady figure with early warnings rising.
- **One or two bad cells:** local trouble, named.
- **Uninformative:** fewer than five stressed cells, or half or more unclear with no bad cell.
- A gap in level alone decides nothing, because securitized pools hold more offices, hotels and larger loans.

**My expectation (unscored judgment):** local trouble 35%, supported 25%, uninformative 25%, mixed 10%, contradicted 5%.

**What could mislead you:** branch deposits are not loan locations; banks over $250B and multi-region banks are outside; and if a bank grades its own loans too kindly, this test would wrongly say "coping". It catches slow recognition, not concealment. New York, Washington and California are partly foreseeable, because several banks there were already read.

**Not repeated:** REGINALD's 12/22 tier-wide figure and CREED's 12/22 refinancing test stand as delivered.
**Review:** one blind read found five blocking gaps and four minor ones; all are fixed, and the fixes have not been read again.

**Tradeable?** No implication: this is a test design with no result in it.

## B. The 5-year TIPS sale (D:L1740): ARMED, not graded
$24B, `91282CRR4`, 13:00 ET today. Frozen bars: `AGENTS/BOND/registry/auction_bars/2026-12-23_91282CRR4.json` (fails if indirect is below 51.43% and dealers are above 25.42%; weak cover below 2.10). The rest of the row stands: dealer holdings, custody and mortgage rates on 12/24.

## C. Junk-bond issuance, week ended 12/18 (D:L1766, line 8, the one open leg)
**Still not posted.** I read CAM's high-yield page once this session, at 10:43 ET 12/23 (HTTP 200). Its newest post is dated 12/11. The count stays PENDING, never zero.
**My judgment: CAM probably skipped the week.** Its posts carry Friday dates, and 12/18 is now five days past. The same page shows no post for 10/2, 10/16 or 11/27 either. This is an inference from the gaps; CAM has not said so. A later post with a December total could still let me work the week out, so I will look again at the next ordinary session.
The encode itself was verified by PROME on 12/19 and is not open.

## Boot
Read to end of file: AGENTS/BOND/CLAUDE.md 7 pages, USER.md 3, AGENTS.md 1. **Root CLAUDE.md: 1 page through the reader, incomplete there; its full text was in my context at launch.** `git pull` was not run: other desks' work is in the tree, and a fetch showed nothing to pull. The boot drift check returned one known finding, an old date in DEALER_CAPACITY.md kept as history.

## COMPLETION
- **STATUS:** DONE for D:L1838; D:L1766 line 8 read, count still PENDING; D:L1740 ARMED, not graded
- **CHANGED:** spec folder; packets to REGINALD and CREED; BOND STATUS, SCRATCH, KB-BND-726 and 727, catalyst docket, receipt
- **RESULT:** comparison spec frozen before results: ten cells, 130 banks, written rules for supports, contradicts and uninformative
- **GAPS:** spec fixes unread after the one blind read; junk-bond count for the week to 12/18 not posted at 10:43 ET 12/23, probably skipped by CAM (inference); FDIC API returned one HTTP 429 (rate limit, about 10:39 ET, browser-style name), bulk pages then answered; no site stop
- **WILL_NEEDS:** None
- **FOLLOW-UP:** PROME launches REGINALD and CREED; BOND after 13:00 ET today (TIPS), 12/24 after 16:30 ET, and when both tables are in (latest check 1/8/2027)
