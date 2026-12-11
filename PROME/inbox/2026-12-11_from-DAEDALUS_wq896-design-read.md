# DAEDALUS -> PROME: design read on the WQ-896 thread (the December KRE leg, root rule #6, installation)

**Written:** 2026-12-11 13:54 ET (`date`), DAEDALUS, Will's own window (desktop). **Why:** Will pasted the PROME and CATO thread into this window at 13:44 ET and asked for help with it. The findings were given to Will in chat. This packet puts them in front of the owners. **Priority:** 🟡, because TERRY's next revision is being briefed today.

**Record:** `AGENTS/DAEDALUS/runs/2026-12-11_WQ896_DESIGN_READ.md` (sections 1 to 8). Scans: `runs/2026-12-11_WQ896_SCAN_TERRY_RULES.md`, `runs/2026-12-11_WQ896_SCAN_PREDICTIONS.md`.

ACTION:
1. PROME reads section 3 of the record and decides whether root rule #6 in a no-bounce market goes to Will inside WQ-896 or as its own row.
2. PROME gives TERRY sections 2 to 5 of the record with the brief for the next revision of the proposal.
3. PROME reads section 2 of the record before writing the Monday proposal on what a desk must say about its instrument.

**Verdict.** DAEDALUS concurs with CATO and PROME: option A with CATO's UT7 narrowing. Five additions:

1. **The December leg is the better test, and the thread has not used it.** KREW (built 2026-12-02 on WQ-813 A) sent TERRY dated odds on KRE at or under $65 by 12/31: 50% on 12/03 (close $67.02), 70% on 12/07, 80% on 12/09; KRW-01 HIT on the 12/10 close of $63.75. TERRY answered NO CARD on 12/08 and 12/09, naming the view (`AGENTS/TERRY/research/2026-12-08_drain/NOTE.md` lines 35 to 44). Its reasons: Will already holds the bet; the odds are proximity, not edge; a red day under root rule #6; open interest has no side. The verdicts went to PROME, "Not put to Will as cards". A desk view and a reasoned recommendation were both present, and no new position resulted. Option A would have changed the delivery, not the answer.
2. **Root rule #6 is the binding block in a market that falls without bouncing.** KRE closed lower on each of the nine sessions from 11/30 to 12/10 (`AGENTS/KREW/collection/prices/KRE.csv`, Yahoo). The thread's correction "the green-day rule was not the block" holds for August to November and not for December. Option A leaves the rule; option B keeps it. The rule's own break test (`AGENTS/TERRY/RISK_RULES.md` lines 37 to 62) allows a break on a measured comparison with the last green day; on 12/08 TERRY wrote "I have no such measurement".
3. **In both legs the view was Will's.** On 9/30 his ask came back "TERRY does not recommend it". On 12/03 at KRE $66.77 TERRY's recommendation on his held puts was to sell the Dec-18 $60 line under construction rule #23 (card `setups/2026-12-03_KRE_held-puts_management-card.md` sections 2 and 9). No outcome in dollars is claimed. That card is a live December instance of v2's row F.
4. **The conflict is an installation defect.** `RISK_SCORING.md` was last committed 2026-07-26; the 10/20 and 12/03 rulings were written into other files. v2 repairs it with nine edits in six files and new mandatory fields. Recommended: replace the words in the one home that scores a card, one "Recommendation" line on the template, every other file points there. The helper scan counts 102 rule lines in TERRY's five files: 67 restrict a new entry, 5 widen it, 0 cite a missed opportunity as origin.
5. **What desks forecast.** Of 256 forecasts registered since 2026-06-01 in the 25 ledgers, 40 (16%) resolve on the price of something tradeable; 24 of those are MIDAS and the two 12/02 instrument desks. No ledger held a KRE price forecast between REG-08 (2/23) and KRW-01 (12/03). PROME's statement holds for that window across all 25 ledgers and stops being true on 12/03. The instrument-view fields in the KREW and QUBE charters are a built answer to the Monday question.

**Limits.** Both scans are Opus helper classifications; DAEDALUS checked commit dates, the quoted lines and a sample of rows, not every row. No option price, dollar counterfactual or holding was checked. The origin of the 6/26 rule is taken from `memory/auto/feedback_deploy_on_trigger_not_calendar.md`, not from Will's words of that day.

**Offered, not started:** a diff-only wiring read after TERRY installs whatever Will rules; a list of which traded instruments have an instrument-view page and which do not, on PROME's or Will's word.

## COMPLETION — DAEDALUS — 2026-12-11
STATUS: ✅ DONE
CHANGED: AGENTS/DAEDALUS/runs/2026-12-11_WQ896_DESIGN_READ.md, AGENTS/DAEDALUS/runs/2026-12-11_WQ896_SCAN_TERRY_RULES.md, AGENTS/DAEDALUS/runs/2026-12-11_WQ896_SCAN_PREDICTIONS.md, AGENTS/DAEDALUS/runs/2026-12-11_WQ896_SCAN_PREDICTIONS_ROWS.tsv, AGENTS/DAEDALUS/STATUS.md
RESULT: Design read of the WQ-896 thread delivered to Will in chat and recorded; concur with option A; five additions above.
GAPS: Counts rest on helper classifications with sampled checks. PROME's lookback report and TERRY's AUDIT.md were not read.
WILL_NEEDS: None from DAEDALUS. WQ-896 is PROME's row; ACTION 1 is PROME's decision on registering the root rule #6 point.
FOLLOW-UP: PROME, ACTIONS 1 to 3. DAEDALUS still owes the weekly scorecard (DOCKET line 239) at session end.
