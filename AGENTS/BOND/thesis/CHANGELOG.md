# BOND THESIS — Changelog

Version history for `thesis/THESIS.md`. Newest first. Bump rules: **major (X.0)** = regime change / conviction reversal / channel restructure; **minor (X.Y)** = refinement, threshold update, prediction resolution. Every entry logs old view → new view.

**2026-12-09 maintenance (no version change, v1.2.13 stands):** current evidence legs 1–3, channel rows 1–4 and the prediction-ledger line brought from 12/1 to 12/09: official close 12/09 (2Y/10Y/30Y 4.78/4.92/5.31, bull flattener, KB-BND-667); 12/09 hike to 4.00–4.25% with 2027 dot 4.625 (KB-BND-666); December 3Y and 10Y-R registered clean, counter 3 (KB-BND-652, 655); HY 360 [12/08], three closes above 350; week-to-12/4 issuance $6.4B (KB-BND-668); ledger OPEN 3. No regime, gate, threshold, score or position change. The superseded legs are kept verbatim at `analysis/2026-12-09_checkpoint/THESIS_evidence_legs_as_of_2026-12-01.md`.

**2026-12-22 dated note (no version change, v1.2.13 stands; answers DAEDALUS's falsification sweep 7):** score-rule rulings live in `workbook/VX.tsv` and resolutions in `thesis/PREDICTIONS.tsv`; this note indexes those since 11/05 so the log shows which rules govern the composite. From here each new one gets a dated line in this file.

| Date | Ruling or resolution | Effect | Home |
|---|---|---|---|
| 11/29 | WQ-761 A | VX-BND-02: 4 = HY above 350 at a close, 5 also needs a shown freeze; VX-BND-13: 3 / 4 rule and 30-day step-down | VX-BND-02, 13 |
| 12/02 | WQ-814 A, WQ-818 A | VX-BND-07 upgrade: two consecutive sessions in a fixed 335–360bp band entered from below, VIX under 20 | VX-BND-07 |
| 12/04 (encoded 12/05) | WQ-832 B | VX-BND-02 steps 4 → 3 after two consecutive closes at or below 350 | VX-BND-02 |
| 12/12 | WQ-895 A | VX-BND-04 measure in words = three-bucket FR2004 long end; no threshold or grade changed | VX-BND-04 |
| 12/19 | WQ-944 C | Weeks ended 12/25 and 1/1 skipped in the low-issuance count; 350 line unchanged in January | VX-BND-02 |
| 11/09 | BND-33 TRUE | 3Y indirect 55.48 below I′ 57.44 | PREDICTIONS |
| 11/25 | BND-34 TRUE | HY 352 [11/19] | PREDICTIONS |
| 12/17 | BND-36 NO-VERDICT | FR2004 $155.158B, inside the band | PREDICTIONS |
| 12/24 | VX-BND-04 two-build leg MET (existing rule, first-published figures) | Dealer score 2 → 3, composite 18 → 19: FR2004 $160.531B [as-of 12/16] | VX-BND-04, KB-BND-735 |

No version bump: none changes the thesis argument, a channel, the kill, the regime or the position. The composite these rules govern is 19/35 since 12/24 (18/35 when this note was written).

---

## v1.2.13 — 2026-11-05 (**November QRA graded; auction health 4→3**)
- **Old view → new view:** F1 and F3 were open until the 11/4 QRA → **both NOT FIRED** (`KB-BND-528`): every coupon size unchanged; long-end buybacks stay $6B an op in the same two buckets; the guided $38B→$70B is the 8/19 step carried for a full quarter. The sb0607 reading stands: liquidity support on the letter, yield-reactive in timing, not YCC.
- **What weakened:** the dated-window ground for rejecting YCC. The step-up outlived its 11/4 end on a new quarterly schedule. F1 has no number; this is a judgement, and a reader using the $70B headline as the size test would disagree.
- **New evidence on the supply leg (`KB-BND-529`):** Treasury dropped "at least" from its size guidance; TBAC says coupon increases are warranted later in FY27, likely second half, mostly 2Y–10Y.
- **Auction health 4→3** on the WQ-536 A letter (`KB-BND-531`); composite 18→17. Rider: it follows the 10/26 2Y, the weakest 2Y in BOND's records. Registered prints 11/9–11/12 can reset the counter.
- **Why minor:** pre-registered adjudications resolved and a ruled downgrade applied; no channel, kill, threshold or position changed. Token `thesis=v1.2.13`.

---

## v1.2.12 — 2026-10-29 08:30 EDT (**WQ-536 RULED A: audit-only fires neither reset nor advance the clean-auction counter**)
- **Old view → new view:** the 9/15 precedent ("an I′ fire resets the counter") did not say whether an AUDIT-ONLY grade counts. BOND's interim holding (10/29 morning) treated the 10/26 2Y audit-only I′ fire as a reset and declined the downgrade → **Will ruled A, verbatim "536 lets go with your recommendation" (2026-10-29 08:29 ET; queue row `PROME/WILL_QUEUE.md` WQ-536, PROME's rec A, which BOND endorsed): only a REGISTERED fire resets; an audit-only fire is recorded beside the count.**
- **Consequence:** counter = **3** since the 10/21 20Y-R (registered CLEAN); the convergence-downgrade condition is MET on its letter and is GRADED at the 11/4–11/8 wake, unless a registered clean or fire before then changes the count. Auction health stays **4** until that grade. The 10/26 2Y (record-low indirect 45.68%) and the 10/29 7Y (audit-only) are recorded, not counted.
- **Rider that survives:** under this rule the score can ease right after the weakest 2Y in BOND's records; the 2Y is a short-end tenor, not the long-end thesis tenor.
- **Why minor:** a ruled spec clarification; no channel, kill, threshold or position changed. Token `thesis=v1.2.12`.

---

**2026-10-14 maintenance (no version change):** CurrentFORGEreceipt closesTLT82P10/12 and reducesTBT10→5;WQ357clocksurvivesforTBT. CPIinitialjump/afternoonretracement andpreCPIreal/ACMrelief recorded inanalysis/2026-10-14_post-CPI/REPORT.md. No thesis/gate/approval re-grade;fundingwindowUNGRADed remains. WQ400existingdefinition encoded only inVX19.

**October14 transition-body correction 2026-10-14T15:35:58.540263-04:00 (v1.2.11 unchanged):** Current CORE THESIS/channel table/TRADE review list brought forward from the already completed October14 report. Removes live CONTESTED/retired-credit assertions; preserves adopted TWO-PART regime, all scores/thresholds/kill/NO-ADD and source limits. Eight FLOW evidence rows refreshed and eight old dated KB observations clarified as historical CONFIRMED records; source/confidence untouched.

---

## v1.2.11 — dated note 2026-10-01 17:0x ET (NO version bump: downstream receipts only)
- TERRY's exit card `MGMT-DURSHORT-EXIT-WQ291` (`8f9e6b7d1`) and PROME's WQ-357 (`9c30a8bb8`) now exist; state = REC PENDING WILL. Token unchanged (`kill=MET-REC@2026-10-01`, `posture=HOLD-NO-ADD` until Will rules). `KB-BND-384`.

## v1.2.11 — 2026-10-01 ~16:2x ET (**the Sept-4 kill letter is MET for the 9/23 5Y `I'` fire — a recommendation, no action**)
- **Old view → new view:** kill NOT FIRED (the 9/23 fire an unpaired `I'` marker, dealer leg pending) → **kill letter MET**: FR2004 3–6Y as-of 9/23 **$60.079B** vs the WQ-291 bar **$56.586B** (PRE $47.986B reproduced, unrevised; Δ +$12.093B; margin +$3.493B; `KB-BND-383`). The kill is `I'` + a non-auction mechanism confirmation ("FR2004 dealer stock and/or SOFR−IORB"), so the dealer leg alone completes it; the funding window stays UNGRADED by ruling.
- **Consequence:** a RECOMMENDATION "exit all duration shorts" (TLT Oct-16 82P ×1 + TBT 10 sh per the 10/1 mirror) through TERRY's card and Will's [Approve] — root rule #5. Riders verbatim: ① net inventory ≠ proof of warehousing ② funding window UNGRADED ③ operational rule, no predictive claim.
- **Reported, never graded (it cuts against a warehousing reading):** long-end TOTAL $140.5B (−$3.8B w/w); 6–7Y $23.199B (−$4.646B).
- **Matrix, each on its registered letter:** row 1 4→5 · row 2 3→4 ⇒ 17/35. Token `kill=MET-REC@2026-10-01`. **Why minor, not major:** the argument and channels are unchanged; a pre-registered kill rail fired on its letter. Whether the position exits is Will's call.

---

## v1.2.10 — dated note 2026-10-01 (NO version bump: two factual updates, no thesis-level change)
- Status line: the 9/23 5Y OLD-conjunctive fire is CONFIRMED on a clean pool (dealer MAX 15.61 = a 5Y new issue; `KB-BND-377`), no longer provisional. The kill is untouched: it runs on `I'` + the WQ-291 dealer leg, graded on the 10/1 16:15 FR2004 print.
- Position table: the Sep-30 77P are gone (sold 9/30). Token unchanged (`posture=HOLD-NO-ADD`).

## v1.2.10 — 2026-09-29 (**header, regime banner and POSITION VIEW reconciled to the record — Will-directed; no thesis content changed**)

**Old view → new view (the FILE, not the thesis):** the regime banner read **"CONTESTED (~50%), NOT CONFIRMED"** — the 8/10 forum state — from 8/18 until today, **28 days after the 9/1 TWO-PART ruling that this changelog recorded as v1.2.0.** Status read "🟡 WATCH, escalating … the August refunding cleared … 29 consecutive"; Conviction read "the add-gates are pre-registered and **none has fired**"; POSITION VIEW read "no pre-registered add-gate has fired, and the nearest (DFII10 >2.5) is single-digit bp away" plus "29 consecutive sessions". On the record: gate (a) fired 9/10 (sustain MET under WQ-246, 9/26); the auction re-arm fired at the 9/23 5Y; the add was DECLINED (WQ-280, 9/24); the 29 was retracted 8/15. **Now:** banner = C-36 TWO-PART (ruled 9/1) with the per-window discriminator and the 9/22→9/29 long-end/real-led read (ACM TP share 0.89; `BND-30` grades 9/29); Status = 🟠 ELEVATED, "expensive, not broken" UNDER TEST (9/23 fire; mechanism leg 10/1, WQ-291); Conviction = HOLD no add **because the add was declined, not because no gate fired**; POSITION VIEW rewritten; matrix row 4's "LABEL CONTESTED" pointer relabelled. HYG row: the 300 marker FIRED 9/28 as an analytical re-arm; capital behind X1.

**Why minor, not major:** nothing about the standing argument, the channels, the kill or the position changed — the file caught up with rulings already made. **Why it is logged at all:** this is the second time this document lagged a regime ruling (8/10→8/18 = 8 days; 9/1→9/29 = 28 days), and the second lag is the longer one *despite* the first being written up as a lesson at the top of the file. Caught by PROME's cold read 13:2x ET, fixed on Will's instruction 16:1x ET. `MEMORY.md` bullet n+2. Pre-edit file verbatim: `thesis/archive/2026-09-29_THESIS_v1.2.9_pre-header-reconcile_snapshot.md` (crc32 `3226775222`).

**Not changed:** the kill's letter (WQ-157 ① + WQ-291 dealer leg), every exit criterion, the position, the prediction scoreboard (OPEN `BND-30`/`BND-31`).

### v1.2.9 dated note — 2026-09-28 15:22 ET (wording correction, no version bump)

**HYG puts / HY 300:** the position-rationale line said HY reclaiming 300 with velocity would "reopen" HYG puts. **Corrected:** that re-arms BOND's *analytical* watch (matrix row 4) only. The capital/sizing question sits behind LIQUID's X1 gate, CLOSED 2026-08-28 (BROCK `KB-BRK-219`), and reopens only via BROCK's 10/02 re-adjudication sitting, then TERRY + Will. No conviction change, no threshold moved, no position, `$0`. `KB-BND-348`.

## v1.2.9 — 2026-09-28 (**two Will rulings encoded; `BND-27` FALSE — credit joins the rates sell-off**)

**Old view → new view:** the DFII10 add-gate's "sustained" had no count (unfireable as written) and the Sept-4 kill's dealer leg named no FR2004 bucket for a 5Y fire. **Both now ruled (Will 2026-09-26 15:54 ET, encoded 9/28 — ~43h late, BOND dark):** sustained = 5 consecutive published H.15 closes ≥2.50 (reset on any close below; no back-scoring; NO-ADD unchanged); 5Y dealer leg = FR2004 3–6Y, trade-date window, MET iff Δ ≥ +$8.6B, with riders — net inventory is not proof of warehousing, the funding window stays UNGRADED, and the rule makes no predictive claim (`KB-BND-342`).
**Credit:** `BND-27` (65%, CCC stays <1100 through 9/30) **FALSE** — CCC 1112 [9/24], 1128 [9/25]; the HY index, which the registration called inert, went 268 → 293 in three sessions (~97th-pct velocity). The tail-only dispersion read of 9/14 is now a tail **plus** index move; the index is still 7bp under the 300 line (`KB-BND-341`).
**Rates:** official 30Y 5.49 [9/25] = third straight fresh 2026 high; 9/28 intraday the sell-off is global (US/UK/Canada/Australia +5–7bp, core euro/Japan +1–4bp) (`KB-BND-340`). No score change on row 1 (its ⇒5 letter is a long-end auction composition failure; next tests 10/7–10/8).
**What would change the view:** HY >300 with this velocity ⇒ matrix row 4 letter; the 10/1 FR2004 3–6Y print ≥ $56.586B ⇒ the kill's dealer leg (a recommendation, not an exit).

---

## v1.2.8 — 2026-09-24 (**first live-graded OLD-conjunctive composition failure (9/23 5Y) — add re-arm met, kill NOT fired; `BND-26` FALSE withdraws the "hawkish path fully paid" half of `KB-BND-283`**)

**Old view → new view:** v1.2.7 held that the priced path was a market view (right) and — from the 9/14 read — that a hawkish SEP had *little room to surprise* because ~115–130bp was already paid for (a 4.75–4.95 terminal). **`BND-26` (70%) resolved FALSE: the 1y1y printed 5.03 on the FOMC session itself and 5.08 [9/18], a new high of the 2023-forward sample.** ⇒ **The hawkish half of `KB-BND-283` §4 is WITHDRAWN, not re-banded; the 4.75–4.95 terminal band is retired for downstream reuse until re-derived.** The "market view, not guidance view" reading survives and is strengthened — the curve moved AWAY from a lower SEP median. `BND-25` (55%) TRUE: the FOMC session was belly-led (2Y +7bp), consistent with a terminal/path repricing — but in the hawkish direction.
**Auctions:** the 9/23 5Y is the **first OLD-conjunctive composition failure on this desk's LIVE-graded record** (KB searched 9/24; out-of-sample base rate 4/224 = 1.8% over 2024-01→2026-08): indirect 54.31 (lowest 5Y since 2020-03) AND dealer 15.77 (> trailing-12 max by 0.16pp). **"Expensive, not broken" is UNDER TEST, not refuted:** funding calm (SOFR−IORB −3bp), dealer share ordinary against 2023–24, and the print cleared into a hot-PMI sell-off (composite 58.4, input prices fastest since 10/2022). **Threshold fired, mechanism not shown failed.** Matrix row 2 moved 2→3 on the pre-registered cover-marker rule (BTC 2.21 < 2.28 / 2.3). The paired KILL did not fire. The TLT-put ADD re-arm condition is met; **Will DECLINED the add 9/24 13:17 ET (WQ-280, "Approve WQ-280 and WQ-281 with your recs")**.
**What would change the view:** a paired confirmation (FR2004 long-end build across 9/23, published ~mid-Oct, or SOFR−IORB positive outside quarter-end) ⇒ the demand-hole reading gains its mechanism leg; ZHAO custody/TIC showing a foreign-official step-back ⇒ indirect low is foreign, not custodial. Conversely clean October refunding legs (10/6–10/8) with indirect ≥ median ⇒ 9/23 was a concession into a data shock.
**Tool note:** `grade_auction.py` pools reopenings by ORIGINAL term (`KB-BND-314`) — verdict-neutral here, FIXED same day (`cycle_term()`; a second instance found).
**Addendum ~13:3x — the long end broke out on the same session, and it fired the duration vector's letter:** the U.S. Treasury 9/23 curve (the H.15 source, 182/182 identity) has **30Y 5.40 = fresh 2026 high (highest since 2004-07), 10Y 5.11 (since 2007-07), DFII10 2.76 (+13bp, highest since 2008-11), real-led**. ⇒ matrix row 1 ("fresh DGS30 high WITH weak composition") **3→4**, composite **14/35**. ⚠️ Disclosed: the weak composition was the 5Y, not a long-end auction, and the upgrade flatters this desk's thesis. **Correction in the same entry:** an intermediate draft called the 9/23 breakeven cells "provisional" on a mechanism already retracted by LIQUID (9/22) and WALTER (-004) — FRED computes them from Treasury curves; `KB-BND-320` CORRECTED.

---

## v1.2.7 — 2026-09-17 (**the September SEP graded against the pre-registered falsifier: NOT triggered — and the DOVISH branch failed its own prediction; `BND-29` TRUE; F2 per-op carrier built**)

**Old view → new view:** v1.2.6 carried the 9/14 asymmetry read (`KB-BND-283`): the curve priced ~115–130bp of further tightening to a terminal near 4.75–4.95, so a hawkish SEP had little room to surprise while a DOVISH one (terminal <4.75, or cuts pencilled) *"is a large repricing"* — with a pre-registered falsifier (*SEP median terminal ≥~5.00 with the curve unchanged*). **On 2026-09-16 the FOMC hiked 25bp to 3.75–4.00 (12–0, no guidance sentence; IORB 3.90 at FRED) and the SEP median path came in at 4.1 / 4.1 / 3.9 / LR 3.2 — terminal 4.125, ~88bp below the trip and 60–85bp below the curve's own priced terminal. The falsifier did NOT trigger.** **But the branch that was tested was the dovish one, and its prediction failed: on vendor closes the belly rose 3.3bp, the 10Y 1bp, the 30Y fell 1.5bp, breakevens fell 5bp (FRED official), TIP −0.38%, TLT +0.21%.** The curve held a policy path 60–85bp above the Fed's median through the one event that could have re-anchored it.

**What the thesis takes from it (working model):** the priced path is a **market view, not a guidance view** — with core PCE 3.4 and a 4.1 terminal the SEP projects a real policy rate near +0.7 while the curve prices ~+1.2 on the same inflation. That is a **credibility / inflation-risk spread between the dots and the curve, and it lives in the real-rate leg that fired the add-gate**. C-36's two-part label is unchanged (policy-path channel transmitting; curve ahead of the Fed). **The "dovish SEP unwinds the add-gate move" risk did not materialise on its scheduled day; the official curve leg is owed on the 9/16 H.15 cells, and the 9/17 Brent −4% like-for-like (BZX26 $101.62 pre-open, −3.98% vs its $105.83 9/16 settle; ⚠️ PROME correction 9/17 ~09:0x — this desk first wrote −7.05%, which was the continuous BZ=F rolling Nov→Dec, not a price move) morning confounds any 9/17–18 real-yield read in the same direction.** `KB-BND-293`.

**`BND-29` RESOLVED TRUE** (70% ⇒ a hit): DFII10 2.55 / 2.60 / 2.60 / 2.62 for 9/10–9/15 — the add-gate breach is **PERSISTENT**, the sustain SUBSTANCE; the COUNT stays Will's (WQ-246). **Position UNCHANGED: TLT puts HOLD, no add, `$0`.** `KB-BND-296`.

**F2 per-op carrier built** (PROME DOCKET L401): `monitors/buyback_f2.py` + `registry/f2_reads.tsv`, invoked from `boot_recompute.py` every boot. Scope = the letter (sb0607 stepped-up long-end NOMINAL LS ops, 10–20Y / 20–30Y, 9/10→11/4). **Zero in-scope ops have run since 9/10** (9/15 TIPS, 9/17 7Y–10Y — both out of scope) ⇒ zero arrears; six reads remain (9/24 · 10/1 · 10/8 · 10/15 · 10/27 · 11/4). Metric: newest-quartile-of-eligibles share, ON-THE-RUN iff >50% strict, base rate 0/52 — BOND-declared, not Will-ruled. `KB-BND-294`.

## v1.2.6 — 2026-09-15 (**the `I'` composition test FIRES FOR THE FIRST TIME — and it is a 🟠 marker, not a kill, by a rule written before the print; `BND-28` TRUE**)

**Old view → new view:** v1.2.5 left the `I'` test adopted (Will-ruled 8/27) but **never fired** — every graded print since had cleared it, the closest being the 8/27 7Y at +3.54pp. **On 2026-09-15 the 20Y-R `912810UX4` ($13B) printed indirect 52.47% against a bar of 61.72 frozen 2026-09-09 — FIRED by −9.25pp, and by −12.20pp against the reopening-only alt, so both conventions agree and this is not the ambiguous band case.** The thesis's composition leg is therefore LIT for the first time.

**⛔ AND IT CHANGES NO POSITION, BY A CEILING WRITTEN BEFORE THE RESULT EXISTED.** From 2026-09-11 the kill is **PAIRED** — `I'` **AND** a non-auction mechanism confirmation (WQ-157 leg ①) — and the pairing instrument, the **FR2004 weekly join (leg ②), is UNBUILT, dated 9/18**. The ceiling was registered in a pre-print record committed at **10:06:44 ET, before the auction existed**, precisely so a bearish print could not be promoted afterwards. **A live `I'` fire now sits on the other side of an unbuilt instrument — that is the thesis's sharpest open gap.**

**🔑 THE COMPOSITION READ IS A SUBSTITUTION, NOT A WITHDRAWAL, AND THIS QUALIFIES THE FOREIGN-DEMAND CHANNEL.** Indirect **52.47% is the LOWEST on any 20Y in the TreasuryDirect feed**; **direct 30.68% is the HIGHEST of the modern series (n=78)** — in the same print. Dealers took 16.85%, **below** the trailing-12 max (17.59) and below the 18% contrarian-bullish line; **BTC 2.57, fully covered.** ⇒ **the mechanism did NOT fail.** The high yield **5.4200% is the richest any 20Y has ever cleared at in the modern series**: the indirect bid stepped back at a record yield while domestic real money took the other side. **The thesis's 'foreign demand steps away' channel gains its first composition evidence AND simultaneously gains its strongest qualifier — someone still cleared it, at size, at the highest yield on record.**

**⚠️ ATTRIBUTION IS NOT SETTLED AND THE PRE-REGISTRATION BINDS THIS DESK.** It was registered before the print that a WEAK result would be **FOMC-confounded** (the SEP/dot plot lands 9/16) and that the STRONG result was the high-information one. The weak result arrived, so **its informativeness may not now be promoted.** But the signature does not match pure deferral — deferral predicts weak cover and stuffed dealers; cover held and direct set a record. **Both readings stay live and this print does not separate them.**

**⬜ The OLD conjunctive test did NOT fire** (dealer leg missed by 0.74pp) — it is calibrated to reproduce ONE auction (2026-02-18) and today was worse on indirect, better on dealer. **This is the first live print where the two tests disagree in verdict**, the strongest evidence yet that the 8/27 ruling changed something real. **The TLT-put ADD re-arm keys on the OLD test, so the add is NOT re-armed.** Convergence-downgrade counter **RESET 2 → 0**; no trim signal.

**`BND-28` RESOLVED TRUE** (80% ⇒ a hit): FRED published the 9/11 `DFII10` cell at **2.60**, so the four-day H.15 stall was a release artifact as its registration argued. The add-gate breach **EXTENDED to +10bp through**; "sustained" still has no session count (**WQ-246, with Will**). **Position UNCHANGED: TLT puts HOLD, no add, `$0`.**

**Record:** `analysis/2026-09-15_GRADE_20Y-R_912810UX4.md` · pre-print `analysis/2026-09-15_PREPRINT_20Y-R_912810UX4_and_TIPS-R_91282CRE3.md` · `KB-BND-290/291/292`.

---

## v1.2.5 — 2026-09-14 (**the add-gate's LEVEL leg fires for the first time — and it fires through the WRONG CHANNEL; `BND-22` FALSE; the gate is found to be unfireable as written**)

**Old view → new view:** v1.2.4 left `BND-22` OPEN with the 9/10 `DFII10` cell unpublished and the add-gate described as the desk's one live decision number. **`DFII10` closed 2.55 on 2026-09-10 — 5bp THROUGH the 2.50 line, +9bp in a single session, the first breach in the position's life. `BND-22` RESOLVED FALSE**, registered at 55% on the no-breach side ⇒ **a miss**, and graded **four days late**.

**🔴 THE ATTRIBUTION IS THE FINDING, AND IT IS ADVERSE TO THIS DESK'S OWN BOOK.** The breach is **FRONT-LED** (ΔDGS2 **+13bp** > ΔDGS30 **+9bp**) and **REAL-LED** (breakevens +3bp to 2.40, then **falling to 2.36 [9/11]** while the real leg rose). **`BND-22`'s own pre-registered if-FALSE branch — written 9/01, before the outcome was known — states that a front-led real breach is a POLICY-PATH event and does NOT strengthen the duration thesis the position expresses.** The TLT puts express the **inflation/term-premium** channel (the 7/09 re-scope, Will-ratified). ⇒ **the gate this desk has watched for two months fired through the channel the position is not built on.**

**Triply attributed, and the third route is the mechanism rather than a fourth observation:** (1) this desk's single-session decomposition; (2) WALTER's five-session curve vector 9/03→9/10 — DGS2 +17 · DGS5 +21 · DGS10 +18 · DGS20 +14 · DGS30 +12, **decaying monotonically into the long end**; (3) **16 of 20 sell-side shops flipped to a September hike on the 9/11 CPI** (Timiraos/WSJ, logged `C3` — distribution only, never one bank's number, and a **consensus-of-forecasters observable, NOT a priced probability**). **A front-loaded selloff is a hike repricing, not term premium and not supply indigestion.** `KB-BND-276/281`.

**🔴 A SPEC DEFECT EXPOSED BY THE FIRING, and the thesis letter is where it lives.** THESIS §KEY THRESHOLDS reads **"DFII10 >2.5% sustained"** — **with no session count**, while every sibling gate in this document carries one (10Y <4.15 = 3 sessions; SOFR−IORB >+5bp; arm-#2 = 5 consecutive). **An undefined qualifier is unfireable, and it does NOT fail safe**: it converts silently to *"never add,"* a decision nobody ruled, **and it is simultaneously blocking the vector-1 matrix upgrade**, whose trigger reads the same words. **Second instance in this desk's live specs** after `VX-BND-19`'s undefined "DISORDERLY" (`KB-BND-256`) ⇒ a pattern worth naming: **a threshold and its qualifier are two specifications, and only the numeric half gets reviewed.** ⛔ **NOT self-repaired — deliberately: the level is already through, so any count chosen now is chosen knowing the answer.** Escalated to Will. `KB-BND-278`.

**Sustain leg: 1 session, and it CANNOT ADVANCE — for an ACCESS reason, not a market one.** The **9/11 H.15 cells do not exist** on the fourth calendar day (frontier 9/10 across `DFII10`/`DGS2`/`DGS10`/`DGS20`/`DGS30`/`DFII30`). ⚠️ **`T10YIE` and `T5YIFR` DID publish 9/11 while their own components did not**, and `T10YIE ≡ DGS10 − DFII10` reproduces exactly to 2dp on 9/8–9/10 ⇒ **the data exists upstream; a release artifact.** Three instruments put 9/11 also ≥2.50 (≈2.62 `[INFERRED]`) — **and it fires nothing, held symmetrically with the 9/10 estimate that pointed the other way.**

**No conviction change, no position change, `$0` moved.** Composite **12/35**, thirteenth consecutive. **Auction health, the kill spec and the thesis channels are all untouched by this entry** — what changed is that the desk's one live decision number fired, resolved a prediction against the desk, and was found to be underspecified in the same session.

**Also recorded (not thesis-moving):** the **9/11 credit dispersion** — HY index **tightened 5bp to 265** while **CCC widened 6bp to 1,076 and BB tightened 5bp ⇒ the gap widened 11bp** ⇒ **CCC−BB 926bp = the maximum of the entire available span** (n=785), a repricing of the worst credits rather than a market-function event (`KB-BND-277`); and **WQ-157 leg ②'s two open premises CLOSED favourably** — ceiling **n=244**, SBN2022/SBN2024 **pooling defensible** ⇒ the 2022–23 stress half survives, INFERRED not VERIFIED (`KB-BND-279`).

---

## v1.2.4 — 2026-09-10 (**the refunding completes 3-for-3; the `I'`-standalone window CLOSES; the evidence runs against this desk's own book**)

**Old view → new view:** v1.2.3 left leg 3 pending and the streak at 20. **The 9/10 30Y-R `912810UW6` ($22B) graded CLEAN on every live test** — BTC 2.61 · indirect **79.48%** · direct 18.31% · dealer **2.21%** · high yield **5.3080%**, percentages of competitive accepted ($21.957B, components summing exactly). `I'` **NOT FIRED, +16.55pp** (reopening-only alt +19.21pp); OLD conjunctive **not fired on BOTH legs** (+19.53pp / −12.54pp); cover marker not fired. **`BND-23` RESOLVED TRUE** against its registered 51% base rate, margins **+3.25 / +14.13 / +16.55pp**. **21 consecutive benign since 7/9 on both definitions.**

**Why the margin SEQUENCE is the finding, not the verdict:** demand **strengthened across the refunding** rather than fading into the long end — the opposite of the supply-indigestion shape this thesis predicts. A binary TRUE would have hidden that.

**🔴 GOVERNANCE — the standalone window is closed.** WQ-157 leg ① made `I'` standalone **through 2026-09-10** and PAIRED thereafter. Both standalone evaluations are now done (9/9 10Y-R +14.13pp, 9/10 30Y-R +16.55pp) and **neither fired**. **From 2026-09-11 the kill's composition leg cannot be evaluated at all until the FR2004 weekly join lands (owed 9/18, DOCKET L271).** That is a known, dated gap — stated here so it is never silent.

**Convergence downgrade counter 1 → 2.** The 30Y-R passes both trim legs (indirect 79.48 ≥ median 65.99 **and** dealer 2.21 ≤ median 11.34). **Three consecutive triggers a trim; the 9/15 20Y-R is the third chance.** Auction health HELD at 2 and the composite HELD at 12/35 for a twelfth session — **deliberately: no pre-registered line moved, and a vector is not re-scored on strength any more than on weakness.**

**⚠️ THE PART THAT CUTS AGAINST THE POSITION, stated rather than buried.** Against the full corpus (**n=45 nominal 30Y auctions, span 2023-01-12 forward** — the window is named because a superlative without one is this desk's logged L1 error class): **dealer take 2.21% is the LOWEST of all 45** (prior min 5.88%, 2026-02-12), **indirect 79.48% is 2nd highest** (only 2024-10-10's 80.47% beat it) **and above the trailing-12 max of 77.74**, BTC 2.61 is 3rd highest, and **end users took 97.79% of competitive accepted**. It cleared at **5.3080% — essentially the 2026 DGS30 high (5.31, 8/17) — on a session the long end sold off hard.** *Expensive, not broken*, in its purest instance yet: **the threshold is extreme and the mechanism is not merely intact but the strongest print in the corpus. Level and mechanism point in opposite directions on the same day.** No conviction change — but the demand-hole leg is further from firing than at any point in this thesis's life.

**The official-bid premise (added v1.1.6, 8/20) is QUALIFIED DOWNWARD.** The first stepped-up long-end buyback ran 9/10: **$5.187B accepted of a $6.0B cap (86.5%), 23 of 40 issues, 75.1% concentrated in low-coupon (≤2.50%) deep-discount legacy paper**, top 3 CUSIPs 71.3% — **OFF-THE-RUN decisively**, holding on both vintage cuts (RED: legacy S/T 2040–43 88.05% / recent U-series 2044–46 11.95%). The **on-the-run** concentration condition is NOT met ⇒ RED's `FT-11` v1.1 activates on the off-the-run branch. **YCC-lite NOT re-adjudicated on n=1**; the 8/19 rejection stands, and `operation_type` reads "Liquidity Support" on the issuer's own record. ⚠️ **But the offer side is the thinnest this operation has ever had: cover 1.748× is BELOW the prior MINIMUM of every 10Y–20Y op on record** (n=26, min 3.22×, median 9.84×; 21st of 162 all-bucket = 13th percentile), with absolute offers **$15.7B [7/01] → $7.4B [8/11] → $10.5B [9/10]**. The cap tripled **and** offers halved, and 8/11 printed 3.70× *before* the step-up, so the softening pre-dates it. **Treasury tripled the cap and drew proportionally far less ⇒ the "an official bid exists over the position's life" premise — which cuts AGAINST this desk's puts — is weaker than v1.1.6 assumed.** n=1 at the new size; not adjudicated. ⚠️ **INFERENCE CORRECTED 2026-09-14 (`KB-BND-285`): the cap did NOT bind on this op — Treasury left $813M unused while rejecting $5.3B of tenders — so `tendered/cap` is not a demand statistic here. The arithmetic stands; the 'official bid is weakened' conclusion is DOWNGRADED TO AMBIGUOUS (absolute tenders and accepted/tendered both rank September BETTER). The robust fact is a PRICE one: Treasury would not pay the offered liquidity premium.**

**Instrument upgrade:** the **ACM 10Y term premium is now carried DAILY** (`ACM Daily`, 9/9 = **0.7073**, risk-neutral 4.1146), replacing the monthly `+0.73% [Jul-2026]` this desk had carried. It decomposes the C-36 question directly: **the 9/4 payroll session read ΔTP −7.7bp against Δrisk-neutral +9.2bp — an independent model confirmation of `BND-24`**, which had been graded off a 2s-vs-30s proxy. *(The monthly Jul cell now reads 0.8363, not 0.73 — ACM is re-estimated, so history revises; a vintage effect, not necessarily an error.)*

**Not changed:** the two-part C-36 label (9/1), the kill's letter, every exit criterion, the position. **TLT puts HOLD, no add, $0.** Will's standing 7/16 NO-ADD governs.

---

## v1.2.3 — 2026-09-09 (**`BND-24` TRUE — C-36 leg 2 gets its second out-of-sample observation; refunding legs 1–2 clean on both definitions; buyback carry corrected**)

**Old view → new view:** the 9/1 two-part C-36 ruling (policy-path channel ALIVE AND TRANSMITTING · term premium drove the July delta) rested on ONE out-of-sample print (8/28, confounded by Warsh + a global selloff). **`BND-24` registered 9/4 before the H.15 closes published and resolved TRUE 9/9: Δ`DGS2` +3bp > Δ`DGS30` −1bp on the payroll session, full vector 2s +3 / 10s +1 / 30s −1, monotonic front-led, strict pairwise resolver, tie branch declared and not needed.** The channel now has **n=2**, the second less confounded than the first. **As the row itself required: n=2 is NOT a path and the channel's status is NOT upgraded** — the label stands exactly as ruled 9/1; nothing moved toward term premium and nothing moved away. *(Kim-Wright TP rose +8.1bp the same session — recorded, not interpreted; one session.)*

**Auctions:** 9/8 3Y (ind 62.15, +3.25pp clear of `I'`) and 9/9 10Y-R (ind 79.18, +14.13pp clear pooled / +12.86pp alt; BTC 2.71 above the trailing-12 max) both CLEAN on BOTH live definitions — **the first kill evaluation on the dual-print fired nothing; 20 consecutive benign since 7/9.** Leg 3 (9/10 30Y-R, bar 62.93) is the last `I'`-standalone evaluation before WQ-157's time-split pairs it. **The OLD conjunctive add re-arm (WQ-99) did not fire at either leg.**

**Carry corrected at the primary:** the first stepped-up long-end buyback op is **9/10 (10–20Y, max $6B)**, not 9/9 (a cash-management 1Mo–2Y op). F2 is scoreable only from the 9/10 results. The THESIS text names F2 as "per-op results from 9/9" — read that as *from the first long-end op, 9/10*; the flip conditions are unchanged.

**No conviction change.** Composite 12/35 for an eleventh session. `KB-BND-246/247/248/250`. Minor bump per this file's own rule (prediction resolution).

---

## v1.2.2 — 2026-09-04 (**WQ-157 leg ① RULED — the kill's composition leg is TIME-SPLIT: `I'` standalone through 9/10, PAIRED thereafter; RETIRE rejected**)

**Old view → new view:** since the 8/27 ruling the kill's composition leg has been **`I'` standalone** (indirect < that tenor's own trailing-12 15th percentile), dual-printed against the OLD conjunctive test until the kill next evaluated. BOND's 9/2 base-rating then found that leg **cannot discriminate** — 23.2% pooled / 15.6–28.1% per tenor out-of-sample, **no TLT-5d separation** (fires down 50.0% vs 53.2% base; median +0.14% vs −0.12%; deeper margins *worse*), P(≥1 fire across 9/8–9/10) ≈ 49% — and errs toward **confirming this desk's own bear thesis**. BOND recommended **RETAIN standalone through the refunding, then PAIR; never RETIRE.** **Will ruled it verbatim 2026-09-04 08:44 ET: *"Approve 157 with your rec."*** Record `PROME/proposals/2026-09-04_wq157-leg1-RULED.md`.

**The operative sentence, as encoded on the kill surface:** **`I'` STANDALONE THROUGH 2026-09-10; PAIRED THEREAFTER — PAIRING INSTRUMENT OWED.** Through the refunding the leg is unchanged and **a bare `I'` fire moves nothing**; after it, the kill is **`I'` + a non-auction MECHANISM confirmation** (FR2004 dealer stock and/or SOFR−IORB). `I'` remains the 🟠 vector marker permanently; **RETIRE was rejected.**

**Minor bump — a ruled spec change. No conviction change, no channel change, no threshold moved on any live position, $0.** Position unchanged: TLT puts HOLD, no add; Will's standing 7/16 NO-ADD governs.

⚠️ **LEG ② IS OPEN AND IT IS BLOCKED ON THIS DESK.** The pairing cannot be base-rated until the FR2004 weekly join exists; **nothing is base-rated on it before then, and the wait is DATED 2026-09-18** on `docket/CATALYSTS.tsv` rather than left silent — PROME's ruling explicitly required a date rather than a wait.

🔴 **Feasibility established the same session, and it found a hard ceiling that would otherwise have silently truncated the join:** the **11-21Y and >21Y buckets DO NOT EXIST before the SBN2022 series break.** Probing the NY Fed API directly, `PDPOSGSC-G11L21` and `PDPOSGSC-G21` return **EMPTY on both SBN2015 and SBN2013**, while `PDPOSGSC-G7L11` returns **365 and 92 rows** over the same breaks — i.e. the long-end bucket structure was introduced at 2022-01-05 and the emptiness is the **issuer's reporting history, not a tooling or access limit.** ⇒ the join is bounded at **n=243 weekly prints** (130 SBN2022 + 113 SBN2024, 2022-01-05 → 2026-08-26). **That is workable — it spans the 2022–23 hiking cycle and SVB, so it contains genuine stress rather than only the calm regime — but any claim of deeper history on these buckets is false.** Recorded before the build so the constraint is a premise rather than a discovery. `KB-BND-233`, `KB-BND-234`. Class: `[[finding_instrument_cadence_cannot_resolve_the_claims_window]]` / `[[finding_lenient_parser_reports_unparseable_as_a_behavior]]` — an empty series returned with a clean 200 is the same shape as the SBN2022 stale-break defect this fetcher was built to fix.

**Unchanged obligations restated on the record:** F2 read to RED **per op from 9/9, never batched** · T6 NO-VERDICT · TLT puts HOLD, no add · refunding graded 9/8–9/10 on the seven bars frozen 9/2 under the WQ-162 basis.

---

## v1.2.1 — 2026-09-02 (**the KILL's composition-failure leg is base-rated and cannot discriminate as ruled · 2Y FRN contamination found/fixed · `FL-BND-12` confirmed out-of-sample**)

**Old view → new view:** the 8/27 Will ruling extended MATRIX_V2's `I'` (indirect < per-tenor trailing-12 15th percentile, standalone) to the thesis kill, prospectively, dual-printed until the kill next evaluates 9/8–9/10, with the per-tenor base-rating owed 9/4. **Delivered 9/2:** out-of-sample, per tenor, `I'` fires **15.6–28.1%/auction** (23.2% pooled; OLD conjunctive 1.8%) and on the draft's own yardstick (TLT close→close+5) fires hit **50.0% vs 53.2%** for all auctions, median **+0.14% vs −0.12%** — no separation, wrong-signed, and worse at deeper margins (≤−3pp: 31.6%; OLD min-only 40.9%; two consecutive same-tenor fires 46%). **P(≥1 fire across the refunding) ≈ 49%.** ⇒ the matrix marker stands as ruled; **the kill leg as ruled is a coin flip that fires in the direction that confirms this desk's own thesis.** Minor bump — no regime change, no position change, **no threshold moved** (dual-print stands; Will-gated question §5 of the record). Record: `analysis/2026-09-02_MATRIX_V2_per-tenor-base-rating.md`; tool `monitors/matrix_v2_base_rate.py`; `KB-BND-222`.

**Defect disclosed:** the 2Y benchmark pool contained **43 two-year FRN rows** (`floatingRate=Yes` at TA_WS; `securityType Note`, `originalSecurityTerm 2-Year`). Every 2Y bar published 8/27 was FRN-set (min 50.91 / dealer max 49.09 / `I'` 55.75 → clean 53.21 / 24.12 / 54.82). **No verdict changes** (8/25 2Y cleared by >11pp either way; BND-18/19/20 grade as frozen). `grade_auction.py` patched. `KB-BND-221`. Class: `[[finding_instrument_measures_a_superset_of_the_thesis_subject]]`.

**`FL-BND-12` (oil shock → breakevens ONLY, real leg insulated) — SECOND out-of-sample pass, opposite direction:** `BND-21` resolved **TRUE** 9/2 — `DFII10` [9/1] = **2.44, +0.0bp** (bar ≤2.46, margin 2.0bp) while `T10YIE` [9/1] +4.0bp / `T5YIE` +6.0 / `T5YIFR` +2.0. The 7/24–27 crude COLLAPSE moved breakevens −7bp with DFII10 flat; the 9/1 ~+5% Brent SPIKE moved breakevens +4 to +6bp with DFII10 flat. **Symmetric, both signs, both at zero real change.** `KB-BND-223`. Caveat that travels: the 9/1 nominal was `DGS10` +4.0 = real +0.0 + BE +4.0 (identity closes to 0.0), so the 9/1 SESSION was ~100% breakeven where the WEEK into it was ~100% real (v1.2.0 leg 1) — two adjacent moves, opposite signatures, and neither is a term-premium event.

**Frozen for the refunding (pre-registered 9/2):** 3Y `91282CRL7` `I'` <58.90 · 10Y-R `91282CRF0` <65.05 (reopening-only alt 66.32) · 30Y-R `912810UW6` <62.93 (alt 60.28); OLD conjunctive bars beside each in `monitors/AUCTION_HEALTH.md`. `BND-23` registered (55%: `I'` fires at none of the three).

---

## v1.2.0 — 2026-09-01 (**C-36 RULED: the label is TWO-PART.** The board's oldest open ask closes on a pre-registered branch that resolved on published data)

**Old view → new view:** C-36 has sat **CONTESTED ~50%** since the Will-ruled 8/10 financial-conditions forum downgraded it from a one-part *"policy-path-led"* CONFIRM (~80-85%). It is now ruled **TWO-PART: the policy-path channel is ALIVE AND TRANSMITTING · term premium drove the July delta.** Minor bump — this is a **refinement that narrows a claim**, not a regime change or conviction reversal; the underlying real-rate / higher-for-longer regime is unchanged and no position moved.

**What decided it — and the order matters, because it is what makes this clean:**
HENRY froze **HEN-42 = DENY (FINAL)** on 8/28, then sent an unrequested **self-correction** the same morning: their DENY is *"the 7/17→7/23 delta was NOT policy-path-led AND the four-week path re-steepened"* and explicitly **NOT** *"the policy-path channel is dead."* With it they **pre-registered, before publication, how each branch of the pending 8/28 print should be read** — all three branches DENY, but the **label** differing by branch. That pre-commitment is what stops this being a post-hoc branch pick.

**The 8/28 print (published Mon 8/31; graded here 9/1 at the FRED primary, cache-busted):**

| | 8/27 | 8/28 | Δ |
|---|---:|---:|---:|
| DGS2 | 4.20 | 4.34 | **+14.0bp** |
| DGS10 | 4.67 | 4.73 | **+6.0bp** |
| DGS30 | 5.19 | 5.22 | **+3.0bp** |

**Δ2Y > Δ10Y > Δ30Y — MONOTONICALLY FRONT-LED**, 2s10s **47 → 39bp** (−8bp), 2s30s **99 → 88bp** (−11bp), against a **measured** +17pp Sept-hike repricing (Kalshi 0.31 → 0.48). ⇒ **HENRY's branch 1: leg 2's mechanism CONFIRMED LIVE.** The policy-path channel transmitted a large measured shock on the third hawkish catalyst of the window.

**⇒ THE RULING: C-36 is TWO-PART.** A **one-part term-premium label OVER-READS** HEN-42, which is HENRY's own words about their own verdict. A one-part *policy-path* label is equally dead — leg 1 (2s10s *keeps* flattening from +34 [7/23]) failed **21 of 21** published sessions, and the long-end real **led by 8bp** over 7/23→8/26 on this desk's own v2 discriminator.

**⚠️ The v2 discriminator now runs AGAINST the CONFIRM it once produced, and that is recorded rather than quietly dropped.** BOND ruled in July that *"a term-premium expansion requires the LONG-END real to LEAD."* Re-run by HENRY over 7/23→8/26: DFII5 **−11** · DFII10 −9 · DFII20 −5 · DFII30 **−3** ⇒ long-end real led by 8bp. **The exact test that produced this desk's July CONFIRM now produces DENY.** HENRY flagged it *to* BOND rather than around it.

**Caveats that travel with the ruling — none of them optional:**
- **One session is not a path.** Branch 1 confirms the **mechanism transmits**; it does **not** re-establish a four-week policy-path *trend*. That is exactly why the label is two-part rather than a re-CONFIRM.
- **The 8/28 tape is confounded**: Warsh's keynote, a +17pp hike repricing, and the front end of a global synchronised selloff all land on one session.
- **The term-premium half rests on a MODEL** (Kim-Wright `THREEFYTP10`, n=1 model, ~3-4 session lag, model output not a market price), and on ACM which is **monthly, not daily**.
- **NOT a re-CONFIRM of the 8/10 downgrade's rejected one-part label.** The forum's guard-rail stands: this does not move C-36 "toward term premium." It splits it.

**Consumer note:** LIQUID independently registered the same mechanism from the other side — *"credible-hawkish Fed rallies the long end"* (`KB-LIQ-060`, June, re-fired out-of-sample on a Jackson Hole keynote as `KB-LIQ-112`). **Two desks, different instruments, same signature, and LIQUID disclosed it cuts against their own duration-divergence framing.**

**KB:** `KB-BND-211`. **Encoded to:** `STATUS.md` regime line · this CHANGELOG · `thesis/THESIS.md` header.

---

## v1.1.9 — 2026-08-27 (later — Will rules the kill-scope question v1.1.8 left open; the legs EXTEND, prospectively)

**Old view → new view:** v1.1.8 adopted the MATRIX_V2 legs for the **escalation matrix** and deliberately left the **thesis kill** untouched, with the scope question flagged to Will and no action pending → **Will ruled the legs EXTEND to the kill's composition-failure test.** There is now **ONE composition-failure definition on this desk**: *indirect below that tenor's own trailing-12 **15th percentile**, sufficient alone*, with **dealer dropped as a bearish criterion**. Conviction unchanged. No position moved. $0.

**Will's word:** *"go with your rec"* — on PROME's presentation of WILL_QUEUE row 93. Canonical record: `PROME/proposals/2026-08-27_matrix-v2-kill-scope-RULED.md`.

**The three ruled parts**
1. **EXTENDED, PROSPECTIVELY** — governs matrix AND kill for auctions graded **from 2026-08-27 forward**.
2. **HISTORY PRESERVED** — the 18 consecutive benign resolutions since 7/9 are **not re-scored**; they stand as graded under the definition that graded them.
3. **DUAL-PRINT** — both definitions reported side by side until the kill next evaluates (~9/8–9/10 cluster), so the difficulty shift is on the face of the record.

**Live state under both, as encoded in STATUS**
| Definition | Test | State |
|---|---|---|
| OLD (retained for the dual-print) | ind < trailing-12 MIN **AND** dlr > MAX | 18 consecutive benign since 7/9; no failure at any tenor |
| NEW (in force 8/27 forward) | ind < trailing-12 **15th pctile**, standalone | n=1 — the 8/27 7Y printed **60.78%** vs its **57.24%** bar, clean by **+3.54pp** |

**The two definitions agree on today's state**, and the counterfactual on the three dark-session prints was **computed, not asserted** (`I'` would have fired on none: 2Y +10.26pp · 2Y-R +10.44pp · 5Y +2.03pp clear). **So the re-definition changes no live verdict — luck, not vindication.**

🔴 **Direction disclosed, because this is the change that needs it.** The new test is **strictly easier to fire** — the bar rises (7Y 56.42 → 57.24) *and* the dealer conjunct that vetoed it is removed — **and the kill firing is what CONFIRMS this desk's own standing bear thesis.** BOND halted on precisely this and asked rather than ruling it; the ruling record names the halt as part of why the ruling is clean.

⛔ **What was NOT extended — flagged to PROME, not self-ruled.** Three live uses of "composition failure" sit outside "matrix AND kill" and were left governed by the OLD conjunctive test:
- the **TLT-put ADD re-arm** (`TRADE.md`) — an *add* gate on a live position under Will's standing 7/16 NO-ADD; loosening it is the same direction-of-benefit problem, one hop over;
- the **outbound cross-agent trigger** (`CLAUDE.md` signals table, `PROTOCOL.md`) — a routing spec that tells LIQUID/ZHAO what BOND is claiming;
- **`grade_auction.py`** — still computes the old conjunctive test; **unpatched deliberately.** Until the kill next evaluates, the tool's print *is* the OLD-definition half of the dual-print — **useful, and not the authority.** Patch owed before the old print retires.

**Untouched:** the kill's other legs (BTC <2.3, SOFR−IORB positive), every frozen pre-registration (`BND-18/19/20` grade on their own frozen letters), the composite, and every score.

**Late same-day addendum (no version bump — a caveat attached to existing evidence, no thesis change, no threshold moved).** Channel 4's evidence cell carried daily Kim-Wright term premium as *"~83% of the 10Y move"* with no denominator. Recomputed across four windows at the FRED primary (`KB-BND-204`): the share is a ratio over a **3bp** 10Y move, and the same statistic returns **337%** on 7/13→8/25 (10Y +2.0bp) and **220%** on June (10Y −3.0bp) — noise wearing a percentage sign. ⇒ **The cell now carries KW-TP in bp (+2.5bp) with the share demoted and the denominator stated.** The substantive claim is unchanged: 7/13→8/07 is a long-end-led bear steepener (2Y −7bp, 30Y +9bp), which is the term-premium signature on this desk's own falsifier, and `C-36` remains Will-ruled **CONTESTED ~50%**. ⚠️ **Recorded because the rule was issued to RED first and applied here second** — a caveat sent outward and not encoded inward is the asymmetry this desk logs.

---

## v1.1.8 — 2026-08-27 (the Will-ruled MATRIX_V2 adoption is EXECUTED; the 8/25–27 cluster graded)

**Old view → new view:** the escalation matrix's auction leg could only escalate through a **conjunctive** composition-failure test (indirect below trailing-12 MIN **AND** dealer above MAX) whose base rate is near zero by construction → **indirect alone, at the per-tenor 15th percentile, now fires 🟠 standalone**, and **dealer is no longer a bearish criterion at all**. Conviction unchanged. No threshold moved on any live position. No composite move.

**What landed**
- ✅ **§1 + §3c ADOPTED**, executing Will's 2026-08-20 ruling (*"Approved on both - implement per your rec"*). Registered **PRE-PRINT** against the 1PM 8/27 7Y: `I'` fires at **indirect <57.24%** of competitive accepted (trailing-12, 2025-08-28 → 2026-07-28, n=12). Dealer retained as **descriptive** and as a contrarian-**bullish** note >18%. Full working → `analysis/2026-08-27_MATRIX_V2-adoption_and_8-25-27-cluster-grade.md`; `KB-BND-173`.
- **Convention resolved rather than picked.** §3d specifies %-of-**offering**; this desk grades %-of-**competitive-accepted**. Both computed: **57.15 vs 57.24 — a 0.09pp gap**, because competitive accepted is 99.75–99.90% of offering at all twelve 7Y auctions. Adopted on competitive-accepted; a print inside that band is reported CONVENTION-DEPENDENT and graded both ways.
- **The 8/25–27 cluster graded** — 8/25 2Y, 8/26 2Y-reopening, 8/26 5Y, all 🟢 CLEAN, no cover marker, no composition failure. **17 consecutive benign coupon resolutions since 7/9** (14 as recorded 8/21, +3). `KB-BND-172`.
- **`BND-18` TRUE** (+0.03, and the same print is −0.00 against the trailing-12 *mean* — a thin hit, reported as thin). **`BND-19` FALSE**, broken on the 5Y leg **by 0.24pp**, all three legs recorded as the registration requires. **`KB-BND-092` closed REFUTED-AND-MOOT** on LIQUID's pre-registered B2 branch, frozen 3 days before the print (`KB-BND-177`).

**What was NOT done, and why — the three that matter**
1. 🔴 **The thesis kill's dealer leg is UNTOUCHED.** Read widest, "drop dealer as bearish" would strip it from the kill — **making this desk's own bear thesis easier to confirm.** Escalation-matrix scoring ≠ licence to loosen a **kill criterion on a live position** in the author's favour; `TRY-FIRE-004` is live. **Flagged to Will as a question; no action pending.**
2. 🔴 **The adoption was owed at the pre-registrations PLURAL and TWO of four printed un-adopted** (desk dark 8/24–8/26). Rule is **forward-only** per §3d's own audit rail and was **not** back-applied. **Counterfactual computed, not asserted: `I'` would have fired on none of the three.** The slip changed no verdict — **luck, not vindication.**
3. ⚠️ **The rule's bite is uneven and the adoption did not predict it.** `I'` sits above the trailing-12 min by **+4.84pp (2Y) / +0.82pp (7Y) / +0.24pp (5Y)** — at the 5Y it barely loosens anything. **One rule, three strictnesses** ⇒ the 9/4 base-rating **must report per tenor, never pooled** (`KB-BND-174`).

**Two live-value defects removed from this durable doc, found while editing it.** The Status line declared THESIS *"deliberately carries none"* of the live values two sentences after carrying **"29 consecutive `DGS30` sessions"** — a figure **retracted 2026-08-15** and standing at **36** when found — plus a stale **−14.3%** dealer drawdown (live −14.8%). Both replaced by pointers to STATUS. ⚠️ **The disclaimer is what made it dangerous: it stops the reader checking.**

**Still owed:** MATRIX_V2 **base-rating by 9/4** (Will-ruled, per tenor) · quarterly percentile-snapshot table in `monitors/AUCTION_HEALTH.md` by 10/1 · a direct-take base rate for 2Y reopenings (`KB-BND-175`) · **(c) BTC-confirmatory-only remains genuinely HELD, not ruled.**

---

## v1.1.7 — 2026-08-21 (Will-tasked audit of THESIS: four corrections, one of them a superseded GOVERNANCE state)

**No conviction change. No threshold moved. No channel added or removed.** This is a corrections release, and the corrections are listed worst-first.

**1. 🔴 A SUPERSEDED GOVERNANCE STATE — the worst of the four, and it is not a number.** The v1.1.4 adoption note recorded legs **(a)** *indirect at the per-tenor 15th percentile, sufficient alone* and **(b)** *drop dealer as a bearish leg* as **⏸️ HELD, "none has been base-rated."** **Will RULED implement on 2026-08-20** — verbatim *"Approved on both - implement per your rec"* (DAEDALUS MATRIX_V2 structure review): **§1 = drop dealer-as-bearish entirely, §3c = indirect sufficient ALONE at the 15th per-tenor percentile**, both landing at the **8/25–27** auction-cluster pre-registrations. **A durable doc carrying a dead governance state is worse than one carrying a stale number: a reader will re-check a level, and nobody re-checks whether a ruling landed.** *(c) BTC-confirmatory-only remains genuinely HELD.*
   🔴 **AND THE SEQUENCE IS THE POINT — caught on a same-session double-check of this very correction, not on the first pass.** The ruling has TWO dated items, not one gated on the other: **ADOPT §1/§3c at the 8/25–27 pre-registrations** *and* **DELIVER the base-rating by 9/4.** **That deliberately INVERTS this desk's standing base-rate-first default**, and the v1.1.4 text preserved in THESIS still reads *"the hit-rate and separation measurement is owed before any of (a)/(b)/(c) ships"* — **a precondition the ruling supersedes.** My first correction said only "no longer HELD" and left that contradiction standing for a reader to hit. The measurement is still owed — **by 9/4, after adoption, not before it.**
   ⚠️ **OPEN ITEM, flagged rather than quietly skipped:** BOND pre-registered `BND-18/19/20` for this cluster on 8/21 **without** adopting §1/§3c. Those are BOND's own predictions and are unaffected — **but the ruled MATRIX_V2 adoption is separate and still owed before 8/25.**

**2. A PREMISE ASSERTED IN THE BODY THAT THIS FILE'S OWN HEADER HAD ALREADY QUALIFIED.** *"Regime clarification (7/6): no Fed backstop at the coupon/long end"* stood flat in the ACTIVE EPISODE section while the v1.1.6 version note at the top already recorded that `VX-BND-16` fired on 8/19 and that long-end absorption is **no longer entirely private/foreign/dealer** from 9/9. **Upstream qualification present, in-place amendment absent** — the same shape DAEDALUS flagged on `NEXUS_BRIEF` the same day, and the third file found carrying it. Qualified in place; still *threshold fired, mechanism NOT confirmed.*

**3. FR2004 vintage 8/05 → 8/12, in TWO places (lines 52 and 107) — the 7th and 8th surfaces found a print behind.** One was missed by the very guard built that morning: `check_fr2004` scanned the live surfaces and **skipped the durable docs.** Coverage extended to `THESIS`/`PROTOCOL`/`CLAUDE.md` the same session, and the extension immediately found the 8th. **The derived figure was stale too** (−17.1% off peak; live −20.9%) — a derived figure does not inherit a level fix.

**4. The thesis-kill's SOFR−IORB leg still cited `+1bp on one print`.** It fully reversed — **+1 [8/17] → 0 [8/18] → −3 [8/19] → −2 [8/20]** — so the funding leg is **no longer met on its letter and all three kill legs are un-met simultaneously.** STATUS and TRADE were corrected on 8/21; this durable doc was not.

**Also:** prediction scoreboard re-mirrored (`BND-18/19/20` were registered 8/21 and missing here — the same mirror break found on `STATUS.md` hours earlier), and the retired **`FAILED`** token annotated (the ledger canonicalised on **`FALSE`**; carrying two tokens for one state silently breaks every count of resolved outcomes, calibration included).

**What was checked and found CLEAN:** the no-live-values rule — **zero date-stamped numbers in the whole document**, with both the KEY THRESHOLDS and POSITION VIEW sections explicitly delegating live readings to STATUS. That discipline held.

---

## v1.1.6 — 2026-08-20 (VX-16's RED trigger FIRED — the long-end buyback cap was lifted; one load-bearing premise now qualified)

**One structural change and one confirmation. No conviction move.**

**1. 🔴 `VX-BND-16`'s registered RED trigger FIRED on 2026-08-19 and this document did not know it for a day.** Treasury `sb0607` **doubled** the long-end liquidity accept cap, **$2bn → ≥$4bn/op** (10-20y AND 20-30y nominal, window 9/9→11/4), verified at the primary. The vector read score 1 and `TRADE.md` still said *"($2B cap held.)"* until 2026-08-20; found by DAEDALUS's Will-directed structure review.

**Graded the way this desk is built to grade: THRESHOLD FIRED, MECHANISM NOT CONFIRMED.** The measurable clause is met, so `VX-BND-16` moves **1 → 4**. The interpretive clause in the same trigger cell — *"YCC-lite / stealth long-end suppression"* — is **rejected on the letter**: capped size, dated window, **no yield target**, no unlimited commitment. YCC's defining feature is an elastic quantity pledged at a price; this is a fixed-ish quantity with no price. Adopted premise: **liquidity-support on the letter, yield-reactive in timing.** Flip conditions **F1/F2/F3** registered, none resolved. ⚠️ **Spec defect named: the trigger FUSES a measurement with its interpretation in one cell**, so "did it fire?" has no clean answer — scored **4, not 5**, because 5 would import a label rejected on evidence the day before (`KB-BND-099` class; re-cut goes into the 8/25–27 cluster under the Will-ruled MATRIX_V2 adoption).

**⇒ THE THESIS CONSEQUENCE, which is real regardless of the label.** This document's post-QT section argued that with the Fed buying only T-bills, **long-end absorption is entirely private/foreign/dealer** — no coupon backstop. **From 9/9 that is no longer true.** An official bid sits in 10-30y through 11/4. The premise is **QUALIFIED, not removed**: the bid is capped, dated and small against the stock (~$32–40bn over the window vs a $31.45T stock and $16B per tenor per month), so it is a flow nudge, not a backstop. But "entirely" was doing work in the argument and it is no longer accurate. **It also contaminates curve-shape attribution for policy-path-vs-term-premium from 9/9 — which is precisely why HEN-42 must resolve on schedule (8/29) and must not extend.**

**2. The 14th straight benign demand resolution, and the strongest single one.** The 8/20 30Y TIPS reopening (`912810US5`, $8B) cleared with **indirect 84.45% of competitive accepted — the highest of the 7 held 30Y TIPS** (prior max 78.30) — with **BTC 2.82** (prior max 2.78) and **dealers at 2.10%, BELOW the prior MINIMUM of 2.49.** `BND-17` **RESOLVED TRUE, +8.28pp**. This was the cleanest real-money referendum available on the real-yield level, taken with **DFII10 at 2.41**, near the top of its post-2023 range: **real money did not balk at the level.** ⚠️ *Superlative scope: series 30Y TIPS · basis %-of-competitive-accepted · window 2023-02-16→2026-08-20 · n=8. 30Y TIPS predate 2023 — the earlier window is UNCHECKED, not unavailable. `re-test: 2026-09-20`.*

**3. ⚠️ A CALIBRATION SIGNAL THAT BEARS ON THIS THESIS AND IS RECORDED HERE RATHER THAN BURIED IN THE PREDICTION BOOK.** Two consecutive auction pre-registrations landed on the **wrong side of a benign outcome, both in the same direction**: `BND-14` FALSE at 60% (over-confident bearish, 8/19) and `BND-17` TRUE at 45% (under-confident benign, 8/20). **This desk keeps pricing auction demand WEAKER than it prints.** n=2 is not a verdict and nothing is adopted on it — but the thesis's own discriminator (composition failure) has now failed to fire **14 consecutive times**, and the standing question raised to Will on 8/20 is whether that run is information about the **EXPRESSION** rather than noise. **Registered as an open question, deliberately not resolved here.** Natural adjudication point: **8/29**, when T6 and HEN-42 both resolve.

**No conviction change. No threshold moved. Composite 12/35 unchanged.**

---

## v1.1.5 — 2026-08-20 (sub-channel 6(a) MEASURED; the v1.1.4 blocker found discharged)

**Two changes, neither a conviction move.**

**1. Channel 6(a) 'global term-premium correlation' is measured for the first time, and it is WEAK for Japan.** Prompted by SAM's CH-016 scope defect (their two-hypothesis test cannot see a global common factor). BOND's first attempt — rank of cumulative Δ across sovereigns over a window — **failed as an instrument**: 7 one-week windows gave 7 distinct orderings and the HORIZON flipped the conclusion (`KB-BND-148`). **The diagnosis was that the estimator, not the data, was broken:** rank discards magnitude, so near-tied legs shuffle on noise, and the lookback was a free parameter that let the analyst pick the answer.

**Replaced with a factor decomposition on DAILY changes** (n=239 aligned days, 2025-08→2026-08; DM factor = mean standardized daily Δ of US/EA/UK 10Y, Japan excluded from the factor so the test is not circular):
  · **R²: US 66.6% · EA 77.8% · UK 78.6% · JP 6.8%** — betas 3.74 / 3.21 / 4.88 vs **JP 0.92** bp per 1σ
  · pairwise daily-Δ correlation **JP–US 0.11** vs **EA–UK 0.74**
  · episode 7/13→8/18, three-way split of Japan's **+14.8bp**: drift **+13.3** · **common factor only +1.6** · idiosyncratic ~0
⚠️ **A non-synchronous-trading artifact was hypothesised and REFUTED** — lagging Japan to the prior US session makes correlations *worse*, not better. The decoupling is real.
⚠️ **Caveats that travel:** this is the **10Y**, while channel 6 names the **super-long** — a proxy, not the thing itself. Episode window n=24. Betas assume stability over the estimation year. AU excluded (weekly file cadence).
⇒ **Consequence:** a global common factor is a weak explanation for a JGB move and correspondingly weak as a channel into the US long end. **This CONTRADICTS BOND's own 8/20-morning read** ('Japan below the DM median ⇒ evidence toward a common factor'), which was a one-week rank artifact and is retracted (`KB-BND-145` → CORRECTED, `KB-BND-148`).

**2. The v1.1.4 ADOPTION-NOTE blocker was itself stale (n=3 of the class).** It held (a)/(b)/(c) + the VX-01 revert-rule on *"the 370-row corpus is stale to 2026-05-28 and carries a destructive-write defect."* **Both halves false:** 390 rows through **2026-08-13**, refreshed 8/18 21:44, and **structurally intact** (uniform width, zero ragged rows, proper terminator). **The base-rating has been unblocked since 8/18 and nobody knew.** ⚠️ **Nothing adopted** — the base-rating is real work, still owed. Same shape v1.1.4 itself fixed for FR2004.

---

## v1.1.4 — 2026-08-18 (staleness sweep: the 8/10 regime downgrade was MISSING from this document for 8 days; an internal contradiction, a stale unavailability blocker, and a hardcoded-single-tenor kill gate all fixed)

**Trigger:** Will-tasked full staleness sweep of every BOND core document, run after a boot found the long end at a 19-year high and the August refunding ungraded.

**⚠️ The headline is a process failure, not a market call: `STATUS.md` carried the 8/10 C-36 downgrade and THESIS did not.** For **8 days** the durable document — the one a reader consults for the standing argument — asserted "policy-path-led" as settled canon, including an explicit instruction *"do NOT restate this as term premium."* The desk had already moved that label to **CONTESTED ~50%.** *(Flagged as a risk in the 8/15 closeout — "THESIS has not been read end-to-end since 7/28 and the 8/10 downgrade may not be reflected in it — flagged, not assumed." It was not reflected. The flag was right and the verification was owed a session earlier.)*

| # | Old view | New view | Basis |
|---|---|---|---|
| 1 | **Label:** "real-rate / higher-for-longer (policy-path-led)", stated as corrected canon; readers instructed not to say "term premium" | **CONTESTED ~50%**, banner at the top of the file; the do-not-say-term-premium instruction **suspended** | 8/10 forum, Will-ruled in-session |
| 2 | Channel 4 posture: policy-path-led, term premium "flat over the move" | **Driver disputed and window-dependent.** 7/6→7/13 belly-led flattener (policy path — stands for its window); **7/13→8/07 long-end-led STEEPENER with term premium ≈83% of the 10Y move** | FRED `THREEFYTP10` (daily Kim-Wright), added to the dashboard 8/18 |
| 3 | Status line: *"dealer long-end inventory is at a record"* | **Record retired; long-end stock −14.3% off the 6/24 peak** | ⚠️ **This CONTRADICTED item 1 of the same document, which had recorded the record as unwound on 7/28.** An internal contradiction that survived 21 days |
| 4 | Thesis kill + TLT re-arm: **"indirect <56.4% AND dealer >13.2%"** | **Indirect below the tenor's own trailing-12 MIN and dealer above its MAX** — stated as the rule | ⚠️ Those were the **7Y** cut-offs, hardcoded as if general, **directly beside the file's own instruction not to reuse the 7Y numbers.** The 10Y's indirect min is 63.95% and the 30Y's is 59.52% — the 7Y bar applied to them is simply the wrong bar |
| 5 | Dealer-absorption downgrade: *"UNSCOREABLE — no FR2004 print pulled since the 6/17 as-of; 5 owed. The vector is blind"* | **Fired 7/28; scoreable weekly and current through the 8/05 as-of** | ⚠️ **A stale unavailability blocker, live for 21 days after the gap closed** — telling every reader, this desk included, that a working scriptable instrument was unavailable. **n=2 with the `PROTOCOL.md` FR2004 line fixed 8/15** |
| 6 | Credit: "re-activated, quality-INDISCRIMINATE" | **Fully round-tripped** — HY 268 → 287 → **267**, below where it started; the CCC tail's "new highs" clause also gone (1024 → 1012) | FRED direct, 8/14 |
| 7 | Working model: **eleven straight** benign tests | **Twelve** — the August refunding ($125B, 8/11–8/13) cleared with **no composition failure at any tenor**, the 30Y clearing **5.216%, highest since 2001**, clearing its own failure bar by **7.33pp** | TreasuryDirect primaries, graded 8/18 (5 days late) |
| 8 | Prediction scoreboard ended at BND-11 | **BND-12 FALSE · BND-13 TRUE · BND-01 FAILED**, and the book is **EMPTY** — zero OPEN predictions with T6/T7 running on frozen text | `thesis/PREDICTIONS.tsv` |

**Spec changes: two of five adopted, three held — see the ADOPTION NOTE in THESIS §EXIT/FALSIFICATION.** Adopted **(d)** mandatory residual branch and **(e)** per-leg margin at resolution — both pure discipline, no calibration risk. **Held (a)/(b)/(c)** because all three change *what fires* and **none has been base-rated**, and the corpus that would base-rate them (`data/auction_history_*.csv`, 370 rows) is **stale to 2026-05-28 with a known destructive-write defect.** Refresh → base-rate → then adopt or reject. Also held: the VX-01 revert-rule speed question, now **n=2** (VX-01 round-tripped 2→3→2 in 11 hours on 7/28; the dealer trigger fired and was unfired by the next print on 8/18).

**No conviction change, no position change.** TLT puts HOLD, no add; Will's 7/16 NO-ADD stands; composite unchanged 12/35 with no vector moved. **The label is CONTESTED and BOND has not moved it — that is forum/Will-gated, and the 8/10 ruling carries an explicit guard-rail against exactly the conflation this new evidence invites.** Routed to HENRY (HEN-42 resolves 8/29 on the same question) and PROME.

---


## v1.1.3 — 2026-07-28 (falsifier RE-SPECIFIED after a self-caught mis-specification; oil→breakeven confirmed out-of-sample; credit re-activated)

**Triggers:** HENRY's 7/28 challenge that the joint HEN-42 falsifier "passed on its letter but not on its evidence" + the 7/27 2Y+5Y grade off TreasuryDirect primaries + a 12-item mail drain that surfaced two stale load-bearing values on BOND's own surfaces.

> ### ⚠️ AMENDMENT, same day (~04:45 ET) — two things this entry got wrong about itself
>
> **(a) Item 1 below was not true of the file when it was written.** The bump declared the falsifier apparatus "re-specified from tail-keyed to composition-keyed" after only the THESIS *header* had been changed. A full read that afternoon found **three tail-keyed gates still live** in the body — the thesis kill, the TLT-put re-arm, and the KEY THRESHOLDS table. They are fixed now, so the claim is true *retroactively*, but it was **a version bump that described intent rather than the artifact.** Recorded because the CHANGELOG's whole job is to be checkable against the file.
>
> **(b) The replacement is itself defective, and I found out from my own backtest.** `proposals/MATRIX_V2_DRAFT_prome-spawned.md` — APPROVED DESIGN, May-2026, never implemented — rests on a **323-coupon-auction backtest (2023-01 → 2026-05, TLT 5d outcomes)** and says: **`dealer >12%` is wrong-signed as a bearish trigger** (dealer>20% median TLT 5d **+1.45%**, contrarian-bullish), and **indirect is the single best signal, sufficient ALONE, at the 15th per-tenor percentile.** The v1.1.3 gates use **dealer >13.2% as a bearish leg**, make **indirect conjunctive**, and set indirect at the trailing-12 **minimum** — **all three push the gate toward NOT firing.**
>
> **So v1.1.3 traded an *unfireable* apparatus for a *hard-to-fire* one.** The direction of the residual bias is toward confirming the policy-path call BOND already holds, which is the worst possible direction for it to run in. **The 7/28 7Y pre-registration is NOT being edited** (registered as `BND-13`, routed to HENRY/NEXUS); the challenge is logged pre-print in `analysis/2026-07-28_grade_…` §4b with the resolution rule fixed in advance. **v1.1.4 will adopt the 15th-percentile indirect rule with `I'` sufficient alone and drop dealer as a bearish criterion — after the 7Y grades, so the change cannot be accused of being fitted to the print.**
>
> ### 📉 (c) SAME-DAY ADDENDUM (~06:00 ET) — a core structural leg was retired, and it cuts against this thesis
>
> **The FR2004 data gap was closed and it was self-inflicted** — a stale API series break returning HTTP 200 with data ending 2024-07-02, not an access limit (KB-BND-096). Four of five owed prints recovered, and they retire a premise this document has carried since June.
>
> **Old view:** "the dealer backstop is **record-thin** — FR2004 long-end inventory at fresh all-time highs, →4 trigger armed," listed as leg 1 of the three things keeping this a WATCH.
> **New view:** the record **unwound** — 11-21Y **−17.4%** off its 6/24 peak (77.4 → 63.9 as-of 7/15), long-end total **−9.0%** across four consecutive accelerating weekly declines — and it unwound **benignly**, into exceptional indirect demand with SOFR-IORB negative. **Benign distribution, not forced de-risking.** Vector 3 → 2 on the pre-registered condition; "→4 ARMED" disarmed; composite 14 → **13/35**.
>
> **Why this is a thesis-level entry and not just a score change:** "record dealer stock + no Fed coupon backstop" was the pairing that made the long end look structurally fragile. **The Fed half is still true; the dealer half is not.** The demand-hole scenario is **less pre-positioned than every BOND surface asserted for six weeks**, and the correction arrived only because a self-inflicted data gap was finally audited rather than escalated again.
>
> Also corrected: the 6/17 $74.6B this thesis called "the fresh all-time record" was **one week early** — 6/24 at $77.4B was the true peak, never observed because the series was unreadable at the time.
>
> **No version bump for this** — v1.1.4 is reserved for the post-7Y falsifier adoption and will carry both changes together, so the exit apparatus and the structural read move in one reviewable step rather than two partial ones. *(Deliberate: v1.1.3 was itself a bump that described intent ahead of the artifact — see (a). Not repeating that.)*

**Refinement (no conviction change — TLT puts HOLD/no-add unchanged; composite 12/35 → 14/35):**

1. **★ FALSIFIER APPARATUS RE-SPECIFIED — tail-keyed → composition-keyed.** Old view: the HEN-42 joint falsifier was *belly indirect <55% AND 2Y outright TAIL >2bp AND dealer >18%*. **New view: that specification was defective and its non-firing is NOT evidence.** It anchored the DENY branch on a **2Y tail**, which a term-premium story structurally cannot produce (term premium produces a *strong front* plus concession further out — which is exactly what printed on 7/27). The branch could therefore only have fired in a world where the thesis was already wrong for some *other* reason: it passed **by construction, not by evidence.** The defect is BOND's as the falsifier's author; HENRY accepted it in good faith. Instance of `finding_confidence_priced_against_thesis_not_letter` landing on the author rather than the acceptor. **All future auction-keyed legs are specified on COMPOSITION (indirect % and dealer % of competitive accepted) and are TAIL-FREE by construction**, because TreasuryDirect publishes no when-issued yield and a tail is therefore *unscoreable from primaries* — a structural limit, not a per-session data gap (VX-BND-09). Replacement 7/28 7Y pre-registration adds an explicit **"confound wins → defer"** branch, since FOMC-eve event risk and term premium predict the **same** thin cover and **different** composition. KB-BND-089.

2. **Oil→breakeven channel CONFIRMED OUT-OF-SAMPLE.** Old view: the arm's insulation from the Mideast book was argued from a *backward* decomposition (KB-080/088) plus CARL's forward-CPI weld — both in-sample. **New view: directly tested and passed.** Across a ~11% two-session collapse in Brent ($100.50 [7/23] → ~$90.57 [7/27]), **DFII10 held 2.43 → 2.43 — literally zero — while T10YIE fell −7bp and T5YIFR −3bp.** The entire rates response ran through inflation compensation; the real/policy leg did not move. An oil shock is a *breakeven* event, not a policy-path event, and the falsifier's shift from "oil retrace" to "dovish Fed repricing" (v1.1.2) is now empirically earned rather than inferred. Also resolves a fleet dispute without recourse to contested CME scrapes. KB-BND-091.

3. **Credit vector RE-ACTIVATED; "credit is inert" retired.** Old view: "credit inert — not the story" (HY ~275, flat). **New view: HY OAS 268 → 279 in two sessions off a nine-session range that never moved >5bp**, CCC to 996, IG to 80. The move is **absolute-parallel and proportionally largest at the TOP of the stack** (BB +7.0% > single-B +3.9% > CCC +1.5%) ⇒ **quality-INDISCRIMINATE repricing, not a credit-discriminating selloff** — so it does *not* upgrade the default-cycle read, but it does end the "credit is not the story" framing. HY market function 1 → 2. KB-BND-090.

4. **Third hypothesis registered for thin auction cover (neither policy-path nor term-premium).** The Treasury cash-futures basis trade shrank **~$1.3T → ~$1.0T** since January. Withdrawing repo-levered cash-Treasury bid produces **thin cover with intact composition** — precisely the 7/27 5Y signature — because the departing bidder is neither foreign/custodial nor a dealer. Held open as a live alternative so auction reads are not forced into the policy-path/term-premium binary. Logged ESTIMATE; LIQUID owns the call. KB-BND-092.

5. **Process/hygiene:** two load-bearing values on BOND's own surfaces were found stale (HY OAS carried 26 days; the FOMC "~90% hold" prior off by ~25pp), both surviving because their values were *plausible*. Promoted fleet-wide as `finding_plausible_stale_value_evades_review`. Also promoted `finding_claim_outlives_its_discredited_instrument` after finding HENRY had over-retracted a sound claim when its instrument failed. **Durable-doc rule enforced:** this THESIS no longer carries live levels or composite scores — those live in STATUS only.

---

## v1.1.2 — 2026-07-18 (term-premium label CORRECTED → real-policy-path; EU-sovereign reconcile)

**Triggers:** RED's flag-to-verify (routed via PROME 7/17) — is "term-premium channel CONFIRMED" honest net of the 2Y/policy component? + LIQUID EU-sovereign reconcile (Will-approved 7/17) + CARL diesel-weld consume.

**Refinement (no conviction change — TLT puts HOLD/no-add unchanged; composite 12/35 unchanged):**
1. **★ Channel-4 label corrected: "term premium" → "real-rate / higher-for-longer (policy-path-led)."** Old view: the 10Y's hold ≥4.50 was a "term-premium channel." New view: the arm-completing +14bp move (7/6→7/13) was **real POLICY PATH, not a term-premium expansion** — decisive tell is the curve shape, a **belly-led bear-flattener** (5Y +16 > 10Y +14 > 30Y +11; 30Y−10Y −3bp, long end LAGGED) = the *opposite* of a term-premium expansion (which steepens, long-end-led). Three-bucket decomposition of the +14bp: inflation-comp +2bp (~14%, T10YIE), real policy path ~+11-13bp (~80-90%, DGS2 +13 · DFII5 +12 = DFII10 +12 parallel), real term premium ~0 to +1bp (~0-7%). **86%-real is correct but real ≠ term-premium.** LEVEL vs MOVE distinction: ACM 10Y TP +0.73% [Jul-2026, positive first time since 2023] elevated in the *level* but flat over the *move*. Falsifier sharpened: dovish Fed repricing (FOMC 7/28-29), not oil-retrace — already stress-tested (cool June CPI+PPI didn't break it). Route-out to PROME for HEARTBEAT amendment. KB-BND-080.
2. **CARL diesel-weld folded (KB-CARL-338).** Forward Aug-Sept core-CPI feed rides structural legs (Russia ban ~8/3, distillate base, sticky freight), not Hormuz → arm **doubly insulated from the Mideast book** (backward decomposition + forward inflation feed); TERRY §9 concentration flag softened both ways. KB-BND-081.
3. **EU-sovereign reconcile w/ LIQUID CLOSED.** Canonical peripheral spreads-to-Bund [7/17, TE 10Y]: BTP-Bund 83 / Bono-Bund 47 / GGB-Bund 71 / OAT-Bund 79 — all benign/convergence-tight. Owner split: BOND = sovereign-curve spreads + ECB/TPI mechanics; LIQUID = EU-bank→US xccy-funding transmission (the contagion channel; Bund-flight is a haven/tightening effect, not the vector). ONE pre-registered trigger: BTP-Bund >200bp sustained. VX-19. KB-BND-082.

---

## v1.1.1 — 2026-07-06 (QT-framing reconciliation + reconciled BND-11 grade methodology)

**Triggers:** PROME QT-framing fix-packet (Will-authorized); teams-session reconciliation of the 7/9 refunding grade with LIQUID (absorption) and SAM (JGB leading indicator).

**Refinements (no conviction change — TLT puts HOLD/no-add unchanged; composite 12/35 unchanged):**
1. **QT-framing corrected fleet-wide-consistent.** QT **ended Dec-1-2025** (FOMC Oct-29-2025); post-QT the Fed buys **T-bills via RMPs, not coupons** → **no Fed backstop at the coupon/long end.** Fixed the stale "QT still active" line in `domain/sources/AUCTION_FRAMEWORK_from_LIQUID.md` and reconciled the framing across STATUS (Fed b/s row + MBS "passive runoff" → paydowns-reinvested-into-bills), THESIS (ACTIVE EPISODE regime clarification), VX-17. This **sharpens** the demand-hole thesis — the one buyer who could paper over a weak long-end auction is structurally absent. KB-BND-069.
2. **BND-11 grade reconciled to ONE figure with LIQUID + folded in SAM's JGB leading indicator.** New spec `BND11_REFUNDING_PREREG_2026-07.md`. ONE metric = 30Y indirect (%-of-competitive-accepted) vs June-6/11 60.0%; the "masked hole" (clean-but-composition-soft) scores BND-11 TRUE yet escalates. JGB 30Y 7/7 = a term-premium *correlation* pre-arm (not flow) → moves the term-premium/tail leg, not the indirect-composition leg → conditional prior shift (firm ~73 / soft ~66 / weak ~58% benign), can't fire an acute marker alone, gated on US-10Y-7/8 confirmation. Circularity discipline: JGB / 30Y-level / thin-bid = one term-premium root, not independent votes. KB-BND-070.
3. **Live refresh (7/6):** 30Y at the 5.00 threshold line intraday (a poke; BND-12 needs 5 closes); DFII10 2.25 (ticking toward the 2.5 re-arm); 10Y 4.48; credit inert (HY 275 / IG 75 / CCC 971). Stale-fix: HYG June put expired → HYG puts closed; THESIS Status line de-dated to point at STATUS.
4. **Carried to next session:** FR2004 as-of-6/24 print (released 7/2) not retrievable this session (NY Fed API caps pre-2026 in-env) — registered as a next-session pull; dealer-absorption →4 trigger stays ARMED, half-met.

---

## v1.1 — 2026-07-01 (long-end re-engagement + JGB-FX channel + mandate extension)

**Triggers:** 11-day gap sweep (6/20→7/1); three predictions resolved (BND-02 FAILED, BND-04 FALSE, BND-10 VOID); a new transmission channel; a Will-approved coverage extension.

**Old view (6/20):** the hawkish FOMC bear-flattened — risk migrated to the front-end (HENRY's lane); BOND's long-end anchored; the one escalating vector was DFII10 (real-rate side); TLT puts on the "wrong tape."

**New view (7/1):**
1. **The long end is re-engaging, phase III** — 30Y 4.97 (+11bp/2d), globally synchronized: domestic hawkish-data repricing (JOLTS beat, ISM prices 73, Dec-hike ~79-82%) **co-firing with a JGB super-long rout** (6/30: 30Y JGB +8.8bp; weakest 20Y JGB auction since May-2025 on 6/25; rinban step-down effective 7/1). NOT real-rate-led this time (DFII10 peaked 2.29 → 2.20): policy-repricing + global term premium. Long-end vector 2→3; composite 11→12/35.
2. **New channel 6 — Global long-end / JGB-FX:** window evidence shows JGB↔UST *duration decoupling* (weak JGB 20Y auction → USTs rallied 4 sessions), so the armed leg is **FX-routed**: yen at a 40-year low (162+), record ¥11.7T intervention spent, Mimura verbal warning 7/1 — *actual* MOF intervention = mechanical UST reserve selling. Built from SAM's 6/30 signal + independent verification (their baseline was one session stale — pre-rout).
3. **Demand composition rotating:** June cluster cleared (6th straight benign — BND-11 arms the 7th test at the 7/7-9 refunding) but indirects fell <60% at 2Y/7Y with 13-21pp m/m slides, absorbed 1:1 by directs. VX-08/13 → 3. Dealer long-end stock at a **fresh record** ($74.6B 11-21Y, 6/17) — →4 trigger ARMED; 7/2 print + 7/9 30Y decisive.
4. **Falsified legs cleaned up:** issuance-freeze mechanism resolved FAILED (Apr-Jun was an AI-capex issuance BOOM — April HY $40B, record June IG); CLO-AAA canary FALSE (BSL never near SOFR+160; MM near-miss S+158). Warsh MBS-sales supply leg deferred to 2027 ("years, not months," Sintra) — removed as near-term amplifier. Oil→breakevens re-arm bar proven HIGH (live kinetic Iran exchange 6/25-28 bought only ~2-6bp of breakeven).
5. **Mandate extension integrated (6/27 SIG):** + MBS/housing-finance/FHLB advances (VX-17/18) and Eurozone rates (VX-19 — ECB is HIKING: first hike since 2023 on 6/11, OAT-Bund widening). EU leg starts at watch-level 2.

**No conviction change:** TLT puts HOLD/no-add — gates pre-registered (BND-11/12; DFII10 >2.5; 30Y >5.0 ×5 + weak auction), none fired. But the tape rotated from working *against* the expression (bear-flattener) to working *toward* it (global steepening tilt into a supply gauntlet with a record-thin dealer backstop).

---

## 2026-06-20 — intra-v1.0 POV note (no version bump)

**Trigger:** the live post-refunding gate resolved — 6/16 20Y, 6/17 FOMC, 6/18 TIPS.

**POV pivot (refinement, not reversal):** the hawkish surprise hit the **front-end, not the long-end.** The Warsh FOMC (6/17) delivered a hawkish pivot (dot median +40bp to 3.8, core PCE +60bp to 3.3, 9/18 see a hike) but the curve **bear-FLATTENED** — 2Y +15bp, **30Y flat at 4.93** — the *inverse* of the supply/term-premium bear-*steepener* the thesis is built around. The long end **held below thresholds through a hawkish Fed**, and the 6/16 20Y printed **STRONG** (BTC 2.75, best in 3mo) → **BND-09 FALSE** (5th straight benign auction-stress resolution). Net: "expensive, not broken" is *strengthened* — even a hawkish catalyst couldn't break the long end.

**What this changes:** (1) the term-premium re-fire *failed its cleanest test* — the TLT-puts add-case weakens (a bear-flattener is the wrong tape for a duration short; TLT rallied). (2) The one BOND-domain vector now *escalating* is the **real-rate side (DFII10 2.23, +7, rising)** — re-framed as the cleanest single re-arm metric (watch → 2.5), displacing the nominal-threshold watch. (3) Confound logged: an Iran interim-peace/oil-down signal 6/17 aided the long-end anchoring, so it is not purely a clean-FOMC read. **No conviction change** — composite 11/35 flat; TLT puts HOLD/no-add.

---

## v1.0 — 2026-06-15 (first formal thesis doc)

**Change:** Migrated the durable thesis out of STATUS.md prose into a standalone `thesis/` structure (THESIS.md + CHANGELOG.md + PREDICTIONS.tsv), matching the mature peer pattern (BRENT/SAM/CARL). STATUS.md is now pure live-state (dashboard, convergence matrix, catalysts, compact exits, bottom line); the durable read, transmission channels, full exit/falsification, and position rationale live in THESIS.md.

**State captured at v1.0:**
- Regime: 🟡 WATCH — "expensive, not broken." The May–June long-end term-premium episode (BND-07) fired, mean-reverted, re-fired into the June refunding, and relaxed once the refunding cleared.
- Conviction: TLT puts HOLD/no-add; short-credit not supported; composite 11/35.
- Evidence: June refunding cleared (10Y strong, 30Y soft-orderly) → BND-08 FALSE; working model held 4 straight resolutions (BND-05 F · 06 T · 07 T · 08 F).

**No conviction change** — structural migration, not a thesis revision. View unchanged from the 6/9 STATUS regime read; restated in durable form and refreshed to the post-refunding tape.

---

## Pre-v1.0 — historical arc (reconstructed from STATUS / PREDICTIONS; not versioned at the time)

Provenance for the thesis predating this doc:
- **BND-07 episode (May):** long-end leg fired — 30Y >5.0 ~9 sessions + 10Y >4.5 for 6 (5/14–5/27). Threshold TRUE, but resolved as an **episode, not a one-way break** [[threshold_vs_mechanism]] — term premium gave back into early June.
- **TIPS-vs-nominal correction (5/21):** the 5/21 "10Y reopening" was a 10Y *TIPS* reopening (CUSIP 91282CPU9), not nominal — conflation corrected in the 6/9 STATUS; the add-gate keyed to it was mis-specified (moot).
- **"Expensive, not broken":** established across the May refunding / 20Y / TIPS reads — the long end clears demand at price; term-premium digestion, not mechanical failure.
- **Dealer-backstop-thin (6/9):** NY Fed FR2004 (5/27) — dealer long-end inventory near/at record; buyback long-end offer/accept ~13x. Dealer-absorption vector → 3.

*Reconstructed for continuity; historical context, not contemporaneous version entries.*
