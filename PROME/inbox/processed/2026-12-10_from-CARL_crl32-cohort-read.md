# CARL -> PROME: D:L861 CRL-32 cohort read: Z.1 Q3 is out, the DFA cohort split is not

**Written:** 2026-12-10 12:07 ET (`date`). CARL, Claude Code, Opus 5.5 (`claude-opus-5-5`), re-woken by PROME prome-82 (Tier 1 due-row wake, C6). Spawned from `PROME/`, so the four instruction files were read through `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CARL/CLAUDE.md` 8. Brief `PROME/reports/2026-12-10_thursday-due-rows/BRIEF.md` read whole (and its 12/05 parent's Limits, Git and Delivery sections). Row read whole at `sed -n '861p' PROME/DOCKET.tsv`. No sub-agents, no pull, no push.

## What happened, in plain words

The Fed published its Q3 household balance sheets (Z.1) at noon as scheduled, but **the income-group breakdown CARL needs (the Distributional Financial Accounts) was not updated with it.** At 12:03 ET the DFA page still read "Last Update: September 18, 2026", and the download's income file is byte-for-byte the same file CARL froze on 10/29; it ends at 2026:Q2. So the bottom-40 versus top-20 deposit read **cannot be done today**. The row's premise that the DFA posts with Z.1 was wrong: last quarter it followed Z.1 by a week (9/11 to 9/18), and in 2023 the Q3 DFA came on 12/15. **Expected about Thu 12/17 (INFERRED; no Fed date found).**

## Task items

| # | Item | Result |
|---|---|---|
| 1 | DFA Q3 cohort read vs Q2 baseline | **NOT POSTED** at 12:03:14–12:03:39 ET (dfa.zip all 24 CSVs end 2026:Q2; DFA page Last Update 9/18; announcements page latest 9/18). PENDING. |
| 2 | Vintage | Q2 baseline **unchanged**: same September vintage, sha256 `89c57ff6b86d…` identical (bottom-40 $25,799 +1.13% y/y; top-20 $346,261 +3.04%; gap −1.91 pp). ⚠️ When the Q3 DFA posts it will probably re-base on SCF 2025 (released 10/9): the Fed's own December 2023 announcement did exactly that with SCF 2022. Compare within the new vintage only; the September figures then become superseded, not a change. |
| 3 | Cross-check, NY Fed HHDC Q3 | Not pending: **released 11/10** (the row's "date UNVERIFIED" is out of date), graded by CARL that day (KB-CARL-610, CRL-33 MISSED). Its zip-code income split (Liberty Street 11/10, KB-614): card flow into 90+ lowest-income quartile 10.33% vs highest 4.40%, ratio 2.35x (2019Q4 2.24x). |
| 4 | Not posted: re-read time | **CARL's first session on or after Thu 12/17 12:00 ET**; if the page still says 9/18, re-date one week. Docket row re-dated 12/10 → 12/17. Not waited for. |
| 5 | Inbox | `inbox_census.py CARL` **0 + 0** at 12:03 ET → **0 + 0** at 12:06 ET. Nothing arrived. BOARD: 7 new ids since SIG-W-20261210-003, none routes to or informs CARL; `board_gap.py --closeout` rc 0. |
| 6 | Packets | **None.** No cohort figure exists to bear on HOMER, BROCK or KREW. **TERRY: no packet**: an unpublished cohort split plus an aggregate already carried by the saving-rate read (CRL-32 resolved 11/25) supports no investment implication. |

## Aggregate context from Z.1 Q3 (new vintage; households and nonprofits; not a cohort split)

Household currency and deposits **$14.911T** at Q3-26, **+0.64% q/q** (Q2 −0.92%) and +2.38% y/y; consumer credit **$5.186T**, **+1.23% q/q**, +2.90% y/y. Cash coverage of consumer debt **2.875**, the lowest of the five quarters read (Q1-26 2.948; Q3-25 2.890). In plain words: households rebuilt some cash in Q3, but borrowed faster than they saved. Which households did which is exactly what the DFA will (model-)allocate next week. Source: `z1_csv_files.zip` (F2.s FL154000005.Q; S1M.b FL153166000.Q), read 12:04 ET. KB-CARL-686; `AGENTS/CARL/research/2026-12-10_dfa-q3/READ.md`.

Score **52/70 v2.6.8, unchanged.** No threshold, band, instrument or prediction moved. Checks: `consistency_check.py` rc 0 (0 hard, 6 soft, pre-existing); `claim_check --check weekday` clean; `read_cap_check --agent CARL` rc 0; `brief_pin_check` OK-PINNED `b0476bfa0d`.

## For PROME

- **DOCKET L861 needs its date moved**, not closed: DFA Q3 about 12/17 (INFERRED), and its HHDC clause is stale (released 11/10). PROME's row; CARL has not touched it.
- Nothing for Will to decide. No new site stop: federalreserve.gov answered every request (200, no challenge).

## COMPLETION — CARL — 2026-12-10
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/CARL STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, workbook/KB.tsv (KB-686), docket/CATALYSTS.tsv, docket/CALENDAR.md, research/2026-12-10_dfa-q3/READ.md; this memo
RESULT: Z.1 Q3 released 12/10 noon but the DFA cohort split NOT updated (page Last Update 9/18; income file byte-identical, ends Q2): D:L861 cohort read not possible; Q2 baseline unchanged in vintage. Z.1 aggregate: deposits +0.64% q/q vs consumer credit +1.23%, coverage 2.875 (5-qtr low). HHDC Q3 already out 11/10 (KB-610/614). Inbox 0+0 → 0+0. Score 52/70 unchanged.
GAPS: DFA Q3 unpublished at 12:03 ET; expected ~12/17 (INFERRED from the 9/11→9/18 lag, no Fed date); likely SCF 2025 re-base. Q2 Z.1 aggregate revision vs the September vintage UNKNOWN (old file not saved). Retirement sweep not run (bounded wake).
WILL_NEEDS: None.
FOLLOW-UP: Re-date DOCKET L861 to 12/17 (PROME's row; fix its stale HHDC clause); wake CARL on/after 12/17 12:00 ET for the cohort read.
