# December FOMC (Wed 2026-12-09, statement and projections 14:00 ET) — pre-written decision tree

**Written:** 2026-12-08 15:37 ET (from `date`), RED S79-b, **about 22 hours before the decision**. Owed under charter W4 and found missing at the S79-b owed-work sweep: STATUS names "FOMC 12/9" as the registered object that moves Stagflation next, yet no catalyst row and no tree existed. Structure follows `research/2026-12-04_NOV_CPI_DECISION_TREE.md`: the SUBSTANCE axis and the market-REACTION axis are never bundled (ML-RED-085), and the reaction scores nothing.

**Starting state (S76-b 12/04, unchanged at S79 12/08):** Stag 33 · Managed 25 · Acute 20 · War 15 · Soft 4 · Rescue 3. HOLD 72, net-bear 68.

**What is priced (owners' figures, not RED's):** a quarter-point hike to 4.00–4.25% at about 97 (Polymarket 97.15, Kalshi 97; ORACLE KB-ORC-206, 12/07), half-point under 2, hold under 2; January +25 about 55 (ORACLE). HENRY's discretionary view about 90% for +25 (HEN-63 scored at 0.70). The futures strip peaks at 4.70 in October 2027 (BOND, vendor bar 12/07). Funding calm: SOFR 3.91 [12/07], 99th percentile +9 over IORB 3.90 (LIQUID). Credit into the meeting: HY 363 [12/07] (+8), BB 217 (+7), B 399 (+11), 15-session HY +40 (LIQUID, FRED first-published): **two straight days of widening**, so the meeting lands on a credit market that has started to follow the chip selloff.

## (I) Mechanical: what the registry can do around the decision

Nothing in `registry/FALSIFICATION_TRIGGERS.tsv` fires on a decision by itself. The rows a reaction could move, each only on its own letter and sustain:

| Row | Line | Distance into 12/09 | Can it fire on 12/09? |
|---|---|---|---|
| FT-09 5y5y >2.55 s=5 | 2.13 [12/07] | 42bp, five closes | no |
| FT-02 exit HY <300 s=3 | 363 [12/07] | 63bp | no |
| FT-10 exit SKEW <140 s=4 | 146.93 [12/07] | four closes | no |
| FT-11 Δ5 DGS30 ≤ −10.2 (classifier) | Δ5 +4 [11/27→12/04] | needs a 30Y rally of about 10bp over 5 days | classifies only, moves no weight; a window ending 12/09–12/14 is run on its letter. BOND's 12/08 F2 read (off-the-run) is the flow input |
| WL-01 VIX >23 s=5 (soft) | 22.69 [12/08 pre-open] | display only | no weight |

**Consequence for 12/10:** since no mechanical fire is expected on 12/09, the charter bar on a discretionary re-derivation the day after a mechanical move does not bite on the FOMC. It bites on FT-08: if November core prints ≤0.0 on 12/10, FT-08 exits mechanically and the discretionary run (which counts this FOMC once) moves to 12/11 or later.

## (II) Substance branches: discretionary pre-statements, binding on the next re-derivation (counted once, with the CPI)

Read in this order: the statement's rate decision and dissents, then the SEP (median 2026-end and 2027-end dots, core PCE projections), then the press conference only to break a tie the documents leave open.

| Branch | Definition (all on the published documents) | RED's odds (unscored, 12/08 15:3x ET) | Pre-stated move | Why |
|---|---|:-:|---|---|
| **A. Hawkish hike** | +25 to 4.00–4.25; median 2027-end dot at or above 4.375 (at least one more hike signalled) | 62 | **none** | the 97% price plus the S57/S63 hawkish root already counted ("a Fed preparing to hike into a third 0.3 core print"); a priced hike is not news |
| **B. Dovish hike** | +25; median 2027-end dot at 4.125 or lower (no further hike signalled, or cuts). Keyed on the dot alone, so A and B are disjoint; new financial-conditions or slowdown language beside a 4.375+ dot is recorded under A and does not make B | 28 | **Managed +1 from Stag**, only if the SEP's 2027 core PCE projection is also revised DOWN; otherwise none | a Fed that hikes once and stops into 5y5y 2.13 is tightening into a slowdown: anti-spiral, the Managed story. One point, because wages already carried −1 at S76-b and must not be counted twice |
| **C. Hold** | target range unchanged | 3 | if the statement names financial conditions, market functioning or stability as a reason: **Rescue +1 from Acute**; if it names labor or growth data: **Managed +1 from Stag**; both named: Managed only | Rescue is a stress-contingent pivot, so it needs the stress named; a data-driven skip is the muddle |
| **D. Half-point hike** | +50 | 2 | **Stag +1 from Managed** | a Fed that sees a spiral strong enough to go 50 into a credit and chip selloff is the Stag case's own mechanism; a 50 is NOT a Rescue input (CPI tree III) |
| **E. Balance-sheet or facility action** (alongside any of A to D) | QT ended or reversed, standing repo terms eased, or a new facility | about 10, not exclusive | **Rescue +1 from Acute** only if the stated reason is market functioning or funding stress; a technical reserve-management change scores nothing | LIQUID owns the plumbing read; RED counts the motive, not the mechanics |

Rules: one branch per meeting (A to D are exclusive; E stacks only on its own motive clause). A dissent changes no branch. Hawkish dissents for 50 are recorded beside A, not scored. If the SEP is delayed or missing (shutdown risk is Fri 12/11, after the meeting), A vs B is NO-VERDICT and nothing moves until the SEP is read; the statement alone does not grade the split. Disjointness checked at writing (S79-b): A = dot ≥4.375, B = dot ≤4.125 (dots sit on 12.5bp midpoints, so no gap), C/D/A-or-B are exclusive on the rate decision.

## (III) What scores nothing

- **The market reaction** (2Y, 10Y, 30Y, breakevens, VIX, HY, KRE, the dollar-yen) is recorded beside the grade and moves no weight. "Hawkish hike absorbed" vs "rejected" is a reaction-axis read only (ML-RED-085: the 6/17 tree failed by bundling them).
- **USD/JPY 160.68 [12/08 pre-open]** sits over SAM's 160 line; a post-FOMC yen move is SAM's and HENRY's to read, and RED does not count a BOJ or MOF step as a Fed branch.
- **The Nvidia 10-Q** (due 17:30 ET the same day) is graded on its own tree (`research/2026-12-04_S77_NVDA_NT10Q_GRADE_AND_10Q_TREE.md`) in the 12/10 wake; same-day equity moves are not attributed to the Fed without a statement-level reason.

## (IV) Steelman of the bull reading before the data

The bull case's best line is branch B: a hike that the Fed signals is the last, delivered while long-run inflation compensation sits at 2.13 and payroll growth has stalled (3-month 47K), would say the Fed sees the inflation scare as contained. That is good news for the soft-landing and muddle cases and bad news for the spiral. RED gives it 28%, not 50, because the minutes had "almost all" seeing further hikes (HENRY) and January is priced about even, so the market itself does not expect a "one and done" signal.

**What would change this tree before 14:00 ET 12/09:** a statement leak or a Fed-speak blackout breach (none expected), or the Nvidia 10-Q filing early with a funding-named item (scored on its own tree, not here).
