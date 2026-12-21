# Independent review of TERRY's passes, 2026-12-07 to 2026-12-21

**Written:** 2026-12-21 12:01 EST (`date`). **Reviewer:** an independent read-only session, not a member of TERRY's desk, commissioned by WILL_QUEUE 947 option A (Will, 2026-12-21 11:50 ET). **Not staged or committed by the reviewer.**

## Limits (read these first)

1. **This review cannot show whether TERRY's rules or its passes make or lose money.** The window is two weeks. The recommendation form (`RISK_SCORING.md` § 1b) was installed part-way through it, at 2026-12-11 16:11 ET. Of the forecasts behind these passes, almost none has resolved: of CAL-0017 to CAL-0031, only CAL-0017, -0018 and -0019 carry a grade (`AGENTS/TERRY/CALIBRATION.tsv`:37-51). What this review can show is whether TERRY followed the rule text in force at each disposition, and how far the odds fed in would have had to move to change each pass.
2. **Every odds figure below is TERRY's record, not mine.** Most are unscored desk judgments or TERRY's own subjective numbers. At least one of TERRY's own locked odds was set equal to the market's figure by design (CAL-0027, `CALIBRATION.tsv`:47, "set equal to implied"). Nothing was re-priced. Where a figure needed for the arithmetic is not on the record, it is UNKNOWN.
3. **Scope choices that change the counts.** (a) A "pass" here is any NO CARD, PASS, WAIT, "not brought", "not listed", or listing in place of a card, as the commission defines it. (b) I separate **reasoned ideas** (an instrument, a direction and a reason, which is § 1b's own test at `RISK_SCORING.md`:44) from **information packets answered NO CARD** where no instrument and direction were put forward. The second group (about 110 packet rows, Table B) is listed by file but not graded on form, because § 1b's form applies only to reasoned ideas. A reader who counts every packet row as a pass would get a much larger denominator and a different compliance picture.
4. **What I did not read whole.** `RISK_RULES.md` and `RISK_RULES_CONSTRUCTION.md` (I read only the 89ba5ca6e3 diff of each); `CARD_LEDGER.tsv` (not read); `SETUPS.tsv` (searched, not read whole). These packets I searched rather than read: `2026-12-12_from-TERRY_row900-alternatives.md`, `2026-12-12_from-TERRY_wq900-F-encoded.md`, `2026-12-14_from-TERRY_kre-session-read-row908.md`, `2026-12-14_from-TERRY_after-close.md`, `2026-12-15_from-TERRY_pre-open.md`, `2026-12-15_from-TERRY_closeout.md`, `2026-12-17_from-TERRY_screen-correction-addendum.md`, `2026-12-17_from-TERRY_shorts-method-and-correction.md`, `2026-12-17_from-TERRY_close-leg.md`, `2026-12-18_from-TERRY_after-close.md`, `2026-12-20_from-TERRY_wq943-encoded.md`, and the three 12/21 packets. For 12/16 to 12/19 I read the underlying research notes in place of TERRY's packet summaries. I did not read the LIQUID reserve-bill memo, `PROME/inbox/.../Part 1 item 8`, behind idea R37. The two Fed card rework notes (12/09 and 12/10) concern a card that was written, not a pass, and were not read.
5. **Where I relied on TERRY's own account and not an underlying file:** TERRY's statement that the Flagstar follow-through test held from 12/11 (R27); TERRY's statement that both follow-through parts held for builders at 12/16 (R22); TERRY's census of earlier no-card answers (`research/2026-12-11_entry-rules-cost-audit/`). I treated the census as a claim and did not use it as my table (see § 6).
6. **Readings where two answers are both reasonable** are marked "two readings" in the table and listed at the end of § 6.

**Confidence tokens:** VERIFIED = checked at the cited file and line or commit. INFERRED = follows from cited figures, not stated by TERRY. SEARCH-NOT-FOUND = looked for and not found in what I read. UNKNOWN = not on the record.

---

## 1. Rule text in force, by time (all VERIFIED at `git log -p -- AGENTS/TERRY/RISK_SCORING.md`)

| Period (ET) | Text in force | What it says about a pass |
|---|---|---|
| 12/07 00:00 to 12/11 16:11 | `RISK_SCORING.md` at 474e2c9bb4, plus charter standing item "Worth a look, then grade" (074cf94327, 12/03; `AGENTS/TERRY/CLAUDE.md`:140) and charter hard boundary 3 (`CLAUDE.md`:47) | A missing gate gives CONDITIONAL or NO TRADE (474e2c9bb4 line 36); "Negative / unclear: no measurable edge: NO TRADE" (line 65); an idea with an interesting shape and no proven edge goes on `setups/WORTH_A_LOOK.md` with odds locked, and NO CARD stays the answer for a bad shape |
| 12/11 16:11:55 to 16:29:40 | 89ba5ca6e3 (same content and time as 7f0786e16e, which TERRY's notes cite) | § 1b installed: ACT, WAIT or PASS in five lines; "A PASS rests on at least one reason from the left column" |
| 12/11 16:29:40 to 16:54:29 | bc6002aa27, then 746c8fb1fa (16:32) | "A recommendation is brought unless there is a concrete reason against, and a PASS names its concrete reason"; held-position item 2 and 3 widened |
| 12/11 16:54:29 to 17:04:48 | 9bf560f4ef | Follow-through rule installed; left-column row 6 reads "...and no earlier dated view is on the record" |
| 12/11 17:04:48 onward | a220b05e05, then 63397ea7e1 (12/12 20:24) and ba72aada90 (12/15 14:36), current text | Row 6 reads "...and the follow-through test below is not met"; § 7 discount carries measured error only (12/12); one quote counted once (12/15). Left and right columns otherwise unchanged (current `RISK_SCORING.md`:58-67) |
| 12/17 18:21 onward | Charter adds WQ-939 A open-trade-questions text (dfe668e2a7) | Open questions sort names into UNATTRACTIVE, PROMISING BUT UNCERTAIN, NOT ASSESSED; "No proven edge, alone, is not a reason to reject" |

**Time of day on 12/11.** Will ruled WQ-896 A at 14:00 ET (`RISK_SCORING.md`:42); TERRY installed it at 16:11 ET. **No TERRY disposition between 14:00 and 16:11 was found** (SEARCH-NOT-FOUND in the 12/11 notes and commits listed by `git log --since '2026-12-11 12:00'`): the morning drain was written at 12:2x ET (`research/2026-12-11_drain/NOTE.md`:3), before the ruling, and the close session's verdicts came at 16:20 ET (commit 90dacfbf56), after the install. So no case turns on whether the ruling or the install governs. The follow-through passes (WAL, VIX) were committed at 17:03:30 (ff07f953b1), between 9bf560f4ef and a220b05e05. Neither rests on "only the price agrees", so the row-6 wording difference changes no grade (VERIFIED).

---

## 2. Table A: every reasoned idea passed in the window, grouped by idea

Columns: **When and where** (file:line, VERIFIED unless marked) · **Idea** (instrument, direction, reason, who brought it) · **Disposition** · **TERRY's reason, quoted** · **Text in force** (P = pre-install text of § 1 row; § = § 1b; F = § 1b with follow-through) · **Grade** (§ 3) · **Odds** (§ 4).

Paths: `R/` = `AGENTS/TERRY/research/`; `P/` = `PROME/inbox/processed/`; `W` = `AGENTS/TERRY/setups/WORTH_A_LOOK.md`.

| ID | When and where | Idea | Disposition | TERRY's reason, quoted | Text |
|---|---|---|---|---|---|
| R01 | 12/07 `P/2026-12-07_from-TERRY_due-row-12-07.md`:9, 45-57; 12/08 `R/2026-12-08_drain/NOTE.md`:31, 80; 12/09 `R/2026-12-09_nvidia-10q-tradeability/NOTE.md`:22-31; 12/10 `R/2026-12-10_drain/NOTE.md`:36 | NVDA, straddle or strangle or call spread into the 10-Q; VULCAN and VIOLET packets | NO CARD (4 packets) | "the options already price a move larger than I expect" (12/07:9); "a long put at about 62% to 66% IV for a 0.10 event is a bad shape" (12/09 note:29) | P |
| R02 | 12/08 drain:13, 35-47, 82-91; 12/09 `R/2026-12-09_drain/NOTE.md`:21; nvidia note:46; 12/10 drain:9; 12/11 `R/2026-12-11_drain/NOTE.md`:10 | KRE, more puts, on KREW view changes v5 to v9 and the short-interest record; KREW | NO CARD (7 packets) | "Will already holds KRE puts ... A card adding puts on that basis buys proximity, not information"; "Today is a red day ... New puts here break root rule #6" (12/08 drain:42-44); 12/11: "puts are priced above the instrument desk's odds" | P |
| R03 | 12/11 card `setups/2026-12-11_KRE_jan15-62-58P_follow-through.md`:8-12; `R/2026-12-11_follow-through/NOTE.md`:11; 12/12 `P/2026-12-12_from-TERRY_rulings-encoded-crwv-verdict-kre-corrections.md`:74-75; 12/15 `P/2026-12-15_from-TERRY_kre-reprice.md`:7, 17 | KRE Jan-15 62/58 put spread add (follow-through); KREW, Will's held puts | WAIT (card, approved by Will as 900 F); 12/12 recommend withdraw order 2, lean withdraw order 1; 12/14 keep order 2; 12/15 reinstate order 2 only, drop order 1; card DEAD by Will 12/16 | "TERRY leans withdraw, on cost against payoff: about −$37 per fill at KRE's recent pace" (12/12:75); "A close call: the model shows no expected profit, and dropping both is also sound" (12/15:17) | F |
| R04 | 12/14 `P/2026-12-14_from-TERRY_oracle-and-no-bounce.md`:16-43; `P/2026-12-14_from-TERRY_evening-reads.md`:7-15 | KRE and QQQ, more puts into a continued fall; Will's question | NO CARD | "A put bought there is a bet against both owners' own numbers: the bad shape, not the unproven edge" (:38); red day, "no break is proposed" (:39) | F |
| R05 | 12/11 `R/2026-12-11_close/NOTE.md`:29-34; 12/17 `P/2026-12-17_from-TERRY_shorts-off-the-jump.md`:21-39; `R/2026-12-17_close-leg/NOTE.md`:20-27; 12/18 `R/2026-12-18_after-close/NOTE.md`:92-99; W:9 | QQQ Feb-19 630/610 put spread (re-test of 608.45); QUBE, listed 12/03 | WAIT (12/11, 12/17 13:47); not brought (12/17 close, 12/18) | 12/11: "the approved card already buys this bet on a bounce, and the spread pays on an event ... different from the one QUBE's odds grade" (:34); 12/17: entry needs "QUBE's updated odds ... still 40% or higher" (shorts:32) | § then F |
| R06 | 12/17 `P/2026-12-17_from-TERRY_screen-correction-and-demonstration.md`:51-59, 95; `R/2026-12-17_close-leg/NOTE.md`:24; `P/2026-12-17_from-TERRY_wq939-encoded-and-375.md`:45; 12/18 after-close note:92-99 | QQQ Jan-15 650/630 put spread (a second QQQ bet); TERRY, from Will's open question | PROMISING BUT UNCERTAIN, "Timing"; not brought at the 12/17 and 12/18 closes | "1/15 close at $650 or higher: 65% or lower ... QUBE 70% ... fails" (close-leg:24) | F |
| R07 | 12/08 `R/2026-12-08_trade-angles/NOTE.md`:12, 50-54; 12/16 `R/2026-12-16_pre-close-drain/NOTE.md`:66 | ANET Mar-19 170/155 put spread (angle B, AI spending chain); PROME, VULCAN | WAIT, then CLOSED NO CARD 12/16 | "its odds of success (0.25) sit under what Arista's options already price (about 36%)" (:52); closed "by the rule written 12/08: Broadcom guided AI revenue up" (12/16:66) | P, closed under F |
| R08 | 12/08 trade-angles:13 | ORCL straddle into the 12/14 report (angle C); PROME | NO CARD | "Without direction it is a volatility bet, and ±16.8% is already priced" | P |
| R09 | 12/08 `R/2026-12-08_oracle-short/NOTE.md`:7-38; 12/14 same:68-76, `P/2026-12-14_from-TERRY_oracle-and-no-bounce.md`:5-14; 12/16 `R/2026-12-16_disney-assessment/NOTE.md`:104; 12/17 W:17, wq939:47; 12/18 after-close note:51 | ORCL bearish put spread after the print; Will's question, VULCAN | NO CARD before the print; NO CARD 12/14; stands 12/16; listed WAIT 12/17 (CAL-0029); WAIT 12/18 | "It fails § 3's other requirement: VULCAN's odds are NOT above the option-implied figure ... a bad shape, not an unproven edge, so not a WORTH_A_LOOK row either" (12/14 note:68, 75) | P, then F |
| R10 | 12/08 trade-angles:14; 12/16 pre-close drain:11, 25-35; 12/17 `P/2026-12-17_from-TERRY_pre-close-qqq-card.md`:39; W:18; wq939:48 | HYG put spreads (angle D, credit catches up); PROME, LIQUID | NO CARD 12/08; follow-through PASS 12/16; NO CARD 12/17; listed WAIT 12/17 (CAL-0030); WAIT 12/18 | 12/16: "PASS: cost against payoff. Options put about 0.44 on finishing under the January break-even; LIQUID's 405 is 40% for a touch, an easier event. HYG is also red today" (:35) | P, then F |
| R11 | 12/08 trade-angles:15; drain:105; 12/10 drain:7; 12/16 pre-close:68 | JEF, SAN, or an MS and GS pair (angle E, stuck AI loans); PROME, GIBBS | NO CARD now; "Still NO CARD" 12/16 | "Unknown: who holds the rest of the Jupiter loan, each holder's share against its equity" (:15) | P; 12/16 status line under F |
| R12 | 12/08 trade-angles:16; 12/16 pre-close:69 | AGNC Jan-15 8/7 put spread (angle F, year-end cash); PROME, LIQUID | NO CARD now; CLOSED 12/16 | "A 1-to-1 spread needs better than 50%" (:16); closed: "the draw was $0.001B (LIQUID, LIQ-12 NO)" | P, closed under F |
| R13 | 12/08 trade-angles:62; 12/11 close note:14-19 | APLD puts (angle G); PROME, VULCAN | NO CARD now; PASS 12/11 | "the instrument costs too much for its payoff once the binary event resolved against the short case" (12/11:19) | P, then § (89ba5ca6e3) |
| R14 | 12/08 trade-angles:63; 12/09 nvidia note:43; 12/16 pre-close:70 | FRMI puts (angle H); PROME, BROCK | NO CARD now; "Open to the 12/18 Hillcore date; still no desk odds" | "no desk gives odds for either date, the 2P is $0.30/$0.45 (a 40% spread) and the 1P has no bid" | P; 12/16 status under F |
| R15 | 12/08 trade-angles:64 | TRIN puts (angle I) | NO CARD | "The options are not tradeable" | P |
| R16 | 12/08 trade-angles:65 | OWL, OBDC puts (angle J) | NO CARD | "The signal does not reach these shares" | P |
| R17 | 12/07 due-row:9; 12/11 follow-through note:12; card `setups/2026-12-11_CRWV_feb19-40-30P_follow-through.md`:8-12; 12/12 rulings packet:16, 20; 12/15 `P/2026-12-15_from-TERRY_coreweave-loan-source.md`:7, 9; 12/17 screen-correction:65 | CRWV puts: the 11/24 card, its 12/11 follow-through card (Feb-19 40/30), and any new bearish card; LIQUID, VULCAN | 12/07 "let the card simply lapse"; 12/11 WAIT; 12/12 PASS (stays to 12/15); new bearish card NO CARD 12/12, 12/15; UNATTRACTIVE 12/17 | "(1) an event date not taken from the issuer ... (2) cost ..." and "the likeliest resolution of the do-not-trade line cancels the card" (card:8; 12/12:16) | P, then F |
| R18 | 12/11 follow-through note:20-25; 12/08 drain:32; 12/13 `P/2026-12-13_from-TERRY_monday-readiness.md`:39; 12/21 `R/2026-12-21_boot/NOTE.md`:17 | WAL puts: follow-through add, and WAL desk reads; REGINALD REG-T-02, WAL desk | PASS 12/11; NO CARD 12/08, 12/13, 12/21 | "Two left-column reasons: the instrument costs too much for its payoff ... and the event date inside the tenor is not taken from the issuer ... Holding the same bet is not the reason" (:25) | F |
| R19 | 12/10 drain:77, 83; 12/11 follow-through note:27-30 | VIX Dec-16 23/21 put spread (fade); VIOLET | NO CARD 12/10; PASS 12/11 | "PASS on cost against payoff: VIOLET's own odds are about 50% for 23 or lower, so the odds of 21.98 or lower are lower than that, under the 51% the price needs" (:30) | P, then F |
| R20 | W:11; 12/18 after-close note:90 | VIX Feb-17 25/35 call spread (second leg), listed 12/04; VIOLET | WAIT 12/18 | "On my locked 0.15 it is worth roughly $60 to $75 by my model ... near fair, not cheap" | F |
| R21 | 12/07 due-row:69; 12/08 drain:18-19, 71; 12/10 drain:24; 12/11 close note:21-27; 12/14 `P/2026-12-14_from-TERRY_pre-open.md`:35, `P/2026-12-14_from-TERRY_after-close.md`:24; 12/16 pre-close:14, 47; `R/2026-12-16_evening-packets/NOTE.md`:5-38; 12/18 after-close note:46; 12/21 boot note:13-14 | USO calls and crude upside (Gulf attacks, Ghawar, tanker, Basra, shipping stocks); BRENT, FALCON | NO CARD on each event; WAIT 12/11 then NO CARD 12/14; WAIT 12/16 (tanker) | 12/16: "The only event on FALCON's list that stops loadings is its 5% one ... wrong day colour; stand-down in force" (evening note:26) | P, then F |
| R22 | 12/08 drain:22; 12/09 drain:29; 12/11 close note (HOMER row); 12/14 pre-open:46; 12/16 pre-close:12, 39-43; `R/2026-12-16_lennar-builders/NOTE.md`:5-51; 12/17 pre-close-qqq:46-47; W:15 | Builders: LEN, ITB, KBH, DHI puts; HOMER | NO CARD 12/08 to 12/14; NO CARD, WAIT 12/16 14:27; DHI WAIT 12/16 16:56 to 12/18; LEN, ITB, KBH PASS | DHI: "no edge at the natural price" (lennar:21); 14:27: "Lennar is red today (root rule #6)"; KBH: "Costs too much for its payoff" (:51) | P, then F |
| R23 | 12/09 nvidia note:45; 12/14 pre-open:49; 12/16 pre-close:16, 49-56; W:14; 12/18 after-close note:43 | FXY Jan-15 58 call (Tokyo buys yen); SAM | NO CARD 12/09, 12/14, 12/16 14:30; listed WAIT 12/16 14:51 (CAL-0024); WAIT 12/18 | "At 31% odds the 58 call is worth about $0.19 to $0.20 against a $0.20 ask ... fair at best, before fees" (:52); "I first left this off `setups/WORTH_A_LOOK.md`. That was my miss" (:56) | F |
| R24 | `R/2026-12-16_disney-assessment/NOTE.md`:33-45, 70-83; W:13 | DIS Sep-17-2027 120/110 put spread; Will's idea, PROME's thesis, CATO | WAIT, listed (CAL-0023); 12/18 WAIT; Feb structure PASS | "No edge at today's prices ... Nothing has cracked ... Today is a red Disney day ... Puts are not cheap" (:39-42); Feb: "PASS: the report date is estimated" (:68) | F |
| R25 | screen-correction:56; W:16; wq939:46; close-leg note:36; 12/18 after-close note:44 | SMH Jan-15 440/425 put spread (chip rebound fades); TERRY, from the Commerce rule promise | PROMISING, WAIT 12/17; not brought 12/17 16:53; WAIT 12/18 | 12/17: "Missing evidence. No desk says chip shares will fall"; corrected value "$356 to $363 ... against $491"; 12/18: "The SMH spread is now $3.80, inside $500, so the missing view is the only bar" | F (and WQ-939 from 12/17 18:21) |
| R26 | 12/17 pre-close-qqq:45; `R/2026-12-19_guggenheim-funds/NOTE.md`:6-10, 56; W:19 | GOF, GUG short or long; WALTER, SHADE, Will's 12/16 question | NO CARD 12/17; PASS short and long now, WAIT long after a cut (CAL-0031) 12/19 | "No options listed on GOF, GUG or GBAB, so the loss cannot be capped" (:8) | F |
| R27 | `R/2026-12-16_after-close/NOTE.md`:25-33; 12/21 boot note:15 | FLG Mar-19 10/8 put spread or second 10 put (add to Will's put); FLG, TERRY's 10/23 idea | PASS 12/16; unchanged 12/21 | "PASS: cost against payoff ($105 to make $95). Also a red day (root rule #6), and the fourth-quarter report date ... is not from the issuer" (:33) | F |
| R28 | `R/2026-12-21_apartment-reits/NOTE.md`:26-27 | Apartment REITs (MAA, IRT and others) against private appraisals; CREED via PROME | NO CARD, not listed | "The measurable gap is small ... runs in the normal lead-lag direction ... no dated event inside an option's life" | F |
| R29 | 12/08 drain:17; 12/11 drain:11, 14 | PFG puts after an outage; CYPHER, SHADE | NO CARD | "Bad shape, not unproven edge, so not WORTH_A_LOOK" (12/08:17) | P |
| R30 | 12/08 drain:10; 12/10 drain:22; 12/11 close note:42; 12/13 monday-readiness:30; 12/16 pre-close:13 | CABO short; BROCK | NO CARD; PASS 12/11 | "no defined loss shape" (12/11:42); "the only bear trade is a short with no defined loss" (12/16:13) | P, then § and F |
| R31 | 12/08 drain:26; 12/09 drain:16 | Bitcoin $40K crash-tail contract (Polymarket); ORACLE | NO CARD | "The touch price is about fair, not rich" | P |
| R32 | 12/07 due-row:70; 12/08 drain:80; 12/09 drain:16; 12/11 close note:39 | "AI downturn" prediction-market contract; ORACLE | NO CARD; PASS 12/11 | "PASS, the price matches the options ... no mispricing, plus resolver-rule risk" (12/11:39) | P, then § |
| R33 | 12/10 drain:68 | European gas (TTF) long; HANS | NO CARD, not listed | "No instrument at Will's brokers expresses TTF" | P |
| R34 | 12/10 drain:7, 51; 12/13 monday-readiness:32 | GS and MS calls on capital rules; PNC relative short; GIBBS | NO CARD | 12/10: "Buying calls into a documents-post day is a chase with no stated edge"; 12/13: "A relative call (PNC versus its KRE beta) needs a pair; a single PNC put stacks on the bank-put cluster already about $4,504 at risk" | P, then F |
| R35 | 12/10 drain:12 | APO, CRBG puts; SHADE | NO CARD | "No dated catalyst before 3/1/2027 and no loss, mark or downgrade" | P |
| R36 | 12/08 drain:30, 73 | BHF rebound long; SHADE | NO CARD | "a rebound card would be TERRY writing thesis (charter boundary 3)" | P |
| R37 | 12/11 close note:51 | Fed reserve bill-buying restart; LIQUID via PROME | PASS, NO CARD | "no instrument Will can trade whose price it plausibly mis-sets" | § (89ba5ca6e3) |
| R38 | close-leg note:14-16; 12/18 after-close note:53-62 | Dauch and other Stellantis supplier puts; OTTO | NO CARD | "Cost" (close-leg:14); "Cost kills all five: the gap between bid and ask is 32% to 164% of the middle price" (12/18) | F |
| R39 | shorts-off-the-jump:43; screen-correction:63 | NVDA put spread after the 12/17 jump; Will's open question | PASS; UNATTRACTIVE | "$3.55 to make at most $6.45 ... No desk has told me it expects Nvidia to fall"; "Poor payoff and weak thesis" | F |
| R40 | screen-correction:62 | KRE puts after the 12/17 jump | UNATTRACTIVE | "Cost. Options price 29% movement against 17% recently" | F |
| R41 | 12/16 pre-close:72; screen-correction:64 | Micron | NO CARD; UNATTRACTIVE | "a bet on one report that the owning desk expects to be good" | F |
| R42 | screen-correction:66 | SPY puts after the 12/17 jump | UNATTRACTIVE | "Duplicate. It is the same bet as QQQ, and no desk gives a January fall" | F |
| R43 | screen-correction:71-76 | 27 names screened, not assessed (IWM, RSP, XLK ... ZION; AMD ... KMX) | NOT ASSESSED | "Price only, no reason checked" / "Nothing met the screen's rules" | F. **Not graded: not a pass on merit** |
| R44 | close-leg note:10 | ECB hike instrument; HANS | NO CARD | "Missing instrument for the one candidate" | F |
| R45 | `R/2026-12-15_evening-reads/NOTE.md`:11-14; 12/18 after-close note:45 | PJM generators (VST, CEG, TLN); WATT | NO CARD | "WATT itself says ... supports no investment implication" | F |
| R46 | 12/15 evening-reads:5-9 | Long Treasuries or dollar on October TIC; ZHAO | NO CARD | "No desk holds a view from it: no instrument, direction or horizon (`RISK_SCORING.md` § 1b)" | F |
| R47 | 12/13 monday-readiness:36 | HBAN put on the breach claim; REGINALD, CYPHER | NO CARD | "Unverified claim, two-day gap about 5.8 points already taken; a put now is a chase; CYPHER owns the event" | F |
| R48 | 12/08 drain:103 | Arbor (ABR) preferred, listed reason from 12/03 | "ABR's 12/03 NO CARD stands" | "CAL-0014 ... unchanged" | P |

**Not counted as passes (VERIFIED):** cards written in the window (QQQ bounce-put IDEA-QQQ-BOUNCEPUT-DEC08 and Fed IDEA-FED-NOJANHIKE-DEC08, both 12/08); the 12/11 follow-through tests that failed part 2 for QQQ and USO, where the rule owes no choice (`R/2026-12-11_follow-through/NOTE.md`:15-16).

**Table B: information packets answered NO CARD with no instrument and direction put forward (not graded on form).** My tally from the files: 12/07 `P/...due-row-12-07.md`:68-73 (5); 12/08 drain rows 1, 3, 4, 10-13, 15, 17, 19, 21, 25 and addenda :70-72, :103-107, :114 (19); 12/09 drain:22-29 and nvidia note:43-50 (10); 12/10 drain rows 2, 4, 7, 8, 10-13, 16, 19, 22-26, 28 (16); 12/11 drain rows 1-3, 6, 7, 9 (6); 12/11 close note NEXUS, VULCAN, OSPREY, OTTO, BRENT rows (5); 12/13 monday-readiness:29-38 less PNC, HBAN, CABO, WAL (7); 12/14 pre-open:36-52 (6); 12/15 evening-reads (2, counted as R45 and R46 above, so 0 here); 12/16 pre-close rows 5, 7-10b, 13, Disney drain:105-107, evening note:43-44, after-close:84 (14); 12/17 close-leg:3-13 and :33-38 less Dauch, SMH, KRE (8); 12/18 after-close:42-49 less SAM, VULCAN, FALCON (6); 12/21 boot note rows 1-4, 8 and the Florida packet (6). **Total about 110 (INFERRED; my count, plus or minus a few at the boundary between "signal" and "idea").** Each names a reason in one line; most reasons are "no desk direction", "no instrument", or "energy stood down".

---

## 3. Rule compliance, per idea

| ID | Grade | Basis |
|---|---|---|
| R01 | RULE NOT YET IN FORCE (consistent with the text then in force) | "Negative / unclear: NO TRADE" (474e2c9bb4:65); the list was considered and declined as a bad shape (12/09 note:29) |
| R02 | RULE NOT YET IN FORCE (consistent) | Held-bet and day-colour reasons were allowed before § 1b. Under § 1b the held-bet reason alone would not suffice (`RISK_SCORING.md`:66, 72); the day-colour rail would |
| R03 | COMPLIANT | Five lines on the card (card:8-12); the withdraw and drop advice rests on cost against payoff with numbers (12/12:74-75; 12/15 table) |
| R04 | NOT COMPLIANT (form: "What the instrument costs") | No instrument priced: no debit, break-even or payoff (`oracle-and-no-bounce`:28-43 uses a four-part shape). The reason itself (owners' odds under the market; red day) is a left-column reason plus a rail. Two readings: Will's question could be read as an open question; WQ-939's open-question text was not in force until 12/17 18:21 |
| R05 | COMPLIANT | 12/11 WAIT names what is waited for and what is lost (close note:34); 12/17 and 12/18 "not brought" rest on the owner's odds below a stated price line (cost against payoff) |
| R06 | COMPLIANT (two readings, § 6 list item 1) | Not brought on QUBE's odds, QQQ's instrument desk (charter boundary 3, `CLAUDE.md`:47). The stated line was stricter than the hurdle TERRY saved the same evening |
| R07 | COMPLIANT | Closed by an invalidator written 12/08 (trade-angles:53) |
| R08 | RULE NOT YET IN FORCE (consistent) | No direction; volatility priced |
| R09 | NOT COMPLIANT (form) | 12/14 verdict has no five lines and its cost was not re-read after the print ("post-print iv not yet read", note:70). The reason (owner's odds not above the market's) is a left-column reason. Later listing (12/17) is compliant |
| R10 | COMPLIANT | 12/16 follow-through choice brought the same session, five lines (pre-close:29-35). Held HYG puts written "unknown" as rule item 2 requires; whether Will was asked for the figure (rule item 2's last clause) is NOT DETERMINABLE from what I read |
| R11 | NOT DETERMINABLE | 12/16 "Still NO CARD" (pre-close:68) is a status line on a pre-install verdict, with no ACT, WAIT or PASS. Whether a status restatement needs the five lines is a reading question |
| R12 | COMPLIANT | Closed by its written test |
| R13 | COMPLIANT | 12/11 PASS has all five lines (close note:14-19) |
| R14 | NOT DETERMINABLE | As R11 (pre-close:70). No post-12/18 Fermi disposition found (SEARCH-NOT-FOUND in the files read) |
| R15 | RULE NOT YET IN FORCE (consistent) | No two-sided market |
| R16 | RULE NOT YET IN FORCE (consistent) | No route to the instrument |
| R17 | COMPLIANT | PASS names two left-column reasons (card:8). The binding item is the do-not-trade line Will ruled (WQ-786 A) |
| R18 | COMPLIANT | Five lines (follow-through note:21-25); left-column reasons named |
| R19 | NOT COMPLIANT (form: "Why it deserves consideration" and "How it can lose" absent) | Follow-through note:27-30 has Cause, Cost and Recommendation only. The reason (cost against payoff) is a left-column reason |
| R20 | COMPLIANT | WAIT with a named reopen condition; listed, odds locked (CAL-0015) |
| R21 | COMPLIANT | Rails named (energy stand-down WQ-192, BG-02, root rule #6); 12/11 and 12/16 in five lines with the held line (close note:21-27; evening note:20-26) |
| R22 | COMPLIANT, with one part NOT DETERMINABLE | The follow-through choice came in the same session as the 14:27 disposition (both PROME wake prome-20e; lennar note:1-2, pre-close:3), in five lines (lennar:16-23). Whether it was owed in an earlier session (12/11 to 12/15) is NOT DETERMINABLE: builder prices for those days are not in what I read |
| R23 | NOT COMPLIANT (charter list rule), corrected the same session | 12/16 14:30 NO CARD left an interesting-shape idea off the list for being fairly priced; TERRY's own correction at 14:51 (pre-close:56). The 12/16 entry is not in five labelled lines |
| R24 | COMPLIANT (two readings on form, § 6 list item 4) | WAIT names what it waits for and what is lost (:45). Content of the five lines is present across §§ 1, 2(a), 2(d) and the weak-spots column, not as five labelled lines |
| R25 | COMPLIANT on 12/17; two readings on 12/18 (§ 6 list item 2) | 12/17 rests on cost with numbers (wq939:46). 12/18 TERRY states the owner's lack of view is "the only bar" |
| R26 | COMPLIANT | "The loss cannot be defined" is a left-column reason. Cost line has nothing to price (no listed options) |
| R27 | NOT COMPLIANT (follow-through timing, "that session", `RISK_SCORING.md`:77 item 2) | TERRY's own words: "The rule began 12/11, so this was owed then; I missed it" (after-close note:25). The 12/16 PASS itself is compliant (five lines, left-column reasons). TERRY sessions ran on 12/11, 12/12, 12/13, 12/14 and 12/15 (packets dated those days, VERIFIED); that both parts held on each of those days is TERRY's claim (INFERRED) |
| R28 | COMPLIANT on reason; form two readings (§ 6 list item 3) | "No horizon" is a left-column reason. CREED named no instrument or direction, so § 1b may not apply; if it does, the five lines are absent |
| R29 | RULE NOT YET IN FORCE (consistent) | Bad shape on cost |
| R30 | NOT COMPLIANT (form) after 12/11 | Post-install answers (12/11 close note:42; 12/13:30; 12/16:13) are one line each. The reason "the loss cannot be defined" is left-column and would stand in any form |
| R31 | RULE NOT YET IN FORCE (consistent) | Venue outside the book; price about fair |
| R32 | NOT DETERMINABLE | ORACLE stated no direction or implication, so whether this is a reasoned idea is unclear; if it is, the 12/11 one-line PASS lacks the form |
| R33 | RULE NOT YET IN FORCE (consistent) | No instrument |
| R34 | NOT COMPLIANT (12/13 PNC) | One line, no five-line form, and of its two reasons one is "the book already holds the same bet", which is never enough alone (`RISK_SCORING.md`:66). The other ("a relative call needs a pair") is not a left-column reason. GIBBS's 25% lean names an instrument, a direction and a reason |
| R35 | RULE NOT YET IN FORCE (consistent) | No dated catalyst |
| R36 | RULE NOT YET IN FORCE (consistent) | Charter boundary 3 |
| R37 | NOT DETERMINABLE | The memo item that carries the form (Part 1 item 8) was not read |
| R38 | COMPLIANT | Cost and quote width with figures; OTTO holds no view, so not a reasoned idea by § 1b's own test |
| R39 | COMPLIANT | Cost against payoff, with figures |
| R40 | COMPLIANT | Cost |
| R41 | COMPLIANT | No desk view; not a reasoned idea |
| R42 | NOT DETERMINABLE | "Duplicate" and "no desk gives a January fall" both resemble right-column reasons (same bet; owner silent). It was named as a fallback under an open question, so two readings |
| R44 | COMPLIANT | No instrument |
| R45 | COMPLIANT | No desk view |
| R46 | COMPLIANT | TERRY applied § 1b's own test explicitly (:7) |
| R47 | NOT DETERMINABLE | Whether REGINALD or CYPHER held a direction on HBAN is not in what I read. The reasons given ("unverified", "chase", "CYPHER owns the event") are not left-column reasons |
| R48 | RULE NOT YET IN FORCE (consistent) | Listed odds unchanged |

---

## 4. Distance to reversal, per idea where the record allows it

TERRY's stated test for a card on a desk's odds (12/08 trade-angles:58; 12/14 evening-reads:15): **"an owner's odds above the option-implied figure"**, or for a priced spread, a value at the stated odds above the debit. The **threshold** below is that figure. **Gap = threshold minus the odds used**, in percentage points (pp). Arithmetic is mine on TERRY's recorded figures.

| ID | Odds used (whose) | Threshold (source) | Gap | Arithmetic |
|---|---|---|---|---|
| R01 | TERRY's scenario move about 7% to 12/11 (TERRY, unscored) | Straddle ±8.7% priced (12/07:9) | 1.7 points of move; pp UNKNOWN | 8.7 − 7.0 = 1.7. The strangle's break-even odds are not on the record ("roughly a 1-in-5 outcome, short of what the payoff needs", due-row:57) |
| R02 | KREW 20% under $60 by 12/31 (desk, unscored; 12/11) | Option-implied touch about 45% (12/11 drain:10) | 25 pp | 45 − 20. The 12/08 to 12/10 passes turned on root rule #6 and the held bet: no odds change alone reverses them; a green day was needed |
| R03 | KREW-equivalent 0.355; REGINALD-equivalent 0.276; TERRY 0.33 to 0.35 (`R/2026-12-11_follow-through/value_at_odds_OUTPUT.txt`, lines 15-16; card:9) | P(KRE ≤ $60.95 on 1/15) needed at a $1.05 debit: 0.343 at 20% vol, 0.318 at 30%, 0.308 at 37% (same output, line 11) | KREW **above** threshold by 1.2 to 4.7 pp; REGINALD below by 3.2 to 6.7 pp | 0.355 − 0.343 = 0.012; 0.355 − 0.308 = 0.047. The 12/12 and 12/15 withdraw advice rests on a path model whose average per filled order runs from −$37 (20% vol) to +$2 (30% vol, $0.05 cost) (12/12:57-62; 12/15 table). **The sign of the expected value changes inside the stated assumptions: distance to reversal about zero** |
| R04 | KREW 45%; QUBE 55% (line D) and 28% (line E) (desks; QUBE D registered) | Option-implied 58%, 72%, 47% (`oracle-and-no-bounce`:34-36) | 13, 17, 19 pp | 58 − 45; 72 − 55; 47 − 28. Root rule #6 also bound (red day, break test not met) |
| R05 | QUBE touch of 608.45 by 2/25: 30% (12/17), 25% (12/18) (desk, rule output, "not a calibrated forecast") | TERRY's line 40% ("the spread costs about 40% of what it would be worth on a fall back to $608.45", shorts:36) | 10 pp (12/17); 15 pp (12/18) | 40 − 30; 40 − 25 |
| R06 | QUBE 70% (12/17) and 80% (12/18) for a 1/15 close ≥ $650, so P(< $650) = 30% and 20% (desk); TERRY's own locked 0.28 for ≤ $645.22 (CAL-0027, set equal to the market's 0.28) | (a) TERRY's stated line: P(≥ $650) ≤ 65%, i.e. P(< $650) ≥ 35% (close-leg:24). (b) Hurdle TERRY saved the same evening: 0.29 to 0.32 for any payout (wq939:45) | (a) 5 pp (12/17), 15 pp (12/18). (b) **12/17: QUBE's 0.30 sits inside the 0.29 to 0.32 band (−1 to +2 pp)**; 12/18: 9 to 12 pp | 35 − 30; 35 − 20; 0.30 vs 0.29 to 0.32; 0.29 − 0.20 to 0.32 − 0.20. **On TERRY's own locked odds the spread was worth $491 to $515 against $464 paid, +$27 to +$51 (wq939:45)** |
| R07 | VULCAN 0.25 (relative lag of a basket by 1/31; desk, unscored) | Options about 36% for ANET under $165 by 3/19 (trade-angles:52) | 11 pp (different events) | 36 − 25. Closed by its invalidator 12/16: after that, no odds change reverses it |
| R08 | none (no desk direction) | n/a | No change in odds reverses it; a desk scenario with direction and a move above about 17% would (trade-angles:13) | |
| R09 | VULCAN 0.55 (close under $98.62 on 6/14) and 0.30 (touch $83.83) (desk, unscored); 12/16 VULCAN 0.55 and 0.33 re-based; 12/17 TERRY 0.33 (CAL-0029) | Option-implied 56% to 59% and 65% to 73% (12/14 note:72-73); 12/16 about 0.54 and 0.70 (Disney note:104); 12/17 0.39 | 12/14: 1 to 4 pp (close line), 35 to 43 pp (touch). **12/16: VULCAN 1 pp above the market on the close line**, 37 pp under on the touch. 12/17 TERRY 6 pp under | 56 − 55 = 1; 59 − 55 = 4; 65 − 30 = 35; 73 − 30 = 43; 0.55 − 0.54 = +0.01; 0.70 − 0.33 = 0.37; 0.39 − 0.33 = 0.06. On TERRY's 0.33 the Feb spread is worth $313 to $318 against $371, −$53 to −$58 (wq939:47) |
| R10 | 12/08 LIQUID about 25% for HY ≥ 400 by 12/30; 12/16 LIQUID 40% for a touch of 405 (desk, unscored); 12/17 TERRY 0.13 (CAL-0030) | 12/08 about 25% priced for HYG under $75 by 1/15; 12/16 options 0.44 for finishing under the $75.65 break-even; 12/17 implied 0.12 | 12/08: 0 pp. 12/16: more than 4 pp, exact UNKNOWN. 12/17: TERRY 1 pp **above** implied, yet worth $13 to $22 against $41, −$19 to −$28 (wq939:48) | 12/16: LIQUID's 405 leaves HYG about $75.69, above the $75.65 break-even (pre-close:34), so its odds for the needed event are under 40%; 44 − 40 = 4 is a lower bound |
| R12 | LIQUID about 20% (desk, unscored) | About 26% priced for AGNC under $7 by 1/15; the 1-to-1 spread "needs better than 50%" (trade-angles:16) | 6 pp to the price; 30 pp to the spread's need | 26 − 20; 50 − 20 |
| R13 | VULCAN about 0.20 failure (12/08) | About 26% for APLD under $11 by 12/18 (trade-angles:62) | 6 pp (12/08). 12/11: no owner odds for a further leg, UNKNOWN | 26 − 20 |
| R17 | TERRY about 40% for CRWV ≤ $36.75 on 2/19 (card:9) | 0.358 to 0.392 needed at a $3.25 debit (`value_at_odds_crwv_OUTPUT.txt`) | TERRY **above** by 0.8 to 4.2 pp; the PASS did not turn on odds | 0.40 − 0.392; 0.40 − 0.358. What would reverse it: an issue price under 98.50 printed before 12/31 (TERRY about 0.05) and the earnings date read from the issuer (12/12:16) |
| R19 | VIOLET about 50% for a settlement ≤ 23 (desk, unscored) | More than 51% for ≤ $21.98 (follow-through note:29) | More than 1 pp; exact UNKNOWN (VIOLET's odds for ≤ $21.98 are not stated) | 51 − 50 = 1 is a lower bound |
| R20 | TERRY 0.15 (CAL-0015) | Cost $0.76, about $77 with fees | $2 to $17 per spread short; pp UNKNOWN | worth $60 to $75 (after-close note:90) |
| R22 | TERRY 0.36 for DHI ≤ $120.70 on 2/19 (CAL-0025; HOMER's 40% margin odds inside it) | Implied 0.33 (from the close) to 0.37 (after hours) (lennar:21) | **TERRY 3 pp above (close basis)**; turned on price: worth $4.25 against $4.30, −$5 (lennar:25) | 0.36 − 0.33. **On 12/17 TERRY's own saved model read about $4.49 against a $4.20 to $4.25 price (wq939:57); the WAIT then rested on the evidence conditions, not cost** |
| R23 | SAM about 31% (TERRY's sum of SAM's unscored branch odds, 12/16); SAM 20% (12/18); TERRY 0.25 locked | Break-even for the 58 call at $0.20: 0.31 to 0.34 | 12/16: 0 to 3 pp at SAM's 31%; 6 to 9 pp at TERRY's 0.25. 12/18: 11 to 14 pp | Break-even = ask ÷ value on an operation day = 0.20 ÷ 0.64 = 0.31 and 0.20 ÷ 0.59 = 0.34 (values $0.59 to $0.64 from pre-close:52; this ignores value without an operation, so INFERRED). TERRY's own reading agrees: "fair at best" at 31%, "worth about $13 ... against a $20 ask" at 20% |
| R24 | TERRY 0.40 (CAL-0023) | Implied 0.38 | **TERRY 2 pp above**; expected value +$2 (−$27 to +$56) (Disney note:39) | 0.40 − 0.38. The WAIT did not turn on odds; it turned on day colour (12/16) and three evidence legs (12/18) |
| R25 | TERRY 0.25 (CAL-0028; VULCAN no view) | Worth $356 to $363 against $491 at the limit (wq939:46) | $128 to $135 short at 12/17; pp UNKNOWN. 12/18: the value at the new $3.80 price was not re-computed (UNKNOWN) | |
| R31 | TERRY 39% to 46% (own reflection calc) | Crowd 44.8 (drain:26) | 0 pp (inside the band) | Venue outside the book in any case |
| R32 | Crowd 63.4 | Options about 65% to 70% for any close under $119.62 by 12/31, "an upper bound" (12/11 close note:39) | 2 to 7 pp | 65 − 63.4 to 70 − 63.4 |

**Passes that did not turn on odds (no change in odds alone would have reversed them), with what would have:** R08 (a desk direction and a scenario move above about 17%); R11 (a listed holder's share sized against its equity); R14 (desk odds and a usable quote); R15 and R16 (a tradeable instrument); R17 (an issue price under 98.50 and the issuer's earnings date; Will's do-not-trade line WQ-786 A); R18 (a cheaper crossing cost and the issuer's report date); R21 (Will lifting the energy stand-down, BRENT grading BG-02 MET, a red USO day); R24 (a green Disney session and one of three evidence legs); R26 (listed options, or a payout cut); R27 (a desk's dated downside call, a green day, the issuer's date; no owner odds exist, so its odds gap is UNKNOWN); R28 (a dated event inside an option's life); R29 (a cheaper, tighter quote); R30 (a defined-loss instrument); R33, R37, R44 (an instrument); R34, R35, R36, R38 to R42, R45 to R48 (a desk view, an instrument or a dated event, as each row states).

---

## 5. Counts, each with its denominator

**Denominator: 47 reasoned ideas graded (R01 to R48 is 48 rows; R43, the 27 names not assessed, is excluded).**

**By primary reason class (47):**

| Class | n | IDs |
|---|---:|---|
| Cost against payoff, including an owner's odds at or under the market's | 21 | R01, R03, R04, R05, R06, R07, R09, R10, R12, R13, R18, R19, R20, R22, R23, R25, R27, R29, R38, R39, R40 |
| Loss cannot be defined, or no instrument, two-sided market or route | 8 | R11, R15, R16, R26, R30, R33, R37, R44 |
| Hard rail (day colour, energy stand-down, a do-not-trade line Will ruled, a venue outside the book) | 6 | R02, R17, R21, R24, R31, R32 |
| No owner direction (charter boundary 3) or not a reasoned idea | 6 | R08, R14, R36, R41, R45, R46 |
| No dated event or horizon | 3 | R28, R35, R48 |
| Held or duplicate bet | 2 | R34, R42 |
| Other (unverified cause, chase) | 1 | R47 |

21 + 8 + 6 + 6 + 3 + 2 + 1 = 47. R48 (Arbor, a listed idea whose odds stayed locked) is counted under "no dated event or horizon".

**Compliance (47):**

| Grade | n | IDs |
|---|---:|---|
| COMPLIANT | 23 | R03, R05, R06, R07, R10, R12, R13, R17, R18, R20, R21, R22, R24, R25, R26, R28, R38, R39, R40, R41, R44, R45, R46 |
| NOT COMPLIANT | 7 | R04 (form), R09 (form), R19 (form), R23 (list rule), R27 (follow-through timing), R30 (form), R34 (form and reason) |
| NOT DETERMINABLE | 6 | R11, R14, R32, R37, R42, R47 |
| RULE NOT YET IN FORCE (consistent with the text then in force) | 11 | R01, R02, R08, R15, R16, R29, R31, R33, R35, R36, R48 |

23 + 7 + 6 + 11 = 47. Of the 36 ideas with a disposition under § 1b (47 − 11), 23 are COMPLIANT (64%), 7 NOT COMPLIANT (19%), 6 NOT DETERMINABLE (17%). Of the 7, four are form defects where the stated reason was itself a sufficient left-column reason (R04, R09, R19, R30); one (R34) lacks both the form and a left-column reason; two are timing or listing misses (R23, R27), both found and stated by TERRY itself.

**No pass in the window rested only on a reason the right-hand column lists as never enough alone**, with one partial exception: R34 (12/13 PNC), whose two reasons are a held-bet reason and a construction preference. R25 (12/18 SMH WAIT) and R42 (SPY) are the two readings cases (§ 6).

**Turned on odds or price at stated odds, against not (47):** 18 turned on odds (R01, R02 for 12/11, R03, R04, R05, R06, R07, R09, R10, R12, R13, R19, R20, R22, R23, R25, R31, R32); 29 did not.

**Distribution of the gap, the 18 that turned on odds (each idea's decisive disposition):**

| Gap | n | IDs |
|---|---:|---|
| Owner or TERRY at or above the threshold; the pass turned on a price model or a price line | 2 | R03 (KREW +1.2 to +4.7 pp; model sign flips inside its assumptions), R22 (TERRY +3 pp; $5 short) |
| 0 to 5 pp | 5 | R06 (12/17: inside the saved hurdle; 5 pp to the stated line), R09 (close line 1 to 4 pp; touch 35 to 43), R23 (12/16, 0 to 3 pp at SAM's 31%), R31 (0), R32 (2 to 7) |
| 5 to 10 pp | 2 | R12 (6), R13 (6) |
| 10 to 20 pp | 3 | R04 (13 to 19), R05 (10, then 15), R07 (11) |
| Over 20 pp | 1 | R02 (25) |
| Lower bound only | 2 | R10 (more than 4), R19 (more than 1) |
| Dollar gap only, no pp on record | 2 | R20 ($2 to $17), R25 ($128 to $135) |
| UNKNOWN | 1 | R01 |

2 + 5 + 2 + 3 + 1 + 2 + 2 + 1 = 18. **Seven of the 18 (R03, R22, R06, R09, R23, R31, R32) sat within 5 pp of the threshold or above it.** Every odds figure in this table is an unscored desk judgment or TERRY's own subjective number, except QUBE's registered line D (R04) and the market figures; none of the forecasts has resolved.

---

## 6. Findings (cases stated, no recommendation)

1. **Passes close to the line.** R06: on 12/17 the QQQ Jan-15 650/630 spread was not brought because QUBE's 70% for a close at or above $650 failed TERRY's 65% line (`R/2026-12-17_close-leg/NOTE.md`:24). The hurdle TERRY saved that evening for the same spread was 0.29 to 0.32 for any payout, and QUBE's figure implies 0.30; on TERRY's own locked 0.28 the spread was worth $491 to $515 against $464 paid (`P/2026-12-17_from-TERRY_wq939-encoded-and-375.md`:45). The line used was stricter than the hurdle computed. R03: the KRE withdraw advice turned on a model whose average result per fill runs from −$37 to +$2 across the stated assumptions (12/12:57-62; 12/15 table), and TERRY called it "a close call". R22: on 12/17 TERRY's own model valued the DHI spread above its price (about $4.49 against $4.20 to $4.25, wq939:57); the WAIT stood on evidence conditions.
2. **Follow-through and list misses, both found by TERRY.** Flagstar: "The rule began 12/11, so this was owed then; I missed it" (`R/2026-12-16_after-close/NOTE.md`:25), five days late. Yen: left off the list for being fairly priced, added after PROME's question the same session (`R/2026-12-16_pre-close-drain/NOTE.md`:56).
3. **Form gaps after the install, where the reason itself was sufficient.** VIX fade PASS has three of five lines (`R/2026-12-11_follow-through/NOTE.md`:27-30). The 12/14 Oracle NO CARD has no five-line form and no post-print cost (`R/2026-12-08_oracle-short/NOTE.md`:68-76). The no-bounce NO CARD prices no instrument (`P/2026-12-14_from-TERRY_oracle-and-no-bounce.md`:28-43). CABO post-install answers are one line each.
4. **The listing standard was applied differently across days.** 12/14: Oracle not listed because the owner's odds sat under the market's, "a bad shape ... not a WORTH_A_LOOK row" (oracle-short note:75). 12/16 to 12/17: the yen (TERRY 0.25 against 0.30 to 0.45 implied), Oracle (TERRY 0.33 against 0.39) and SMH (EV −$128 to −$135 on TERRY's odds) were listed, the yen on TERRY's stated ground that "fair value is no reason to leave it off" (pre-close:56). Both readings appear in the record within three days.
5. **A WAIT resting on the owner's lack of view.** R25, 12/18: "The SMH spread is now $3.80, inside $500, so cost is no longer the bar ... VULCAN still has NO VIEW" (W:16; after-close note:44). VULCAN had answered "no view" at 16:53 ET on 12/17 (close-leg note:36). The cost statement was made without re-running the value at $3.80 (UNKNOWN). Two readings: a WAIT that names its waited-for information is outside the pass table; or a WAIT on an open-ended desk view functions as a pass on a never-alone reason.
6. **One odds input was set equal to the market by construction.** CAL-0027 (R06) was "set equal to implied" (`CALIBRATION.tsv`:47). An idea whose own odds equal the market's cannot clear an "owner's odds above the implied figure" test on those odds.
7. **Held positions on the same bet were mostly written "unknown"**, as rule item 2 requires (R10, R21, R22, R27). Whether TERRY asked Will for the figure in each case (rule item 2's last clause, `RISK_SCORING.md`:73) is NOT DETERMINABLE from what I read.
8. **TERRY's census (12/11) is not this table.** It covers 9/1 to 12/10, merges later judgments into earlier rows, and states "There is no TERRY verdict dated 12/11" (`R/2026-12-11_entry-rules-cost-audit/NOCARD_CENSUS_NOTES.md`, Totals); the 12/11 morning drain verdicts were committed in the same commit as the census (4a7ca56a88, 12:24:55 ET). It lists 17 rows dated 12/08 to 12/10 (`NOCARD_CENSUS_PRICED.tsv`); my Table A carries more ideas for those days (for example R08, R14, R15, R19, R30, R31). Not used as a source.

**Cases where two readings are both reasonable:** (1) R06: whether the instrument desk's odds govern under charter boundary 3, or TERRY's own locked odds and saved hurdle; (2) R25 and R42: whether "the owner has no view" or "same bet as an unfilled approved card" are right-column reasons when used in a WAIT or an open-question sort; (3) R28, R32, R38: whether an idea no desk directed is a "reasoned idea" that needs the form; (4) R24: whether five labelled lines are required or their content in other sections suffices; (5) R04: whether Will's no-bounce question was an open question (WQ-939 was not in force until 12/17 18:21); (6) R11, R14: whether a post-install status line on a pre-install verdict needs the form.

## 7. What this review cannot tell you

Whether any pass cost or saved money; whether TERRY's odds or the desks' odds are better than the market's; whether a different rule would do better. Two weeks, a rule installed part-way, and forecasts mostly unresolved (CAL-0020 to CAL-0031 ungraded at writing, `CALIBRATION.tsv`:40-51) do not support any of those.
