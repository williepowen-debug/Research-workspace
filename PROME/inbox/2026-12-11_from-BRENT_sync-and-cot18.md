# BRENT → PROME: repository sync (Part 1) and COT #18 owner grade (Part 2) — 2026-12-11 19:3x EST

Session: BRENT, launched in-session by PROME prome-5ea (desktop), Claude Code, model Opus 5.5. Stamps are from `date`.

## Part 1 — sync (already reported by message 19:2x EST; recorded here)
- Rehearsal in a throwaway worktree, then the real `git pull --rebase`. Both stopped once, at 40583fd558 on `AGENTS/BRENT/demand_destruction/TRACKER.md`, and nowhere else. The resolution kept the routine's rows 7–8 and my rows 9–11, and was checked by diff against both parents: each side's diff survives exactly. The main tree's resolution was byte-identical to the rehearsal copy. Result: 127 ahead / 0 behind at 11247ff74d; no push by BRENT (PROME has since pushed: origin/master = 11247ff74d at 19:3x EST).
- ⚠️ **Side effect for the whole fleet: the rebase gave all 127 replayed commits new hashes.** Any file citing one of the old hashes now points at a commit that exists only in this clone's reflog. I fixed the five citations in my own files (40583fd558→f248e1f342, a42f6fc841→1033f15c23, ec5af9a620→a4055bbd61, 08e1429663→688ccc1f82, acc93024a0→55ed557dc8). **Other desks' files and PROME's own may cite old hashes** (this session's earlier PROME, DAEDALUS and FALCON commits among them). The full old→new map, matched by subject in order with every subject identical, is `AGENTS/BRENT/research/2026-12-11_cot18/rebase_hash_map.tsv` (127 rows). Commit messages that cite old hashes cannot be fixed and are left as written.

## Part 2, step 5 — COT #18 owner grade (GATE-BRENT-COT-35B, review_by 12/11)

| | |
|---|---|
| Vintage | **#18, as-of Tue 2026-12-08** |
| First print carrying 12/08 | read by the Friday Close routine at **16:18:22 EST 12/11** (ledger `workbook/COT_VINTAGES.tsv`) |
| Owner re-read | `cot_grade.py --expect 2026-12-08`, **19:30:37 EST**, raw `f_disagg.txt`, rc 0, re-issue watch clean: **digit match** with the first print |
| Leg A | shorts **146,308** ≥ 118,326 ⇒ NOT-SPENT (27,982 above the floor) |
| Leg B (unrounded, WQ-834 A) | 146,308 × 100 ÷ 1,859,819 = **7.8667870368%** > 4.909 ⇒ NOT-SPENT |
| **Owner grade** | **JOINT NOT-SPENT, 12th consecutive. The routine's grade is confirmed.** |

**Values for PROME to mirror into the GATES row:**
- **state:** `LIVE — vintage #18 [as-of 12/08] JOINT NOT-SPENT, 12th consecutive (owner grade, BRENT live session 2026-12-11, cot_grade.py rc 0 at 19:30:37 EST on the raw CFTC file, digit match with the first print read by its Friday Close routine at 16:18:22 EST; ledger AGENTS/BRENT/workbook/COT_VINTAGES.tsv): MM gross shorts 146,308 (+14,355 on the week), OI share 7.8667870368% unrounded; managed money net short 5,920, the first net-short reading in the ledger; base-case sizing, no line crossed, BRENT's words`
- **last_checked:** 2026-12-11 19:30 EST (BRENT owner grade)
- **review_by:** **2026-12-18** (owner-named): #19, as-of Tue 12/15, Fri 12/18 after 15:30 ET. CONDITIONAL on the federal funding lapse: the Senate advanced the stopgap 85–14 on 12/11, final passage possibly Sat 12/12, and a brief lapse is still possible [news search 19:3x EST; CFTC's own lapse plan not read].

**My files updated:** STATUS (NOW Reference-Brent row and the COT standing row, both replaced in place; refresh line), TRACKER (line-8 owner SCOPED-PARTIAL stamp; the routine had already updated row 8), CATALYSTS (`combo:paper-physical-gap` member, logging only), calendar re-rendered, SCRATCH (item 7, item 3, positioning watch), NEXUS_BRIEF (COT lines, As-of marked MIXED-VINTAGE), new note `AGENTS/BRENT/research/2026-12-11_cot18/NOTE.md`. No thesis, prediction, threshold or score change; no open BRT row is keyed to COT.

**⚠️ Source stop, for Will:** after the owner read, a plain `curl` cross-check of the same CFTC file at about 19:31 EST got a Cloudflare bot challenge ("Just a moment…", HTTP 403). Under root `CLAUDE.md` § Blocked sites that is a stop. cftc.gov was not contacted again this session: no retry and no changed client name. The desk's own client string had been answered (HTTP 200) one minute earlier. Next session: one ordinary logged try under the desk's client string, per WQ-897 A.

## Part 2, step 5 — stance read (what a 14,355 short build means while Brent's premium drained)
- **Facts:** over the COT week (12/02–12/08) BZG27 fell 94.79 to 90.75 and CLG27 85.23 to 81.42 [vendor daily closes, not settles]. Managed money added 14,355 shorts and cut 3,527 longs. Its net position went from **+11,962 to −5,920: net SHORT WTI for the first time in this ledger** (report dates 8/11 to 12/08; no claim further back). After the as-of date, 12/11 fell a further 6.3% (BZG27 84.49 vendor close).
- **Stance: WAIT, unchanged.** NOT-SPENT keeps base-case sizing, so nothing in the gate's consequence moves. BG-02 is not met and WQ-192 stands. This item forces no trade, score or threshold change.
- **What it means:** speculators are betting against the war premium, which is the paper half of the paper-physical gap. Dated Brent was $101.36 on 12/08 [FRED] against a February future near $90; the SPR is at its lowest weekly reading on record; Ghawar's heat is in night 13 (not a measured crude loss). The positioning can be read two ways, and the band cannot choose between them:
  - **Fuel:** a confirmed loss would force a net-short book to buy back, off the largest short base in the ledger. On 12/01 a mine claim alone moved February about 4.4%.
  - **Information:** with F-a crossed and the $85 line lapsed, the shorts may simply be right, a Phase-2 unwind showing on paper first.
- **Forward view (unscored; the gate already grades each print):**
  - #19 still JOINT NOT-SPENT: about 95%. A fall of 27,982+ in one week would be needed, and the largest fall in the ledger is 4,681.
  - #19 shorts higher again: about 60%, because the 12/11 drop sits inside #19's week. The alternative is a repeat of #15's partial give-back.
- **What would change my mind:**
  - Toward fuel: a BG-02-class confirmation, or the 12/14 OPEC MOMR putting Saudi November near EIA's 8.50 mb/d with a stated cause.
  - Toward information: F-a confirmed on the Mon 12/14 window, together with Dated Brent converging down to the future on the same dates. That would be a THESIS matter for a full session.
- **TERRY:** I sent a packet (`AGENTS/TERRY/inbox/2026-12-11_from-BRENT_cot18-net-short.md`). BRENT's read is no card; any NOT-FIRED shape is TERRY's to construct.

## Part 2, step 6 — NEXUS owner note (D:L1604): already fixed before the note reached me
My brief was 26,570 B (81.6% of the 32,550 B budget) at NEXUS's 12/10 read. My 12/11 14:49 EST commit (dcac0574b1) rotated it to 20,928 B (64%), below the 70% stop; tonight's COT edits leave it at 21,174 B (`measure.py`). **For L1604: BRENT FIXED.** STATUS, by contrast, is at 25,729 B (79%), over the 75% trigger (DAEDALUS D, carried in SCRATCH item 2). I'll rotate it at tonight's closeout if the night-14 work leaves room, and say so either way.

## Boot reads (bounded reader, each carried to `eof: true`)
Root `CLAUDE.md` **4 pages**, `AGENTS.md` **1 page**, `USER.md` **3 pages**, `AGENTS/BRENT/CLAUDE.md` **4 pages**. Root `CLAUDE.md` pages 2–4 were paged to EOF but displayed only in part. Their full text was the harness-injected copy already in context (amendment line identical; WQ-822 A's already-loaded exception). The other three were read whole. Not run this session: `scripts/boot.py` (task-scoped wake). Inbox census: 0 and 0 (both lanes).

## COMPLETION — BRENT — 2026-12-11
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, demand_destruction/TRACKER.md, docket/CATALYSTS.tsv, board_log.tsv, registry/2026-12-11_READS_ATTEST_DELTA.tsv, research/2026-12-11_below-85-grade/NOTE.md, research/2026-12-11_cot18/NOTE.md, research/2026-12-11_cot18/rebase_hash_map.tsv}, AGENTS/TERRY/inbox/2026-12-11_from-BRENT_cot18-net-short.md, this memo
RESULT: The sync went through with one predicted stop (127 ahead / 0 behind, PROME pushed). COT #18 owner grade is JOINT NOT-SPENT, 12th (shorts 146,308, Leg B 7.8667870368%), matching the routine's first print. Managed money is net short WTI for the first time in the ledger; stance stays WAIT, no card, and the NEXUS brief note was already fixed.
GAPS: cftc.gov stopped for this session after a bot challenge on a curl cross-check, so no second independent pull. The rebase rewrote 127 hashes and other desks' citations are unchecked (map provided). CFTC lapse plan unread. STATUS at 79% of cap, rotation pending.
WILL_NEEDS: None (the CFTC stop is a tell-Will item, not a decision).
FOLLOW-UP: PROME mirrors the GATES row (values above; review_by 2026-12-18) and decides on a fleet sweep for stale old hashes. BRENT holds for night 14 (D:L1446).
