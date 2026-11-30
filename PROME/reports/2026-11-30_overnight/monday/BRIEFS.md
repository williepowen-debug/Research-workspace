# Monday 11/30 launch briefs (DRAFT for PROME's check)

**Written:** 2026-11-30 01:2x ET (`date` 01:20 at start), a staff-writer agent for PROME (context cf672e9c, laptop). **Status: DRAFT.** Nothing here is a launch until PROME has checked each quote against its row. Every quote marked "…" is copied from the file named in `SOURCES.md` beside it; words outside quote marks are the writer's. Rows were read whole at their physical line in `PROME/DOCKET.tsv`; GATES rows by gate id.

**Order** (NOW page, `PROME/SCRATCH.md` line 13): LIQUID · ISHM · HANS · TERRY · BROCK · HENRY · REGINALD · YURI · HOMER · MARCO · CARL, plus SAM (D:L1277 still owes three items). Each section points to **§ Common** at the end (Limits, Git, Delivery, Facts for Monday). Items flagged ⚑ are disagreements or gaps for PROME to settle; the writer did not choose.

Inbox counts below are `python3 PROME/tools/inbox_census.py <DESK>` at about 01:20 ET 11/30 (files only, lanes separate). They will move before launch: re-run at launch.

---

## 1. LIQUID

**(a) Authority**
- **D:L1257** (dated 12/01; the row's own note moves this wake to Monday). LIQUID's leg: "THE FREEZE TEST (successor of L1252's LIQUID leg): do the deals parked before Thanksgiving (TeamHealth, Internet Brands, the ADT buyout's about $9.6B of bank debt) price, widen or get pulled; any non-AI pull; IG deals still tightening from talk or not; the 11/24 and 11/25 ICE cells against GATE-LIQ-069 (review_by 11/27 recommended by LIQUID) and GATE-HY-REKILL; servicer bond deals (Pennymac, UWM, Freedom, Rocket)." Note of 2026-11-29 19:23 ET: "ADD FOR MONDAY 11/30, after the 08:00 ET SOFR publication: WALTER card 20261129-009 (the Fed Standing Repo Facility lent 23.15 billion on Fri 11/27, ACTION LIQUID, unread) … LIQUID reads SOFR for 11/27 and Monday's two facility operations and says plumbing or stress. … PROME wakes LIQUID Monday morning on this row, not on 12/01."
- **D:L1282** (dated 12/11), LIQUID's leg is "LIQUID (the CDS read)"; the row: "LIQUID's 5-year CDS read at 1,200 bp or more, no older than two sessions" and "A LIQUID wake is needed for a fresh read before any entry after 11/26".
- **D:L1302** (dated 12/02; its 069/076 reviews and the gate069 repair stay on 12/02). Its note of 11/27 20:37 ET: "a row-745 entry on 11/30 still needs an 11/30 print".
- **D:L799** names LIQUID second; LIQUID's own read (its 11/29 memo, item 4): "The close publishes no rule. LIQUID's part, the deposit and liquidity implications, waits for the Fed's final rule. REGINALD reads first." Nothing of LIQUID's on L799 Monday.
- NOW page: "LIQUID after 08:00 ET (SOFR, the repo-facility verdict, then a CoreWeave 5-year before the close)".

**(b) When:** after **08:00 ET**, when the NY Fed publishes SOFR for 11/27. The work spans the day: the facility operations at 08:15 and 13:30 ET, the FRED 11/27 cells (late morning, time not published), and DTCC's CoreWeave slices before 16:00 ET. One session that holds through the afternoon, or a second touch about 15:00 ET: PROME's call.

**(c) First**
1. `AGENTS/LIQUID/inbox/2026-11-30_from-PROME_independent-read-crwv-grader-finality.md`: the CoreWeave swap grader's "final" label is defective (the Thanksgiving file counted as a weekday file; a skipped file still lets earlier dates read final; a cancel that names a correction can be missed). **No gate value is wrong** (1,371 dirty / 1,326 clean at 21:07Z 11/24 holds). Asks: "repair the finality rule or withdraw the word "final" from the output; say in your memo which", at this session, before the CoreWeave read.
2. `AGENTS/LIQUID/inbox/2026-11-30_from-PROME_independent-read-gate069-since-second.md`: `gate069_legs.py --since` is unrepaired (byte-identical to 60a6b6b83c); all seven first-read findings open, plus two new (an empty window prints a header and zero rows with no fault line; the header says "as they stood at that date" while the code reads latest-revised FRED data). Asks: include both at the 12/02 repair and tell PROME when the code changes. **Not Monday work.**
3. Reader list, left from the fix-now session (`PROME/inbox/processed/2026-11-29_from-LIQUID_fix-now.md` line 22, CANNOT FIX TODAY): "Brazil buyback settlement and LFT results: the Tesouro official results files returned HTTP 500 at 13:3x ET today (a server error, not a block); one search found nothing. Retry on a weekday." Monday is the first weekday. The other three CANNOT FIX items (lines 21, 24, 26) carry 12/31 reviews or a trace; not Monday.
4. Inbox: top-level 2 (the two packets above) · WALTER/ 1 (SIG-W-20261130-017).

**(d) The assignment**
1. Packet 1's action, before item 5. [packet 1]
2. SOFR, percentiles, TGCR and BGCR for 11/27 (08:00 ET) and the Standing Repo Facility operations at 08:15 and 13:30 ET: say plumbing or stress, and send TERRY the note. [D:L1257 note]
3. The FRED first-published 11/27 cells (HY, IG, BB, B, CCC) once posted: record the decoupling test, the >320 run, and the GATE-LIQ-069 leg inputs (graded at the 12/02 review, not Monday). [D:L1257, D:L1302]
4. The freeze-test deal read for the day (D:L1257 leg above). The test runs to 12/04.
5. DTCC 11/30 slices for a CoreWeave 5-year before 16:00 ET; if a clean 5-year prints, send TERRY the read the same session, with its finality checked by hand per packet 1. [D:L1282, D:L1302 note]
6. The Tesouro retry (item c3). [reader list]
7. Drain the inbox.
A grade needs LIQUID's own written rule and published data. No gate is graded Monday; never pre-grade.

**(e) What each outcome would mean** (LIQUID's words, its 11/29 memo lines 40 to 45 and 28)
- SOFR 08:00: "SOFR at or below 4.00 with the 99th at or below 4.10: calendar plumbing. SOFR at or above 4.05 with the 99th above 4.15: stress-leaning, and TERRY is told. **GATE-LIQ-079 cannot arm on it** (11/27 is excluded)." Its unscored view: "calendar plumbing priced through the facility about 70%, start of a squeeze about 30%."
- Facility operations: "A month-end draw is expected and excluded from 079. A draw above $25B on BOTH operations, or any repeat on or after 12/03, would change the read".
- FRED 11/27 cells: "**GATE-LIQ-069:** L1 needs BB at or below 220 with CCC flat, and BB is 228 [11/25]. L4 cannot fire on 11/27 because the AI cohort was up that day. Graded at the 12/02 review. **Decoupling test (RED):** met if BB is above 228, since the S&P 500 closed up 1.60% on 11/27 … **TERRY VIX leg:** readable then, at HY 376 or more with CCC/BB above 6.215. **GATE-HY-REKILL:** not reachable (377). **>320 run:** continues above 320.0".
- DTCC: "The first eligible input for WQ-745 if a clean 5Y prints at 1,200 or more. Sent to TERRY the same session".
- SAM's ministry total (about 05:00 ET): "A non-zero total puts the Japan-funding lane on the 12/03 H.4.1 custody and FIMA legs. Zero changes nothing here".

**(f) Cautions**
- The grader's "final" is unreliable (packet 1): 11/26 and 11/27 "no trade" stay PROVISIONAL "until the 11/30 and 12/01 files post" (memo line 29).
- `gate069_legs.py --since` reads revised FRED data; grade first-published by hand (packet 2).
- FRED's 11/26 cell is a holiday carry. Before calling the 11/27 cell unposted, "check raw ALFRED" (KB-LIQ-151, memo line 43).
- ⚑ CoreWeave read freshness is worded two ways: GATES `GATE-TERRY-CRWV-AIFIN-01` and D:L1282 say "no more than 2 sessions" / "no older than two sessions"; TERRY's STATUS, as LIQUID quotes it (memo line 62), says "a LIQUID 5Y read dated 11/27 or later". TERRY owns the wording; give TERRY the read and its date, and do not choose.
- D:L1302's row text still quotes 1,359 / 1,314; its own note supersedes it with 1,371 / 1,326 (LIQUID memo line 64).
- Price pulls: only what the session needs (WILL_QUEUE 774, § Common).

**(g) Deliver:** `PROME/inbox/2026-11-30_from-LIQUID_monday-sofr-srf-freeze-crwv.md`, per § Common Delivery (For Will ≤120 words; material findings to TERRY; COMPLETION block; closeout).

---

## 2. ISHM

**(a) Authority**
- **D:L1313** (dated 11/30), whole: "ISHM WAKE Mon 11/30 after 10:30 ET (asked in its 11/29 catch-up memo): the Dallas Fed Texas Manufacturing Outlook for November (10:30 ET; the fifth district of ISHM's November count) and an availability check on IATA's October air cargo release. Its 12/01 prints are D:L1080."
- **D:L1080** (dated 12/01, a separate Tuesday wake): "grade the same two-branch R1 wording at the November S&P final. Date confirmed at pmi.spglobal.com calendar by ISHM 11/6, 09:45 ET December 1." Not Monday.

**(b) When:** after **10:30 ET** (issuer date "Monday, November 30" re-read at dallasfed.org on 11/29, ISHM pre-read line 7). IATA has no issuer time; check it in the same session.

**(c) First**
- No packets tonight. Inbox: top-level 1 (`PROTOCOL.md`, not a packet) · WALTER/ 0.
- Reader list: answered 11/29 night. Its I2 is "not done: DAEDALUS Changelist B is a charter edit, out of tonight's limits; still carried" (11/29 memo line 33); a charter edit is outside these limits too. Not assigned.

**(d) The assignment**
1. Dallas November at the issuer: "read at the issuer, write the DALLAS 2026-11 FIRST-PUBLISHED row in `workbook/PRINTS.tsv`, grade the sign, retire the November 30 catalyst row (the December 28 successor already exists), update the regional count and `combo:order-pull-forward` if orders fall while prices or stocks rise" (pre-read line 41). [D:L1313]
2. IATA October: if out, "read total CTKs (cargo tonne-kilometres) y/y and North American carriers' CTKs, keeping IATA's scope"; "If not out: re-date the availability row to December 2" (pre-read line 47). [D:L1313]
3. Tuesday's D:L1080 and the ISM <47 letter are a Tuesday session "after 10:00 ET" (memo line 71). Not Monday.
What a grade needs: "No regional band is registered, so nothing fires. The catalyst's threshold cell is the composite sign; grade it at the published production index" (pre-read line 39).

**(e) What each outcome would mean** (pre-read lines 34 to 37, 47)
- "Production and orders positive, below October": "Same picture as NY and Richmond: still expanding, cooling from a strong September. Regional count stays one negative of five".
- "New orders negative": "Two of five districts with falling orders, the first worsening of the count since September. A cooling signal for Tuesday's ISM new orders (frozen range 50.5 to 56.5), not a turn on its own".
- "Production above 20": "Texas joins Kansas City in re-accelerating; regional split widens rather than turns".
- "Raw materials prices below October's 55.3": "Second regional sign (after Empire paid 45.9) that input cost pressure is easing … CARL owns the prices read".
- IATA: "a fall below zero would be a first sign that the air-freighted part of the AI-hardware import surge … is slowing."

**(f) Cautions**
- The pre-read's expectations are "desk judgment, unregistered"; nothing is graded against them.
- China figures used in the pre-read are ZHAO's read, not re-read by ISHM.
- For Tuesday (not Monday): the S&P issuer index returned 403 on 11/25 and 11/29; "if still blocked, R1 is CANNOT-FIRE unless the issuer wording can be read" (memo line 54).

**(g) Deliver:** `PROME/inbox/2026-11-30_from-ISHM_dallas-november-iata.md`, per § Common Delivery.

---

## 3. HANS

**(a) Authority**
- **D:L1115** (dated 11/30), whole: "PREDICTION RESOLUTION HNS-10 (WQ-596): France-Germany 10Y spread at or above 175.0bp on at least one ideal-investisseur daily row, 10/22 through 11/30, 55%; ideal-investisseur OAT-Bund daily row. HIT on the first such row; MISS if none by the 11/30 row."
- NOW page: "HANS about 11:35 (HNS-10)".

**(b) When:** about **11:35 ET**, HANS's own time for the ideal-investisseur 11/30 row (11/29 memo line 34); not an issuer-stated time.

**(c) First**
- `AGENTS/HANS/inbox/2026-11-29_from-PROME_second-live-write-test-site.md` (23:55 ET 11/29, after HANS's drain): a second test, `test_hans.py:1466-1480`, rewrites the live `doc_audit.py` and restores it. Asks: make both live-write tests work on a temporary copy, run the suite, say IMPLEMENTED and TESTED separately, and say whether the closeout-runner and consumer-check timeouts are related. The packet says "fix at your next ordinary session".
- Reader list: one item answered CANNOT FIX TODAY: "Splitting `VX-11.03` makes a new instrument, which a fix-now session may not do" (fix-now memo line 33). A new instrument is outside these limits too. Not assigned.
- Inbox: top-level 1 (the packet) · WALTER/ 0.

**(d) The assignment**
1. Read the ideal-investisseur OAT-Bund row for 11/30 and grade HNS-10 by the letter above. [D:L1115]
2. Record the Spain–Germany 10-year close, first session after the vote. [11/29 memo lines 32, 39]
3. Record TTF F27 as the graded front for T-07 and HNS-16 (memo line 35).
4. The packet's test repair, if the session has room after 1 to 3 (it is "your next ordinary session"). [packet]
5. Drain the inbox.
Not Monday: the HCOB Germany manufacturing PMI final, Tue 12/01 about 03:55 ET (memo line 37). ⚑ HANS lists it as Monday-session work but it publishes Tuesday, and the NOW page gives HANS no Tuesday wake.

**(e) What each outcome would mean** (HANS's words, 11/29 memo lines 24, 32 to 36)
- HNS-10: "≥175.0 HIT, else MISS (near-certain MISS)"; "Window max 174.6 [10/22]; last row 145.1 [11/27]; +29.9bp in one session needed. Unscored view: under 3%".
- Spain–Germany: "Under 65 = result priced, as I expect (~75%, unscored); over 70 = Vox price or investiture doubt is priced; 80 = Yellow on `VX-3.03`".
- OAT, first session after S&P's outlook cut: "A few bp wider is my expectation; over 160 reopens the Senate-setback path".
- FRED 11/27 credit cells: "European widening has tracked US; a euro-only widening would be new".

**(f) Cautions**
- Contract roll: "TTF F27 becomes the graded front" Monday; name the contract on every gas price.
- Blocked sources: Spain's Interior Ministry and UniCredit's site returned 403 (memo lines 53, 23); do not retry with another client.
- `fetch.py` "withholds the Sunday-evening EUR/USD bar as a non-session date" (memo line 55); a Monday morning bar is intraday, not a close.
- Price pulls: only what the session needs (WILL_QUEUE 774).

**(g) Deliver:** `PROME/inbox/2026-11-30_from-HANS_hns10-grade.md`, per § Common Delivery.

---

## 4. TERRY

**(a) Authority**
- **D:L1278** (dated 11/30). The row's latest note (2026-11-29 14:37 ET): "What this row still carries for Monday 11/30: TERRY's read of the first-published FRED 11/27 high-yield cell for its VIX leg (NOT MET on the 11/26 holiday repeat), and the CoreWeave close with a fresh LIQUID 5-year read (WILL_QUEUE 745, D:L1282)." The note of 11/28 21:13 ET lists (b) PROME's ORCL grade and (c) an ORCH_LOG receipt: both PROME's, not TERRY's.
- TERRY's condition, in its 11/29 memo (line 40): "11/27 RSP closed up, so the cell qualifies only at ≥ 376 with CCC/BB above 6.215". ⚑ The row's headline still reads "TERRY WAKE Fri 11/27" and "at 370 or more its VIX leg is a live build"; its 11/27 12:40 ET note and TERRY's memo replace that with the 376 condition. Quote both to TERRY; PROME should compact the row.
- **D:L1282** (dated 12/11), TERRY's leg: "Until then, at each TERRY session: the trigger (a green close at $48.00 or higher; broker debit $3.25 or less; LIQUID's 5-year CDS read at 1,200 bp or more, no older than two sessions; the earnings date read at CoreWeave IR) and the kills (CDS under 1,000 bp; CoreWeave's roughly $4B loan pricing; a close at $60 or higher). A trigger is told to Will the same session; he places any order."
- **D:L1127** (note 11/29 22:34 ET): PROME "tells REGINALD and TERRY at their Monday briefs" that DEWEY's weak-bank pool holds two populations. TERRY already carried the split on 11/29 (memo line 28: below-capital tail $208.861M; Texas-form group $46.72B; "membership is not distress"). Nothing further asked.
- NOW page: "TERRY once the FRED 11/27 cells post and before 15:30 (D:L1278, the conditional VIX leg)".

**(b) When:** once the FRED 11/27 cells (HY, CCC, BB) post, and before **15:30 ET** (TERRY's own ask, memo line 46). The posting time is not published: earlier cells "posted about 10:22 ET and 12:37 ET" (memo line 40). PROME confirms the cells at FRED before waking.

**(c) First**
- `AGENTS/TERRY/inbox/2026-11-30_from-PROME_independent-read-crwv-grader-finality.md` (information, no action asked): LIQUID's CoreWeave grader mislabels some dates "final"; no level changes. "do not rest anything on the word "final" until LIQUID repairs or withdraws it at its Monday session."
- Inbox: top-level 18 · WALTER/ 0 · WILL/ 0. Tonight's, besides PROME's: `2026-11-30_from-SAM_final-band-boj-december.md` (final band H2, SAM's December view about 75% against a market 87% read taken BEFORE the press conference, resting on one English paraphrase; SAM says two things "could reverse this before the US open" and promised a one-line update if either moves the band) · `2026-11-30_from-CREED_T-04-fire-tradeability.md` (CREED-T-04 fired; Will ruled CREED's S4 score 2 to 4 at 01:03 ET, WILL_QUEUE 775; CREED's view: no card; CMBS only, not bank transmission) · `2026-11-30_from-CREED_flood-screen-corrected-two-declarations.md` · `2026-11-30_from-RED_florida-flood-counter-case-tradeability.md` (no card asked). Of the thirteen dated 11/29: HAWK, VIOLET and HENRY were read and answered NO CARD on 11/29 but left in place (memo line 12); file them. BOND, BRENT, CORAL, HANS, ISHM, LIQUID, ORACLE, OSPREY, RED and VULCAN arrived after TERRY's session.
- Reader list: none open (fix-now: 2 fixed, 1 not a defect).

**(d) The assignment**
1. "Monday's first SETUPS append rotates first" (memo line 51): SETUPS.tsv sits 18 B under its trigger.
2. SAM's final band, and any later one-line update from SAM. [D:L1277 "TERRY informed"; SAM packet]
3. The FRED first-published 11/27 cells against TERRY's own written VIX-leg condition; a card goes to Will only if it is met (root rule #5: the order is his). [D:L1278]
4. The CoreWeave close against the D:L1282 trigger and kills, with LIQUID's read; "No Monday entry without LIQUID's fresh read" (memo line 41). [D:L1282]
5. Answer each packet, position-facing first; NO CARD is a complete answer.
A grade or card needs TERRY's own written condition and published data; never pre-grade.

**(e) What each outcome would mean** (TERRY's words, 11/29 memo lines 40, 41, 51)
- VIX leg: "Met + Dec-16 30/40C outer ≤ $0.65 ⇒ card to Will Monday (×5, max loss ≤ $331.50 …). Otherwise NOT MET; the window runs to 12/04." "If the cell is under 376 and LIQUID has nothing new, it is a short NOT MET."
- CoreWeave: "CRWV green close ≥ $48.00 …, debit ≤ $3.25, LIQUID 5Y ≥ 1,200 clean dated 11/27 or later"; kills "5Y < 1,000, the $4.5B Meta-backed loan pricing (about 12/04), a close ≥ $60".

**(f) Cautions**
- "Final" in LIQUID's 11/29 packet is unreliable (PROME packet).
- ⚑ Freshness of LIQUID's read: GATES `GATE-TERRY-CRWV-AIFIN-01` "dated no more than 2 sessions before the entry"; D:L1282 "no older than two sessions"; TERRY's memo line 41 and STATUS (per LIQUID memo line 62) "dated 11/27 or later". TERRY owns the wording; PROME flags, the brief does not choose.
- ⚑ The loan in the kill: GATES and D:L1282 say "roughly $4B"; TERRY's memo line 41 says "$4.5B Meta-backed".
- FRED's 11/26 cell and Cboe's 11/26 VIX bar (26.80) are holiday bars; `fetch.py` prints the VIX change against that bar: "read levels, not the change column" (HEARTBEAT line 16; D:L1179).
- Vendor continuous futures tickers roll (BZ=F, ZN=F): name the contract.
- SAM's band rests on "one English paraphrase (investingLive, 05:26Z, REPORTED)"; the 87% market read predates the press conference.
- D:L1278 source cell: "No prompt to Will on the HYG card (WQ-615) or on expiries."

**(g) Deliver:** `PROME/inbox/2026-11-30_from-TERRY_monday-vix-leg-crwv-inbox.md`, per § Common Delivery. A card that fires is shown to Will the same session through PROME (root rule #5).

---

## 5. BROCK

**(a) Authority**
- **D:L183** (dated 11/30): "FORUM-5 W3 deterioration withdrawal test GRADES — ≥3 of 4 channels reversing on their P2 kill lines (FSK ex-waiver coverage BY EARNINGS [not distribution-cut, not leverage] · SS−DQ ≤4.5pp ×2 prints · unsecured incremental share >50% · CCC/BB ≤5.93 ×2 obs) ⇒ deterioration read withdrawn". Note of 11/29 23:15 ET: "BROCK writes the grade Mon 11/30 after the FRED 11/27 cells post; the row stays PENDING until BROCK's grade." Its last cell: "the 5.93 is a DELIBERATELY FROZEN kill line — never re-base it".
- **D:L716** (dated 11/30): "BRK-32 RESOLUTION GRADE on the UNCHANGED letter (frozen 3/31 weights, 45%, full 45-35-20 distribution; STUCK restored by BROCK 10/14 after CATO's continuing review 04355d97e): grade under WQ-161 (scored-mass / previously-resolvable-case test) and WQ-288 (an already-met invalidation ⇒ MISS); check any primary resolution or invalidation already due BEFORE any retirement; disclose exclusions from performance summaries. The retire-vs-grade-as-written question returns to Will ONLY if the grade changes; otherwise there is no decision." Owner cell: "BROCK (grades; owner) / RED (reviewer of record on CHG-044) / PROME (consumer …)".
- NOW page: "then BROCK (L183, L716)" after TERRY's FRED wake.

**(b) When:** L183 after the FRED 11/27 cells post (row note). ⚑ L716: BROCK's letter counts disclosures made by 11/30, and its plan is "Any Cliffwater filing through end of Mon 11/30" (11/29 memo line 23); a daytime session cannot see the whole day. PROME chooses: one session late on 11/30, or L183 Monday and L716 at the next session.

**(c) First**
- `AGENTS/BROCK/inbox/2026-11-29_from-RED_brk32-coverage-read.md` (RED, reviewer of record): "BRK-32 cannot be graded to a scored branch without Cliffwater's Q3 request figure. Disposition it STUCK with Cliffwater named, unless a Cliffwater filing through end of 11/30 states Q3 requests." RED's own words: "yours to decide".
- `AGENTS/BROCK/inbox/2026-11-29_from-SHADE_W3-channel-3-not-reversed.md`: channel 3 (Athene funding mix) "NOT REVERSED, final for 11/30"; "consume at your L183 write-up Monday".
- Reader list: answered 11/29. CANNOT FIX TODAY items 4 and 5 are "Earliest 12/1"; item 6 needs PACER, ask-first (fix-now memo lines 22 to 24). Not Monday.
- Inbox: top-level 2 · WALTER/ 0.
- L716's note of 11/25 (NEXUS's apartment-loss question): answered 11/26, KB-BRK-539 (`PROME/inbox/processed/2026-11-26_from-BROCK_inbox-drain.md` line 14). Nothing owed.

**(d) The assignment**
1. Read the FRED 11/27 CCC and BB cells, "record channel 4, write NOT WITHDRAWN on the row" if your arithmetic holds (memo line 22). [D:L183]
2. "List Cliffwater (CIK 1735964) and the four disclosers through 11/30; then disposition from the 11/29 worksheet" (memo line 23), with RED's read in hand. [D:L716]
3. Drain the inbox.
A grade needs BROCK's own letter and published filings. Neither outcome goes to Will unless the BRK-32 grade changes (row text).

**(e) What each outcome would mean** (BROCK's words, 11/29 memo lines 22, 23)
- L183: "The outcome is already fixed: channel 1 (FSK coverage, 0.95x ex-waiver, KB-BRK-420) and channel 2 (CREED office gap, DQ rising) are final NOT REVERSED, so ≥3 of 4 cannot happen ⇒ **NOT WITHDRAWN** whatever the CCC/BB cells show".
- L716: "computed on four funds it reads **NO-CALL** on both lenses (L1 10.64 < 11.1; L2 11.18 < 11.5); if L2 cannot be computed without Cliffwater's frozen 31.26 weight, **STUCK** with Cliffwater named. … Neither outcome moves a vector or a position; per L716 it returns to Will only if the grade changes". RED's read: "Cliffwater at or above about 12.94% (L1) and 12.18% (L2) turns both lenses to PERSISTS."

**(f) Cautions**
- 5.93 is frozen: never re-base it (D:L183).
- FRED's 11/26 cell is a holiday carry; the last session cell is CCC/BB 6.215 [11/25] (memo line 22).
- L716 counts disclosures "by 11/30": no pre-grade before the day closes.
- ⚑ RED writes "Cliffwater is 32.0% of the L2 weight"; BROCK writes "Cliffwater's frozen 31.26 weight". Possibly different measures; not reconciled by the writer.
- Monroe's Q4 tender offer expires Mon 11:59 pm; "Nothing Monday: the final follows expiry by 4 to 7 days" (memo line 27).

**(g) Deliver:** `PROME/inbox/2026-11-30_from-BROCK_w3-brk32-grades.md`, per § Common Delivery.

---

## 6. HENRY

**(a) Authority**
- **D:L1305** (dated 12/01; not on tonight's slate). HENRY's leg: "the 11/30 session: RSP direction at the 11/30 close and the first-published FRED high-yield cell for 11/30 (posts about Tue 12/01) against 376; credit-led broadening by HENRY's own marker only if HY is over 376 on a day RSP fell. Also the FRED cells for 11/27 (SP500, VIXCLS, HY; about Mon 11/30) to confirm the half-day closes (vendor: S&P 7,297.49, VIX 23.81), HY for level only since RSP rose 11/27."
- PROME's bank plan, `PROME/plans/2026-11-27_bank-failure-investigation-PLAN.md` line 19, names HENRY on leg 8: "| 8 | Monday tape | REGINALD, HENRY | KRE against SPY, small-bank names, 11/30 | A fall of more than 3 points against SPY with deposits as the stated cause | No |". ⚑ HENRY's 11/29 memo names no leg-8 part; REGINALD's CALENDAR holds the letter. PROME decides whether HENRY has a part.
- NOW page: "TERRY … then BROCK (L183, L716) and HENRY".

**(b) When:** HENRY's own list needs two times: the FRED 11/27 cells ("Mon morning to midday") and the 11/30 close ("after 16:15 ET; VIX settle from Cboe's history file") (11/29 memo lines 79, 80). One session after **16:15 ET** covers both. ⚑ The NOW page groups HENRY with the morning FRED wakes.

**(c) First**
- `AGENTS/HENRY/inbox/2026-11-29_from-PROME_stop-cboe-delayed-quote-requests.md` (23:55 ET 11/29): Cboe's delayed-quote endpoint has refused this machine since 11/20. Asks: "(1) confirm at your scripts whether anything still requests that endpoint, and remove or disable the call if so; (2) say which of your reads lose their input and what the fallback is, or that the read is UNAVAILABLE until a permitted source exists; (3) keep using Cboe's history CSV files". "Do not retry the endpoint with a different client name or address."
- Reader list, left from the fix-now session (fix-now memo line 19, CANNOT FIX TODAY): "Operating Dashboard (same URL) is still v6 of 11/12. … Owed at the 11/30 session, after the FRED 11/27 cells".
- Inbox: top-level 1 · WALTER/ 0.

**(d) The assignment**
1. The packet's three asks, first. [packet]
2. FRED 11/27 cells: "confirm SP500 and VIXCLS, record the HY level" (memo line 79). [D:L1305]
3. The 11/30 close: "RSP vs 218.38 (leg 1 of D:L1305), S&P vs the 200-day and the yellow line, MSTR's MSCI deletion at the close (no flow figure sourced)" (memo line 80). [D:L1305]
4. The Operating Dashboard refresh. [reader list]
5. Not Monday: the FRED 11/30 cell, about Tue 12/01, grades D:L1305 only if RSP fell.
A grade needs HENRY's own marker and published data; never pre-grade.

**(e) What each outcome would mean** (HENRY's words, 11/29 memo line 62)
- "needs RSP's 11/30 close under **218.38** AND the first-published FRED HY cell for 11/30 over **3.76 (376bp)**. If RSP rises Monday, it is NOT FIRED at the close whatever HY does. The HY 11/30 cell posts about Tue 12/01. About 10–15%, unscored".
- Three-way view, unscored: "range 7,000–7,450 / credit-led broadening / V repair stays at **55 / 20 / 25** (to 12/4–12/9)" (line 64).

**(f) Cautions**
- Contract roll: "ZN=F rolled from December to March … Like for like, each contract is −3/32, not −7/32" (memo line 88). ES levels are on the December contract's basis, not cash.
- Cboe's delayed-quote endpoint is blocked; the history CSVs answer.
- `fetch.py` prints the VIX change against the 11/26 holiday bar (HEARTBEAT line 16; D:L1179): read levels.
- D:L1022 (HEN-60) "is not PENDING. It RESOLVED-HIT on 11/17" (memo line 87): PROME's annotation is owed; nothing resolves Monday.
- Price pulls: only what the session needs (WILL_QUEUE 774).

**(g) Deliver:** `PROME/inbox/2026-11-30_from-HENRY_monday-close-fred-1127.md`, per § Common Delivery.

---

## 7. REGINALD

**(a) Authority**
- **D:L799** (dated 11/30; "REGINALD / LIQUID / PROME"): "Read at 11/30: whether the Fed adopts or drops the affiliate presumption; interim check at the Q3 call reports (~10/30) for any deposit-mix shift at the covered banks." Its last cell: "Kill-on-sight: "GENIUS dropped the yield ban" (it did not — SIG-W-20261022-014)." REGINALD's read (11/29 memo line 28): answered "only by a final rule (date unknown): **stays PENDING**"; the interim check is done.
- **Leg 8**, PROME's plan line 19 (quoted in § 6 HENRY), and REGINALD's own `CALENDAR.md` § THIS WEEK line 16: "**United Fidelity leg 8, the first market test.** Tests T1 to T4 below". No DOCKET row carries leg 8.
- **D:L1301** (dated 12/01): "the first-published high-yield cells for 11/27 and 11/30 …; exit is 5 straight closes at or under 330, run 0 through 11/25 (372, 377). Before any non-zero count: the CSC grace period (about 12/16) and the 11/30 index rebalance, either of which can lower the index mechanically." Graded on 12/01, not Monday ("graded for the `REG-T-04` exit in my **12/01 row**, not on Monday (Will 11/29)", CALENDAR line 12).
- **D:L1127** note (11/29 22:34 ET): PROME tells REGINALD of the two populations at its Monday brief. REGINALD already carried the split on 11/29 (memo item 1). Nothing further asked.
- **D:L1308** (dated 12/03): leg 1, the First Citizens 8-K and FDIC documents, "One look at EDGAR; no new monitor." Only if posted.
- NOW page: "REGINALD after the close".

**(b) When:** after the **16:00 ET settled close** (CALENDAR line 16). The 08:00 SOFR and the FRED 11/27 cell are logged in the same session.

**(c) First**
1. `AGENTS/REGINALD/inbox/2026-11-30_from-PROME_flood-seacoast-footprint-and-fired-check.md`: Seacoast holds $514.8M in Seminole and $338.7M in Volusia, both under the second FEMA declaration (DR-4957) for emergency work; ML-REG-349's "DR-4957 adds no Seacoast county" holds only for your five check counties; your 11/23 mind-changer 1 occurred 11/25. Asks: "reword the ML-REG-349 gloss to the check counties; say whether Seminole, Volusia, Broward or Orange deposits change your Seacoast read; restate or confirm the 11/23 forward view."
2. `AGENTS/REGINALD/inbox/2026-11-30_from-PROME_red-on-your-2022-analogue-limit.md`: RED says your limit on the 2022 record ("wind and surge events with wind insurance paying") does not fit your own St. Johns row, a river flood; the difference RED reads is household aid (about $101M under DR-4673). Asks: "restate the limit in your own words, or say why it stands as written", and confirm or correct RED's read of a $2.1M Seacoast Ian reserve (Q3 2022, released Q4 2022). RED's full case: `AGENTS/RED/reports/2026-11-30_S73_florida-flood-counter-case.md`.
3. `AGENTS/REGINALD/inbox/2026-11-30_from-CREED_T-04-fired-info.md`: INFO, no action. CREED-T-04 fired (CMBS re-default rising); CREED's bank modification series fell; Will ruled CREED's S4 score 2 to 4 at 01:03 ET (WILL_QUEUE 775, composite 30/45). "Whether banks' 2024 modifications are failing the same way is yours."
4. Reader list: item 8 (DAEDALUS wiring 17), "Next session without a print, after the Tue 12/01 `REG-T-04` count" (fix-now memo line 26). Not Monday.
5. Inbox: top-level 3 · WALTER/ 1 (SIG-W-20261130-016).

**(d) The assignment**
1. SOFR for 11/27 against `REG-T-08`. [CALENDAR line 11]
2. FRED HY 11/27: logged, not graded. [CALENDAR line 12; D:L1301]
3. `REG-06` EDGAR scan for a WAL or EGBN capital raise. [CALENDAR line 13]
4. D:L799: logging only. [D:L799]
5. Leg 8, T1 to T4, at the settled close; and the `REG-T-02` WAL exit count. [plan line 19; CALENDAR lines 16, 17, 27 to 30]
6. Packets 1 and 2. [packets]
7. Leg 1 only if posted. [D:L1308]
8. Drain the inbox.
A grade needs REGINALD's own letter (report 11/29 §4, unchanged) and published closes; never pre-grade.

**(e) What each outcome would mean** (REGINALD's words, CALENDAR lines 11, 12, 16, 17, 27 to 30)
- SOFR: "Above +15: run 1 of 3. Otherwise the run stays 0 (last +5 [11/25])".
- HY 11/27: "11/27 at or under 330 would make the run 1; above keeps it 0. Before any non-zero count: check CSC's grace period (~12/16) and the 11/30 month-end index rebalance".
- Leg 8: "Any of T1 to T4 = transmission … Packet to TERRY only if T1 or T2 fires or is within reach (as told to TERRY 11/29); T3 is a 🔴 alert to all desks; T4 is read and routed. … A KRE gap over 3 points with no deposit cause = UNATTRIBUTED, re-read Tuesday. Anything else = none (my projection about 80% none)".
- T1 "opens the plan's spread branch; logging, no gate"; T2 "BANK-ABSENT flips to bank credit participating; window completes Wed 12/02"; T3 (KRE closes under $60) "`REG-T-01`, 🔴 to all desks"; T4 "read and route; no gate".

**(f) Cautions**
- T2's window completes Wed 12/02: no T2 verdict Monday.
- No non-zero REG-T-04 count before the grace-period and rebalance checks.
- The Federal Register full-text endpoint refused on 11/29 ("temporarily deactivated"); FDIC guarantee field labels unconfirmed (memo GAPS).
- The 11/27 reference closes are "Yahoo via `market.py`, single witness"; price pulls only as needed (WILL_QUEUE 774).

**(g) Deliver:** `PROME/inbox/2026-11-30_from-REGINALD_leg8-monday-close-flood.md`, per § Common Delivery.

---

## 8. YURI

**(a) Authority**
- **D:L1198** (dated 11/30): "PREDICTION RESOLUTION YUR-008 (YURI's own row, registered 2026-11-18 at 60%): Putin or Ushakov restates a 2021 NATO term on kremlin.ru between 19.11 and 28.11. YURI grades on 11/28 (the same date as its YUR-F02 desk re-test, D:L854). Mirror of YURI's INTENT_LEDGER row; the letter is YURI's." Note: "a NO cannot complete before the letter's 30.11 re-read for late publication; YURI session Mon 11/30 after 12:00 ET."

**(b) When:** ⚑ two times on record. The row's note: "YURI session Mon 11/30 after 12:00 ET". YURI's 11/29 memo (line 40): "**Mon 11/30, any hour** (the Moscow day 30.11 ends 16:00 ET)"; the NOW page: "YURI any hour (YUR-008)". PROME chooses.

**(c) First**
- No packets. Inbox: top-level 0 · WALTER/ 0.
- Reader list: answered 11/29 (row 2 is PROME's or WALTER's, memo line 20).

**(d) The assignment**
1. Re-fetch the kremlin.ru news listing and item 81305; grade YUR-008 by YURI's letter. [D:L1198]
2. Write the outcome to `workbook/INTENT_LEDGER.tsv` and STATUS.
About ten minutes by YURI's estimate. Nothing else of YURI's is due Monday.

**(e) What each outcome would mean** (YURI's words, memo lines 28, 40)
- "Expected MISS (Brier 0.36). A new or changed text dated 19.11 to 28.11 stating a term as a demand: HIT".
- Its reading so far: "81305 does not satisfy YES"; "no new or changed in-window text means MISS".

**(f) Cautions**
- The NO rests on YURI's own reading that 81305 "is history, not a restated demand" (memo line 62); YURI names this as its caveat in its For Will section.
- mid.ru, tass.ru and mil.ru are known blocks: do not try them.

**(g) Deliver:** `PROME/inbox/2026-11-30_from-YURI_yur008-grade.md`, per § Common Delivery.

---

## 9. HOMER

**(a) Authority**
- ⚑ **No HOMER row is dated 11/30.** The rows a Monday print would decide are dated 12/15: **D:L1261** "PREDICTION RESOLUTION HOM-07 (WQ-596): ICE October First Look foreclosure sales YoY under +10.0%, 55%"; **D:L1262** "PREDICTION RESOLUTION HOM-08 (WQ-596): ICE October First Look foreclosure starts YoY above 0.0%, 60%"; **D:L981** "PREDICTION RESOLUTION HOM-06 (WQ-596): Apartment List rent-decline breadth November 35 or fewer of 100, 60%; file about 11/24 to 11/30." D:L1243 also names HOMER (the flood sweep). NOW page: "HOMER and MARCO when their data posts". PROME's charter treats a spawn before a row's date as "outcome ② or Will"; PROME decides the authority.

**(b) When:** when ICE's October First Look posts: "Expect Monday 11/30 to Wednesday 12/02, morning ET (by the publisher's pattern, not an issuer-stated date)" (11/29 memo line 94). "If ICE has not printed by Monday evening, nothing of mine is due Monday" (line 107). PROME checks ICE's data-reports listing before waking.

**(c) First**
- `AGENTS/HOMER/inbox/2026-11-30_from-PROME_independent-read-result.md`: `filing_reader.py` ACCEPT WITH RESIDUE. "none required today; before confirming a new label, check by eye that it is a cash movement, and consider one test with a confirmed balance-sheet row."
- Reader list: "ATTOM Q3 is not published … re-checked every owner session" (fix-now memo line 17); Redfin weekly "re-keyed to ~12/03" (line 19).
- Inbox: top-level 1 · WALTER/ 1 (SIG-W-20261130-016).

**(d) The assignment**
1. ICE October First Look: "grade two rows, update THRESHOLDS reading cell HB-07, PIPELINE, STATUS" (memo line 100). [D:L1261, D:L1262]
2. If out, Apartment List November: "`fetch_series.py`, `rent_breadth.py`" (line 101). [D:L981]
3. Freddie FMHPI October if out; the White House EO check (HOMER docket row 43) (lines 102, 103).
4. ATTOM Q3 check. [reader list]
5. Drain the inbox.

**(e) What each outcome would mean** (HOMER's words, memo lines 94, 100, 101)
- ICE: "Grades HOM-07 and HOM-08 on the first-print table; 90+/FC band reading; C1 count (0/3)". Its unscored view: "90+/FC pipeline about 880K to 900K, so still ORANGE (above 850K) with RED (1M) out of reach in one month; FC sales YoY still positive …, and HOM-07 is near even at its frozen 55%; FC starts YoY probably back above zero after September's one-month base effect (HOM-08, 60% frozen). What would change my mind: FC starts YoY negative a second month".
- Apartment List: "Grades HOM-06 (≤35 YES); breadth band (Yellow now, Orange >40)".

**(f) Cautions**
- "The flood cannot show in October data" (line 94).
- The six-county FHA moratorium perimeter is INFERRED (HUD text not re-read).
- Redfin returned HTTP 429: not retried, no workaround.
- RED notes that HOMER's 15 to 20% forced-sale odds "were written on 'no declaration' and are unrestated" (RED memo line 23). Not assigned here; PROME's call whether to ask.

**(g) Deliver:** `PROME/inbox/2026-11-30_from-HOMER_ice-october-first-look.md`, per § Common Delivery.

---

## 10. MARCO

**(a) Authority**
- **D:L1288** (dated 11/30): "MARCO WAKE week of 11/30 to 12/4 (from its 11/25 drain): its own dated prints (MAR-28, MAR-29, MAR-30, AZ-01); later on its docket: …".
- **D:L988** (dated 11/30), whole: "PREDICTION RESOLUTION MAR-30 (WQ-596): Las Vegas October RevPAR YoY below 0.0%, LVCVA, 62%; date estimated."
- **D:L986** (dated 12/01): "PREDICTION RESOLUTION MAR-28 (WQ-596): Banxico October remittance count YoY at or below −5.00%, 58%; date estimated."
- NOW page: "HOMER and MARCO when their data posts". MARCO's memo (line 88): "Wake MARCO only after LVCVA Oct or Banxico Oct posts".

**(b) When:** only after LVCVA October or Banxico October posts. LVCVA: "No release hour or date is stated. September appeared 10/28" (memo line 34). Banxico: "Expected Tue 12/1 (first business day). Release hour not verified" (line 35). PROME checks lvcva.com/research before waking.

**(c) First**
- Reader list: row 3, "**VX-1.03 (BEA travel) not refreshed tonight. It is owed at the next session**" (memo line 47).
- No top-level packets. Inbox: top-level 0 · WALTER/ 1 (SIG-W-20261130-016).

**(d) The assignment**
1. VX-1.03 refresh. [reader list]
2. MAR-30 when LVCVA posts, by the written rule: "printed RevPAR YoY below 0.0%" (memo line 75). [D:L988]
3. MAR-28 if Banxico has posted: "count ÷ Oct-2025 count − 1 ≤ −5.00%, two decimals" (line 75). [D:L986]
4. Drain the inbox.

**(e) What each outcome would mean** (MARCO's words, memo line 39)
- "MAR-30 YES means the Las Vegas room-dollar decline ran into a third month, after Aug+Sep −9.02%. MAR-28 YES extends the sub-−5% two-year run to 7 months."

**(f) Cautions**
- The Banxico calendar URL returned 404 (memo line 35).
- ⚑ D:L1288's text places Florida Realtors November "about 12/21"; MARCO and CORAL carry 12/16 (memo line 61). The row is PROME's to correct.
- ⚑ D:L987 (MAR-29, 12/04) title says 70%; its note and MARCO say 90%.
- WQ-678 and WQ-712 charter edits stay HELD: "Will's own word in a MARCO window, or Will applying the edit himself, closes it" (memo line 56). Not this session.
- SFB and DAB airport reads are "a new direction" (line 66): do not start.

**(g) Deliver:** `PROME/inbox/2026-11-30_from-MARCO_mar30-lvcva.md`, per § Common Delivery.

---

## 11. CARL

**(a) Authority**
- **D:L1275** (dated 11/30). CARL's Monday leg: "the V2 October 10-D filings and its ABS rating-actions row (11/30); the research retirement sweep, 33 candidates, not run at its 11/25 closeout (owed by 12/01); the Federal Register text of the Section 301 proposal (12/01; WALTER cards 006 and 009)."
- CARL's 11/29 memo: the 10-Ds "NOT FILED … Expected Mon 11/30 on the 9/29, 10/29 pattern. Cannot change the October verdict" (line 28); ABS rating actions "Re-dated 11/30 → 12/16" (line 29); the 301 text posts "Mon ~08:45 ET" for the 12/01 list (line 30); the retirement sweep "**Not owed.**" (line 32).
- NOW page: "CARL (Exeter filings, record only)".
- ⚑ The row's "33 candidates … owed by 12/01" disagrees with its own 11/26 note ("retirement sweep, 1 of 35 retired") and with CARL ("Not owed").

**(b) When:** after the four EART October 10-Ds appear on EDGAR. No filing hour is on record; PROME checks EDGAR for the four trusts before waking.

**(c) First**
- `AGENTS/CARL/inbox/2026-11-30_from-PROME_independent-read-test-board-gap.md`: `test_board_gap.py` ACCEPT WITH RESIDUE; `board_gap.py` misses some routing-cell forms. Asks: "decide whether to widen the parser for those forms; no rule changes on this."
- Reader list: closed 11/29 (memo line 18: rows 2 to 7 fixed, rows 1 and 8 not defects).
- Inbox: top-level 1 · WALTER/ 0.

**(d) The assignment**
1. Record the four EART October 10-D cells when filed (record only). [D:L1275]
2. The packet's decision. [packet]
3. Drain the inbox.

**(e) What each outcome would mean** (CARL's words, memo line 45): "About 85% all four deep cells still worse year on year"; the 10-Ds "Cannot change the October verdict".

**(f) Cautions**
- ABS rating actions are a "Partial null, not clean" (line 29); re-dated 12/16.
- FRED's 11/26 HY cell is a holiday carry (CARL relabelled it 11/29).

**(g) Deliver:** `PROME/inbox/2026-11-30_from-CARL_eart-october-10d.md`, per § Common Delivery.

---

## 12. SAM

**(a) Authority**
- **D:L1277** (dated 11/30), the row: "the Ministry of Finance monthly intervention total for 10/29 to 11/26 (SAM unscored: zero, about 85 to 90%)". Latest note (2026-11-30 00:57 ET): "STILL OWED: the Ministry of Finance monthly total (about 05:00 ET 11/30), the BOJ December purchase dates, CFTC 11/24. Row stays PENDING for those." Last cell: "No SoftBank trigger is registered; do not create one."
- Owner cell: "SAM/PROME · TERRY informed".

**(b) When:** after about **05:00 ET** for the ministry total (row note). The BOJ December purchase dates: "(03:00 ET)" (SAM's TERRY packet line 19). CFTC 11/24: "expected Mon 11/30 about 15:30 (date not confirmed …)" (MIDAS 11/29 memo line 63). One early session plus a later CFTC touch, or one session: PROME's call. ⚑ Preflight: SAM ran in Will's own window overnight (`sam-67`, NOW page § This session) and its memo says it closed; confirm before any new launch. SAM's memo says "desktop", the NOW page records the window on the laptop.

**(c) First**
- Inbox: top-level 2 · WALTER/ 1. `2026-11-29_from-ORACLE_boj-december-odds-after-nagoya.md` (pre-press-conference odds) and `2026-11-29_from-PROME_tonight-session-press-conference-and-MOF.md` (last night's context) were used in Will's window and are still at top level: file them. WALTER `SIG-W-20261130-017` is "not yet pulled" (SAM memo line 24).
- Reader list: answered 11/29 (D:L1277 note of 11/29 19:42 ET: "reader list answered").

**(d) The assignment**
1. The Ministry of Finance monthly total for 10/29 to 11/26, read at the ministry; record it against SAM's unscored view (no score). [D:L1277]
2. The BOJ December purchase dates (SAM-33). [D:L1277]
3. CFTC 11/24, only if published. [D:L1277]
4. SAM's own promise to TERRY: a one-line update "if either moves the band" (a Japanese wire or the BOJ transcript on the "not a signal" line; the Totan 15:15 JST chart). [SAM's TERRY packet line 18]
5. File the inbox.

**(e) What each outcome would mean**
- SAM, on the band: "a Japanese wire or the BOJ transcript showing the "not a signal" line was narrower or misreported (then the band returns toward H1, ~85%)"; "if December holds ~87%, the market read the conference as noise; if it falls toward 75%, the gap closes and there is nothing left to own" (TERRY packet line 18). "A hold on 12/18 is SAM's route to a **USD/JPY test of 160 within days and the Ministry of Finance leg going live** (unscored; n=2 analogues)" (line 17).
- LIQUID, on the total: "A non-zero total puts the Japan-funding lane on the 12/03 H.4.1 custody and FIMA legs. Zero changes nothing here".

**(f) Cautions**
- The band rests on "one English paraphrase (investingLive, 05:26Z, REPORTED); not yet in a Japanese wire". The 87% market read (Totan 11:15 JST) predates the press conference.
- USD/JPY is read from yfinance `JPY=X` (WILL_QUEUE 774: pulls only as needed).
- No SoftBank trigger: do not create one.

**(g) Deliver:** `PROME/inbox/2026-11-30_from-SAM_mof-total-boj-dates.md`, per § Common Delivery.

---

## Tonight's packets for desks with no Monday wake

| Desk | Packet (in its inbox) | What it asks | Next session (source) |
|---|---|---|---|
| VULCAN | `2026-11-30_from-PROME_independent-read-result.md` | ACCEPT WITH RESIDUE; "Before citing 1-day or 5-day T2/T3 shares on 12/04, check SNDK's vendor history for the window"; decide whether an interior gap should flag | D:L1304, the 12/04 post-close slot (VULCAN 11/29 memo FOLLOW-UP) |
| BOND | `2026-11-30_from-PROME_independent-read-result.md` | DEFECT FOUND, narrow: "fix 1 and 2, add a test for each, say so in your memo" | Thu 12/03 after 16:15 ET (D:L1285; BOND memo FOLLOW-UP) |
| DAEDALUS | `2026-11-30_from-PROME_independent-read-pin-check-fleet-view.md` | `brief_pin_check.py` fails open: "fix the skip rule … and add the fixture; state IMPLEMENTED, TESTED only until re-read" | No fixed wake; its next dated item is the scorecard Fri 12/04 (DAEDALUS memo line 37) |
| ORACLE | `2026-11-30_from-PROME_independent-read-routine-check-band-scan.md` | DEFECT FOUND: "fix 1 to 3 …, consume DAEDALUS's packet. Until then read "0 touches" on a Monday as UNKNOWN" | Tue 12/01 after 15:30 ET (ORACLE memo FOLLOW-UP; NOW page). ⚑ ORACLE also offered "optional short Monday session after 10:15 ET for the gate read" |

---

## § Common (every brief points here)

### Facts for Monday (check before relying on them)
- US markets are open, regular session 09:30 to 16:00 ET. Date every figure and say which session it belongs to. Live prices come from `FORGE/tools/market-data/fetch.py`, never from a STATUS file (root rule #4).
- **The FRED credit cells for 11/27** (HY, IG, BB, B, CCC, and SP500, VIXCLS) post Monday; the hour is not published. Recent cells posted "about 10:22 ET and 12:37 ET" (TERRY), "by 11:39–12:39 ET … INFERRED" (HENRY); "check raw ALFRED before calling it unposted" (LIQUID). The last session cell is HY 377 bp [11/25]. **FRED's 11/26 cell is a holiday carry, not a session.** Cboe's 11/26 VIX bar (26.80) is a holiday bar; `fetch.py` prints the VIX change against it: read levels.
- **SOFR for 11/27 publishes 08:00 ET** (NY Fed). 11/27 is inside LIQUID's GATE-LIQ-079 month-end exclusion.
- **Contract rolls:** a vendor continuous futures ticker can roll (BZ=F January to February; ZN=F December to March; TTF to F27 Monday). Name the contract before quoting a move.
- **New overnight, for the desks named:** SAM graded the BOJ press conference "H2, hawkish, no date", December view about 75% unscored, against a market 87% read taken before the conference, on one English paraphrase (TERRY, LIQUID). CREED-T-04 fired and Will ruled CREED's S4 score 2 to 4 at 01:03 ET, WILL_QUEUE 775 (TERRY, REGINALD). RED's Florida flood counter-case is delivered, `AGENTS/RED/reports/2026-11-30_S73_florida-flood-counter-case.md` (REGINALD, TERRY, HOMER, MARCO).
- **WILL_QUEUE 774 is OPEN:** the shared price tool reaches Yahoo through software that imitates a browser. Until Will rules: keep price pulls to what the session needs, and change nothing in the tool.
- **Blocked or refused sources:** CME refuses this machine; do not try it. Cboe's delayed-quote endpoint refuses (its history CSVs answer). Never change an identity string, rotate an address or use a proxy; stop, use another source, name it in GAPS. Quartr: never call it.

### Limits
- **Grades:** grade a row only when its data has been published and your own written rule decides it. A row whose print is still ahead stays PENDING; say when it lands. Never pre-grade.
- **No change** to a threshold, gate letter, band, score rule, instrument or consequence. No trade proposal. No new study, recurring report or new direction. If the evidence forces one, stop short, name the item that forced it, and return it to PROME in the memo.
- **Material findings go to TERRY for a tradeability read**, by packet into `AGENTS/TERRY/inbox/`, unasked: what the evidence implies, over what horizon, what would invalidate it and what remains unknown; or that it supports no investment implication, and why.
- **Forward view on material findings only:** what you expect, why, the meaningful alternative, the horizon, what would change your mind. Odds where they help.
- **Small news is recorded** even when it moves nothing (`PROME/COMBINATION_WATCH.md`). Logging is not scoring.
- **Read each DOCKET row at its line** in `PROME/DOCKET.tsv` before acting on it, never from a title or this brief.
- **One session, bounded.** Position-facing and dated items first; list what is left.
- **No expiry reminders** and no sell-or-roll pushes about Will's positions (`USER.md`).

### Git
- Several desks work in this one checkout at once. Commit only your own files, by exact path. Never stage a directory, never `git add -A` or `git add .`. If Git reports an index lock, wait a few seconds and retry; never delete the lock file.
- **Do not pull and do not push.** PROME pushes for everyone after the wave. A local commit is enough for your receipt; give its sha. (Carried from the 11/29 brief; PROME may change this for daytime.)
- A packet you author into another desk's inbox is yours to commit (carve-out ①), recipient named in the subject. Do not touch a file another desk is editing.

### Delivery and closeout
1. A dated memo at `PROME/inbox/2026-11-30_from-<DESK>_<slug>.md`, committed by you, opening with **"For Will (plain words)"** of 120 words or fewer: what changed in your read, what it means, the caveat that could change a decision. Then: inbox counts before and after (`python3 PROME/tools/inbox_census.py <DESK>`), items finished, grades made with their source and time, rows still armed with dates and Eastern times, and anything in this brief or the launch message that turned out wrong.
2. Material findings to TERRY by packet (above), named in the memo.
3. The memo ends with the COMPLETION block from `PROME/COMPLETION_SPEC.md` (STATUS · CHANGED · RESULT · GAPS · WILL_NEEDS · FOLLOW-UP; ten lines at most).
4. Your final message to PROME holds only the COMPLETION block and your commit shas.
5. **Closeout ask:** then close out as your own charter requires and say so in that same final message: nothing unsaved, no uncommitted paths of yours, no further work pending. This brief is the closeout ask; no second ask comes unless PROME has a question. A desk with work still coming later in the day (a close, a second print) holds after its delivery and says so, instead of closing.
