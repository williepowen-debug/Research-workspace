# READER B: gate basis audit and blind grade-read, 10 gates

**Reader:** independent read-only reviewer (Claude, Opus 5.5), 2026-12-01. **Input:** `AGENTS/DAEDALUS/runs/2026-12-01_GATE_BASIS_04/LETTERS_B.md` (extracted 2026-12-01 22:34 ET at HEAD 866bbb9e52). **Method:** the letter = the condition cell plus the text at the declared definition surface. I did not read the GATES.tsv row, owner STATUS files (except where a STATUS file IS the declared surface), earlier sweep runs or git history. Citations are `path:line`. "LB" = `AGENTS/DAEDALUS/runs/2026-12-01_GATE_BASIS_04/LETTERS_B.md`.

**Exposure disclosure.** Four declared surfaces are working documents that carry the owner's own grades next to the letter: CORAL `STATUS.md`, the BROCK register header, the TERRY refiner card and the TERRY VLO-share proposal. I read their grade text because the rules sent me to the whole file or header, but I did not use any owner grade to form a verdict. Where I used a number printed on a surface, it was only to build a boundary case, and I say so each time. Three surfaces say the gate is no longer live: ROLL70 "RETIRED by WQ-610 A" (`AGENTS/TERRY/setups/WAL_dec18-70P-duration-roll_2026-09-01.md:121`), SCALE "TERMINAL" (`AGENTS/TERRY/setups/BRENT_refiner-distillate-strong-leg_2026-08-27.md:7`) and HELD-01 "CLOSED — HELD-01 discharged" (`AGENTS/TERRY/setups/VLO-SHARE_management-proposal_2026-09-28.md:3`). I graded each letter as written anyway. The fact that three registered letters point at surfaces declaring them dead is itself a finding for the registrar.

## Summary

| Gate | In scope? | Verdict | Worst finding (one line) |
|---|---|---|---|
| GATE-FERT-G3 | MIXED: leg 2 (floor vs "prevailing intl FOB" price) in scope; leg 1 (quota revision) event | BASIS-UNNAMED (comparator series, assessor, origin and product grade; which floor tier; comparison date; tie; meaning of "reimposed") | The cell says "FULL LETTER → definition_surface", but the surface is a SUPERSEDED claim row with no gate text. "Prevailing intl FOB" is named nowhere. |
| GATE-CORAL-MSI-01 | YES (Parcl MSI, a published vendor index) | BASIS-UNNAMED (metro geography identifiers; which value governs when two builds carry one data date; what "current" build/series means) | The index revises, but under the ruled build regime the letter gives no value rule for two builds with the same data date. The only "first pull governs" rule sits in the retired page-stamp text. |
| GATE-TERRY-ROLL70-EXIT | YES (WAL exchange closes) | BASIS-UNNAMED (how an UNKNOWN session affects run completion; which two tools run the settled-bar test) | "The count does not advance" and "the run cannot complete through it" give two different grades on ≥, ≥, UNKNOWN, ≥. |
| GATE-BRK-R2 | YES (SEC tender filings) | BASIS-UNNAMED (issuer proration % vs Σaccepted÷Σsubmitted; shares vs dollars; rounding of a ratio derived from counts) | The letter admits two different quantities as "satisfaction". With odd-lot priority they straddle 25% on the same filing. |
| GATE-TERRY-VLO-SCALE | YES (VLO/USO closes, CME HO/CL settlements) | BASIS-UNNAMED (rounding of the 20-session average; average with a missing or UNKNOWN bar; when an equity close counts as "settled"; F1 basis after 2026-10-14; bar set and price type for the source-③ VWAP) | F1 is defined only "through 2026-10-14 (after that: WQ-252, Will's)". Under "AND NOT F1, UNKNOWN blocks a fire", the letter cannot fire on any session after 10/14. |
| GATE-NEXUS-T12S-DFII10 | YES (FRED DFII10) | **BASIS-NAMED** | Fully gradeable. Residual: a business-day "." cell is not assigned to either missing-data class. |
| GATE-TERRY-VLO-HELD-01 | MIXED: leg A (CME crack settlement) in scope; B1/B2 event; B3 context only | BASIS-UNNAMED (CME preliminary vs final settlement; whether a later-read source ① reverses an exit established on ② or ③; edge strictness of the ±$0.15 UNKNOWN band) | The letter does not say whether a CME settle read after an exit is accepted on ② can undo the exit. Separately, leg A "is SUSPENDED for new observations after 2026-11-19". |
| GATE-HOMER-THESIS-KILL | YES (ICE First Look, Trepp, Freddie, Fannie) | BASIS-UNNAMED (pairing of Freddie and Fannie months; "rests on a Fannie drop" undefined; which quarter's provision for a run that spans two quarters; rounding of a computed ICE YoY) | An undefined trigger term ("rests on a Fannie drop") controls a rule that can turn a GSE kill into HALF, and HALF does not count as killed. |
| GATE-BRK-OTIC | MIXED: Leg R and Leg S(ii) in scope; S(i) and S(iii) event | BASIS-UNNAMED (non-numeric or qualitative issuer wording at the 45.0% edge; S(ii) when the offer is stated only in dollars) | Wording such as "more than 45% of shares" or "nearly half" gets two grades: FIRED, or UNMEASURED. |
| GATE-NEXUS-WQ459-HY | YES (FRED BAMLH0A0HYM2, BAMLH0A3HYC) | **BASIS-NAMED** | Fully gradeable. Its own counterexample table settles the hard cases. Residual: a finer-precision value is "recorded for reconciliation" with no grading rule. |

No gate earned OPERATOR-MISMATCH. Every base rate shown in a letter either uses the graded operator (HY: "compares inclusive integer edges", `AGENTS/NEXUS/research/2026-10-19_WQ459_guarded_HY_letter.md:15`; HOMER A2: "≤ 6.50% in 39 of the 53 weeks", `AGENTS/HOMER/thesis/THESIS.md:62`) or shows no operator, so it cannot be tested (DFII10 base rate, LB:61).

---

## 1. GATE-FERT-G3

**Scope.** Mixed. Leg 1, "China 2026 urea export quota revised DOWN" (LB:11), is a policy event and is NOT GRADED: no published series. The letter itself says "No published national export ceiling was found. Leg 1 reads down-revisions from enterprise-round reporting" (LB:11). Leg 2, "a guidance floor reimposed ABOVE prevailing intl FOB" (LB:11), is a policy event compared against a price, so the price comparison is in scope.

**Definition surface.** `AGENTS/FERT/workbook/KB.tsv:10` (KB-FERT-006). It is a claim row with status `SUPERSEDED` (col 9). It records the floor ladder ("≥$660/mt FOB small granular and ≥$670/mt large granular (+$20/mt for India-destined). LIFTED early June 2026 … replaced days later by a new, LOWER guidance price whose level is not published") and the WQ-629 mirror of the cell text. **It contains no gate letter:** no comparator series, no operator, no timing. The cell's "FULL LETTER → definition_surface (registry letter archived 8/22)" (LB:11) points at a surface that does not hold the letter. I did not follow the supersession pointer to KB-FERT-036 (see "files I read" for incidental exposure).

**1. Observations and elements (leg 2).** Two observations: the reimposed floor level, and the "prevailing intl FOB" price on some date.

| Element | Floor level | Prevailing intl FOB |
|---|---|---|
| (a) series / source | UNNAMED. The surface lists three tiers (small granular, large granular, India +$20) and does not say which is compared. Sources in the cell are "MOFCOM/NDRC relay + CF commentary + Profercy" (LB:11), and none is named as resolving. | UNNAMED. No origin (Middle East, Egypt, Baltic, China), product (granular or prilled), assessor or series ID. |
| (b) unit / conversion | $/t FOB (surface). No India vs non-India or granular vs prilled conversion. | UNNAMED |
| (c) vintage | UNNAMED | UNNAMED (assessments are weekly or daily; which print?) |
| (d) operator / tie | "ABOVE". Strictness implied but unstated; tie unstated; precision unstated. | same |
| (e) timing | UNNAMED: price on the announcement date, the effective date, or a period average? | UNNAMED |
| (f) reset | UNNAMED: what counts as "reimposed" when the surface says the floor was "replaced days later by a new, LOWER guidance price", i.e. never abolished? | n/a |

**2. Blind grade (synthetic).**
- China raises its non-India guidance from $430 to $450/t FOB granular on day T. Middle East granular FOB that day is $445; Egypt granular FOB is $470.
  - Reader 1 (Middle East comparator, a raise counts as a reimposition): $450 > $445 ⇒ FIRED.
  - Reader 2 (Egypt comparator): $450 < $470 ⇒ NOT FIRED.
  - Reader 3 (floor never lifted, so a raise is not a "reimposition"): NOT FIRED whatever the price.
- On the boundary (floor $450, comparator $450): CANNOT GRADE, because the tie rule is unstated.
- Leg 1: the baseline for "revised DOWN" is undefined. The letter retracts the only number it had ("3.3 Mt was recorded as an export quota; MOFCOM Announcement 2025 No. 66 shows it is the 2026 urea import tariff-rate quota", LB:11). CANNOT GRADE as a series. It is an event leg in any case.

**3. Revisable series.** Not a statistical restatement case, but the comparator vintage is unnamed (see 1c).

**4. Actionable life.** Not computable. The letter gives no window, no publication lag and no run length. Leg 1 is keyed to a "2026" quota, so it ends at 2026-12-31 at the latest.

**5. Verdict.** BASIS-UNNAMED (comparator series, assessor, origin and product grade; which floor tier; comparison date; operator strictness and tie; definition of "reimposed"). Leg 1: NOT GRADED (policy event, and no baseline survives in the letter).

---

## 2. GATE-CORAL-MSI-01

**Scope.** In scope: the Parcl Labs Motivated Seller Index is a published vendor index.

**Definition surface.** `AGENTS/CORAL/STATUS.md`. The pointer names no section, so I read it whole. The letter text is OQ §A, the amended letter (lines 78–87), and §A2, the instrument basis (lines 91–95). The 8/23 letter (lines 68–77) is history by its own heading.

**1. Observations and elements.** A re-fire needs at least 10 observations: five metros on each of at least two readings. A stand-down needs at least 2: one metro on each of at least two readings. Intervening readings each add five more.

| Element | Status | Evidence |
|---|---|---|
| (a) series | Concept and vendor NAMED; geography IDs UNNAMED. "Parcl Labs Motivated Seller Index (0–10), five named FL metros: **Tampa · Punta Gorda · North Port · Cape Coral · Lakeland**" (STATUS.md:79). No Parcl market ID; "Tampa" could be the city page or the Tampa–St. Petersburg–Clearwater metro page. | STATUS.md:79; LB:21 |
| (b) unit | NAMED: index 0–10, no conversion | STATUS.md:79 |
| (c) vintage | PARTLY NAMED. Reading = "the **data date of one Parcl build carrying all five metros** … Two pulls of one build are one reading" (STATUS.md:92). Governing series = "the **CURRENT Parcl series**" (STATUS.md:93). "A later revision is a new fact, not a re-grade" applies only to the 9/13 stand-down (STATUS.md:94). The only rule for different values under one identity, "if values differ between two pulls with one stamp, the first pull governs" (STATUS.md:80), belongs to the page-stamp regime the cell calls "retired" (LB:21). **No rule for two builds carrying the same data date.** | as cited |
| (d) operator / precision / tie | NAMED. "'Above' strict > 6.00"; "< 5.90"; "Band 5.90–6.00 counts toward neither"; "to the hundredth" (LB:21; STATUS.md:81, 84–85) | as cited |
| (e) consecutiveness | NAMED. "an intervening qualifying reading preserves the FIRST qualifying reading's clock; confirmation = ≥10 days of observed persistence from that data date" (LB:21). "every reading in between also qualifying" (STATUS.md:82). Days are differences between data dates, so calendar days by construction. A skipped build is simply not a reading. | as cited |
| (f) reset | NAMED. "a FAILING reading resets to zero" (LB:21); "a reading on which that metro is ≥ 5.90 is a failing reading for its clock" (STATUS.md:84) | as cited |

**2. Blind grade (synthetic).**
- **On the boundary.** Reading 1 (data date D) has all five metros at 6.01. Reading 2 (D+10) has all five at 6.01, except Cape Coral at 6.00 ⇒ Reading 2 fails (6.00 is not above) ⇒ clock resets ⇒ NOT FIRED. Just over: Cape Coral 6.01 at D+10 ⇒ FIRED (≥10 days). Just under on time: the same values at D+9 ⇒ not yet confirmed.
- **Wording tension, resolved by the letter.** Readings at D, D+7 and D+14 all qualify. The cell's first sentence ("all five > 6.00 on two consecutive readings with data dates ≥10 days apart", LB:21) has no consecutive pair 10 or more days apart ⇒ NOT FIRED. The amendment's clock from the first qualifying reading gives D+14 − D = 14 ⇒ FIRED. The cell labels the amendment as governing ("CONSECUTIVENESS (Will's amendment)"), so a careful reader reaches FIRED, but the first sentence alone misleads.
- **Vintage case, CANNOT GRADE.** Build X (data date 11/24) shows Cape Coral 5.98. A later build Y also carries data date 11/24 and shows Cape Coral 6.02; the other four are above 6.00 in both. Under §A2(a) both builds are the same reading.
  - Reader 1 (carries the stamp-era rule "first pull governs"): 5.98 ⇒ failing reading.
  - Reader 2 ("CURRENT Parcl series"): 6.02 ⇒ qualifying reading.
  - These lead to different clocks.

**3. Revisable series.** Yes. The letter itself treats revision as a known event (STATUS.md:94). The threshold is a bare number on a restated index, and for prospective readings there is no ruled vintage once two builds share a data date. FINDING.

**4. Actionable life.** Not computable as a fraction: the gate has no nominal window (open-ended persistence). The minimum time to confirm is 10 calendar days between data dates, plus the build lag (unstated in the letter), plus one session.

**5. Verdict.** BASIS-UNNAMED (Parcl geography identifiers for the five metros; value rule for two builds sharing one data date; what "current" means if Parcl re-bases again).

---

## 3. GATE-TERRY-ROLL70-EXIT

**Scope.** In scope: WAL exchange closes.

**Definition surface.** `AGENTS/TERRY/setups/WAL_dec18-70P-duration-roll_2026-09-01.md`, guard section (lines 119–127). Line 121: "⛔ **GATE-TERRY-ROLL70-EXIT RETIRED by WQ-610 A (Will 2026-11-05 11:03 ET …)** The letter below is history, not a live rail." I graded the letter as written.

**1. Observations and elements.** Three closes, each tested against a fixed level. No prior-close reference is needed.

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED for the instrument: "WAL regular-session close, **UNADJUSTED, per share**". The two "different tools" for the settled-bar test are UNNAMED. | card:123 |
| (b) unit | NAMED: per share, unadjusted. No rule for a split. | card:123 |
| (c) vintage | NAMED: "a close counts only once its daily-bar **volume is unchanged across two pulls from two different tools**, after 16:00 ET" | card:123 |
| (d) operator / tie | NAMED: "≥ $81.90"; "a close of exactly **$81.90 QUALIFIES**" | LB:31; card:123 |
| (e) consecutiveness | NAMED for holidays: "A market holiday is skipped and does not break the run". For a missing bar: "graded on a labelled substitute … or holds it UNKNOWN. **An UNKNOWN cell … is not a qualifying close, the count does not advance, and the run cannot complete through it.**" Run completion around an UNKNOWN is AMBIGUOUS; see below. | card:123 |
| (f) reset | NAMED: "Any settled close below $81.90 resets the count to 0" | card:123; LB:31 |

**2. Blind grade (synthetic).**
- **On the boundary:** 81.90, 81.90, 81.90 ⇒ FIRED. Just under: 81.90, 81.90, 81.89 ⇒ reset ⇒ NOT FIRED. Just over: 81.91 ×3 ⇒ FIRED.
- **Two readings:** 82.00, 82.10, UNKNOWN, 82.20.
  - Reader 1: the UNKNOWN is not a below-$81.90 settled close, so no reset. The count holds at 2, and 82.20 makes 3 ⇒ FIRED on day 4.
  - Reader 2: "the run cannot complete through it" ⇒ a run containing the UNKNOWN can never complete ⇒ NOT FIRED; three fresh closes are needed.
  - The letter also does not say what happens if the missing bar later appears and settles at, say, 82.05.

**3. Revisable series.** Exchange closes are not restated. The settled-bar test covers vendor drift. No finding beyond the unnamed tools.

**4. Actionable life.** The letter has no window; the consequence cell gives "Time stop 2026-12-04" (LB:27). From registration 2026-09-03 to 2026-12-04 there are 65 sessions (my count, NYSE holidays 9/7 and 11/26). Publication lag 0 sessions (same evening after 16:00 ET); minimum run 3; plus 1 session: 65 − 0 − 3 − 1 = **61 sessions, 94%**. If cut at the surface's retirement date (2026-11-05): 45 − 0 − 3 − 1 = 41.

**5. Verdict.** BASIS-UNNAMED (how an UNKNOWN session affects run completion; the two vendor tools for the settled-bar test). Note: the surface declares the gate RETIRED.

---

## 4. GATE-BRK-R2

**Scope.** In scope: SEC tender-offer and periodic filings data.

**Definition surface.** `AGENTS/BROCK/workbook/PC_REDEMPTION_REGISTER.tsv`, header lines 1–35, plus the `gate_status` column (col 8) of rows 36–46.

**1. Observations and elements.** Leg (a): three quarterly satisfaction facts per vehicle. Leg (b): one quarterly rate, which is two summed quantities (accepted and submitted), possibly across monthly offers.

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED: six vehicles with CIKs (P1, register:19); North Haven graded registrant fixed (P2, :20) | register:19–20 |
| (b) unit / conversion | **AMBIGUOUS.** Cell: "Σaccepted÷Σsubmitted" (LB:41). Header: "SATISFACTION = accepted / validly submitted … **an ISSUER-STATED proration percentage qualifies**" (register:3). A proration factor is not the same quantity as total accepted ÷ total submitted when some tenders are accepted in full (odd-lot priority). Shares vs dollars across share classes: UNNAMED. | LB:41; register:3 |
| (c) vintage | NAMED, with measured basis. (b) "GRADES ON THE FINAL FILING ONLY"; (a) "GRADES ON THE FIRST ISSUER-STATED FIGURE, subject to the P7 buffer" (register:24). "a PRELIMINARY issuer-stated figure at or below 94.0% COUNTS for (a) immediately; … strictly above 94.0% WAITS FOR THE FINAL. Basis: max observed \|revision\| 2.0pp x a 3x safety factor" (register:25) | register:24–25 |
| (d) operator / tie / precision | NAMED for stated figures: "'sub-100%' = STRICTLY LESS THAN 100.0% as filed … '<25%' = STRICTLY LESS THAN 25.00%; exactly 25.0% DOES NOT fire. Rounding is taken AS FILED" (register:26). UNNAMED for a ratio derived from issuer counts: no as-filed precision exists for it. | register:26 |
| (e) consecutiveness | NAMED: per vehicle, consecutive quarters; "AN UNMEASURED QUARTER BREAKS THE RUN" (P9, register:27). "Quarter" is anchored to each vehicle's quarterly offer, and (b)'s window to the "repurchase pricing date ON/AFTER 2026-09-03" (LB:41). | register:27; LB:41 |
| (f) reset | NAMED: P9 reset events (register:27); P13 latch and release (register:31) | as cited |

**2. Blind grade (synthetic).**
- **(b) on the boundary:** issuer FINAL states 25.0% ⇒ NOT FIRED; 24.9% ⇒ FIRED; 25.1% ⇒ NOT FIRED.
- **(b), two readings.** The issuer's final /A states "proration factor 23.0%" for non-priority tenders, and gives counts: 10,000,000 shares submitted, 2,550,000 accepted including 300,000 odd-lot shares accepted in full.
  - Reader 1 (issuer-stated proration percentage qualifies): 23.0% ⇒ FIRED.
  - Reader 2 (Σaccepted÷Σsubmitted): 25.5% ⇒ NOT FIRED.
- **(b), rounding of a derived ratio.** Counts only: 2,499,999 accepted ÷ 10,000,000 submitted = 24.99999%.
  - Reader 1 (exact): FIRED.
  - Reader 2 (round to the one-decimal precision the issuer uses for its other figures, 25.0%): NOT FIRED, since "exactly 25.0% DOES NOT fire".
- **(a) on the boundary:** a preliminary 94.0% counts at once and a preliminary 94.1% waits for the final (both named). A final 100.0% resets the run.

**3. Revisable series.** Yes (preliminary to final). The letter carries the buffer as a formula with a dated, measured illustration ("Fund LLC Q1 45.8% (3/11 prelim) -> 47.8% (4/28 final) = +2.0pp", register:24) and names the resolving vintage per leg. This is the model the other letters lack.

**4. Actionable life.** Not computable: no nominal window. The gate is an open-ended per-vehicle quarterly count.

**5. Verdict.** BASIS-UNNAMED (issuer proration percentage vs Σaccepted÷Σsubmitted; shares vs dollars across classes; rounding of a ratio derived from counts). The rest of the letter is fully named.

---

## 5. GATE-TERRY-VLO-SCALE

**Scope.** In scope: VLO and USO official closes; CME HO and CL settlements.

**Definition surface.** `AGENTS/TERRY/setups/BRENT_refiner-distillate-strong-leg_2026-08-27.md`, read whole (no section named). The cell declares "this cell IS the letter; the card is the definition surface" (LB:51). The surface header says the card is "CLOSED" and "SCALE remains TERMINAL" (card:7).

**1. Observations and elements.**
- A: 4 observations (VLO today and prior; USO today and prior).
- B: 21 (today's VLO close and the 20 closes in the average).
- F1: 2 legs (HOX26 and CLX26) from up to 3 sources, each with an acceptance cross-check.
- Total ≥ 27 per session.

| Element | A | B | F1 |
|---|---|---|---|
| (a) series | NAMED: "unadjusted regular-session closes (yfinance auto_adjust=False or FORGE fetch.py)" (LB:51). The "or" allows two vendors. | same | NAMED: "HOX26 × 42 − CLX26" with source order ①②③ (LB:51) |
| (b) unit | NAMED | NAMED | NAMED: "× 42" converts $/gal to $/bbl |
| (c) vintage | UNNAMED. The cell says "settled closes" but does not define "settled" for an equity close (contrast ROLL70's two-pull volume test). The surface shows vendor closes changing after the day ("finalized 9/25 bars now read VLO `387.18` / USO `148.33` (§⑩ graded on `387.145` / `148.39` pre-finalization)", card:664). | UNNAMED (same) | PARTLY NAMED: ② "the yfinance row DATED to the session, once finalized"; "finalized" is not defined in the cell. ① CME preliminary vs final settlement is UNNAMED. |
| (d) operator / tie / precision | NAMED: strict "<" and ">" | "≤" named; **rounding of the 20-session average UNNAMED** | "< $95" named. Edge of "within $0.15" (acceptance) and "within ±$0.15 of $95.00" (UNKNOWN band) inclusive or exclusive: UNNAMED |
| (e) consecutiveness / window | single session | "the 20 ending the PRIOR session" named. **A missing bar inside the 20: "graded on a labelled substitute or held UNKNOWN, never skipped" (LB:51). Which of the two, and what an UNKNOWN does to the average: UNNAMED.** | ③ "the 14:28–14:30 ET 1-min VWAP" (LB:51): two bars or three, close or typical price: UNNAMED in the cell or card |
| (f) reset | n/a | n/a | **Basis after 2026-10-14 UNNAMED: "November fixed through 2026-10-14 (after that: WQ-252, Will's)"** (LB:51). Not followed; it is not a file pointer. |

There is also a cross-reference conflict. The cell cites "A, gate day (card § RE-ARM ①)". That section defines the gate as an intraday MOMENT test, "at the moment of the fill: … `%chg < 0` AND `USO` … `%chg > 0`" (card:194), while the cell defines A on official closes against prior official closes. The cell says it governs, so the conflict resolves, but the pointer sends a reader to a different test.

**2. Blind grade (synthetic).**
- **B rounding.** The 20 prior closes sum to $7,578.30, so the average is $378.915. Today VLO closes $378.92; A is false, F1 not fired.
  - Reader 1 (unrounded average): 378.92 > 378.915 ⇒ B false ⇒ NOT FIRED.
  - Reader 2 (average rounded to cents, 378.92): 378.92 ≤ 378.92 ⇒ B true ⇒ FIRED.
- **B with a missing bar.** The vendor has no bar for one day in the window.
  - Reader 1 uses a labelled 15:55 substitute: average $378.92.
  - Reader 2 slides the window back one day to keep 20 vendor bars: average $377.08.
  - Today's close $378.00 ⇒ B true for Reader 1, false for Reader 2.
  - These figures are taken from the surface's own two bases (card:588), used here only as boundary values.
- **A vintage.** Prior close $387.16. Today's 16:03 vendor close is $387.145 (down ⇒ A's VLO half true); the next-morning finalized close is $387.18 (up ⇒ false). With USO up, one reader grades A true and the other false.
- **F1 on the boundary:** a ① settle crack of exactly $95.00 ⇒ not < 95 ⇒ not fired, so it does not block. $94.99 ⇒ F1 fired ⇒ blocks and goes terminal.
- **F1 ③ convention:** the surface records the same session at $95.0014 (3 bars) and $94.9990 (2-bar form) (card:621). Both sit inside the UNKNOWN band, so here the band masks the ambiguity. It would not mask it in the ② acceptance check.
- **Any session dated 2026-10-15 or later:** F1 has no letter basis ⇒ UNKNOWN ⇒ "under AND NOT F1, UNKNOWN blocks a fire" (LB:51) ⇒ the gate CANNOT fire from the letter.

**3. Revisable series.** Vendor equity closes and futures rows do change between pulls (card:664). The letter names a finalization idea for futures only, and does not name the CME preliminary/final distinction. FINDING.

**4. Actionable life.** The letter's F1 basis runs only to 2026-10-14, which is the effective end of the window. From registration 2026-09-24 to 2026-10-14 there are 15 sessions. Lag: closes 0; F1 source ② usually T+1, ③ same day. Run 1; plus 1 session.
- With ② (lag 1): 15 − 1 − 1 − 1 = **12 sessions, 80%**.
- With ③ (lag 0): 13 sessions, 87%.

**5. Verdict.** BASIS-UNNAMED (rounding of the 20-session average; average with a missing or UNKNOWN bar; equity-close finalization; F1 basis after 2026-10-14; ③ bar set and price type; CME preliminary vs final; inclusivity of both $0.15 bands). The consequence cell's own construction read uses "the crack is NOT collapsing … no numeric bar registered, none was ratified" (LB:47). That is a consequence step, not part of the fire condition, but it is a quantifier with no integer.

---

## 6. GATE-NEXUS-T12S-DFII10

**Scope.** In scope: FRED DFII10.

**Definition surface.** `AGENTS/NEXUS/research/2026-09-24_t12_successor_DFII10_letter.md` §2 (lines 70–94).

**1. Observations and elements.** One anchor cell, five consecutive run cells, and up to 15 window cells (up to 30 with one re-anchor).

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED: "FRED `DFII10` (10-Year TIPS constant-maturity real yield, percent)" | letter:72 |
| (b) unit | NAMED: percent. Band ±0.10 in the same unit, so no conversion. | letter:72, 80–81 |
| (c) vintage | NAMED: "**each cell as first published** … if the two ever differ on a cell, FRED governs" | letter:72 |
| (d) operator / tie | NAMED: "≥ L + 0.10", "≤ L − 0.10", both inclusive. FRED publishes two decimals and L ± 0.10 is exact at two decimals, so no rounding step is needed. | letter:80–81 |
| (e) consecutiveness | NAMED: "Non-publication days (weekends, bond-market holidays) are not cells and do not break consecutiveness; **a cell not yet published is not an observation.**" The window counts cells, not dates. | letter:72, 76 |
| (f) reset / exhaustion | NAMED: run broken by any non-qualifying cell (from "consecutive"); "C #1 ⇒ **exactly one** re-anchored window (L₂ = the 15th cell of window 1 …). **C #2 ⇒ EXHAUSTED**" | letter:86 |

**2. Blind grade (synthetic, L = 1.85).**
- 1.95, 1.95, 1.95, 1.95, 1.95 in cells 1–5 ⇒ UP at cell 5 (FIRED).
- 1.95 ×4 then 1.94 ⇒ run broken ⇒ not fired at cell 5.
- A bond-market holiday between cells 3 and 4 ⇒ not a cell ⇒ run intact.
- Exactly L − 0.10 = 1.75 ×5 ⇒ DOWN (inclusive).
- Every case grades the same way for two readers.
- Residual edge: FRED shows "." on a business day the bond market was open. The letter's two classes, "non-publication day" (skip) and "not yet published" (wait), do not say which applies. This is rare; I do not count it as a basis gap.

**3. Revisable series.** DFII10 revisions are rare. The letter names first-published and FRED-over-Treasury precedence anyway.

**4. Actionable life.** The letter does not state FRED's publication lag. Assuming a 1-cell lag: 15 − 1 − 5 − 1 = **8 cells, 53%**. Using the permitted Treasury same-day early copy (lag 0): 9 cells, 60%.

**5. Verdict.** **BASIS-NAMED.** A stranger holding only §2 can grade every cell.

---

## 7. GATE-TERRY-VLO-HELD-01

**Scope.** Mixed.
- Leg A (CME HOX26/CLX26, then HOZ26/CLZ26, settlement crack) is in scope.
- B1: NOT GRADED (signed policy text, an event).
- B2: NOT GRADED (company statement, an event).
- B3: EIA WPSR, "never a trigger by itself" (LB:71); not graded as a trigger.

**Definition surface.** `AGENTS/TERRY/setups/VLO-SHARE_management-proposal_2026-09-28.md`, read whole. The operative leg-A letter is §2-bis (lines 170–188). Line 3 says the rule is "CLOSED — HELD-01 discharged".

**1. Observations and elements (leg A).** Per session: two legs (HO and CL) per source. ② acceptance also reads ③. ③ is four 1-minute bars (two per leg), each with price and volume. Up to 10 values per session.

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED: "November matched HOX26×42−CLX26 governs through the October 14, 2026 settlement. December matched HOZ26×42−CLZ26 governs the settlement observations dated October 15 through November 19, 2026, inclusive." | surface:174 |
| (b) unit / precision | NAMED: "retaining their published decimal precision … Do not round HO × 42, either input, or C to cents before comparison" | surface:180 |
| (c) vintage | PARTLY NAMED. ② must be "finalized" and duplicated-volume rows are rejected (surface:178). **① "CME settlement": preliminary vs final UNNAMED. Whether a source ① read that arrives after an exit was established on ② or ③ re-grades that session: UNNAMED.** | surface:178, 186 |
| (d) operator / tie | NAMED: "both comparisons are strictly less-than; equality does not satisfy either" (surface:180). Acceptance: "inclusive acceptance \|C2−C3\| ≤ $0.15" (surface:184). **The ±$0.15 exit UNKNOWN band's edge is not stated as inclusive or exclusive** ("If only (3) is available within ±$0.15 of $90.16", surface:178). | as cited |
| (e) consecutiveness | n/a: a single observation fires. ③ bar set NAMED: "the two complete one-minute bars … covering [14:28:00,14:30:00) … Use Close, not (High+Low+Close)/3" | surface:182 |
| (f) reset | NAMED: "No offset, persistence requirement, roll-window suppression"; "an outstanding exit is not cancelled by a higher December reading, missing data or the end of the observation window" | surface:176, 186 |

**2. Blind grade (synthetic).**
- **Exact boundary:** ① C = 90.16 ⇒ not fired. 90.1599 ⇒ FIRED. Both named.
- **UNKNOWN band edge:** only ③ available, C3 = 90.0100 (exactly $0.15 below).
  - Reader 1 (inclusive band): UNKNOWN.
  - Reader 2 (exclusive band): graded ⇒ 90.01 < 90.16 ⇒ FIRED.
  - Unrounded VWAPs make an exact hit unlikely, but the letter does not decide it.
- **Late source ① (the consequential case).** Session S: ② 89.25 accepted against ③ 89.22 ⇒ exit FIRED. Two weeks later a CME final settlement for S is read: 90.20.
  - Reader 1 (source order is a priority order for the session): ① governs ⇒ NOT FIRED; the exit is reversed.
  - Reader 2 ("an outstanding exit is not cancelled by a higher December reading, missing data or the end of the observation window"; ① for the same session is none of those): the letter is silent ⇒ CANNOT GRADE.
  - The surface's own grade note asserts reversal ("a final November 2 settle at or above $90.16 would still reverse the grade", surface:7). That is the owner's reading, not letter text.
- **Leg A after 2026-11-19:** "new leg-A observations become SUSPENDED/UNKNOWN after the November 19 settlement" (surface:188; LB:71). The leg can no longer become true for new data absent a ruling.

**3. Revisable series.** CME publishes preliminary then final settlements; vendor daily rows rewrite (the letter handles these by acceptance). The CME vintage is unnamed. FINDING.

**4. Actionable life.** Window 2026-09-28 to 2026-11-19 is 39 sessions (my count on the NYSE calendar; CME holidays differ slightly). Lag 0 (③ after about 14:31 ET); run 1; plus 1: 39 − 0 − 1 − 1 = 37 on paper (95%). But the letter says "This extension creates no automatic monitor or guaranteed touch cadence" (surface:178), so latency is TERRY's touch interval, which the letter does not bound. The real figure cannot be computed from the letter.

**5. Verdict.** BASIS-UNNAMED (CME preliminary vs final; late-source-① reversal; inclusivity of the ±$0.15 exit UNKNOWN band). B1 and B2: NOT GRADED (events with named primaries).

---

## 8. GATE-HOMER-THESIS-KILL

**Scope.** In scope: ICE First Look, Trepp CMBS, Freddie Mac and Fannie Mae multifamily releases. Amplifiers A1–A3 are "graded, not kill-deciding" (LB:81), so I audited only C1 and C2.

**Definition surface.** `AGENTS/HOMER/thesis/THESIS.md` §3 (lines 34–72) and §4 (lines 75–90). **Pointer followed (one):** §7 "Between-grade clarifications" (lines 112–123). The cell cites §7 ("verified at THESIS.md §3/§7", LB:81) and §3 A1 cites "§7 V1". I needed §7 to learn the vintage and the pause rule.

**1. Observations and elements.**
- C1: 2 series × 3 prints = 6.
- C2: Trepp 3, plus Freddie 3 and Fannie 3 (max of each pair), plus up to 2 quarterly Fannie provisions for the pairing rule.
- Total ≥ 15 per FULL kill.

| Element | C1 | C2 CMBS | C2 GSE |
|---|---|---|---|
| (a) series | NAMED: "ICE First Look **FC sales YoY**", "**FC pre-sale inventory YoY**", and "The **COUNT**" (THESIS:37; §7 V4 :121) | NAMED: "Trepp CMBS MF delinquency", "headline MF DQ, 2dp" (THESIS:45; :118) | NAMED by release: "Freddie Monthly Volume Summary · Fannie Monthly Summary" (:118); "Fannie MF **serious** DQ" (:121). Freddie's DQ definition is not restated. |
| (b) unit | % YoY as ICE prints it, "ICE First Look prints signed YoY for both" (THESIS:40). If the grader must compute YoY from counts, the rounding step is UNNAMED. | %, 2 dp | % |
| (c) vintage | NAMED: "as first published … never re-grade a count already taken", with a dated illustration ("Fannie revised July 0.61→0.62%") (:118) | NAMED | NAMED |
| (d) operator / tie | NAMED: "≤ 0%" inclusive | NAMED: "< 6.00%" strict | NAMED: "< 0.50%" strict on the higher of the two |
| (e) consecutiveness | NAMED: "3 consecutive monthly prints"; "UNGRADED month … PAUSES the run" (:119); dead instrument "> 45 days" (THESIS:40) | NAMED | **Pairing of Freddie and Fannie months: UNNAMED** (reference month or release month; what if one has printed and the other has not) |
| (f) reset | Implied by "consecutive" (a failing print breaks the run); not stated in words for C1/C2, unlike A1's "'Unchanged' is not a fall and resets the run" (THESIS:54) | same | **"A GSE channel kill that rests on a Fannie drop must be paired with the same quarter's Fannie MF credit provision. If the provision rose, grade the GSE channel HALF"** (THESIS:48). "Rests on a Fannie drop" is defined nowhere. "Same quarter" is undefined for a 3-month run spanning two quarters. V3 defines only "rose" (QoQ). |

**2. Blind grade (synthetic).**
- **C2 CMBS boundary:** Trepp 5.99, 5.99, 5.99 ⇒ channel killed. 6.00 in any month ⇒ not.
- **GSE boundary:** Freddie 0.45/0.46/0.47 and Fannie 0.48/0.49/0.50 ⇒ max in month 3 = 0.50 ⇒ not < 0.50 ⇒ run of 2 ⇒ not killed. Named and gradeable.
- **GSE, two readings.** Fannie MF serious DQ goes 0.58 (Jul), 0.48 (Aug), 0.47 (Sep), 0.46 (Oct); Freddie 0.45 throughout. Aug–Oct qualifies. Fannie Q3 provision rose QoQ.
  - Reader 1: the kill "rests on a Fannie drop" (0.58 → 0.48) and the provision rose ⇒ HALF ⇒ not killed ⇒ no FULL.
  - Reader 2: the kill rests on three months of both series below 0.50, not on a drop, so the pairing is not triggered ⇒ killed.
  - Also, Aug–Oct spans Q3 and Q4. Reader 1 might use the Q3 10-Q; Reader 3 waits for the Q4 10-K, which may not exist at the 2027-02-20 grade.
- **C1 rounding.** ICE prints counts only, 298K both years (rounded to thousands).
  - Reader 1: YoY 0.0% ⇒ ≤ 0 ⇒ qualifies.
  - Reader 2: refuses to compute from rounded counts ⇒ UNGRADED ⇒ pause.
  - Text such as "essentially flat" gets the same split.
- **On the boundary:** both C1 series print exactly 0.0% three times ⇒ killed (inclusive).

**3. Revisable series.** Yes (Fannie and Freddie restate). The letter names first-print vintage with a dated illustration. Named.

**4. Actionable life.** The formal window from 2026-11-20 to 2027-02-20 is about 3 months. Using the letter's cadences (ICE First Look "~23rd–28th" of the next month; Trepp "~1st"; GSEs "~24th–30th"), the window holds about 3 releases per series. A 3-print run needs all of them: 3 − 3 = **0 prints of slack (0%)**. In month units: 3 − 1 lag − 3 run = −1, i.e. a run that starts fresh inside the window cannot finish before the grade. Two clauses soften this: "EARLIER if any leg reaches its kill count" (THESIS:90) and counts carrying across grades. In practice a kill must already be under way when a window opens.

**5. Verdict.** BASIS-UNNAMED (pairing of Freddie and Fannie months; "rests on a Fannie drop"; which quarter's provision for a run spanning quarters; rounding or wording when ICE YoY is not printed as a number).

---

## 9. GATE-BRK-OTIC

**Scope.** Mixed.
- Leg R (issuer-stated request %) and Leg S(ii) (offer % stated by the issuer) are in scope.
- Leg S(i), no offer filed by a date: NOT GRADED, filing event.
- Leg S(iii), suspension, termination or reduction announcement: NOT GRADED, event.
- CLEARING is "recorded, never a fire" (LB:91).

**Definition surface.** `AGENTS/BROCK/research/2026-10-09_GATE-BRK-OTIC_draft-letter.md` §3–§4 (lines 21–33). I read the whole 57-line file in one call; findings cite §3–§4 only.

**1. Observations and elements.** Leg R: 1 figure per graded quarter. Leg S(ii): 1 offer figure per quarter.

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED: CIK 0001869453; "**first issuer-stated** estimated repurchase request … Any form type counts" | letter:24; LB:91 |
| (b) unit | NAMED: "expressed by the issuer as a percent of shares outstanding" | letter:24 |
| (c) vintage | NAMED: "Leg R grades on the first issuer-stated figure. A later issuer-stated figure … is recorded … (never silently re-graded)" | letter:31 |
| (d) operator / tie / precision | NAMED for numbers: "> 45.0% (strictly greater; exactly 45.0% does not fire; taken AS FILED, never re-derived …)"; S(ii) "< 5.0%". **UNNAMED for non-numeric or qualitative wording** ("more than 45%", "nearly half"). S(ii) when the offer is stated in dollars or shares without a percent: UNNAMED. | letter:24–25 |
| (e) consecutiveness | n/a for R (single quarter). CLEARING "two consecutive graded quarters" (record only; effect of an UNMEASURED quarter on it unnamed) | letter:27 |
| (f) reset | NAMED: "Leg R is graded fresh each quarter … Leg S **latches** … until OTIC files a new offer of ≥ 5.0%" | letter:32 |

**2. Blind grade (synthetic).**
- Issuer states 45.0% ⇒ NOT FIRED. 45.1% ⇒ FIRED. "approximately 45%" ⇒ as filed 45 ⇒ NOT FIRED. "approximately 46%" ⇒ FIRED.
- **Two readings:** the Q4 letter says "requests exceeded 45% of shares outstanding" and gives no figure.
  - Reader 1: the issuer states the quantity is above 45 ⇒ FIRED.
  - Reader 2: there is no figure to take "as filed" ⇒ UNMEASURED at the backstop ⇒ NOT FIRED.
- S(ii): the offer reads "up to $120 million of shares".
  - Reader 1 computes $120M ÷ NAV-implied shares ⇒ 4.6% ⇒ FIRED.
  - Reader 2: the issuer did not state a percent ⇒ CANNOT GRADE (computation is the barred "re-derived" class).

**3. Revisable series.** Yes (preliminary to final). Named.

**4. Actionable life.** Not computable as a window: there is no run. Leg R is reachable on the first graded print, and S(i) has a quarter-end backstop ("Q4-2026: Thu 2026-12-31", letter:25).

**5. Verdict.** BASIS-UNNAMED (non-numeric or qualitative issuer wording at the 45.0% edge; S(ii) offers stated only in dollars or shares). Otherwise named.

---

## 10. GATE-NEXUS-WQ459-HY

**Scope.** In scope: FRED BAMLH0A0HYM2 and BAMLH0A3HYC.

**Definition surface.** `AGENTS/NEXUS/research/2026-10-19_WQ459_guarded_HY_letter.md`, whole (no section named).

**1. Observations and elements.** Two anchor cells (HY L and CCC C₀), a 3-observation run, a CCC guard on the completing observation, up to 15 window observations, and five series for the carry test. Every grade re-pulls a second vintage of the same cells.

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED: "FRED `BAMLH0A0HYM2` … guard series FRED `BAMLH0A3HYC`", plus the five-series carry set | letter:25 |
| (b) unit | NAMED: "integer bp"; "parse decimal percent ×100 exactly into integer bp" | letter:15, 25 |
| (c) vintage | NAMED: "as first read by NEXUS, logged at read" (letter:25). At grade: "re-pull … grade on both vintages; if they differ ⇒ INDETERMINATE-BY-VINTAGE (= C)" (letter:57). A stranger needs NEXUS's named log to reproduce the first-read vintage. | as cited |
| (d) operator / tie / precision | NAMED: "1bp precision … Inclusive HY≥L+10 / HY≤L−10 and CCC≤C₀ include exact ties" (letter:15). A finer-precision value "is recorded for reconciliation", with no grading rule (residual). | letter:15 |
| (e) consecutiveness | NAMED: all-five-unchanged dates "not an observation … does not break a run"; "an observation needs both HY and CCC"; "A cell not yet published is not an observation" | letter:25 |
| (f) reset / completion | NAMED, with worked counterexamples (letter:38–54): e.g. "One bp inside the lower edge … C"; "K-shape … DOWN at cell 5" | letter:36, 38–54 |

**2. Blind grade (synthetic, L = 316, C₀ = 1,267).**
- 326, 326, 326 ⇒ UP at cell 3. 325 ×3 ⇒ no fire.
- (306, 1,267) ×3 ⇒ DOWN (guard inclusive).
- (306, 1,268) ×3, then (305, 1,267) ⇒ DOWN at cell 4.
- Each case matches or extends the letter's own table, and two readers agree.

**3. Revisable series.** ICE BofA series on FRED do revise. The letter names both vintages and a rule for disagreement. Named.

**4. Actionable life.** 15 − 1 (lag) − 3 (run) − 1 = **10 observations, 67%**. This matches the letter's own figure ("Only10/15 observations leave actionable time (15−1publicationlag−3run−1trading=10", letter:19).

**5. Verdict.** **BASIS-NAMED.**

---

## Files I read

| Path | Range | Note |
|---|---|---|
| `AGENTS/DAEDALUS/runs/2026-12-01_GATE_BASIS_04/LETTERS_B.md` | whole (1–101) | input |
| `AGENTS/FERT/workbook/KB.tsv` | line 1 (banner), line 2 (schema comment), line 10 (KB-FERT-006) | **Incidental exposure:** a `grep KB-FERT-006` also printed rows KB-FERT-023, -036 and -038 (lines 27, 40, 42), which cite KB-FERT-006. Seen; not used for any finding. |
| `AGENTS/CORAL/STATUS.md` | whole (1–141) | pointer named no section; carries owner state |
| `AGENTS/TERRY/setups/WAL_dec18-70P-duration-roll_2026-09-01.md` | heading list; lines 119–128 (guard section) | |
| `AGENTS/BROCK/workbook/PC_REDEMPTION_REGISTER.tsv` | header lines 1–35; columns 1 and 8 of rows 36–46 | carries owner state |
| `AGENTS/TERRY/setups/BRENT_refiner-distillate-strong-leg_2026-08-27.md` | whole (1–735) | pointer named no section; carries owner grades |
| `AGENTS/NEXUS/research/2026-09-24_t12_successor_DFII10_letter.md` | heading list; §2 lines 70–96 | |
| `AGENTS/TERRY/setups/VLO-SHARE_management-proposal_2026-09-28.md` | whole (1–322) | pointer named no section; carries owner grades |
| `AGENTS/HOMER/thesis/THESIS.md` | heading list; §3–§4 lines 34–92; **§7 lines 112–125 (the one followed pointer)** | |
| `AGENTS/BROCK/research/2026-10-09_GATE-BRK-OTIC_draft-letter.md` | whole (1–57); findings use §3–§4 only | |
| `AGENTS/NEXUS/research/2026-10-19_WQ459_guarded_HY_letter.md` | whole (1–66) | |

## Not checked

- `PROME/GATES.tsv`, owner STATUS files other than CORAL's declared surface, earlier `AGENTS/DAEDALUS/runs/` reports and git history: withheld by instruction, not read.
- Further pointers I did **not** follow:
  - HENRY `AGENTS/HENRY/reports/2026-09-24_F1-basis-named.md` (SCALE)
  - WQ-252 (SCALE F1 after 10/14)
  - REGINALD `THRESHOLDS.tsv` (ROLL70)
  - CORAL `STATUS_DETAIL.md` § AA0 (MSI)
  - `RISK_RULES.md` 6c (definition of "provisional" vendor rows)
  - KB-FERT-036 (FERT supersession)
  - `PROME/proposals/*` ruling records
- No live or historical data was pulled. Every data path above is synthetic or uses a surface number only as a boundary value. I did not check any owner's actual grade, current gate state, or whether any gate has fired.
- I did not verify vendor facts the letters assert: FRED decimal precision, ICE First Look format, Parcl build cadence, CME settlement publication timing, NYSE vs CME holiday calendars (session counts use NYSE holidays 2026-09-07 and 2026-11-26).
- Amplifiers A1–A3 of GATE-HOMER-THESIS-KILL were not element-audited (not kill-deciding per the cell).
- B1, B2 and B3 of HELD-01, Leg S(i) and S(iii) of OTIC, and Leg 1 of FERT-G3 are event legs and were not graded.
