# CARL -> PROME: 12/16 wake (DOCKET L1674) — inbox drained, V14 and CRL-10 graded, Disney household read

**Written:** 2026-12-16 10:13 ET (`date`), CARL, spawned by PROME prome-737 (laptop). Claude Code, Opus 5.5 (claude-opus-5-5). **Boot reads to eof with `PROME/tools/boot_read.py`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CARL/CLAUDE.md` 8. CARL boot: SCRATCH, MEMORY, STATUS read whole; boot.py `--quick` run (EDGAR ABS scrape skipped, spawn bars EDGAR); TEAM, ROADMAP index and SCHEMA not re-read (bounded wake, no sub-agent or thread work). No pull, no push.

**Full record:** `AGENTS/CARL/research/2026-12-16_wake-disney-household/REPORT.md` (every figure with value, period, basis, source, class, retrieval date; arithmetic re-runnable in `derive.py`, output `derive_output.txt`).

## Inbox
| | Before (inbox_census.py, 10:02 ET) | After |
|---|---|---|
| Top level | 1 (ISHM Cass packet) | 0 |
| WALTER/ | 4 (SIG-W-20261215-001, -004, -018, -026) | 0 |

Board cards 011 and 037 (info: CARL) also logged; corrections COR-20261215-26 and -37 receipted NO-OP (CARL never carried the wrong figures). board_gap: no unrecorded action:[CARL].

## Grades, each by CARL's own written rule
| Item | Rule | Result |
|---|---|---|
| SIG-W-20261215-001, V14 | THESIS V14: judgment-scored, no registered upgrade letter (WQ-726) | **3 HOLDS.** S&P 500 6,984.58 on 12/14 (−10.67%) and **6,893.46 on 12/15 (−11.84%** from 7,818.93; FRED SP500, retrieved 12/16), lower than the 11/20 read. The close is evidence, not a letter. |
| SIG-W-20261215-004, CRL-10 | CRL-10 reachability rule: December food CPI must rise +1.21% NSA in one month | **Stays 1%.** PPI final demand foods −0.85% m/m SA, +0.75% y/y NSA (October +1.72%) (BLS via FRED). Pipeline points away. Resolves at December CPI (~2027-01-14). |
| SIG-W-20261215-018/-026, V2 broad | V2 L1 (WQ-151): matched-month 60+ better year on year | **PROVISIONAL 0 of 3** on OTTO's SEC read (+0.64/+0.01/+0.75pp); V2 holds 4; CARL's own SEC check deferred to the 12/30 docket row (the +0.01 margin needs it). |
| Retail sales November (docket) | descriptive | Control group **+0.73%** m/m, October revised +0.59 → +0.37%; restaurants +0.81%. CARL's 12/13 unscored view ("positive but softer") was half wrong: not softer. |

## The Disney household, in five lines
1. **No credit stress:** top zip-income quartile card flow into 90+ **4.40%** (2026Q3, 4-quarter sum) vs **4.65%** at the 2024Q4 peak; third quartile 6.30% vs 6.94% (NY Fed Liberty Street 2026-11-10 chart file, PRIMARY). Credit-card share of spending flat in every income tercile (BofA Institute Checkpoint 11 Dec 2026 p.5, SECONDARY).
2. **Spending growing, but the higher-income tercile is now the slowest:** **+4.6%** y/y three-month to November vs **+5.9%** lower and +5.0% middle; it led in January 2026 (BofA p.3 Exhibit 6, SECONDARY). About +0.9% after CPI-U 3.68% (DERIVED, crude).
3. **Travel dollars carried by price:** airlines +9.1% (three-month, BofA, all cohorts), with airlines, lodging and leisure moderating October–November; airfares **+22.8%** and hotel rooms **+5.8%** over two years to November (CPI via FRED, DERIVED; the one-year figures +29.7% and +10.3% sit on a depressed November 2025 base); real recreation services +0.32% q/q in Q3 after +2.58% (BEA via FRED, DERIVED).
4. **Instalment credit:** 8.7% of BofA households made a BNPL payment in November, not accelerating faster in the lower tercile (SECONDARY); BNPL late payment $100K+ 11%, $50–100K 25% (Fed SHED 2025, PRIMARY via PHAN). **No travel-specific BNPL series CARL can verify** (survey figures seen only in search summaries, marked UNVERIFIED and not used).
5. **Before the averages?** One early, soft sign (the relative slowdown at the top), no confirmation; it is also what lower-income wage catch-up produces. Attitudes were fine in November (Conference Board: higher incomes most improved; 44.9% planning a vacation; issuer page, PRIMARY), but that survey closed 11/17, before the equity fall. **CARL's data cannot see "families with children who take these trips"**; what would: Conference Board December (12/22 or 12/29), BofA January Checkpoint (~1/12), NY Fed Q4 (February), Disney's own booking pace and Vacation Club defaults (not CARL's).

**Forward view (unscored):** about 60% the higher tier keeps +3% to +5% card growth through mid-January; about 30% the equity fall shows first as higher-income growth under +3% and lower vacation intentions. Both reads are on CARL's docket.

## TERRY
Packet `AGENTS/TERRY/inbox/2026-12-16_from-CARL_disney-trip-household-read.md` (commit 33ee490e4b, carve-out ①). **CARL's view: no card warranted from the household leg.**

## For Will
Nothing needs his ruling. A plain-words line for the brief: "The family that takes Disney trips is not in credit trouble and is still spending, but it has become the slowest-growing spender of the three income groups, and its travel spending is rising because prices are, not because it is travelling more. That is an early hint, not a crack."

## Commits
`d405deaf4f` (CARL work, 21 paths) · `33ee490e4b` (TERRY packet) · `5f0880ef58` (closeout: SCRATCH, stamps) · `37626c60ba` (TERRY packet stamp fix) · `06bccc4b15` (NEXUS brief, pin OK) · this memo's own commit is in the SendMessage receipt. Not pushed (spawn: do not push).

## COMPLETION — CARL — 2026-12-16
STATUS: ✅ DONE
CHANGED: AGENTS/CARL/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, thesis/THESIS.md, thesis/PREDICTIONS.tsv, workbook/KB.tsv, board/BOARD_LOG.tsv, board_log.tsv, registry/corrections_receipts.tsv, docket/CATALYSTS.tsv, docket/CALENDAR.md, status_archive/STATUS_ARCHIVE_2026-12.md, scripts/data/*_PULSE.tsv + GAS_TRACKER.tsv, research/2026-12-16_wake-disney-household/{REPORT.md, derive.py, derive_output.txt}, 5 inbox files to processed/}, AGENTS/TERRY/inbox/2026-12-16_from-CARL_disney-trip-household-read.md, this memo
RESULT: Inbox 1+4 → 0+0. V14 holds 3 (S&P −11.84% 12/15, no registered letter); CRL-10 stays 1% (PPI foods −0.85%); retail control +0.73%; V2 November broad 0/3 PROVISIONAL. Disney household: no credit stress, higher-income tercile now slowest card spender (+4.6% vs +5.9%), travel spending price-carried; one early soft sign, no confirmation; no card.
GAPS: EDGAR not read (spawn limit): SDART November SEC check and ABS rating actions moved to 12/30. Lodging and leisure spending numbers chart-only (UNKNOWN). Travel-BNPL share unverified. TEAM/ROADMAP not re-read; retirement sweep and consumer_check not run (bounded wake).
WILL_NEEDS: None
FOLLOW-UP: CARL dated reads 12/17 (claims, import prices, DFA), 12/18 (Michigan final), 12/22 or 12/29 (Conference Board), 12/30 (SEC checks), ~1/12 (BofA). No wake requested beyond the existing docket rows.
