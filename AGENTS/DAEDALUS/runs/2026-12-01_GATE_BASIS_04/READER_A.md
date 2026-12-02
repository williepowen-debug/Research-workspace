# READER A — gate-basis audit and blind grade-read, 11 gates

**Reader:** independent read-only reviewer (Claude agent, model Opus 5.5), 2026-12-01. **Input:** `AGENTS/DAEDALUS/runs/2026-12-01_GATE_BASIS_04/LETTERS_A.md` (111 lines, read whole) plus each gate's declared definition surface. No market data was pulled. No other file was written. Nothing was staged or committed.

**Method note:** "the letter" = the condition cell in LETTERS_A.md plus the text at the definition_surface. Several definition surfaces carry the owner's own dated grade history (KB notes, leg-state blocks, the FERT T4 notes), so for those gates the owner's grades were not hidden from me; they are part of the letter as declared. I did not use any grade state to reach a verdict. Line references are `path:line`; for TSV files, `path:line field N`.

---

## Summary

| Gate | In scope? | Verdict | Worst finding in one line |
|---|---|---|---|
| GATE-HY-REKILL | Yes | BASIS-UNNAMED (which holiday calendar applies; whether a FRED row dated on a holiday is an observation) | The letter calls a holiday a "non-publication day", but its own surface records FRED rows dated on holidays (11/11, 11/26) that carry values. A 259 / 258 [holiday row] / 262 path fires for a literal reader and does not fire for a calendar reader. |
| GATE-LIQ-069 | Yes: L1, L2, L4. L3 and L5 are event legs | BASIS-UNNAMED (L2 conversion implementation, discount curve and recovery; L2 "~1.5pt" exclusion; L4 publisher of the "official close"; L4 completeness rule contradicts "any one name") | The cell says ANY ONE NAME trips L4; the owner letter says if ANY cohort name lacks a close on either date, L4 is UNGRADEABLE. A crash day with one name halted is FIRED to one reader and UNGRADEABLE to the other. |
| GATE-LIQ-072 | Yes: IG OAS and HY−IG basis. Three event legs | BASIS-UNNAMED (HY series and unit for the basis half; rounding order for the basis; same-date pairing; reset) | HY 2.59 % and IG 0.79 % is a basis of exactly 180 bp (not < 180). Computed as (2.59 − 0.79) × 100 it is 179.99999999999997 and fires. The letter states no rounding step. |
| GATE-LIQ-076 | Yes | BASIS-UNNAMED (window endpoint inclusivity; date of a two-week W2 hit; what "met" means on a business day for a weekly leg; business-day calendar for the reset; a skipped W2 week) | If a two-week G5L10 hit is dated at its first as-of date, it is already outside the 14-day window when its second print publishes (about 8 days late). Under that reading the branch can never pair live. |
| GATE-LIQ-079 | Yes: ARM and FIRE legs 2 to 4. FIRE leg 1 (archetype) is judgment | BASIS-UNNAMED (FIRE legs only: no rounding order for 3a′ and 4a′; 3b's strict ">" conflicts with "ties inclusive"; endpoints of "rises by ≥ +3bp over 10 SOFR publication days"; no series IDs for the EFFR 75th and SOFR 1st percentiles). ARM alone is fully named. | The owner proved the subtract-then-×100 trap for ARM (118 pairs miss an exact +30) and fixed it there only. Leg 4a′ has the same trap: SOFR99 3.50 and SOFR1 3.20 is a tie (MET) that computes 29.999… and misses. |
| GATE-FALCON-001 | Yes: the magnitude half of leg 2, and leg 3 (already fired). Leg 1, leg 2 attribution and the exclusion are judgment | BASIS-UNNAMED (frozen reference vs "current vintage, read-back wins"; "slowdown" has no number; leg 3 "≤~" and "dark-fleet-capable" undefined; the STATUS section pointer leads nowhere) | The reference is "frozen at the first qualifying read", but the vintage rule says the read-back wins on a vendor that revises upward. A revised reference flips day 2 from MET to NOT MET depending on which rule wins. |
| GATE-OSPREY-001 | Only the Kpler branch of (b). (a), (c) and the suspension branch are events | BASIS-UNNAMED (Kpler series, metric, unit, size of "drop", baseline, window, vintage, tie; "sessions" undefined) | "Kpler-confirmed liftings drop" has no number, baseline or window, so no data path can be graded. |
| GATE-NEXUS-SEAT-01 | No | NOT GRADED (count of Will's decisions whose proximate input was a NEXUS product; judgment, no published series) | — |
| GATE-OP-SCALE-01 | No | NOT GRADED (count of closed positions in the agent-proposed book; internal record, no published series) | — |
| GATE-BRENT-COT-35B | Yes | BASIS-UNNAMED (Leg B only: the precision or rounding of the computed OI-share before comparing to 4.909) | A narrow gap; every other element is named. An OI-share of 4.90921 % is NOT-SPENT unrounded, SPENT rounded to 3 decimals and NOT-SPENT rounded to 2. |
| GATE-FERT-G5 | Yes | BASIS-UNNAMED (vintage; reset or re-fire; whether a print is dated by article date or data week) | The letter never says whether a later re-cross of $1,000 is a new fire. The owner's own note says "fired once" and leaves it there. |

**Count:** 9 gates in scope, 2 not graded. **No in-scope gate is BASIS-NAMED as a whole.** The nearest are GATE-BRENT-COT-35B (one narrow rounding gap) and GATE-LIQ-079's ARM leg (fully named on its own). No gate earns OPERATOR-MISMATCH. GATE-FERT-G5 meets the mismatch condition on the face of its 8/17 packet, but the cell explicitly disclaims that figure (see that section).

---

## 1. GATE-HY-REKILL

**Letter:** condition cell `LETTERS_A.md:11` plus the whole file `AGENTS/LIQUID/workbook/KILL_MEMO_HY_OAS_260.md` (no section named; read lines 1–239). The canonical letter is at `KILL_MEMO_HY_OAS_260.md:37`. Grader conventions are at :44–50.

**Scope:** IN SCOPE. FRED `BAMLH0A0HYM2`.

### 1.1 Observations and elements
The grade reads 2 observations: two consecutive first-published prints of `BAMLH0A0HYM2`. Every later published print can reset the count.

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED | "HY OAS (FRED BAMLH0A0HYM2 …)" `KILL_MEMO:37` |
| (b) unit | NAMED | "bp = published percent × 100" `KILL_MEMO:37` |
| (c) vintage | NAMED | "each observation taken AS FIRST PUBLISHED"; retrieval path "ALFRED `series/observations` … `output_type=4`" `KILL_MEMO:49` |
| (d) operator, precision, tie | NAMED | "strictly < 260.0 bp" :37; "it publishes to 0.01 percent, i.e. whole bp after ×100, so no rounding rule is needed" :46. A print of exactly 260 does not count (drill row :238 says the same). |
| (e) consecutiveness | **UNNAMED in part** | "non-publication days — weekend, holiday, or a missing/NA print — do not break consecutiveness" :37. "Holiday" is not tied to any calendar, and nothing says what a value-bearing row dated on a holiday is. |
| (f) reset | NAMED | "any published observation ≥ 260.0 bp resets the count to zero" :37; after a fire "the gate is TERMINAL" :47 |

### 1.2 Blind grade attempt
- **On the boundary:** 260 [day 1], 259 [day 2] → NOT FIRED (260 is not < 260.0). 259, 259 on two consecutive publication days → FIRED.
- **Just inside:** 259, 259 → FIRED. **Just outside:** 259, 260 → NOT FIRED; the count resets.
- **Two readers, same data (holiday row).** The same file records that FRED carries rows dated on holidays: "the 11/26 row is the holiday carry, not an observation" (`KILL_MEMO:225`) and "November 11-dated row 330 not an observation (D:L342)" (`KILL_MEMO:227`). The only written rule for such rows belongs to a different rung (>320): "ICE non-session rows (NYSE holidays + SIFMA full-close days) bridge: they neither count nor reset" (`KILL_MEMO:60`). The kill letter at :37 does not adopt it.
  - Path A: 259 [Tue 11/10], 258 [Wed 11/11, a SIFMA full-close day, row published], 262 [Thu 11/12]. A literal reader ("published observation") counts 11/11 and says FIRED on 11/11. A calendar reader skips 11/11; then 262 resets, so NOT FIRED.
  - Path B: 259, 262 [holiday row], 258. The literal reader resets on the holiday row → NOT FIRED. The calendar reader sees 259 then 258 → FIRED.
  - A carried holiday row repeats the prior close, so the literal reader can also fire one day early on a duplicated value.
- **Stale pointer:** the cell says "the canonical letter is definition_surface (KILL_MEMO_HY_OAS_260.md:47, verbatim)" (`LETTERS_A.md:11`). Line 47 is grader convention 4; the letter is at line 37. The heading at :35 makes it findable.
- **Outside the grade:** "Source check: confirm HY OAS print from at least 2 sources" (:185) is a precondition for action, not for the grade. Convention 3 (:46) says a second source "may VERIFY a print but is never the graded observation", so the grade itself is unaffected.

### 1.3 Revisable series
Handled. The ICE index on FRED is graded as first published, with a named retrieval path (ALFRED `output_type=4`) and a dated control test (:49). The threshold is a fixed level, not a formula on a restated quantity.

### 1.4 Actionable life
Not applicable: there is no window, and the gate is a one-shot terminal count. The lag is T+1 (:45), so the second observation is actionable one session after it publishes.

### 1.5 Verdict
**BASIS-UNNAMED (e: which holiday calendar applies, and whether a FRED row dated on a holiday is a published observation).**

---

## 2. GATE-LIQ-069

**Letter:** cell `LETTERS_A.md:21` plus `AGENTS/LIQUID/workbook/KB.tsv:70` (row KB-LIQ-069): field 5 (Fact) and field 13 (Notes), read whole.

**Scope:** IN SCOPE for L1 (FRED BB and CCC OAS), L2 (DTCC CoreWeave CDS prints) and L4 (equity closes plus FRED HY). **Event legs:** L3, AI-infra new-issue concessions ("source named at grade (UNGRADED absent a named primary)", `LETTERS_A.md:21`), and L5, ORCL agency rating actions.

### 2.1 Observations and elements
- **L1: 3 observations.** 1 BB print and 2 CCC prints, with the BB and CCC latest dates required to match.
- **L2: 1 DTCC print** against frozen anchor lines. The cell still says "2 quotes, vendor named at grade (UNGRADED absent a named source)" (`LETTERS_A.md:21`), which is stale against the owner letter.
- **L4: 10 observations needed for any grade.** That is 2 closes × 4 names plus 2 HY prints. The cell says "2–10 obs".

| Element | L1 | L2 | L4 |
|---|---|---|---|
| (a) series | NAMED: `BAMLH0A1HYBB`, `BAMLH0A3HYC` | NAMED in concept: "DTCC-disseminated CoreWeave standard 5Y CDS prints (500bp cpn + upfront)" (KB:70 f5) | HY NAMED (`BAMLH0A0HYM2`). **Equity closes UNNAMED as to publisher:** the cell says "official closes"; the KB says "raw unadjusted close (as published, 2dp $)" and admits "Whether a vendor half-cent matches an official exchange close is unchecked" (KB:70 f13). |
| (b) unit and conversion | NAMED: "round(pct x100)" to whole bp (KB:70 f13) | **UNNAMED in part:** "converted by the ISDA standard model on the cash-net-of-accrued reading" (f5). The discount curve is not the ISDA curve ("a Treasury proxy discount curve was used", f5 limit 2). No recovery rate is stated anywhere I read. The working grade uses `crwv_cds_grade.py`, which reads "LOW 7.1-8.3bp" against the ISDA engine (f5, L510). | NAMED: "Compare the UNROUNDED ratio" (f13) |
| (c) vintage | NAMED: as first published (cell; f13) | NAMED, with the sign ambiguity carried in both line sets (f5) | NAMED for HY. For equities, "as published" (WQ-603, f13), with the publisher unnamed. |
| (d) operator and tie | NAMED: "> 220bp STRICT"; "<= 15bp INCLUSIVE" (f13) | NAMED: ">697bp", ">737bp", plus negative-sign lines. **The exclusion is UNNAMED:** "no single print within ~1.5pt upfront of par (MDS within ~35bp of 500) is graded alone" (f5) has a "~" and no rule for "alone". | NAMED: "<= -15% INCLUSIVE"; "HY change >= +5bp INCLUSIVE" (f13) |
| (e) consecutiveness | NAMED: "t-5 is CCC's OWN 5th-prior PUBLISHED observation"; the holiday-row question from §1 applies here too | N/A (single print) | NAMED: "the PREVIOUS session is fixed by the NYSE calendar" (f13) |
| (f) reset | NAMED: "no latch … a SECOND L1 fire requires an intervening published obs where L1 is not met"; "the gate counts each LEG once per registration" (f13) | as L1 | NAMED: "session-scoped, no latch" (f13) |

### 2.2 Blind grade attempt
- **L1 boundary:** BB 2.20 % → 220 bp, so NOT met (strict). BB 2.21 % with CCC 10.50 % → 10.65 % over 5 observations (+15 bp) → met (inclusive). +16 bp → not met. Mechanical.
- **L4, two readers (completeness):** CRWV 20.00 → 16.00 (−20 %), HY +6 bp, IREN/APLD/NBIS closes present on both dates except NBIS, which is halted with no close on the session.
  - Cell reader: "ANY ONE NAME of (CRWV,IREN,APLD,NBIS) … trips L4" (`LETTERS_A.md:21`) → **FIRED**.
  - Owner-letter reader: "HY and EVERY cohort name must have observations on both dates, else L4 is UNGRADEABLE" (KB:70 f13) → **UNGRADEABLE**.
  - A halt is most likely on exactly the day the leg exists to catch.
- **L4 boundary (publisher):** previous close 20.00, session close 17.00 → −15.000 % → MET (inclusive). If a vendor stores 17.005, the change is −14.975 % → NOT MET. "Official close" and "as published" point at different publishers, and the letter does not choose between them.
- **L2 boundary (implementation):** suppose a print whose ISDA-engine spread is 700 bp. `crwv_cds_grade.py` reads about 7–8 bp lower, so about 692 bp. Against clause A (>697) the ISDA reader says FIRED and the script reader says NOT FIRED. On the negative-sign line (>520) both fire; under the both-signs rule, the first reader says FIRED and the second says NOT FIRED.
- **L5 (event leg; recorded because the two texts conflict):** the cell says "R1 = 2nd agency to IG floor OR any agency to HY" (`LETTERS_A.md:21`). The owner letter says "(5) single-agency ORCL cut to Baa3/BBB-" (KB:70 f5) and counts "The 7/9 S&P BBB- fire" (f13). A first agency's cut to the IG floor fires L5 under the KB and does not fire it under the cell.

### 2.3 Revisable series
FRED legs: handled (first published). DTCC: the sign of the 7/06 anchor is "INFERRED, not observed" (f5), and the letter carries both readings explicitly. Equities: the vintage is named ("as published") but the publisher is not.

### 2.4 Actionable life
Not applicable: there is no window on any leg. "TWO fired" has no time window; legs count once per registration (f13).

### 2.5 Verdict
**BASIS-UNNAMED (L2: conversion implementation, discount curve and recovery rate; L2 "~1.5pt / ~35bp" par exclusion; L4: publisher of the close; L4: completeness rule contradicts "any one name"; cell's L2 observation count and L5 text diverge from the owner letter).**

---

## 3. GATE-LIQ-072

**Letter:** cell `LETTERS_A.md:31` plus `AGENTS/LIQUID/workbook/KB.tsv:73` (KB-LIQ-072), fields 5 and 13, read whole.

**Scope:** IN SCOPE for "IG OAS >94 OR HY−IG basis <180bp". **Event legs:** "3rd/4th similar IG issuer at BB-like spreads"; "different-sponsor 144A same gap" (both "UNGRADED absent" a named source); "SpaceX gap fails to compress 4-6wk". For the last, the owner letter says "CANNOT-FIRE" (KB:73 f13), but the cell still lists it as live with "(pricing-date pinning owed)". It can no longer become true.

### 3.1 Observations and elements
IG half: 1 observation. Basis half: 2 observations (an HY print and an IG print on the same date). The cell lists only the IG observation: "Observations: IG OAS (FRED BAMLC0A0CM, bp = pct ×100) >94 = 1 obs" (`LETTERS_A.md:31`).

| Element | IG half | Basis half |
|---|---|---|
| (a) series | NAMED: `BAMLC0A0CM` | **UNNAMED for HY.** No HY series ID appears anywhere in the letter. The only HY arithmetic shown is "(HY 260 - IG 79)" (KB:73 f13). |
| (b) unit | NAMED: bp = pct ×100 | **UNNAMED for HY** (implied, not stated) |
| (c) vintage | NAMED: first published | NAMED: first published (cell) |
| (d) operator and rounding | NAMED: strict ">"; whole bp | Operator NAMED (strict "<"). **Rounding order UNNAMED** for a computed difference. |
| (e) date pairing | N/A | **UNNAMED:** nothing says HY and IG must share the same observation date |
| (f) reset | **UNNAMED:** re-fire behaviour not stated | **UNNAMED** |

### 3.2 Blind grade attempt
- **IG on the boundary:** 0.94 % → 94 → NOT FIRED. 0.95 % → 95 → FIRED. 0.93 % → NOT FIRED. Mechanical.
- **Basis on the boundary, two readers:** HY 2.59 %, IG 0.79 % on the same date gives a true basis of 180 bp → NOT FIRED (strict <).
  - Reader 1 converts each series first: 2.59 × 100 − 0.79 × 100 = 180.0 → NOT FIRED.
  - Reader 2 subtracts in percent first: (2.59 − 0.79) × 100 = 179.99999999999997 → FIRED.
  - I checked both in Python. The owner documented the same float trap for GATE-LIQ-069 ("2.20x100 = 220.00000000000003 would FALSE-FIRE", KB:70 f13) but stated no rounding rule for this gate.
- **"breaks >94bp"** (KB:73 f5): if "breaks" means a crossing from at or below 94, then an IG series already above 94 at the first read never "breaks". Under the level reading it fires on the first read above 94. The cell's ">94" favours the level reading.

### 3.3 Revisable series
Handled for vintage (first published).

### 3.4 Actionable life
Not applicable: single observation, no window.

### 3.5 Verdict
**BASIS-UNNAMED (basis half: HY series ID and unit, rounding order, same-date pairing, observation count missing from the cell; both halves: reset).**

---

## 4. GATE-LIQ-076

**Letter:** cell `LETTERS_A.md:41` plus the whole file `AGENTS/LIQUID/workbook/DEALER_POSITIONING_NEXUS_WATCH.md` (lines 1–253). The pointer's "(KB-LIQ-076)" names no section of the file. The operative basis is the table at :54–56, the window at :59 and the reset at :60.

**Scope:** IN SCOPE (CFTC TFF, NY Fed Primary Dealer statistics, MOVE, VIX).

### 4.1 Observations and elements
- **W1:** level = 1 weekly net (long and short fields); cover = 2 weekly nets.
- **W2:** G10 = 1 weekly print; G5L10 = 2 consecutive weekly prints.
- **W3:** 2 closes (MOVE and VIX) on the same session.
- **Conjunction:** any 2 legs inside the window, so 2 to 6 observations.
- **Reset:** every leg over 10 business days.

| Element | W1 | W2 | W3 |
|---|---|---|---|
| (a) series | NAMED: "market `SOFR-3M - CHICAGO MERCANTILE EXCHANGE` … Net = Lev_Money Long − Lev_Money Short" (:54) | NAMED: "`PDPOSCSBND-G10` … `PDPOSCSBND-G5L10`", series break SBN2024 (:55) | NAMED: MOVE "producer of record = VIOLET's recorded close (investing.com history is VIOLET's primary)"; VIX "Cboe VIX daily close" (:56). The producer of record is a fleet-internal record, not a published series a stranger can pull. The cell still says "(vendor named at grade)". |
| (b) unit | NAMED: contracts | NAMED: $ millions | NAMED: index points, 2 decimals |
| (c) vintage | NAMED: first published, both weeks of a cover (:27) | NAMED (:27) | NAMED (:27) |
| (d) operator and tie | NAMED: "≤ −2,950,000 … exactly −2,950,000 MEETS"; cover "> +300,000 (exactly 300,000 does NOT)" (:54) | NAMED: strict (:55) | NAMED: "exactly 85.00 or 20.00 does NOT meet"; witness rule ">1.00 point" (:56) |
| (e) consecutiveness | N/A | **UNNAMED in part:** "two consecutive weekly as-of dates" says nothing about a skipped publication week | N/A (same session) |
| (f) reset | **UNNAMED in part** (applies to all legs): "10 consecutive business days with no leg met" (:60) names no business-day calendar, and does not say on which days a weekly leg counts as "met". | as W1 | as W1 |
| Window | **UNNAMED in part:** "14 calendar days, anchored at the latest observation date of any leg" (:59) does not say whether the endpoint 14 days back is inside the window, or which date a two-week W2 hit carries. | | |

### 4.2 Blind grade attempt
- **W1 boundary:** net −2,950,000 → MET. −2,949,999 → not met. Weekly change +300,000 → not met; +300,001 → met. Mechanical.
- **W3 boundary:** MOVE 85.00, VIX 19.99 → not met. MOVE 85.01, VIX 19.99 → met, but only on VIOLET's figure, because the witness may grade only beyond 1.00 point. A stranger without VIOLET's record grades UNGRADEABLE.
- **Window endpoint, two readers:** W1 met as-of Tue 10/06; W3 met Tue 10/20 (14 days later), with 10/20 the latest observation.
  - Reader 1 (window = [anchor − 14, anchor]) → both inside → conjunction MET.
  - Reader 2 (14 calendar days = 10/07 to 10/20 inclusive) → W1 outside → NOT MET.
- **Dating of a two-week W2 hit, two readers:** G5L10 at −801 as-of Wed D and −805 as-of Wed D+7. The second print publishes about D+15 (":55 ~8-day lag").
  - Reader 1 dates the hit D+7 → inside the window on D+15 → can pair.
  - Reader 2 dates the hit at the start of the run (D) → outside the window on the first day the run is knowable → cannot pair live.
- **Reset, two readers:** W1 met as-of Tue 10/06, published Fri 10/09, and no other leg met afterwards.
  - Reader 1 (a weekly hit occupies only its as-of date) counts 10 business days from 10/07 and re-arms around 10/20. It is also unclear whether 10/12, a Federal Reserve holiday with NYSE open, counts as a business day.
  - Reader 2 (the hit stays "met" until the next print supersedes it) starts counting from 10/13 or later.
- **Cell vs surface (minor):** the cell's vintage clause still mentions "the running-record referent it is compared to" (`LETTERS_A.md:41`). The surface says "'Record' is NOT a live referent … grades nothing" (:58). The frozen −2,950,000 governs either way.

### 4.3 Revisable series
Handled. The letter fixes first-published for every leg and states that publisher revision behaviour is untested (:27).

### 4.4 Actionable life
Window = 14 calendar days. Formula: window − publication lag − minimum run length − 1 tradable session.

| Leg hit | Lag (letter) | Run | Actionable life | Fraction of 14 |
|---|---|---|---|---|
| W1 (as-of Tue, file Fri ~15:30 ET; :197, :249) | 3 days | 0 | 14 − 3 − 0 − 1 = 10 days (a Friday-afternoon release pushes the first tradable session to Monday, about 9 days in practice) | 71 % (about 64 %) |
| W2 G10 (as-of Wed, "~8-day lag", :55) | ~8 days | 0 | 14 − 8 − 0 − 1 = 5 days | 36 % |
| W2 G5L10, hit dated at the 2nd as-of date | ~8 days | 0 after dating | 14 − 8 − 0 − 1 = 5 days | 36 % |
| W2 G5L10, hit dated at the 1st as-of date | ~8 days | 7 days | 14 − 8 − 7 − 1 = **−2 days → 0** | **0 %; the branch can never pair live** |
| W3 (daily close) | ~1 day (`^MOVE` "T+1 on this feed", :190) | 0 | 14 − 1 − 0 − 1 = 12 days | 86 % |

The "~8-day" lag is approximate in the letter, so the W2 figures are approximate too.

### 4.5 Verdict
**BASIS-UNNAMED (window endpoint inclusivity; date carried by a two-week W2 hit; what "met" means on a business day for a weekly leg; business-day calendar for the 10-day reset; a skipped W2 week; W3's producer of record is an internal record).**

---

## 5. GATE-LIQ-079

**Letter:** cell `LETTERS_A.md:51` plus the whole file `AGENTS/LIQUID/workbook/FUNDING_SEIZURE_GATE_SCOPED.md` (lines 1–161). **Pointer followed (recorded as required):** the cell defines "non-calendar" by `AGENTS/LIQUID/workbook/GATE079_CALENDAR_EXCLUDED.tsv`; I read its header and the rows for 2026-09-28 through 2027-02-02.

**Scope:** IN SCOPE for ARM and for FIRE legs 2, 3 and 4 (NY Fed reference rates, IORB, RPONTTLD). **Judgment leg:** FIRE leg 1, "Archetype = funding-origin (discriminator above; NOT deposit-run, NOT shock)" (:35). FIRE therefore always needs an owner call.

### 5.1 Observations and elements
- **ARM: 4 observations.** SOFR99 and IORB on each of 2 days.
- **FIRE on an armed day:** acute (2 observations), 3a′ (EFFR and IORB at t and at t−10, so 4), 3b (2), 4a′ (2), 4b (1).

| Element | ARM | FIRE legs 3 and 4 |
|---|---|---|
| (a) series | NAMED: SOFR99, IORB (FRED; :44) | 3a′ EFFR, IORB NAMED. **3b "EFFR 75th percentile" and 4a′ "SOFR … 1st percentile": no series IDs.** 4b `RPONTTLD` NAMED (:40). |
| (b) unit | NAMED: percent, 2 decimals → bp (:48) | 4b "$10B" NAMED. The bp conversion is not restated for legs 3 and 4. |
| (c) vintage | NAMED: first published (:44) | NAMED: "values as first published (WQ-162)" (:40) |
| (d) operator, rounding, tie | NAMED: "subtract, ×100, ROUND to a whole bp, THEN compare … Tie: exactly +30bp ARMS (≥)" (:48) | **UNNAMED in part:** "ties inclusive" (:40), but 3b is written "EFFR 75th percentile > IORB" (strict). No rounding order for 3a′ or 4a′. |
| (e) consecutiveness | NAMED: "consecutive SOFR publication days. A calendar-excluded day … BREAKS the run" (:49) | 3a′ "rises by ≥ +3bp over 10 SOFR publication days" (:40) does not define its endpoints: t vs t−10 or t vs t−9, and endpoint change vs largest rise inside the window. |
| (f) reset | NAMED: "DISARMS on the first non-calendar publication day with SOFR99−IORB < +30bp" (:50) | Graded "only on non-calendar ARMED days" (:40); no fire latch is stated |

### 5.2 Blind grade attempt
- **ARM boundary:** SOFR99 − IORB = 3.00 − 2.70 → 30 bp after rounding → qualifies (≥). 29 bp → does not. Two qualifying non-excluded consecutive publication days → ARMED. The second qualifying day on a calendar-excluded date → the run breaks. Mechanical; the ARM leg alone is gradeable by a stranger.
- **4a′, two readers:** SOFR99 3.50, SOFR1 3.20 → spread exactly 30 bp → MET (≥, ties inclusive). An implementer who carries over no rounding step computes (3.50 − 3.20) × 100 = 29.999… → NOT MET. My Python check found 72 such pairs in the range 3.20–4.59. The owner's own text proves the trap and fixes it for ARM only: "unrounded, 118 plausible pairs (e.g. 3.00 − 2.70) compute 29.999…bp and MISS an exact +30" (:48).
- **3b, two readers:** EFFR 75th percentile 3.90, IORB 3.90 on an armed day.
  - Reader 1 applies the global "ties inclusive" → MET.
  - Reader 2 applies the written ">" → NOT MET.
- **3a′, two readers:** EFFR − IORB = −8 on day t−10, −6 on day t−9, and −5 on day t.
  - Endpoint reader (t vs t−10): +3 → MET.
  - Reader counting 10 days inclusive (t vs t−9): +1 → NOT MET.
  - Then take −8 on t−10, −4 on t−5 and −6 on t: the endpoint reader gets +2 (NOT MET); a "rises by" reader using the window's largest rise gets +4 (MET).
  - With IORB at 3.90, my Python check also found 8 EFFR pairs that are a true +3 but compute below 3 without rounding.

### 5.3 Revisable series
Handled. NY Fed rates are taken as first published (:40, :44).

### 5.4 Actionable life
Not applicable: ARM is a 2-day persistence with no outer window. The reference rates publish the next business morning.

### 5.5 Verdict
**BASIS-UNNAMED (FIRE legs only: rounding order for 3a′ and 4a′; 3b's ">" conflicts with "ties inclusive"; endpoints of 3a′; series IDs for the EFFR 75th and SOFR 1st percentiles). The ARM leg on its own is BASIS-NAMED. FIRE leg 1 is judgment by design.**

---

## 6. GATE-FALCON-001

**Letter:** cell `LETTERS_A.md:61` plus four declared surfaces:
- `AGENTS/FALCON/domain/FRESH_LEG_BASELINE.md` (read whole, lines 1–144; the letter is at :41–65);
- `AGENTS/FALCON/reports/2026-07-21_babelmandeb-SIG-003-adjudication.md` (whole);
- `AGENTS/FALCON/reports/2026-08-10_gate-falcon-001-leg2-tankermap-likeforlike-adjudication.md` (whole);
- `AGENTS/FALCON/STATUS.md §GATE-FALCON-001`. **This section does not exist.** A heading search of STATUS.md found no such heading; the only match is a state-table row (line 18). I did not read that row; the search printed its first 160 characters ("LIVE. 12/1 touch: …"). The pointer is dead, and FRESH_LEG_BASELINE.md:43 says that file is "the ONE owner-side canonical home".

**Scope:** IN SCOPE for leg 2's magnitude half (TankerMap Bab tanker 7-day totals) and leg 3 (dark-fleet tracker weekly Yanbu prints). Leg 3 is "FIRED 2026-08-15" and "cannot re-fire" (:63, :110), so it can no longer become true.
**Event and judgment legs:**
- leg 1 (FIRED 7/23);
- leg 2's attribution test: "Attribution otherwise stays owner judgment" (:53);
- the "FRESH" qualifier;
- the Yanbu/Petroline exclusion.

### 6.1 Observations and elements (leg 2)
- **Day 1: 2 observations** (current 7-day total and reference 7-day total).
- **Day 2: 1 observation** (current total, against the frozen reference).
- **Plus:** read-backs, and the floor check on the reference.

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED (vendor and object): "TankerMap 7-day Bab tanker total … TankerMap like-for-like only" (:48–49). The page path appears in leg-state blocks (:76). |
| (b) unit | NAMED: integer tanker counts; "compare in integers, `100 × current ≤ 65 × reference`" (:57) |
| (c) vintage | **CONFLICT:** "frozen at the first qualifying read; the second read is graded against the same frozen reference" (:50) vs "on the vendor's CURRENT vintage at the grading read; when a live read and a read-back differ, the read-back wins" (:56) |
| (d) operator and tie | NAMED: inclusive; integer form; printed "−35% ⇒ MET" convention (:57) |
| (e) consecutiveness | NAMED: "two consecutive UTC print-days"; missed read is "UNKNOWN, not a reset", with completion by read-back (:51, :55) |
| (f) reset | NAMED: "Any non-qualifying read before the second qualifying read resets the run" (:51) |
| Exclusion | **UNNAMED:** "a Yanbu/Petroline halt or slowdown" (:53) gives no size for "slowdown", no source and no window. |
| Leg 3 | **UNNAMED (moot):** "≤~3.0 mb/d total or ≤~2.55 mb/d crude" (:61) puts a "~" on the threshold, and "dark-fleet-capable" trackers (:63) are never listed |

### 6.2 Blind grade attempt (leg 2 magnitude)
- **On the boundary:** reference 40, current 26 → 2,600 ≤ 2,600 → qualifies. Current 27 → 2,700 > 2,600 → does not. Reference 20 → UNGRADEABLE (floor 21).
- **Two readers (vintage of the reference):** day 1 live read: reference 40, current 26 → 2,600 ≤ 2,600 → qualifies; the reference freezes at 40. Day 2: current 27; the read-back now shows that same reference week revised up to 42.
  - Reader 1 ("frozen at the first qualifying read", :50) → 2,700 > 65 × 40 = 2,600 → does not qualify → run resets → **NOT MET**.
  - Reader 2 ("the read-back wins", :56) → 2,700 ≤ 65 × 42 = 2,730 → second qualifying day → **magnitude MET**.
  - The letter expects revisions of this kind: the vendor revises recent days upward ("10/07's total read 72 → 76 across vintages", :56).
- **Even with the magnitude MET, a stranger cannot reach FIRED.** Attribution is owner judgment (:53), and the exclusion's "slowdown" has no number. A 30 % fall in Yanbu loadings in the same week is a "slowdown" to one reader and not to another; the leg flips between FIRED and NOT enforcement-attributable.

### 6.3 Revisable series
Partly handled. The threshold is a formula (`100 × current ≤ 65 × reference`) with a dated revision illustration (:56). But the frozen-reference clause and the read-back clause give different answers when the reference itself is revised.

### 6.4 Actionable life
Not applicable: no outer window. Grading waits for a completed UTC day.

### 6.5 Verdict
**BASIS-UNNAMED (leg 2: frozen reference vs current-vintage read-back; exclusion "slowdown" has no number; attribution is judgment by design; leg 3: "≤~" threshold and unnamed "dark-fleet-capable" trackers, moot since it fired; dead STATUS section pointer).**

---

## 7. GATE-OSPREY-001

**Letter:** cell `LETTERS_A.md:71` plus `AGENTS/OSPREY/domain/energy-strikes/CPC_HALT_2026-07-21.md` §7 only (lines 60–88).

**Scope:** IN SCOPE only for the Kpler branch of (b). **Event legs:**
- (a) "SPM buoy STRUCTURAL damage confirmed by assessment";
- (c) "Tengiz force majeure declared";
- (b) branch 1, "loading suspension ≥5 sessions", the duration of an operator event.

(b) is "FIRED 7/24, branch-1", and "resumption does NOT un-fire (b)".

### 7.1 Observations and elements (Kpler branch)
The observation count cannot be computed: the letter names no baseline or window.

| Element | Status |
|---|---|
| (a) series | **UNNAMED:** "Kpler-confirmed liftings drop" names a vendor, not a series or metric (daily or weekly, cargoes or barrels, CPC Blend terminal liftings) |
| (b) unit | **UNNAMED** |
| (c) vintage | **UNNAMED** (vessel-tracking liftings are a series vendors restate) |
| (d) operator, size, tie | **UNNAMED:** "drop" has no size |
| (e) window and consecutiveness | **UNNAMED** |
| (f) reset | NAMED for (b) as a whole: "resumption does NOT un-fire (b)" |

### 7.2 Blind grade attempt
Kpler shows CPC liftings of 1.20 mb/d in week 1 and 1.10 mb/d in week 2 (−8 %). One reader says "drop" → FIRED; another wants a material collapse → NOT FIRED. **CANNOT GRADE** on the letter.

On the event branch, "≥5 sessions" is undefined. §7 counts calendar days from a start date: "DAY 3-of-5 (day 1 = 7/20 re-halt per GATES row basis)" (CPC:62) and "the GATES row pins day 1 = the 7/20 re-halt" (CPC:86). The current cell carries no day-1 pin, so that basis has dropped out of the letter. A halt starting on a Friday reaches 5 calendar days on Tuesday but 5 trading sessions only on Thursday.

### 7.3 Revisable series
Not handled: a bare concept with no number and no vintage rule.

### 7.4 Actionable life
Cannot be computed: no window or run length.

### 7.5 Verdict
**BASIS-UNNAMED (Kpler branch: series and metric, unit, vintage, size of "drop", baseline and window, tie; event branch: "sessions" undefined and the day-1 pin dropped from the cell). (a) and (c) are events and not graded.**

---

## 8. GATE-NEXUS-SEAT-01
**Scope: NOT GRADED.** The condition is "count Will's decisions 2026-08-08→10-07 whose PROXIMATE input was a NEXUS product" (`LETTERS_A.md:81`). That is a judgment count over internal decisions, with no published series. I keyword-scanned the definition surface (`FORUM/2026-08-07_system-review/08_dissent/02_NEXUS_the-layer-that-cannot-name-its-decision.md`) for series-keyed terms. It mentions a CFTC file only as an example of past work (:35), not as a leg.

**Verdict: NOT GRADED (judgment count of operator decisions; no published series).**

## 9. GATE-OP-SCALE-01
**Scope: NOT GRADED.** The condition is "by 2026-11-07 the agent-proposed book shows N ≥10 CLOSED positions" (`LETTERS_A.md:91`). That is a count over the operation's own trading record, not a published series. A keyword scan of `FORUM/2026-08-07_system-review/08_dissent/05_TERRY_capitals-case.md` found dollar P&L figures for internal positions only. For the record, the letter's operator is "≥10" and its date is fixed.

**Verdict: NOT GRADED (internal book record; no published series).**

---

## 10. GATE-BRENT-COT-35B

**Letter:** cell `LETTERS_A.md:101` plus `AGENTS/BRENT/workbook/REGISTRY.tsv:157` (row COT-FUEL-35B, all fields; header at :112) plus `AGENTS/BRENT/setups/2026-08-14_COT-friday-card-incumbent-final-grade-then-35b-register.md` (whole).

**Scope:** IN SCOPE (CFTC disaggregated futures-only).

### 10.1 Observations and elements
2 observations per weekly print (field 15 and field 8 of one row), plus an in-row report_date check. The constants (base 122,904.5, median_unit 9,160, 4.909 %) are frozen.

| Element | Leg A | Leg B |
|---|---|---|
| (a) series | NAMED: "M_Money_Positions_Short_All (field 15)"; "f_disagg.txt … 'WTI-PHYSICAL - NEW YORK MERCANTILE EXCHANGE' code 067651" (cell) | NAMED: "÷ Open_Interest_All (field 8) × 100"; "the futures+options file gives a different share — never use it" (cell) |
| (b) unit | NAMED: contracts | NAMED: percent |
| (c) vintage | NAMED: "Resolving vintage = FIRST PRINT carrying the as-of report_date" (cell) | NAMED |
| (d) operator and tie | NAMED and exhaustive: "<=109,164 SPENT \| 109,165-118,325 NO-VERDICT … \| >=118,326 NOT-SPENT" (cell) | Operator NAMED ("<=4.909%"). **Precision of the computed ratio UNNAMED:** 4.909 is itself a rounded value ("4.9086% → 4.909", REGISTRY:157 f18), and the letter does not say whether the live ratio is rounded before comparison. |
| (e) consecutiveness | N/A: each print graded alone | N/A |
| (f) reset | NAMED: "REVERT: re-read every print, never a latch" (cell) | NAMED |

### 10.2 Blind grade attempt
- **Leg A boundary:** 109,164 → SPENT. 109,165 → NO-VERDICT. 118,325 → NO-VERDICT. 118,326 → NOT-SPENT. Mechanical.
- **Leg B, two or three readers:** shorts 93,275, OI 1,900,000 → 4.90921 % (Python).
  - Compared unrounded with 4.909 → NOT-SPENT.
  - Rounded to 3 decimals (4.909) → SPENT.
  - Rounded to 2 decimals (4.91) → NOT-SPENT.

  If Leg A reads SPENT the same week, the joint verdict is SPENT for one reader and NO-VERDICT for the others.
- **Superseded displays inside the surface:** the 8/14 card still shows "Trailing-8wk median base … 122,904" (card:73) and "Leg-A `SPENT` bar | shorts ≤ 113,745" (card:75). The cell resolves both: "carry the .5", and "113,745 is its CENTRE, not a boundary". A stranger who reads the cell first grades correctly; one who reads the card alone would grade 111,000 as SPENT, not NO-VERDICT.

### 10.3 Revisable series
Handled. CFTC corrections are covered by the first-print rule (cell) plus a re-issue watch (REGISTRY:157 f18). The levels are given as formulas with a dated derivation (base − 1.0 × median_unit; deadband ± 0.5).

### 10.4 Actionable life
Not applicable: a single weekly print with no window. The file publishes Friday for a Tuesday as-of date.

### 10.5 Verdict
**BASIS-UNNAMED (Leg B: precision or rounding of the computed OI-share before comparing to 4.909).** This is the narrowest finding in the set; every other element is named.

---

## 11. GATE-FERT-G5

**Letter:** cell `LETTERS_A.md:111` plus `AGENTS/FERT/workbook/TRIGGERS.tsv:8` (row T4, all fields) plus `PROME/inbox/processed/2026-08-17_from-FERT_gate-proposals-base-rated-plus-three-asks.md` (whole).

**Scope:** IN SCOPE (DTN weekly retail prices).

### 11.1 Observations and elements
2 observations per weekly article (DAP and MAP); either one can fire.

| Element | Status | Evidence |
|---|---|---|
| (a) series | NAMED: "DTN Progressive Farmer weekly retail $/ton"; "DTN US national average retail, as printed in the weekly article" (cell) |
| (b) unit | NAMED: "$/ton" as printed. Nothing needs converting. |
| (c) vintage | **UNNAMED:** nothing says whether a later article that restates a prior week's average changes the grade. Whether DTN does restate is not established in the letter. |
| (d) operator and tie | NAMED: "strictly > $1,000/ton at DTN's whole-dollar precision — a $1,000 print does NOT fire" (cell) |
| (e) dating | **UNNAMED:** a print can be dated by its article date or by its data week. The T4 notes show both: "DTN 11/25 first-party (data wk Nov 16-20 …)" (TRIGGERS:8 f7). |
| (f) reset | **UNNAMED:** re-fire behaviour is never stated. The owner note reads "(post-fire hold read; the gate letter is unchanged and fired once)" (TRIGGERS:8 f7), which records a fire but no rule. |

### 11.2 Blind grade attempt
- **On the boundary:** MAP $1,000 → NOT FIRED. $1,001 → FIRED. $999 → NOT FIRED. Mechanical.
- **Two readers (reset):** MAP $1,004, then $998, then $1,002.
  - Reader 1 (one-shot) → one fire only.
  - Reader 2 (level gate, no latch) → a second fire, a second same-wake adjudication and a second packet to PROME.

  The consequence cell ("FIRE = FERT adjudication at the letter same-wake + packet to PROME routing CARL") does not resolve it.
- **Base rate (operator check):** the packet labels "Pink Sheet DAP $781.3/mt = **93rd pct** … (only 7.1% of months ≥$780/mt)" as the base rate (packet:40). That is a different instrument, unit and cadence, with a "≥" operator. The cell expressly reclassifies it: "Registration CONTEXT, not this gate's base rate (different instrument, unit, cadence and operator) … No base rate on the letter's own instrument exists." Because the letter itself disclaims the figure, I do not return OPERATOR-MISMATCH. The gate simply has no base rate on its own operator.

### 11.3 Revisable series
Not addressed: the letter carries a bare $1,000 with no vintage rule. That matters only if DTN restates, which neither the letter nor I established.

### 11.4 Actionable life
Not applicable: a single weekly print with no window.

### 11.5 Verdict
**BASIS-UNNAMED (vintage; reset or re-fire after a fire; whether a print is dated by article or by data week).**

---

## Files I read

| Path | Extent |
|---|---|
| `AGENTS/DAEDALUS/runs/2026-12-01_GATE_BASIS_04/LETTERS_A.md` | whole (1–111) |
| `AGENTS/LIQUID/workbook/KILL_MEMO_HY_OAS_260.md` | whole (1–239) |
| `AGENTS/LIQUID/workbook/KB.tsv` | header line 1; line 70 (KB-LIQ-069), all fields; line 73 (KB-LIQ-072), all fields. A grep listing showed the first ~200 characters of a few neighbouring row IDs. |
| `AGENTS/LIQUID/workbook/DEALER_POSITIONING_NEXUS_WATCH.md` | whole (1–253) |
| `AGENTS/LIQUID/workbook/FUNDING_SEIZURE_GATE_SCOPED.md` | whole (1–161) |
| `AGENTS/LIQUID/workbook/GATE079_CALENDAR_EXCLUDED.tsv` | **further pointer, followed from the 079 cell:** header and rows 2026-09-28 → 2027-02-02 only |
| `AGENTS/FALCON/domain/FRESH_LEG_BASELINE.md` | whole (1–144) |
| `AGENTS/FALCON/reports/2026-07-21_babelmandeb-SIG-003-adjudication.md` | whole |
| `AGENTS/FALCON/reports/2026-08-10_gate-falcon-001-leg2-tankermap-likeforlike-adjudication.md` | whole |
| `AGENTS/FALCON/STATUS.md` | heading search only. The declared section does not exist; the search output also showed the first 160 characters of line 18 and of line 113. |
| `AGENTS/OSPREY/domain/energy-strikes/CPC_HALT_2026-07-21.md` | heading list; §7 only (60–88) |
| `FORUM/2026-08-07_system-review/08_dissent/02_NEXUS_the-layer-that-cannot-name-its-decision.md` | keyword scan only (for the scope decision) |
| `FORUM/2026-08-07_system-review/08_dissent/05_TERRY_capitals-case.md` | keyword scan only (for the scope decision) |
| `AGENTS/BRENT/workbook/REGISTRY.tsv` | column header (line 112) and line 157 (COT-FUEL-35B), all fields; the grep also listed line 96 and line 156 IDs |
| `AGENTS/BRENT/setups/2026-08-14_COT-friday-card-incumbent-final-grade-then-35b-register.md` | whole |
| `AGENTS/FERT/workbook/TRIGGERS.tsv` | header and line 8 (T4), all fields |
| `PROME/inbox/processed/2026-08-17_from-FERT_gate-proposals-base-rated-plus-three-asks.md` | whole |

I did not read `PROME/GATES.tsv`, any earlier `AGENTS/DAEDALUS/runs/` report, any owner STATUS section beyond the heading search above, or git history.

## Not checked

- **No live or historical data was pulled.** Every synthetic path is hypothetical. I did not confirm independently that FRED publishes value-bearing rows on holidays for the ICE series; I relied on the KILL_MEMO drill log (:225, :227).
- I did not verify the CFTC f_disagg field numbering (8, 15) against a live file, the NY Fed PD key IDs, the TankerMap page or JSON, or any FRED series ID.
- I did not read or run any grading script (`boot.py`, `gate069_legs.py`, `crwv_cds_grade.py`, `cot_grade.py`, `hormuz_transit_watch.py`). Where a letter says a script implements a rule, I graded the letter's text, not the script.
- I did not follow pointers beyond the one recorded (079 calendar file). Not followed: KB-LIQ-082 / ORCL_FALLEN_ANGEL_MAP.md; the BRENT N1 build file; PROME proposal and ruling records; the FALCON leg-1 and leg-3 adjudication reports; the DAEDALUS inbox packet on the leg-2 magnitude; analysis/research folders.
- I did not read the rest of the 079 calendar file (2027-02 → 2027-06-30), so I did not check its every row against its rule.
- The two NOT GRADED dissent posts were keyword-scanned, not read in full.
- I did not assess whether any gate has fired, whether any owner grade is correct, or whether any threshold is well calibrated.
- I did not assess whether DTN, Kpler or TankerMap actually restate their data, beyond what the letters themselves say.
