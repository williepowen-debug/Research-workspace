# TRADE IDEA — CRWV Feb-19-2027 40/30 put spread — AI-infrastructure financing stress, entered on a relief rally
**Date:** 2026-11-24 (written 23:4x EST from `date`)
**Setup ID:** `IDEA-CRWV-AIFIN-NOV24`
**Thesis owner:** LIQUID (AI-infrastructure financing is the credit channel that is actually working: `PROME/inbox/processed/2026-11-24_from-LIQUID_D-L1252-issuance-freeze-read.md`; packet `inbox/processed/2026-11-24_from-LIQUID_D-L1252-issuance-read-for-reread.md`). VULCAN owns CoreWeave and AI capex. HENRY: two clocks (`AGENTS/HENRY/research/2026-11-24_credit-equity-read/READ.md`). TERRY owns only the construction.
**Terry verdict:** CONDITIONAL — **APPROVED FIRED 2026-12-01 close** (leg (b) PROVISIONAL; order session Wed 12/02 only; not entered; §8g) (WQ-745 RULED A, Will 2026-11-25 13:15 ET, verbatim *"745 A, 746 yes launch CREED"*; X1 passed for this card only by Will). No order, no fill: the order is Will's hand at an eligible entry (root rule #5). Encoded §8d. Exit added §8e (WQ-782 A, completed by WQ-784 A); loan clauses narrowed §8f (WQ-786 A, Will 2026-11-30 22:03 ET). (Was: NOT-FIRED, NOT approved; proposed via PROME under D:L1252.)
**Confidence in trade structure:** Medium-Low.
**Data freshness:** ⚠️ All figures are after the 11/24 close. Spot is the 11/24 regular close (vendor, `fetch.py`, read 23:3x EST). The chain is the vendor screen (`chain_fetch.py`, fetched about 23:40 EST; last option trades 15:19–15:59 ET): **screening marks, not fill prices** (durable finding 5b). **Re-price on the broker chain in the session before any order** (root rule #4). Position truth: FORGE mirror 11/18 shows no CRWV line; later changes `[POSITION_STATE_UNKNOWN]`.

## 0. Hard caveats
- [x] Live price checked: CRWV $42.60 −11.85% [11/24 close]
- [x] Option chain checked, screening only (after hours)
- [x] Position truth: `[POSITION_STATE_UNKNOWN]` after the 11/18 capture
- [ ] **Catalyst dates:** CoreWeave's next earnings date is **NOT VERIFIED**. The vendor shows only the past report (11/10). It must be read from CoreWeave IR or an 8-K before any entry (RISK_RULES § Option-Specific). If it falls before 2/19, either exit by the time stop or write the print-hold on the card in those words (construction rule #18 (c)). Nvidia's 10-Q is due about 12/04 (12/09 with a 12b-25; VULCAN's arithmetic, not an IR date).
- [x] Thesis owner current: LIQUID 11/24 23:22 ET
- **$500 default:** inside, $326.30 at the limit. **X1 sizing gate CLOSED (DON'T-SIZE, `PROME/STATUS.md` § Restrictions): X1 passed for this card only by Will** (WQ-745 A, 2026-11-25 13:15 ET), ×1 at ≤ $3.25 and nothing larger. The gate stays CLOSED for every other card. Nothing else is pre-approved.
- **Book overlap:** with the approved `IDEA-HYG-FOLLOW-NOV05` (fill UNKNOWN), the two together risk up to **$632.80**, 1.27× the default if they are counted as one idea (§6a). That is Will's choice.
- ⛔ `IDEA-NVDA-CEOGAP-NOV12` stays DEAD. This card does not revive it: different name, different direction.

## 1. One-line setup
Own a capped bet that the financing squeeze on AI-infrastructure borrowers gets worse at its epicentre. Enter only on a green-day relief rally while CoreWeave's credit still prices distress. Never chase the selloff.

## 2. Preconditions
- **Thesis precondition:** LIQUID's read stands: refusals are concentrated in AI-infrastructure and the weakest credits (UST Global pulled 11/16; ING's data-centre loan auction short of bids 11/20; an Oracle data-centre loan piece sold mid-80s; Nebius swapped a HY bond for a one-year loan). GATE-LIQ-069 has 3 legs fired (L4 on 11/20). CoreWeave 5Y CDS is about **1,314 bp [11/24, DTCC via LIQUID's converter]**, up from 1,078 [11/18], its highest in LIQUID's record. LIQUID's odds (unscored): about 45% that a neocloud or data-centre borrower restructures or misses a financing deadline within 1 to 3 months.
- **Tape precondition (trigger T1, both legs):** (a) CRWV completes a regular-session close **≥ $48.00** on a **green** session (a relief rally; 11/23 closed at $48.33); AND (b) LIQUID's latest CoreWeave 5Y CDS read, dated no more than 2 sessions before the entry, is **≥ 1,200 bp**.
- **Catalyst precondition:** CoreWeave's earnings date has been read from IR (see §0).
- **Do NOT trade if:** CoreWeave's roughly $4B IG loan prices **at or inside its launch terms: a spread of SOFR+325 or tighter AND an issue price of 98.50 or higher** (the financing door reopens at the epicentre; WQ-786 A, §8f); LIQUID's CDS read is under 1,000 bp; or the broker debit is above $3.25. (A loan pricing wider than launch terms on either leg, by any amount, does not cancel.)

## 3. Chart / tape read (vendor closes, 11/24)
| Item | Read |
|---|---|
| Current price | CRWV **$42.60** (−11.85%), 61.2M sh. Last 5 closes 47.83 · 44.91 · 39.51 · 48.33 · 42.60 |
| Trend | Down hard: $91.72 [10/6] → $42.60, −53.6%. 60-bar high $99.83, low $39.51 [11/20] (60 of 60 bars) |
| Peers, 10/6 → 11/24 | NBIS 249.87 → 87.31 (−65%) · IREN 41.28 → 12.95 (−69%) · APLD 25.34 → 12.22 (−52%) · ORCL 144.24 → 109.50 (−24%) · SMH −32.5% since its peak (HENRY) |
| Breadth (HENRY) | RSP $213.96 +0.54%, flat since 9/21 while HY is +97 bp. KRE +0.32%, IWM +0.53%. The fall is the chip and AI complex, not the market |
| Vol | Realised (60 bars, vendor closes): 10-day 197%, 20-day 160%, 60-day 115%. Implied (screen): Feb-19 40P 109%, 30P 119%; Jan-15 115–127%. **Implied sits below 10- and 20-day realised** and near 60-day |
| Liquidity | Feb-19 40P 7.35/7.50, OI 10,185 · 30P 3.35/3.45, OI 5,776 (vendor). Jan-15 30P OI 106,840. Penny-wide to 15-cent markets at the close |

## 4. Entry
- **Trigger:** T1 (a) and (b) above, any session through **Fri 2026-12-11** (covers LIQUID's freeze-test week 11/30–12/4, Nvidia's 10-Q around 12/04, and the FOMC on 12/9).
- **Order:** one complex order, never legged, limit **≤ $3.25** net debit (32.5% of width). Today the screen mid is $4.03, so the cap blocks entry now. That is deliberate: no chase.
- **Do not chase:** above $3.25, or on a red CRWV session.
- **If missed:** the card lapses at the 12/11 close. A later entry is a new card.
- ⚠️ **Construction rule #15:** leg (a) opens on a rally, which means the market has priced LESS of this thesis that day. The gate firing is **not** evidence the thesis is working. Leg (b), CDS still ≥ 1,200 bp, is the only thesis-information leg.

## 5. Structure
| Item | Figure |
|---|---|
| Legs | CRWV **Feb-19-2027 40P / 30P**, ×1 |
| Screen 11/24 (spot $42.60) | 40P 7.35/7.50 · 30P 3.35/3.45 ⇒ mid $4.03, outer $4.15 |
| Model at the trigger (Black-Scholes, IV 109/119% from the screen, 4% rate; not a broker Greek) | spot $48 → about $3.02–3.12; spot $46 → about $3.31–3.40 |
| **Max loss** | **$326.30** at the $3.25 limit ($325 + $1.30 fees at $0.65 per contract per side) |
| Max gain | about $672.40 at CRWV ≤ $30 on 2/19 ($675 less exit fees) |
| Breakeven | **$36.75** at the limit: −23.4% from a $48 entry, −13.7% from today's $42.60 |
| DTE | 87 at 11/24 |

**Alternatives considered:**
- **Jan-15 40/30:** mid $3.58 today, model about $2.49 at $48. Cheaper, but 52 days is shorter than LIQUID's 1-to-3-month horizon (construction rule #16).
- **Outright 40P:** about $7.43; pays the full 109% vol with no wing sold.
- **NBIS, IREN, APLD:** smaller names, wider markets, already down 52–69%.
- **ORCL:** the October put-spread card lapsed unfired on 11/20. Oracle is a tenant and a lender at once, so it is a less pure expression.
- **A lender leg (OWL, $9.12 +0.55%):** no named loss and no BROCK or LIQUID direction. No card.
- **Short shares:** undefined loss on a name that rallied +22% in one session (11/23).

**Why this expression:** it sits at the epicentre of the working channel. It has the deepest options book among the neoclouds. The spread sells the richer 30P wing. Feb-19 covers the 1-to-3-month horizon.

## 6. Risk / scoring
### 6a. EFFECTIVE-N
| Field | Entry |
|---|---|
| N_claimed | 3: CoreWeave CDS, the AI-infrastructure deal refusals, GATE-LIQ-069 equity legs |
| Shared antecedent | AI-infrastructure financing appetite. One event, CoreWeave's $4B loan clearing (or a clean Nvidia 10-Q with an AI rally), would hit all three |
| **N_eff** | **1, sized as one view, ×1** |
| Book overlap | Approved HYG ×5 (fill UNKNOWN). The shared antecedent is the AI-led credit move, but **the falsifiers differ**. The HYG card dies on broad HY at or under 330 for 5 closes (LIQUID: about 30% by 12/11), and this card can still pay in that case if the squeeze stays at the epicentre. This card dies on the epicentre's financing reopening, while HYG can still pay on a non-AI broad freeze (LIQUID about 20%). Correlated, not identical: **count them as about 1.5 views, and as one view against the $500 default if Will prefers**: $632.80 together |

- **Risk unit:** $326.30 max loss = 1.3R (1R ≡ $250, cap 2R = $500).
- **Edge:** no positive expectancy shown and no probability of profit stated. The one measured point in its favour: implied vol (109–119%) is below 10- and 20-day realised (197%, 160%), so on that measure the convexity is not overpriced. Against it: the equity has already fallen 54% and the CDS is already at its record.
- **Invalidation (after entry):** LIQUID's CoreWeave 5Y CDS under 1,000 bp; or CoreWeave's $4B loan prices **at or inside its launch terms (SOFR+325 or tighter AND issue price 98.50 or higher; WQ-786 A, §8f)**; or a CRWV close ≥ $60.00; or the cancelled-read exit (§8e, as completed by WQ-784 A). Sell at the bid.
- **Gap/event risk:** Nvidia 10-Q around 12/04 (clean ⇒ AI rally; NT 10-Q or Item 4.02 ⇒ gap down). FOMC 12/9 (HEN-63 hike 0.70). Optimum grace about 12/16 (not a CoreWeave event). CoreWeave earnings date UNVERIFIED. Single-name gaps run both ways at 160–200% realised vol.
- **Liquidity:** acceptable on the screen. Thanksgiving week is thin (11/26 closed, 11/27 short); prefer no entry on 11/27.
- **Execution block:** T1 both legs · CoreWeave IR date read · Will's approval AND his X1 choice on this card · broker debit ≤ $3.25 · green CRWV session.

## 7. Target / management (written before any fill)
- **Harvest (durable finding 9):** sell at a broker bid **≥ $6.00** (60% of width). That is +$272.40 net at a $3.25 entry with fees both ways.
- **Partial:** none; ×1.
- **Roll rule:** none pre-registered (Non-Negotiable #6).
- **Time stop:** sell by the close **Fri 2027-02-05**, or the session before CoreWeave's earnings if they fall earlier (once the date is IR-verified).
- **Review cadence:** at each LIQUID CDS read and at each CRWV green session while the card is unfilled. After a fill, at each LIQUID read.

## 8. Why not / counter-trade
- **The obvious trade is already done.** CRWV is −54% and the CDS is at its record. Buying protection after the crash pays for a move the market has already made. The rally-entry trigger is the only defence.
- **Short-covering rallies are violent:** +22.3% on 11/23. One clean Nvidia 10-Q or a CoreWeave financing headline could send it past the $60 kill.
- **HENRY's base case is range (about 50%).** In a range a debit spread bleeds.
- **LIQUID's 45% is for any neocloud or data-centre borrower, not CoreWeave itself.** CoreWeave's own odds are lower and unestimated.
- **Most of LIQUID's deal facts are relays.** Weekly HY volume is UNMEASURED.
- **TERRY's lean:** approve as NOT-FIRED, low conviction. It is the one expression that isolates the channel LIQUID measures as working rather than broad HY. It costs at most $326.30 and refuses to chase. If Will wants no AI-equity exposure beyond his HYG approval, declining is equally sound.

## 8b. Trigger forecast (WQ-493 A)
- **Trigger event:** CRWV completes a regular-session close ≥ $48.00 on a green session while LIQUID's latest CoreWeave 5Y CDS read (≤ 2 sessions old) is ≥ 1,200 bp.
- **Deadline:** Fri 2026-12-11, 16:00 ET close.
- **Resolution basis:** vendor daily bars re-pulled after 16:15 ET (`fetch.py`) for the close and colour; LIQUID's committed CDS read (DTCC via LIQUID's converter) for leg (b).
- **Probability:** **0.40, subjective (TERRY).** The price leg alone is likely at 160–200% realised vol (it closed at $48.33 on 11/23). The joint leg is harder, because a rally to $48 usually comes with tighter CDS. Grades the trigger only, not the trade. `CALIBRATION.tsv` CAL-0010.

## 8c. Re-read 2026-11-25 09:4x–09:5x EST (PROME morning wake; no term changed)
- **Every term above stands: no level, operator, instrument or consequence changed.** Still NOT-FIRED, NOT approved, X1 CLOSED.
- **Tape (vendor, intraday, red day):** CRWV **$37.75 −11.40%** (09:47); T1 (a) now needs **+27.2%** to a green $48.00 close. Leg (b): LIQUID's 1,314 bp [11/24] stands (WALTER SIG-W-20261125-013 relays the same figure as a record, secondary); it is too old for an entry after 11/26, so a later entry needs a fresh LIQUID read.
- **Screen:** 40P 9.35/9.40, 30P 4.50/4.70 ⇒ **mid $4.78, outer $4.90**; IV 111.7% / 123.1%. Model at those IVs: $3.25 near CRWV $46, $2.91–3.13 at $48 (70–86 DTE). The cap and the trigger still agree.
- **Earnings date:** still not verifiable (Q4 FY2026 date unannounced). Precedent: Q4 FY2025 reported 2026-02-26, announced 2026-02-05 (CoreWeave IR). If repeated, after the 2/19 expiry and the 2/05 time stop. Read from IR before any entry, as before.
- **Trigger odds:** registered CAL-0010 stays 0.40 (graded as registered). TERRY's current unscored view: **about 0.20**.
- **Evidence today:** no financing-specific evidence (VULCAN: valuation de-rating; SpaceX GPU lease notes priced upsized). Lean unchanged: A, low conviction; B equally sound. Note `research/2026-11-25_morning-tradeability/NOTE.md` §1.

## 8d. APPROVED NOT-FIRED — Will 2026-11-25 13:15 ET (encoded by TERRY 13:2x EST from `date`)
- **Ruling:** WQ-745 option A, Will in PROME's chat 2026-11-25 13:15 ET (prompt clock), verbatim *"745 A, 746 yes launch CREED"*. Option A as put to him: *"approve as a not-yet-triggered idea, including your choice to pass the closed sizing gate (X1) on this one card; TERRY re-prices on the live chain when it triggers and you place any order."* Record `PROME/proposals/2026-11-25_wq745-746-RULED.md`.
- **What is approved:** this card AS WRITTEN, NOT-FIRED. **X1 passed for this card only by Will.** Not an order, not a fill. Any change to a level, operator, instrument or consequence is a new ask to Will through PROME. Nobody executes but Will (root rule #5).
- **Terms, exactly as this card carries them (unchanged):** entry on T1 = (a) a regular-session CRWV close **≥ $48.00** on a **green** session AND (b) LIQUID's latest CoreWeave 5Y CDS read, dated no more than 2 sessions before the entry, **≥ 1,200 bp**; any session through **Fri 2026-12-11**; one complex order, **limit ≤ $3.25** net debit; ×1; max loss **$326.30**. Catalyst precondition: earnings date read from CoreWeave IR first. **Do NOT trade if** the roughly $4B IG loan launches and prices, LIQUID's CDS read is **under 1,000 bp**, or the broker debit is above $3.25. **Invalidation after entry:** CDS **under 1,000 bp**, the $4B loan prices, or a CRWV close **≥ $60.00**. Harvest bid ≥ $6.00; time stop close 2027-02-05 or the session before earnings if earlier.
- **Wording reconciliation (one level, two phrasings):** WQ-745's row says the card kills itself "if the debt-insurance cost falls under 10% a year". 10% a year = 1,000 bp per year: the same level as this card's "under 1,000 bp". **This card's bp wording governs**; the row's phrasing is its plain-language conversion and moves nothing.
- **CDS basis (LIQUID changed its headline column to dirty on 11/25; SIG-W-20261125-022):** every CDS figure this card was built on is LIQUID's **clean** column (1,314 [11/24], 1,078 [11/18]). The 1,200 and 1,000 lines were set against that column, so TERRY grades both lines on the **clean** figure and quotes the dirty beside it. At CoreWeave's level dirty runs about 45 bp over clean (1,359 vs 1,314 [11/24]); both bases sit far from both lines today, so **no state changes**. If a read ever straddles a line (clean under it, dirty over it), the clean figure decides: entry NOT met, or the kill fires, and TERRY names both figures to PROME. This names the basis the levels were written on; no level, operator, instrument or consequence moved (if PROME reads it otherwise, it goes to Will).
- **State at encoding (13:18 EST, vendor; screening marks, durable finding 5b):** CRWV **$40.96 −3.86%** (red day; T1 (a) needs **+17.2%** to a green $48.00 close; today cannot trigger). Feb-19 40P 8.60/8.75, 30P 4.25/4.40 ⇒ **mid $4.35, outer $4.50 vs the $3.25 cap** (IV 117.5% / 129.4%, up from 111.7% / 123.1% at 09:47). Model (Black-Scholes, today's IVs, 4% rate, not a broker Greek): **$3.23 at $48** (86 DTE), $3.08 if IV eases ten points; $3.49 at $46. The cap and the trigger still agree, with almost no margin at today's IVs. Leg (b): LIQUID's last valid 5Y read **1,314 clean / 1,359 dirty [11/24 close]**; the 11/25 pre-open 1,363 was CANCELLED by its reporter (not a reading). By count that read covers an entry on 11/25 or 11/27 (11/26 is closed); 11/27 is excluded below, so in practice **any entry from Mon 11/30 needs a fresh LIQUID read** (the 11/25 file is good through 11/30, a 11/27 file through 12/1).
- **Before any order (TERRY's checklist; PROME arranges the first two):** (1) a LIQUID CoreWeave 5Y read no more than 2 sessions old (the 11/25 full DTCC file posts about 20:15 ET 11/25); (2) the earnings date read at CoreWeave IR (unannounced at 09:4x 11/25; FY25 Q4 precedent: reported 2026-02-26, announced 2026-02-05); (3) the broker chain (not the vendor screen) shows ≤ $3.25 on a green ≥ $48.00 close; (4) no $4B loan pricing (from 2026-11-30 22:03 ET: no pricing at or inside launch terms, §8f). **No entry on the Fri 11/27 half-session** (thin holiday book; card §6 prefers none) — TERRY's construction call, a narrower entry than approved, never a wider one.
- **Book overlap stands:** with `IDEA-HYG-FOLLOW-NOV05` (fill UNKNOWN) the two risk up to **$632.80**, 1.27× the $500 default; Will heard this before ruling.
- GATES row wording sent to PROME (`PROME/inbox/2026-11-25_from-TERRY_wq745-approved-encoded.md` §2); PROME records it.
- **Review 2026-11-27 22:3x EST (LIQUID packet 20:35 ET; no term changed):** no CoreWeave CDS trade of any tenor on 11/26 or 11/27. Latest valid 5Y is **1,326 clean / 1,371 dirty, 11/24 16:07 ET ($2M)**; LIQUID withdrew the 11/24 figure this card was built on (its $3M prints were errored at DTCC) and revised it to this one. Leg (b): 1,326 ≥ 1,200 on level, but 11/24 is 3 sessions before 11/30, over the 2-session limit, so **no 11/30 entry unless a 5Y print dated 11/27 or later is in hand**. Leg (a): CRWV $44.15 [11/27 close, vendor], under $48.00. State: APPROVED NOT-FIRED.
- **Grade 2026-11-30 16:16 EST (close; vendor daily bar re-pulled after 16:15 ET per §8b; no term changed): NOT FIRED.** Leg (a) **NOT MET**: CRWV close **$47.96**, +8.63% vs $44.15 [11/27] (green), **$0.04 under $48.00** (high $48.97; `fetch.py` and the yfinance daily bar agree). Leg (b) **MET, PROVISIONAL**: LIQUID's latest 5Y **1,235 clean / 1,281 dirty, executed 09:59 ET 11/30** ($2M, unflagged; no cancel through the 15:31 ET slice; cancels can arrive up to three business days late). LIQUID's INFERRED afternoon 5Y of about 1,207 (from the 4Y at 1,197) is not a trade, so the letter's "read" is the executed 1,235. Void "launches **and** prices": **NOT MET**. The loan launched 11/30 (about $4.3B, SOFR+325, OID 98.50–99.00, commitments Thu 12/3 5 pm) and has not priced. **Readings recorded today, no term moved:** (1) the letter's freshness rule ("no more than 2 sessions before the entry") governs; TERRY's paraphrase "dated 11/27 or later" is withdrawn. (2) A provisional print counts as "LIQUID's latest read". The letter does not decide an entry made on a print later cancelled, and that goes to Will. (3) The borrower is an SPV, CoreWeave Financing DDTL IV-V (secondary, per LIQUID). It is still the loan the void names: an "IG loan" for a junk-rated parent can only be this kind of secured vehicle. (4) "Entry on that session" (GATES) is read as the order session; the first eligible order after a close trigger is the next session. **TERRY's lean (moves no term):** no order while the loan is in syndication; its pricing voids or kills the card by the letter. Interim packet `PROME/inbox/2026-11-30_from-TERRY_crwv-card-status-intraday.md`; close memo `PROME/inbox/2026-11-30_from-TERRY_monday-vix-leg-crwv-inbox.md`. State: APPROVED NOT-FIRED, window to the 12/11 close.

## 8e. EXIT ADDED — WQ-782 A, Will 2026-11-30 17:16 ET (encoded by TERRY 17:2x EST from `date`)
- **Ruling:** Will in PROME's chat, 2026-11-30 17:16 ET, verbatim *"782 - A, 779 - A, 781 - A.  Then work on what is still open/owed"*. Record `PROME/proposals/2026-11-30_wq779-781-782-RULED.md`; packet `inbox/processed/2026-11-30_from-PROME_WILL-RULING-wq782-cancelled-read-exit.md`. It answers TERRY's close memo §2 item 2.
- **The exit, as written:** **If, after a fill, the LIQUID CoreWeave 5Y CDS read the card was entered on is cancelled, and no other valid LIQUID 5Y read at or above 1,200 bp on the clean basis exists dated within two sessions of the entry, the card exits at the next session: Will sells the spread at the bid (one complex order, his hand, root rule #5).**
- **How "cancelled" is established:** LIQUID reports, from its read of the DTCC public dissemination files, a cancel record naming the trade id of the entry read. It names the file and slice where the cancel appeared. LIQUID's reads are provisional by construction (its tool labels nothing final), so the watch runs for as long as the spread is held. No clock ends it.
- **"The next session":** the first regular NYSE session (09:30–16:00 ET) that opens after LIQUID's cancel report is committed. A report committed during a session points to the following day's session, not the rest of that one.
- **The two open points, settled by WQ-784 A (Will 2026-11-30 22:03 ET, verbatim *"786 A, 785 A, 784 A."*; record `PROME/proposals/2026-11-30_wq784-785-786-RULED.md`; encoded by TERRY 2026-12-01 09:3x EST from `date`):**
  1. **The substitute read that saves the position may sit on either side of the entry.** A valid LIQUID CoreWeave 5Y read at or above 1,200 bp on the clean basis, dated up to two sessions before the entry session OR up to two sessions after it, saves the position. The ENTRY rule is unchanged: the read the order is placed on must still be dated no more than 2 sessions before the entry.
  2. **A correction counts as a cancel.** If DTCC corrects the entry read's terms and the corrected figure, on the clean basis, is under 1,200 bp, that is treated exactly as a cancel under the exit above (same substitute test, same "next session", same watch with no end clock). A correction that leaves the entry read at or above 1,200 clean changes nothing.
- **Nothing else moves:** ×1, debit cap $3.25, the 1,200 entry line, the kills (CDS under 1,000 clean, the loan pricing at or inside launch terms per §8f, a close at or above $60.00), the harvest bid of $6.00 or more, the time stop and the 12/11 window are all unchanged. No order: the card did not fire on 11/30.

## 8f. LOAN CLAUSES NARROWED — WQ-786 A, Will 2026-11-30 22:03 ET (encoded by TERRY 2026-12-01 09:3x EST from `date`)
- **Ruling:** Will in PROME's chat, 2026-11-30 22:03 ET (prompt clock), verbatim *"786 A, 785 A, 784 A."* Record `PROME/proposals/2026-11-30_wq784-785-786-RULED.md`; packet `inbox/processed/2026-11-30_from-PROME_WILL-RULING-wq786-wq784-crwv-card.md`. It answers TERRY's correction memo of 19:04 ET 11/30 (c66128ea79), which conceded RED's CHG-RED-058: as first written, any pricing of the loan voided or killed the card.
- **The clause, as written (both places, §2 "Do NOT trade if" and §6 invalidation):** the card is cancelled before entry, and a held position is exited, **only if CoreWeave's roughly $4B loan prices at or inside its launch terms: a spread of SOFR+325 or tighter AND an issue price of 98.50 or higher.** A pricing wider than that on either leg, by any amount, leaves the card live. A pull or a postponement does not cancel either (it never did).
- **Same test on both clauses: CONFIRMED.** That is what TERRY's lean meant (correction memo: "a version that voids only on pricing at or inside talk"). A strained pricing is evidence FOR the thesis, before or after entry alike.
- **The measure the card grades, and a mixed result:** the card grades the **two legs separately, spread and issue price**, exactly as ruled. Both must be at or inside launch to cancel. **A mixed result (a tighter spread at a lower price, or a wider spread at a higher price) leaves the card LIVE.** The card does NOT grade VULCAN's all-in yield (7.619% baseline, WQ-778 A). Consequence Will was told before he ruled: on a mixed result the card can stay live while VULCAN reads the loan as no worse than launch. The letter decides this, so no new choice is made here; grading on the all-in yield instead would be a change of the card's terms and a new ask to Will.
- **Size does not matter:** a downsized loan that prices at or inside launch terms still cancels. An upsized one does too.
- **Whose reading of the final terms:** VULCAN's CATALYSTS row for this loan (`AGENTS/VULCAN/docket/CATALYSTS.tsv`, the 12/03 row) is the card's record of the final spread and issue price. The launch terms (about $4.3B, SOFR+325, issue price 98.50 to 99.00) trace to one Bloomberg story through secondaries; the final terms will likely also be reported, not filed, until a company release or 8-K. If reported final terms conflict and the readings fall on opposite sides of either leg's line, or the deal prices in a form the letter cannot read (a fixed coupon with no SOFR spread, or tranches on different terms), the letter does not decide. **Then:** no entry while it is unresolved (TERRY's construction call: a narrower entry than approved, never a wider one); if a position is held, the case goes to Will through PROME the same session; TERRY applies neither reading.
- **Nothing else moves:** ×1, debit cap $3.25, max loss $326.30, the $48.00 green-close and 1,200 bp entry legs with their 2-session freshness, the exits on under 1,000 bp clean and a close at or above $60.00, the WQ-782 A exit (§8e), the harvest bid, the time stop and the 12/11 window. No order; any order is Will's hand (root rule #5).
- **Superseded wording in dated records:** §8d's term list and §8d's 11/30 grade say "the $4B loan prices" with no qualifier. They record the terms as they stood on those dates. From 2026-11-30 22:03 ET the loan clauses read as in this section.

## 8g. GRADE 2026-12-01 16:16 EST (close; by hand, the 16:16 timer was stopped for low memory; vendor daily bar re-pulled after 16:15 ET per §8b; no term changed): T1 FIRED, leg (b) PROVISIONAL
- **Leg (a) MET:** CRWV close **$51.03, +6.40%** vs $47.96 [11/30] (green), $3.03 over $48.00 (open $48.34, high $52.59, low $47.95, volume 50.3M; `fetch.py` 16:16:22 EST and the yfinance daily bar agree).
- **Leg (b) MET, PROVISIONAL:** LIQUID's latest CoreWeave 5Y is still **1,235 clean / 1,281 dirty, executed 09:59 ET 11/30** (LIQUID STATUS 14:1x ET 12/01: the 11/30 full file read, the print stands; no 12/01 5Y reported). Dated 2 sessions before Wed 12/02, so it is valid for a **12/02 order only**. Not yet read: the **12/01 DTCC full file (about 20:15 ET tonight)**. If it shows a 12/01 5Y under 1,200 clean (the 12/01 4Y printed 1,153 clean at 08:28 ET), that becomes the latest read and leg (b) fails for 12/02; a late cancel of 1,235 does the same.
- **Loan clause (§8f): NOT MET.** Not priced; commitments Thu 12/03 17:00 ET. Reported over-subscribed, terms unchanged S+325 / 98.50–99.00 (CNBC 12/01 11:48 ET, one source; VULCAN packet 72b58f0fc9). VULCAN's unscored odds of pricing at or inside talk on its all-in measure: about 0.85 (was 0.65). On the card's two legs TERRY reads about the same (unscored).
- **Broker-side screen (vendor `chain_fetch.py --legs 40,30 --no-cache`, 16:16:47 EST; screening marks, finding 5b; leg gate passed):** Feb-19 40P 3.65/3.75 (IV 95.3%, OI 10,871), 30P 1.31/1.43 (IV 105.0%, OI 6,317) ⇒ **mid $2.33, outer $2.44 vs the $3.25 cap**. At the outer: max loss **$245.30** (×1, $244.00 + $1.30 fees, card basis), breakeven **$37.56**, max gain about **$754.70** at or below $30.00. Defaults: ×1 (X1 passed for this card only by Will) and max loss under the **$500 per card** default.
- **Order session: Wed 12/02 only** (reading (4) of 11/30). Execution block for that session: LIQUID's 12/01 full-file read (no 12/01 5Y under 1,200 clean, no cancel); a **green** CRWV session; the **broker** chain at or under $3.25; the CoreWeave IR date read (unannounced at the 12/01 EDGAR read); no pricing at or inside launch terms. An order later than 12/02 needs a new T1: another green close at or above $48.00 and a 5Y at or above 1,200 clean dated no more than 2 sessions before that entry, by 12/11.
- **TERRY's lean (moves no term; the order is Will's hand): WAIT. No order on 12/02; wait for the loan to price Thu 12/03 17:00 ET.** If it prices at or inside launch terms (about 0.85, VULCAN, unscored), the card is cancelled before entry and nothing is lost. Entering 12/02 means about that chance of the §8f exit: Will sells at the bid at the next session, most likely after a relief move up, a likely loss on the round trip. If it prices wider on either leg, the card stays live and an entry needs a fresh T1 by 12/11, made with the loan answer in hand. Against waiting: a wider pricing could gap CRWV down before a second green close at or above $48.00, and the trade is missed. The thesis leg is also weakening (4Y 1,153 on 12/01, −44 bp).

## 9. Decision
- [x] APPROVE NOT-FIRED: ×1, limit ≤ $3.25, max loss $326.30, on T1 and a green CRWV session by 12/11, **with Will's X1 choice on this card** — **Will 2026-11-25 13:15 ET, WQ-745 A; X1 passed for this card only by Will**
- [ ] REJECT
- [ ] REWORK with changes: [what]

**APPROVAL REQUIRED — Will must approve/reject before execution.**
