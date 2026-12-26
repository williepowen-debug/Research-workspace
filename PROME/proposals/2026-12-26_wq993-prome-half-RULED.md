# PROME's half of WILL_QUEUE 993: two lines for `PROME/STATUS.md` § Restrictions, Capital and trading

**RULED.** Will, in PROME's chat, prompt-hook clock 22:15 ET Fri 2026-12-25, verbatim, the third paragraph of his message (as recorded in `PROME/WILL_QUEUE.md` row 993): *"TERRY: Add the "trigger must have fired" rule to the line it gives on each trade or pass. Do the same yourself when you advise me on a trade. No trigger trade is ready for my approval until it has an alert price, or a named checker if price can't cover it."*

**Written:** 2026-12-26 09:36 ET (`date`) by PROME session prome-8f7 (laptop), at the edit sitting `PROME/DOCKET.tsv` line 1894 names. **Status at writing: nothing had moved. The second line of the fenced text below is as REPAIRED 2026-12-26 09:47 ET after the plan read (§ Plan read); the text the reader saw is quoted there.** TERRY's half went to TERRY by packet on 12/25 (`AGENTS/TERRY/inbox/2026-12-25_from-PROME_RULING-wq993-fired-trigger-line-and-alert-price.md`) and is TERRY's to encode on Mon 12/28 (DOCKET line 1889). This record is only PROME's half: the second and third sentences of his words, as they bind PROME.

**Why its own record.** The edit that moved PROME's standing rules off its working page (`PROME/proposals/2026-12-25_now-page-rules-RULED.md`, WILL_QUEUE 990) promised to add no rule. These two lines ARE new rules for PROME's conduct on trades, so they are kept out of that batch and get their own two reads.

## The text, exactly

Two new lines at the end of "Capital and trading" in `PROME/STATUS.md` § Restrictions, after the Capital One line:

```
- **A trade PROME advises on carries the three-rule line (Will 2026-12-25 22:15 ET, WILL_QUEUE 993, verbatim: *"Do the same yourself when you advise me on a trade."*).** Whenever PROME advises Will on a trade or a pass, it says in one plain line whether any of these three changed the answer, and how: X1 (closed); the $500 default; the rule that fresh capital goes in only on a fired trigger. It is the same line TERRY gives on each trade and each PASS (WILL_QUEUE 989 and 993). It gives PROME no new authority: trade construction stays TERRY's, and every trade needs Will's approval (root rule #5).
- **No trade that waits on a trigger goes to Will for approval without an alert price, or a named checker where a price cannot cover the trigger (Will, same message, verbatim: *"No trigger trade is ready for my approval until it has an alert price, or a named checker if price can't cover it."*).** The rest of this line is PROME's reading and wording, not Will's (partly from its 12/25 packet to TERRY; the rest was written 12/26). A trade waits on a trigger when it is conditioned on a trigger that has not fired; a trade whose trigger has fired needs neither. A trade put to him to take or pass at live prices is not a wait; where its trigger has not fired, its three-rule line says so; if it turns into a wait, this line applies. An alert price is an exact figure and a direction he can set at his broker. A named checker says who checks, where they look and on which days. Nothing in the fleet can message him outside a session's chat, and an automated watch is named as the checker only where it is shown to cover this trigger; the card says which days are covered and which are not. A card that waits may still be shown to him as an idea, labelled NOT READY with the reason; PROME does not put it to him for approval without one of the two.
```

The file's `**Updated:**` line gains one clause naming this edit. Nothing else in the file changes.

**On the working page (`PROME/SCRATCH.md`):** the sentence that has carried these two rules since 12/25 is replaced by a pointer to the two lines above. **In `PROME/WILL_QUEUE.md` row 993:** "ENCODE PENDING … PROME's own two lines" is updated to say PROME's half is encoded, with the commit; TERRY's half stays pending to 12/28.

## What a reader checks (invariants)

1. Each quotation of Will is character for character what `PROME/WILL_QUEUE.md` row 993 quotes.
2. Neither line gives PROME a permission it did not have. Unchanged, and still stated in the same section: the $500 default per card, fresh capital only on a fired trigger, the 10/20 loosening that lets a NOT-FIRED trade be PROPOSED, X1 CLOSED, no trade execution, Will's approval on every trade.
3. Where the text goes beyond Will's words (what an alert price is, what a named checker says, the NOT READY reading), it is either taken from the 12/25 packet to TERRY or labelled as PROME's reading. Nothing of PROME's is presented as Will's.
4. The two lines do not contradict the loosening line three lines above them: an idea whose trigger has not fired may still be shown; what the new line bars is putting a waiting trade to him FOR APPROVAL without an alert price or a checker.
5. Nothing else in `PROME/STATUS.md` changes except the `**Updated:**` line; the file stays under 75% of its read limit by `PROME/tools/measure.py`.

## Reviews

The two-read class (`PROME/CLAUDE.md` § Review budget): it adds a trade rule. One blind read of this record before any edit (the plan read); one blind read of the result. Only wrong findings are fixed; weak ones are declared here. A third read happens only if a fix to the result changes a rule's meaning.

## Declared weak points (before any read)

a. "advises Will on a trade" is not defined. PROME reads it as: any chat reply, brief or card presentation in which PROME says a trade should or should not be taken, entered, held for a trigger, or passed. Relaying TERRY's card with TERRY's own line on it needs no second line from PROME.
b. "the $500 default" is PROME's short name for the first line of the section ("$500 per card", Will 2026-06-26); row 993 uses the same words.
c. (Corrected after the plan read.) As first written, the second line said "nothing in the fleet watches between sessions" and this note said it restated `PROME/GATES_README.md` and the 12/25 packet. Both were wrong: the 12/25 packet carries the sentence, the GATES_README lines it cites (21 to 24) do not, and `PROME/STATUS.md` § Owner lanes names one watch that runs between sessions (the high-yield X1 lane). The sentence is replaced; see § Plan read.

## Plan read (2026-12-26 09:47 ET; reads: 1 of a ceiling of 3)

One blind reader (coldreader type on Sonnet, label coldread-993-plan-8f7), given this record, queue row 993, `PROME/STATUS.md` § Restrictions and the 12/25 packet to TERRY. Its ledger: the session scratch file `coldread_993_plan.md` (not kept in the repository). **Score: 3 wrong, 8 weak.** It confirmed the quotations character for character by script (invariant 1), no new permission (2), and the size (5); invariants 3 and 4 passed by their letter with the weak points below. It answered: the plan was NOT sound as written, and the wrong result could still be produced.

**The three wrong findings, each fixed after the read (the fixes are UNREVIEWED until the result read):**

| # | What was wrong | Fix |
|---|---|---|
| X1 | The second line's heading read "No waiting trade goes to Will for approval without an alert price or a named checker". Will said "No trigger trade"; "on a trigger" was dropped and "waiting" was not defined. The reader's two cases: a trade whose trigger has fired and is held for a green day would wrongly need an alert price; a NOT-FIRED card that recommends acting today reads as not waiting. | The heading now uses the words of queue row 993, clause (3), which Will was shown: "No trade that waits on a trigger … or a named checker where a price cannot cover the trigger". The body says, as PROME's reading: a trade waits on a trigger when its entry is conditioned on a trigger that has not fired; a fired trigger needs neither; a trade put to him to take or pass at live prices is not a wait, and where its trigger has not fired its three-rule line says so. |
| X2 | "nothing in the fleet watches between sessions" is contradicted in the same file: § Owner lanes, row "HY >280 X1 watch", says "The lane auto-watches the re-arm and re-kill lines between sessions." | Replaced by: "Nothing in the fleet can message him outside a session's chat (`USER.md`, "Will's only window is this chat"), and an automated watch is named as the checker only where it is shown to cover this trigger; the card says which days are covered and which are not." The file cite stays in this record, not on the line. |
| X3 | Weak point c said the sentence restated `PROME/GATES_README.md`; the reader found no such statement there. | Weak point c corrected above. |

**Where the fix for X1 departs from the reader's replacement words, and why.** The reader proposed "A trade whose trigger has not yet fired does not go to Will for approval without an alert price…", adding "this includes a NOT-FIRED card that recommends ACT". PROME did not take that part. The 12/25 packet to TERRY (line 24) and queue row 993 both read his words as covering a trade that WAITS on a trigger, and the packet says of two take-it-or-pass candidates "if either turns into a wait, the same applies". An alert price on a trade he is asked to take today has nothing to alert him to. The reading is labelled PROME's on the line, and PROME tells Will the reading in chat on 12/26 so he can correct it: if he meant every card whose trigger has not fired, the line and TERRY's packet both change.

**By-product of the X1 fix:** the label "PROME's reading and wording, not Will's" now stands at the front of the body of the second line and covers everything after the bold heading (the reader's weak point W2, for that line).

**Declared residue: the weak findings, not fixed (the rule fixes wrong findings only).**

- W1. The packet's sentence "do not name a checker that cannot do what the card says" is not on the line. The line requires who, where and which days, and bars an automated watch that is not shown to cover the trigger; a human checker who cannot in fact check is not barred in words.
- W2. On the FIRST line, "It is the same line TERRY gives…" and "It gives PROME no new authority…" are PROME's sentences inside a bullet headed with Will's name; they are not labelled. (For the second line, see the by-product above.)
- W3. The second line narrows in practice what the 10/20 loosening line allows ("TERRY may PROPOSE… Will decides each one") for trades that wait, and does not say so on the loosening line.
- W4. A trigger with a price leg and an event leg: the heading's "alert price, or a named checker where a price cannot cover the trigger" does not say in words that EVERY leg must be covered. PROME reads it so: a checker only for a leg a price cannot cover, and every leg covered by one or the other.
- W5. The first line says "a trade or a pass"; the packets also name WAIT. PROME reads a wait as covered (it is advice on a trade).
- W6. "advises" is not defined on the line (weak point a above gives PROME's reading, including that relaying TERRY's card with TERRY's line needs no second line).
- W7. The quotation "Do the same yourself" has no antecedent in `PROME/STATUS.md`; the sentence after it explains it.
- W8. Invariant 4 says the loosening line is "three lines above"; it is six bullets above. The invariant's substance is unchanged.

**Not checked by the reader:** whether the high-yield lane or any other watch actually runs; the rest of DOCKET line 1894; the working-page sentence beyond an excerpt; TERRY's `RISK_RULES.md` beyond a search.

## Result read (2026-12-26 09:51 ET; reads: 2 of a ceiling of 3)

One blind reader (coldreader type on Sonnet, label coldread-993-result-8f7), given the working-tree `PROME/STATUS.md` and its diff, this record, queue row 993, the 12/25 packet and `USER.md` line 26. Its ledger: the session scratch file `coldread_993_result.md` (not kept in the repository). **Score: 2 wrong, 5 new weak.** Q1 YES: the two installed lines equalled this record's fenced block character for character, both quotations of Will matched queue row 993, only the `**Updated:**` line and the two new lines changed, and all five invariants held (invariant 3 by its letter). Q2 YES, the wrong result could still be produced, through the first finding below. On the three plan-read fixes it found: the heading adds no permission; the waiting and take-or-pass sentences are clearly labelled PROME's and open no route the loosening line does not already allow; the watch sentence agrees with `USER.md` line 26 and the Owner lanes row.

**The two wrong findings, each fixed after the read, in `PROME/STATUS.md` and in the fenced block above (which now shows the text as fixed):**

| # | What was wrong | Fix |
|---|---|---|
| R1 | "A trade waits on a trigger when **its entry is** conditioned on a trigger that has not fired." Neither Will, the heading, queue row 993 nor the packet says "entry". An exit or a roll that waits on a trigger ("sell if KRE closes above a price") could have gone to him for approval with neither an alert price nor a checker. PROME had narrowed his rule without saying so. | "its entry is" becomes "it is": "A trade waits on a trigger when it is conditioned on a trigger that has not fired". The reading now has the scope of the heading. This changes what the line means in practice (a waiting exit or roll is covered), so it gets the third read, bounded to these two changes. |
| R2 | "(from its 12/25 packet to TERRY)" stood over sentences that are not in the packet (the definition of waiting, "a fired trigger needs neither", "its three-rule line says so", the automated-watch condition). | "(partly from its 12/25 packet to TERRY; the rest was written 12/26)". |

The line gives no permission to bring Will an exit or a roll: his word of 2026-10-20 (no sell-or-roll cards, no expiry reminders; `USER.md`) is untouched. It says only what a waiting trade must carry if one is put to him.

**Declared residue: the five new weak findings, not fixed.**

- N1. "The rest of this line is PROME's reading" can imply that the bold heading is Will's wording. The heading is PROME's paraphrase (the words of queue row 993, clause 3); his own sentence is the quotation inside the parentheses.
- N2. Queue row 993 says the reading was "told to Will 12/26". It was told to him in PROME's chat on 12/26 before the commit that carries this record; the chat is the only evidence.
- N3. A watch can cover a day on which no session runs to tell him. PROME reads "covered" as: a session that day will tell him in chat.
- N4. "NOT READY" can read as applying to every waiting card, even one that has its alert price; PROME reads it as the label of a waiting card that lacks both. The line does not say that the NOT-FIRED label of the loosening line stays; it does.
- N5. "It is the same line TERRY gives" is true from TERRY's 12/28 session, when TERRY encodes its half; until then it is the line TERRY has been told to give.

**Not checked by the reader:** whether any watch actually runs or sends anything; Will's original chat message; the first reader's ledger; TERRY's risk rules; whether Monday's two candidates have fired.

## Third read (2026-12-26 09:53 ET; reads: 3 of a ceiling of 3; the last)

Forced by the first finding of the result read, which was action-class (`PROME/CLAUDE.md` § Review budget, Early stop). One blind reader (coldreader type on Sonnet, label coldread-993-third-8f7), bounded to the two changes made after the result read, with the text as the second reader saw it for comparison. Its ledger: the session scratch file `coldread_993_third.md` (not kept in the repository). **Score: 0 wrong, 2 weak.** The two changes are the only differences (character-level compare). After the first change PROME's definition has the scope of Will's sentence and of the heading; it walked five cases (an exit waiting on a price: now covered; a roll waiting on a date; a trade with no trigger; a trigger fired last week; a take-or-pass today). The second change is true: the alert-price and checker definitions, the covered days, the NOT READY idea card and the take-or-pass case turning into a wait are in the 12/25 packet; the definition of waiting and "a fired trigger needs neither" are not. No express conflict with `USER.md` § No expiry nagging.

**No edit was made after this read.** The text in `PROME/STATUS.md` is the text this reader saw.

**Declared residue: its two weak findings, not fixed (the ceiling is reached).**

- T1. A trade whose entry trigger has fired but which still carries an unfired stop or target reads both as waiting and as "needs neither". PROME reads "needs neither" per trigger: each unfired trigger a trade is conditioned on gets its alert price or checker.
- T2. "A card that waits may still be shown to him as an idea" now reaches exits and rolls, and the line does not point to the ban on sell-or-roll plans. That ban stands (`USER.md` § No expiry nagging, read at every boot): this line permits no sell-or-roll plan, push or reminder.

**State of this change (the four states, never merged):** IMPLEMENTED (the two lines are in `PROME/STATUS.md` § Restrictions). TESTED: the readers' scripts compared the installed text with this record and with queue row 993. INDEPENDENTLY VERIFIED: the text as it stands was read by the third reader for the two last changes and by the second reader for everything else; no fix followed the last read. STILL UNRESOLVED: the fifteen weak findings declared above (W1 to W8, N1 to N5, T1, T2), and Will's own answer on PROME's reading of "trigger trade", put to him in chat on 12/26.

