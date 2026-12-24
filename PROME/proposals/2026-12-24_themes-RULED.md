# Theme folders: how one opens, who is brought in, how it is kept alive (Will, 2026-12-24)

**Written:** 2026-12-24 13:17 ET (`date`) by PROME session prome-a29 (Claude Code session `3d82ebe4`, laptop). **Revised after the plan read:** 2026-12-24 13:20 ET (`date`), sections 1 to 4; the reader's flags and what was done with each are in section 6.
**What this is:** the record of Will's answers in PROME's chat on 2026-12-24, and the plan text of one new page, `PROME/themes/README.md`, drafted here for its plan read before the page is created (`PROME/CLAUDE.md` § Session Process Controls, Review budget: the page adds rules to PROME's own conduct, so it takes one read on this plan and one on the result).
**No WILL_QUEUE row:** Will ruled in an interview he asked for; nothing was left waiting for him. The obligations are DOCKET rows (the next-look rows of the two new themes).

## 1. Will's words

Prompt-hook clock 12:33 ET 12/24, verbatim: "Okay I'd like us to examine some of the new  processes and additions we have been working on?  Things like PMail and the thread/central idea based forums". PROME first read "forums" as the `FORUM/` folder; Will's later answer (row 5 below) shows he meant the theme folders under `PROME/themes/`.

Prompt-hook clock 12:44 ET 12/24, verbatim: "Okay interview so I can provide clarification". PROME then put twelve questions in three sets of four. His answers are verbatim. The questions are given as asked except row 10, shortened here; the text of each option he chose is given with "I" changed to "PROME" and examples cut.

| # | Question as put to him | His answer |
|---|---|---|
| 1 | What problem should idea-based threads solve for you? Pick every one that applies. | "Stories are scattered, Ideas die quietly" (not chosen: "Desks miss each other", "Desks never argue") |
| 2 | What counts as a 'central idea' that gets its own thread? | "A market theme, A possible trade" (not chosen: "A question you ask", "A system project") |
| 3 | How should desks take part in a thread? | "Nothing new from desks" (the option's text: desks keep writing memos and packets as now; PROME assembles each thread from that existing mail and keeps a short current summary at the top) |
| 4 | Who is the main reader of a thread? | "The desks" |
| 5 | You chose desks as the main readers of a thread, with no new writing duty for them. How should a thread actually reach a desk? | His own text, verbatim: "Lets change this up a bit  I am envisioning that this arrise naturally out of an idea of concept we are focusing on.  And having agents that CAN add context or useful information can be brought in and help.  For example our threads/folders discussing Disney and Ellison among others." |
| 6 | You said ideas die quietly. What should keep a thread alive once it exists? | "A next-look date (Recommended)" (the option's text: each thread carries a date and an owner desk on the calendar; when it comes due PROME wakes that desk with the thread, the same way due rows work today) |
| 7 | Who decides which ideas get a thread? | "PROME opens, tells you" (the option's text: PROME opens a thread when a story spans two or more desks or a possible trade appears, and names it in that day's report; Will closes any he does not want) |
| 8 | How big should the first try be? | "No trial, build it" |
| 9 | When a new theme folder opens (like Disney or Ellison), how should desks that can add something be brought in? | "Named desks plus open call" (the option's text: PROME wakes the desks that obviously hold evidence, each with one question, as on Disney; every other desk sees the list of active themes in its next wake-up brief and adds a note only if it has something) |
| 10 | What should a new theme start as? (Disney has 175 files; Ellison 22; the biotech one 13.) | "Light, grows on evidence" (the option's text: starts as the question, one living thesis page, a dated-events list and a log; it gains the front page, weekly note and tracker only when a trade gets close or Will asks) |
| 11 | The biotech theme (ASCL) has had no log entry since 10/23. What should happen to a theme that goes quiet? | "Never close, go dormant" (the option's text: themes are kept forever and simply marked dormant; any new evidence wakes them) |
| 12 | Which of today's cross-desk stories, if any, should become a theme folder now? | "Carvana trusts, auto credit", "No spare oil" (not chosen: "None yet", "China local debt, Vanke") |

## 2. PROME's reading, where his words leave a gap (PROME's, not his)

- **Rows 7 and 11 together.** Row 7's option let Will close a theme he does not want; row 11 says a quiet theme is never closed. PROME reads both as standing: Will may stop any theme by naming it, a quiet one goes dormant, and in neither case is the folder deleted.
- **When a theme counts as quiet.** Row 11 gives the outcome, not the test. PROME's test is two next looks in a row that add nothing. The number two comes from the option Will passed over in row 11 ("its next-look date passes twice with nothing new"); he did not set it and may change it.
- **Row 5 and row 4.** PROME reads row 5 as replacing the delivery question only: desks remain the readers (row 4), and a theme reaches a desk when PROME brings that desk in or through the list in its brief (row 9).
- **What "tells you" means** (row 7): the theme is named in that day's boot or closeout report under "Done without asking", with its commit.
- **Figures.** Rule 6 of the page extends to every theme the citation order Will gave for the Disney folder on 2026-12-16 ("Please make sure we are citing our figures properly"; `PROME/themes/disney/README.md` § Citation standard). He has not said it applies to every theme.
- **Clerical parts with no answer behind them:** only PROME writes in a theme folder (root Git Protocol: a desk commits in its own directory); desk answers are filed under `desk-notes/`; the next row is registered before the old one is marked done.
- **Launch authority is unchanged.** His answers say who is brought in, not that a wake needs no rule. The page maps each wake to a rule that already exists and grants nothing.

## 3. Plan text of `PROME/themes/README.md` (the page to be created, whole)

> # PROME/themes/: theme folders
>
> **Record:** `PROME/proposals/2026-12-24_themes-RULED.md` (Will, 2026-12-24). **Owner:** PROME, as research librarian. A theme folder is not a desk: no seat, no inbox, no STATUS, no roster entry. Only PROME writes in a theme folder; desks keep their own records in their own directories and the theme folder points at them.
>
> ## What a theme folder is for
>
> One place where a market theme or a possible trade that crosses desks, or that no desk owns, is assembled so it can be read from start to finish and is not dropped after one memo.
>
> ## The list
>
> | Theme | Folder | State | Next look |
> |---|---|---|---|
> | (one row per theme: its name, its folder, ACTIVE or DORMANT, and for an ACTIVE theme the DOCKET line and date of its earliest PENDING row) | | | |
>
> A theme is ACTIVE while at least one PENDING row in `PROME/DOCKET.tsv` names its folder, and DORMANT when none does.
>
> ## Rules
>
> 1. **Opening.** PROME opens a theme when one of these needs a single home: an idea Will and PROME are working; a story already crossing two or more desks; a possible trade. PROME names the new theme in that day's report under "Done without asking". Will's word governs every theme: he may rename one or stop one by naming it. A stopped theme is made DORMANT with his words in its log, and its folder is kept (rule 5).
> 2. **Starting size.** A new theme starts with four files: `README.md` (the question, and which desk owns which evidence), one living thesis page under `theses/` that opens with a short current summary, `catalysts.tsv` (dated events and what each settles) and `log.md` (one line per session touch). A front page, a weekly note, a price tracker, locked predictions and a citation check are added only when a trade is close or Will asks.
> 3. **Bringing desks in.** Desks get no new standing duty. At opening, the theme's README names each desk whose own files show evidence and the ONE question for it. PROME puts that question to the desk at a wake that rule 7 allows. Every launch brief PROME writes also lists every theme, an ACTIVE one with its question in one line and a DORMANT one by name, each with its folder, and says: if you hold something on one, add a short note to your memo. PROME files each answer under the theme's `desk-notes/`, pointing at the desk's own file. A desk Will opens himself does not get PROME's brief, so it sees the list only if told.
> 4. **Next look.** The earliest PENDING row naming an ACTIVE theme is its next look; the row names its owner, PROME or one desk. When a desk's row comes due, PROME wakes that desk as for any due row and names the theme folder in its brief; the desk reads what is new and reports in its own memo. PROME then updates the thesis page in place, adds one line to `log.md` and, unless rule 5 makes the theme DORMANT, registers the next row before marking the old one done.
> 5. **Quiet themes.** A theme is never closed or deleted. A next look that adds no dated fact to the thesis page is logged QUIET. After two QUIET next looks in a row, PROME registers no further row, marks the theme DORMANT in the list and in its own README, and says so in that day's report. When a memo or card PROME reads bears on a DORMANT theme, PROME adds a log line and a new next-look row, which makes it ACTIVE again.
> 6. **Figures.** Every figure carries its value and period, what it measures, the file and line it was read at, and the date. A figure found wrong is corrected where it stands and Will is told.
> 7. **What a theme never does.** It makes no trade recommendation (construction is TERRY's; the decision is Will's), moves no desk's odds, grade or gate, and routes no signal (signals go through WALTER). This page grants no launch authority. A wake for a theme rests on `PROME/CLAUDE.md` § Ask First as it stands: a due DOCKET row; for a theme Will named, a follow-up inside approved work (Tier 1); for a theme PROME opened alone, a class C9 commission, at most two per boot, or else the desk's next due row.

## 4. What is built under this record

| Item | Where |
|---|---|
| The page above | `PROME/themes/README.md` |
| Two new themes, light form, each with a next-look DOCKET row | `PROME/themes/carvana-auto-credit/`, `PROME/themes/spare-oil/` |
| The three existing themes entered in the list | Disney ACTIVE (DOCKET line 1688, 2026-12-27); Ellison ACTIVE (DOCKET line 811, 2027-03-02); ASCL DORMANT (no PENDING row names it; last log line 2026-10-23) |
| The theme lines in launch briefs | from the next brief PROME writes |
| The carrier, so a later PROME session meets this page | `PROME/STATUS.md` § Live Surfaces / Ownership, the "Theme home" rows (boot-read whole): two new rows and a pointer to the page |

## 5. What does not change

`FORUM/` (session mode and standing buckets) is untouched and unused by this. PMAIL is unchanged. No desk charter, no root or fleet rule, no launch authority, no routing and no gate changes.

## 6. Reads and residue

**Read 1 of the episode, the plan read** (one Opus cold reader, 2026-12-24 about 13:18 ET; its ledger is kept at `PROME/reports/2026-12-24_reader-ledger_themes/PLAN_LEDGER.md`): 34 claims, 16 hold, 14 weak, 4 wrong.

| Flag | What the reader found | Disposition |
|---|---|---|
| Wrong 1 | Rule 1 dropped "or a possible trade appears" from Will's row 7 | FIXED: rule 1 names it |
| Wrong 2 | Rule 4 said exactly one PENDING row; Disney has several | FIXED: at least one; the earliest is the next look |
| Wrong 3 | "Drop" in rule 1 against "never closed" in rule 5 | FIXED: Will stops a theme; it becomes DORMANT; the folder is kept |
| Wrong 4 | "eight questions" against twelve rows | FIXED |
| Weak 6 | The reading that Will does not close a theme sat among his words | FIXED with wrong 3: moved to section 2 and reversed |
| Weak 12, 13, 14 | Rule 4 did not say who wakes, who writes, or how it meets rule 5 | FIXED in the rewrite of rule 4 that wrong 2 required |
| Weak 15 | A dormant theme had no path back: briefs listed only active themes | FIXED (it would have changed what a session does): briefs list dormant themes by name; rule 5 says who revives |
| Weak 16 | Rule 3 asked every desk with no number while the two-per-boot cap sat only in section 2 | FIXED (same reason): rule 7 maps each wake to its existing rule |
| Weak 17 | ASCL had no rows, so no rule could set its state | FIXED (same reason): state is defined by whether a PENDING row exists |
| Weak 10, 18 | The summary at the top of the thesis page was missing; a STATUS pointer named no real heading | FIXED: a few words each |
| Weak 5, 7, 8, 9, 11 | Questions reworded; the source of the number two; an inference about seeding; rules with no answer behind them; whether row 5 replaced row 4 | Disclosed in sections 1 and 2; nothing on the page changed for them |

**Residue declared:** rule 6's reach beyond Disney and the number two in rule 5 are PROME's and are labelled so in section 2. "Bears on" in rule 5 and "a trade is close" in rule 2 are judgements left to the session.

**Read 2, the result read** (one Opus cold reader, about 13:21 ET; `PROME/reports/2026-12-24_reader-ledger_themes/RESULT_LEDGER.md`): 30 claims, 16 hold, 12 weak, 2 wrong. The page matched the plan text word for word and the three list rows were true. Both wrongs were one defect: the state was defined two ways (by whether DOCKET rows exist, and by being marked DORMANT), which disagree for any theme with several rows, as Disney has. FIXED in one edit of the page: the State column is the state; rule 5 said what happens to rows. That fix changed a rule's meaning, so it earned the third read.

**Read 3, the third and last** (one Opus cold reader, bounded to the diff of that edit, about 13:23 ET; `FINAL_LEDGER.md` beside the others): 12 claims, 5 hold, 6 weak, 1 wrong. The wrong: a theme Will stopped could be switched back on, because the rows the edit kept (rows he ordered, such as Disney's weekly watch) go on producing memos that revive it; and a row for a decisive later event could be closed when a theme went quiet. Three reads is the ceiling (`PROME/CLAUDE.md` § Review budget), so this is a disposition, not another read:

- **WITHHELD on the page:** (a) what becomes of a stopped theme's state and rows, in rule 1; (b) closing a DORMANT theme's remaining rows, in rule 5. Each is replaced by a sentence that acts on no guess: when Will stops a theme, PROME asks him what becomes of each row and changes nothing until he answers; PROME closes no row because a theme went DORMANT; a theme Will stopped is revived only by his word.
- **Those replacement sentences were written after the final read: IMPLEMENTED, not independently verified.** The page therefore differs from the plan text in section 3 in the state sentence under the list and in rules 1 and 5; the page governs.
- **The defect is DOCKET line 1876** and goes in the closeout report. A further read is Will's to authorize by name.

**States, 2026-12-24 13:26 ET (`date`):** rules 2, 3, 4, 6 and 7 and the list: IMPLEMENTED, read twice (plan and result). Rule 1's opening and rename parts and rule 5's quiet test: IMPLEMENTED, read. The two withheld parts: STILL UNRESOLVED. reads: 3 of 3.

**Weak flags of reads 2 and 3 not acted on (residue):** "a theme Will named" counting as approved Tier 1 work is PROME's reading of the charter, not his words (rule 7); `PROME/state/CALENDAR.md` shows only 21 days, so Ellison's row is not on it; a source that refuses on two looks is now NOT MADE rather than QUIET, with no limit on how long that can go on; "an order of Will's for a regular look" names Disney's weekly watch and no test for others.

## 7. Built under this record on 2026-12-24

| Item | State |
|---|---|
| `PROME/themes/README.md` | created; list holds five themes |
| `PROME/themes/carvana-auto-credit/` | four files; next look DOCKET line 1874 (2026-12-29); packet to OTTO with the one question and five stale lines |
| `PROME/themes/spare-oil/` | four files; next look DOCKET line 1875 (2026-12-31); packets to HAWK (with a correction to PROME's own 9/10 packet) and BRENT |
| ASCL | DORMANT in the list; its own README is unchanged |
| Carrier | `PROME/STATUS.md` § Live Surfaces / Ownership: two theme rows and the rules row |
| Briefs | `PROME/reports/2026-12-24_thursday-due-rows/BRIEF.md` § Theme folders, for the rest of today's launches |

