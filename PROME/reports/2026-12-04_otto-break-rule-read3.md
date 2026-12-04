# Independent read 3: OTTO break-rule DRAFT, Addendum 3 (D:167 to end)

Artifact: `AGENTS/OTTO/research/2026-12-02_break-rule/DRAFT.md` at 72afcf6346 ("D:n" = line n at that commit). Live text: `AGENTS/OTTO/thesis/THESIS.md` ("T:n", working tree, last commit 133486d008).
Read: Addendum 3 whole (D:167-285); D:1-166 for what Will ruled; `PROME/reports/2026-12-02_otto-break-rule-read2.md` whole; THESIS lines 7, 26, 44-49, 54, 59, 62, 64-65, 124-135; `AGENTS/OTTO/STATUS.md` 22-38; `AGENTS/OTTO/CLAUDE.md` 487/494; `STATUS_COLD.md`, `archive/` and `workbook/VX.tsv` for PrimaLend/MFS. One primary fact checked on the open web: the MFS judgment at caselaw.nationalarchives.gov.uk/ewhc/ch/2026/631 (HTTP 200, plain curl, no challenge, one fetch). Read-only; nothing edited or committed in the repository.

Count: **3 ❌ · 10 ⚠️**

---

## ❌ Blocking

**B1. The anchor case (MFS, 2026-02-25) does not meet Addendum 3's own point 1, and the text exempts it from the perimeter but not from the record test that dates it.** VERIFIED
- Claim: D:230 "Latest record: MFS, 2026-02-25 (administration hearing and judgment, [2026] EWHC 631 (Ch) ¶16, the administrators' evidence of double pledging)"; D:173 "¶16: *Mr Appell's evidence is that MFS had been double pledging assets*"; D:226 record date = "first record meeting point 1"; D:222 point 1 excludes "a creditor's ... allegation, including one made inside an insolvency case", and counts an officer's statement only from "(trustee, administrator, examiner, receiver)"; D:224 exempts MFS from point 3 only.
- Checked: fetched the judgment (curl, 200). ¶2: on 24 Feb **Amber Bridging and Zircon Bridging (creditors) "issued a creditor application to appoint Simon Appell ... of AlixPartners as administrators"**; ¶3-4: statement of Mr Appell in support; ¶16 "Mr Appell's evidence is that MFS had been double pledging". ¶10: "first witness statement of Mr Appell". Header "Date of hearing: 25 February 2026"; "This judgment was given on the day of the hearing and the transcript approved on 17 March 2026".
- Observed: on 25 Feb Mr Appell was the creditors' *proposed* administrator, not an appointed court officer, so his statement is the applicant creditors' evidence, not "the administrators' evidence" (D:230 is wrong on this). The judge reports the evidence at ¶16; she does not find it. Read strictly, the first record that meets point 1 for MFS is not on file, and the anchor date is whatever later record a grader finds (appointment-day statements, administrators' reports) or none. A loose grader keeps 2026-02-25 (hearing and judgment same day: this part IS supported by the text's "judgment handed down"). Another dates it 02-24 (filing of Mr Appell's statement with the application, "filing date of a document on a public docket") or 02-26 (the old "CONFIRMED" date, T:128). Three honest graders give test dates 2027-08-24, -25, -26, or a later date. The ruling by Will turns on "2027-08-25" appearing as a fact.
- Why it matters: the whole F1 date, and the hearing-vs-judgment-date question you asked about, rest on a record the text's own point 1 would reject. It is not flagged anywhere: M4 flags the perimeter exception for MFS, but nothing says MFS is also exempt from the record test (or that its date comes from a creditor-side proposed-administrator statement).
- Proposed change: either name the MFS anchor date as an operator-ruled constant (2026-02-25, stated as exempt from points 1 and 3, with the true description of the evidence), or find and cite the first record that genuinely meets point 1; and flag the choice in M4 or M1.

**B2. The latest record date among the four recorded cases is asserted, not established; PrimaLend has no point-1 record on file, and R1 misstates why that matters.** VERIFIED (what is on file) / INFERRED (that a later record may exist)
- Claim: D:230 "OTTO holds no record of the other three cases dated later"; D:279 R1 "PrimaLend's qualifying record date was not checked. It matters only under M4's alternative P-C; under the recommended text MFS is the latest record"; D:207 P-C "PrimaLend's petition 2025-10-22 would give 2027-04-22".
- Checked: D:221-226 (the clock runs from "the latest record date among counted cases (the four recorded cases ...)", each dated by the first record meeting point 1); `RP-OTT-3.1_February_2026_Developments_Output.md:12` (PrimaLend Chapter 11 petition 2025-10-22, no fraud statement); `workbook/VX.tsv:65-66` (PrimaLend plan-confirmation hearing Feb 13-17, 2026; "$34M BVY2 ... under Special Committee fraud investigation", i.e. a company committee, not a court officer or regulator); THESIS T:129 "Plan confirmation Feb 2026".
- Observed: under the recommended text (P-A) the clock is the maximum of four case record dates. PrimaLend's petition is not a point-1 record (no fraud statement), and the only fraud material on file is a company special committee's investigation and a creditor-side suit (Prime Asset, 2026-01-07: a plaintiff's allegation, excluded by point 1). Its first qualifying record, if any, is unknown and could post-date 2026-02-25 (e.g. in the February confirmation record or an examiner or trustee report), which would move the test date for everyone. R1 is therefore wrong that this "matters only under P-C": it matters under P-A whenever that date is later than Feb 25. The P-C figure (2027-04-22) is also inconsistent with M2, since a petition alone does not meet M2. The same absence check was not run for Tricolor and First Brands (their charges are earlier, from the record: Chu indicted Dec 2025 per STATUS_COLD; First Brands indictment date not on file in OTTO's cold file).
- Why it matters: a grader cannot compute the State cell's date from the text and the public record without first deciding a case the text does not date; graders can differ by months. "OTTO holds no record" is a statement about OTTO's files, not about the public record.
- Proposed change: before Will's ruling, state each of the four cases' point-1 record date with its source (or declare PrimaLend, Tricolor and First Brands as dated before MFS by a cited filing), and correct R1 and the P-C date.

**B3. "Once counted, a case stays counted" has no carve-out for a case that never met the counting rule; the first such case is MFS itself.** VERIFIED (text) / INFERRED (practical frequency)
- Claim: D:226 "Once counted, a case stays counted: a later dismissal, acquittal or withdrawn charge is written to CHANGELOG and does not move the clock"; D:219 "A classification the record does not settle goes to Will".
- Observed: the text covers a record that was good and later fell away (dismissal, acquittal). It does not cover a case OTTO counted on a record that, once read carefully, never met point 1 (a proposed administrator's statement taken as an administrator's, as B1 shows; a creditor's filing taken as a court officer's; a perimeter business later found to be mortgage not auto). One grader un-counts it because it never counted; another applies "once counted ... stays counted". The date moves by up to 18 months. Fire dates and VOID/REINSTATED states diverge.
- Why it matters: the rule is built to survive honest mistakes in discovery (M1's reason is "OTTO's own discovery lag"), and mistakes at the counting step are the likeliest source of a wrong fire.
- Proposed change: add one sentence: a case counted on a record that did not meet points 1 to 3 when counted is removed and F1 is recomputed (written as a correction in CHANGELOG), distinct from a good record that later fails.

---

## ⚠️ Minor

**W-a. M1 and M2 bundle changes and do not name the direction that favors the desk.** VERIFIED. M1's recommendation (reversible fire) makes the thesis harder to retire; its alternative is "a fire is final ... anchor stays 2026-02-26", so Will cannot take reversibility with the 02-26 anchor, or finality with 02-25, separately; the anchor move (one day earlier, easier to retire) is bundled with it. M2 puts five changes in one line: record standard, creditor allegations out, **regulator's filed fraud action in** (new versus line 7's "charges, guilty pleas or insolvency records"; harder to retire), fraud limited to lenders or investors, dismissal-stays-counted (harder to retire; no alternative offered). Its "Why" argues only the easier-to-retire half. Proposed: split the dismissal and the regulator-action items, or name their direction.

**W-b. Unflagged: who decides.** VERIFIED. D:219 "OTTO grades each test by the rule written here ... a classification the record does not settle goes to Will" and D:267 add Will as decider for perimeter doubt. The ruled text named no decider (read 2 W7), so this is a new allocation of authority, listed only as a FIX (D:191), not as an M. "Does not settle" is undefined, so one grader decides, another escalates. Proposed: add to M4 as a stated choice and say who judges "doubt".

**W-c. Unflagged: the STRENGTHEN row's trigger.** VERIFIED. E6 (D:249) turns T:54 "5th fraud case discovered (any archetype)" (Pattern +20%) into "counted under the counting rule". Under the ruled text a discovered case triggered it; now it needs a court-grade record and the perimeter. That makes a conviction increase harder, which M2/M3 mention only for F1. Proposed: list the +20% row in M2.

**W-d. The walked Carvana future states an outcome the text does not support.** VERIFIED. D:273 "SEC files a civil fraud action against Carvana: ... inside the perimeter: counts". Carvana is a used-car retailer; point 3 is "an auto lender ... or an entity financing auto loans ... classified by the company's business ... in its own filings". T:300-305 describes Bridgecrest as Carvana's securitization shelf; a grader can class it either way. Under the text the correct answer is "doubt: goes to Will". Proposed: correct the future to that, or name dealers/retailers with captive finance in the perimeter.

**W-e. F3 "below the line" does not say whether a final distribution is measured alone or cumulatively with earlier interim distributions.** INFERRED. E8 (D:251): "aggregate cents per dollar of their allowed claims"; D:232 Closed on "a final distribution below the line". Tricolor already has interim distributions. With 20¢ interim plus 18¢ final, one grader reads 18¢ (Closed), another 38¢ (4 → 3 met). Only matters if interim and final are both material; unlikely at current ~3%. Proposed: say "cumulative recovery to date".

**W-f. Second live homes remain, declared as R3 rather than fixed.** VERIFIED. `AGENTS/OTTO/CLAUDE.md:494` "5th fraud case discovered | Pattern +20%" (boot-read charter, no standard) and `STATUS.md:37` "none new since MFS 2/26" (the encode edits only the trigger cell, E12; the date disagrees with the new 2/25). R3's "THESIS governs" is not written in the rule block. This is the X5/X6 class that read 2 called blocking; R3 is a declared residue with a reason, so I count it minor, but say so in the block (a one-line precedence sentence) so the grader has it.

**W-g. A superseded reference is invoked.** VERIFIED. D:169 "the row goes to Will as option C (keep the old rule ...)" cites "Options for Will" (D:61-64), which is bannered "Do not rule on this list". Define C inside Addendum 3.

**W-h. M8's alternative is not live.** VERIFIED. "No Closed state (F3 can stay live after every final)" re-creates the dead state read 2 X4 found; offering it as an alternative asks Will to choose a defect. Offer "Closed only when both finals are below the line" (read 2's own wording) instead.

**W-i. Terms a grader must guess (executability, job 4).** VERIFIED (text). "public docket" (English court files are not on a public docket; the MFS statement may be public only on request); "open-court hearing for evidence given" (written witness statements are not evidence "given" at a hearing); time zone of a record date and of the test date; "government regulator" (any country? an administrative order? a Wells notice?); "criminal complaint" (any country's equivalent?); "an auto lender of any credit tier" (a bank captive?); "entity financing auto loans" versus a factoring or supply-chain financier of auto-parts suppliers (the First Brands mechanism; read 2's X1 class); "binding rule" in F4; "business as described ... at that date". A year-later session with only this text and the web can resolve most by judgment; the ones that decide a date are the first two and B1/B2.

**W-j. VOID or REINSTATED after a re-date.** INFERRED. D:230 uses "the fire date" for the label. After a fire has been re-dated (D:230, D:271), a grader can take the original fire date or the re-dated one, and the same late case reads VOID against one and REINSTATED against the other. No state or date differs, only the CHANGELOG label. Say "the fire date in force when found".

---

## Job 1: X1 to X7 and W1 to W13

| # | Verdict | D: lines | Note |
|---|---|---|---|
| X1 | FIXED-BUT-OPENS-A-NEW-HOLE | D:224, D:207 | Perimeter now names MFS out and keeps it as anchor (coherent as an exception, and flagged as the M4 choice). But the exception covers point 3 only: its anchor date fails point 1 (B1), and the other three dates are unestablished (B2). |
| X2 | FIXED | D:230 | One clock; "on or before / later-dated" rule; VOID and REINSTATED defined. Re-walked read 2's futures: all resolve. Residual: label only (W-j). |
| X3 | FIXED | D:222-223 | The record must itself state the fraud; creditor allegations excluded; four kinds listed; flagged M2/M3. New hole is B3. |
| X4 | FIXED | D:232, D:251 | Closed on one final below the line; reversal of an estimate. Residual W-e. |
| X5 | FIXED | D:248 (E5) | T:49 sentence replaced by a pointer. |
| X6 | FIXED | D:250 (E7) | T:59 impact cell rewritten. Residual: the charter's mirror (W-f). |
| X7 | FIXED | D:209 (M6) | Flagged with a real alternative. |

W1 fixed in intent (hearing and judgment are the same day: judgment "given on the day of the hearing", checked), but see B1. W2 fixed (E8). W3 fixed (E9, counting rule). W4 fixed (D:226), see B3. W5 fixed (D:233). W6 fixed (D:232). W7 fixed in form; "does not settle" undefined (W-b). W8 fixed ("that month's last day"; 2028 is leap, no divergence). W9 fixed (D:233, M9). W10 fixed (D:237). W11 fixed (E12 keeps both legs; stale "MFS 2/26" nearby, W-f). W12 fixed (D:217). W13 fixed (banners at D:3, Options, Addendum 1, Addendum 2 block, verified). No W silently dropped. R1 is wrongly scoped (B2); R2 to R4 are acceptable declared residue, R3 with W-f.

## Job 2: futures walked

| Future | What the text does | Graders diverge? |
|---|---|---|
| Read 2: Y (9/05) found, then X (8/20) | Reinstated to 2029-03-05; X dated before latest: no change | No |
| Read 2: late case dated before MFS | No change, fire stands | No |
| Read 2: dismissed insolvency filing | Counts only with a court or officer statement; stays counted | No (but B3 for a wrong count) |
| Read 2: fire voided after ONE-LINER rewrite | Rewritten back; F4 returns; CHANGELOG VOID | No |
| Read 2: record dated on fire day | New test 2029-02-25, F1 live, VOID | No |
| Read 2: outside case later reclassified | Business at that date; doubt to Will | Only on what counts as doubt (W-b) |
| Read 2: finals at 20¢/20¢/8¢ | Closed at first final below line | No |
| Own 1: MFS date itself (24, 25 or 26 Feb) | Text points to "first record meeting point 1"; the cited record is a proposed administrator's statement | **Yes (B1)** |
| Own 2: PrimaLend's first qualifying record | No date on file; unclear whether petition or later record or none | **Yes (B2)** |
| Own 3: case counted on a record that never qualified (the MFS pattern) | "Once counted stays counted" vs "never counted" | **Yes (B3)** |
| Own 4: Carvana SEC action | Retailer with captive finance; perimeter text silent; doubt to Will | Only by whether doubt is seen (W-d) |
| Own 5: Tricolor interim 20¢ then final 18¢ | "a final distribution below the line" alone or cumulative | Yes, only in that unlikely shape (W-e) |
| Own 6: record dated 2027-08-25 = fire day, plus a second case the same day | Latest unchanged for the second; first VOID | No |
| Own 7: case dated between the original and re-dated fire | VOID or REINSTATED depending on which fire date | Label only (W-j) |
| Own 8: F1 test date and an F4 enactment on the same day | F1 fired "on and after" the test date, so F4 does not apply that day | No |
| Own 9: test date non-business day | Date-based, session irrelevant; 2027-08-25 is a Wednesday | No (time zone unstated, W-i) |
| Own 10: UK or US factoring financier or dealer-group fraud economically like First Brands | Outside point 3 by name or silence; flagged under P-A/P-B | No (designed, M4) |
| Own 11: MFS gets a later criminal charge | Record date stays first record; no move | No |
| Own 12: conviction later reversed on appeal | Stays counted, logged | No (flagged M2) |

## Job 3: unflagged changes of meaning

Flagged correctly: the nine M items exist and mostly give real alternatives (M8's does not, W-h). Unflagged: the regulator-action addition and dismissal-stays-counted inside M2 (W-a); the who-decides allocation (W-b); the +20% row (W-c); the MFS exemption from the record test (B1). Direction of self-interest: M1 (reversible, bundled with a one-day-earlier anchor) and M2 (stricter standard retires sooner but dismissal rule retires later) are not named; M4's P-A delays retirement by about four months against P-C (2027-04-22 if PrimaLend qualified), not stated as such.
MFS anchor: excluded by name but anchoring the clock is coherent as an exception and flagged as the M4 choice, but not coherent with the record-date rule (B1).
Hearing versus judgment date: supported (the judgment was given on the day of the hearing; transcript approved 17 March 2026), so the date is fine on the text's "judgment handed down", and M1 says "the judgment". The unflagged part is that this "judgment" is a report of a creditor-side proposed administrator's evidence (B1).

## Job 4: executability

A fresh session could grade F1's clock arithmetic, VOID/REINSTATED, F3's steps and F4 from the text. It could not date the four recorded cases without the choices in B1 and B2, and would have to guess the terms in W-i.

VERDICT: NOT CLEAN (3 blocking)
