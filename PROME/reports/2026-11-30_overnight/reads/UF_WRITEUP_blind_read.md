# FROZEN 2026-11-30 — a reader's ledger, a record of the write-up as it stood that night, not maintained; ranges it quotes were corrected later that day (WRITEUP.md line 44). Independent read: United Fidelity final write-up (WRITEUP.md + CLAIMS.md)

**VERDICT: FIT AFTER FIXES.** The figures are mostly right and the drafter's tags are mostly honest. But five places would mislead Will: the loss-bounds sentence reads backwards, the acquirer's discount appears as First Citizens' exposure, the two sets of 15% to 20% odds can be added to more than 100%, "the owners' own" book overstates what is established, and the 1.49x figure has no dates. It also leaves out what the label "critically undercapitalized" means: a closing required within 90 days. Twelve blocking fixes follow, each with replacement text.

**File under review:** `PROME/reports/2026-11-30_united-fidelity-final/WRITEUP.md` and `CLAIMS.md` (both untracked, mtime 2026-11-30 01:08). **Reader:** independent adversarial reader launched by PROME, 2026-11-30, read-only. My only write is this file. **Network:** none. **Tags:** VERIFIED (checked by me at the artifact) · INFERRED · SEARCH-NOT-FOUND · UNKNOWN. **Directive:** I extracted the text from the saved PDF myself (sha256 prefix `cf7a93a5696759ad`, which matches CLAIMS) and read all 15 pages.

**Order of work:** Job A (cold read of WRITEUP.md only) came first. Its findings are merged into the lists below and marked [A].

---

## BLOCKING findings

### B1 [A]: The loss-bounds sentence reads backwards and has no basis (C45)
- **Sentence (§2 Inferred):** "If the venture stakes are worth nothing the loans lost 33% to 46%; if half, 50% to 63%; if all, 67% to 80% [C45]."
- **Artifact:** `OUT/HOLDCO-AND-HUD-CHECK_2026-11-28.md` line 66.
- **Observed:** I reproduced the arithmetic: the shortfall is $2.22B (FDIC $1.83B plus equity $0.39B) to $2.6B (the discount), less $167M of securities losses that PROME never read. That leaves $2.053B to $2.433B against $3.05B of net loans and $1.03B of ventures. Ventures at zero gives (2.053−1.03)/3.05 = 33.5% and (2.433−1.03)/3.05 = 46.0%, so the figures are right. A cold reader, though, takes "ventures worth nothing → loans lost least" as a contradiction, because the sentence never says the shortfall is being *split* between the two pools. The basis (whose shortfall, what denominator), the unread $167M input and the source's own limits (the discount includes the buyer's margin; the FDIC cost is a closing-day estimate) are all missing from the text. CLAIMS names only the $167M.
- **Replace with:** "- How much the loans lost, as rough arithmetic only (PROME, 11/28): measured against the bank's 9/30 books, the shortfall is $2.22B (the FDIC's $1.83B cost estimate plus the bank's $0.39B of 9/30 equity) to $2.6B (First Citizens' purchase discount), less $167M of securities losses nobody here has checked. How much of that falls on the $3.05B of loans depends on what the $1.03B of venture stakes was worth. If the stakes were worth nothing, they absorb $1.03B of the shortfall and the loans lost 33% to 46% of their book value. If the stakes kept half their value, the loans lost 50% to 63%. If they kept all of it, the loans lost 67% to 80%. Limits: the discount includes First Citizens' own margin, balances may have moved before the closing, and the FDIC's cost is a closing-day estimate [C45]."

### B2 [A]: First Citizens' discount appears as First Citizens' exposure, and "$2.2B unexplained" mixes bases (C58, C59; CLAIMS conflict 8 not carried)
- **Sentences:** §4 row "First Citizens (acquirer) | Asset discount about $2.6B, ... | "Subject to adjustment"; about $2.2B of the discount is unexplained until the purchase agreement posts [C58][C59]". Also §5: "losses stay with the FDIC fund, First Citizens' discount and the parent's creditors".
- **Artifacts:** `OUT/CHECK_2026-11-28.md` line 15; `REG-RPT` line 25; `INB/2026-11-27_from-REGINALD_united-fidelity-failure.md` line 44.
- **Observed:** The discount is the price cut First Citizens *received*. It cushions the buyer and is not a loss the buyer bears. In a table titled "Who else is exposed", with the $2.6B in the Exposure column, a reader concludes the opposite. REGINALD's 11/29 "$2.2B to be explained" is $2.6B less the $362.5M of Q3 charge-offs. Those charge-offs were already off the books before 9/30, so the subtraction mixes bases. REGINALD's own 11/27 bridge, which the drafter lists as conflict 8 and then leaves out of the text, is discount $2.6B less equity $0.39B = $2.21B against the FDIC's $1.83B, a gap of about $0.4B that "is not reconcilable from public data". The text carries the weaker figure without attribution and drops the conflict.
- **Replace the §4 row with:** "| First Citizens (acquirer) | Bought substantially all assets at about $2.6B below their book value, with no deposit premium and no loss-share mentioned; took $4.5B of deposits and $3.1B of loans. The discount cushions First Citizens: it loses money only if the assets prove worse than the discount allows | Estimates "subject to adjustment" (First Citizens release, 11/27). The discount less the bank's 9/30 equity ($0.39B) is about $2.21B, against the FDIC's $1.83B cost estimate; REGINALD (11/27) finds the roughly $0.4B difference cannot be reconciled from public data until the purchase agreement posts [C58][C59] |"
- **Replace in §5:** "losses stay with the FDIC fund, First Citizens' discount and the parent's creditors" → "the losses stay with the FDIC's insurance fund, the bank's owners and the parent's creditors (First Citizens is cushioned by its $2.6B purchase discount)".

### B3 [A]: Two 15% to 20% alternatives sit beside one 80%, with no horizon or question (C80, C81; CLAIMS conflict 7)
- **Sentences (§5 Forward view):** "REGINALD puts no transmission Monday at about 80% ... The meaningful alternatives: a broad small-bank sell-off ... (about 15% to 20% on 11/29); or real spread ... (also about 15% to 20%, REGINALD on 11/27)".
- **Artifacts:** `REG-RPT` line 121 (11/29: Monday only, 80% against 15–20% broad sell-off); `INB/2026-11-27_from-REGINALD_united-fidelity-failure.md` lines 54–58 (11/27: "1 to 4 weeks", "through 12/28", about 80% one-bank event against about 15–20% visible spread).
- **Observed:** REGINALD gave two separate 80/20 pairs on two different questions and horizons. The text keeps one 80% and both alternatives, so 80 + 15–20 + 15–20 comes to more than 100%. The 11/27 pair's horizon (to 12/28) is missing. The drafter's claim that the two were "kept separate" is true of the dates but not of the meaning.
- **Replace the sentences from "REGINALD puts no transmission Monday" through "(also about 15% to 20%, REGINALD on 11/27) [C81]." with:** "REGINALD has given two separate sets of odds, on different questions and dates, and they should not be added together. On 11/27, for the four weeks to 12/28: about 80% that this stays a one-bank event, and about 15% to 20% that visible spread appears (a default on a Pedcor or Birge & Held housing bond, a second regulatory action or failure at an apartment-heavy small bank, or a listed lender naming these sponsors). On 11/29, for Monday's session alone: about 80% that Monday shows no spreading on his test above, and about 15% to 20% that small-bank shares fall broadly with no deposit cause named, which he would log as unexplained selling, not spread. Separately he puts about 75% on 2026 ending at seven failures, so about 25% on an eighth; an eighth that is one of the four tiny banks in §4 would change nothing in his view. None of these odds is in a graded record [C80][C81]."

### B4 [A]: "Tie to its owners" and "the bad book was the owners' own" are stated as control. The evidence is a mailing address on 46% of loan dollars (C4, C79; CLAIMS conflict 6)
- **Sentences:** summary "Nearly nine in ten of its loans were on apartments, and the borrowers matched so far tie to its owners or to an allied Indianapolis developer, Birge & Held [C4]." and §5 "because customer deposits moved whole, the buyer is large and the bad book was the owners' own [C79]."
- **Artifacts:** `SYN` line 85 (46% matched, 53.6% unmatched, origination dollars, "not the nonaccrual set"); `OUT/NAPLES-CHAIN_2026-11-29.md` line 29 ("'Pedcor' in our sample is an address, not control ... UNKNOWN for the other properties").
- **Observed:** The text's own §2 Unknown ("Who controls the other buyers, so whether these were insider loans") contradicts the §5 reason. CLAIMS C4 carries the "address, not control" limit, but the text drops it. A reader concludes the owners lent to themselves across the book and that containment follows from that. That is the anti-laundering case: if this turned out to matter, Will would say "you didn't tell me".
- **Replace the summary sentence with:** "Nearly nine in ten of its loans were on apartments. The loan dollars we could match to properties (46% of its 2021–2025 apartment lending) all tie, by mailing address, to its owners' Pedcor group or to an allied Indianapolis developer, Birge & Held. An address is not proof of control, so lending to insiders is established only for the two projects named in the parent's 2021 offering circular [C4][C32]."
- **Replace in §5:** "and the bad book was the owners' own [C79]" → "and the bad loans sat with this bank and tie, by address, to one related group of sponsors rather than to apartment lending at large; who controls most of those borrowers is unknown [C79][C48]".

### B5 [A]: The 1.49x / 1.47x figures have no dates and no conclusion (C43, C44)
- **Sentence (§2 Inferred):** "On 23 sample properties ... debt at origination is 1.49 times county assessed value, or 1.47 times; both figures rest on earlier loans being repaid at sale, and no release was read [C43]. County values understate these buildings: ..."
- **Artifacts:** `READ2C` lines 23–26 and 31; CSV recompute.
- **Observed:** I reproduced the arithmetic from the CSV myself: n 23, debt $1,336.32M, county $864.96M, 1.545; less $46.815M gives 1.491; less a further $14.275M gives 1.474. VERIFIED. What the text leaves out: the two sides carry different dates (loans made 2021–2025, mostly 2022–23, against mostly 2026 assessor rolls); balances and the Q3 write-offs are not netted; "release" means a lien payoff record, but the same text elsewhere uses "release" for a press release; 1.47x differs from 1.49x by a second (Emerson) refinance. The paragraph ends without saying what the figures show, so a cold reader takes away "loans were 49% above property value".
- **Replace both sentences with:** "- On 23 sample properties matched to the bank's loans by census tract, the loans as made (2021 to 2025, mostly 2022 and 2023) add up to 1.49 times the properties' latest county tax values (mostly the 2026 rolls), or 1.47 times if a second refinance was also paid off. Both figures assume an earlier loan was paid off at a sale; no payoff record was read. These are not current balances: repayments and the Q3 2026 write-offs are not netted. County values understate these buildings: recorded 2022–2023 sale prices on three of them ran 1.59 to 1.85 times county value, and the bank lent 0.90 to 0.93 times those prices; but those were peak prices between co-investors, mostly lent by this bank. So these figures do not show whether the buildings are worth more or less than the loans today. No current value is public [C43][C44]."

### B6 [A]: "Membership in either proves no distress" can be read two ways (C68)
- **Sentence (§4):** "**The weak-bank pool: two separate populations at 9/30/2026, excluding United Fidelity. Membership in either proves no distress** [C68]."
- **Observed:** A cold reader can take it as "membership proves there is no distress", the opposite of the meaning. The wording is DEWEY's (POOL lines 10, 180), and CLAIMS relays it faithfully.
- **Replace with:** "**The weak-bank pool: two separate groups of banks at 9/30/2026, not counting United Fidelity. Being on either list does not by itself mean a bank is in trouble** [C68]."

### B7: "It does not mention brokered deposits" is literally true and misleading (C41; CLAIMS conflict 4 missing from the text)
- **Sentence (§2 Established):** "It does not mention brokered deposits [C41]."
- **Artifact:** PDF p.6 Art. V(2)(b)–(c); p.13 Art. XIII(2); `READ2C` line 85; `SYN` line 29.
- **Observed:** The word "brokered" has 0 matches (VERIFIED). But the directive capped total deposits at the 9/17 level, and capped the rates on new or renewed deposits at the highest documented rate in the local market (V(2)(b)). Separately, 12 CFR 337.6 bars an undercapitalized bank from taking or rolling over brokered deposits, with no waiver available (SYN line 29). A reader would conclude the regulator left brokered funding alone. CLAIMS conflict 4 (when that bar began) appears nowhere in the text.
- **Replace with:** "It does not use the words "brokered deposits". But it capped total deposits at the 9/17 level and capped the rates on new or renewed deposits at the highest documented rate in the bank's local market, which limited how it could replace maturing brokered money (inferred). Separately, a federal rule bars an undercapitalized bank from taking or rolling over brokered deposits, with no waiver available. When that bar began for this bank is not stated anywhere; it is inferred to be no later than 9/29, not the 10/30 we said on 11/16 [C41]."

### B8 [A]: HOMER's caveat on small banks is dropped and its measure is mislabeled (C76)
- **Sentence (§5):** "HOMER finds bank apartment-loan delinquency outside United Fidelity flat in Q3, 1.405% to 1.424% [C76]."
- **Artifact:** `AGENTS/HOMER/reports/2026-11-27_united-fidelity-multifamily-read.md` lines 9–10.
- **Observed:** The 1.405%→1.424% figure is past due *plus nonaccrual*, not delinquency. That matters here, because United Fidelity's signature was loans that stopped accruing with no lateness at all. HOMER's very next line names "one soft spot to watch: banks under $10B": 1.027% to 1.230%, with five banks carrying 68% of the rise in 30-to-89-day lateness. That is a caveat on the containment reading, and the text drops it. HOMER is also never introduced.
- **Replace with:** "HOMER, the housing desk, finds bank apartment loans that are late or no longer accruing, outside United Fidelity, flat in Q3 2026 (1.405% to 1.424% of balances). The one soft spot is banks under $10B, up from 1.027% to 1.230%, with five banks carrying 68% of that group's rise in 30-to-89-day lateness [C76]."

### B9 [A, own check]: "Critically undercapitalized" is given as a label. The text never says it triggers a legally required closing within 90 days
- **Sentences:** summary "The regulator had already classed the bank "critically undercapitalized", worse than its own filed figures showed, in a directive dated 2026-09-29 ..." and §3's "what we got wrong" table.
- **Artifacts:** `AGENTS/REGINALD/reports/2026-11-16_UFB-and-FHLB-deeper-read.md` line 88 ("Critically undercapitalized (tangible equity ≤ 2%) brings mandatory receivership within 90 days. Leverage is 5.82%: far off | 1831o(h)(3) (recalled)" under the heading "not in sight"); `PROME/reports/2026-11-28_regulator-tempo/NOTES_legB_policy.md` line 54; PDF p.1 recital ("authorized ... to take certain supervisory actions against critically undercapitalized institutions"). Day counts were computed by me: 9/29→11/27 = 59 days, 9/17→11/27 = 71 days.
- **Observed:** For Will this is the decision-relevant meaning of the label: once a bank is classed critical, closure (or an agreed alternative) is due within 90 days. Our own desk knew the rule on 11/16 and marked it "not in sight". The text only says the category was "worse than filed figures", so the reader misses both the lesson for early detection and a real miss. Statute recalled by the desks, not re-read tonight: INFERRED.
- **Add after the summary's directive sentence:** "Under the prompt corrective action law, a bank in that category must be put into receivership within 90 days unless the regulators agree on another course (12 U.S.C. 1831o(h)(3), as recalled by REGINALD on 11/16; the statute was not re-read tonight). The closing came 59 days after the 9/29 directive."
- **Add a §3 row:** "| Critically undercapitalized 'brings mandatory receivership within 90 days'; filed leverage 5.82%, 'far off' | 11/16 (REGINALD) | Wrong on the facts: the OCC had already called the bank critical on 9/29 (text of the 9/17 directive not public); the closing came 59 days later |"

### B10 [A]: The "Other group junior debt" row double-counts the row above it (C62, C63)
- **Sentence (§4):** "| Other group junior debt | 9/30 consolidated: subordinated notes $196.6M, trust-preferred notes $61.6M, other borrowings $69.3M ..."
- **Artifact:** `OUT/HOLDCO-AND-HUD-CHECK_2026-11-28.md` lines 25–26, 63.
- **Observed:** The $196.6M is the chain's consolidated total. It *includes* the $113.75M Fidelity Federal Bancorp notes in the row above and $26.9M owed by the bank itself. Under the heading "Other", a reader adds the two rows.
- **Replace the cell with:** "9/30 consolidated totals for the whole Pedcor chain, which include the $113.75M above and $26.9M owed by the bank itself: subordinated notes $196.6M, trust-preferred notes $61.6M, other borrowings $69.3M, against $0.1M of top-company cash; about $110M of it has no identified issuer or holder"

### B11: "Direction held" leans on a disputed release, and "Up to about $363M" repeats a declared defect (C52)
- **Sentence (§3):** "| Up to about $363M of brokered certificates of deposit due within a year against about $239M of cash and unpledged securities | 11/16 | Direction held; DEWEY relays that the OCC's closing release cites liquidity, but REGINALD found no such release in the OCC's news feed [C52] |"
- **Artifacts:** `SYN` line 110; `SYN` line 117 residue item (2) ("'At most about $363M' holds only if DEWEY's INFERRED sweep estimate holds; otherwise the figure is closer to the full $510.5M"); PDF pp.10–11 Art. VIII.
- **Observed:** The verdict "held" rests on the side of the disputed release that nobody re-read tonight. The primary document in hand supports the direction better: Art. VIII required daily liquidity reporting and liquidity contingency plans from 9/29. "Up to" also restates a ceiling our own record has already declared unsafe.
- **Replace the row with:** "| About $363M (up to $510.5M if an estimate of sweep balances fails) of brokered certificates of deposit due within a year, against about $239M of cash and unpledged securities | 11/16 | Direction supported: the 9/29 directive itself required daily liquidity reporting and liquidity contingency plans. DEWEY relays that an OCC closing release (NR 2026-106) cites liquidity, but REGINALD found no such release in the OCC's news feed, and neither was re-read tonight [C52] |"

### B12: An inference sits under "Established (read at a primary source)" (C37)
- **Sentence (§2 Established):** "The jump to $2.16B of non-accruing loans came with almost nothing late: a judgment about collectability, not missed payments [C23][C37]."
- **Observed:** CLAIMS tags C37 INFERRED, so the heading mislabels it. The numbers are VERIFIED in the payload (NAASSET 2,159,092; P9ASSET 1,704).
- **Replace with (Established):** "- The jump to $2.16B of non-accruing loans came with almost nothing late: $1.7M of all loans 90+ days late, and no apartment loan 30+ days late [C23][C5]." **Add (Inferred):** "- So the reclassification was a judgment about collectability, not missed payments [C37]."

---

## NON-BLOCKING findings (brief)

1. [A] Terms used before they are explained: DEWEY, HOMER and CORAL (never introduced; REGINALD, RED and TERRY are); "Cede & Co." (the nominee that holds brokered CDs for brokers); "unscored"; "Northlake"; "both lines of our synthesis"; "deep pool sale"; "passed to others" (conveyed participations); "trust-preferred notes"; "broad pool" (the union of DEWEY's four weak-bank screens, defined nowhere in the text).
2. [A] "KRE closes more than 3 points behind SPY": say "falls more than 3 percentage points further than SPY between the 11/27 and 11/30 closes" (`REG-RPT` line 106). T2 also requires "while high-yield spreads are still wide", and T4 includes "a small bank disclosing deposit outflows". Both are omitted.
3. TERRY's reopen list (§6) comes from its 14:33 ET packet. Its later 22:48 note (`AGENTS/TERRY/research/2026-11-29_sunday-night/NOTE.md` line 25) also reopens on REGINALD's T2 (the preferred basket down 2% or more by Wed 12/02). Add it. The summary's "TERRY ... has found nothing to trade" should also say "as of late 11/29, before Monday's market and tonight's corrections" (that caveat is only in §6).
4. The summary gives no "there is no decision for you tonight" line, which the operator-surface rule asks for. One sentence would do it.
5. §4 parent paper: REGINALD (11/27 line 50, INFERRED, no case document read) expects "the preferred near zero and the notes deeply impaired, with a payment stop and possibly a bankruptcy filing". Without that, the 95%–99.5% and 55% marks invite a too-high reading even with "before the loss". Suggest adding: "REGINALD expects the preferred near zero and the notes deeply impaired (11/27, inference)."
6. Timeline row "By 2024-09-30 Credit protection on the loans from a sister insurer, Pedcor Assurance": the FDIC data names no seller (`OUT/CHECK` row 5). The link rests on an AM Best statement plus timing, and what the protection referenced is not shown. Say "credit protection the bank had bought ($868.7M at 12/2022), most likely from a sister insurer in the same group, Pedcor Assurance; because the seller was in the group, it never moved risk outside the owners (HOLDCO line 61)".
7. Timeline row "The group's net interest income ... is negative": add that consolidated net income was still positive in 2023 ($26.7M) and 2024 ($19.8M), carried by partnership pass-through income and gains (HOLDCO lines 51–52). Otherwise the reader assumes years of losses.
8. §2 directive bullet: "any transfer to directors, officers or employees of Pedcor Financial or Pedcor Investments affiliates" understates Art. V(3)(h)–(i), which covers any asset transfer, credit or other benefit to insiders, affiliates, their related interests, people linked to Pedcor Financial or Pedcor Investments, and relatives. The text also omits that the amendment was issued "in response to the Bank's request in writing" (PDF p.1) and that it required a sale-of-shares plan to restore adequate capital (Art. IV).
9. Conflict 1 could be made more useful. The filed 9/30 report carried a $6.3M allowance against $2.16B of non-accruing loans (`INB` REGINALD 11/27 line 40; payload LNATRES 6,323). An FDIC cost ($1.83B) roughly five times the bank's filed equity also suggests the filed numbers overstated capital. That reading is INFERRED and fits the OCC's harsher category. Worth one clause in the Unknown bullet, labelled as inference.
10. Mind-changers (§5) "a purchase agreement showing a single bidder or loans left with the FDIC": First Citizens' release already says competitive bidding and that it took substantially all loans (`OUT/CHECK` row 7 and line 24, "look closed", pending the bid summary). Say so.
11. §3 row "Held; the circular and Naples records confirm it": "confirm" overstates. They confirm ties at the properties they cover, while the 46% grouping is by address. CLAIMS C50 tags "held" INFERRED, but the text does not.
12. §5: "RED ... challenged that test as near-certain by construction" puts REGINALD's words in RED's mouth. RED called it "MODERATE, not a formal challenge" and said the test "has little power if failures are idiosyncratic" (`INB` RED 11/29 line 31). REGINALD accepted it, calling the result "close to certain by construction" (`REG-ADD` line 48). The substance is close.
13. §2 guarantee bullet: give the scale. The six projects were $19.414M of the bank's capital and the fee was $0.583M (`OUT/BH-NAME-CHECK` line 26). Otherwise a reader may think the guarantee covered the $1.03B of ventures.
14. "The deposits ... except brokered deposits held through Cede & Co.": add their size. About $0.87B was not assumed (REGINALD 11/27 line 44, arithmetic).
15. §5 "We expect a one-bank event": say whose reading this is (PROME's synthesis of REGINALD's reads; C79 is INFERRED). Containment is REGINALD's call.
16. C93 tag: the ~$16M figure itself is VERIFIED by PROME at Y-9C cell BHCK4397 (HOLDCO line 53: 16.0, 15.8, 11.5 for 9 months). Only "after bank dividends stopped" is the unread assistant statement. CLAIMS under-tags it, which is harmless.
17. §2 "debt" (C15 timeline): "financed by the bank at 89% to 93% of recorded prices" applies only "where a price is recorded" (three of six; DEWEY line 9, BH-NAME-CHECK line 52).

---

## Sampled claims (46 of 93)

| Claim | Artifact checked | Observed | Tag |
|---|---|---|---|
| C1 | INB REGINALD 11/27 l.24–25; PDF p.2 Art. I(2); payload ASSET | closed 11/27 by OCC; "Federal savings association"; ASSET 5,915,451; 11/27 is a Friday | VERIFIED |
| C2 | INB REGINALD 11/27 l.25 | $1.83B; 1.83/5.915451 = 30.9% | VERIFIED (relayed release; arithmetic mine) |
| C4 | SYN l.85; NAPLES l.29 | 46% by address; 53.6% unmatched; "address, not control" (text drops the limit → B4) | VERIFIED (record); text overstated |
| C5 | OUT/CHECK row 1 | $0.121M → $2,143.2M; 30–89 and 90+ $0 at both dates | VERIFIED (PROME at FDIC, relayed) |
| C6 | payload EQ; DEWEY 11/11 l.23 | 389,667 vs 652,530 → −40.3% | VERIFIED |
| C7 | PDF p.1 recital; p.15 signature | "critically undercapitalized"; "Dated 2026.09.29" | VERIFIED |
| C8 | INB DEWEY sponsor l.21, 35; second-bank screen row 6 | absent from 10/22 and 11/24 releases; listing seen ~23:52 ET 11/27; posting date inferred | INFERRED (honest tag) |
| C9 | SYN l.15, 60, 97 | quotes match | VERIFIED |
| C10 | SYN l.111 (via READ2C l.67); PDF p.3 | 12/14 against "By no later than October 4, 2026" | VERIFIED |
| C13 | TERRY fix-now l.37; NOTE l.25 | NO CARD | VERIFIED |
| C14 | NAPLES l.40, 43 | $50.7M→$3,008.0M; $25.5M→$1,998.3M | VERIFIED (relayed FDIC) |
| C15 | DEWEY county l.9; BH-NAME l.52 | 89–93% only "where a price is recorded" (NB 17) | VERIFIED (relayed) |
| C16 | HOLDCO l.50 | −25.0, −60.1, −51.5, −33.1 at BHCK4074 (net income positive 2023–24, NB 7) | VERIFIED (relayed PROME) |
| C17 | PDF p.1 | "Consent Order with the OCC on October 31, 2023" | VERIFIED |
| C19 | OUT/CHECK row 5; HOLDCO l.61 | seller not named in FDIC data; AM Best ties Pedcor Assurance (NB 6) | INFERRED (text states as fact) |
| C21 | PDF p.1 | "PCA Directive to the Bank on September 17, 2026" | VERIFIED |
| C22 | PDF p.1, p.3, p.6 V(2)(c) | supersedes; 10/4 plans; deposits capped at the 9/17 close | VERIFIED |
| C23 | payload + GTY | NAASSET 2,159,092; P9ASSET 1,704; NETINCQ −246,851; EQ 389,667; RBCRWAJ 7.2647 | VERIFIED |
| C24 | OUT/CHECK row 1; SYN l.29 | $2,143.2M; 8.0% line of 12 CFR 6.4(b)(3) | VERIFIED (relayed) |
| C30 | payload | LNLSGR 3,059,390 / ASSET 5,915,451 = 51.7% | VERIFIED |
| C32, C33 | BH-NAME l.7–16, 26, 50 | six projects, five BH; Millstone/Grammercy loans; 3% fee on $19.414M (NB 13) | VERIFIED (relayed PROME at circular) |
| C34 | NAPLES l.12–14; BH-NAME l.9 | $30.2M; $22.26M + $4.77M = $27.03M = 89.5%; 79.99% | VERIFIED (relayed) |
| C35 | NAPLES l.20 | bank's own LOC $21,686,614 for $25,622,500 bonds | VERIFIED (relayed) |
| C37 | OUT/CHECK l.22 | inference; placed under "Established" (B12) | INFERRED; mislabelled in text |
| C38 | PDF pp.6–8 | V(3)(d), (f) $250,000, (h)(iv) quoted correctly; text narrower than (h)–(i) (NB 8) | VERIFIED |
| C39, C40 | PDF p.13 XII(1); p.6 V(3) | "troubled condition"; "prior written determination of no supervisory objection" | VERIFIED |
| C41 | my grep of my extract | "brokered" 0 matches; but V(2)(b) rate cap and V(2)(c) deposit cap (B7) | VERIFIED literal; misleading |
| C43 | CSV recompute (mine) | n 23; 1.545 → 1.491 → 1.474 | VERIFIED arithmetic; basis missing (B5) |
| C44 | CSV; READ2C l.31 | 75.0/40.4435 = 1.85; 30.2/19.014 = 1.59; 89.0/53.046 = 1.68 | VERIFIED arithmetic |
| C45 | HOLDCO l.66 (recomputed) | 33.5/46.0, 50.4/62.9, 67.3/79.8% | VERIFIED arithmetic; text reads backwards (B1) |
| C47 | payload | RBCRWAJ 7.26, RBC1RWAJ 6.64, RBC1AAJ 5.82, IDT1CER 4.74; equity/assets 6.6%, far from the ≤2% critical line | VERIFIED (both facts); reconciliation UNKNOWN |
| C52 | SYN l.110, 117(2); INB DEWEY l.21; REG-RPT l.8, 19 | $363.0M/$239.1M; residue says up to $510.5M; release conflict (B11) | VERIFIED (record); verdict overstated |
| C53 | SYN l.60; DEWEY 11/11 l.60 | retrieved 11/11; 11/11→11/27 = 16 days | VERIFIED |
| C57 | READ2C l.3 | "ACCEPT WITH RESIDUE" | VERIFIED |
| C58 | OUT/CHECK row 7 | $2.6B, no deposit premium, no loss share, $4.5B/$3.1B, subject to adjustment | VERIFIED (relayed) |
| C59 | REG-RPT l.25; INB REGINALD 11/27 l.44 | $2.6B − $362.5M charge-offs mixes bases; the better bridge (conflict 8) is a ~$0.4B gap (B2) | VERIFIED as relayed; figure misleading |
| C60, C61 | SYN l.69; INB DEWEY l.10–11 | $113.75M; 8.60% 2029, size not found; 95–99.5% through 8/31 | VERIFIED (relayed) |
| C62, C63 | HOLDCO l.10–12, 19, 25–26 | 196.6/61.6/69.3/0.1; $196.6M includes $113.75M and the bank's $26.9M (B10) | VERIFIED (relayed); text double-counts |
| C64 | INB REGINALD 11/27 l.36 | BANX marks Fidelity Federal Bancorp preferred A and B at 55.0%, 0.815% of NAV, 9/30 | VERIFIED (relayed EDGAR) |
| C67 | INB CORAL l.15–17, 31 | $668.2M (6/30/2026), $597.9M nine counties, none after 2023, ~65% | VERIFIED (relayed) |
| C69, C70 | payload (my run) | 53,156+64,220+71,787+19,698 = 208,861; 43,832,744+2,818,850+53,156+19,698 = 46,724,448 | VERIFIED |
| C71 | GTY (my run); POOL l.171–180; REG-ADD l.18–19 | MidFirst 5,073,869/6,092,881 = 83.3%; Newtek 199,804/280,808 = 71.2%; 25.0% and 31.2% | VERIFIED |
| C73 | INB DEWEY second-bank row 1 | 257% vs NexBank 38% ("capital" basis not stated) | VERIFIED (relayed) |
| C74 | INB RED l.31; REG-ADD l.48 | wording mis-attributed (NB 12) | VERIFIED (substance) |
| C75 | REG-RPT l.61, 77 | 7 of 7 prior public formal action; five of five unrelated causes | VERIFIED (relayed) |
| C76 | HOMER l.9–10 | measure is past due plus nonaccrual; under-$10B soft spot dropped (B8) | VERIFIED; text mislabels |
| C77, C78 | REG-RPT l.100–109 | T1–T4; KRE $70.35 11/27 half session, single witness | VERIFIED (relayed) |
| C80 | REG-RPT l.121, 93 | 80% Monday; 75% seven failures | VERIFIED (relayed) |
| C81 | REG-RPT l.121; INB REGINALD 11/27 l.54–58 | two different questions and horizons (B3) | VERIFIED; text merges them |
| C85–C88 | TERRY vix NOTE l.134–136; fix-now l.37; Sunday NOTE l.25 (mtime 22:48:23); STATUS l.14 | NO CARD; reasons; reopen list missing T2 from the later note (NB 3) | VERIFIED |
| C89–C92 | DOCKET lines 1127, 1308–1310 | dates and owners match; dates are estimates from precedent | VERIFIED |

**Tag honesty overall:** the VERIFIED / RELAYED split in CLAIMS is honest. Where VERIFIED is claimed for FDIC cells or the PDF, I confirmed the cells at the payload and the quotes in my own extract. The tag defects are in the *text*, not in CLAIMS. An inference sits under "Established" (B12), and some claims CLAIMS tags RELAYED or INFERRED appear in the text as flat statements (C19, C79, "held" in C50). The house rules on positions and option expiries are met: I grepped for put/expir/hold/size/strike and found no mention of Will's positions, and CLAIMS item 13 deliberately excludes TERRY's position-cluster reason. No trade construction appears; §6 relays TERRY's card only.

**The six reported conflicts in the text:**
1. Critical vs undercapitalized: present (summary and §2 Unknown). Fair, but the legal meaning is missing (B9).
2. OCC closing release: present (§3). The verdict leans on one side (B11).
3. When the capital warning became public: the text uses "in hand from 11/11" and does not claim a public date. Fair. REGINALD's "8 to 13 days" is correctly left out.
4. Superseded loss bounds: the old 11.7%–84% and 41%/42% are correctly left out; the current bounds are worded so they mislead (B1).
5. The two 15–20% scenarios: dates kept, meanings merged (B3).
6. TERRY's read predates tonight: stated in §6 but not in the summary (NB 3).

**Conflicts in CLAIMS that the text does not carry:** 4 (the brokered bar, B7) and 8 (fund cost against the discount, B2).

---

## My own checks

1. **I extracted the directive independently and read all of it** (not only the quoted lines). Found: the deposit-rate cap V(2)(b) (B7); daily liquidity reporting in Art. VIII (B11); that the amendment came at the bank's written request; the sale-of-shares plan (NB 8); and the recital on actions against critically undercapitalized institutions (B9).
2. **The legal meaning of "critically undercapitalized":** grepped the repository and found REGINALD 11/16 l.88 (mandatory receivership within 90 days, marked "not in sight") and PROME's regulator-tempo notes l.54 (B9). Date arithmetic (mine): 9/29→11/27 = 59 days; 9/17→11/27 = 71 days; 11/11→11/27 = 16 days. Weekdays: 11/27 Friday, 11/30 Monday, 12/02 Wednesday.
3. **CSV recompute of 1.545 / 1.491 / 1.474 and the three price ratios**, from the raw CSV with my own filter. All reproduced.
4. **Payload re-read for 7 banks** (ASSET, EQ, ratios, NCLNLS, LNATRES) and the GTY guarantee cells. All CLAIMS figures reproduced. Extra finding: United Fidelity's 9/30 allowance was $6.3M against $2.16B of noncurrent loans (NB 9).
5. **Reproduced the loss-bounds arithmetic** from HOLDCO l.66. It is right, and it is the text's direction that misleads (B1).
6. **Discount bridge:** $2.6B − $0.39B = $2.21B against $1.83B. REGINALD's 11/29 "$2.2B unexplained" subtracts charge-offs already off the 9/30 books (B2).
7. **Odds coherence:** summed the forward-view probabilities as written (more than 100%) and traced each to its source question and horizon (B3).
8. **Double-count test across the §4 rows** ($196.6M includes $113.75M; B10).
9. **House-rule grep** for positions and expiries: clean.

**Not done:** I did not re-read the Y-9C or recorded-document copies in Will's Downloads (they are not in the repository). I did not check C3, C11, C18, C20, C25–C29, C31, C36, C42, C46, C48–C51, C54–C56, C65–C66, C68, C72, C82–C84 or C93 beyond the passing reads above. I made no network requests.
