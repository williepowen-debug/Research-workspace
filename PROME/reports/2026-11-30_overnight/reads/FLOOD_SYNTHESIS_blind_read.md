# Blind read: `PROME/reports/2026-11-23_florida-flood-sweep/SYNTHESIS_2026-11-30.md` (with `CLAIMS_2026-11-30.md`)

**Reader:** independent adversarial reader spawned by PROME, read-only on the repository; this ledger is the only write. No commit, stage, pull, push or network. Started about 01:10 ET 11/30; ledger written 01:30 ET 11/30 (`date`). Job A (cold read of the synthesis alone) was done before any other file was opened.

**VERDICT: FIT AFTER FIXES.** The figures, dates and owners I sampled are right at their artifacts (36 claims checked, no wrong number found). But several sentences would mislead a reader acting on this text alone: overlapping loan-tape groups that look additive, two RED conflicts and one REGINALD conflict kept out of the text, one HOMER forecast with its condition dropped, the 2022 aid figure presented as river-flood aid, a missing caveat that runs the opposite way to the brief's framing, and a pending approval that contradicts "No decision is needed".

---

## BLOCKING findings

Each gives the sentence, the artifact, what I observed, and the replacement text, ready to paste.

### B1. The loan-tape table's groups overlap, and each rate rests on a few loans
- **Sentence:** the CMBS table (four rows) and "[F56] All of that delinquency predates the flood, and the screen excludes bank-held loans, agency apartment loans and private single-asset deals. [F57]"
- **Artifact:** `AGENTS/CREED/research/data/2026-11-29_dr4956_absee_county_summary.json`, `..._properties.tsv`; `AGENTS/CREED/workbook/KB.tsv`:152 (KB-CREED-147).
- **Observed:** recomputed the figures exactly: household-aid $3,808.0M, $36.1M late (0.95%); emergency-work-only $1,543.1M (Hardee $0, Flagler, Orange, Putnam, Seminole, Volusia), $96.3M (6.24%); basin $698.4M, $47.2M (6.76%). **The emergency-work-only row contains $619.9M of the basin row** (Volusia, Seminole, Flagler, Putnam); the river towns sit inside the basin row. A reader adding the rows gets about $6.0B; the true union is $5,429.6M. The basin's 6.8% is **three properties**: The Wymore 360, Altamonte Springs, $33.0M, 60-89 days late; Lake Hills Plaza, Eustis, $8.2M, 90+ days; Treasure by the Sea, Flagler Beach, $6.0M, 30-59 days (all on the 10/19 tapes). Most of the household-aid 0.95% is two loans that were past maturity and unpaid long before the flood: Hilton Melbourne, $24.5M, matured 6/1/2024; a Benchmark 2018-B8 office portfolio in Broward and Palm Beach, matured 7/1/2025. CREED's perimeter also excludes CRE CLOs, which the text omits.
- **Replacement** (replaces the sentence after the table, keeps [F56] [F57]):
  > [F56] The rows overlap and must not be added: four of the five river-basin counties (Volusia, Seminole, Flagler and Putnam, $619.9M) are also in the emergency-work-only row, and the river towns sit inside the river-basin row. Each late-payment rate rests on a handful of loans. The river-basin 6.8% is three properties: an Altamonte Springs apartment complex ($33.0M), a Eustis shopping plaza ($8.2M) and a Flagler Beach mobile-home park ($6.0M). Most of the household-aid 0.95% is two loans that had already reached their maturity date without being repaid: a Melbourne hotel ($24.5M, due 6/2024) and an office portfolio in Broward and Palm Beach (due 7/2025). All of that late payment predates the flood. The screen covers only loans sold into public bond pools: it leaves out bank-held loans, government-agency apartment loans, loan pools sold to private funds and private single-property deals. [F57]

### B2. RED's two files disagree on what doubles its 15%; the text shows only one
- **Sentence:** RED's tests table, row 1, "Meaning" cell: "With row 2: RED's 15% for visible bank effect moves to about 30%".
- **Artifact:** `AGENTS/RED/reports/2026-11-30_S73_florida-flood-counter-case.md`:96 ("items 1 and 2 together (no aid plus a measured delinquency jump)"); `PROME/inbox/processed/2026-11-30_from-RED_flood-argue-the-other-side.md`:31 (no aid plus heavy claims "**or** an ICE delinquency jump").
- **Observed:** the drafter logged this as conflict 1 in the claims file but kept it out of the text. The report is itself loose: its row 1 needs no aid AND heavy claims, but its line 96 summarises "items 1 and 2 together" as "no aid plus a delinquency jump", dropping the claims leg. Under the packet's wording a late-December delinquency jump alone would be enough. The first test is due in about four weeks, so the reader needs to know.
- **Replacement** (row 1 "Meaning" cell):
  > RED's two files disagree. Its full report says rows 1 and 2 together move its 15% for a visible bank effect to about 30%. Its summary to PROME says row 1 or row 2 alone would. RED has not settled it.
- **Add after the table** (before "Until a measured damage bill…"):
  > Under the looser wording, a Florida delinquency jump in ICE's late-December report would on its own be enough to double RED's odds of a visible bank effect. RED owns the wording; PROME is asking RED to settle it.

  (If PROME is not asking RED, drop the last clause.)

### B3. Odds from different questions and dates sit side by side, and two of them conflict
- **Sentences:** §4 "Expected" (REGINALD 80% / 20% / under 5%) and §C "RED's unscored odds: about 85% … about 50% Seacoast names a flood reserve in late January; about 15% …; about 10% the hiding signature. [F77]"
- **Artifact:** REGINALD `PROME/inbox/processed/2026-11-23_from-REGINALD_florida-flood-bank-exposure.md`:68-70; `RED-R`:92-95; `RED-P`:27-30.
- **Observed:** RED's four add to 160% and REGINALD's to about 105%; nothing says they answer different questions. More important: **RED's 50% that Seacoast names a flood reserve (11/30) stands against REGINALD's 20% that Seacoast or a southeast bank names a storm reserve or deferral program (11/23)**, with no cross-reference. RED's question is the narrower one (one bank) yet its odds are 2.5 times higher. The definitions also differ: RED's report counts "a flood or storm reserve **or qualitative factor**", while REGINALD's 80% treats "a qualitative weather line in the allowance discussion" as no event. REGINALD wrote before either declaration. The Seacoast reserve is RED's test row 3, the first bank test the reader will see (late January).
- **Replacement** (append to the §C odds paragraph, after [F77]):
  > These four do not add to 100%, because they answer different questions: the 85% and the 15% are the two sides of one question; the 50% and the 10% are separate questions. On Seacoast the two desks disagree. RED (11/30) gives about 50% that Seacoast names a flood or storm reserve in late January, and counts even a passing mention in its reserve discussion. REGINALD (11/23, before either declaration) gave about 20% that Seacoast or a southeast bank names a storm reserve or a deferral program, and treats a passing mention as nothing. Neither desk has reconciled the two figures.
- **Replacement** (§4 "Expected", after REGINALD's three figures, before [F59]):
  > (These overlap and are not meant to add to 100%.)

### B4. HOMER's 70% has lost its condition, and "forced sales by spring 15% to 20%" reads two ways
- **Sentence:** "HOMER (11/23): delinquency in flooded ZIP codes at least doubles, about 70%; forced sales by spring 15% to 20%; written before any declaration, not restated. [F32]"
- **Artifact:** `PROME/inbox/processed/2026-11-23_from-HOMER_florida-flood-home-values.md`:90 ("~70% … at least doubles from its pre-flood level in Nov–Dec data, **if a ZIP-level read is published at all**"); `…_followup-fannie-relief-correction.md`:34-35 ("Alternative: visible forced sales and a foreclosure-start rise by spring 2027 … ~15–20%"); `2026-11-29_from-HOMER_sunday-night.md`:8, :61-64.
- **Observed:** (a) the condition is dropped, and the next sentence says ICE's first read is statewide only, so the 70% may never become observable. (b) "Forced sales … 15% to 20%" can be read as 15% to 20% of homes; it is the odds of visible forced sales plus a rise in foreclosure starts. (c) HOMER saw DR-4957 on 11/29 and wrote "no band, grade or odds moved". That is a reaffirmation without reworking, not silence.
- **Replacement:**
  > HOMER (11/23): about 70% that mortgage late payments in the flooded ZIP codes at least double from their pre-flood level in November-December data, but only if anyone publishes ZIP-level figures, and ICE's first report will be statewide only. Separately, HOMER gives about 15% to 20% odds (a probability, not a share of homes) of visible forced sales and a rise in foreclosure filings by spring 2027. Both were written before either declaration. HOMER saw the second declaration on 11/29 and moved neither figure, but did not rework them. [F32]

### B5. The 2022 $101.1M was Hurricane Ian's whole household aid, not aid for the river flood
- **Sentence:** "After the 2022 records on the same gauges, FEMA approved $101.1M of housing aid to owners in those three counties. [F17]"
- **Artifact:** `RED-R`:35 (DR-4673-FL declared 9/29/2022; Volusia $78.2M, 37,072 valid registrations; Seminole $19.2M; Lake $3.7M); `RED-R`:30, :34 (records 10/09 and 10/11/2022).
- **Observed:** the sum is right (78.2 + 19.2 + 3.7 = 101.1). But DR-4673 was declared the day after Ian's landfall and nine days before the Sanford record. It paid for all of Ian's household damage in those counties: wind, rain and river (37,072 Volusia registrations is a hurricane-wide count). "After the 2022 records on the same gauges" invites the reader to take $101M as the price of a river flood like this one, and so as the size of the missing cushion. Which declaration it was is INFERRED from the date and RED's placement under "Ian in the St. Johns basin"; RED does not split river damage from wind damage, and cannot (RED-R:35, city field unavailable).
- **Replacement:**
  > In 2022 FEMA approved $101.1M of housing aid to owners in those three counties (Volusia $78.2M, Seminole $19.2M, Lake $3.7M). That aid came under the Hurricane Ian declaration of 9/29/2022, made before the river peaked on 10/09 and 10/11, so it paid for all of Ian's damage there, wind and rain as well as the river. It shows what is missing this time, not what the river alone cost. [F17]

### B6. A caveat that cuts the other way is missing: no household aid may mean less damage
- **Sentence:** §A, after "CORAL puts household aid for Seminole or Volusia by 12/31 at about 55%, unscored. [F18]". The text treats the missing aid only as a missing cushion: the whole story; "For" in §C, "The 2022 household-aid cushion is absent"; RED's "weak because".
- **Artifact:** `AGENTS/CORAL/research/2026-11-29_st-johns-records-dr4957-l1244.md`:38 ("consistent with damage assessments for Seminole and Volusia not yet complete, and equally with damage below FEMA's household-aid bar; I cannot separate the two from the record").
- **Observed:** the direction of this conditional is the owner's stated uncertainty, and the text drops it. Without it the reader takes "no aid" as bad news for borrowers only.
- **Replacement** (insert after [F18]):
  > CORAL's own caution: from the record so far, the missing household aid fits two opposite stories equally well. Either FEMA has not finished counting damage in Seminole and Volusia, or the damage there is below FEMA's bar for household aid. The first means more uncovered repair cost for households; the second means less damage than the river levels suggest.

### B7. REGINALD's limit on its 2022 comparison: the text shows only RED's sharpened version and hides that REGINALD has not corrected it
- **Sentence:** "After Ian (2022) and Michael (2018) the most concentrated local banks' charge-offs were 0.00% to 0.13%, but federal household aid was flowing then, which the record stretch lacks now. [F54]"
- **Artifact:** REGINALD 11/23 :58-62 (limit at :62: "wind and storm-surge events with wind insurance paying out and federal aid flowing … a slow inland river flood, where insurance cover is thinner"); `RED-R`:34-36, :102; claims file conflict 2.
- **Observed:** REGINALD's history has three rows. For two of them (Ian in Lee and Charlotte, and Michael) the limit is wind insurance paying out as well as aid, and that limit still stands. For the third, the St. Johns basin in 2022, RED shows it was a river flood too (flood excluded from home policies then as now), and the difference is household aid plus flood-insurance payouts. The text reduces all three to "aid was flowing", which understates the gap on the two hurricane rows. It also does not say that REGINALD's own wording is unrestated. The brief asked for this conflict to be represented. It is not in the text.
- **Replacement:**
  > After Ian (2022, Lee and Charlotte counties) and Michael (2018) the most concentrated local banks' charge-offs were 0.00% to 0.13%. Banks along this same river kept past dues under 2% after its 2022 records (FDIC filings, REGINALD 11/23). That comfort is weaker than it looks. Ian on the Gulf coast and Michael were wind and storm-surge storms in which home insurers paid for wind damage; home policies do not pay for this river flood. On the river in 2022, home policies did not cover the flood either, but FEMA approved about $101M of household aid there (see section A) and flood insurance paid claims, while this time the record stretch has no household aid yet. REGINALD's own written caveat still calls the 2022 river event a wind-and-surge storm. RED says that is wrong for the river, and REGINALD has not yet corrected or restated it. [F54]

### B8. Seacoast's "record stretch" figure is whole counties, and half of it is Lake
- **Sentence:** "…10.18% ($1,710.2M) on the record stretch, and about 35.68% in five DR-4956 household-aid counties (6/30/2026). [F51]"
- **Artifact:** `PROME/inbox/processed/2026-11-25_from-CORAL_deland-record-forecast-exposure.md`:50 ("a county is not the river reach (most of Lake's deposits sit far from the river)"); `LEDGER`:44-49 (Lake $856.6M, Seminole $514.8M, Volusia $338.7M); `AGENTS/REGINALD/workbook/KB.tsv`:344 (ML-REG-313: the five are Brevard, Indian River, St. Lucie, Martin, Palm Beach).
- **Observed:** the figures are right. But Lake is 50.1% of the $1,710.2M; Lake has neither declaration, and its deposits mostly sit far from the river. "On the record stretch" reads as deposits beside the flooded river, which overstates exposure by the reach. The text names six DR-4956 household-aid counties, so "five" is a puzzle without the names (Okeechobee is the one left out). "About 35.68%" is false precision.
- **Replacement:**
  > …10.18% ($1,710.2M) in the three whole counties of the record stretch, half of it in Lake ($856.6M), which has neither declaration and whose deposits mostly sit far from the river (Seminole $514.8M, Volusia $338.7M); and about 36% in five of the six DR-4956 household-aid counties (Brevard, Indian River, St. Lucie, Martin and Palm Beach) (all 6/30/2026). [F51]

### B9. "No decision is needed" contradicts a pending approval buried in the last table
- **Sentences:** whole story, "**No decision is needed from you on this brief.**"; §E last row, "a standing read of Sanford and Daytona airports (needs your approval; PROME has not put it to you)".
- **Artifact:** `PROME/inbox/processed/2026-11-29_from-MARCO_sunday-night.md`:66, :87 ("Only Will can approve it (Tier 2)"); claims file F85 (not on `WILL_QUEUE.md`).
- **Observed:** the reader is told twice that nothing needs him, while the last table names something only he can approve. The house rule puts decisions at the top, registered before they are shown. It is optional and small, but it is his.
- **Replacement** (whole story, last sentence):
  > **No flood decision is needed from you now.** One small optional request is waiting and is not yet on your decision list: MARCO asks to start reading passenger traffic at the Sanford and Daytona Beach airports, the only airports in the flooded stretch, with a tool it already has. PROME will register it and bring it to you separately.
- **Replacement** (§E last row, first cell):
  > Voter-roll county read; MARCO's proposed airport read at Sanford and Daytona Beach (awaiting your approval, see the top)

  (PROME must register the WILL_QUEUE row before this is shown, or drop the item from this brief.)

### B10. The "past dues above 1%" mind-changer may already be met at two basin banks, with no flood effect
- **Sentence:** §4, "**What would change it:** … past dues above 1% of loans at Seacoast or a basin bank on 12/31, …"
- **Artifact:** REGINALD 11/23 :31-32 (problem loans, defined at :7 as 30-89 days plus 90+ days plus nonaccrual, over gross loans: Mainstreet 1.27%, United Southern 1.67%, 6/30/2026); :72.
- **Observed:** this is REGINALD's own trigger, relayed faithfully. But two basin banks were already above 1% on the broader measure before the flood. The past-due-only part is not separated, so whether they are above 1% on past dues alone is UNKNOWN. A reader who sees Mainstreet at 1.3% on 12/31 would take it as flood transmission. RED's "basin banks' past dues stayed under 2%" in 2022 has the same problem: under 2% does not mean under 1%.
- **Replacement:**
  > …past dues above 1% of loans at Seacoast or a basin bank on 12/31 (two basin banks were already above 1% before the flood on a broader measure that also counts loans no longer earning interest: Mainstreet 1.27% and United Southern 1.67% at 6/30/2026; for them the sign is a rise from their own pre-flood level, not the 1% line), …

### B11. The only number on the southeast is stale and is not marked stale
- **Sentence:** §E row 1, "(CORAL: 15% that the 11/24-26 rain proves a large insured event)".
- **Artifact:** `PROME/inbox/processed/2026-11-25_from-CORAL_declaration-confirmed-and-flood-watch.md`:107 (written 11/25; "the heavy cells fall on **undeclared** metros"; defined as NFIP Florida claims dated 11/24-26 above the ~1,120 of 11/01-03).
- **Observed:** Broward got household aid on 11/26, which is FEMA finding household damage there (LEDGER A4). The text flags staleness for CORAL's insurance views, HOMER, REGINALD and CREED, but not for this one. RED names the southeast as its weakest flank, and this 15% is the only figure on it.
- **Replacement:**
  > (CORAL, 11/25: 15% that the 11/24-26 rain proves a large insured event, meaning more Florida flood-insurance claims dated 11/24-26 than the roughly 1,120 of 11/01-03. Written before Broward got household aid on 11/26, and not restated since.)

### B12. The whole story and section C rate RED's case differently for the same segment
- **Sentences:** whole story, "the red team's case … is strong for listed banks, weak for small local banks and South Florida"; §C, "the case is 'moderate at best'". [F5] [F75]
- **Artifact:** `RED-P`:7 ("weak"); `RED-P`:32 and `RED-R`:98 ("MODERATE at best").
- **Observed:** RED's own files use both words. The text uses "weak" in its first paragraph and "moderate at best" later, with no explanation. The claims file tags F5 VERIFIED although its two cited lines disagree. That tag should be RELAYED, with the conflict named. "Weak" makes the counter-case look softer in exactly the segment (small banks, South Florida) where the reader's hypothesis has the most room.
- **Replacement** (whole story):
  > …the red team's case that most of the loss never reaches a bank is, by its own rating, strong for listed banks and at best moderate for small local banks and South Florida (its short summary calls it weak there); …

---

## NON-BLOCKING findings

1. **Terms used before they are explained:** "Treasure Coast" (Indian River, St. Lucie, Martin); "red team" and "RED" (the desk assigned to argue against the hypothesis); "listed bank" (shares traded on an exchange); "unscored"; "mind-changer" (§4); "the hiding signature" (§C, defined only by RED's row 5); "special servicing" (F69); "Citizens" (the state-backed home insurer); "FHA"; "ICE" (a mortgage-data company); "problem loans" (Amerant).
2. **Shutdown odds lack their date and source:** add "(Polymarket 25.5%, Kalshi 25%, 11/29, ORACLE)". `PIP/2026-11-29_from-ORACLE_sunday-night.md`:24.
3. **Flood-insurance take-up is a ratio, not a share of homes.** In the same FEMA file Flagler's in-zone rate is 115% (`RAW-P`). So "57.4% … carry federal flood insurance" claims more than the measure supports. Suggested: "about 57 federal flood policies per 100 homes inside Volusia's mapped flood zone (FEMA's ratio of policies to homes, 8/03/2026)".
4. **CORAL's 11/27 views are dated after DR-4957 (declared 11/26), yet the text says they were not restated since DR-4957.** The fleet found DR-4957 only on 11/29 (CORAL 11/27 packet: zero mentions of 4957; `dds.json` lastRefresh 11/28). Add "(the fleet first saw DR-4957 on 11/29)" to [F26] and [F61].
5. **The §C "For" list includes "The 2022 household-aid cushion is absent".** That argues for a larger loss to borrowers, not for hiding. Move it, or reword as "more of any loss may reach borrowers, which is what a bank would then have to account for".
6. **Seacoast's Ian reserve is missing RED's own limit:** "Ian's worst damage fell in Lee and Charlotte, at the edge of Seacoast's footprint" (`RED-R`:50). Add to the "Weak because" sentence: "and Ian barely touched Seacoast's own lending area, so its $2.1M reserve cost it little".
7. **Mainstreet's line has no date**; add "(6/30/2026)". Amerant's "problem loans" needs its basis: late by 30 days or more, plus loans no longer earning interest, over all loans.
8. **§E "Household aid … Watch to 12/07"**: 12/07 is WALTER's watch; CORAL's and RED's horizon is 12/31. Say "WALTER watches to 12/07; CORAL's odds run to 12/31".
9. **TERRY's 11/27 agreement echoes a CORAL line ("losses fall on uninsured households") that CORAL itself downgraded to a hypothesis on 11/23** (claims file, "not carried" row 1). Add "(a view, not a measurement)".
10. **Silver Pines is in Rockledge, Brevard (the Cocoa gauge), not on the Sanford-DeLand record stretch.** Say so, so the reader does not take it as a sample of the record-flood homes. The lenders named are originators, not necessarily today's holders (DEWEY 11/23).
11. **Zillow's index is smoothed, and October predates the river records** (HOMER 11/23 :48: "a flood shows late and diluted"). Add both to [F28].
12. **Seacoast's southeast deposit share is not shown:** 44.2% ($7.43B) in six southeast counties including Broward (REGINALD 11/23 :11). Relevant now that Broward has household aid.
13. **Claims-file tag hygiene:** F5 should be RELAYED with the "weak" against "moderate" conflict named (B12); F17 should note that DR-4673 was Ian-wide (B5); F59 does not note that the three odds are not exclusive.

---

## Sampled claims (36)

| # | Claim in synthesis | Artifact opened | Observed | Verdict |
|---|---|---|---|---|
| F1 | Records broken 11/28; above late 11/29 | `RAW-D/stageflow_summary.txt`:2-5; CORAL-R:9-10 | 9.12/9.13 Sanford, 6.43 DeLand at 21:30 ET 11/29; first exceedances 06:15 and 09:00 ET 11/28 | Right; tag honest |
| F2 | Household aid only in 7 counties, none on record stretch | `dds.json` parsed | IH true: Brevard, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie (4956); Brevard, Broward (4957) | Right; VERIFIED honest |
| F6 | 9.13 at 22:30 ET, 6.43 at 23:30 ET | raw file ends at 21:30 ET; 22:30/23:30 are PROME's unsaved read | Consistent with the raw trend; cannot be re-checked at a file | RELAYED honest |
| F7 | Sanford ~9.2 to 12/03; DeLand 6.6 12/02-12/04 | stageflow :3, :5 | Matches | Right |
| F8 | Cocoa crest 18.77 11/21; forecast above 17.2 to 12/07 | stageflow :8-9; CORAL-R:12, :15 | 18.77 at 06:30Z 11/21; 17.6 on 12/07 | Right; proxy labelled (good) |
| F10 | Astor 4.47 11/27; line 4.5; forecast 4.4 | stageflow :6-7; CORAL-R:11 | Matches | Right |
| F13 | 4956 declared 11/24 from 10/31; 4957 11/26 from 11/16 | `dds.json` | Matches | Right |
| F14 | County table | `dds.json`; CORAL-R:23-32 | Every IH/PA flag matches (St. Lucie IH no PA; Hardee PA no IH; Lake absent) | Right |
| F15 | 0 registrations, 0 projects | CORAL-R:33 | Matches | Right |
| F16 | $10M state loans, 21 counties | CORAL 11/25 DeLand :34 | Matches | Right |
| F17 | $101.1M 2022 owner aid | RED-R:35 | Sum right; it is DR-4673 (Ian-wide) | Figure right, framing misleads (B5) |
| F18 | CORAL 55% by 12/31 | CORAL-R:68 | "at least one of Seminole or Volusia", 55% | Right; caveat at :38 dropped (B6) |
| F20 | Take-up 11.1/4.0/2.5; 57.4/47.1/23.7 | `RAW-P` recomputed | Matches; Flagler in-zone 115% | Right; basis note (N3) |
| F22 | 1,157 claims, 745 Brevard, $4.84M | CORAL 11/25 decl :32 | $4,844,412 on 213 claims; file 11/16 | Right |
| F24 | Shutdown ~1 in 4 | ORACLE 11/29 :24 | 25.5 / 25 | Right; date missing (N2) |
| F25 | CORAL Citizens 70% (11/27), 85% (11/23); 80% direction | CORAL 11/27 :43; 11/23 :37-38 | Matches | Right |
| F26 | Not restated since DR-4957 | CORAL 11/27 has 0 mentions of 4957 | True, but dating confuses (N4) | Right |
| F28 | Zillow Oct YoY | HOMER 11/23 :48 | Matches; "smoothed" caveat dropped | Right (N11) |
| F31 | CORAL 75% within 2 points | CORAL 11/27 :45 | Matches | Right |
| F32 | HOMER 70%; 15-20% | HOMER 11/23 :90; follow-up :34-35; 11/29 :8 | Condition "if a ZIP read is published" dropped; 15-20% is odds | Mis-stated (B4) |
| F33 | FHA pause ~2/22; ~2/24 likely for six DR-4957 counties | HOMER 11/25 :80-81; 11/29 :63 | Matches, INFERRED flagged | Right |
| F34 | Servicers 90 more days to ~5/22 | HOMER 11/25 :82 | Matches | Right |
| F42 | 14 association claims, 11 Brevard, $0 | CORAL 11/25 decl :34 | Matches | Right |
| F51 | Seacoast 12.4%/$2.09B; 10.18%/$1,710.2M; 35.68% | REGINALD 11/23 :11; CORAL 11/25 :50; LEDGER :44-49; KB:344 | Figures right; Lake is half of $1,710.2M | Framing (B8) |
| F52 | USCB 347%, OPHC 504%, AMTB 2.96% | REGINALD 11/23 :12-15 | Matches, 6/30/2026 | Right |
| F53 | Mainstreet 92.1%, construction 97% | REGINALD 11/23 :31 | Matches; problem loans 1.27% | Right; date missing (N7); see B10 |
| F54 | Charge-offs 0.00-0.13%; aid flowing then | REGINALD 11/23 :58-62; RED-R:34-36 | Figures right; limit restated as RED's, REGINALD's unrestated wording hidden | Unfair representation (B7) |
| F55 | Mind-changer met 11/24, no view moved | KB:357 ("MET on 11/24") | Matches (RED says 11/25 = read date) | Right |
| F56 | CMBS $3,808.0M 0.95%; $1,543.1M 6.24%; $698.4M 6.8% | CREED JSON recomputed; KB:152 | All reproduce to $0.1M; rows overlap by $619.9M | Figures right; table misleads (B1) |
| F57 | Pre-flood; exclusions | KB:152; TSV maturities | Confirmed pre-flood; CRE CLOs omitted | Right (B1) |
| F59 | REGINALD 80/20/<5 | REGINALD 11/23 :68-70 | Matches; 20% conflicts with RED's 50% | Right; unreconciled (B3) |
| F64 | MARCO 80%, 85%, restated 11/29 | MARCO 11/29 catch-up :14; sunday-night :67, :87 | Reaffirmed after DR-4957 reconciled | Right |
| F69 | Re-default 12% to 20% | CREED 11/30 packet :6 | Matches; Trepp, one publisher | Right |
| F71 | Silver Pines 6 of 10 non-bank; at least 4 FHA | DEWEY 11/23 :12-28 | Matches; originators, not holders | Right (N10) |
| F73 | Seacoast $2.1M Ian reserve, released Q4 | RED-R:45-47, :50 | Matches; RED's "edge of footprint" limit dropped | Right (N6) |
| F77 | RED 85/50/15/10 | RED-R:92-95; RED-P:27-30 | Matches; report's 50% includes "qualitative factor", packet's does not | Right; blending (B3) |
| F78 | RED test row 1 "with row 2" | RED-R:83, :96; RED-P:31 | Report "together", packet "or"; report :96 itself drops the claims leg | Conflict hidden (B2) |
| F81 | TERRY NO CARD; 11/27 agreement | TERRY NOTE 11/27 :124; 11/25 :68; 11/24 :66; TABLE 11/29 :10-16 | Matches | Right (N9) |
| F83 | Three flood packets unread | `ls AGENTS/TERRY/inbox/` + grep | Exactly those three; a fourth unread packet (CREED T-04) is not flood | Right |
| F5/F75 | "weak" / "moderate at best" | RED-P:7 vs :32; RED-R:98 | RED's files disagree; text uses both | Inconsistent (B12) |

## Checks of my own (not made by the drafter)

1. **CMBS overlap and loan count.** Rebuilt the three groups from the per-county JSON. The emergency-work-only group contains $619.9M of the basin group; the union of the three is $5,429.6M, against the $6.0B a reader gets by adding. Listed the late loans from the property TSV: the basin's 6.8% is three properties; the household-aid 0.95% is mostly two loans that matured unpaid in 2024 and 2025. That strongly confirms "predates the flood" for those two. → B1.
2. **Take-up basis.** Read all seven counties in the raw FEMA file: Flagler in-zone is 115%, so the measure is a ratio of policies to homes, not a share of homes. → N3.
3. **The 1% mind-changer against the pre-flood level.** REGINALD's own table has Mainstreet at 1.27% and United Southern at 1.67% problem loans at 6/30/2026, so the trigger can fire with no flood effect. → B10.
4. **Dating of CORAL's 11/27 views against DR-4957.** grep of CORAL's 11/27 packet for "4957": 0 hits; `dds.json` DR-4957 rows lastRefresh 11/28. "Not restated since DR-4957" is true but reads wrong next to an 11/27 date. → N4.
5. **Odds arithmetic.** RED: 85 + 15 = 100 on one question; 50 and 10 are separate questions; the total of 160 is shown unlabelled. REGINALD: 80 + 20 + under 5 are not exclusive. RED's 50% against REGINALD's 20% on Seacoast, with different definitions. → B3.
6. **Where Seacoast's record-stretch deposits sit.** Lake $856.6M / $1,710.2M = 50.1%; Lake is in neither declaration, and CORAL says its deposits are mostly far from the river. → B8.
7. **What the 2022 aid paid for.** DR-4673 was declared 9/29/2022, nine days before the Sanford record, with 37,072 valid Volusia registrations: a hurricane-wide figure, not a river-flood one. → B5. (That DR-4673 is the Ian declaration is INFERRED from its date and RED's placement; RED does not name it.)

**House rules:** no positions, option expiries, tickers or trade construction found (grep for put, call, position, expir, ticker). Section D stays on what TERRY said and read.
