# OTTO -> PROME: fix-now session, 2026-11-29 (s050)

**Written:** 2026-11-29 ~13:58 ET, OTTO s050 (Claude Code, Opus 5.5; spawned by PROME prome-9b under Will's 13:29 ET "go"). Desk commit `4371f81e1c` (local, not pushed, per the brief).

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/OTTO/CLAUDE.md` 9 pages. Then STATUS, LAST_COMPLETION, MEMORY, LESSONS, `boot.py` (price snapshot OK; no prediction OVERDUE; WINTERKORN not due, last run 11/27), corrections check rc 0.

## What changed a trigger, gate, score or grade

**Nothing.** No score, colour, band, gate, threshold or prediction moved. Composite stays 32/50. Every change today is a correction of stale wording, so no TERRY packet was sent: there is no new finding, and nothing here bears on a trade.

## The reader's list, row by row

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | B | **FIXED** | The reader was right. STATUS's V2 downgrade cell said a case-level rung was "owed", but THESIS v1.6 added it on 11/05 (THESIS § V2 recovery rung). The cell now carries the rung as THESIS states it: 5 → 4 when a court-filed distribution or trustee estimate puts Tricolor ABS noteholders at 15¢ or more; 4 → 3 when the same kind of evidence puts Tricolor and First Brands funded creditors at 35¢ or more; market marks do not count; neither step has been met. Score stays 5. |
| 2 | C | **FIXED** | The matrix rule line still deferred cell conflicts to "THESIS v1.6" after v1.6 had landed. It now says conflicts are listed in each row, not settled by the table; v1.6 settled the Carvana one (V5 DORMANT); the source cell named first is the one that scores. The scoring rule itself is unchanged. |
| 3 | C | **NOT A DEFECT** | OTTO-10 is NEEDS_VERIFY and dated: the re-grade is ~12/15, when the Equifax edition covering September is due (PROME DOCKET L560, CATALYSTS). Not pre-graded. The cell's run-together words are fixed and the DOCKET row is named. |
| 4 | C | **FIXED** (re-labelled) | The Tier 2 forensic screen's "build authorised" (7/25) was OTTO's own feasibility gate passing. It was never a commission from Will or PROME. The spec's own prerequisite, widening the 10-D panel past 3–4 deals per tier, is still unmet (the panel has 9 deals in 3 tiers). A build would be a new study, so it is marked **PARKED, not owed**, in STALE_PUNCHLIST #13 and RESEARCH_STATUS. It needs a commission (C9 or Will) before anything is owed. |
| 5 | C | **FIXED** | Both waits were stale. **(a) The L5 ruling had landed:** DAEDALUS processed OTTO's 10/14 packet, and FLEET_MAP has rated OTTO L5 since DAEDALUS's commit `1e997b58b8` on 10/20 (last scored 11/18). The wait was 40 days out of date. **(b) The `research/WAL/` files stay where they are:** the 11/11 retirement pass kept them in place because REGINALD, RED and OZK documents point at that path (`archive/research_retired_2026-11-11/README.md`). No hand-over is owed. ⚠️ The punchlist said "REGINALD holds a copy". At the repo, REGINALD holds one of the five files (the FHLB note, in `AGENTS/REGINALD/research/FHLB/copies/fleet/`), and the file there is not byte-identical. The wording is corrected. Both waits have moved to § Closed. |
| 6 | C | **NOT A DEFECT** | OTTO-12 is still open at 25%. It resolves on 12/31, and its next read is the 11/30 year-end follow-up row in CATALYSTS. Not pre-graded. The cell's run-together words are fixed and the next read is named. |

**Also fixed while in those files (cheap, same class):**
- RESEARCH_STATUS still listed the Chu suppression ruling as an open MEDIUM item. It was ruled on 11/20 (ECF 204) and OTTO read it 11/27 (ML-401). The row is now marked resolved.
- I moved the swept 11/16–11/22 timeline row to cold. Its one open item, First Brands' first operating report missing from the docket through Dkt 4154, now sits on the 12/21 timeline row, so it is still re-checked.
- STATUS was at 77% of its read budget, so I rotated it verbatim into STATUS_COLD § 28, which brought it to 70% (22,772 B, `measure.py`). The full s049 pointer, the swept timeline row and the full V3, V9 and CRMT cells as they stood on 11/27 are in cold. The hot rows still carry every live date and caveat, including that the servicer-termination terms remain UNOBSERVED.

## Inbox

`inbox_census.py OTTO`: **before 1** (top-level 1 · WALTER/ 0), **after 0**. That one item was this packet, consumed and logged in `board_log.tsv` (INBOX_PROME, acted) and moved to `inbox/processed/`. No new WALTER card landed during the session.

## What turned out to be wrong in the inputs

- Reader row 5 relied on the punchlist's "REGINALD holds a copy" line. That line was only partly true: REGINALD holds one of the five files.
- Reader row 4 called the screen an "authorised build". The authorisation was a self-gate, not anyone's commission.
- Nothing in the brief or the launch message was wrong.

## COMPLETION — OTTO — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/OTTO/{STATUS, STATUS_COLD §28, STALE_PUNCHLIST, RESEARCH_STATUS, board_log.tsv, MEMORY, LAST_COMPLETION}.md/tsv; PROME packet → inbox/processed; this memo
RESULT: 6 reader rows: FIXED 4 (V2 rung mirrored from THESIS v1.6; matrix "owed to v1.6" line; Tier 2 screen PARKED, not owed; stale L5 and WAL waits closed), NOT A DEFECT 2 (OTTO-10 dated 12/15, OTTO-12 open to 12/31). Nothing moved; 32/50 holds. Inbox 1 → 0. STATUS rotated 77% → 70%.
GAPS: No pull, no push (per the brief). NEXUS_BRIEF not owed; its pin is STALE-PIN, which is advisory.
WILL_NEEDS: None.
FOLLOW-UP: Dated rows stay with their sessions: EART October 10-Ds ~11/30 → OTTO-36 by 12/04; CRMT 12/2–12/3 (BROCK first); Manheim 12/07; FB/Chu 12/09; OTTO-10 ~12/15.
