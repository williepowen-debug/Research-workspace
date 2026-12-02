# GATE BASIS 04 — READER C (blind grade-read of 10 letters)

**Reader:** independent read-only reviewer, 2026-12-01. **Input:** `AGENTS/DAEDALUS/runs/2026-12-01_GATE_BASIS_04/LETTERS_C.md` (abbreviated **LC** below). Only the letters and their declared definition surfaces were read, plus the pointers recorded per gate. No market data was pulled; every synthetic path below is invented to sit on a boundary.

Citation form: `LC L71` = LETTERS_C.md line 71. Other files are cited by short name and line (full paths in "Files I read").

## Summary

| Gate | In scope? | Verdict | Worst finding (one line) |
|---|---|---|---|
| GATE-REG-27 | YES (8-K filings ratio) | BASIS-UNNAMED (vintage tie-break: release vs 10-Q confirmation) | "grade release and confirm at10-Q" with no rule for a release and 10-Q that disagree on the 0.70% side |
| GATE-ORC-11 (RETIRED) | YES (Polymarket price) | BASIS-UNNAMED (business-day calendar; Alert reset/clear rule; Watch-leg pair fidelity and difference rounding) | Calendar was explicitly OPEN during its life ("US business day = ? calendar"); no un-fire rule on the row |
| GATE-REG-28 | YES (filings tables), classification-heavy | BASIS-UNNAMED (loan identity match rule; deck vs 10-K precedence) | Deck "names no borrower, address or parcel"; the match keys are owner track IDs whose matching tolerance is written nowhere |
| GATE-REG-29 | YES (8-K filings ratios) | BASIS-NAMED | Fully gradeable; residuals only if a bank changes print precision or prints two NCO ratios |
| GATE-REG-30 | YES (8-K filings level) | BASIS-UNNAMED (definition-change clause self-contradictory; restatement without a definition change) | "NO-VERDICT if VLY changes the line definition (restated 9/30 comparative becomes the baseline, noted)" — no-verdict and re-baseline cannot both happen |
| GATE-ORC-12 | YES (Polymarket price) | BASIS-UNNAMED (market ID; "HIKE" vs +25bp leg; de-alert read count 2 vs O8's 3; gap rule; Watch-leg fidelity and rounding) | Producer names the instrument only as "(slug above)", which in the file is the October market; the row itself says "This leg is +25bp ONLY" while the letter says "HIKE" |
| GATE-TERRY-UNG-01 | MIXED (T1 = published analysis field; price legs) | BASIS-UNNAMED (red day; T1 deadline clock; ECMWF index computation; entry quote type) | "red UNG day" defined nowhere; deadline "on or before 11/12" can key to analysis time or AEOLUS's log time |
| GATE-TERRY-RSP-01 (RETIRED) | MIXED (closes, ratio; broker debit) | BASIS-UNNAMED (red day; close-vs-quote basis of the $215 floor; "intact confirmation"; ratio rounding; price source) | Confirmation is "close > $215.00" but entry is "RSP ≥ $215": two operators on one level, with "intact confirmation" undefined |
| GATE-TERRY-HYG-FOLLOW-01 (TERMINAL for the spread) | MIXED (FRED HY OAS, HYG close; broker debit) | BASIS-UNNAMED (void-leg consecutiveness on a missing cell; void-leg vintage; "after T1" clock) | The owner's own count went 2 → 3 → 4 of 5 because the letter does not say what a missing FRED cell does |
| GATE-TERRY-CRWV-AIFIN-01 | MIXED (CRWV close; DTCC-derived CDS; loan terms = event) | BASIS-UNNAMED (CDS "clean" conversion; "latest read" vintage and cutoff; "entry on that session"; green session; which read voids) | "entry on that session" on a close-keyed trigger; and "latest read" flipped the 12/01 grade from FIRED to NOT FIRED in 10 minutes |

Counts: 10 letters; 10 in scope (4 mixed, legs listed); 1 BASIS-NAMED, 9 BASIS-UNNAMED, 0 OPERATOR-MISMATCH, 0 NOT GRADED. Three letters are declared retired or terminal (ORC-11, RSP, HYG spread approval); one (UNG) has passed its own entry deadline by its own dates but is not declared retired on the surface I was allowed to read.

---

## GATE-REG-27 — SouthState nonperforming loans ratio ≥ 0.70%

**Letter:** LC L11; PREDICTIONS.tsv L25 (Prediction, Timeframe, Invalidation, Notes cells).
**Scope:** IN — keyed to a filed ratio: "SouthState (SSB) 'Nonperforming loans as a percentage of period end loans' (8-K EX-99.1 asset-quality table) prints >= 0.70% at ANY quarterly release Q3-2026 through Q2-2027" (LC L11).

### 1. Observation count and element audit
Up to 4 observations (the Q3-2026, Q4-2026, Q1-2027 and Q2-2027 releases), each with a second "confirm" observation at the 10-Q: up to 8 reads.

| Element | Grade | Evidence |
|---|---|---|
| (a) series | NAMED | Line label, exhibit and filer: "'Nonperforming loans as a percentage of period end loans' (8-K EX-99.1 asset-quality table)" (LC L11) |
| (b) unit | NAMED | Percent as printed; base "0.54% [6/30/26]" (LC L11) |
| (c) vintage | UNNAMED (tie-break) | "grade release and confirm at10-Q" (PREDICTIONS L25 Notes). No rule for a 10-Q that disagrees with the release. Also unnamed: whether a restated prior-quarter comparative column in a later release counts as a "print" |
| (d) operator, precision, tie | NAMED | ">= 0.70%", printed at 2 dp; a printed 0.70% is TRUE |
| (e) consecutiveness | N/A | any single release |
| (f) reset | NAMED | "FALSE if no release prints >= 0.70% through the Q2-2027 release" (LC L11) |

### 2. Blind grade attempt
| Path | Reading |
|---|---|
| Q4-2026 8-K prints 0.70% | FIRED (TRUE) |
| Q4-2026 8-K prints 0.69% | NOT FIRED (stays open) |
| Q4-2026 8-K prints 0.71% | FIRED |
| 8-K prints 0.70%; the 10-Q (or the next release's comparative column) prints 0.69% | Reader A: TRUE, the release is the grade ("grade release"). Reader B: not confirmed, so not TRUE ("confirm at10-Q"). CANNOT GRADE uniquely |

### 3. Revisable series
Bank asset-quality figures can be restated between the release and the 10-Q. The threshold is a bare level (0.70%) on an issuer-printed ratio, which is acceptable for a level, but the letter names two vintages and no precedence between them. Finding.

### 4. Actionable life
Not applicable: one print per quarter, no run, and the consequence is "Prediction resolution only ... NO capital path" (LC L7). The release lag (about 3 to 4 weeks after quarter end) is not stated in the letter.

### 5. Verdict
**BASIS-UNNAMED** (vintage precedence between the 8-K release and the 10-Q confirmation; status of restated comparative columns).

---

## GATE-ORC-11 — Fed hike at the 2026-10-28 FOMC (RETIRED)

**Letter:** LC L21; VX.tsv L12 (VX-ORC-11); wq314b doc §8 (L140–L169). **Pointers followed:** wq314b §2 O3/O4/O6 (L30, L31, L33), because the letter says "band test at 0.1 pp as WQ-314 (b) O3/O4/O6"; VX.tsv L8 (VX-ORC-07), because the Watch leg says "graded as VX-ORC-07 under WQ-439 A".
**Retired:** "Retires at the decision" (LC L21); VX L12 Current: "RETIRED 2026-10-28 - DECISION: FOMC HELD (no change)". Graded as written.
**Scope:** IN for Watch and Alert (Polymarket price series). Event leg listed separately: CRITICAL "the FOMC announces a hike 10/28 (statement)" — event, not graded.

### 1. Observation count and element audit
Alert: 2 reads, each with a price and a liquidity figure, plus a calendar test that the two days are consecutive business days = 4 data points + 1 calendar test. Watch: 2 endpoints. Kalshi: corroboration only, "NEVER fires" (LC L21).

| Element | Grade | Evidence |
|---|---|---|
| (a) series | NAMED | VX L12 Producer: "scripts/polymarket.py pull --log (will-the-fed-increase-interest-rates-by-25-bps-after-the-october-2026-meeting-20260617190324032) = trigger". The value field is defined only in O1 (L28: "Value = Gamma `outcomePrices[YES]`"), which is not among the imported O3/O4/O6 |
| (b) unit | NAMED | percent, 0.1 pp (O6 L33) |
| (c) vintage | NAMED | "one read = the first pull per business day, ET date" (LC L21); O3 L30 "Later pulls that day are context" |
| (d) operator, precision, tie | NAMED for Alert | "≥50.0%", "Round to 0.1pp **before** testing" (O6 L33). At 50.0 the only half-tie is 49.95, which rounds to 50.0 under both half-up and half-even, so no divergence at this boundary |
| (d) Watch leg | UNNAMED | "a 48h move >10 pp" — the rounding of a computed difference is not stated (see item 2) |
| (e) consecutiveness | UNNAMED (calendar) | "consecutive US business days" (LC L21). The declared section §8 names no calendar; the doc's own item ⚠️31 (L133, outside §8) reads in its superseded text "OPEN (US business day = ? calendar). Moot through 10/30". The NYSE naming at §10.2 (L220) covers "VX-ORC-04 and VX-ORC-12", not ORC-11 |
| (f) reset | UNNAMED | No un-fire rule on the row or in §8 for this row. §8.1's clearing rules (L148) are for a 40/60 band on 3 reads; the consequence cell only says "a fired state is HELD into the next meeting row at the roll" (LC L17) |

### 2. Blind grade attempt
| Path (Polymarket YES, all QUALIFIED) | Reading |
|---|---|
| Mon 10/26 50.0, Tue 10/27 50.0 | FIRED (Alert) |
| 10/26 49.9, 10/27 50.0 | NOT FIRED |
| 10/26 50.1, no read 10/27, 10/28 50.1 (pre-decision) | NOT FIRED on the literal "consecutive US business days" |
| Watch: two log rows 40.05 and 50.10, 30h apart | Reader A (raw difference 10.05): >10, Watch FIRED. Reader B (rounds each level half-up first: 40.1, 50.1, difference 10.0): NOT FIRED. Reader C (half-even: 40.0, 50.1, difference 10.1): FIRED. The letter does not say whether or how a computed difference is rounded |
| Watch: a 10-minute CLOB spike 40 → 52 → 41 inside two hours | VX L8 (VX-ORC-07) says "graded only on a CLOB pair or two log rows <=48h apart" and its Next_Trigger names "scripts/polymarket.py history (daily)"; its Current cell uses "fidelity 10". At 10-minute fidelity: FIRED (+12). At daily fidelity: NOT FIRED. Fidelity is not named |

Precision note: the same venue prints Fed legs at 0.05 pp granularity (VX L13 reads "95.05", "96.55", "hold 1.25, +50 3.65"), so the doc's claim that half-ties are moot ("Polymarket prints this leg at 0.001 (0.1pp)", L134) was made for the oil leg and does not transfer. It does not bite at the 50.0 Alert boundary (checked above) but does bite on the Watch difference.

### 3. Revisable series
Not revised (live market prices; only live pulls count). No finding.

### 4. Actionable life
Registered 2026-10-21 (LC L14); decision Wed 10/28 at 14:00 ET. Nominal window = 6 business days (10/21, 10/22, 10/23, 10/26, 10/27, 10/28 before the decision). Publication lag 0. Minimum run 2. One tradable session. 6 − 0 − 2 − 1 = **3 business days, 50% of the nominal window** (signal-only consequence; computed for comparability).

### 5. Verdict
**BASIS-UNNAMED** (business-day calendar for this row; Alert reset or clearing rule; Watch-leg pair fidelity; rounding of a computed difference).

---

## GATE-REG-28 — Eagle Bancorp: at least 3 of 4 criticized 4Q26 maturities still bank-held at 2026-12-31

**Letter:** LC L31; PREDICTIONS.tsv L26. **Pointer followed:** `AGENTS/REGINALD/research/EGBN/data/loan_level/` (directory listing and the grep lines for L02, L05, L11, L16 only), because the Notes say "Match keys research/EGBN/data/loan_level track IDs L02 L05 L11 L16" (PREDICTIONS L26 Notes).
**Scope:** IN (filings tables: "EGBN Q4-2026 deck criticized/classified >$10M + nonaccrual >$5M tables, fallback 10-K loan footnotes", LC L31). The classification step (h/x/u) is a reading of table presence and disclosures rather than a numeric series.

### 1. Observation count and element audit
4 loans × 1 status each = 4 classifications, each looked up in up to 3 sources (deck criticized/classified >$10M table, deck nonaccrual >$5M table, 10-K footnotes) = up to 12 lookups.

| Element | Grade | Evidence |
|---|---|---|
| (a) series and identity | UNNAMED (match rule) | The letter lists each loan by type, place, balance and maturity (LC L31). The owner's own checkpoint says "the deck names no borrower, address or parcel" (PREDICTIONS L26 Invalidation). The pointer file carries owner track IDs; quarter-to-quarter rows show the balance and maturity fields drift (L16 balance 20521 at 6/30 vs "$20.474M" in the letter; L11 maturity "2026-08-21" at 6/30 vs "12/21" in the letter). No matching rule or tolerance is written in the letter or in the rows I saw |
| (b) unit | NAMED | $M balances |
| (c) vintage | PARTLY NAMED | Deck first, "fallback 10-K loan footnotes". Not stated: whether the 10-K overrides a deck u, or only fills an absent deck |
| (d) operator and tie | NAMED | "TRUE if h>=3, FALSE if x>=2, else NO-VERDICT"; MECE checked: h ≥ 3 and x ≥ 2 cannot co-occur with 4 loans |
| (e) consecutiveness | N/A | one as-of date, 2026-12-31 |
| (f) reset | N/A; deadline NAMED | "Resolve_By 2027-03-16 IMMOVABLE" (PREDICTIONS L26 Notes) |

### 2. Blind grade attempt
| Path | Reading |
|---|---|
| Q4 deck lists all four by matching type, place, balance and maturity | h = 4, TRUE |
| Deck lists three, the fourth absent | h = 3, u = 1, TRUE |
| Deck lists "Apartment Building, Washington DC, $41,900K, maturity 2027-04-27" and no row near $42,685K / 10/27 | Reader A (type and place match, balance within a paydown, maturity extended): h for L02. Reader B (balance and maturity are the identifiers the letter prints): no match, u. Two DC apartment loans in the letter (L02 and L16) make type-and-place matching non-unique. CANNOT GRADE uniquely |
| Deck absent on a loan, 10-K footnote says a DC apartment loan was refinanced away | x if the reader accepts the footnote as identifying that loan; u if not |

### 3. Revisable series
Deck tables are not revised, but the 10-K can supersede deck balances; precedence unstated (above).

### 4. Actionable life
Not applicable: one as-of date, prediction resolution only, "NO capital path" (LC L27).

### 5. Verdict
**BASIS-UNNAMED** (loan identity match rule and tolerance; deck vs 10-K precedence).

---

## GATE-REG-29 — Cohort: at least 4 of 6 banks print Q4-2026 NCO rate above Q3

**Letter:** LC L41; PREDICTIONS.tsv L27.
**Scope:** IN (8-K filings ratios).

### 1. Observation count and element audit
6 Q4 prints; the 6 Q3 baselines are frozen in the letter as numbers, so they are not re-read: 6 observations.

| Element | Grade | Evidence |
|---|---|---|
| (a) series | NAMED | "each bank's Q4-2026 8-K EX-99.1 NCO / average loans annualized as printed, fallback 10-K" (LC L41). The exact line label per bank is not quoted, but the frozen Q3 figure lets a reader find the line by its Q3 comparative |
| (b) unit | NAMED | percent, annualized, as printed |
| (c) vintage | NAMED | 8-K as printed; 10-K only as fallback; Q3 baselines frozen: "SSB 0.09% · VLY 0.28% · HBAN 0.31% · EGBN 0.25% · BKU 0.11% · ZION 0.02%" |
| (d) operator, precision, tie | NAMED | "r = banks above at printed precision (equal = not above)" |
| (e) consecutiveness | N/A | |
| (f) reset / outcome | NAMED | "TRUE if r>=4, FALSE if r+n<=3, else NO-VERDICT"; MECE checked: r ≥ 4 and (6 − r − n) ≥ 3 cannot co-occur; Resolve_By 2027-03-16 (PREDICTIONS L27 Notes) |

### 2. Blind grade attempt
| Path | Reading |
|---|---|
| Four banks print exactly their Q3 figure + 0.01 pp, two print equal | r = 4, TRUE |
| Three above, three equal | r = 3, n = 0, r + n = 3, FALSE |
| Three above, one equal, two unprinted at Resolve_By | r = 3, n = 2, NO-VERDICT |
| ZION prints Q4 at 3 dp, 0.024% (hypothetical precision change) | Reader A (Q4's printed precision): above 0.02, r. Reader B (round to Q3's precision): 0.02, equal, not above. Residual only; no evidence any bank changes precision |

### 3. Revisable series
The letter freezes baselines and names the vintage ("as printed"), so restatements of Q3 in the Q4 comparative column do not move the threshold. No finding.

### 4. Actionable life
Not applicable (single print per bank, no capital path).

### 5. Verdict
**BASIS-NAMED.** Residuals that do not change the verdict: per-bank line label not quoted; no rule if a bank changes its printed precision between Q3 and Q4.

---

## GATE-REG-30 — Valley National total non-accrual loans at 2026-12-31 ≥ $511,390K

**Letter:** LC L51; PREDICTIONS.tsv L28.
**Scope:** IN (8-K filings level).

### 1. Observation count and element audit
1 Q4 print vs a frozen baseline; plus a restated 9/30 comparative if the definition-change clause is triggered = 1 or 2 observations.

| Element | Grade | Evidence |
|---|---|---|
| (a) series | NAMED | "VLY Q4-2026 8-K EX-99.1 asset-quality table 'Total non-accrual loans'" (LC L51) |
| (b) unit | NAMED | "($K)"; if VLY printed in $M, the precision step is not stated (conditional) |
| (c) vintage | PARTLY NAMED | Timeframe "graded at the Q4-2026 release, carrying filing 2026 10-K" (PREDICTIONS L28). What "carrying" means if the 10-K figure differs is not stated |
| (d) operator, tie | NAMED | "TRUE if printed >= 511,390 ($K); FALSE if below" |
| (e) consecutiveness | N/A | |
| (f) reset / outcome | UNNAMED (contradiction) | LC L51: "NO-VERDICT if VLY changes the line definition (restated 9/30 comparative becomes the baseline, noted)". PREDICTIONS L28: "NO-VERDICT if VLY changes the line definition (then the restated 9/30 comparative is the baseline, noted)". A no-verdict needs no baseline; a new baseline implies grading continues |

### 2. Blind grade attempt
| Path | Reading |
|---|---|
| Q4 prints 511,390 | FIRED (TRUE) |
| Q4 prints 511,389 | FALSE |
| Q4 prints 511,391 | TRUE |
| VLY changes the definition; Q4 prints 530,000 vs a restated 9/30 comparative of 520,000 | Reader A: NO-VERDICT (the clause's lead words). Reader B: TRUE against the restated baseline (the parenthesis). CANNOT GRADE uniquely |
| No definition change, but the Q4 release shows 9/30 restated to 515,000 (a correction); Q4 prints 512,000 | Reader A: TRUE vs the frozen 511,390. Reader B: FALSE vs the restated 515,000. The letter covers only "changes the line definition" |

### 3. Revisable series
Bank non-accrual balances can be corrected in later filings. The threshold is a bare frozen number with a dated basis ("the 2026-09-30 level, acc 0000714310-26-000045"), which is good, but the restatement case without a definition change is not covered.

### 4. Actionable life
Not applicable (prediction only; the held VLY order "is not touched by this row", LC L47).

### 5. Verdict
**BASIS-UNNAMED** (definition-change clause contradicts itself; restatement without a definition change; 8-K vs 10-K precedence).

---

## GATE-ORC-12 — Fed hike at the 2026-12-09 FOMC

**Letter:** LC L61; VX.tsv L13 (VX-ORC-12); wq314b doc whole (no section named; label "(read/reset rules)", LC L56). **Pointer followed:** VX.tsv L8 (VX-ORC-07) for the Watch leg.
**Scope:** IN for Watch, Alert and DE-ALERT (Polymarket price). Event leg: CRITICAL "the FOMC announces a hike 12/09 (statement)" — not graded.

### 1. Observation count and element audit
Alert and de-alert: 2 reads each (price + liquidity) + calendar test = 4 data points + 1 test, per decision. Watch: 2 endpoints.

| Element | Grade | Evidence |
|---|---|---|
| (a) series | UNNAMED | LC L61: "instrument = Polymarket meeting-specific 'HIKE at Dec mtg' YES". VX L13 Producer: "scripts/polymarket.py pull --log (slug above) = trigger". No slug appears in the ORC-12 row; the row above (L12) carries the October slug. VX L13 (11/11 block): "⚠️ This leg is +25bp ONLY: the +50bp-or-more leg rose 0.5 -> 11.8". The letter's word is "HIKE"; the owner's instrument is the +25bp outcome |
| (b) unit | NAMED | percent, 0.1 pp |
| (c) vintage | NAMED | first pull per ET business day (LC L61; O3 L30) |
| (d) operator, tie | NAMED at 50.0 | "≥50.0%" to fire, "<50.0" to de-alert (VX L13 Alert cell); O6 rounding L33. The 49.95 half-tie rounds to 50.0 under half-up and half-even, so no divergence at this boundary |
| (e) consecutiveness | NAMED (calendar), CONFLICTED (gaps) | §10.2 L220: "A US business day is an NYSE trading day, for VX-ORC-04 and VX-ORC-12". Gaps: the letter says "consecutive US business days"; the doc's R2 (L42) lets a run tolerate up to 2 business days strictly between reads (§9.1 L177). Which governs for this row is not stated |
| (f) reset | CONFLICTED | VX L13: "DE-ALERT (named term, WQ-528): a held Alert clears on 2 qualified consecutive-business-day reads <50.0". The declared doc's O8 (L35): "A fired state clears only on **3 consecutive qualified reads below its level**" |

### 2. Blind grade attempt
| Path (all QUALIFIED unless stated) | Reading |
|---|---|
| Wed 12/2 49.9, Thu 12/3 49.9 | Reader A (VX row DE-ALERT, 2 reads): DE-ALERT. Reader B (doc O8, 3 reads): not yet. Two readings |
| 12/2 49.95, 12/3 49.95 | Rounds to 50.0, not <50.0: Alert HELD under any rounding rule a reader would call "round" |
| 12/2 48, no read 12/3, 12/4 48 | Reader A (literal "consecutive US business days"): no de-alert. Reader B (R2: 1 business day strictly between, no restart): de-alert. Two readings |
| +25bp leg 45 / +50bp leg 50 / hold 5, two consecutive days | Reader A (+25bp outcome, owner's practice): DE-ALERT, reported as a "COLLAPSE" (LC L61). Reader B (the letter's "HIKE" = all hike outcomes = 95): Alert HELD. Two readings, opposite meaning |
| Watch: 40.05 → 50.10 in 30h; or a 10-minute spike | Same divergences as ORC-11 (difference rounding; CLOB fidelity unnamed in VX L8) |

### 3. Revisable series
Not revised. No finding.

### 4. Actionable life
Registered 2026-10-28 20:5x ET (LC L54); decision Wed 12/09. NYSE business days 10/29 → 12/09 = 29 (Thanksgiving 11/26 closed; 11/27 counts). Lag 0; run 2; one session. 29 − 0 − 2 − 1 = **26 business days, 90% of the nominal window.**

### 5. Verdict
**BASIS-UNNAMED** (market identifier; "HIKE" vs +25bp outcome; de-alert read count, 2 on the row vs 3 in the declared doc; gap rule; Watch-leg fidelity and difference rounding).

---

## GATE-TERRY-UNG-01 — UNG Jan-15 10/12 call spread on an observed polar-vortex reversal

**Letter:** LC L71; UNG card § 2 (L78–L84). **Pointer checked:** "root rule #6" (UNG §2 L82) — root `CLAUDE.md` rule 6 reads "Puts on green days, calls on red days. Note when breaking and why." It defines neither colour. I did not open `AGENTS/TERRY/RISK_RULES.md`.
**Scope:** MIXED. In scope: T1 (published analysis field), UNG closes and day colour, UNG entry price. Event/broker legs: "broker net debit ≤ $0.50" (broker quote, not a published series); "AEOLUS logs" (an agent action).
**Status:** not declared retired on § 2; the letter's own last entry date is "by 11/20" (LC L71), which has passed.

### 1. Observation count and element audit
T1: 1 analysis value (either of 2 sources). Entry: day colour (2 prices), entry price (1). Void: every completed close from registration to entry (1 per session), plus the T1 deadline test and the 11/20 test.

| Element | Grade | Evidence |
|---|---|---|
| (a) T1 series | PARTLY NAMED | "10 hPa 60°N zonal-mean zonal wind < 0 m/s on an analysis (ECMWF, or NOAA GFS on AEOLUS's scout method, the `.anl` file per WQ-606 A)" (§2 L81). The GFS computation is "AEOLUS's scout method", defined nowhere I may read; the ECMWF product and computation are not named |
| (a) price series | PARTLY NAMED | Ticker UNG; source not named |
| (b) unit | NAMED | m/s; dollars |
| (c) vintage | UNNAMED (clock) | "on or before Thu 2026-11-12" — analysis valid time, or AEOLUS's log time ("AEOLUS logs ... on or before", LC L71; "logged by AEOLUS, on or before", §2 L81) |
| (d) operator, tie | NAMED for T1 and void close | "< 0 m/s" (0.0 does not fire); "close ≥ $10.40" voids; "UNG < $10.40 at entry". Precision of the computed wind not stated |
| (d) day colour | UNNAMED | "red UNG day" / "red UNG session" (LC L71; §2 L82) — basis not defined (vs prior close? vs open? intraday at order or completed close?) |
| (d) entry price | UNNAMED | "UNG < $10.40 at entry" / "The separate entry quote must remain < $10.40" — last, bid, ask or mid not stated |
| (e) consecutiveness | N/A | single observations |
| (f) reset | NAMED | void list (LC L71); "Debit over $0.50 on an eligible day: no order that day, re-check the next red day through 11/20" |

### 2. Blind grade attempt
| Path | Reading |
|---|---|
| ECMWF 11/10 00z analysis −0.01 m/s, logged 11/10 | FIRED |
| ECMWF 0.00 m/s, GFS +0.20 | NOT FIRED |
| ECMWF 11/12 18z analysis −0.30 m/s, AEOLUS logs it Fri 11/13 09:00 ET | Reader A (analysis time): FIRED. Reader B (log time): NOT FIRED, card VOID. Two readings |
| Two computations of the same ECMWF field, −0.004 vs +0.003 m/s (grid or interpolation differences near zero) | Sign depends on the unnamed computation. CANNOT GRADE |
| UNG prior close $9.00; trades $8.95 at 10:00 (order time), closes $9.05 | Reader A (intraday colour at order): red, eligible. Reader B (completed session colour): green, not eligible |
| UNG bid $10.38 / ask $10.42 at entry | Bid: < $10.40, eligible. Ask: not eligible |

### 3. Revisable series
Operational analyses are not normally revised; the letter does not exclude a reanalysis product (ECMWF reanalysis carries preliminary and final versions). Minor.

### 4. Actionable life
Registered Sat 10/31. NYSE sessions 11/2 → 11/20 = 15; T1 deadline 11/12 (9 sessions in). Analysis publication lag and AEOLUS's logging cadence are not stated in the letter, so the lag term cannot be filled. At lag 0: 15 − 0 − 1 − 1 = **13 sessions, 87%** if T1 comes early; if T1 comes on the 11/12 deadline, only 11/13–11/20 remain: **6 sessions, 40%**, and a red day must occur among them.

### 5. Verdict
**BASIS-UNNAMED** (red-day definition; T1 deadline clock; ECMWF product and index computation; "AEOLUS's scout method"; entry quote type).

---

## GATE-TERRY-RSP-01 — RSP Jan-15 215/225 call spread on a red day (RETIRED)

**Letter:** LC L81; RSP card whole (no section named). **Pointer checked:** root rule #6 (as for UNG): no colour definition.
**Retired:** "CLOSED — DECLINED by Will 2026-11-06 10:59 ET ... GATE-TERRY-RSP-01 retired" (RSP L4). Graded as written.
**Scope:** MIXED. In scope: RSP and SPY closes, RSP/SPY ratio, day colour, the $215 floor. Broker leg: "broker debit ≤ $4.90".

### 1. Observation count and element audit
Confirmation: RSP close, SPY close (2) → ratio; RSP close vs $215. Entry: day colour (2 prices), RSP vs $215 at entry (1). 5 to 6 observations.

| Element | Grade | Evidence |
|---|---|---|
| (a) series | PARTLY NAMED | "paired price-close RSP/SPY" (RSP L39); source not named |
| (b) unit | NAMED | dollars; ratio |
| (c) vintage | NAMED for closes | "Do not resolve a closing trigger from unsynchronised intraday prices" (RSP L45) |
| (d) confirmation operator | NAMED | "RSP close > $215.00 and paired price-close RSP/SPY > frozen 0.280497871" (RSP L39) |
| (d) ratio rounding | UNNAMED | threshold at 9 dp; the card's own illustration rounds to 6 dp ("0.288877", RSP L39) |
| (d) entry floor | UNNAMED (basis) | "RSP ≥ $215" (RSP L40, L68): operator differs from the confirmation's ">"; close or intraday quote not stated |
| (d) day colour | UNNAMED | "red RSP day" (LC L81; RSP L68). Illustrations treat colour as intraday change vs prior close ("RSP $217.15 +0.13% at 10:15, green", RSP L9), but no rule says so |
| (e) consecutiveness | N/A | |
| (f) reset | UNNAMED | "intact confirmation" (RSP L40) — whether the confirmation must be re-tested at each entry is not stated; "If the first qualifying opportunity is missed, return for rework" (RSP L68) — "missed" undefined |

### 2. Blind grade attempt
| Path | Reading |
|---|---|
| Prior close $215.00, entry-day quote $215.00 and red | Reader A ("intact" = re-test close > $215.00): broken, no entry. Reader B (confirmation MET 10/30 stays met; floor "≥ $215"): eligible |
| Computed ratio 0.2804976 | Reader A (unrounded): < 0.280497871, confirmation fails. Reader B (6 dp as the card's illustration: 0.280498): passes |
| Day up +0.05% at 10:00, closes −0.10% | Intraday reading: green at order. Completed reading: red day |

### 3. Revisable series
Not revisable. No finding.

### 4. Actionable life
Not computable: the letter states no entry deadline (only "Existing view ends 2026-12-18" as a time stop for a held spread, RSP L84).

### 5. Verdict
**BASIS-UNNAMED** (red-day definition; close-vs-quote basis and operator of the $215 floor; "intact confirmation"; ratio rounding; price source).

---

## GATE-TERRY-HYG-FOLLOW-01 — HYG Jan-15 76/73 put spread (TERMINAL for the spread)

**Letter:** LC L91; HYG card whole (no section named).
**Terminal:** "Terminal for the spread approval: FILLED DIFFERENTLY; the 76/73P ×5 entry stays closed" (HYG L6). An older block still reads "Approval: standing ... entry window to 2026-12-04" (HYG L7); L5 says the 11/27 capture supersedes it. Graded as written.
**Scope:** MIXED. In scope: HY OAS (FRED), HYG close. Broker leg: "broker debit ≤ $0.60". Event leg: the WQ-513 pair condition (LC L87).

### 1. Observation count and element audit
T1(a): 1 FRED cell. T1(b): 1 HYG close. Void: 5 FRED cells. Up to 7 observations.

| Element | Grade | Evidence |
|---|---|---|
| (a) series | NAMED | "ICE BofA HY OAS (FRED BAMLH0A0HYM2, mirror), first-published, one close > 344 bp" (HYG L38); HYG close "vendor" (source not named, minor) |
| (b) unit | NAMED by illustration | FRED prints percent; the conversion to bp is shown only by example ("FRED CSV `BAMLH0A0HYM2` 3.48", HYG L22) |
| (c) vintage | NAMED for T1, UNNAMED for void | T1: "first-published" (LC L91; HYG L38). Void: "HY OAS ≤ 330 on 5 consecutive closes" (LC L91; HYG L40) has no vintage; only a later fill block says "5 closes ≤ 330 on first-published HY" (HYG L5) |
| (d) operator, tie | NAMED | "> 344" (3.44 does not fire), "< $76.81", "≤ 330" |
| (e) consecutiveness | UNNAMED | "5 consecutive closes" — a missing or late FRED cell is not ruled. The owner's practice: "(the missing 11/10 cell counted as no break)" (HYG L13), then "the 11/10 cell, missing at my 11/13 pull, is now published at 330 ... my 11/13 and 11/16 blocks below said 3 of 5, corrected here" (HYG L11) |
| (f) reset | NAMED | T1 "cannot un-fire" (HYG L12); void list |
| entry clock | UNNAMED | "entry on any session after T1" — T1's observation date or its publication time. The owner had to supply a reading: "an entry today counts as 'after T1' because the cell published today" (HYG L22) |

### 2. Blind grade attempt
| Path | Reading |
|---|---|
| FRED first-published 3.44 [day d] | NOT FIRED; 3.45 → FIRED |
| FRED 3.45 first-published, later revised to 3.44 | FIRED (first-published governs T1) |
| HY 329 [11/9], no 11/10 cell, 330 [11/11], 320, 323, 325 | Reader A (missing = skipped): 5 consecutive, VOID. Reader B (missing = break): 4, not void. Reader C (wait for the cell): CANNOT GRADE until it posts |
| Void cells: first-published 331, revised 330 | Void leg names no vintage: one reader counts it, one does not |
| T1 cell for 11/5 posts 10:09 ET 11/6 | Reader A: 11/6 is "after T1" (observation date). Reader B: 11/6 is the session T1 became known, so the first session after T1 is 11/9 |

### 3. Revisable series
FRED's ICE BofA spreads can change after first print. T1 names its vintage; the void leg does not. Finding (void leg).

### 4. Actionable life
Registered 11/05. NYSE sessions 11/5 → 12/4 = 21. FRED cell lag 1 session ("the 11/5 cell lands about 10:30 ET 11/6", HYG L27). Run 1. One session. 21 − 1 − 1 − 1 = **18 sessions, 86%.**

### 5. Verdict
**BASIS-UNNAMED** (void-leg consecutiveness on a missing cell; void-leg vintage; "after T1" clock).

---

## GATE-TERRY-CRWV-AIFIN-01 — CRWV Feb-19 40/30 put spread on a green relief rally with CDS ≥ 1,200 bp

**Letter:** LC L101 (condition), LC L97 (consequence, which carries exit rules and the 12/01 settlements); CRWV card whole (no section named).
**Scope:** MIXED. In scope: CRWV close and colour (exchange close); CoreWeave 5Y CDS (DTCC public dissemination via LIQUID). Event legs, NOT graded: the loan clause ("prices at or inside its launch terms ... SOFR+325 or tighter AND an issue price of 98.50 or higher", LC L101 — reported terms, "VULCAN's CATALYSTS 12/03 row is the card's record", LC L97); "CoreWeave's earnings date read from its IR first"; broker debit ≤ $3.25.

### 1. Observation count and element audit
T1(a): close + prior close (colour) = 2. T1(b): 1 CDS read + its date + its basis conversion. Entry session colour: 2 more prices. Void: CDS < 1,000 read: 1. Total 6 to 7 observations.

| Element | Grade | Evidence |
|---|---|---|
| (a) CDS series | UNNAMED (conversion) | "LIQUID's latest CoreWeave 5Y CDS read ... ≥ 1,200 bp (clean basis, the basis the line was set on)" (LC L101). The source is DTCC ("DTCC via LIQUID's converter", CRWV L23); the conversion to a "clean" spread is not given. The card says it "runs 7–8 bp low vs ISDA" (CRWV L145). A stranger holding DTCC data cannot compute the figure the letter grades |
| (a) price series | PARTLY NAMED | "vendor daily bars re-pulled after 16:15 ET (`fetch.py`)" (CRWV L100) |
| (b) unit | NAMED | bp; dollars |
| (c) CDS vintage | UNNAMED | "latest" read — as of the trigger close, the order, or LIQUID's read of the slices? Prints are provisional ("cancels can arrive up to three business days late", CRWV L122). The card concedes: "The letter does not decide an entry made on a print later cancelled, and that goes to Will" (CRWV L122); "Whether a late-learned fire still leaves an order session is not settled on this card" (CRWV L146). §8e covers cancels after a fill only |
| (d) operators | NAMED | "close ≥ $48.00", "≥ 1,200 bp", "under 1,000 bp" (tie at 1,200 fires; at 1,000 does not void) |
| (d) colour | UNNAMED | "on a green session" (LC L101). Illustrations use change vs prior close ("+8.63% vs $44.15 [11/27] (green)", CRWV L122); no rule. The entry session must also be green (CRWV L42, L151), judged before its close |
| (e) freshness | PARTLY NAMED | "dated no more than 2 sessions before the entry"; "sessions" as NYSE sessions is named only for the exit ("the first regular NYSE session", CRWV L128) |
| (f) entry clock | UNNAMED | "entry on that session through 2026-12-11" (LC L101) on a trigger that completes at the close. The owner's reading: "'Entry on that session' (GATES) is read as the order session; the first eligible order after a close trigger is the next session" (CRWV L122) |
| (f) void read | UNNAMED | "LIQUID's CDS read under 1,000 bp (clean)" — "latest" or any print in the day is not stated |

### 2. Blind grade attempt
| Path | Reading |
|---|---|
| Close $48.00, +3% vs prior close; latest clean 5Y 1,200 dated the same day | FIRED |
| Close $47.99 green; CDS 1,250 | NOT FIRED |
| Close $51.03 green; 5Y prints 1,235 clean (11/30) and 1,196 clean at 15:34 ET (12/01); LIQUID has read only the 11/30 file at 16:20 | Reader A (latest known at grading): 1,235, FIRED. Reader B (latest executed before the close): 1,196, NOT FIRED. This is the card's own 12/01 history: "first written 16:2x EST as 'T1 FIRED, leg (b) PROVISIONAL' ... CORRECTED 16:3x EST — leg (b) NOT MET" (CRWV L144–L145) |
| Same day, clean 1,196, dirty 1,241 | Clean governs by the letter: NOT FIRED. A reader who cannot compute "clean" CANNOT GRADE |
| T1 met at the Fri 12/11 close | Reader A ("entry on that session"): the session is over; never actionable. Reader B (next session): Mon 12/14, but "the card lapses at the 12/11 close" (CRWV L42). Not actionable under either reading |
| T1 met 12/1; 12/2 opens green, turns red by 11:00 | Entry-session colour at order time vs at close: eligible at 10:00 under one reading, not under the other |
| Two 5Y prints in a day, 990 and 1,010 clean | "LIQUID's CDS read under 1,000" — VOID if any print counts; not void if only the latest (1,010) counts |

### 3. Revisable series
DTCC public dissemination prints are cancelled and corrected after the fact. The letter gives a dated basis for the line (clean column, CRWV L116) but does not say which vintage of the read resolves the entry. Finding.

### 4. Actionable life
Approved 11/25 13:15 ET; window "through 2026-12-11". NYSE sessions 11/25 → 12/11 = 12. Close lag 0 (the CDS read lag depends on LIQUID's cadence, which the letter does not fix). Run 1. One session (next-session reading). 12 − 0 − 1 − 1 = **10 sessions, 83%** under reading B, less 11/27 which TERRY excludes ("No entry on the 11/27 half-session", LC L97), so a T1 on 11/25 has no entry session. Under the literal reading A ("entry on that session"), **0 sessions, 0%**.

### 5. Verdict
**BASIS-UNNAMED** (CDS "clean" conversion method; "latest read" cutoff and vintage before a fill; "entry on that session"; green-session definition for trigger and entry; which read voids under 1,000).

---

## Places where the surface also showed me the owner's own grade

| Surface | What it showed |
|---|---|
| LC L61, L71, L81, L91, L101 | Condition cells carry state words: ORC-12 "Registered already above 50"; TERRY cards "NOT-FIRED" |
| PREDICTIONS.tsv L25–L28 | Status "OPEN" for REG-27 to REG-30; REG-28 checkpoint tallies "h=0 x=0 u=4" (2026-10-29 and 2026-11-06). Header comment lines L1–L2 report other rows' resolutions (REG-37, REG-34, REG-31, REG-32), not my gates |
| VX.tsv L12 | ORC-11 "RETIRED 2026-10-28 ... Alert never fired; Critical ... did not happen" |
| VX.tsv L13 | ORC-12 reads 10/28 → 12/01 and "GATE-ORC-12 state as of 2026-12-01: ALERT HELD" |
| VX.tsv L8 (pointer) | VX-ORC-07 "CRITICAL" (not one of my gates) |
| wq314b doc §10.1 | VX-ORC-04 grades (not one of my gates) |
| UNG § 2 L78, L81, L84 | "T1 FIRED 11/5", "FIRED 11/5 14:35 ET (KB-AEO-255, −0.279244 m/s)", "No void" |
| RSP L4, L9–L19 | CLOSED/DECLINED, retired; dated NOT-FIRED trigger states |
| HYG L4–L24 | "APPROVED FIRED", "FILLED DIFFERENTLY · OPEN", void clocks 2 → 3 → 4 → 0 of 5 |
| CRWV L5, L117–L152 | "APPROVED NOT-FIRED", 11/30 grade NOT FIRED, 12/01 grade FIRED then corrected to NOT FIRED |

The verdicts above test whether the letter can be graded, not whether the owner graded correctly. Where the owner's own record shows a reader having to construct a reading (HYG L11/L13/L22, CRWV L122/L145/L146), I cite it as evidence that the letter is silent, not as a grade.

## Files I read

| Path | Extent |
|---|---|
| `AGENTS/DAEDALUS/runs/2026-12-01_GATE_BASIS_04/LETTERS_C.md` | whole, 101 lines |
| `AGENTS/REGINALD/workbook/PREDICTIONS.tsv` | header lines 1, 2, 4 whole (line 3 first 80 characters); rows L25–L28 (REG-27 to REG-30), every field |
| `AGENTS/ORACLE/workbook/VX.tsv` | header line 1; rows L12 (VX-ORC-11) and L13 (VX-ORC-12), every field |
| `AGENTS/ORACLE/workbook/VX.tsv` row L8 (VX-ORC-07) | **pointer followed** (Watch leg "graded as VX-ORC-07"); field 3 truncated at 1,500 characters |
| `AGENTS/ORACLE/analysis/2026-10-09_wq314b-v5-observation-and-reset-rules.md` | whole, 220 lines (ORC-12's surface is the whole file; for ORC-11 the declared section is §8, and §2 O3/O4/O6 was a **pointer followed**. I read the rest for ORC-12, and flag where an ORC-11 point relies on text outside §8: ⚠️31 at L133 and §10.2 at L220) |
| `AGENTS/TERRY/setups/UNG_jan15-10-12C_polar-vortex-break_2026-10-31.md` | § 2 (L78–L84) plus L76 (last line of §1) and L86 (the paragraph after the table, read in the same view); heading list only for the rest |
| `AGENTS/TERRY/setups/RSP_jan215-225C_breadth-confirmation_2026-10-20.md` | whole, 98 lines |
| `AGENTS/TERRY/setups/HYG_jan15-76-73P_credit-follows-hedge_2026-11-05.md` | whole, 93 lines |
| `AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md` | whole, 159 lines |
| `AGENTS/REGINALD/research/EGBN/data/loan_level/` | **pointer followed** (REG-28 "Match keys"): directory listing, and the grep-matched lines for L02, L05, L11, L16 in `EGBN_criticized_over10M_by_quarter.tsv` and `build_loan_tables.py`; files not read whole |
| root `CLAUDE.md` | already loaded in session context; consulted only for the text of root rule #6 (UNG and RSP "red day" pointer) |

## Not checked

- `PROME/GATES.tsv`, owner STATUS files, earlier sweep reports, READER_A.md, READER_B.md, git history: not opened, as instructed.
- `AGENTS/TERRY/RISK_RULES.md` § "Breaking root rule #6": not opened; it may define day colour. The letters do not point to it for that purpose. The UNG card points only to "root rule #6".
- No market, FRED, DTCC, Polymarket, ECMWF or EDGAR data was pulled. I did not verify that the Polymarket December market structure has separate +25bp and +50bp outcomes beyond what VX L13 states, that SSB/VLY/HBAN/EGBN/BKU/ZION print the named lines in EX-99.1, that FRED or ALFRED keeps first-published vintages for BAMLH0A0HYM2, or how LIQUID's CDS converter works.
- UNG card outside § 2 (including § 7a, which the consequence cell cites) was not read.
- Business-day counts use the 2026 NYSE calendar from general knowledge (Thanksgiving Thu 11/26 closed, Fri 11/27 half-day, Veterans Day 11/11 open), not a calendar file.
- Whether the owners' grades were correct: out of scope.
