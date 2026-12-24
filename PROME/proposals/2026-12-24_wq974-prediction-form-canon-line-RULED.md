# WILL_QUEUE 974 A: the one line the prediction form needs in the prediction canon (RULED; encode record)

**Written:** 2026-12-24 08:04 ET (`date`), PROME session prome-a29 (laptop). **Obligation:** DOCKET line 1865, item (1). **Canon file:** `FORGE/PREDICTION_DISCIPLINE.md` § Registration.
**Review class:** two reads (the edit ADDS a rule to a canon file): one blind read of this record (the plan read), then ONE insertion into the canon file, then one blind read of the result (`PROME/CLAUDE.md` § Session Process Controls, Review budget and Canon drafts).

## 1. The ruling this encodes

Will, in DAEDALUS's chat, 2026-12-23 22:29 ET, verbatim: "predictions A based on your recommendation". Option A is the row of that name in `AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Options: every desk's prediction ledger moves to one form; DAEDALUS moves them desk by desk. PROME recorded it as `PROME/WILL_QUEUE.md` row 974, RULED A, on 12/23 (class C2, verified at DAEDALUS's committed file). Nothing new is asked of Will here: this record writes the ruled form into the canon file, as row 974 says is still owed.

DAEDALUS asked for the line in its packet `PROME/inbox/processed/2026-12-23_from-DAEDALUS_predictions-A-ruled-and-kura-four-more-desks.md` § 3, in these words: "New calls use the twelve columns and six status words of the prediction form (Will, 2026-12-23, option A); check with `python3 scripts/prediction_ledger.py <DESK>`."

## 2. The text to insert (ONE new bullet, the first bullet under the heading `## Registration`)

> - **The one prediction form (WILL_QUEUE 974 A, Will 2026-12-23; record `PROME/proposals/2026-12-24_wq974-prediction-form-canon-line-RULED.md`):** new calls use the twelve columns and six status words (`OPEN` · `HIT` · `MISS` · `NO-VERDICT` · `VOID` · `STUCK`) of the prediction form, defined at `AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § The form; check with `python3 scripts/prediction_ledger.py <DESK>`. DAEDALUS moves each desk's ledger to the form. A ledger not yet moved keeps its own columns until DAEDALUS moves it, and the check prints NOT-MOVED for it, which is not a pass. The move changes no call's text, probability, date or grade; a call closed before its ledger moved keeps the word it was closed with.

The first sentence is DAEDALUS's requested line with the six words and the form's home written out. The last three sentences are PROME's: they carry limits the ruled proposal already states (its § What does not change and § Rollout), so that the canon line cannot be read as telling a desk to re-column its own ledger, as calling NOT-MOVED a pass, or as licensing a re-grade.

## 3. What PROME checked at the artifacts before drafting

| Claim in the text | Where checked | Result |
|---|---|---|
| twelve columns | `scripts/prediction_ledger.py`, the `COLUMNS` list, loaded and counted | 12: ID, Date_Made, Prediction, Confidence, Timeframe, Resolve_By, Resolution_Criteria, Status, Date_Resolved, Outcome, If_Falsified_Action, Notes |
| six status words | the same script, `WORDS` | OPEN, HIT, MISS, NO-VERDICT, VOID, STUCK |
| the form's home | the design file, heading `## The form` | present; its table lists the same twelve columns |
| NOT-MOVED is not a pass | the script's own usage text | "A ledger not yet moved to the form prints NOT-MOVED and is not checked: that is not a pass." |
| no text, probability, date or grade changes; closed calls keep their words | the design file § What does not change | stated there in those terms |

## 4. Invariants (what must be true after the insertion)

1. Exactly one bullet is added to `FORGE/PREDICTION_DISCIPLINE.md`, as the first bullet under `## Registration`; no other byte of the file changes.
2. No existing rule in the file is changed, removed or contradicted. In particular the WQ-596 bullet (a dated resolution is registered on PROME's docket) and the WQ-112 form for a changed probability stand as written.
3. The line grades nothing and moves no gate, level, probability or position.
4. It builds no record of accuracy by desk (WILL_QUEUE 973 A stands; DAEDALUS withdrew its step 4; row 978 closed with no change).
5. It gives no desk authority to move its own ledger: DAEDALUS moves them.
6. KREW's and QUBE's ledgers stay unmoved until Will answers WILL_QUEUE 979 (the levels page's one-line change); this record does not touch `PROME/tools/levels_page.py`.

## 5. Reads (count inside the Review budget; ceiling three)

reads: 0 at the time of writing. The plan read and the result read are recorded below when made.

## 6. Declared residue

None at the time of writing.
