# The twenty most-repeated lessons, sorted by where the fix lives

**Date:** 2026-12-25 · **Author:** PROME (prome-688) · **Asked by:** Will, in chat, after reading the agent essays ("Why do we think the lessons were able to be forgotten even though they were written down?").
**Status:** one pass by PROME, not read by anyone else. States no rule and changes none.

## Result in four lines

1. **The yardstick I proposed does not work.** I meant to count amendments to each lesson file as repeats. The whole fleet nearly stopped writing to lesson files in the week of 5 October, so every one of the twenty goes quiet at the same time, whatever its fix.
2. **The errors did not stop when the writing did.** Published corrections to news cards ran 39, 69, 79 and 54 a month from September to December (December is 25 days).
3. **13 of the twenty have words as their only or main home.** By my title-level sort, about 43 of December's 54 corrections are of a kind those lessons already describe.
4. **What catches them is a second desk reading the primary source,** usually within a day. The lesson file does not.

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

**Count:** words only or mostly, 13 · a tool, 4 · a required reader, 2 · a form, 1.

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
