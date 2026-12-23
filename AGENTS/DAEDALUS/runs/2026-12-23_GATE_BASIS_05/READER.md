# READER — unanchored stranger read of 18 gate letters

**Read:** 2026-12-23. **Reader:** independent agent, owns none of these gates. **Input:** `LETTERS.md` in this directory (cited `LETTERS:n`), then each definition surface.
**Not opened:** `state` / `last_checked` in `PROME/GATES.tsv`; `runs/2026-12-01_GATE_BASIS*`; the October/November sweep records. No market data, no web.
**Contamination, declared:** almost every definition surface carries the owner's past grades (list at the end). They were visible. They are used below only to judge whether a boundary case is realistic, never to interpret a letter. Several surfaces also mention earlier DAEDALUS sweep findings in passing; I did not follow those links.
**Severity:** HIGH = could plausibly flip a real grade in 60 days. MED = could flip, unlikely soon. LOW = tidiness.
**Vocabulary:** N/A = NOT-APPLICABLE.

## Summary

| Gate | Verdict | Worst defect | Rank |
|---|---|---|---|
| HY-REKILL | BASIS-NAMED | Closure calendar is named by market (SIFMA), but no list is cited in the letter | LOW |
| LIQ-069 | BASIS-UNNAMED (L1 observation set; L3 source and measure) | L1 does not say whether a holiday carry row is one of the 6 CCC observations | HIGH (BB 217 on 12/18, 210 on 12/21; line is 220) |
| LIQ-072 | BASIS-UNNAMED (legs 1 and 4: comparator, count, source) | "3rd/4th similar issuer at BB-like spreads" has no comparator, tenor or count rule | HIGH |
| LIQ-076 | BASIS-UNNAMED (window when a leg publishes late; reset day-count) | Two legs met 8 days apart can be MET or NOT MET, depending on where the 14-day window is anchored | HIGH |
| LIQ-079 | BASIS-UNNAMED (FIRE leg 1 and leg 3a′/4 dating); ARM is BASIS-NAMED | FIRE leg 1 (archetype) has no test | MED |
| FALCON-001 | BASIS-UNNAMED (leg 2 attribution) | The exclusion has no size, no source and an undefined "window" | HIGH |
| OSPREY-001 | NOT GRADED (events, no published series) | Open legs (a) and (c) name no cause, assessor or event scope | HIGH |
| BRENT-COT-35B | BASIS-NAMED | A listed surface still prints the superseded "SPENT ≤ 113,745" | LOW |
| FERT-G5 | BASIS-NAMED | None that affects a grade | LOW |
| FERT-G3 | BASIS-UNNAMED (leg 1 year scope; leg 2 comparator and baseline date) | Leg 2 reads as already met on one literal reading; leg 1's "2026 round" is unclear for a round usable from 1 January 2027 | HIGH |
| CORAL-MSI-01 | BASIS-NAMED | The retired page-stamp wording is still in the canonical letter | LOW |
| BRK-R2 | BASIS-NAMED (on the register, not on the cell alone) | Register bars cap ÷ requests as a measurement, then counts one toward leg (a) | MED |
| HOMER-THESIS-KILL | BASIS-NAMED | C1's only instrument is overdue and no successor is named | MED |
| BRK-OTIC | BASIS-NAMED | None that affects a grade; "over 45%" style wording unaddressed | LOW |
| REG-27 | BASIS-NAMED | Issuer-revised case has no grade (the letter says so) | MED |
| REG-28 | BASIS-UNNAMED (what shows an exit; when the grade closes) | No source is named that can show a loan "exited" | HIGH |
| REG-29 | BASIS-NAMED | The 10-K fallback may not carry a Q4-only rate | MED |
| REG-30 | BASIS-NAMED | A restated 9/30 figure without a definition change is not mentioned | LOW |

No gate is OPERATOR-MISMATCH. One surface makes a calibration claim on a different operator from its letter (LIQ-076, M3 below), but the letter does not quote it.

---

## 1. GATE-HY-REKILL — BASIS-NAMED. This letter is good.

Surface: `AGENTS/LIQUID/workbook/KILL_MEMO_HY_OAS_260.md:35-52`.

**Observations: 2** (two consecutive prints of one series).

| Element | Named? |
|---|---|
| Series | Yes, FRED BAMLH0A0HYM2 |
| Unit, conversion | Yes, percent × 100 |
| Vintage | Yes, first published; ALFRED path given (:51) |
| Operator, precision, tie | Yes, strict < 260.0; 0.01 percent = whole bp (:48); 260 does not count |
| Consecutiveness | Yes; weekend or SIFMA-closure rows neither count nor reset (:39) |
| Reset | Yes, any print ≥ 260; terminal after a fire (:49) |

**Boundary case.** 259 [Thu 12/24], a 259 carry row [Fri 12/25, SIFMA full close], 259 [Mon 12/28]. The carry is skipped, so it fires on 12/28. If 12/28 is 260, reset. One reading only.
**Revision:** first print grades; a revision before the count closes is noted, never substituted (:46). **Lag:** T+1, no expiry, so it can complete. **Base rate:** none quoted as calibration.

- **LOW.** The closure calendar is "a SIFMA full close" (:39) with no list named in the rule itself. The list exists in `scripts/gate069_legs.py` (`BOND_CLOSED`).
- **LOW.** Stale pointers in the cell: "KILL_MEMO_HY_OAS_260.md:47, verbatim" and ":45-49" (LETTERS:6). The letter is now at :37-39.

## 2. GATE-LIQ-069 — BASIS-UNNAMED (L1 observation set; L3)

Surface: `AGENTS/LIQUID/workbook/KB.tsv:70` (KB-LIQ-069, Fact and Notes).

**Observations:** L1 = 1 BB print + 2 CCC prints. L2 = 1 print against frozen anchors. L3 = deal price vs talk. L4 = 2 closes per name + 2 HY prints. L5 = 1 per rating action.

| Element | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Series | Yes | Yes in KB (DTCC tape); cell says "vendor named at grade" | **No** ("source named at grade") | Yes | Yes, secondary-sourced, ≥ 2 outlets |
| Unit | Yes, whole bp | Yes, ISDA-model bp | Partly, bp to talk | Yes | N/A, event |
| Vintage | Yes | Yes | Yes | Yes | Yes |
| Operator, tie | Yes, > 220 strict, ≤ 15 inclusive | Yes, two line sets, ambiguous band goes to Will | Partly | Yes, ≤ −15% and ≥ +5 inclusive | N/A |
| Consecutiveness | **Partly** (see H1) | N/A, single print | N/A | Yes, NYSE calendar | N/A |
| Reset | Yes | Once per registration | Once per registration | Yes | Once per registration |

**H1 — HIGH.** KB.tsv:70: "t-5 is CCC's OWN 5th-prior PUBLISHED observation (its own 6 latest obs)". FRED publishes carry rows on bond holidays. The HY-REKILL letter was ruled to ignore them (KILL_MEMO:39), but that ruling is not written into this letter. The grader silently drops them (`scripts/gate069_legs.py:588,615`).
Constructed case, BB 221 on 12/28:

| CCC obs | 12/18 | 12/21 | 12/22 | 12/23 | 12/24 | 12/25 (carry) | 12/28 |
|---|---|---|---|---|---|---|---|
| bp | 1000 | 1006 | 1010 | 1013 | 1015 | 1015 | 1018 |

- Carry not counted: t-5 is 12/18, change +18, not flat, **L1 not met**.
- Carry counted as published: t-5 is 12/21, change +12, flat, **L1 met**.

The same shift occurs after 1/1, 1/18 and 2/15, and at a month-end weekend row (Sun 1/31). It matters only when BB is over 220. The owner's STATUS shows BB 217 [12/18] and 210 [12/21], so that is close. Limit on impact: KB records the gate as already 2-of-2 FIRED and says each leg counts once per registration, so today the flip would be in the L1 grade, not in the gate state, unless PROME re-arms it.

**M1 — MED.** L3. Cell: "AI-infra HY new-issue concessions widening" (LETTERS:15). KB adds ">50bp cheap-to-talk, pulled, or re-priced up". Not stated: initial or final talk, bond or loan, and any size for "re-priced up". A deal re-priced 12.5bp wider meets "re-priced up" and fails ">50bp". This stays MED because the KB says L3 is NO_INSTRUMENT and "must not be graded from a proxy", so the default today is UNGRADED.
**M2 — MED, cell and surface disagree.** L2. Cell: "CoreWeave 5Y CDS re-widen >100bp", "2 quotes, vendor named at grade". KB since 2026-10-02: DTCC prints, ISDA conversion, two line sets (A > 697 / B > 737 and A > 520 / B > 649), ambiguous-by-sign goes to Will. The cell shows neither clause B nor the lines.
**LOW.** Cell L5 is "2nd agency to IG floor OR any agency to HY"; KB leg (5) is "single-agency ORCL cut to Baa3/BBB-". KB-LIQ-082 separates them as R0 and R1, and KB says each leg counts once.
**L4** is well specified: a halted name, a tie at −15.00% and a missing day are all decided.
**Base rate:** none quoted. **Lag:** T+1, no expiry.

## 3. GATE-LIQ-072 — BASIS-UNNAMED (legs 1 and 4)

Surface: `AGENTS/LIQUID/workbook/KB.tsv:73` (KB-LIQ-072).

**Observations:** leg 2 = 1 IG print, or 2 prints same date for the basis. Leg 1 = one spread per issuer plus its comparator. Leg 3 = 2 endpoints. Leg 4 = 1 deal vs comparator.

| Element | Leg 1 | Leg 2 | Leg 3 | Leg 4 |
|---|---|---|---|---|
| Series | **No**, "source named at grade" | Yes, BAMLC0A0CM and BAMLH0A0HYM2, same date | Declared CANNOT-FIRE | **No** |
| Unit | **No** (spread to what, which tenor) | Yes, whole bp, round then subtract | N/A | **No** |
| Vintage | Yes, first published | Yes | N/A | Yes |
| Operator, tie | **No** ("BB-like") | Yes, > 94 and < 180 strict | N/A | **No** ("same gap") |
| Consecutiveness | N/A, single event | N/A, one print | N/A | N/A |
| Reset | **No** | **No** | N/A | **No** |

**H2 — HIGH.** Cell: "3rd/4th similar IG issuer at BB-like spreads" (LETTERS:24). KB: "a 3rd+4th large-cap AI/mega-capex-adjacent IG issuer prints the same rating-vs-BB-spread inversion".
- *Count.* "3rd/4th" lets a third issuer fire; "3rd+4th" needs both. The surface also calls SpaceX "ONE fresh single-name data point" and CoreWeave closed, so it is unclear which issuer is number one.
- *Comparator, cell and surface disagree.* The cell's own gloss says "each issuer's secondary spread vs its rating cohort", so the comparator is the issuer's own rating group. KB says "rating-vs-BB-spread", so the comparator is BB. Neither names an index, tenor or date. The original SpaceX comparison was a new-issue all-tranche average against average BB (1.62pp vs 1.55pp), which is neither secondary nor cohort.
- *Case.* A large BBB+ data-centre issuer sells 30-year paper at T+190 in January while average BB is 180. Reader A (KB comparator): wider than average BB, fires. Reader B: long tenor explains it, or a third is not a third and fourth, so not fired. Both are honest. The "UNGRADED absent a source" clause does not help once a source is named.
- Leg 4, "different-sponsor 144A same gap", has the same hole. The cell compares price with guidance; KB says "at a comparable disconnect", which is rating vs spread. Those are different measures.

**M — MED, cell and surface disagree.** Cell still lists leg 3 as open: "SpaceX gap fails to compress 4-6wk (pricing-date pinning owed)". KB, 2026-09-29: "CANNOT-FIRE … pinning cannot revive it". A stranger with the cell alone would try to pin the date and grade it.
**M — MED.** No reset or post-fire rule. IG 95, then 93, then 95: one fire or two?
**LOW.** Weekend month-end and holiday FRED rows are not excluded for leg 2.
**Leg 2 boundary:** basis exactly 180 does not meet; IG exactly 94 does not meet. Decided. **Revision:** first print. **Base rate:** none quoted.

## 4. GATE-LIQ-076 — BASIS-UNNAMED (window anchoring under lag; reset day-count)

Surface: `AGENTS/LIQUID/workbook/DEALER_POSITIONING_NEXUS_WATCH.md:41-62`.

**Observations:** W1 level = 1; W1 cover = 2 (seven days apart). W2 G10 = 1; G5L10 = 2. W3 = 2 closes, same session.

| Element | W1 | W2 | W3 |
|---|---|---|---|
| Series | Yes, CFTC TFF futures-only, CME name | Yes, SBN2024 key IDs | Yes, VIOLET's recorded MOVE; Cboe VIX |
| Unit | Yes | Yes, $mm | Yes |
| Vintage | Yes | Yes | Yes |
| Operator, tie | Yes, ≤ −2,950,000; > +300,000 | Yes, strict | Yes, strict; within 1.00 needs VIOLET |
| Consecutiveness | Yes, exactly 7 days | Yes, weekly as-of dates | N/A, one session |
| Reset | **Partly** (H-level rule named, day-count not) | **Partly** | **Partly** |

The individual legs are well written. The conjunction is not.

**H3 — HIGH.** Line 48: "Any 2 of W1/W2/W3 inside a rolling 2-week window". Line 59: "14 calendar days, anchored at the latest observation date of any leg". W2 publishes about 8 days after its as-of date, so by the time it prints, daily MOVE/VIX has moved the anchor on.
*Case:* W3 met only on Tue 12/29. W2 G10 as-of Wed 1/6 prints −12,100, published Thu 1/14. The hits are 8 days apart.
- Reading A (line 59, anchored on publication day 1/14): window 1/1 to 1/14. W3 on 12/29 is outside. **NOT MET.**
- Reading B (line 48, any rolling window; anchor 1/6): window 12/24 to 1/6. Both inside. **MET**, a write-up is owed.

The letter does not say whether a window that closed with a leg unpublished is re-read when that leg arrives. The surface's own history suggests closed windows are sometimes completed later (line 14: "stays MET … now fully measured"). One sentence fixes it.

**M — MED.** Reset (line 62): "10 consecutive business days with no leg met". W1 and W2 are weekly. Is W2 "met" only on its as-of Wednesday or for the whole week? Does a day on which a leg is UNGRADEABLE or unpublished count as "no leg met"? The W1 cover becomes ungradeable around missed holiday reports, by the letter's own rule (line 60), so the question will arise.
**M3 — MED, base rate on another operator.** Line 106: "single-week |Δ| ≥ 300,000 fires 13/236 = 5.51% … correctly calibrated". The letter is cover-only, strictly > +300,000. The quoted rate is two-sided, non-strict and from a once-a-week record. The letter now has two reports a week; line 60 discloses that part. The letter and cell do not quote the 5.51%, so this is not an OPERATOR-MISMATCH verdict.
**LOW.** Line 45 still says "beyond −2,950,000"; line 54 settles it as ≤.
**Revision:** first print. **Lag and expiry:** no expiry; it can complete, subject to H3.

## 5. GATE-LIQ-079 — ARM is BASIS-NAMED; FIRE is BASIS-UNNAMED

Surface: `AGENTS/LIQUID/workbook/FUNDING_SEIZURE_GATE_SCOPED.md:28-55` and `GATE079_CALENDAR_EXCLUDED.tsv`.

**Observations:** ARM = 4 (two series, two days). FIRE leg 3a′ = 4 (two series, both ends); 3b = 2; 4a′ = 2; 4b = 1.

| Element | ARM | FIRE legs 3 and 4 | FIRE leg 1 |
|---|---|---|---|
| Series | Yes | Yes | **No** |
| Unit, rounding | Yes, subtract, ×100, round, compare | Yes for 3a′, 4a′ | N/A |
| Vintage | Yes | Yes | N/A |
| Operator, tie | Yes, ≥ 30 | Yes, inclusive | **No** |
| Consecutiveness | Yes, excluded day breaks the run | Partly: "over 10 SOFR publication days" | N/A |
| Reset | Yes, first non-calendar day < +30 | Yes, follows ARM | N/A |

**ARM boundary, decided:** +30 on Thu 12/24 and Mon 12/28 are consecutive SOFR publication days and neither is on the excluded list, so ARMED on 12/28. The state is held through 12/29 to 1/5 and re-read on 1/6. If only 12/28 is +30, the excluded 12/29 breaks the run. ARM is a good letter.

**M — MED.** Leg 1, "Archetype = funding-origin (discriminator above; NOT deposit-run, NOT shock)" (:35), has a table of right observables but no threshold or decider. In a bank-run week with SOFR99 at +35, two honest graders could classify differently. Ranked MED because it only matters once ARMED.
**LOW.** 3a′ "rises by ≥ +3bp over 10 SOFR publication days": the natural reading is day t minus day t−10, but peak-to-trough inside the window is not excluded. 4b does not say the take-up must be on the armed day.
**LOW.** The cell opens with the superseded leg list ("above-IORB borrowing / reserve-demand slope") and corrects it lower down. It also still says "9/28–10/2 excluded this week".
**Revision:** first print. **Base rate:** a count, on the same ≥ +30 operator, and the letter bars citing it as a rate. Good practice.

## 6. GATE-FALCON-001 — BASIS-UNNAMED (leg 2 attribution). Legs 1 and 3 have fired and stay fired.

Surface: `AGENTS/FALCON/domain/FRESH_LEG_BASELINE.md:41-66`.

**Observations (leg 2): 4 seven-day totals across two reads** (current and reference at each read; the reference week is frozen).

| Element | Named? |
|---|---|
| Series | Yes, TankerMap Bab tanker daily bars |
| Unit | Yes, 7-day tanker count |
| Vintage | Yes, vendor's current vintage; read-back wins |
| Operator, tie | Yes, 100 × current ≤ 65 × reference, integers, inclusive |
| Consecutiveness | Yes, two UTC print-days; missed read is UNKNOWN |
| Reset | Yes, a non-qualifying read |
| Attribution | **No** |

The arithmetic half is well specified. Boundary 39 vs 60: 3,900 ≤ 3,900, qualifies. Reference 20: ungradeable.

**H4 — HIGH.** Line 54: "a step-down coinciding with a Saudi Red Sea loadings change (a Yanbu/Petroline halt or slowdown) is NOT enforcement-attributable unless a Houthi enforcement act on a hull falls in the window. Attribution otherwise stays owner judgment."
Not stated: how large a loadings change counts, and who reports it; whether "the window" is the current 7 days, the reference week or both; what makes a hit "a Houthi enforcement act" when nobody claims it.
*Case:* the 7-day total falls to 44 against a frozen reference of 70 on two straight days (4,400 ≤ 4,550). Yanbu loadings are reported down 10%. A tanker was struck in the reference week and remains unattributed.
- Reader A: 10% is a slowdown, no attributed act, so excluded. **NOT FIRED.**
- Reader B: 10% is ordinary variation, the exclusion does not apply, and strikes in the zone make it enforcement. **FIRED.**

The surface shows this is live: two December ship strikes are logged as "NOT YET GRADEABLE" for attribution (:148, :154), and line 110 records that the magnitude rule alone was met three times between March and October.

**M — MED.** The vendor revises upward. A fire read on current vintage can fall back under a later vintage. "A fired leg stays FIRED" (:64) suggests it stands, but the letter does not say so for revision, and two graders reading hours apart can differ.
**LOW.** The cell omits the missed-read rule (R1) and the integer tie rule (R2).
**LOW, base rate.** R3 (:59) says the bar was fitted to "the one known positive" on a proxy series; line 110 shows three runs on the grading series. Disclosed on the surface, not reflected in R3.
**Lag:** none that matters.

## 7. GATE-OSPREY-001 — NOT GRADED (event legs, no published series)

Surface: `AGENTS/OSPREY/domain/energy-strikes/CPC_HALT_2026-07-21.md` §6, §7, §9. Leg (b) has fired; (a) and (c) are open.

| Test | (a) SPM structural damage | (c) Tengiz force majeure |
|---|---|---|
| Named source | **No**: "confirmed by assessment", whose? | **No**: declared by whom, reported where? |
| What counts | **No**: "structural" undefined | Partly: a declaration, not output cuts |
| Window | **No**: July 2026 event, or any later one? | **No** |
| What absence means | Practice is NOT FIRED; not in the letter | Same |

**H5 — HIGH.** The open legs do not limit cause or event.
- *(c) case.* Tengizchevroil declares force majeure in January after a field power failure, with CPC loading normally. The letter, "Tengiz force majeure declared" (LETTERS:60), fires. The gate's title is a CPC tripwire, and §4 (:42) lists Tengiz force majeure among the consequences of terminal damage, so a second grader would not fire it. This is realistic: the surface records exactly such a declaration in January 2026 from a power-station failure (:69) and set it aside as "NOT this event", which is a reading in the grade, not a term of the letter.
- *(a) case.* A winter storm tears an SPM hose; CPC says one buoy is out for six weeks. Is that "structural damage confirmed by assessment"? A hose is not obviously buoy structure, yet §4 (:42) cites an episode that ended with "underwater-hose replacement" as "what 'confirmed SPM damage' looks like". CPC's own statement may or may not be an "assessment".

**M — MED, pointer.** The definition surface is "§7", which is a day-3 check. The three legs are written in §6, headed "Proposed tripwire … NOT self-registered". No section is marked as the registered letter.
**LOW.** "Sessions" undefined (:145 says so); moot, since (b) has fired.

## 8. GATE-BRENT-COT-35B — BASIS-NAMED. This letter is good.

Surface: `AGENTS/BRENT/workbook/REGISTRY.tsv:157`; card `AGENTS/BRENT/setups/2026-08-14_COT-friday-card-incumbent-final-grade-then-35b-register.md`.

**Observations: 2 fields of one print** (shorts; open interest). Series, field numbers, unit, first-print vintage, frozen base and unit all named. Leg A bands are exhaustive integers. Leg B is an exact ratio: 4.909 SPENT, 4.90921 NOT-SPENT. Consecutiveness: N/A, each print stands alone. Reset: named, re-read every print, never a latch.

**Boundary case.** Shorts 109,164 with share 4.9091%: Leg A SPENT, Leg B NOT-SPENT, NO-VERDICT. Shorts 109,165: NO-VERDICT. One reading. A holiday week with no release leaves the last verdict standing. **Re-issue:** first print grades; the owner keeps a re-issue watch. **Lag:** days; no run needed. **Base rate:** the 33.6% NO-VERDICT rate is on the letter's own bands as far as stated; I did not recompute it.

- **LOW.** The card, a listed definition surface, still prints "Leg-A SPENT bar: shorts ≤ 113,745" (:75) and base "122,904" (:73). REGISTRY supersedes both. A stranger opening only the card would call 112,000 SPENT; the letter says NO-VERDICT.
- **LOW.** The cell does not mention that the CFTC now reports twice a week. The registry note does, and "every print" covers it.

## 9. GATE-FERT-G5 — BASIS-NAMED. This letter is good.

Surface: `AGENTS/FERT/workbook/TRIGGERS.tsv:8` (T4).

**Observations: 1** (either of two cells in one weekly table). Series, geography, unit, first-published vintage, strict > at whole dollars, tie, fire-once, re-arm and dating are all named. Consecutiveness: N/A, one print fires.

**Boundary case.** MAP $1,000: does not fire. After a fire, $998 then $1,006: state only, no new fire. A skipped holiday article: no observation. One reading each. **Base rate:** the letter explicitly disowns the 93rd-percentile figure as a different instrument and operator. That is the right way to do it.

- **LOW.** Two homes with a tie-break: "on any divergence this cell wins until a Will word moves it" (LETTERS:78), while T4 is titled "CANONICAL HOME". The texts agree today.

## 10. GATE-FERT-G3 — BASIS-UNNAMED (event gate with one price comparison)

Letter: the condition cell itself (LETTERS:87). History: `AGENTS/FERT/workbook/GATE_GRADES.md:135-149`; `KB.tsv:174` (KB-FERT-170).

| Test | Leg 1 (round cut) | Leg 2 (floor above FOB) |
|---|---|---|
| Source | Yes, official notice or two independent trade reports | Partly, three outlets named |
| What counts | Yes: cut, cancelled or closed early | **No**: no grade, origin or assessor for "prevailing intl FOB" |
| Window or baseline | **Unclear**: "2026 export round" | **No**: reimposed since when? |
| Absence | Practice is NOT FIRED; not in the letter | Same |
| Unit | N/A, direction only | **No** |
| Operator | N/A | "ABOVE", size not needed |

**H6 — HIGH, leg 2.** "a guidance floor reimposed ABOVE prevailing intl FOB".
- Reader A: the $660 floor was lifted in early June. Later relays carry a $430/$440 non-India floor, and Chinese prilled urea is quoted near $335 to $350 FOB. A floor exists again and is above the market. **FIRED.**
- Reader B: that lower guidance price was in place before the 8/17 registration, so nothing was reimposed since. **NOT FIRED.**

The letter carries no baseline date. The owner knows: the cell says the new wording is "HELD … NOT in force" and that "leg 2 reads as before until Will rules it", so the ambiguous text is the one in force. Two early-July sources in the history (GATE_GRADES.md:147) support Reader B's date but differ by $10, so a later raise cannot be excluded. Any new relay of a raised floor reopens this at once.

**H7 — HIGH, leg 1.** "China cut, cancelled or closed early an announced 2026 export round". GATE_GRADES.md:149 records a fifth 2026 round issued from 12/22 and usable from 1 January 2027.
*Case:* in late January that round is closed early.
- Reader A: it was announced and issued as a 2026 round. **FIRED.**
- Reader B: the exports are 2027 exports, outside "China 2026 urea export quota". **NOT FIRED.**

The same line notes possible domestic-supply conditions on the round, and says a restriction by condition "would not by itself be a cut". That reading is in the history file, not the letter. If "2026" is strict, leg 1 can hardly fire after year-end and the gate has no stated expiry.

**M — MED.** "Two independent trade reports" has no independence test; trade outlets often relay one source.
**Base rate:** declared un-base-rateable. Fine.

## 11. GATE-CORAL-MSI-01 — BASIS-NAMED

Surface: `AGENTS/CORAL/STATUS.md:66-91` (§A, A2, A3).

**Observations:** re-fire = 10 (five metros, two readings), plus every reading in between. Stand-down = 2 for one metro, plus those between. Series (metro IDs, daily summary series), unit, precision, strictness, first-build vintage, clock and reset are all named.

**Boundary cases.** All five at 6.01 on day 0, 7 and 14: the first clock is kept, confirmed on day 14. One metro at 6.00 on day 7: reset. A stand-down metro at 5.90: fails, since < 5.90 is strict. A revised build with the same data date: first build governs. All decided.
**Lag:** weekly readings can complete a 10-day clock. **Base rate:** none claimed; the 0.10 band is labelled a policy choice.

- **LOW.** The canonical text still defines a reading by "the same page stamp (Updated: M/D/YYYY)" (:71). A2 (a) retires it two paragraphs later. Read top-down, it misleads briefly.
- **LOW.** If the first build was missed, the reading "takes the earliest build pulled", so two graders with different pull times may hold different values. It must be recorded, which limits the harm.
- **LOW.** The cell's "two consecutive readings with data dates ≥10 days apart" looks unreachable on a weekly cadence until its own CONSECUTIVENESS sentence is read.

## 12. GATE-BRK-R2 — BASIS-NAMED on the register; the cell alone is not enough

Surface: `AGENTS/BROCK/workbook/PC_REDEMPTION_REGISTER.tsv` header, lines 1-36, chiefly line 3 and P1-P13.

**Observations:** (a) = 3 quarterly figures at one vehicle. (b) = 1 final figure.

| Element | Named? |
|---|---|
| Series | Yes, issuer-stated proration; six vehicles by CIK (P1) |
| Unit | Yes, % of tendered, quarterly |
| Vintage | Yes: (a) first figure with a 94.0% buffer, (b) final only (P6, P7) |
| Operator, tie | Yes, strict; truncated when computed (line 3, P8) |
| Consecutiveness | Yes; an unmeasured quarter breaks the run (P9) |
| Reset, post-fire | Yes (P9, P13) |

**Boundary case.** A final of exactly 25.0% does not fire. Counts giving 24.996% truncate to 24.99%, which fires. A 95% preliminary waits for the final. All decided.
**Revision:** handled better here than in any other letter. **Lag:** finals come about 4 to 8 weeks after expiry; no expiry on the gate. **Base rate:** "reached 4-for-4" at two reference funds, on the same sub-100% test.

**M — MED.** Line 3: "cap/requests computed BY ME is an ASSUMPTION, not a measurement, and does NOT qualify". The Apollo row (:40) counts Q4 from a preliminary letter giving requests ~13.3% and 5% honoured, "implied fill ~38% DERIVED", as "run 1 to 2". One reader: the issuer said it honoured 5% against 13.3%, so sub-100% is a stated fact. Another: that is cap ÷ requests, barred, so the quarter is unmeasured until the final. The final, expected in early February, should supply counts and settle it, and a third quarter cannot print inside 60 days. So MED.
**M — MED, cell gaps.** The cell says "ONE vehicle shows" and names no population, and does not say (b) uses finals only. On the cell alone, a ~13% quarter at OTIC would fire (b); P1 and line 11 exclude OTIC. The cell does point to the register.
**LOW.** Header lines 4 and 13-16 are September snapshots ("0 FIRED"). Line 13 is bannered; line 4 is not.

## 13. GATE-HOMER-THESIS-KILL — BASIS-NAMED

Surface: `AGENTS/HOMER/thesis/THESIS.md:34-89` (§3, §4, §7).

**Observations:** C1 = 6 (two YoY figures, three prints). C2 = 3 Trepp + 6 GSE, plus 2 provision figures.

| Element | C1 | C2 |
|---|---|---|
| Series | Yes, ICE First Look, count not rate (V4) | Yes, Trepp MF; Freddie MF; Fannie MF serious |
| Unit, precision | Yes; rounded-count rule (V10) | Yes, 2 decimals |
| Vintage | Yes, first print (V1) | Yes |
| Operator, tie | Yes, ≤ 0% inclusive | Yes, < 6.00 and < 0.50 strict |
| Consecutiveness | Yes, ungraded month pauses (V2) | Yes, paired by data month (V7) |
| Reset | Yes, any graded failing print (implied by V2) | Yes |

**Boundary cases.** YoY printed 0.0%: counts. Freddie 0.49, Fannie 0.50: fails. Provision filing not out: UNGRADED (V9). Decided.
**Lag:** C1 stands at 0 of 3; three prints before the 2027-02-20 grade would need the overdue October edition plus November and December. If they do not appear, C1 is UNGRADED, not a pass.
**Base rate:** historical windows are given and honestly labelled verified or inferred.

**M — MED.** C1 rests on one publication, which the surface records as past its own 45-day limit. No successor is named and there is no rule for how long "pause" may last. While it is missing, the FULL outcome cannot be reached. The letter is not ambiguous; it is exposed.
**LOW.** "PARTIAL" has two meanings: one C2 channel killed (:48) and one core leg killed (§4).
**LOW.** The cell omits V7, V9 and the 45-day rule. A Q4 provision may have to be derived from an annual filing; V3 does not say so. 2027-02-20 is a Saturday.

## 14. GATE-BRK-OTIC — BASIS-NAMED. This letter is good.

Surface: `AGENTS/BROCK/research/2026-10-09_GATE-BRK-OTIC_draft-letter.md` §3-§4.

**Observations:** Leg R = 1 per quarter. Leg S = 1 filing check, 1 percentage, 1 event. CLEARING = 2 quarters. Series, unit, first-stated vintage, strict > 45.0, tie, unmeasured case, latch and retirement are named.

**Boundary cases.** "Approximately 45%": taken as filed, does not fire. First 44.8, later 45.6: first grades, second recorded. A 5.00% offer: not < 5.0. A dollars-only offer: S(ii) unmeasured. All decided. **Lag:** the first Leg R print is expected in early January. **Base rate:** three printed quarters, 38.1 to 40.4%, all below the line; no rate claimed.

- **LOW.** "More than 45%" or a range such as "45% to 47%" is not addressed.
- **LOW.** The title still says "DRAFT"; the status line says registered.

## 15. GATE-REG-27 — BASIS-NAMED

Surface: `AGENTS/REGINALD/workbook/PREDICTIONS.tsv:39`.

**Observations: 1 per release**, any of four. Series (exact line name), unit, release vintage and inclusive ≥ 0.70 are named. 0.70% printed is TRUE, whatever the unrounded value. Consecutiveness: N/A, any single release. Reset: N/A, resolves once.
**Boundary case.** Release 0.70, 10-Q 0.69, no issuer statement of revision: release stands, TRUE. Decided. **Base rate:** 0 of 5 quarters at ≥ 0.70, same operator.

- **MED.** If the issuer says the release figure was revised, no grade is given: "it comes to Will if it happens" (LETTERS:132). Honest, but open.
- **LOW.** The Q4 confirmation is a 10-K; the letter says only 10-Q. The final date (2027-08-09) is in a side registry, not in the letter.

## 16. GATE-REG-28 — BASIS-UNNAMED (exit evidence; closing time)

Surface: `AGENTS/REGINALD/workbook/PREDICTIONS.tsv:40`.

**Observations: 4** (one status per loan), each needing a match on 3 keys.

| Element | Named? |
|---|---|
| Series | Yes for "held"; **no for "exited"** |
| Unit | Yes, $K balance |
| Vintage | **Partly**: deck governs, 10-K later |
| Operator, tie | Yes, h ≥ 3, x ≥ 2; "within 10%" is naturally inclusive |
| Consecutiveness, reset | N/A, one date |
| Absence | Yes, u |

I checked the match rule against the bank's Q3 loan list: no other loan has the same type and jurisdiction within 10% of any of the four. The rule works on today's list.

**H8 — HIGH.** "x = shown exited (paid off, refinanced away or sold)", but the only instruments are tables of loans the bank still holds, and "absence from a table is u, never x".
*Case:* in January the DC $42.7M and Montgomery $27.7M loans are gone from both tables. The deck's text says "two criticized CRE loans totalling $70M paid off in the quarter", with no names. The other two are still listed.
- Reader A: $42.685M + $27.722M = $70.4M, so both are shown exited. x = 2, **FALSE.**
- Reader B: the match rule needs type, jurisdiction and balance for each loan, so both are u. h = 2, x = 0, **NO-VERDICT.**

Unnamed loans leaving the list is normal here: the loan file's own header says seven Q2 loans are absent from the Q3 lists and only one has a disclosed destination. The letter does not say whether deck text, a call transcript, a press report or a land record can show an exit.
**Second half of H8.** When does the grade close? "Graded at the Q4-2026 release" and "10-K footnotes are used only for a tracked loan the deck does not show" pull apart. With h = 2, u = 2 in January, one grader writes NO-VERDICT and another waits until the 10-K, by 2027-03-16. The side registry says "Graded first at the Q4-2026 release", which suggests waiting; the letter does not.

**LOW.** A loan upgraded out of criticized status is still held but reads u. Consistent, but it biases toward NO-VERDICT.
**Base rate:** 74% is a binomial on 3 of 4 loans for h ≥ 3, the same event. It assumes every status is observable, so it ignores u.

## 17. GATE-REG-29 — BASIS-NAMED

Surface: `AGENTS/REGINALD/workbook/PREDICTIONS.tsv:41`.

**Observations: 12** (six frozen Q3 rates, six Q4 rates). Series, unit, printed precision, strict "above", tie (equal = not above) and missing print (n) are named. Consecutiveness and reset: N/A.
**Boundary case.** ZION prints 0.02 again: not above. Three banks above, two not, one unpublished: r + n = 4, NO-VERDICT. Decided. **Revision:** the comparison is to "Q3 as printed", with the figures frozen in the letter, so a restated Q3 changes nothing. **Base rate:** 4 of 8 transitions rose, strict, same operator; binomial 34% checks.

- **MED.** "Fallback 10-K": a 10-K may give only a full-year rate. A grader using it would compare a year with a quarter. It matters only if a release omits the ratio.
- **LOW.** Releases often print both quarterly and full-year ratios. "Q4-2026 annualized" selects the quarter, but no table line is named per bank.
- **LOW.** The cell uses "Resolve_By" without giving the date; the owner row has 2027-03-16.

## 18. GATE-REG-30 — BASIS-NAMED. This letter is good.

Surface: `AGENTS/REGINALD/workbook/PREDICTIONS.tsv:42`.

**Observations: 1**, against a frozen level. Series, unit ($K), inclusive operator, definition-change branch and missing table are named. 511,390 is TRUE; 511,389 is FALSE. Consecutiveness and reset: N/A.
**Base rate:** rose in 3 of 4 quarters. That is a strict rise and the letter is ≥, but at $K precision the difference is nil.

- **LOW.** A restated 9/30 figure with no definition change is not mentioned. The natural reading is that the frozen 511,390 governs.
- **LOW.** The cell gives no Resolve_By date; the owner row has 2027-03-01.

---

## Patterns across the set

1. **Series legs are in good order; judgment legs are not.** Seven of the eight HIGH items sit on event, attribution or comparison wording, or on how legs combine. Only H1 is about a published series.
2. **A ruling made for one letter does not travel.** The holiday-carry rule was written into HY-REKILL and not into LIQ-069, which reads sister series from the same publisher.
3. **Cells lag their surfaces** at LIQ-069 L2, LIQ-072 leg 3, BRK-R2 (population, finals only) and FALCON R1/R2.

## Where past grades were visible
KILL_MEMO (ladder and history), KB.tsv 069/072/076/082, NEXUS_WATCH, FUNDING_SEIZURE (historical reading), FRESH_LEG_BASELINE (leg-state blocks), FALCON STATUS, CPC_HALT §7-§9 and OSPREY KB-406, REGISTRY.tsv notes, TRIGGERS T4 and GATE_GRADES, CORAL STATUS, PC_REDEMPTION_REGISTER, THESIS §9-§10, PREDICTIONS.tsv notes.

## Not opened or not finished
- All 18 gates were read. None is incomplete.
- Not opened, and not needed for the open legs: FALCON leg-1 and leg-3 fire reports and the state-history file; OSPREY day-4 outbox packet; `PROME/WILL_QUEUE.md` and the `*-RULED.md` records (rulings taken as quoted on owner surfaces); `ORCL_FALLEN_ANGEL_MAP.md`; the BRENT N1 build file; CORAL `STATUS_DETAIL.md`.
- Read in part: `KILL_MEMO` after line 96 and `NEXUS_WATCH` after line 139 (older grades, skimmed); `THESIS.md` §1-§2 not read.
- Not verified: anything needing a data pull, including current levels, how each issuer lays out its tables, and whether a 10-K carries a quarterly rate.
