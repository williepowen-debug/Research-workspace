# KREW — base case on KRE the instrument, the evidence ladder, and how the odds move

**Scope:** KRE as a traded instrument: direction, horizon, levels, odds. Bank fundamentals and every bank-stress trigger stay REGINALD's; construction stays TERRY's. Created 2026-12-03 18:52 ET (`date`) on Will's word in KREW's window ("Okay lets create this please", 18:51 ET 12/03). **This file owns the odds and the rules that move them; `INSTRUMENT_VIEW.md` and `STATUS.md` restate them and never set them.**

## 1. Base case (v18, re-marked 2026-12-22 16:34 ET at the Tue 12/22 settled close $60.61: **odds ON**, § 3a re-read at REGINALD's and LIQUID's files; same view, no direction; the cautions shown beside the odds are in § 3. Every version: § 6)

**KREW has no view on KRE's direction. The base case is KRE's own ordinary range around the last price ($60.61) through year-end, with the odds below.** KRE tracks the stock market loosely and has lagged it; no tested reading KREW holds (volume, puts, short interest, share count, the broken line, credit widening, the slow trend) moves either line.

**What happened, 12/03 to 12/22:** support at $68.32 to $68.54 broke on 12/03 with no bank cause on the record (REGINALD). Twelve straight down closes took KRE from $70.35 (11/27) to $60.24 (12/15), all 167 members lower (OBS-KRW-152). It closed $60.54 on 12/16, $61.33 on 12/17 and **$61.19 on 12/18 (−0.23%)**, when SPY rose 1.15%, KBWB 0.98% and IWM 0.71%. Why regional banks fell from 11/27 is unknown. Over the last three sessions KRE trailed big banks (KBWB) by 3.22 points, one of the 11 worst such stretches since 2012 (`collection/studies/2026-12-18_lag-behind-big-banks/`); descriptive, no test behind it. **Mon 12/21**, the ex-dividend day ($0.471904): **$60.70** (−0.80%), about −0.03% with the dividend added back, while SPY rose 0.56%. **Tue 12/22: $60.61** (−0.15%; high $60.94, low $60.22), against SPY −0.38%, KBWB −0.15%, IWM −0.75%: a quiet day on 13.3M shares. *(The day-by-day account, v5 to v16: `archive/THESIS_rotation_2026-12-17.md`, `archive/THESIS_rotation_2026-12-18.md`.)*

| Line, through Thu 2026-12-31 (6 sessions from the 12/22 close, $60.61) | Odds (**ON**, § 3a; cautions beside them in § 3) | Anchor (rung 0) | Moved by | Basis |
|---|---:|---:|---|---|
| a close at or under $65 | **RESOLVED YES** 12/10 ($63.75) | (81.1% at v8) | KRW-01 HIT; Brier at the v8 mark 0.040 against the anchor's 0.036 | `workbook/PREDICTIONS.tsv` KRW-01 |
| a close at or under $60 (−1.01%) | **55%** | 55.6% (volatility-matched 53.7%) | nothing: no test matches (Q32's outcome, a 10.5% fall, is 9.5 points from this line's distance, outside the ±2-point match) | `collection/odds/RESULT_2026-12-22.txt` |
| a close back at or above $68.32 (+12.72%) | **1%** | 1.2% (0.5%) | nothing: Q10's reclaim count is descriptive, Q15 NO EDGE | `collection/odds/RESULT_2026-12-22.txt` |

*Dividend paragraph (v18): verbatim in `archive/THESIS_rotation_2026-12-21.md`, crc32 `90336523`; record `collection/2026-12-21_distribution/README.md`; no dividend step from 12/21.*

*Two older pointers (the v4 to v7 limit; the first-application disclosure): `archive/THESIS_rotation_2026-12-21.md`, crc32 `e04983f5`.*

*What krew weighs most: verbatim in `archive/THESIS_rotation_2026-12-21.md`, crc32 `f02519c1`; the same weights stand in § 2's rung table.*

*Tested, no edge: verbatim in `archive/THESIS_rotation_2026-12-21.md`, crc32 `faa7a880`; every label also in `collection/QUESTIONS.md` § Index.*

*Too few to say: verbatim in `archive/THESIS_rotation_2026-12-21.md`, crc32 `d4d3dce1`; every label also in `collection/QUESTIONS.md` § Index.*

## 2. The evidence ladder (written before its first application)

| Rung | What | Weight on an odds line | Why |
|---|---|---|---|
| **0. Anchor** | KRE's own unconditional rate since 2012-01-01: from the latest settled close, how often a close reached the level within the horizon (sessions). Script `collection/odds/base_odds.py`; a volatility-matched rate (21-session realized volatility within ±25% of today's) printed beside it as a check | the starting number | the only figure that is KRE, recent, and many-sampled |
| **1. KRE test** | a question in `collection/QUESTIONS.md`, defined before its outcome, on KRE's own data, labelled TESTED, INFORMATIVE | w = 0.5 | same instrument, but one study chosen among many: half its measured effect |
| **2. Proxy test** | the same, on a longer or broader series that is not KRE (e.g. Q21's 100 years of bank stocks) | w = 0.25 | more history, wrong instrument |
| **3. Positioning** | volume, puts, creations and redemptions, open interest | 0 | logged and named in "unknown"; tested: high-volume down days NO EDGE (Q23, 31 episodes); put spikes TOO FEW (Q9) |
| **4. Desks' reads** | REGINALD's cause and `REG-T-01`; HENRY's bands; WALTER's cards | 0 on odds; sets the REGIME | what a bank event or a LIQUID funding call does to these odds (off, a caution beside them, coming back) is § 3a alone |
| **5. Published views and media** | named analysts, chart levels, explanations in the press | 0 | saved as REPORTED-ONLY; saving is not accepting |

**Applying a test (rungs 1–2):**
- **Match:** a test moves a line only if its outcome is the same kind of move (a close beyond a threshold within ±2 points of the line's distance) over a horizon within ±50% of the line's. Otherwise it is described in the view and moves nothing (e.g. Q3's 63-session NAV outcome does not move a 19-session line).
- **Effect:** the test's odds ratio, situation against its own all-days base, taken from its HOLDOUT period when it has one, else its whole sample.
- **Adjustment:** new odds = anchor odds × (odds ratio)^w.
- **Fragile halves w:** a result is fragile if removing ONE hit from its situation arm (in the period that sets the label) would change its label. Q3's label already says fragile.
- **Several tests on one line:** apply only the largest single adjustment, unless they use different data AND different conditioning, then multiply.
- **Cap:** the combined adjustment stays within ×0.5 to ×2 of the anchor odds unless a rung-1 test passes the research standard below with a non-fragile result.
- **NO EDGE, TOO FEW TO SAY, SEEN, descriptive:** weight 0.
- **Rounding:** nearest 1 point under 20%, nearest 5 points at 20% and above.

**The research standard (adopted by Will 2026-12-03 19:46 ET, "yes stricter research standard"; DEWEY's T1; recorded 19:47 ET):** TESTED, INFORMATIVE needs (1) the rule committed before the outcome; (2) the graded difference at |z| or |t| ≥ 3 over the test sample (pooled across its periods); (3) a holdout, a later or separate period or each half, with the same sign at half the pooled difference or more; (4) the question's minimum count; (5) anything offered to TERRY as tradeable shown net of costs. Applied as written in Q23–Q26. **Re-grades under it:** Q3 (7 of 10 against 52.6%, z +1.05) does NOT meet it: weight 0, its tilt leaves the view. Q21 does (pooled 12 of 84 against 4.3%, z about 4.5; 1927–89 +11.5, 1990–2026 +7.3 against a half-size bar of +5.0) and stays fragile, so the under-$60 line is unchanged. **WILL'S RULING, 2026-12-03 20:41 ET (his paste in KREW's window, item 1, verbatim: "use 'same direction and at least half the size' in the held-back sample, with the full bar required on the pooled result. That is your current reading, so the under-$60 line stays at 10%. Apply this rule to every future question"):** the held-back sample needs the same direction at half the pooled size or more; the full bar (|z| or |t| ≥ 3) applies to the pooled result. It binds every future question. The harsher reading (z ≥ 3 inside the holdout alone) is not the rule.

**What these odds are:** a transparent judgment rule, not a calibrated forecast (CATO audit 12/03): the weights were chosen, not fitted. Only grading the lines at their horizon can calibrate them.

**When the odds are recomputed:** at each settled close that the view is graded against; when a level in the view breaks; when a new rung-1 or rung-2 result lands. **A new version** is written when a line moves 2 points or more under 20% (5 points or more above), or the direction, horizon or an invalidator changes. Each version gets one line in § 6 with the evidence that caused it.


## 3. Regime and invalidators

- **Regime now (written 2026-12-22, under § 3a): the odds are ON**, as since the Mon 12/21 close. **Re-read at the owners' files after the 12/22 close:** (1) REGINALD, `STATUS.md` § NOW, "Open events, today's state (REGINALD, 2026-12-22 16:19 ET)": no serious event is open, nothing is bank-wide, no line sends a restart to Will; Huntington a candidate, no 8-K 12/18 to 12/22; CF Bankshares "other", no new filing; four credit unions' app outage named as nothing; `registry/BANK_EVENTS.md` unchanged since f4ff90ce46. (2) LIQUID, `STATUS.md` § 1: its latest line is still "LIQUID, 2026-12-21: no funding call stands and no funding review stands". ⚠️ **No LIQUID line is dated 12/22**, and the 12/21 line read page titles only, to about 14:57 ET. By § 3a a same-day LIQUID line is needed on a restart day; once ON, a standing funding call switches the odds off, and none stands. The restart check of 12/21: `archive/THESIS_rotation_2026-12-22.md`.
- **Shown beside the odds, from 12/21** (§ 3a; REGINALD's words of 12/20, unchanged at its 12/22 16:19 ET row): ⚠️ **Huntington (HBAN):** a candidate, not an event (REGINALD, 2026-12-20 17:11 ET). Its statement of 12/13 says the investigation "is focused on a case of social engineering", with no disruption to systems or operations "and no impacts to customer accounts"; it does not say whether data were taken, and the attackers' claim of about 1 TB is confirmed by nobody who could know. Stays until REGINALD's dated line closes it or names it as an event; no expiry. ⚠️ **CF Bankshares (CFBK):** an "other" event at one bank (REGINALD, 2026-12-20 17:11 ET, label unchanged): a linked lesser creditor or investment loss, its $5M of United Fidelity subordinated debt that its 8-K of 12/18 expects to be impaired in the fourth quarter; currently insufficient to establish a second serious bank event or bank-wide stress. Stays until REGINALD's dated line ends it. Each ends: "these odds come from KRE's ordinary history and do not include this". **Note, to 12/31:** United Fidelity was an open serious event inside this horizon, ended by REGINALD on 12/20 on the FDIC's all-depositor statement, which is not proof of cash received; 12/02 is an inferred payment date.
- **What would change the view (v17):** (1) a question that meets § 2's research standard and points one way; (2) a serious or bank-wide event REGINALD names, or a LIQUID funding call, while banks keep falling; (3) shares outstanding falling with price and KBWB without refilling (an exit from the fund); (4) the KRE–KBWB 21-session correlation under 0.75. None is met by a price move alone: a range view is not wrong because KRE moves inside its ordinary range.
- *Four retired § 3 bullets (yield-up leg, 12/17 and earlier counts, 5-session invalidator): pointers in `archive/THESIS_rotation_2026-12-21.md`, crc32 `8ebf7f87`.*
- **Watch list (each would move the regime or test a line, never by itself the odds):** the Baa spread (FRED BAA10Y) up 20 bp or more over 20 sessions while KRE is 5% or more down over 20 (a regime watch, no longer a candidate rule: Q28 NO EDGE; −2 bp at 12/03 with KRE −7.7% over 20 sessions: WEAK-CALM); LIQUID's funding alarm arming (SOFR99 − IORB +30 bp on 2 ordinary days; +17 at 12/02, +12 at 12/03, NOT ARMED, LIQUID 12/04; what an arming or a fire does to the odds is § 3a); Fed repo facility use of $15B or more on an ordinary day (one past case, 2/2026, then −11.8%); an event or call that § 3a names.
- **Unknown, and what would resolve it:** whether the put openers bought or sold (open interest cannot say; Q30, 12/04: +44,364 on a calm day, FLAT, no informed-bet sign; OBS-KRW-090, -091 corrects the 12/03 line count); whether the crypto and encryption fear has a channel into banks (REGINALD's; Q22 detected none inside KRE's cross-section, which does not exclude one).

## 3a. When the odds go off, what stands beside them, and how they come back

**Rulings:** WILL_QUEUE 934 A (Will 2026-12-16) as amended by WILL_QUEUE 943 A (Will 2026-12-20 16:59 ET); records `PROME/proposals/2026-12-16_wq934-bank-event-RULED.md` (KREW's agreed text: section "3. KREW" and "KREW's answers and replacements" of 12/18) and `PROME/proposals/2026-12-20_wq943-RULED.md`; amended under WILL_QUEUE 950 A (Will 2026-12-20 17:54 ET; `PROME/proposals/2026-12-20_wq950-RULED.md`). Encoded 2026-12-20 by KREW session krew-943-6ab. **This section is the one home in KREW's files of what bank events and funding calls do to KREW's ordinary KRE odds; no other sentence in KREW's files sets it.** KREW keeps no copy of the definitions it points to and does not judge severity: what is serious, "other", a candidate, credible emerging trouble or bank-wide, and when an event ends, are REGINALD's (`AGENTS/REGINALD/registry/BANK_EVENTS.md`); a funding call, a funding review and their clearing lines are LIQUID's (`AGENTS/LIQUID/CLAUDE.md` § FUNDING CALL AND FUNDING REVIEW).

**Off.** KREW's ordinary odds go off when any one of these stands:
1. REGINALD names a serious event at any bank of any size;
2. REGINALD calls trouble bank-wide (on any of the routes in its file);
3. LIQUID makes a funding call.

While off, the view shows OFF, the event or call, its date, and which condition for coming back is still missing. KREW keeps computing the figures, for grading only.

**On, with a caution beside them.** In each case below the odds stay on and unchanged, and directly beside them the reader sees a caution that names the bank or the call, what is on the record or reported, who said it and when, and ends with the words "these odds come from KRE's ordinary history and do not include this". KREW does not shade the number, because it has no tested size for any of these.
- **Credible emerging trouble** called by REGINALD. The caution comes off when REGINALD withdraws the call or says the trouble is contained. If REGINALD names a serious event, the odds go off.
- **An "other" event** named by REGINALD, at one bank, **or the same "other" trouble at two or more banks**, which is not bank-wide by itself (WQ-943 point 2): one caution for each such event. Each comes off at REGINALD's dated line ending that event. If REGINALD calls the trouble bank-wide, the odds go off.
- **A LIQUID funding review.** The caution reads "LIQUID called a funding review on [date]; these odds do not include it", and comes off at "LIQUID, [date]: funding review cleared".

LIQUID's credit lines never switch the odds off. Any other candidate changes nothing beside the odds, with one exception:

**Huntington's caution.** Because Will was told on 12/16 that the odds would return with a Huntington caution beside them, a caution about Huntington stands beside the odds although Huntington is a candidate, not an event. **REGINALD closes it, not KREW**, by one dated line in its file (`BANK_EVENTS.md` § Huntington's caution): either the matter is closed, or Huntington is named as an event, after which the ordinary rules above apply. It has no expiry date. Silence, elapsed time or a recovery in Huntington's or KRE's price never removes it. While it stands it switches nothing off.

**Coming back.** The odds come back at the first KRE close after the last dated line needed to end what switched them off: REGINALD's line that the event has ended (or has been withdrawn because the fact was wrong), or "LIQUID, [date]: funding call cleared". **Every end or clearing line needed is required:** one ended event never brings the odds back while another serious event is open or a LIQUID funding call stands, even when REGINALD treats the events as separate. On that day, before publishing, KREW confirms at the owners' files that no serious event is open and nothing stands as bank-wide, and that **LIQUID's assessment dated that same day**, its official-announcement check included, shows no funding call standing. A LIQUID line of an earlier day, read again, does not meet this, and no one assumes WALTER would have caught an announcement. If no such line exists when KREW is ready to publish, KREW tells PROME, PROME makes one targeted ask of LIQUID, and the odds stay OFF, with the view naming the missing condition, until the line is written; KREW sets no timer and no recurring check. KREW computes the odds fresh from that close (§ 2) and never carries the old figure over. Until the current horizon ends, a note beside them says that the event happened inside it. No line means the odds stay off, however long it has been. If the desk that owes the line is not running, PROME asks; KREW does not decide it alone. After bank-wide trouble, or after a LIQUID call made because the Fed or the Treasury announced an emergency program or an unscheduled operation, nothing comes back automatically: KREW proposes and Will rules. **The same holds when REGINALD writes a dated line that it cannot support treating overlapping serious events as separate** (WQ-950 point 2; REGINALD's file, § Overlapping serious events): the restart is with Will, the odds stay OFF until he rules, and the view names what REGINALD says is unresolved. KREW does not judge whether events are linked.

**Where a normal end cannot be met** (kept and disclosed, WQ-943 point 5): REGINALD's file lists the cases (§ Limits where a normal end cannot be met: actual depositor losses at a failure; no all-depositor FDIC statement; emergency money never said to be repaid or replaced by ordinary funding; bank-wide trouble or an official program; and limit 7, overlapping serious events whose separate treatment the evidence cannot support, where the restart is with Will). In each, the odds stay off until the line the rule needs is written, or Will rules. KREW sets no timer.

**The 27% figure, and only this way** (WQ-943 point 4): "65 of 241 sessions (27%): KREW's illustration of a fixed fourteen-calendar-day shutdown after each 2026 failure, through 12/16, reproduced by CATO." It is not the cost of the rule as written (which waits for dated lines, not a timer), not a forecast for 2027, and not evidence that switching the odds off improves decisions. Will's decision that a failure at any bank of any size switches the odds off stands. Record: `collection/studies/2026-12-16_failure-windows/`; CATO's check `AGENTS/CATO/runs/2026-12-20_1636_wq943-review.md` finding 943-03.

## 4. Inputs, named (never restated as KREW's own)

REGINALD's read and `REG-T-01` (KRE under $60, NOT FIRED at the 12/22 close, $0.61 away; REGINALD's to grade; its 12/22 read: KRE under $60 by 12/31 about 55%, unscored; KREW's plain rate and REGINALD's come from the same KRE history, so the two are not independent confirmation); HENRY's KRE bands (under $65 FIRED at the 12/10 close, under $62 FIRED at the 12/14 close, under $60 not fired through the 12/21 close: `AGENTS/HENRY/STATUS.md` § ACTIVE THRESHOLDS, read 12/22; its 12/22 grade not yet written); LIQUID 2026-12-21 (its STATUS § 1): "no funding call stands and no funding review stands" (announcement check titles only, through about 14:57 ET; no 12/22 line). REGINALD's bank-event lines of 2026-12-20 17:11 ET and its row of 2026-12-22 16:19 ET: § 3. TERRY holds construction. Will holds KRE puts: these odds are an input, never a position recommendation.

## 5. Retired claims (never revive without a new test)

| ID | Claim | Retired | Why |
|---|---|---|---|
| RC-01 to RC-10 | ten claims retired 12/03 to 12/10 (published levels, payroll-day reading, judged odds, Q3/Q21/Q24/Q32 applications) | 2026-12-03 to 12-10 | verbatim in `archive/THESIS_rotation_2026-12-21.md`, crc32 `13f79de5`; never revive without a new test |
| RC-11 | "Yields up, KRE down" as KREW's daily reading, and "KRE rising on yield-up days more than once" as an invalidator | 2026-12-18, v17 | the invalidator was MET (12/16 and 12/17, FRED). As a test it was weak: KRE rose on 46% of 604 yield-up days since 2022, so the condition is met in 97% of 20-session stretches by chance |

## 6. Version log (one line per version; the view and STATUS follow this)

| Version | When | $65 / $60 / $68.32 | What caused it |
|---|---|---|---|
| v0 to v16 | 2026-12-02 to 2026-12-17 | see archive | verbatim in `archive/THESIS_rotation_2026-12-20.md`, crc32 `a1cdaeac` |
| **v17** | 2026-12-18 16:30 ET | **YES / 45% / 2%, SUSPENDED** | the view ends as written: FRED's 12/17 yield (4.99 against 4.90) is the second KRE-up, yield-up day. Rewritten as a range view with no direction and a new list of what would change it; RC-11. Lines re-anchored at the 12/18 settled close $61.19 (45.4 / 2.4, 8 sessions); no new test. 12/17 share count 74.65M, no exit |
| v17, rule events | 2026-12-20 | YES / 45% / 2%, OFF | WILL_QUEUE 943 A and 950 A encoded in § 3a; verbatim in `archive/THESIS_rotation_2026-12-21.md`, crc32 `7fe50e3e` |
| **v18** | 2026-12-21 16:35 ET | **YES / 55% / 2%, ON** | § 3a restart: REGINALD's 12/21 16:21 ET row (no serious event open, nothing bank-wide, no restart to Will) and LIQUID's 12/21 line (no funding call or review; titles only, to about 14:57 ET) read at their files. Fresh anchor at the 12/21 settled close $60.70, ex-dividend ($0.471904): 55.9% / 1.5%, 7 sessions; no test moves either. Cautions: Huntington, CF Bankshares, LIQUID's limit, United Fidelity note. Share count 75.80M [12/18], no exit |
| v18, re-mark | 2026-12-22 16:34 ET | YES / 55% / 1%, ON | re-anchor at the 12/22 settled close $60.61 (55.6% / 1.2%, 6 sessions); no test moves either; no new version (moves under § 2's bar). 12/21 share count 68.65M (−7.15M), no exit |

## 7. Grading (how this file learns)

Each odds line resolves at the Thu 2026-12-31 settled close (KRE regular-session closes, Yahoo, checked against State Street): YES if any close from 12/04 to 12/31 reached the level, else NO. At that close KREW writes each line's outcome and its Brier score ((odds − outcome)², lower is better) beside the anchor's own score, here and in `workbook/OBSERVATIONS.tsv`. Over many versions this is the only test of whether § 2's weights beat the plain anchor; if they do not, the ladder's weights are wrong and the fix is Will's. The v3 lines are registered as KRW-01, KRW-02 and KRW-03 in `workbook/PREDICTIONS.tsv` (WQ-601 unit 4; Will's paste 20:41 ET, item 5); a later version re-marks those rows by the ledger's own rule, never edits them silently.
