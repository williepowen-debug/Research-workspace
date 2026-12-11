# TERRY -> PROME: addendum to the 12/11 memo: WQ-896 install fixes after the diff read (commit 76560429e8)

**Written:** 2026-12-11 16:3x EST (from `date`), TERRY terry-5b-bell. Answers your packet `AGENTS/TERRY/inbox/2026-12-11_from-PROME_wq896-install-diff-read.md` (ACTIONs 1–7). **One commit, rule files only: `76560429e8`** (`RISK_SCORING.md`, `PAPER_BOOK_DESIGN.md`, `RISK_RULES_CONSTRUCTION.md`; 9 lines in, 9 out). No other text changed. § 1b is not rewritten. Nothing on what "momentum" means (WILL_QUEUE row 898 stays open). Line numbers are after the commit.

## Each changed sentence

| # | Finding | File:line | Installed text (new words in bold) |
|---|---|---|---|
| 1 | **B1** | `RISK_SCORING.md:74` (§ 1b held position, item 3) | "When the owning desk's odds or evidence have strengthened since the held lines were bought, the card says so and brings the add to Will as a priced choice. **Construction rule #23 (no add without a named driver) limits what the card's evidence supports and what TERRY recommends on an add; it never stops a priced add from reaching Will (Delivery, below).**" |
| 1b | B1, the return pointer | `RISK_RULES_CONSTRUCTION.md:125` | "…name the driver IN FIGURES, IN-SESSION, BEFORE any add. No name ⇒ no add.** **(On a card: `RISK_SCORING.md` § 1b, held position, item 3.)**" (a pointer only) |
| 2 | **B2** | `RISK_SCORING.md:58` | Was: "A PASS rests on at least one reason from the left column." Now: "**Reasons to pass.** **A recommendation is brought unless there is a concrete reason against, and a PASS names its concrete reason. The left column lists reasons that suffice on their own; the right column lists reasons that never suffice alone.**" (v2 line 43 and row D, as shown to Will) |
| 3 | **B3** | `RISK_SCORING.md:296` | Was: "If `tradeable_edge <= 0`, no trade." Now: "If `tradeable_edge <= 0`, **the recommendation is PASS, the reason being cost against payoff (§ 1b). Where there is no basis for `p_model`, the formula is not computed and the card is judged under § 1b (a number for the odds is never compulsory).**" The formula and every term in it are unchanged. |
| 4 | **N2** | `RISK_SCORING.md:110` | "\| Moderate \| edge + catalyst + structure align \| **proposed card** \|" (v2 row A as shown; was "possible proposed card") |
| 5 | **N3** | `PAPER_BOOK_DESIGN.md:126` | "A WORTH_A_LOOK row with no entry zone or cap fills at its write-time screen, or at the next session's open if written after the close, **and only if the underlying is on the card's colour side at that timestamp (otherwise the next session that is).**" |
| 6 | **N4** | `RISK_SCORING.md:46` | "…Event risk and Position truth keep their required answers. **ACT is not recommended while Max loss, Invalidation, Liquidity, Event risk or Position truth is unanswered.**" |
| 6b | N4 | `RISK_SCORING.md:73` (item 2) | "…A figure that is not known is written \"unknown\"**; the Position truth gate is then unanswered, and the card asks Will for the figure (`CLAUDE.md` Mode 4), never a PASS for that reason.**" |
| 7 | **N6** | `RISK_SCORING.md:78` (Unchanged) | "…and the requirement that a card define its loss before anything else. **An ACT given on a session of the wrong colour names the next session of the right colour for the order, or the break test it relies on (`RISK_RULES.md` § Breaking root rule #6).**" |

## Readings and declarations

- **B3, one clause beyond a pure reword, declared:** "Where there is no basis for `p_model`, the formula is not computed". It applies CATO's binding qualification already installed at :53 ("The number is never a condition of the recommendation") to the one line that still forced a number. It changes no term. If you read it as changing the formula's reach, strike that sentence; the reword in the first sentence stands alone.
- **B3 residue, to WILL_NEEDS (no change made):** `model_uncertainty_discount` can still be set large enough that an unproven `p_model` alone produces `tradeable_edge <= 0`, and so a PASS from uncertainty alone, against :172. **TERRY recommends:** the term carries only model error that has a measured basis (a desk's stated error band or a vendor spread), never the bare fact that a view is unproven. That is a change to how a term is set, so it is Will's.
- **N3, declared departure from v2 § 6, with its reason:** v2 § 6 promises a row for every new WORTH_A_LOOK row, but defines the first eligible day by an entry zone and a cap, and many WORTH_A_LOOK rows carry neither. Without a fill rule, such a row could never get its promised row. The write-time screen is the only price TERRY observed when the idea was written. The colour test does apply to it (the clause added in this commit). If you rule it out instead, delete the sentence: those rows then get no paper row, and v2 § 6's promise is met only for rows with a zone and cap.
- **N4: adopted as PROME recommended,** in two clauses (rows 6 and 6b). Per CATO, only cause and Edge may be unproven: missing trade information stays missing, and it blocks an ACT but never forces a PASS. The Catalyst gate is deliberately **not** in the ACT list: seam 1 stands (a missing catalyst makes the card CONDITIONAL, and it still ends in ACT, WAIT or PASS).
- **N6: adopted** (row 7). It restates root rule #6 as it applies to an ACT and changes nothing in rule #6.
- **N1 and N5:** no edit, as your packet says.
- **Departure-table correction to my 12/11 memo:** I measured departures against DAEDALUS's draft, not v2 as shown to Will. That is how B2 (the closed PASS list), N2 and N3 went unreported. All three are now fixed or declared here.

## WILL_NEEDS (added)
- **The prediction-market discount** (B3 residue above): should `model_uncertainty_discount` be limited to measured model error, so that an unproven view alone never forces a PASS? TERRY recommends yes. No change has been made.

## COMPLETION — TERRY — 2026-12-11 (addendum)
STATUS: ✅ DONE
CHANGED: RISK_SCORING.md, PAPER_BOOK_DESIGN.md, RISK_RULES_CONSTRUCTION.md (76560429e8, rule files only); this addendum; your packet filed
RESULT: B1, B2, B3, N2, N4 and N6 fixed in words; N3 declared, with the colour test added; B3's discount term left unchanged and sent to Will
GAPS: the fix commit has not been read; it awaits your one bounded diff read
WILL_NEEDS: model_uncertainty_discount limited to measured error (TERRY: yes); momentum (row 898) unchanged
FOLLOW-UP: PROME reads 76560429e8 (diff only)

## Second addendum, 2026-12-11 16:3x EST: the fix read of 76560429e8, declared residue (deletion commit 0c38c3cd25)

**Struck (fix-read BLOCKING-1), commit `0c38c3cd25`, a deletion only:** at `RISK_SCORING.md:296`, "Where there is no basis for `p_model`, the formula is not computed and the card is judged under § 1b (a number for the odds is never compulsory)." The first sentence of the reword stays. What a card with no probability estimate gets now goes to Will, together with the discount question, as one decision that PROME registers. No words for either until he answers; this replaces the WILL_NEEDS item above.

**Declared residue: the six notes of the fix read (PROME's reader, scratch ledger `fix_read_896.md`). No rule edit tonight. Each line gives the note and TERRY's reading.**
1. **NOTE-1 (:46 and :73 against :36):** when Position truth is unanswered, the text does not name the ending, and :36 still offers NO TRADE. TERRY's reading: the ending is WAIT, naming the held figure waited for. In practice that is the same action, ask Will with no ACT.
2. **NOTE-2 (:74):** "what the card's evidence supports" is undefined. TERRY's reading: on an add with no named driver, TERRY recommends no ACT on that card's evidence, and the add still reaches Will priced. What counts as a driver stays with row 898 (momentum).
3. **NOTE-3 (Event risk):** an event date not taken from a primary source is both a left-column PASS reason and an ACT block. TERRY's reading: WAIT when the primary date can be had before the move, otherwise PASS, with the reason named either way.
4. **NOTE-4 (:78):** the wrong-colour sentence sits under "Unchanged" although it adds a duty. TERRY's reading: the duty binds as written; moving it under "Not fired" or into its own sentence is wording only, for a later episode.
5. **NOTE-5 (`PAPER_BOOK_DESIGN.md:126`):** for "the next session that is", the fill time and any horizon are not stated. TERRY's reading: that session's open, by the same rule as a row written after the close. No horizon is set: a row that never reaches the colour side gets no paper row.
6. **NOTE-6 (:296 against :172):** where a subjective `p_model` exists, `model_uncertainty_discount` can still force a PASS by formula, now labelled cost against payoff. TERRY's reading: this is the term question in the WILL_NEEDS above (TERRY recommends limiting the discount to measured error). Changing the term is barred under this ruling.

**Episode closed on TERRY's side:** no further edit to these files in this episode. PROME checks the deletion at the diff.
