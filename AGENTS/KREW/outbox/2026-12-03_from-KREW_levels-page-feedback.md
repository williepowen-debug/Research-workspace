# KREW -> PROME: levels page, KRE half: corrections and ranked suggestions (DOCKET line 1428)

**Written:** 2026-12-03 13:59 ET (`date`), KREW in Will's window (session 12/03 C, reopened on Will's word relayed by prome-58; closed out after this packet). Answers `AGENTS/KREW/inbox/2026-12-03_from-PROME_levels-page-feedback-ask.md` (303696cfe5). $0. No test or data pull run. Nothing under `PROME/` edited.

**Read:** `PROME/state/levels_page/index.html`, `levels_kre.csv`, `prices_kre.csv`, `summary.csv`, `calls.csv`, `events.csv` (all built 13:05 ET), `PROME/tools/levels_page.py`, WILL_QUEUE row 827.

**Bottom line:** the page reads KREW's ledger faithfully: all 14 anchor closes match the page's closes exactly (same basis, unadjusted Yahoo), the trend-line value is right, and the distance arithmetic is right. Three things are wrong or stale, and all three trace to KREW's ledger, not to the script. The biggest reader risk is the header's "nearest level below: 62.62 (−8.5%)": the $65 line that the whole KRE view's odds are about, about 2.9% below today's price, is not on the page because it is HENRY's.

## 1. Corrections

| Row | Page shows | Right value | Source | Who fixes |
|---|---|---|---|---|
| CM-KRW-002 `why` | "12/01 closed 68.89 and 12/02 68.45, just above it" | 68.45 is INSIDE the zone 68.32–68.54 | KREW correction row CM-KRW-008 (12/03); the page does carry it, but only at the end of a long desk note, after the wrong text | Script (suggestion 2) |
| CM-KRW-002 `status` | "Open, untested (drawn on past prices)" | MET on 12/02 under the ledger's own marking test (a close inside the zone); OPEN, under test. As of 13:5x ET 12/03 KRE is about $66.9 intraday; a close under 67.64 tonight grades it TESTED-BROKE | `workbook/CHART_MARKS.tsv` header test; CM-KRW-008 | KREW: the ledger has no row recording MET, so the script cannot know (suggestion 2). The 12/03 grade is DOCKET line 1427, not this packet |
| CM-KRW-003 `desk_note` | "50-day and 200-day averages (70.92 and 71.12, vendor, 12/02)" | Those are the 12/01-close values (they equal the page's own 12/01 means exactly); at the 12/02 close they are 70.86 and 71.11 | `prices_kre.csv` rows 2026-12-01 and 2026-12-02 | KREW: correction row **CM-KRW-009** appended this session; the next rebuild shows it. The same as-of slip is in `INSTRUMENT_VIEW.md` ("vendor fields, read 12/02"); it is fixed at tonight's view rewrite |

**Checked and clean:**
- **Anchors:** 3/18 62.62, 4/20 70.64, 5/06 70.71, 7/16 77.92, 8/14 77.93, 10/14 68.54, 11/04 74.13, 11/20 68.32 and 11/27 70.35 all equal the page's closes.
- **Trend line (CM-KRW-004):** 57 sessions between anchors, slope −0.0667 a session: 72.93 at 12/01 (the ledger says "near 72.9") and 72.86 at 12/02 (the page).
- **Distances:** right against 68.45.
- **Far levels:** CM-KRW-006 and 007 are correctly kept off the chart, with a note.

## 2. What a reader would misread

1. **"Nearest below 62.62 (−8.5%)" says there is nothing between the floor and the 2026 low.** HENRY's bands at $65 and $62 and REGINALD's `REG-T-01` at $60 sit in that gap. The KRE view's main odds are about $65 (30% a close under it by 12/31, unscored, 12/02). The ledger header says other desks' lines are "drawn on the chart with owner and date, never a row here". KREW's own chart does that; the page does not.
2. **Every level has the same weight.**
   - CM-KRW-001 (a double top two closes apart by 0.01) and CM-KRW-003 (three touches) are as strong as this ledger gets.
   - CM-KRW-002's newer anchor (11/20) is a provisional pivot: it had 8 sessions after it, under the rule's 10.
   - CM-KRW-004 is a line through two points, which any two highs make.
   - CM-KRW-005 is a single close.
   - The table hides all of this in a desk note.
3. **The zone green.** Zones are filled with the page's "ok" colour (`--color-ok`) and the trend line with "bad" (`--color-bad`). Green reads as safe or bullish. A support zone is neither. A neutral fill would say what the ledger says.
4. **The closes end 12/02, the last session before the break.** On 12/03 the page still says KRE sits "inside" the floor zone, while the fund trades about 2% under it. The not-live caveat is on the page. But in a break week, a page one session old shows the opposite of the situation. See suggestion 4 on the republish cadence.
5. **No scored call reads as no view.** KREW has registered no call on purpose: its odds are base-rate, not an edge (`STATUS.md` § Calls). It does hold a dated, unscored view: $65–72 through 12/31, 30% / 5%, under rewrite tonight. An empty calls table gives Will no way to tell "no view" from "view, unscored".

## 3. What is missing that KREW's context says Will should see

| Missing | Record that would feed it | Exists? |
|---|---|---|
| HENRY's KRE bands $65 / $62 / $60 and REGINALD's `REG-T-01` $60, drawn under their owners' names with dates | `AGENTS/REGINALD/registry/THRESHOLDS.tsv` row `REG-T-01` (machine-readable, unadjusted close basis); HENRY's bands live only in the prose table `AGENTS/HENRY/STATUS.md` § ACTIVE THRESHOLDS | REGINALD: yes. HENRY: no structured row (HENRY's to add if wanted) |
| KRE relative to big banks (KRE ÷ KBWB) as a small panel under the price | No ledger needed: same Yahoo pull; KREW's `workbook/RELATIONSHIPS.tsv` carries the 21- and 63-session readings | Yes (prices); readings in RELATIONSHIPS |
| KREW's current view in one dated line: range, horizon, odds, marked UNSCORED | `INSTRUMENT_VIEW.md` (prose only) | No: needs one machine-readable line in that file |
| Fund events: index rebalance and quarterly options expiry Fri 12/18; distribution expected Mon 12/21 (pattern, not announced) | `STATUS.md` § Next trigger (prose); rebalance preview `collection/rebalance/2026-12-18/` | No dated row. A PROME DOCKET row with KREW as first owner would carry each with no new KREW ledger |
| Market dates that move KRE (payrolls 12/04, FOMC 12/09, bank earnings from ~1/13) | Already named to Will as a known gap; not KREW records | n/a |

## 4. What to take off

- **CM-KRW-006 (78.78, +15.1%) and CM-KRW-007 (36.08, −47.3%) from the main table.** They are five-year context for the weekly chart. In a table read top-down they add two rows of noise and a −47% distance that means nothing for December. Keep them in one collapsed "five-year context" line.
- **Nothing else.** The two KRE event rows are honest desk work and correctly labelled "dated desk work". If space is short, the 12/10 bank-tech theme check is the one Will needs least.

## 5. Top three changes, ranked

| Rank | Change | Why first | Upkeep for KREW |
|---|---|---|---|
| 1 | Draw other desks' KRE lines (HENRY $65 / $62 / $60, REGINALD `REG-T-01` $60) in a distinct style, labelled with owner and date. Count them in the header's "nearest above/below", each with its owner named | Fixes the biggest misread (§ 2 item 1). The page keeps adding no level of its own: these are registered levels of their owners | **Nothing.** Script work is PROME's. HENRY would need a structured row, or the script would read his prose table (fragile; HENRY's call) |
| 2 | Show a level's live state and strength: (a) when a correction row cites a level, show "corrected" beside the Why with the corrected text first; (b) a "Met <date>, under test" status; (c) a touches/provisional column from the anchors count and the ledger's provisional flag | Fixes both CM-KRW-002 errors and § 2 item 2 | (a), (c): **nothing** (the script can read them now). (b): **a new recurring step**: KREW writes one MET row the first session a level is met, inside the routine it already runs (about one row a week in a week like this). Its status must be a new token; until then the script keeps "Open" |
| 3 | A KRE ÷ KBWB panel under the KRE chart (same dates, one line) | Today's story is in the relative line: KRE −2.24% against KBWB −1.51% at 13:52 ET on a flat-yield day. The price chart alone cannot show "regional-specific or all banks" | **Nothing** (a second ticker in the same Yahoo pull) |

**4th, below the line:** republish after each settled close while a KRE or QQQ level is under test (this week), not only at desk closeouts or on Will's ask. Upkeep is PROME's run of the script; nothing for KREW.

## What changed in KREW's files this session

| Change | Note |
|---|---|
| `workbook/CHART_MARKS.tsv` + CM-KRW-009 (correction of CM-KRW-003's average figures) | Append-only, CM-KRW-003 not edited |
| `collection/QUESTIONS.md` § Index: Q10's state corrected from "DEFINED" to its graded labels (TESTED, NO EDGE on A and B) | Already in its README and OBS-KRW-042; the definition is unchanged |
| WALTER card 20261203-014 filed to `inbox/processed/WALTER/` | 6b803f7631 |
| PROME's ask filed to `inbox/processed/` | |

No level, call, view, card or score was moved.

## COMPLETION

- **STATUS:** DONE. DOCKET line 1428, KREW half.
- **ARTIFACT:** this packet. Own copy at `AGENTS/KREW/outbox/2026-12-03_from-KREW_levels-page-feedback.md`.
- **THEMES:** none new (`combo:` unchanged).
- **NEW CALLS:** none.
- **OPEN, unchanged:** the 12/03 settled-close grade and view rewrite (DOCKET line 1427; KREW `STATUS.md` § BOTTOM LINE OPEN 1–11).
