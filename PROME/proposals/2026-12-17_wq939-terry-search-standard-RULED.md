# WQ-939 PROPOSAL: a search standard for open trade questions at TERRY

**Written:** 2026-12-17 14:05 ET (`date`) by PROME session prome-8fb (context 8fbba34d, desktop). **Status:** PROPOSAL, not ruled. Nothing in TERRY's files changes until Will rules; the charter edit is TERRY's own, after one blind read of this text (the plan read) and one of the result.

## ⏸ 2026-12-17 15:34 ET (`date`): WITHDRAWN AS WRITTEN on Will's word; revision in progress

Will, PROME's chat 15:32 ET 12/17, on this proposal (his whole message is quoted in `AGENTS/TERRY/inbox/2026-12-17_from-PROME_will-1532-screen-correction-and-demonstration.md`): "Revise WQ-939 before asking me to adopt it. Keep scope disclosure, saved calculations and clearly labelled quick looks. Do not make arbitrary expiration/width quotas or mandatory outside readers the definition of diligence."

Effect on the text below: Option A's item 2 ("three expiries or more and three widths or more") and Option C (a reader before every answer) are not to be offered as the definition of diligence. Options A to D below are kept as the record of what was first shown at 14:05 ET and are NOT the live question. The revised recommendation is written in a new section of this file after TERRY's critique lands (DOCKET line 1738), and is shown to Will with that critique beside it.

Correction to the basis: the wider search that followed this proposal (`AGENTS/TERRY/research/2026-12-17_shorts-off-the-jump/wide_screen.py`) scored 19 names on volatility-matched days and 8 on all days in one ranked column; its comparative conclusion is withdrawn (PROME to Will in chat, in the minutes after his 15:32 ET message 12/17; the stamp "15:36 ET" that PROME typed on that message was not read from the clock). A search standard that asks only for breadth would have passed that search.

## Will's words

PROME's chat, verbatim, 14:03 ET 12/17: "okay regardless of whether we place any trades or not we need to fix this aspect of TERRY because I do not think it did its due dilligence in investigating possible trades"

Earlier, same subject, 14:35 ET 12/16 (record `PROME/reports/2026-12-16_how-terry-decides/NOTE.md`): "How does TERRY decide what is worth a trade or not?  I think I would like to investigate that and decide if we agree with how it is set up currently"

## What happened (12/17, from the committed files and TERRY's own account)

| Fact | Source |
|---|---|
| Will asked at 13:44 ET whether to enter shorts off the day's jump. PROME's brief reached TERRY about 13:45 ET with a 15:10 ET deadline | ORCH_LOG TERRY touch 2 |
| TERRY's memo is stamped 13:47 ET and committed 13:48:10: about three minutes of 85 available | commit d091284bb0 |
| Names priced: QQQ, Nvidia, the chip fund SMH. SMH was priced and left out of the memo. No screen of the day's gainers; AMD, Broadcom, Micron options, the index funds and banks were not priced | TERRY's message 14:02 ET; `PROME/inbox/processed/2026-12-17_from-TERRY_shorts-method-and-correction.md` |
| The one idea shown (QQQ Feb-19 630/610 put spread) was already on its list from 12/03, re-priced; "I did not test whether it was the best pair". Other widths, later months, single puts and calendars were not compared | same |
| Two history figures (69% lower next day; 37% lower a month later) came from one narrow definition; the wider one gives 52% and 47%. The code was not saved at first | same; `AGENTS/TERRY/research/2026-12-17_shorts-off-the-jump/` |
| PROME relayed the answer and the figures to Will at 13:49 ET without asking what had been searched | this session |

## Classification (instruction, situation, action, consequence)

| Part | Finding |
|---|---|
| What TERRY's charter asks and was skipped | Mode 3 (Options Structure): "Compare outright options vs verticals vs calendars vs shares/ETF". The card template asks for "Alternatives considered". Neither was done for the idea shown |
| What the charter never asks | Which NAMES to look at when a question gives a view and no instrument. The charter and `RISK_SCORING.md` § 1b judge one named idea (ACT, WAIT, PASS); nothing tells TERRY to search. No screening tool exists in `AGENTS/TERRY/scripts/` |
| What PROME's brief got wrong | It asked "is anything beyond the approved card justified" and capped the answer at two candidates. It asked for no screen and no scope statement |
| Consequence | Will received "no new short" resting on a three-name look and on history figures stronger than the data. No trade was placed or missed on it; he asked before acting |
| Kind | Part omission against a written line (structures), part a gap in the rules (names), part PROME's brief |

Related, not the same: on 12/16 PROME noted that a fairly priced idea tends to become a "no" at TERRY (the note above, observations 2 and 3). A search standard does not change TERRY's bar; it changes what is put in front of the bar.

## Option A (PROME recommends): the search standard, the tool, and PROME's side

**Text for `AGENTS/TERRY/CLAUDE.md`, a new mode after Mode 3, inserted by TERRY in one edit:**

> ### 3b. Open trade question: search before you answer (WQ-939, Will 2026-12-17)
> An open question gives a view and no instrument ("should we short this jump?"). Its answer is a search.
> 1. **Names.** Screen the standing list (`setups/SCREEN_LIST.md`: the index and sector funds; every name a desk holds a dated view on in that direction; the names Will holds, where known) and the day's largest movers in the direction of the question. `scripts/screen.py` runs it.
> 2. **Structures.** For each name that survives the screen, price spreads at three expiries or more and three widths or more, the single option, and shares. Rank by cost against payoff.
> 3. **Show the search.** The answer carries a table of every name: priced · looked at and not priced · not looked at, and the time spent. Anything priced and left out of the recommendation is listed with its reason.
> 4. **History figures.** Each states its definition and count, with one other reasonable definition beside it. The code and its output are committed with the answer.
> 5. **Quick look.** When an answer is wanted at once, give it, label it QUICK LOOK, and say what the full search would add and how long it takes. While time remains before the stated deadline, a QUICK LOOK is followed by the search without a further ask.
> The verdict rules are unchanged (ACT, WAIT, PASS; `RISK_SCORING.md` § 1b), and NO CARD is a full answer after a search.

**The tool.** TERRY turns the code from today's wider search into `AGENTS/TERRY/scripts/screen.py` and writes `setups/SCREEN_LIST.md`, so the standard costs minutes. TERRY's estimate for about 25 names: 10 to 15 minutes.

**PROME's side (PROME's own conduct, stated here so it is on the record).** A brief that carries an open trade question asks for the search and sets no cap on candidates. PROME does not relay a trade answer to Will without the table in item 3, and says how long the desk spent.

## Option B: disclosure only

Items 3, 4 and 5 of the text. TERRY may still look at three names, but must say so, label it QUICK LOOK, and save its history code. No required breadth, no tool.

## Option C: A, and an independent reader before the answer reaches Will

Every answer to an open trade question from Will is read by an outside reader (Opus) before PROME relays it. Adds roughly 10 to 20 minutes and one launch per question.

## Option D: decide after a look-back

No rule now. The reader study offered on 12/16 runs first (the last two weeks of TERRY's passes: did each cite an allowed reason, how wide was each search), and the rule is written from its findings.

## Cautions (they hold for A unless stated)

- **Slower answers.** A full search takes 10 to 15 minutes by TERRY's estimate, untested; a quick look still comes first when asked.
- **More ideas is not more trades.** The sizing gate is closed and the default is $500 a card. A screen ranks structures by price; it does not test whether the view is right, and TERRY does not own views.
- **It does not address "fair becomes no".** If Will's concern is also that TERRY's bar is too high, that is a second question (the 12/16 note) and this proposal leaves it open.
- **Vendor quotes.** The screen runs on vendor option quotes; the broker's chain decides any order.
- **The numbers are PROME's draft.** "Three expiries, three widths" and the contents of the standing list are not tested; TERRY's view on them goes to Will beside PROME's.
- **Review class.** The edit adds a rule and an evidence requirement to a desk charter: one blind read of this text before the edit and one of the result. TERRY's charter is 26,000 B by `measure.py` against its 50,000 B ceiling.
- **One instance plus one near-instance.** The basis is 12/17 and the 12/16 yen idea; no count of how often TERRY's searches have been narrow exists (option D would produce one).

---

## REVISED RECOMMENDATION, PROME's DRAFT (2026-12-17 15:35 ET, `date`; written BEFORE TERRY's critique and before the demonstration; both may change it)

**States:** this section is a DRAFT. Nothing in it is installed anywhere. It becomes the live question only when it is shown to Will with TERRY's critique beside it.

### What changed from the first version, and why

| First version (14:05 ET) | Now | Reason |
|---|---|---|
| "three expiries or more and three widths or more" per name | removed | Will: no arbitrary expiration or width quotas. The 14:07 ET search met a breadth count (35 names, 1,196 spreads) and still ranked on two bases |
| Option C, an outside reader before every answer | removed | Will: no mandatory outside reader as the definition of diligence |
| A standing screen list as the starting point | the starting point is the desk views and catalysts that bear on the question; a list is a convenience | Will's order for the demonstration: views and catalysts first, then candidates with reasons |
| "Rank by cost against payoff" | a score is shown with its basis and count, on one basis for every ranked row; a name without comparable history is shown as that, unranked; all-days history and implied against realized volatility sit beside it as checks | Will's item 5 |
| Verdicts ACT, WAIT, PASS only | each candidate also lands in one of UNATTRACTIVE, PROMISING BUT UNCERTAIN, NOT ASSESSED, with the concrete reason | Will's items 3 and 4; his 12/03 "worth a look, then grade" |
| nothing on timing or on the book | entering against waiting, including waiting losing the entry; approved-but-unfilled cards apart from holdings | Will's item 3 |

Kept, in his words: "scope disclosure, saved calculations and clearly labelled quick looks".

### The workflow proposed (seven lines; an answer to an open trade question shows these)

1. **Views and catalysts first.** The dated desk views and the scheduled events that bear on the question, each with its source. A view that is missing or stale is said to be so.
2. **Candidates, each with its reason for being in.** From line 1 and from what drove the move. Names considered and left out are listed with why.
3. **Structure and horizon chosen to suit each strong candidate.** The expiry follows the catalyst or the thesis's timing; the structure follows the payoff wanted. The answer says why this one and what else was compared. No count is required.
4. **Scope.** What was assessed, what was not, and the time spent. An answer given at once is labelled QUICK LOOK and says what a fuller answer would add.
5. **Saved calculations, one basis.** Every figure names its basis and count; code and output are committed. Rows ranked together are scored the same way. A name without enough comparable history is shown as a limitation. Cross-checks are shown as checks.
6. **Each candidate classed, with the concrete reason.** UNATTRACTIVE (poor payoff, cost, timing or weak thesis) · PROMISING BUT UNCERTAIN (listed with odds and payoff; the odds are locked and graded later) · NOT ASSESSED (and why). "No proven edge" alone is not a reason.
7. **Entering against waiting, and the book.** What waiting risks, including losing the entry; what entering now risks. Approved-but-unfilled cards are named apart from holdings.

**PROME's side (its own conduct, already binding on PROME through `memory/auto/feedback_open_trade_question_gets_a_search_not_a_look.md`):** the brief asks for the above and sets no cap; before relaying a ranking or a "best / only / expensive" claim PROME reads the basis line and tells Will what the answer does not establish.

### Where it would live (the choice that is Will's; nothing here is a permanent change until he rules)

- **A.** A short section in TERRY's charter (the seven lines). A charter rule change: one read of the text before the edit and one of the result under PROME's own review rule; no reader on later answers.
- **B.** A one-page working note in TERRY's own directory, used on its next open trade questions, with no charter edit; Will looks at one real answer made with it and then decides whether to encode it.
- **C.** Nothing written at TERRY. PROME's briefs carry the seven lines each time.

PROME's recommendation is given after TERRY's critique and the demonstration, not before: the first version was recommended before it was tried, and that is the error being repaired.

### States of the pieces (filled in as they land)

| Piece | IMPLEMENTED | TESTED (author) | INDEPENDENTLY VERIFIED |
|---|---|---|---|
| The mixed-basis finding | n/a | n/a | found by NEON, confirmed by CATO (Will's report; their files are not in the repository); PROME recomputed it from `wide_screen_all_spreads.tsv` |
| TERRY's correction memo | pending | pending | pending |
| The repaired screen (`AGENTS/TERRY/scripts/put_spread_screen.py`) | pending | pending | pending (one bounded read planned) |
| The demonstration on the saved case | pending | n/a | pending |
| This workflow text | DRAFT | not tried | no |

---

## AS SHOWN TO WILL (2026-12-17 15:46 ET, `date`): the revised question, TERRY's critique beside PROME's recommendation

**The live question is the WILL_QUEUE 939 row as revised at this time** (seven lines; options A charter, B briefs-only trial, C nothing at TERRY). PROME recommends A; TERRY recommends "a shorter version of A".

| Point | TERRY's critique (its memo, unedited there) | PROME |
|---|---|---|
| Where candidates come from | desk views and dated events; movers are a prompt, not evidence; no standing list (it would go stale) | agrees; line 2 |
| Expiry and width counts | drop: "My search met that quota and still reached a wrong conclusion" | agrees; removed |
| Ranking by payback | a check, shown with its basis; never two bases in one ranking; state the number of separate past periods | agrees; line 6, with "every figure from a saved quote or calculation" added after the outside read (rows 28 and 31) |
| Showing the search | three lists with a concrete reason for each exclusion | agrees; line 4 |
| Quick look | keep, labelled | agrees; line 1 |
| Outside reader on every answer | drop; "better saved for a new tool or a surprising claim" | agrees; not in the text |
| PROME's side | no cap; read the basis before relaying a ranking | in force through PROME's memory rule |
| Cost per question | 10 to 20 minutes, mostly reading desk views; one case does not prove it | not tested beyond the one case |
| What it does not fix | whether TERRY's bar for a card is too high | same; a separate question |

### States at this time

| Piece | IMPLEMENTED | TESTED (author) | INDEPENDENTLY VERIFIED |
|---|---|---|---|
| The mixed-basis finding | n/a | n/a | NEON and CATO (Will's report); PROME's recompute; the reader's rows 14 to 20 |
| TERRY's correction (part 1 figures) | yes | yes | figures reproduce (rows 14 to 20); ONE sentence wrong (row 21), correction asked of TERRY, not yet in |
| The repaired screen | yes (TERRY 7379190bc8) | 8 tests, re-run by PROME | HOLDS WITH LIMITS: no fallback, one basis per table, ten counterexamples; limits: overlapping days are counted, not separate periods (row 10); a name with no eligible spread at an expiry drops out silently (row 11) |
| The reworked case (part 2) | yes | one-off scripts, no tests | arithmetic spot checks only (rows 27 to 31): two money figures weak (chip-fund cost; cost of waiting); the desk views and odds it quotes were NOT checked |
| TERRY's changes after the read | pending | pending | will NOT be independently verified; no further read is asked |
| The seven-line workflow | text only | tried once (12/17) | no |

Residue (declared, 2026-12-17 15:46 ET): reader rows 10, 11, 12, 13, 22, 23, 25, 26, 28 and 31 are open with TERRY (packet `AGENTS/TERRY/inbox/2026-12-17_from-PROME_outside-read-of-screen-repair.md`); rows 28 and 31 were told to Will in chat with this section.


---

## RULED A WITH TWO CLARIFICATIONS (Will, 2026-12-17 18:14 ET prompt clock; recorded 2026-12-17 18:16 ET, `date`)

**His whole message, verbatim (it arrived as pasted text in PROME's chat, nothing typed around it):**

> I support revised A with two clarifications: apply sample-size and overlap requirements specifically to historical estimates, and make every recorded probability name its exact event and horizon. Explain or withdraw the “$375 fair value” calculation; probability of breaking even must not be treated as probability of maximum payout.
>
> Then encode the workflow and close this repair with the existing verification limits preserved. No additional broad audit or recurring reader. We will judge whether it helps on the next ordinary trade question.

**What PROME takes from it.** (1) Option A: TERRY writes the workflow into its charter. (2) Line 6 changes: the sample-size and overlap statement attaches to historical estimates, not to every figure. (3) Line 7 changes: every recorded probability names its exact event and horizon, and a probability of breaking even is never used as the probability of the maximum payout. (4) TERRY explains or withdraws the "$375" figure (its addendum of 12/17, item 1: "At my own 25% odds it is worth only about $375", the chip-fund 440/425 put spread; 25% of the $1,500 maximum payout is $375). (5) The repair closes with its states as they stand in the section above: nothing is upgraded to independently verified. (6) No broad audit and no recurring reader. The two bounded reads of this text that the 939 row named (one before TERRY's edit, one after) are single reads of one short text, not a recurring reader; they are the last reads of this repair.

### The text TERRY adds to its charter (final; lines 1 to 5 are as shown to Will; lines 6 and 7 carry his clarifications)

**Open trade questions.** When Will or PROME asks an open question (one that names no single idea, such as "should we be short after this move?"), the answer:

1. Says the question as understood, the time available, and whether this is a QUICK LOOK. A quick look is allowed and is labelled as one.
2. Starts from the dated desk views and scheduled events that bear on the question. Candidates come from those and from what drove the move, and each one's reason for being in is stated.
3. For the strongest few candidates, compares the structures and horizons that fit the event and the cost, and says what was not compared.
4. Sorts every name touched into UNATTRACTIVE, PROMISING BUT UNCERTAIN or NOT ASSESSED, each with its concrete reason (poor payoff, cost, timing, weak thesis, missing evidence or another named reason). No proven edge, alone, is not a reason to reject.
5. Compares entering now with waiting, including the chance that waiting loses the entry, and names approved-but-unfilled cards apart from holdings.
6. Takes every figure from a saved quote or calculation and names its basis. A historical estimate also states its sample: how many separate past periods stand behind it, and that its windows overlap where they do. Rows ranked together share one basis. Thin history is shown as a limitation and never replaced by a different basis inside the same ranking. History and implied-against-realized volatility are checks, not answers.
7. Writes every probability with its exact event and horizon (for example "QQQ closes at or below 630 on 1/15"). A probability of breaking even is never used as the probability of the maximum payout; an expected value is computed from the probabilities of the payoffs it multiplies. Odds on the promising ideas are locked, and the code and output are committed.

No expiry or width quota, no standing candidate list, and no outside reader on each answer.

### Invariants for the two reads
- Nothing in the text sets a minimum number of names, expiries, widths or minutes, or requires a reader.
- Nothing in it changes TERRY's bar for a card, any sizing rule, any gate, or who approves a trade (root rule #5 stands).
- Lines 1 to 5 say what the 939 row's lines 1 to 5 said.
- Line 6's sample statement applies to historical estimates only.
- Line 7 covers every recorded probability, not only locked odds.

### States at the ruling (unchanged from the section above, as Will directed)
The repaired screen: IMPLEMENTED, TESTED by TERRY (tests re-run by PROME), one independent read HOLDS WITH LIMITS; TERRY's second pass after that read is NOT independently verified. The reworked case: arithmetic spot checks only. This workflow: tried once, 12/17, and that try needed correcting. Whether it helps is judged on the next ordinary trade question (Will).

### The read before the edit (2026-12-17 18:18 ET, `date`): 0 wrong, 4 cautions; the text above is unchanged
One blind read-only reader (Opus, name wq939-plan-reader), six questions and five counterexamples of its own. Reads on this text: 1 of 3. Nothing was fixed, because nothing was marked wrong. **Declared residue, each caution as the reader gave it:**
- **The expected-value sentence in line 7 is PROME's wording, not Will's.** It applies his point and adds no rule, but he did not say it, and it is awkward ("an expected value does not multiply anything"). The reader's meaning-neutral rewording, on record and not applied: "in an expected value, each payoff is multiplied by the probability of that same payoff."
- **Line 6's "saved quote" does not say the quote must be dated or current.** A literal reader could reuse an old saved chain. TERRY's Hard Boundary 4 ("Pull live market data before citing price/level/vol") and root rule #4 sit beside it and still govern.
- **Line 1 allows a QUICK LOOK and does not say which lines it may skip.** One reading lets it skip lines 6 and 7. This wording is as Will saw it.
- **The neighbour of the error Will named is not caught.** A session can take the probability of the full-payout event, multiply it by the maximum payout, and leave out the partial payouts between the strikes and the premium paid. That obeys line 7 and still misstates value. A stricter sentence (outcomes that cover every case, premium netted or the result labelled gross) would add two requirements Will did not rule; it is his to add. Told to Will in chat with the encoding report.

### ENCODED, and the read of the result (2026-12-17 18:26 ET, `date`): 0 wrong, 2 cautions; REPAIR CLOSED
- **Encoded:** TERRY commit `dfe668e2a7`, `AGENTS/TERRY/CLAUDE.md` alone, 14 lines added, none removed, under "## MODES" after "### 3. Options Structure". PROME's mechanical comparison and the reader's byte comparison (`cmp`) both find the ruled block identical to the record; one citation line is added and carries no rule.
- **The read of the result:** one blind read-only reader (Opus, name wq939-result-reader), confined to that commit. Reads on this text: 2 of 3, and no third is planned (Will: no recurring reader). Nothing was fixed after it.
- **Declared residue from the result read:** (1) the block has no heading of its own. It sits inside "### 3. Options Structure" (PROME's packet suggested that place), so a session that navigates the charter by headings will not find "Open trade questions", though a session that reads the charter whole, as TERRY's boot requires, meets it; its own first sentence sets its trigger. The reader's optional fix, not applied: its own heading after "### 5. Postmortem". (2) Its numbered lines 4 and 5 stand just above the mode headings "### 4." and "### 5.", so a citation such as "line 5" could be misread as "mode 5". Both told to Will in chat.
- **The "$375":** WITHDRAWN by TERRY and replaced with a calculation that gives each outcome its own probability (`PROME/inbox/processed/2026-12-17_from-TERRY_wq939-encoded-and-375.md`; TERRY 175af3a9c9). The Oracle "needs about 37%" sentence had the same error and is corrected. TERRY's replacement is IMPLEMENTED and author-run only: a lognormal shape is assumed, the script has no tests, and nothing in it is independently verified.
- **States at the close, as Will directed (nothing upgraded):** the repaired screen is TESTED by TERRY with one independent read that HOLDS WITH LIMITS; TERRY's second pass is NOT independently verified; the reworked case had arithmetic spot checks only; the workflow has been tried once and that try needed correcting. Whether it helps is judged on the next ordinary trade question.

### Will's closing word (2026-12-17 18:49 ET prompt clock; recorded 2026-12-17 18:49 ET, `date`), verbatim, his whole message

> Leave WQ-939 closed as delivered. Preserve the model and verification limitations. No further wording edit or review now; we’ll judge the workflow on TERRY’s next ordinary trade question, including whether promising but uncertain ideas receive real consideration.

So: the stricter expected-value sentence and a heading for the charter block are NOT applied, and no desk or session applies them without his word. The limits stand as written above (the lognormal assumption and untested script behind TERRY's replacement values; the screen's one outside read with limits; TERRY's second pass unverified). The test is TERRY's next ordinary open trade question, and it includes whether ideas sorted PROMISING BUT UNCERTAIN get real consideration (DOCKET row keyed on that event).

### Will's word of 20:31 ET (2026-12-17 20:31 ET prompt clock; recorded 2026-12-17 20:32 ET, `date`), verbatim, his whole message

> Leave WQ-939 closed as delivered. No further edits or reviews now. On TERRY’s next ordinary trade question, apply the workflow and give promising but uncertain ideas real consideration. Preserve the distinction between model-based estimates and established value; this creates no separate monitoring or reporting task.

So: nothing in the charter block, this record's rulings or any file of TERRY's is edited, and no read is run. The event-keyed DOCKET row named in the section above is RESOLVED as withdrawn: it had made a separate read-and-report step for PROME, and he says there is none. On its next ordinary open trade question TERRY applies the workflow as its charter carries it (`dfe668e2a7`), and ideas sorted PROMISING BUT UNCERTAIN get real consideration. A model-based estimate (TERRY's replacement values rest on an assumed lognormal shape and an untested script) is never presented as an established value; that distinction is kept wherever such a figure is quoted, and it is ordinary practice, not a task.
