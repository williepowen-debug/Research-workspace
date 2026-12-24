# WILL_QUEUE 974 A: the one line the prediction form needs in the prediction canon (RULED; encode record)

**Written:** 2026-12-24 08:04 ET (`date`), PROME session prome-a29 (laptop). **Obligation:** DOCKET line 1865, item (1). **Canon file:** `FORGE/PREDICTION_DISCIPLINE.md` § Registration.
**Review class:** two reads (the edit ADDS a rule to a canon file): one blind read of this record (the plan read), then ONE insertion into the canon file, then one blind read of the result (`PROME/CLAUDE.md` § Session Process Controls, Review budget and Canon drafts).

## 1. The ruling this encodes

Will, in DAEDALUS's chat, 2026-12-23 22:29 ET, verbatim: "predictions A based on your recommendation". Option A is the row of that name in `AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Options: every desk's prediction ledger moves to one form; DAEDALUS moves them desk by desk. PROME recorded it as `PROME/WILL_QUEUE.md` row 974, RULED A, on 12/23 (class C2, verified at DAEDALUS's committed file). Nothing new is asked of Will here: this record writes the ruled form into the canon file, as row 974 says is still owed.

DAEDALUS asked for the line in its packet `PROME/inbox/processed/2026-12-23_from-DAEDALUS_predictions-A-ruled-and-kura-four-more-desks.md` § 3, in these words: "New calls use the twelve columns and six status words of the prediction form (Will, 2026-12-23, option A); check with `python3 scripts/prediction_ledger.py <DESK>`."

## 2. The text to insert (ONE new bullet, the first bullet under the heading `## Registration`)

**Version 3 (the exception sentences only), written 2026-12-24 08:10 ET (`date`) after the result read; this is the ONE further edit of the canon file the result read may force. Version 2 is in commit `d7bf0e13d0`.** **Version 2, written 2026-12-24 08:07 ET (`date`) after the plan read (section 5). Version 1 is in this file's first commit, `0259e468c1`.**

> - **The one prediction form (WILL_QUEUE 974 A, Will 2026-12-23; record `PROME/proposals/2026-12-24_wq974-prediction-form-canon-line-RULED.md`):** a prediction ledger uses the twelve columns and six status words (`OPEN` · `HIT` · `MISS` · `NO-VERDICT` · `VOID` · `STUCK`) of the prediction form, defined at `AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § The form; check with `python3 scripts/prediction_ledger.py <DESK>`. **Columns:** DAEDALUS moves each desk's ledger to the form. Until it does, a desk writes a new call in its ledger's existing columns and never re-columns its own file or starts a second table; the check prints NOT-MOVED for such a ledger, which is not a pass. **Status words go by date, not by the move:** a call closed before 2026-12-24 keeps the word it was closed with and is not re-worded; a call closed on or after 2026-12-24 takes one of the six words at every desk, moved or not. One exception: a desk whose ledger is not yet moved and whose own scripts read, count or check the old status words keeps those words until DAEDALUS moves its ledger and changes the scripts in the same commit. Known on 2026-12-24, not a complete list: SAM, CARL, BOND, BROCK, OTTO, ZHAO. A desk that is unsure whether a script of its own reads the status word keeps its old word and tells DAEDALUS. The move changes no call's text, probability, date or grade.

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

reads: 3 of 3, the ceiling (the plan read, the result read, and one more because the fix after the result read changed how wide the exception is). No further read without Will's named word.

**Read 1, the plan read, 2026-12-24 about 08:05 ET:** a blind reader on Sonnet read version 1 of this record. 24 claims: 18 held, 4 weak, 2 wrong. Its two answers: version 1 contradicted no existing rule of § Registration; and a desk reading only the bullet COULD still reach a wrong result. The two wrongs, both fixed in version 2:
- Version 1 said new calls use the twelve columns and, in the same bullet, that an unmoved ledger keeps its own columns: a desk with an unmoved ledger could not obey both and might re-column its own file. Version 2 says what such a desk does.
- Version 1 said a call closed before its ledger MOVED keeps its word; the checker's cut-off is the DATE 2026-12-24. Version 2 uses the date, with DAEDALUS's exception for a desk whose own script counts the old words.

Version 2 was written after the plan read and has not itself been read; the result read reads it in the canon file.

**Read 2, the result read, 2026-12-24 about 08:09 ET:** a second blind reader on Sonnet read the bullet in the canon file (version 2, uncommitted) with this record. Its eight numbered claims all held: one line added and no other byte changed; the text matched version 2; the columns, the words and the cut-off date matched the checker (its self-test 20 of 20); the SAM and CARL lines held; the paths resolved. It found no surviving path to a desk re-columning its own file, to NOT-MOVED read as a pass, or to an old call re-worded. Two wrongs, both in the exception sentence, fixed in version 3:
- BOND: `AGENTS/BOND/monitors/kb_lint.py` line 316 accepts only OPEN, TRUE, FALSE, NO-VERDICT and VOID, and BOND's closeout treats a lint finding as a failure. BOND writing HIT would fail its own closeout. BOND counts nothing, so version 2's "counts the old words" did not clearly cover it.
- BROCK: `AGENTS/BROCK/scripts/brock_selfcheck.py` line 92 treats a row as resolved only on RESOLVED or CONFIRMED. A call closed HIT drops out of that check silently, so no count visibly breaks and version 2's fallback ("a desk that sees its count break") never triggers.
PROME read both lines at the files, and OTTO's `predictions_due.py` line 89 and ZHAO's `boot.py` line 406 (the reader's other two finds), before writing version 3. All six named desks print NOT-MOVED today.

Version 3 widens DAEDALUS's exception from "counts" and "sees its count break" to "read, count or check" and "unsure". The principle is DAEDALUS's own (its answer of 08:07 ET: a desk whose script reads the old words keeps them until the move); the wider wording and the four added names are PROME's, from the result read, and DAEDALUS has not seen them (it closed out at about 08:07 ET; packet in `AGENTS/DAEDALUS/inbox/`).

**Read 3, the last, 2026-12-24 about 08:12 ET:** a third blind reader on Sonnet, bounded to the rewritten exception sentences, with its own test desks. Both failures the rewrite was for are CLOSED (BOND keeps TRUE and FALSE, which its lint accepts; BROCK keeps RESOLVED and CONFIRMED, which its self-check recognises). The rewritten sentences contradict nothing else in the bullet or in § Registration. It found no failure path at an unmoved desk that applies the sentences. One wrong, at a desk whose ledger HAS moved, and three weak (section 6):
- VULCAN (moved 12/23): `AGENTS/VULCAN/scripts/catalyst_countdown.py` line 86, `CLOSED_STATUS`, has no NO-VERDICT. A call VULCAN closes NO-VERDICT, as the form requires, would be re-listed by that script as recently fired until it leaves the window: a loud false listing, not a silent drop. PROME read line 86 at the file. The reader's judgment, which PROME shares: the fix belongs in the script, not in the bullet.

## 5b. Disposition at the ceiling (2026-12-24 08:13 ET, `date`)

- **The bullet is committed as version 3.** Its rule is the one Will ruled (the form and its six words) with DAEDALUS's two answers and an exception widened to protect desk scripts. No fix was made after read 3; nothing in the committed text is unread.
- **States, kept apart:** IMPLEMENTED (one bullet in the canon file) · READ three times, the last read finding both targeted failures closed · NOT clean: one wrong stands, in VULCAN's script, routed to DAEDALUS and VULCAN by packet, not fixed · the weak flags below are declared, not fixed.
- **Why it is not withheld:** the standing wrong is a script that mislists a correctly worded call, loudly, at one desk; it does not make the bullet tell any desk a wrong word. The alternative, no canon line while about forty calls resolve on 12/31, leaves every desk without the rule.
- **Owed to DAEDALUS (packet `AGENTS/DAEDALUS/inbox/2026-12-24_from-PROME_canon-line-in-and-reader-findings.md`):** it has not seen version 3's wider exception or the four added names; its design file § Rollout still carries its own narrower wording. If DAEDALUS disagrees with the widening, that is a new change to this bullet and takes its own review.

## 6. Declared residue (the four weak flags of read 1, not fixed)

- The canon file's line 38 names an "Invalidation column", which the twelve-column form does not have, and its line 52 uses the word CONFIRMED, which is not one of the six. Neither line is in § Registration and neither is edited here. DAEDALUS agreed to leave them (its message of 08:07 ET 12/24). A reader of the whole file meets both vocabularies.
- Invariant 5 (no desk moves its own ledger) rested, in version 1, on the bullet's second and third sentences while its first undercut it; version 2's Columns sentences now say it outright.
- Invariant 6 says KREW's and QUBE's ledgers stay unmoved "until Will answers" WILL_QUEUE 979. More exactly: until he answers A and the line is in; under his B they stay unmoved.
- Version 1's sourcing sentence credited the design file for words that came from the script and from § Options; version 2's sourcing paragraph names each source.
- Not from the reader: DAEDALUS's search for scripts that count the old words was by pattern, in its own words, so desks beyond SAM and CARL may have one. The bullet's last exception sentence covers that case.
- From read 2, weak, not fixed: neither the bullet nor the form says which word a PARTIAL or MIXED result takes. `AGENTS/DAEDALUS/BLUEPRINTS/STATE_VOCABULARY.md` Class 3 answers part of it (nuance rides a parenthetical after HIT or MISS); the bullet does not point there.
- From read 2, weak, not fixed: "closed before 2026-12-24" does not say whether it means the resolution date or the day the grade is written. The checker uses `Date_Resolved`.
- The reader's script search was by pattern, as DAEDALUS's was: more desks than the six named may have a script that reads the old words. The "unsure" sentence is the cover for them.
- From read 3, weak, not fixed: CREED (`creed_selfcheck.py` lines 135 to 136 count only RESOLVED) and RED are unmoved, have a script that reads the old words, and are NOT in the named list. The general sentence covers them only if the desk looks or is in doubt.
- From read 3, weak, not fixed: a desk whose scripts only filter on OPEN (HENRY, LIQUID and others) cannot tell from the bullet whether that counts as reading "the old status words". Nothing breaks either way, but two such desks could choose different words.
- From read 3, weak, not fixed: the bullet does not say what happens at the move to an old word written under the exception after 12/24. The design file says such rows print as form defects until the owner restates them.
