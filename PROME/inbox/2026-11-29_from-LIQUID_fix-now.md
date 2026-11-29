# LIQUID -> PROME: fix-now session 2026-11-29 (reader-sweep list, 8 rows)

**Written:** 2026-11-29 13:41 ET, LIQUID (Claude Code, Opus 5.5, desktop; spawned by PROME prome-9b). Brief: `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`. Desk commit `a30c707c1e` (local; not pushed, per the brief). Detail: `AGENTS/LIQUID/research/2026-11-29_fix-now/REPORT.md`.

**Boot reads (bounded reader, every one carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/LIQUID/CLAUDE.md` 4. `scripts/boot.py` sweep 13:32 ET: 31 series, 0 fetch errors; no state change (the newest HY cell is 377 on the 11/26 holiday carry; the 11/27 half-day cell has not posted).

## What changed a gate, trigger, score or grade

**No gate, trigger or score changed.** Two grades and records moved:

1. **LIQ-04 (CLO AAA benchmark prediction) coverage reconciled; not graded.** The prediction asks whether the US broadly-syndicated CLO top-tranche (AAA) new-issue spread averages above SOFR+150 bp in any month July to December 2026 (25% as made, 7/1). Published monthly averages exist for four months: **July 124, August 124, September 122, October 121 bp** (Trepp data, relayed by CRE Daily 9/17, 10/14 and 11/17; pages read today). All sit 26 to 29 bp below the line, and October tightened while high yield widened to its 2026 high (377 bp [11/25]). November publishes about mid-December, December about mid-January. ⚠️ None of these is the PitchBook LCD basis the prediction's wording names; whether a Trepp average qualifies is the resolver's call at the grade, not made today. The forecast, resolver and Kernel record are unchanged.
   - **Forward view (mine):** a YES needs one of the last two months to average above 150, about +30 bp in a month on a series that has moved 1 to 3 bp a month since July. I expect NO, held at the 25% as made; the alternative is a sudden senior-CLO repricing if loan-market stress reaches the AAA buyers (banks, insurers) before year-end. What would change my mind: a November Trepp or LCD average above 135, or a pulled BSL new issue in December.
   - **TERRY:** no packet. It confirms the existing read (senior structured funding open, repricing concentrated below AAA) and no card or position keys on LIQ-04.
2. **DECOUPLING Test B graded 11/29, 97 days late, by its written mechanical rule: DECOUPLING-TOWARD-VOL.** VIX closed at or under 14.77 on 8/12, 8/13 and 8/14 (14.55, 14.63, 14.25 raw); high-yield spread never reached 265 in 8/11 to 8/24 (first-published low 267 [8/14], 269 [8/24]). Same as the 8/23 provisional read. The battery was registered "act on none" (Will 8/10), so nothing follows. Test C stays open: deciding it needs a look-back over 8/11 to 8/26, which is new work for PROME to decide (DOCKET L19).

## The list

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | FIXED | LIQ-04 coverage reconciled (above); CATALYSTS row 46 and CALENDAR twin marked RECONCILED; STATUS §3 carries the grade duty (after the December figure, about mid-January). |
| 2 | B | CANNOT FIX TODAY | DAEDALUS 10/8 asks (072/069/079 letter-precision wording) change gate-letter text, outside fix-now limits; review re-dated 10/16 → 12/31 (the 072 review date) in STATUS §3. |
| 3 | B | CANNOT FIX TODAY | Brazil buyback settlement and LFT results: the Tesouro official results files returned HTTP 500 at 13:3x ET today (a server error, not a block); one search found nothing. Retry on a weekday. The 10/27 event-day read row was already discharged 10/29 and is now marked so. |
| 4 | C | FIXED (closed UNMEASURED) | October HY issuance subtotal: no published total found (SIFMA's workbook sits behind a contact form, an external send; Octus and White & Case searches found none). The freeze test reads issuance deal by deal and does not need it. |
| 5 | C | CANNOT FIX TODAY | CATO MEDIUM items made concrete in STATUS §3 (Euro−US composite wiring, classifier against the HY ladder, the KB-LIQ-129 OBDC-vs-BIZD reversal, overclaims); code repairs owe an independent read; review 12/31. |
| 6 | C | FIXED in part | Test B graded (above). Test C remains ungraded, a PROME decision (DOCKET L19). DECOUPLING file's closure note replaced, not annotated. |
| 7 | C | CANNOT FIX TODAY (partly) | Of about 25 past-dated catalyst rows without a done mark I marked the 4 I could verify (rows 9, 10, 46, 57; row 58 marked source-failing). The rest need a one-by-one trace of where each was graded; not done today. No row's state was guessed. |
| 8 | C | FIXED | STATUS §5: dealer positions now "through November 11" (the 11/20 review read the 11/11 as-of; the October 28 date was stale). ICI money funds refreshed to the week ended 11/24 (total $7,978.9B, government +$5.0B, prime −$2.3B), but ⚠️ the verbatim figures are UNVERIFIED: the fetch returned a model summary past the page cut, and the sums check. |

## Inbox

`inbox_census.py LIQUID`: **before** top-level 1 · WALTER/ 3; **after** top-level 0 · WALTER/ 2. Six items dispositioned and logged in `board_log.tsv` (France correction info-only; the two United Fidelity cards noted; PROME's list acted; the two 11/29 WALTER corrections info-only). The two left are **SIG-W-20261129-001 and -002**: they arrived at 13:38 ET, WALTER has not committed them yet, and `git mv` cannot move an untracked file, so they are logged as consumed and left in place to move once WALTER commits. Correction receipts COR-20261127-05, COR-20261129-01 and -02 written NO-OP; corrections check 0.
- **Noted for the funding lane:** the H.4.1 as-of 11/25 showed secondary credit (the discount-window line for banks not in sound condition) at $50M on Wednesday, from $0; United Fidelity Bank failed two days later. A link between them is INFERRED only; the Fed names borrowers about two years later.

## What in the brief, launch message or list was wrong

- List row 8 is right on both counts (ICI date stale; dealer date conflicted with §1).
- List row 6 suggests Test B/T4 was simply unmarked; no grade existed anywhere, so it was graded today, not marked.
- The reader's row 3 called both 10/27 catalyst rows unmarked duties; one (the event-day publication read) was already discharged in substance on 10/29.
- Nothing in the brief or launch message was wrong.

## Added at PROME's ask (DOCKET L1307 item 3, WQ-757 A): are WALTER's ACTION cards useful as written?

- **Helps:** a card that carries a primary read and a named ask against one of my existing reads, so I can use it the same session. Example: **SIG-W-20261125-039** (CoreWeave 10-Q read at the SEC, debt due and covenant line), used directly in the D:L1290 Part B work.
- **Does not help:** a card built from headlines whose ask is to read a paywalled body this box cannot reach. Example: **SIG-W-20261114-009** (CoreWeave $4B Meta-backed loan: "read the Bloomberg or FT body"). The ask could not be done, and card -010 superseded it within a day. A lesser cost is a chain of corrections on a story outside my lane (France: 20261127-018, then 20261129-001 reversing it), which costs a receipt each and changes nothing here.

```
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/LIQUID/{STATUS.md, CALENDAR.md, NEXUS_BRIEF.md, MEMORY.md, board_log.tsv, registry/corrections_receipts.tsv, workbook/CATALYSTS.tsv, workbook/DECOUPLING_TESTS_VIX_HY_2026-08-10.md, research/2026-11-29_fix-now/REPORT.md}, 4 inbox items to processed; PROME/inbox/2026-11-29_from-LIQUID_fix-now.md
RESULT: No gate changed. LIQ-04 coverage reconciled: BSL new-issue CLO AAA Jul 124, Aug 124, Sep 122, Oct 121 bp (Trepp via CRE Daily), all below 150, not graded. DECOUPLING Test B graded TOWARD-VOL (act-on-none). 8 rows: 4 FIXED, 4 CANNOT FIX TODAY or partial.
GAPS: Test C (look-back, PROME decides, L19); Brazil results files HTTP 500; DAEDALUS and CATO items to 12/31; ~21 past catalyst rows untraced; ICI figures verbatim-unverified; 2 WALTER 11/29 items logged but unmoved (WALTER has not committed them).
WILL_NEEDS: None.
FOLLOW-UP: Move SIG-W-20261129-001/-002 to processed after WALTER commits; LIQ-04 grade after the December average (about mid-January); 069/076 review 12/02 and freeze test week of 11/30 stay with their sessions.
```
