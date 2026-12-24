# WILL_QUEUE 974 A: the one line the prediction form needs in the prediction canon (RULED; encode record)

**Written:** 2026-12-24 08:04 ET (`date`), PROME session prome-a29 (laptop). **Obligation:** DOCKET line 1865, item (1). **Canon file:** `FORGE/PREDICTION_DISCIPLINE.md` § Registration.
**Review class:** two reads (the edit ADDS a rule to a canon file): one blind read of this record (the plan read), then ONE insertion into the canon file, then one blind read of the result (`PROME/CLAUDE.md` § Session Process Controls, Review budget and Canon drafts).

## 1. The ruling this encodes

Will, in DAEDALUS's chat, 2026-12-23 22:29 ET, verbatim: "predictions A based on your recommendation". Option A is the row of that name in `AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Options: every desk's prediction ledger moves to one form; DAEDALUS moves them desk by desk. PROME recorded it as `PROME/WILL_QUEUE.md` row 974, RULED A, on 12/23 (class C2, verified at DAEDALUS's committed file). Nothing new is asked of Will here: this record writes the ruled form into the canon file, as row 974 says is still owed.

DAEDALUS asked for the line in its packet `PROME/inbox/processed/2026-12-23_from-DAEDALUS_predictions-A-ruled-and-kura-four-more-desks.md` § 3, in these words: "New calls use the twelve columns and six status words of the prediction form (Will, 2026-12-23, option A); check with `python3 scripts/prediction_ledger.py <DESK>`."

## 2. The text to insert (ONE new bullet, the first bullet under the heading `## Registration`)

**Version 2, written 2026-12-24 08:07 ET (`date`) after the plan read (section 5). Version 1 is in this file's first commit, `0259e468c1`.**

> - **The one prediction form (WILL_QUEUE 974 A, Will 2026-12-23; record `PROME/proposals/2026-12-24_wq974-prediction-form-canon-line-RULED.md`):** a prediction ledger uses the twelve columns and six status words (`OPEN` · `HIT` · `MISS` · `NO-VERDICT` · `VOID` · `STUCK`) of the prediction form, defined at `AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § The form; check with `python3 scripts/prediction_ledger.py <DESK>`. **Columns:** DAEDALUS moves each desk's ledger to the form. Until it does, a desk writes a new call in its ledger's existing columns and never re-columns its own file or starts a second table; the check prints NOT-MOVED for such a ledger, which is not a pass. **Status words go by date, not by the move:** a call closed before 2026-12-24 keeps the word it was closed with and is not re-worded; a call closed on or after 2026-12-24 takes one of the six words at every desk, moved or not. One exception: a desk whose own script counts the old words (SAM and CARL are the known ones) keeps them until DAEDALUS moves its ledger and changes that script in the same commit; a desk that sees its count break uses its old word and tells DAEDALUS. The move changes no call's text, probability, date or grade.

Where each part comes from. The first sentence is DAEDALUS's requested line with the six words and the form's home written out. "DAEDALUS moves each ledger" is option A's own row (the design file § Options). NOT-MOVED is not a pass: the usage text of `scripts/prediction_ledger.py`. The existing-columns sentence, the date rule and the SAM and CARL exception are DAEDALUS's answers of 2026-12-24 08:07 ET to the two questions PROME put to it after the plan read (by message; DAEDALUS owns the form; it said it recorded them in the design file § Rollout, which PROME had not yet seen in the file when this was written). The last sentence is the design file § What does not change.

## 3. What PROME checked at the artifacts before drafting

| Claim in the text | Where checked | Result |
|---|---|---|
| twelve columns | `scripts/prediction_ledger.py`, the `COLUMNS` list, loaded and counted | 12: ID, Date_Made, Prediction, Confidence, Timeframe, Resolve_By, Resolution_Criteria, Status, Date_Resolved, Outcome, If_Falsified_Action, Notes |
| six status words | the same script, `WORDS` | OPEN, HIT, MISS, NO-VERDICT, VOID, STUCK |
| the form's home | the design file, heading `## The form` | present; its table lists the same twelve columns |
| NOT-MOVED is not a pass | the script's own usage text | "A ledger not yet moved to the form prints NOT-MOVED and is not checked: that is not a pass." |
| no text, probability, date or grade changes; closed calls keep their words | the design file § What does not change | stated there in those terms |
| the status words go by the date 2026-12-24 | `scripts/prediction_ledger.py` line 20, `START = "2026-12-24"`, and DAEDALUS's answer | the checker flags a word outside the six on a call resolved on or after that date |
| CARL's script counts the old words | `AGENTS/CARL/scripts/brier_audit.py` line 45 | `OUTCOME = {"CONFIRMED": 1.0, "MISSED": 0.0, "MIXED": 0.5}` |
| SAM's scripts count the old words | `AGENTS/SAM/scripts/closeout_check.py` lines 351 to 367 and `AGENTS/SAM/scripts/lib/boot_context.py` line 12 (DAEDALUS gave that path without `scripts/`) | the tally patterns and the status set name CONFIRMED and FAILED |

## 4. Invariants (what must be true after the insertion)

1. Exactly one bullet is added to `FORGE/PREDICTION_DISCIPLINE.md`, as the first bullet under `## Registration`; no other byte of the file changes.
2. No existing rule in the file is changed, removed or contradicted. In particular the WQ-596 bullet (a dated resolution is registered on PROME's docket) and the WQ-112 form for a changed probability stand as written.
3. The line grades nothing and moves no gate, level, probability or position.
4. It builds no record of accuracy by desk (WILL_QUEUE 973 A stands; DAEDALUS withdrew its step 4; row 978 closed with no change).
5. It gives no desk authority to move its own ledger: DAEDALUS moves them.
6. KREW's and QUBE's ledgers stay unmoved until Will answers WILL_QUEUE 979 (the levels page's one-line change); this record does not touch `PROME/tools/levels_page.py`.

## 5. Reads (count inside the Review budget; ceiling three)

reads: 1 (the plan read; the result read is recorded here when made).

**Read 1, the plan read, 2026-12-24 about 08:05 ET:** a blind reader on Sonnet read version 1 of this record. 24 claims: 18 held, 4 weak, 2 wrong. Its two answers: version 1 contradicted no existing rule of § Registration; and a desk reading only the bullet COULD still reach a wrong result. The two wrongs, both fixed in version 2:
- Version 1 said new calls use the twelve columns and, in the same bullet, that an unmoved ledger keeps its own columns: a desk with an unmoved ledger could not obey both and might re-column its own file. Version 2 says what such a desk does.
- Version 1 said a call closed before its ledger MOVED keeps its word; the checker's cut-off is the DATE 2026-12-24. Version 2 uses the date, with DAEDALUS's exception for a desk whose own script counts the old words.

Version 2 was written after the plan read and has not itself been read; the result read reads it in the canon file.

## 6. Declared residue (the four weak flags of read 1, not fixed)

- The canon file's line 38 names an "Invalidation column", which the twelve-column form does not have, and its line 52 uses the word CONFIRMED, which is not one of the six. Neither line is in § Registration and neither is edited here. DAEDALUS agreed to leave them (its message of 08:07 ET 12/24). A reader of the whole file meets both vocabularies.
- Invariant 5 (no desk moves its own ledger) rested, in version 1, on the bullet's second and third sentences while its first undercut it; version 2's Columns sentences now say it outright.
- Invariant 6 says KREW's and QUBE's ledgers stay unmoved "until Will answers" WILL_QUEUE 979. More exactly: until he answers A and the line is in; under his B they stay unmoved.
- Version 1's sourcing sentence credited the design file for words that came from the script and from § Options; version 2's sourcing paragraph names each source.
- Not from the reader: DAEDALUS's search for scripts that count the old words was by pattern, in its own words, so desks beyond SAM and CARL may have one. The bullet's last exception sentence covers that case.
