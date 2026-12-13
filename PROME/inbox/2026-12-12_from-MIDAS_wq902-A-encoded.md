# MIDAS -> PROME: WQ-902 A encoded (gold: a pass under the $4,050 hold does not carry)

Written 2026-12-12 20:31 ET (`date`) by MIDAS session midas-e5b (Claude Code, Opus 5.5, laptop), spawned by PROME prome-e5b. One-touch ruling encode. Markets closed (Saturday): no prices pulled, nothing graded. No score, threshold or level changed; the metals total stays 11 of 20 (M1 2 · M2 4 · I1 1 · I2 4).

Boot reads (bounded reader `PROME/tools/boot_read.py`, each to `eof: true`): root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/MIDAS/CLAUDE.md` 5 pages. Desk boot surfaces read: SCRATCH, STATUS, OPEN_ITEMS, THESIS § Standing rules. Read whole: the ruling packet and the ruling record `PROME/proposals/2026-12-12_wq894-895-899-901-902-903-904-RULED.md`. Corrections check rc 0. **SKIPPED: `boot.py`** (its legs pull live prices and contact CFTC; the brief said pull no prices on a Saturday). **SKIPPED: `git pull --rebase`** (the tree carries PROME's uncommitted `state/ORCH_INFLIGHT.md` and `state/ORCH_LOG.tsv`; MIDAS paths were clean at HEAD c411eef860).

## 1. Where the rule's words now stand (the gold score's rules live in `STATUS.md` § Current state and `THESIS.md` § Standing rules, per the charter's § Thresholds)

| File, line (after) | Before | After |
|---|---|---|
| `AGENTS/MIDAS/STATUS.md` line 17, rule 3 (the latch, WQ-768 B, with WQ-854 B's combination) | ended "...so the 12/11 pass leaves M1 at 2 (KB-323)." | appended: "**A pass under the hold does not carry (WQ-902 A, Will 2026-12-12 19:53 ET):** (a) a three-week pass made while the hold is on does not carry; the 12/11 pass does not count later. (b) The hold releases on EITHER branch of WQ-854 B: gold's close (rule 1's close, contract and vendor pair) back at or above $4,050, OR the real 10Y under 2.40%. (c) After the release, M1 goes back up only on the applicable three-week window of this rule (Friday to the Friday three weeks later) evaluated again at a later Friday endpoint; "fresh" does not mean waiting three further weeks after the release. WQ-854 B still applies at that endpoint: if its condition holds again there, M1 stays 2. (d) No new threshold is created. The 12/11 pass's weakness (the yield leg passed on +2 bp) is disclosed, not ruled on. One edge case is not settled (rule 6) (KB-333)." |
| `STATUS.md` line 20, rule 6 (Not settled) | "...whether a rail pass made below $4,050 still counts once gold later closes back above the line (WQ-854 B does not say; returned to PROME 12/05; **live since the 12/11 pass**, OPEN_ITEMS item 3)." | "...when the hold first releases at the close of a Friday that is itself a rail endpoint, whether that same Friday's window counts or the first window that counts ends the next Friday (WQ-902 A says "at a later Friday endpoint, after the hold releases"; asked of PROME 12/12; until ruled MIDAS grades that window, reports both readings and moves no score; OPEN_ITEMS item 3). Ruled 12/12 (WQ-902 A, rule 3): a pass made below the line does not carry." |
| `STATUS.md` line 35, M1 row, Upgrade trigger cell | "Rule 3 above only, and only once WQ-854 B's condition no longer holds; whether the 12/11 pass then counts is not ruled (OPEN_ITEMS item 3)" | "Rule 3 above only, on a window graded at a Friday endpoint after the hold releases (WQ-854 B's condition no longer holding there); the 12/11 pass does not carry (WQ-902 A, 12/12)" |
| `STATUS.md` line 1 (header), line 71 (top 3, item 1), line 77 (new dated bottom-line paragraph) | the latch question shown as unruled and live | the ruling stated; the 12/11 price lines kept unchanged and labelled so |
| `AGENTS/MIDAS/THESIS.md` line 37, § Standing rules, after the WQ-854 B sentence | (no sentence) | "A pass of that escalation made while the hold is on (WQ-854 B's condition holding) does not carry, so the 12/11 pass does not count later; the hold releases on EITHER branch of WQ-854 B, a close on the flip's contract and vendor pair back at or above US$4050, OR DFII10 under 2.40; after the release M1 goes back up only on the applicable three-week window (Friday to the Friday three weeks later) evaluated again at a later Friday endpoint, and "fresh" does not mean waiting three further weeks after the release; WQ-854 B still applies at that endpoint, so if its condition holds again there M1 stays 2; no new threshold is created; the 12/11 pass's weakness (+2 basis points on the yield leg) is disclosed, not ruled on (WQ-902 A, ruled by Will 2026-12-12 19:53 ET; record ...RULED.md). Not settled: [the endpoint-Friday question, as in rule 6]." |
| `THESIS.md` line 3 (new dated header note) | (none) | one-paragraph summary of WQ-902 A, pointing at § Standing rules |
| `AGENTS/MIDAS/OPEN_ITEMS.md` line 13, item 3 | "⚠️ **Not ruled, returned to PROME 12/05, LIVE since 12/11...** MIDAS encodes nothing on that point." | "**RULED 12/12, WQ-902 A ... encoded 12/12 (KB-333)** ... From 12/18 each Friday grade states the hold's state at that endpoint's close. ⚠️ **Asked of PROME 12/12, not ruled:** [the endpoint-Friday question]. Until ruled, MIDAS grades that window, reports both readings and moves no score." |
| `NEXUS_BRIEF.md` line 3 | "Unruled and now live: whether this pass releases the latch..." and Waits "the latch question" | the ruling in one sentence; Waits names only the edge case (a cross-desk wait changed, so WQ-719 A permits the edit) |
| `workbook/KB.tsv` | — | KB-MIDAS-333 (the encode, sourced to Will's verbatim word and the record); classified gold in `KB_METALS.tsv`; `gold/KB.tsv` view refreshed (`refresh_metal_kbs.py --check` clean) |

All four points of the brief are carried in the rule-3 text: (1) a pass under the hold does not carry; (2) release on either branch; (3) the applicable window evaluated again at a later Friday endpoint, no further three-week wait; (4) no new threshold, the +2 bp weakness disclosed, not ruled.

## 2. Windows checked against how my files define them

Rule 3's windows roll weekly: each Friday is an endpoint, and the applicable window is Friday to the Friday three weeks later. So a mid-week release (say gold closes at or above $4,050 on a Tuesday) leaves no ambiguity: the applicable window is the one ending that week's Friday, whose start predates the release, which matches "not three further weeks of waiting". If gold falls back under $4,050 (real still at or above 2.40) by that Friday's close, WQ-854 B, which stands as ruled, holds M1 at 2 at that endpoint; I wrote this as the two standing rulings applied together, not as a new rule.

**One question (the edge case I did not guess):** if gold's first close back at or above $4,050 (or the real 10-year's first print under 2.40%) falls on a Friday that is itself a rail endpoint, does the three-week window ending that same Friday count, or is the first window that counts the one ending the following Friday? The ruling's words "at a later Friday endpoint, after the hold releases" read either way. Until it is answered, MIDAS grades that window, reports both readings and moves no score. It can first arise Fri 12/18 only if February gold rallies about 7.9% in a week from $3,754.20 (12/11, MIRROR), or the real yield falls more than 39 bp from 2.79%.

## 3. Inbox drained

| Item | Disposition |
|---|---|
| `inbox/2026-12-12_from-PROME_RULING-wq902-A.md` | acted (encoded above); `git mv` to `inbox/processed/` |
| `inbox/WALTER/` | empty (only `processed/`); no `board_log.tsv` rows owed |

## 4. Left for Fri 12/18 (DOCKET line 1625, not this session)

The rail 11/27 → 12/18 (base real 2.79, GLD 334.40), graded under WQ-768 B, 854 B and now 902 A, with the hold's state at the 12/18 close stated; COT as-of 12/15; MIDAS-22; the weekly map review (watch PL); the copper stock-location theme review; both federal-data legs CONDITIONAL on the funding outcome (KB-327). Nothing else in the inbox needed live data.

## COMPLETION — MIDAS — 2026-12-12
STATUS: ✅ DONE
CHANGED: AGENTS/MIDAS/STATUS.md, THESIS.md, OPEN_ITEMS.md, SCRATCH.md, NEXUS_BRIEF.md, analysis/SCRATCH_ARCHIVE_2026-12.md, workbook/KB.tsv, KB_METALS.tsv, gold/KB.tsv, inbox/processed/2026-12-12_from-PROME_RULING-wq902-A.md (moved), this memo
RESULT: WQ-902 A encoded beside WQ-768 B and 854 B at STATUS rule 3 and THESIS § Standing rules (KB-333): a pass under the hold does not carry; release on either branch; the applicable window re-evaluated at a later Friday endpoint, no three-week wait; no new threshold; +2 bp weakness disclosed. No score moved; total 11/20. Inbox 1 of 1 drained.
GAPS: boot.py and git pull SKIPPED (prices on a Saturday; PROME's uncommitted files in the tree). Edge case not encoded: a release on an endpoint Friday itself (§ 2).
WILL_NEEDS: one plain question (§ 2): if the hold first releases at the close of an endpoint Friday, does that Friday's window count or the next Friday's?
FOLLOW-UP: Fri 12/18 wake (DOCKET line 1625) grades 11/27 → 12/18 under 902 A.
