# The twenty most-repeated lessons, sorted by where the fix lives

**Date:** 2026-12-25 · **Author:** PROME (prome-688) · **Asked by:** Will, in chat, after reading the agent essays ("Why do we think the lessons were able to be forgotten even though they were written down?").
**Status:** PROME's pass (sections 1 to 7), then qualified by two reviews, CATO's (section 8) and NEON's (section 9). The Result below was rewritten after them and read once by an independent reader before it went in; five changes made after that read are unread (section 10). The two sorts (sections 2 and 3) have had no second reader. States no rule and changes none.

## Result in four lines

*Rewritten 2026-12-25 after the two reviews (sections 8 and 9) showed the first version claimed too much. What changed and why: section 10. The first version: `git show 52e1895ef8:PROME/reports/2026-12-25_lessons-sort/NOTE.md`.*

1. **The yardstick I proposed does not work.** I meant to count amendments to each shared lesson file (`memory/auto/finding_*.md`) as repeats. Writing to those shared files fell sharply in the week of 5 October (section 1), so all twenty go quiet together, whatever their fix. This holds for the shared files only: desk-local `LESSONS.md` files kept being written, VULCAN's most of all (section 9).
2. **News-card corrections continued after the shared files went quiet:** 39, 69, 79 and 54 a month from September to December (December is 25 days). A count of corrections is not a count of errors: it can rise with more errors, more cards or better catching (section 4).
3. **14 of the twenty have words as their only or main home.** By a title-level sort, about 43 of December's 54 corrections are of a kind an existing lesson already describes (not always one of the twenty). Both sorts are PROME's, one pass, with no second reader.
4. **For news cards, the catch the record shows is a second reading of the source, and it comes quickly.** Most December corrections were made by the owning desk after it read the primary source (PROME's reading of the titles, section 3), and 44 of the 54 were registered on the day of the card they correct or the day after (section 10; that count shows how soon, not who). Other slips were caught before commit or in the same session (the clock stamps, sections 3 and 9). A written rule or lesson did not prevent the miss in the cases looked at: it was not in what the session read (WALTER, section 8); it was read and not connected (TERRY, section 8); it was written down and the error came again, at VULCAN on each of the next two days and at CORAL twice more within sixteen days (section 9).

Why writing to the shared files fell in October is not established (sections 6 and 7).

## 1. The record went quiet in October

| Month 2026 | Commits touching a lesson file | Lesson files touched | New lesson files | All repo commits | News-card corrections registered |
|---|---|---|---|---|---|
| June | 82 | 119 | 111 | 1,425 | none (register began 8/26) |
| July | 152 | 168 | 157 | 2,497 | none |
| August | 364 | 197 | 147 | 4,401 | 6 |
| September | 292 | 130 | 68 | 5,628 | 39 |
| October | 83 | 45 | 7 | 5,941 | 69 |
| November | 20 | 17 | 2 | 6,868 | 79 |
| December to 12/25 | 17 | 14 | 2 | 7,544 | 54 |

Sources: `git log -- 'memory/auto/finding_*.md'` by month; `AGENTS/WALTER/registry/CORRECTIONS.tsv` by `correction_id` month. All run 2026-12-25.

By week, lesson-file commits ran 55, 40, 42 (weeks of 9/14, 9/21, 9/28) and then 15, 20, 18, 14, 10 (weeks of 10/5 to 11/2). **The break is the week of 5 October.**

**Cause: not established.** Three things changed within ten days of it, and I have not tested any of them: the self-correction reform of 9/26 (WILL_QUEUE 299), the boot maintenance of 10/4, and the ruling of 10/5 that a desk may run on either provider's model. In October 67% of commits carried a Claude co-author line against 88% in September; by December it was 97% and the lesson writing had not returned, so the model change alone does not explain it.

## 2. The twenty, sorted

Ranked by the number of separate days on which the lesson's file was amended. "Home of the fix" is my reading of each file's own "how to apply" text plus a check that the named tool or rule exists. "Words only" means I found no tool, form or required reader; it is a claim about what I found, not a proof that none exists.

| # | Lesson (short) | Days amended | Last amended | Home of the fix |
|---|---|---|---|---|
| 1 | A fix pass carries more errors than the work it fixed | 24 | 12/09 | **Reader**: charter's two-correction stop requires an independent read |
| 2 | A record that something was done is not the thing done | 23 | 12/21 | Words mostly; tools cover parts (`commit_check.py` intent check, `inbox_census.py`) |
| 3 | A check can read clean against the wrong thing | 22 | 12/10 | Words only |
| 4 | A clock time typed from feel runs ahead of the clock | 21 | 12/02 | **Tool**: prompt clock line (9/18); commit hook flags a stamp ahead of the clock (11/20, prints only) |
| 5 | A scan keyed on a name reads "I did not recognise it" as "it is absent" | 20 | 10/28 | Words only |
| 6 | Test the guard, not only what it guards | 18 | 11/06 | **Reader**: charter's repair rule sends consequential repairs to a reader with its own counterexample |
| 7 | A dated note carried forward never checks itself | 17 | 9/27 | **Tool**: DOCKET rows with dates, read by the boot gate and the calendar |
| 8 | Rigour on one's own claims, none on claims about another desk | 14 | 10/01 | Words only |
| 9 | A named source lends authority to a figure it never produced | 12 | 12/03 | Words mostly; `measure.py` covers byte and line counts only |
| 10 | The summary merges what the body keeps apart | 10 | 12/01 | Words only |
| 11 | A check that reports nothing may have read nothing | 9 | 9/11 | Words only |
| 12 | An instruction is overtaken between writing and delivery | 9 | 11/05 | Words only |
| 13 | A cross-check with a free number proves nothing | 9 | 9/12 | Words only |
| 14 | An unquoted shell block eats dollar figures | 8 | 11/16 | Words only (no hook found) |
| 15 | A fresh header over a stale body certifies it | 8 | 11/05 | Words only |
| 16 | Two sessions committing at once take each other's files | 8 | 12/10 | **Tool**: `commit_check.py` (8/29), typed paths and an intent check |
| 17 | "Unreachable" is a claim about the request, not the site | 7 | 12/02 | Words only |
| 18 | A label missing its qualifier gets attached to the wrong thing | 7 | 11/11 | Words only |
| 19 | A frozen spec and the pages describing it drift apart | 7 | 10/17 | Words only |
| 20 | Name the exact place not yet searched | 7 | 10/14 | **Form**: the four confidence words (SEARCH-NOT-FOUND and the rest), registered 9/1 |

**Count:** words only or mostly, 14 · a tool, 3 · a required reader, 2 · a form, 1. (First written as 13 and 4; the table above counts 14 and 3. Section 10.)

**Did the repeats stop?** The amendment counts cannot say. All twenty fall together in October (section 1). Lessons with a tool and lessons with words only look the same on this measure.

## 3. Two direct measures

**Clock stamps (lesson 4), the only one of the twenty with a machine trace.** `stamp_ahead.py` in this folder counts typed stamps that are later than the commit that added them, in PROME's four ledgers (DOCKET, WILL_QUEUE, the NOW page, the launch log).

| Window | Commits | Same-day stamps | Commits with a stamp 3 to 60 min ahead | Size, minutes |
|---|---|---|---|---|
| 9/24 to 11/20 (before the commit hook) | 2,624 | 5,393 | 8 | 16, 4, 4, 3, 3, 3, 3, 3 |
| 11/20 to 12/25 (after) | 2,212 | 9,906 | 1 | 20 |

Too thin to show a change either way: one slip of ten minutes or more on each side. The slips the lesson file records were mostly caught before commit or sit in other desks' files, which this does not read. A stamp typed ahead but committed later than the stamp is invisible to it.

**December's corrections, sorted by title (PROME, one pass).** 54 rows in WALTER's register against 488 December news cards; 49 logged by WALTER, most corrected by the owning desk after it read the primary source.

| Kind of error | Rows | Lesson that already describes it |
|---|---|---|
| Right number, wrong label, thing or name | 12 | 3, 18 |
| A secondary source said it; the primary did not | 11 | "read the primary" (in the loaded index), 13 |
| Scope overstated, or another desk's rule misstated | 5 | 10, 8 |
| A source credited with what it did not say | 4 | 9 |
| "None" or "not" that was wrong | 4 | 5, 11, 17 |
| Direction flipped | 3 | "an exact number authenticates a wrong direction" (loaded index) |
| An old event read as new | 2 | 12 |
| Own record not read | 1 | 2 |
| A correction that itself needed correcting | 1 | 1 |
| Not an error of a repeating kind (updates, revised estimates, confirmations, one missed trigger) | 11 | none |

About 43 of 54 are a kind an existing lesson names. The two largest groups are both words-only lessons.

## 4. What I have not established

- The sort in section 2 and the sort in section 3 are mine, from each file's "how to apply" text and each correction's title. No second reader.
- Section 3's register covers news cards only. Process errors (PROME's and the desks') live in daily notes and are not counted.
- More corrections can mean more errors, more cards, or better catching. Commits rose 34% from September to December.
- Why lesson writing stopped in the week of 5 October.
- A trace for the heredoc lesson (commits adding `/bin/bash` to prose) was too noisy to use.

## 5. Correction to what I told Will earlier today

I said clock slips "fell from 13 file amendments in the first week to 1 in December, as rows came to be written by a command that reads the clock itself." Both halves were unsupported. The fall in amendments is the fleet-wide fall in section 1, and the direct count in section 3 is too thin to show a fall. The hook that prints the clock dates from 9/18, before the lesson was first written.

## 6. What changed in the week of 5 October (added the same day, on Will's question)

**No single cause is established.** No ruling says "stop writing lessons." Six dated things fall in or around that week:

| Date | What happened | Source |
|---|---|---|
| 9/25 to 9/26 | Will's self-correction reform ruled (WILL_QUEUE 299): one process change a session, due domain work first, no new process rules before 10/25 | `PROME/proposals/2026-09-25_wq299-prome-self-correction-reform-RULED.md` |
| 10/3 to 10/4 | CATO's review held PROME to it (three process changes against a ceiling of one). 10/4: model switched mid-task "due to usage/rates" (Will) | `memory/2026-10-04.md` |
| 10/4 to 10/5 | Boot maintenance: PROME's charter went from 34,340 B to 23,662 B; narratives and inline lesson references moved out | `git show` of `PROME/CLAUDE.md` at 10/3 and 10/6 |
| 10/5 | Ruling that a desk may run on either provider's model (WILL_QUEUE 385). Fleet commits that week: 799, against 1,686 the week before | `PROME/proposals/2026-10-05_runtime-compatibility-RULED.md`; `git log` |
| 10/5 16:12 ET | PROME's closeout gate began to require a declaration: `--no-memory`, or each lesson named | commit `a441d4fa8c` |
| 10/28, 10/31 | Will: lessons to memory only if they change behaviour (idea 70); fewer checkers and rules | `PROME/ideas/list.tsv` line 70; memory `feedback_fewer_checkers_and_rules` |

**What the record rules out or weakens:**

| Candidate | Evidence | Verdict |
|---|---|---|
| Less repair work, so fewer lessons | PROME commits with a fix, repair, correction, reader or audit subject: 20% in the week of 9/28, 18% the week of 10/5, 19% in mid-December | Ruled out |
| The loaded index was full | 17,634 to 17,941 B from 10/1 to 10/8, against a 25,600 B cap | Ruled out |
| PROME's model changed | Fable 5.1 on most PROME commits from 9/1 through October | Ruled out |
| The memory folder link broke | Link intact on the laptop; the desktop was not checked | Not seen |
| Desks moved to the other provider's runtime | Commits with a Claude co-author line: 83% (week of 9/28), 60% (week of 10/12), 86% (week of 11/2), 97% (December). Lesson writing did not return with them | Explains part of October only |
| The closeout declaration of 10/5 | It is in PROME's gate only. WALTER, DAEDALUS, SAM and BOND fell too (15, 14, 13, 11 lesson commits in the five weeks before; 6, 0, 0, 0 in the five after) | Cannot explain the fleet |

**Two facts about the shape of the change:**

- **The kind of memory written changed.** New lesson files by month, September to December: 68, 7, 2, 2. New files recording Will's own instructions: 8, 4, 14, 9. Memory writing continued for his words and stopped for lessons the agents drew themselves.
- **For PROME it was a step and then a slide.** Lesson commits by week from 9/28: 23, 7, 7, 6, 3, 2, 0.

**PROME's reading (INFERRED, not tested):** a change of posture, not a switch. It began with the 9/26 reform, became concrete in the week of 10/5 (CATO holding PROME to the reform, the charter cut, the closeout declaration), and was confirmed by Will's words of 10/28 and 10/31. The system did roughly what he asked. Two side effects were not chosen by anyone: the loaded index froze as a September snapshot, and the step from one error to a named kind of error stopped being taken.

**One candidate not tested, and the only one that would reach every Claude desk at once:** the Claude Code program's own built-in memory instructions. Today they name four kinds of memory (user, feedback, project, reference), not "finding", and tell the agent to save only what is durable. If that wording tightened in early October it would produce exactly this shift. The session files on the laptop begin in November, so it cannot be dated here; the desktop's session files from late September and mid-October would show it.

## 7. The untested candidate from section 6, tested as far as this laptop allows (2026-12-25 16:16 ET)

Will asked what "the program's own built-in instructions" means and whether it can be checked. Result: the part of the candidate that said "save only what is durable" is ruled out as a fleet-wide cause; the rest stays untested and probably cannot be tested from our own files.

**What the instructions are.** Every Claude Code session is handed a block of text by the program before it reads any file of ours. One section is headed Memory. It is the program's, not the repo's: its sentences are inside the program file (`~/.local/share/claude/versions/2.1.358`), and no file in the repo contains them (VERIFIED, `git grep`). Session files on this laptop record the block as an `attachment` record (VERIFIED on 278 session files, this session excluded).

**Two pieces, which section 6 blurred into one.**

| Piece | What it says | Who receives it (laptop, 11/24 to 12/25) | Where it lives |
|---|---|---|---|
| Memory section | four kinds: user, feedback, project, reference; do not save what the repo already records or what only matters to this conversation | every session with a model: Opus 5.5 96 of 96, Opus 5.6 24 of 24, Fable 5.2 59 of 59 | inside the program file |
| Add-on | "Save only what is applicable and durable"; no record of completed work | Fable 5.2 only: 59 of 59; Opus 0 of 120 | NOT inside the program file (SEARCH-NOT-FOUND for two of its sentences), so it arrives another way and can change without a program update |

By launch folder: PROME 43 of 58 sessions carry the add-on; desks 16 of 214.

**What this settles.**
- The add-on cannot be why WALTER, DAEDALUS, SAM and BOND stopped: desks on Opus do not receive it. It does reach PROME today. Whether PROME's October model (Fable 5.1) received it is UNKNOWN.
- "Lesson is not one of the four kinds" explains little by itself: the fleet wrote 226 files declared `type: finding` from June to September, a kind the program does not list. The last is dated 9/30; October and November have none, December one. After 10/5, 6 of 6 new `finding_`-named files are declared `feedback` (in September about half were). Suggestive, thin (six files).
- The program's change list (`~/.claude/cache/changelog.md`, versions 2.1.270 to 2.1.300; the desktop ran 2.1.289 on 10/3, CATO `839fb4e39`) has no entry that changes what to save. Two entries touch memory writing from a subfolder launch (2.1.283 unblocked it; 2.1.285 concerns switching the feature on) and neither points toward less writing. A change list does not record every wording change, so this is SEARCH-NOT-FOUND, not absence.

**What the sessions said at the time (daily notes).** When a session declined to write a lesson it gave the same reason from 9/1 on: the error is an instance of an existing lesson (9/1, 10/1, 10/8, 10/11, 10/23, 10/29). None cites the program. What changed is the next step: through September an instance was added to the existing file; from 10/1 the notes say "none was extended". Three PROME closeouts in a row (9/30, 10/1, 10/2) were the Light tier, which skips the memory step, with candidates named and not written. Commits naming a Light closeout, PROME: September 4, October 23, November 1. WALTER: 7, 25, 36.

**Correction to section 6.** It said the desktop's session files from late September and mid-October would show the wording. Probably not: no retention setting is present, the oldest session file here is dated 11/25 and today is 12/25, which matches the program's 30-day cleanup (INFERRED from the dates; the desktop was not checked). If so, those files are gone on both machines, and the October wording cannot be recovered from our records.

**Standing of the candidate after this:** add-on, ruled out for the desks; Memory section wording in October, UNKNOWN and likely unrecoverable; the record's own account (reform, Light closeouts under usage limits, "instance of an existing lesson, not extended") needs no change in the program to explain the fall.

Limits: laptop only; 99 of the 278 session files show no model and carry neither piece (not examined further); counts of the add-on are by a search for one of its sentences.

## 8. Receipt: CATO's independent review (2026-12-25 16:55 ET)

CATO reviewed this question from the session records and committed `AGENTS/CATO/runs/2026-12-25_1650_lessons-reaching-the-task.md` (commit `97d42a6fea`). It is the better source on four points, and a reader of sections 6 and 7 should read it beside them. PROME checked three of its traces at the artifact (TERRY session line 342 holds construction rule #16 and the August pointer; the confidence-keyword instruction sits past the first 30,000 bytes of WALTER's checklist; WALTER's local lesson 74 exists) and they hold.

| CATO finding | What it qualifies here |
|---|---|
| LR-1: the 10/1 afternoon session DID extend the counterparty lesson, and 10/23 records extensions | section 7, "from 10/1 the notes say none was extended": true of the closeouts quoted, not a clean boundary |
| LR-3: TERRY's session read rule #16 with its August pointer on 12/24 11:00 ET, before the review | the account given to Will that nothing pointed TERRY back to August: the pointer had reached the session and was not connected, several compactions later |
| LR-4: in the traced session WALTER read the first 30 KB of its checklist; the keyword rule was not in what it read | the December keyword count (393 of 488) is not evidence that a read rule was ignored |
| LR-5: WALTER recorded a general lesson in its own `MEMORY.md` on 12/1 (lesson 74) | sections 1 and 6 count shared `finding_` files only; lesson-writing in desk-local files is not in that series |

No figure in sections 1 to 7 is changed by this receipt.

## 9. Receipt: NEON's review, figures re-run by PROME (2026-12-25 17:50 ET)

NEON reviewed the same question from the repository; Will pasted its review into PROME's window at 17:24 ET 12/25 (no NEON file is committed, so the figures below are PROME's own re-runs, which matched NEON's). They limit how sections 1, 6 and 7 may be read. No figure in those sections is changed. The Result at the top of this page was rewritten later the same day (section 10).

| Measured | Jun | Jul | Aug | Sep | Oct | Nov | Dec to 12/25 |
|---|---|---|---|---|---|---|---|
| Commits touching a desk-local `AGENTS/*/LESSONS.md` | 17 | 69 | 153 | 82 | 69 | 68 | 49 |
| Commits touching a desk-local `AGENTS/*/MEMORY.md` (session notes and lessons mixed) | 230 | 232 | 206 | 284 | 479 | 353 | 308 |

- Of the `LESSONS.md` file touches from 10/5 on, VULCAN has 91; the next desks have 14, 10, 9 and 8. So "the fleet nearly stopped writing lessons" (sections 1 and 6) is true of the shared `memory/auto/finding_*.md` files only.
- Fresh local lessons did not stop next-day repeats: `AGENTS/VULCAN/LESSONS.md` L-147, L-148, L-149 (12/7, 12/8, 12/9, the same typed clock stamp, each caught in the same session); `AGENTS/CORAL/LESSONS.md` line 99 (written 12/8, a file CORAL reads at boot step 4; n=2 on 12/23, n=3 on 12/24). No typed-stamp row appears in VULCAN's file after 12/9 (rows L-150 to L-163 searched for stamp, clock and date).
- The shared index is not a September snapshot as a whole: of its 84 slugs, 22 were first committed October to December (18 `feedback`, 3 `finding`, 1 `reference`); 57 of the 60 `finding` slugs date from June to September. The file is 25 lines for 84 entries.
- Confidence word first on `BOARD/SIG-W-*` cards: 11/12 to 11/26, 63 of 228 · 11/27, 21 of 22 · 11/28 to 11/30, 1 of 48 · 12/01 to 12/07, 0 of 165 · 12/08 to 12/14, 23 of 104 · 12/15 to 12/21, 55 of 141 · 12/22 to 12/25, 12 of 78. The week of 12/01 is below the pre-ruling rate; not explained (asked of WALTER, DOCKET line 1891).

## 10. Receipt: the Result rewritten, with one new count (2026-12-25 18:41 ET)

The first Result said three things that sections 4, 8 and 9 do not support, one thing no section supported, and one count that section 2's own table contradicts.

| First version | Why it was too strong | Now |
|---|---|---|
| "The whole fleet nearly stopped writing to lesson files" | true of the shared `memory/auto/finding_*.md` files only (section 9) | line 1 names the shared files and says the desk-local files continued |
| "The errors did not stop when the writing did" | the register counts corrections, not errors (section 4), and lesson writing did not stop (section 9) | line 2 |
| "a kind those lessons already describe" | two rows of section 3's table cite lessons from the loaded index that are not among the twenty | line 3 says "an existing lesson" |
| "usually within a day. The lesson file does not." | no section gave a timing; "does not" covered three different failures (sections 8 and 9) | line 4, with the count below |
| "13 of the twenty" in words, and "a tool, 4" in section 2 | by the table's own labels the count is 14 in words (rows 2 and 9 are "words mostly") and 3 in a tool; found by the reader below. PROME had given Will 13 and 4 | 14 and 3, in line 3 and in section 2's count line |

**The new count.** `correction_lag.py` in this folder, run 2026-12-25 on `AGENTS/WALTER/registry/CORRECTIONS.tsv`: for each of December's 54 rows, the day the correction was registered minus the day inside the number of the card it corrects.

| Days from card to registered correction | Rows |
|---|---|
| Same day | 37 |
| Next day | 7 |
| Two to six days | 6 |
| 21, 42, 132 and 169 days | 4 |

Limits: the register's date is the day the correction was registered, which can be later than the day the error was noticed; a row that corrects two cards is counted once, on the first card it names; the count says how soon a correction followed, not who made it. September to November were not counted: the script cannot date 17, 28 and 12 of those months' rows.

**The read (2026-12-25 18:44 ET).** One independent reader (a blind cold read, Sonnet) read this page as a candidate, with the rewritten Result and this section, before any of it went into the file: read 1 of 3 on this page. Of 23 claims, 15 held, 6 were weak and 2 were wrong. Both wrong points are fixed here: the count above (13 and 4, now 14 and 3) and a sentence in section 9 that still said the Result had not been rewritten. Three weak points were also changed, because each was an overclaim in the Result itself: "corrected by two reviews" is now "qualified" (sections 8 and 9 change no figure); line 4 no longer says every catch is a reader (the clock slips were caught before commit or in the same session); and line 4 no longer says CORAL's repeat came within days (its two repeats were recorded fifteen and sixteen days after the lesson was written). **Those five changes were made after the read and nobody has read them.**

**Weak points left as they are (declared, not fixed):** (a) section 3 says the two largest groups of corrections are both words-only lessons; for the group of 11 that rests on lesson 13 alone, because "read the primary" is not one of the twenty and was never sorted in section 2. (b) Section 9 quotes "the fleet nearly stopped writing lessons" as from sections 1 and 6; those words were the first Result's, and section 4 still says "why lesson writing stopped" without the word shared. (c) The reader checked that each Result line is supported by the sections it cites and re-ran the two register counts; it did not re-run the commit and session counts in sections 1, 6, 7 and 9, and did not test the two pointers into the program's own files. (d) "All twenty go quiet" means amended much less often: some of the twenty were still amended in December (section 2's last-amended column).
