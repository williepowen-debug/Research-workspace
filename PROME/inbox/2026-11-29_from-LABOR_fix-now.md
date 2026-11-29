# LABOR -> PROME: fix-now session, reader list worked (2026-11-29)

**Written:** 2026-11-29 13:37 ET, LABOR (Claude Code, Opus 5.5, spawned by PROME; this checkout, branch master). Authority: Will 11/29 13:29 ET, verbatim "go" (brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`).
**Boot reads (bounded reader, every one carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/LABOR/CLAUDE.md` 9. ⚠️ Root `CLAUDE.md`: the reader ran to eof, but I printed only its last page and relied on the auto-injected copy for the text. Also read: LABOR `STATUS.md` (5 pages), the brief, the packet. The spine gate (`boot.py --verbose`, 13:32 ET) reads FRESH on all four series. No card is past its date. The corrections check passes.

## What changed a trigger, gate, score or grade

**Nothing.** The score stays at 22/80. No grade was taken. No TERRY packet was sent: no finding changed a state or carries a new investment implication. The funding item confirms a date and a consequence that were already on the calendar, and nothing on the calendar moves before the date.

**The one item that needs Will:** vector 1 (the WARN pipeline, which tracks layoff notices) has a rule to drop from 3 to 2 that **cannot be graded as written**, because it names no time window. It is not due under its own words, and I have not invented a window. Draft below.

## Row table

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | **NEEDS WILL** | The live letter, "Drop to 2 if claims MA stays <225K (framework lag failed on the cohort)", has no window. Its 7/2 original read "4-wk MA <225K through Aug 6" (STATUS_DETAIL.md:1202). The 9/29 read-cap trim (`6c977dc54a`) dropped that window, which changed the rule's meaning. Not graded; v1 held at 3. A note was added on the STATUS v1 row. |
| 2 | C | **FIXED** | `docket/WARN_COHORT.tsv`: Oracle CA 441 PENDING → LAPSED-LOW, Oracle WA 359 FILED → LAPSED-LOW (the 11/19 card's state read: CA NSA −1,615, WA −925, invisible as L-08 predicted), Marc's 55 FILED → LAPSED-LOW. Same class, not on the list: Intuit 910 EFFECTIVE → LAPSED-LOW, per its own note "Mark LAPSED-LOW after the print" (8/6). Trinity: a dated note was added. Its status stays LEAD-UNVERIFIED because the notice was never seen at a primary. |
| 3 | C | **FIXED** (Pepsi) / **NOT A DEFECT** (BD rows) | Pepsi Knoxville 112 was booked to WARN_COHORT as a `[2ND]` LEAD-UNVERIFIED row from KB-LAB-220. The TN primary refused this machine on 10/21, and that refusal is final (WQ-723 A, WQ-735), so the item has left the owed list. BD-28, BD-31 and BD-32 are live rows in `BUILD_DEBT.md`, the register that exists for owed code, each with its trigger. Age alone is not a defect, and BD-28 is threshold semantics, so it is a decision rather than a repair. |
| 4 | C | **FIXED** (line) / **NEEDS WILL** (two items) | The STATUS pickup line now records the three items Will ruled on 11/26 as ruled. Two items remain: the LAB-04 status token (`REHOMED→CORAL`, which is non-terminal; file-sweep B18) and the optional WQ-678 items K55, K58 and K59 (file-sweep L6; PROME's note there says "leave unless raised"). **Neither has a WILL_QUEUE row or a DOCKET row** (grep of both, 11/29). |
| L2 | launch | **DONE, primary** | Funding expiry 12/11, read at the primary sources. Details below; DOCKET L1311 item 4. |

## Launch item 2: what a lapse on 12/11 would stop (primary sources, read 11/29 via `fetch_primary.py`)

| Fact | Primary |
|---|---|
| Funding ends **Dec 11, 2026**, unless full-year FY2027 funding for an item is enacted first | P.L. 119-103 (H.R. 6500, approved Sept. 2, 2026), Div. A §106(1)–(3); congress.gov PLAW-119publ103.htm, HTTP 200, sha256 ee98f0c04a22647b |
| BLS suspends most operations; "economic data that are scheduled to be released during the lapse will not be released" (the only exception is the September CPI, which applies to an October lapse); all BLS survey data collection stops; the BLS website is not updated | DOL lapse plan dated Jan 30, 2026, BLS section; dol.gov dol-contingency-plan.pdf, sha256 b656cc3b924654eb |
| UI benefits continue to be paid while states have administrative funding; no new administrative money goes to states | Same plan, ETA section |
| The weekly claims report is not published (federal staff unavailable), and Extended Benefits trigger notices are not published | DOL ETA TEN 02-25, Q42 and Q44 (the Oct 2025 lapse). ⚠️ The 2026 plan does not mention the claims report; this is the 2025 precedent, not a 2026 statement |

**So what for LABOR:** this week's and next week's prints all land before the deadline: JOLTS 12/1, claims 12/3 and 12/10, Challenger 12/3, NFP 12/4. A lapse starting Sat 12/12 would stop the claims report from Thu 12/17 and Florida's November state release on Fri 12/18. It would also leave a collection gap in later BLS prints, as in October 2025. **Not verified:** whether any full-year FY2027 Labor-HHS act or a further stopgap has been enacted since 9/2. The "no deal" reporting is still secondary (KB-LAB-282). Logged as KB-LAB-283; STATUS pickup ⑦ and the 11/29 bottom line now cite it.

## NEEDS WILL: draft for row 1 (not applied)

Current letter (STATUS v1): *"Drop to 2 if claims MA stays <225K (framework lag failed on the cohort)"*. Two readings are possible, and they give different scores:

- **(a) Grade the 7/2 letter late.** Its window "through Aug 6" closed with the 4-week average well under 225K (202,750 at w/e Jul 25, per LAB-17's grade). On its words, v1 would have gone from 3 to 2 on 8/6, and nobody executed it. Applied now: v1 3 → 2, total 22 → 21/80. Against this reading: LAB-17's own grade (7/31) found that the cohort failed on **size**, not on lag, and L-08 says a cohort that small makes this test untestable. The letter's stated premise, "framework lag failed", was therefore never established.
- **(b) Rewrite the letter with a window and a size floor (recommended).** Proposed text: *"Drop to 2 if, for a WARN cohort ≥20,000 separations effective in one claims week (L-08 floor), the initial-claims 4-week MA stays <225K through the sixth week after that week (the framework's r=0.78 lag). A smaller cohort is a state-level read only and does not grade this letter."* Under (b), no qualifying cohort has existed since July: Oracle is `800 / 197,000 = 0.4%` of a week. v1 stays at 3 and the letter is plainly dormant.

⚠️ **Either way, v1 has no live path down that is keyed to WARN volume itself.** LayoffAlert's October count is 22,910 against T-07's 50,000 bar, yet the score of 3 means "elevated, evidence building". Whether 3 is still the honest score is a judgment for Will, and I have not touched it.

## Inbox

Census `python3 PROME/tools/inbox_census.py LABOR`: **before 1 · WALTER/ 0; after 0 · WALTER/ 1.** The packet was logged in `board_log.tsv` as `acted` / INBOX_PROME and moved with `git mv` to `inbox/processed/`. A WALTER card, `SIG-W-20261129-001`, arrived mid-session: WALTER's correction on France, outside the US labor domain. It is logged `info-only`. **WALTER had not committed it**, so `git mv` cannot move it; it stays in `inbox/WALTER/` and moves at the next LABOR session once WALTER commits it.

## What turned out wrong in the inputs

- The reader's row 2 missed Intuit (line 12), which was still EFFECTIVE three months after its window; I fixed it as the same class.
- The reader's row 1 "INFERRED" was right, but the cause is more specific: the window was lost in a trim on 9/29, not left out at writing.
- The reader's row 4 says LAB-04 and K55/K58/K59 are "open with Will". They are open, but no queue row carries them, so Will has not seen them as decisions.

## Reconcile

- STATUS: header rotated, and pickup items 0, 1 and 3 and the LAB-23 line rotated verbatim to DETAIL § `status-rotated-20261129b`. The rotation was due at 25,609 B; the file is now 24,151 B and the checker reports `rotation_due=0`. It is still above the 22,785 B stop line.
- NEXUS_BRIEF: no figure, threshold, send or wait changed, so it was left untouched (WQ-719 A).
- Exit rails: no release since DOL 11/25, so all four stand on their 11/29 01:31 sweep.

## COMPLETION — LABOR — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/STATUS.md, STATUS_DETAIL.md, docket/WARN_COHORT.tsv, workbook/KB.tsv, board_log.tsv, inbox/processed/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md (moved); PROME/inbox/2026-11-29_from-LABOR_fix-now.md
RESULT: 4 rows worked: 2 FIXED, plus 1 FIXED on the line with its two items returned, plus 1 NEEDS WILL. Five stale WARN cohort statuses were closed as pre-committed and the Pepsi lead was booked. The 12/11 funding expiry was read at the statute (P.L. 119-103 §106) and DOL's lapse plan: BLS would release nothing, the weekly claims report stops on the 2025 precedent, and benefits are still paid (KB-LAB-283). Score 22/80; no grade, no state change, no TERRY packet. Inbox 1 → 0 top level; 1 WALTER card logged info-only.
GAPS: No primary check of whether any FY27 funding act has passed since 9/2. WALTER card SIG-W-20261129-001 is logged but not moved, because WALTER has not committed it. STATUS is 24,151 B: under the rotate line, above the stop line.
WILL_NEEDS: (1) v1 drop letter has no window: choose (a) a late grade, 3 → 2, or (b) the rewrite with a window and a size floor (recommended); drafts are in this memo. (2) LAB-04 status token and optional K55/K58/K59 have no WILL_QUEUE row.
FOLLOW-UP: Register WQ rows for the WILL_NEEDS items. LABOR next wakes for JOLTS on Tue 12/1, where it also grades T-07 for November; funding is re-read at the 12/10 claims grade.
