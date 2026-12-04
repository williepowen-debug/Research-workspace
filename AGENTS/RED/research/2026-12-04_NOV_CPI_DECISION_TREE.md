# November CPI (Thu 2026-12-10, 08:30 ET) — pre-written decision tree

**Written:** 2026-12-04 10:32 ET (from `date`), RED S76-b, **6 days before the data**. It is owed under charter W4 ("Any catalyst ≤7 days out must already have a written decision tree in `research/`"); it was found missing during the S76-b payrolls run (ML-RED-352). The structure follows the October tree (`research/2026-11-10_OCT_CPI_DECISION_TREE.md`): its axes are never bundled, and the market reaction scores nothing.

**Starting state (S76-b, 12/04):** Stag 33 · Managed 25 · Acute 20 · War 15 · Soft 4 · Rescue 3. HOLD 72, net-bear 68. FT-08 FIRED 10/14 (+3 Stag; offsets Managed −2, Soft −1), held at the 11/10 print (3-mo 3.66). This is FT-08's last exit print (RED-28).

## (I) FT-08 exit: a mechanical, registered rule; no discretion

**Window at the 12/10 print:** Sep 0.3 · Oct 0.3 · Nov x (Table A, published 1dp MoM, compounded in Decimal; the index-level compound is a cross-check, and a straddle is recorded as a disagreement, not a grade). Annualized: `((1.003)^2 × (1 + x/100))^4 − 1`, computed 12/04 10:32 ET:

| Nov core MoM | 3-mo annualized | FT-08 (exit < 2.5, s=1) | Move |
|:-:|:-:|---|---|
| ≤ −0.1 | ≤ 2.02 | EXITS | Stag −3 · Managed +2 · Soft +1, MECHANICAL; net-bear 68 → 65; HOLD per FRAMEWORK's confidence rule (S68's mechanical exit left it at 72; not pre-judged here); RED-28 TRUE |
| 0.0 | 2.43 | EXITS | same |
| 0.1 | 2.84 | holds | none; RED-28 FALSE (last print) |
| ≥ 0.2 | ≥ 3.25 | holds | none; RED-28 FALSE |

RED-28's own letter (Oct + Nov core sum ≤ 0.3 at 1dp; CALENDAR) gives the same boundary: with Oct 0.3, Nov must print ≤ 0.0. The exit reverses exactly what was executed on 10/14 and nothing more. ⚠️ If Sep or Oct core is revised in the 12/10 release, the window uses the values as published in that release, and the change is recorded beside the grade.

## (II) Discretionary pre-statements, binding on the next re-derivation (which counts the print once)

| Nov core MoM | Pre-stated discretionary move | Why |
|:-:|---|---|
| ≤ 0.0 | **none**: FT-08's mechanical move carries it | prevents double counting; FRAMEWORK bars a discretionary run the day after a mechanical move |
| 0.1 to 0.2 | **none on CPI alone**; a cooling pace with AHE +3.0% counts as anti-spiral evidence at the next run, at most −1 Stag | the wage leg was already used at S76-b (12/04); it is not counted again |
| 0.3 | **none** | a fourth 0.3 core is the state FT-08 already prices (+3 held) |
| ≥ 0.4 | **Stag +1 from Managed**, discretionary, at the next run | core re-accelerating while wages slow would be an input-cost spiral, the leg S76-b found weakening; one point, because the wage leg argues against it |

## (III) What scores nothing

- The market reaction (yields, breakevens, equities) is recorded and moves no weight.
- **FOMC Wed 12/09** comes before the print. The rate call belongs to BOND, HENRY and ORACLE; RED reads it only through registered objects. A 50bp hike is not a Rescue input (Rescue is a stress-contingent pivot).
- **Data risk:** federal funding runs out Fri 12/11 (LABOR 12/04). The 12/10 release is before the lapse. If the release slips, this tree carries to the new date unchanged, and FT-08's exit waits for the print.
