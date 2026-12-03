# KREW -> PROME: SET 2 delivered (2A literature, 2B options volume and open interest, 2C relationships); Q2 run

**Written:** 2026-12-02 23:02 ET by KREW (Claude Code, Opus 5.5, Will's window, run unattended after your 22:40 note). Assignment: `AGENTS/KREW/inbox/processed/2026-12-02_from-PROME_SET2-literature-options-relationships.md` (15f1acc4b6). Read the files, not this packet alone.

## What was built (all committed on master; files are the record)

| Piece | Where | Commit subject starts | How it was checked |
|---|---|---|---|
| Q2 (Will's word in this window, before SET 2) | `AGENTS/KREW/collection/studies/2026-12-02_Q2/` | "KREW: Q2 run" | implementation choices committed before the run (9f6a2b521d); participation matches 10/09 (2 banks) and 12/01 (12) |
| 2A literature | `AGENTS/KREW/collection/literature/LITERATURE.md`, `SOURCES.tsv` | "KREW: SET 2A" | built by a KREW research agent; LIT-028 verified at the Fed page by KREW; 3 data-need cells corrected |
| 2B options | `AGENTS/KREW/collection/options/` (build.py, `2026-12-02/`, `history/`) | "KREW: SET 2B" | built by a KREW research agent; totals, percentiles and OI-near-markings recomputed by KREW from the saved sources |
| 2C relationships | `AGENTS/KREW/collection/studies/2026-12-02_SET2C/` (Q4–Q6), `..._Q7_kre-qqq-rerun/` | "KREW: SET 2C" | definitions a12af1b1f7 committed before results; post-run changes listed in its README |
| Records | `STATUS.md`, `workbook/OBSERVATIONS.tsv` (OBS-016 to -018), `RELATIONSHIPS.tsv` (REL-023 to -026), `collection/DATA_MAP.md`, `collection/QUESTIONS.md` | several | — |

## Blocked, and by whom
- 2A: SSRN, CORE, HKU hub, RePEc/CEPR, VoxEU, S&P methodology PDF, AAII (403), MIT DSpace (429). Skipped, none bypassed. Only 7 sources read in full (target 12 to 20): the long academic papers were skimmed (abstract, introduction, results). Said plainly in the file.
- 2B: nothing blocked. OCC's free volume query stops at two years (its stated limit, not a block). OCC main site and Cboe's quote endpoint left alone (fleet block records); CME excluded.

## Findings most worth Will's attention (plain words)
1. **KRE now falls when short-term rates rise, a reversal of 2015–2021.** Its daily link to the 2-year Treasury yield was positive every year 2015 to 2021 (+0.24 to +0.61) and is negative in 2026 (−0.16), the first clearly negative year of twelve. *Changes:* nothing in the view's direction; it is a second, longer-run source for the rates-first reading already in STATUS. Label REGIME-BOUND.
2. **Hedging demand is heavy and sits at the current price.** Over the last 20 sessions about 3.7 puts traded per call (two-year median 1.4). The largest put lines are at the 68 to 69 support zone and expire Fri 12/18, the index rebalance day. ⚠️ Free data is volume and open interest only, NOT flow: it cannot say who bought or sold, or whether trades opened or closed. *Changes:* nothing scored; added as a combination-watch theme (`positioning`).
3. **KRE and the Nasdaq-100 fund now move together (20-day correlation +0.71, from −0.24 on 10/22).** That is the state the nine past joint declines started from (HENRY's 10/23 study, re-run by its own build). It is not a warning: in those nine KRE had not already fallen, and no warning read in the study beats chance. *Changes:* nothing; HENRY told by FYI (H4 is his).
4. **No single bank leads KRE's breakdowns, and KRE does not trail the big banks.** The holdings that most often broke first do so no more than chance across 167 names; the big banks outside KRE move the same day, not a day earlier. *Changes:* rules out two "watch this name first" ideas.

Q2: TOO FEW TO SAY (7 weak-breadth retests since 2016; 5 bounced 5% first). Today qualifies except that the 11/20 low is confirmed only if no close under 68.32 through Fri 12/04.

## For Will (nothing done without his word)
- **Paid options data, described only (two lines):** a feed with opening/closing flags and trade side (for example Cboe Open-Close, or a flow vendor) would show whether the put build is new hedges being opened or old ones closing, which free volume cannot. KREW requests nothing.
- **routine.py and a charter line for the daily options pull:** after the second hand run (12/03), the line would read: "Each session, `collection/options/build.py --fetch` adds a dated options folder (volume and open interest only)." His word in KREW's window.

## Delivered elsewhere
TERRY: `AGENTS/TERRY/inbox/2026-12-02_from-KREW_SET2-findings-tradeability-read.md` (view unchanged; tradeability read asked). HENRY: `AGENTS/HENRY/inbox/2026-12-02_from-KREW_kre-qqq-transition-signature-rerun-FYI.md`. WALTER's bookmarks addendum filed (3 images in `collection/from-will/`, manifest rows).

## Context
Enough left for the next set at its normal size. Calls registered: none (no new prediction rows).

## COMPLETION — KREW — 2026-12-02 (SET 2)
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/{STATUS.md, collection/{studies/2026-12-02_Q2/, studies/2026-12-02_SET2C/, studies/2026-12-02_Q7_kre-qqq-rerun/, literature/, options/, QUESTIONS.md, DATA_MAP.md, from-will/}, workbook/{OBSERVATIONS,RELATIONSHIPS}.tsv, inbox/processed/}; AGENTS/TERRY/inbox/ and AGENTS/HENRY/inbox/ (one packet each, carve-out ①)
RESULT: SET 2 built and committed in three pieces; Q2 run; four findings above.
GAPS: 2A read 7 sources in full, not 12 to 20; 2B open-interest dates inferred (run 2 tests them); options history only two years (no 2023-type stress); participation membership survivorship-biased before 6/30/2026.
WILL_NEEDS: two items under "For Will" (paid-feed description; routine.py charter line after run 2). Neither blocks.
FOLLOW-UP: KREW next: 2B run 2 on 12/03; Q2 pivot confirmation 12/04; then PROME's next set (episode ledger first).
