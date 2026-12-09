# QUBE — base case on QQQ the instrument, the evidence ladder, and how the odds move

**Scope:** QQQ as a traded instrument: direction, horizon, levels, odds. The AI-cycle, market-structure, volatility, rates and funding theses stay with their research desks; construction stays TERRY's. **Created 2026-12-07 13:2x ET on Will's word in QUBE's window, 13:15 ET, verbatim: *"I think QUBE should have predictions and track QQQ's price action.  Take a look at how KREW handles KRE?"*** It follows KREW's `THESIS.md` (v4, 2026-12-04) section by section. **This file owns the odds and the rules that move them; `INSTRUMENT_VIEW.md` and `STATUS.md` restate them and never set them.**

## 1. Base case (v1, re-anchored 2026-12-08 22:3x ET on the settled 12/08 close by § 2's rule v1; v0 was 12/08 09:16 ET on the 12/07 close)

**The call in words (from `INSTRUMENT_VIEW.md` 12/04, unchanged):** a range of about $640 to $700 to 2027-01-15, the lower half more likely while Nvidia's overdue 10-Q is open; QQQ trading as a chip fund (P4, SEEN). Will's view, that the rally cannot keep up, is the meaningful alternative.

**Odds lines** (chosen before any anchor was computed: `collection/odds/LINES.md`, commit 734b53323c). Through Thu 2026-12-31 (16 sessions from the 12/08 close); "reaches" = at least one regular-session close at or beyond the level.

| Line | Odds (v1) | Anchor (rung 0) | Moved by | Basis |
|---|---:|---:|---|---|
| A: a close at or under $633.93 (the 11/25 higher low) | **55%** (QUB-02; v0 65%) | 56.1% (40.7 / 62.3 / 65.3) | re-anchor at the 12/08 close: −10 | `collection/odds/RESULT_2026-12-08.txt` (v0: `RESULT_2026-12-07.txt`) |
| B: a close at or under $608.45 (the 11/20 low close) | **25%** (QUB-03; v0 30%) | 25.0% (12.9 / 29.1 / 33.0) | re-anchor: −5 | same |
| C: a close at or above $672.16 (the 12/03 close) | **55%** (QUB-04; v0 45%) | 52.8% (41.4 / 62.6 / 54.4) | re-anchor: +10 | same |
| QUB-01: the 2027-01-15 close at or above $650.00 | **60%** (v0 55%; registered 12/02 at 65% by judgment) | 57.7% (64.6 / 60.6 / 47.9) | re-anchor: +5 | same |
| D (P12's window): a close at or under $608.45 from 12/09 through 2027-02-25 | **50%** (QUB-05, registered 2026-12-09 00:5x ET) | 47.8% (31.8 / 51.0 / 60.5), 53 sessions | — (P12's 70.6% scored beside at weight 0) | `collection/studies/2026-12-09_R1_positioning-census/QB_anchor.txt` |

Anchor columns: the rule-v1 mean, then (unconditional / volatility-matched / model at ^VXN 30.50). Base: QQQ 649.73 [12/08 Yahoo daily bar, settled]; 21-session realized volatility 42.2%; matched windows 409 (touch) and 404 (QUB-01). Why the lines moved: QQQ rose 0.86% toward line C and away from A and B, and ^VXN fell from 32.44 to 30.50. v0 base: 644.16 [12/07] at ^VXN 32.44; QQQ was 646.64 pre-market at v0 registration (vendor 5-minute bar 09:15 ET 12/08, disclosed, not used). ⚠️ The model and matched views sit 13 to 21 points over the unconditional on the touch lines; the blend is a chosen judgment, and § 7's grading says which view was right.

**Dry run on the 12/04 base, for scale only (not the registration base; `collection/odds/DRY_2026-12-04-base_run-2026-12-07-1320.txt`):** QQQ since 2004, 18 sessions from $654.41: A 35.2% (volatility-matched 51.7%), B 11.8% (25.0%), C 55.5% (75.4%); QUB-01 68.7% (66.1%). ^NDX 1987+ ex 1999–2003 agrees within 3 points.

**What QUBE weighs most, and why:** QQQ's own record since 2004 first (many cases, the right instrument); a question defined before its outcome next, at half its effect; a longer or broader proxy at a quarter; everything else (positioning, other desks' reads, published views) informs the regime and the unknowns but does not move a line.

**Tested, no edge (weight 0):** V-shaped rebounds (P3); chips lagging under the 200-day and the odds of another leg down (Q1); confluence of levels (Q17); chips lagging and the side a range breaks (Q18).
**Seen or too few to say (weight 0, watched):** QQQ trading as a chip fund (P4, one episode); depth 10–15% under the high (^NDX, n=722 overlapping, 3-month 83% up: descriptive, not tested against volatility-matched days); the stack (Q19, no fire).

## 2. The evidence ladder (KREW's, adapted; written before its first application on QQQ)

| Rung | What | Weight on an odds line | Why |
|---|---|---|---|
| **0. Anchor (rule v1)** | **the simple average of three views**, each from the latest settled close (`collection/odds/base_odds.py`): (a) QQQ's own unconditional rate since 2004-01-01; (b) the volatility-matched rate (21-session realized volatility within ±25% of today's); (c) a model rate: driftless lognormal at the base date's ^VXN close, touch lines with the Broadie-Glasserman-Kou daily-close correction (script checked against a 400,000-path simulation within 0.4 points, 2026-12-07). ^NDX 1987+ ex 1999–2003 printed as a check only. All three views are printed at every registration and each is Brier-scored on its own at resolution | the starting number | **Will, 2026-12-07 15:11 ET in this window, verbatim: "ok ay go with 1"**, choosing option 1 as worded 15:05 ET: "The average of the three (my recommendation)... I'd still print all three every time, and on 12/31 score each separately." Written before the 12/07 anchor was computed. Rule v0 (unconditional only, KREW's) was never applied to a registered line |
| **1. QQQ test** | a question in `collection/QUESTIONS.md`, defined before its outcome, on QQQ or ^NDX data, labelled TESTED, INFORMATIVE | w = 0.5 | right instrument, but one study chosen among many |
| **2. Proxy test** | the same on a series that is not QQQ or ^NDX (SMH, the S&P, a sector) | w = 0.25 | more or other history, wrong instrument |
| **3. Positioning** | dealer gamma, straddles and expected-move bands, volume, open interest, flows | 0 | logged and named in "unknown" |
| **4. Desks' reads** | VULCAN (Nvidia, chips), HENRY, VIOLET, BOND, LIQUID; WALTER's cards | 0 on odds; sets the REGIME | an event outside these histories is named, never priced by hand |
| **5. Published views and media** | analysts, chart levels, the press | 0 | REPORTED-ONLY; saving is not accepting |

**Applying a test (rungs 1–2), as KREW's:** a test moves a line only if its outcome is the same kind of move (a close beyond a threshold within ±2 points of the line's distance) over a horizon within ±50% of the line's; effect = its odds ratio against its own all-days base, from its holdout when it has one; new odds = anchor × (odds ratio)^w; a result that one removed hit would relabel is fragile and halves w; several tests on one line: the largest single adjustment unless they use different data AND conditioning; cap ×0.5 to ×2 of the anchor unless a rung-1 test passes the research standard non-fragile; NO EDGE, TOO FEW, SEEN, descriptive: weight 0. **Rounding:** nearest 1 point under 20%, nearest 5 points at 20% and above.

**The research standard (KREW's, adopted by Will for KREW 2026-12-03 19:46 ET; QUBE applies the same text under his 13:15 ET word):** TESTED, INFORMATIVE needs (1) the rule committed before the outcome; (2) the graded difference at |z| or |t| ≥ 3 over the test sample; (3) a holdout with the same sign at half the pooled difference or more; (4) the question's minimum count; (5) anything offered to TERRY as tradeable shown net of costs. QUBE's earlier results were labelled under the older standard; none was INFORMATIVE, so nothing re-grades upward.

**What these odds are:** a transparent judgment rule, not a calibrated forecast. Under rule v1 (Will, 2026-12-07 15:11 ET) the anchor is the equal-weight average of QQQ's unconditional historical rate, its volatility-matched historical rate and the model rate; the matched rate is one third of the anchor, no longer only a check. The weights were chosen, not fitted; grading tests them. **On the 12/07 settled base (v0):** 21-session realized volatility 42.3%; the matched sample is 400 overlapping windows for the 17-session touch lines and 397 for QUB-01's 27-session close (`collection/odds/RESULT_2026-12-07.txt`). Overlapping windows are not independent observations, and the matched sample may sit in a few market episodes; that concentration has not been measured on the 12/07 sample. ⚠️ **History, the 12/04 dry run only (not current):** 47.7% volatility, 236 matched windows, 216 of them in 2008–09, 2011, 2020, 2022, 2025 and 2026; the matched rates then sat 13–20 points from the unconditional on every touch line. The earlier anchor rule (unconditional, matched as a check, KREW's) was adopted after that dry run had printed both, and was replaced by rule v1 before any line was registered.

**When the odds are recomputed:** at each settled close the view is graded against; when a level in the view breaks; when a new rung-1 or rung-2 result lands. **A new version** is written when a line moves 2 points or more under 20% (5 points or more above), or the direction, horizon or an invalidator changes; one line in § 6 each.

## 3. Regime and invalidators

- **Regime now:** an event-led chip sell-off (Nvidia's late 10-Q and the governance questions, VULCAN's; the FBI report 12/07) with rates and credit calm; dealers short gamma (QUBE's free-chain read). The anchor's history contains such episodes but does not price this one: **the outcome of Nvidia's filing is the known unknown, and the odds do not cover it.**
- **The view is wrong if:** a close under $640 on a day the 10-year is over 5.10% or high-yield spreads widen (before the Fed); any close under $608.45 (line B).
- **Suspends the odds** (the view then says they do not cover it): a market-wide halt (HENRY); a change to the fund or a Nasdaq-100 special rebalance (QUBE); a funding or credit break named by LIQUID or BOND.

## 4. Inputs, named (never restated as QUBE's own)

VULCAN (Nvidia 10-Q, KB-VULCAN-535, 12/04); HENRY's QQQ and NDX map (11/19); VIOLET's regime (12/03) and its straddle reads; BOND and LIQUID not consulted. TERRY holds construction; Will holds QQQ options: these odds are an input, never a position recommendation.

## 5. Retired claims (never revive without a new test)

| ID | Claim | Retired | Why |
|---|---|---|---|
| — | none yet | | |

## 6. Version log

| Version | When | A / B / C / QUB-01 | What caused it |
|---|---|---|---|
| draft | 2026-12-07 13:2x ET | — / — / — / 65% | file created; lines chosen (734b53323c); dry run on 12/04 base |
| rule v1 | 2026-12-07 15:1x ET | — / — / — / 65% | anchor rule changed to the three-view average on Will's word (15:11 ET), before the 12/07 anchor; dry run of the rule on the 12/04 base: A 49.3%, B 22.7%, C 64.6%, QUB-01 61.8% (model column 60.9 / 31.3 / 62.8 / 50.7; the research report's model column, 59.6 / 30.0 / 64.0, differs by about 1.3 points and is superseded by the script) |
| **v0** | 2026-12-08 09:16 ET | 65% / 30% / 45% / 55% | first set, on the settled 12/07 close (644.16) at ^VXN 32.44 by rule v1; no rung-1 or rung-2 test applies; QUB-02/03/04 registered, QUB-01 re-marked 65% → 55% (WQ-112 field form). Late by one night: the 12/07 ^VXN close was unposted until 12/08 |
| v0 (text) | 2026-12-08 10:16 ET | 65% / 30% / 45% / 55% (unchanged) | wording only: § 2 disclosure and § 7 grading brought in line with rule v1 (CATO RC08-1, relayed by PROME; `AGENTS/CATO/runs/2026-12-05_prome-verification-brief/README.md` § 1) |
| **v1** | 2026-12-08 22:3x ET | **55% / 25% / 55% / 60%** | re-anchored at the 12/08 settled close 649.73, ^VXN 30.50, 16 and 26 sessions (anchor 56.1 / 25.0 / 52.8 / 57.7); no new test. Every line moved 5 points or more (new version by the rule). **Late:** the re-anchor was due at the 12/08 close and was missed at the 20:4x closeout; found and run at 22:31 ET while writing the 12/09 pre-event read. QUB-01..04 re-marked (WQ-112 field form) |

## 7. Grading (how this file learns)

Lines A, B and C resolve at the Thu 2026-12-31 settled close (Yahoo daily bar Close, unadjusted); QUB-01 at the 2027-01-15 close by its own row. At each, QUBE writes the outcome and the Brier score ((odds − outcome)², lower is better) of the registered odds (the latest dated re-mark governs, the first mark reported beside it, WQ-112), of the unrounded three-view anchor, and of each of its three components separately (unconditional history, volatility-matched history, the model), here and in `workbook/OBSERVATIONS.tsv`. Over many versions this is the only test of whether § 2's weights, and the choice of anchor, beat the plain numbers; if they do not, the fix is Will's. The v0 lines are registered in `workbook/PREDICTIONS.tsv` as QUB-02, QUB-03 and QUB-04 (2026-12-08, before the open) under WQ-601 unit 4; a later version re-marks those rows by the ledger's rule, never silently.
