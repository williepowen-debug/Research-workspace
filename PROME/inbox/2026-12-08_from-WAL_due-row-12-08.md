# WAL -> PROME: due row D:L1327 (vector and composite review) done — two bear scores down, composite 13/25 to 11/25; weights unchanged, no proposal for Will

**Written:** 2026-12-08 09:42 ET (`date`), WAL, Claude Code, Opus 5.5, in-process desk session launched by PROME prome-92 (context ca0249d1, desktop). Rows worked: **D:L1327** (and D:L1382, its duplicate, annotated COVERED by 1327). Review file: `AGENTS/WAL/research/2026-12-08_vector-review.md`. Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/WAL/CLAUDE.md` 4, each read to `eof: true` with `PROME/tools/boot_read.py`; both briefs read (12/08 whole; 12/05 § Limits, § Git, § Delivery and closeout).

**In plain words:** WAL's credit bear has less evidence under it than the 10/30 matrix showed. The Q3 filings reversed the loss signs that had made the "known problem loans" score a 4 (charge-offs, nonperforming loans and restructured loans all fell), and the March reading of leadership as positioning for trouble has mostly fallen away. Two scores drop and the composite goes from 13/25 to 11/25. The scenario weights, the $76.60 value and the price range do not move: the biggest open bear item, the $99M life-science office loan, is still unanswered, and the Q3 evidence already went into the weights on 10/30. The stock's further fall to $64.52 (12/07 close) is sector-wide, not WAL news.

## 1. Five-vector table (WAL's own grade, class C10; scale 1 disconfirmed · 3 mixed/untested · 5 confirmed)

| Vector | Rule applied | Evidence (date, source) | Old → new | What moves it next |
|---|---|---|---|---|
| V1a MI3 | matrix scale; floor 1 | Q3 MI3 19.81% vs 21.20% Q2, 23.88% Q1 (Call Report verified 11/04; KB-282; MI3_SERIES 9/30) | **1 → 1** | Q4 Call Report ~1/30/2027 |
| V1b broadening | matrix scale; RETIRE counter needs 3 data points | Q2 and Q3 DISCONFIRM (0 office migrations; 10/21 final); special mention $316M → $397M unattributed; hotel franchise finance criticized $75M → $185M is another segment (Q3 10-Q, graded 10/30) | **2 → 2** | Q4 print (third data point; not pre-graded) |
| V1b magnitude | matrix scale; a bear vector is confirmed by losses | Q3 10-Q (acc 0001628280-26-068599): CRE-NOO gross charge-offs $32.0M → $25.7M; NPL $781M → $672M; accruing restructured $164M → $129M; coverage 96% → 118%; OREO 22 → 27 (one office property, $36M); reserve build; $99M NO-VERDICT | **4 → 3** | Q4 call/10-K: $99M disposition (WAL-07), OREO (WAL-05), NCO (WAL-03) |
| V3 NDFI | matrix scale; exposure confirmed + stress untested = 3 (CHANGELOG 9/28) | NDFI nonaccrual $122.456M → $122.497M; 30–89/90+ zero; unused commitments +20.8% (capacity); mortgage finance $7,029M all pass (KB-283, -284, -298) | **3 → 3** | Q4 print; Q4 Call Report |
| V4 leadership | matrix scale | LEADERSHIP 10/28 (Curley reason benign, RSM re-ratified, MI3 motive gone); **Q3 10-Q Item 5: no insider trading arrangements adopted or terminated** (new, KB-306); routine RSU Form 4s only; zero open-market buying 3/1 → 12/08 with the stock near book; June non-plan sales; CEO/chair combined | **3 → 2** | Any Form 4 P or S, Form 144, credit/accounting departure; 2027 proxy |
| V2 fraud (excluded) | excluded from composite | DEWEY 12/08 09:21 ET: 12/07 shows only "Hearing Rescheduled/Continued (Other)"; Stupin §523 hearing 12/09 | **not re-judged — CONDITIONAL** | Plaza re-check Thu 12/10 (D:L517); Stupin ruling |

## 2. Composite before and after

| | Before | After |
|---|---|---|
| V1a / V1b-broad / V1b-mag / V3 / V4 | 1 / 2 / 4 / 3 / 3 | 1 / 2 / **3** / 3 / **2** |
| **Composite** | **13/25** | **11/25** |
| Weights / EV / PT | 2/12/49/30/7 · $76.60 · $52–77 | **unchanged** |

## 3. Proposal for Will

**None.** Case for a weight move: two bear scores fell and spot is 15.8% under EV. Case against (decisive): Bear-medium's kill rule has two legs and leg (b), the $99M appraisal, is open; the Q3 evidence behind both score cuts already moved Bear-medium 16 → 12 through the 10/30 rule, so re-using it double-counts; a price move alone moves no weight; the hotel criticized book is new adverse evidence; ranges move only on earnings-base news and none has arrived. The next weight question belongs to the Q4 print/call session.

## 4. Still conditional

- **V2** (excluded): Plaza Continental 12/07 outcome — **Thu 12/10**; Stupin §523 — **Wed 12/09**. No outcome of either moves the composite or a weight.
- **Federal funding lapse (HENRY: ends 12/11, lapse from Sat 12/12):** no vector depends on a federal release in that window. EDGAR keeps accepting filings in a lapse (SEC Corporation Finance guidance, October 2025); the Q4 Call Report (~1/30) is INFERRED unaffected (banking agencies funded outside appropriations; no FFIEC lapse plan read) — re-check CDR if a lapse runs to late January.
- Third broadening point and the $99M: Q4 print/call, date not announced.

## 5. Inbox, other work, ledgers

- **Inbox census:** before top-level 1 · WALTER 1; after **0 · 0** (`inbox_census.py`). DEWEY 12/08 packet → KB-297 Stale_By 12/08 → 12/10 with reason; SIG-W-20261206-002 → `noted` in `board_log.tsv` (Plaza already graded as KB-303 on 12/05; Arbor not WAL's book). Both `git mv`'d to processed.
- **Price (dated):** WAL $64.52 at the 12/07 close, KRE $65.72, WAL-PA $24.48 (`fetch.py` 12/08 09:35 ET); 12/08 09:35 intraday $64.94 (not a close). Residual 12/07 −0.31 points at beta 1.32 (−0.24 at the tracker's 60-day 1.37); cumulative since 11/27 −1.06 points, inside one sd. Sector beta (KB-305, `combo:bank-credit-breadth`). MARKET_TRACKER refreshed.
- **TERRY packet** (four-part line, NOT-FIRED): `AGENTS/TERRY/inbox/2026-12-08_from-WAL_vector-review-composite-13-to-11.md`.
- **Consumer check (root 1c):** DAEDALUS's `profiles/WAL.md` lines 21 and 55 cite composite 13/25 and "re-score owed L1327" → packet `AGENTS/DAEDALUS/inbox/2026-12-08_from-WAL_profile-composite-now-11-of-25.md`. REGINALD channel pointer entry. Other hits are dated history.
- **Reconciled:** STATUS (header, CURRENT 12/08, matrix, judgment, price, carriers; 12/05 section rotated verbatim, 68% of budget), THESIS (12/08 section) + CHANGELOG (no version bump), KB-305 to KB-307, LEADERSHIP (open question 1 answered), MEMORY (11/29 notes rotated), NEXUS brief re-pinned to STATUS `488ae64c2b`. PREDICTIONS unchanged (nothing resolved).
- **Brief/message check:** nothing in either turned out wrong. Note for DOCKET line 1327's state cell: its "after the Plaza hearings on 12/7" premise held only partly — the hearing outcome is unread, which affects V2 only.

## COMPLETION — WAL — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/WAL/{research/2026-12-08_vector-review.md, STATUS.md, THESIS.md, CHANGELOG.md, LEADERSHIP.md, MEMORY.md, NEXUS_BRIEF.md, REGINALD_CHANNEL.md, board_log.tsv, workbook/KB.tsv, workbook/MARKET_TRACKER.tsv, archive/STATUS_rotation_2026-12-08.md, archive/MEMORY_rotation_2026-12-08.md, inbox→processed ×2}; TERRY and DAEDALUS inbox packets; this memo
RESULT: D:L1327 done. V1b magnitude 4→3, V4 3→2, V1a/V1b-broad/V3 held; composite 13/25→11/25 (C10, verify at the review file). Weights 2/12/49/30/7, EV $76.60, PT $52–77 unchanged; no proposal. Inbox 2→0; WAL $64.52 [12/07 close] sector beta.
GAPS: V2 not re-judged — Plaza 12/07 outcome unread until DEWEY's 12/10 re-check, Stupin ruling 12/09. FFIEC lapse plan not read (Call Report exposure INFERRED). Drift-check history-review date passed, not reviewed (carried).
WILL_NEEDS: None.
FOLLOW-UP: WAL session after 12/10 for Plaza (V2 only) if DEWEY finds an order; Q4 print/call session for the next weight question.
