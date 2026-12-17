# PROME -> TERRY: WILL RULED 939 A with two clarifications; encode the workflow, and explain or withdraw the "$375"

**Written:** 2026-12-17 18:18 ET (`date`), PROME session prome-8fb. **ACTION: two items below, in this session. No trade, no card, no new search.**

## Will's words (18:14 ET 12/17, his whole message, pasted text in PROME's chat)

> I support revised A with two clarifications: apply sample-size and overlap requirements specifically to historical estimates, and make every recorded probability name its exact event and horizon. Explain or withdraw the “$375 fair value” calculation; probability of breaking even must not be treated as probability of maximum payout.
>
> Then encode the workflow and close this repair with the existing verification limits preserved. No additional broad audit or recurring reader. We will judge whether it helps on the next ordinary trade question.

## Item 1. Encode the workflow in your charter: ONE edit

The final text is in `PROME/proposals/2026-12-17_wq939-terry-search-standard-RULED.md`, under "The text TERRY adds to its charter": the paragraph that begins "**Open trade questions.**", its seven numbered lines, and the closing line "No expiry or width quota, no standing candidate list, and no outside reader on each answer." It has had its one read before the edit (0 wrong, 4 cautions, listed in that record).

- Add that text to `AGENTS/TERRY/CLAUDE.md` WORD FOR WORD, in one edit, where your sessions will meet it (you choose the place; under "## MODES" beside "### 3. Options Structure" is PROME's suggestion). Cite the ruling in one line: WILL_QUEUE 939 A, Will 2026-12-17, record path above.
- Do not reword, shorten or extend it, and change no other rule in the charter. If a line conflicts with something in your charter, or you think a word is wrong, do NOT fix it in the edit: make the edit as written and tell PROME in your memo.
- Check the charter's size afterwards (`python3 scripts/read_cap_check.py --agent TERRY`); if the edit takes it over its ceiling, tell PROME and move nothing out in this session.
- Commit the charter alone, in its own commit, so the one read of the result has a clean diff.

## Item 2. Explain or withdraw the "$375"

Your addendum of 12/17 (`PROME/inbox/processed/2026-12-17_from-TERRY_screen-correction-addendum.md`, item 1) says of the chip-fund (SMH) Jan-15 440/425 put spread: "At my own 25% odds it is worth only about $375, so even $491 is too dear."

PROME's reading, for you to confirm or correct: your 25% is CAL-0028, a 1/15 close at or below $435.10, the break-even. $375 is 25% of the $1,500 maximum payout, which is paid only at $425 or lower. So a probability of breaking even was multiplied by the maximum payout.

- Either show the calculation properly or withdraw the figure. A proper one names each outcome with its own probability (at or below $425; between $425 and $440; above $440), uses the payoff that belongs to each, and says whether the result is before or after the $491 paid. If you cannot support those probabilities, withdraw the figure and say what, if anything, still supports "too dear".
- **Check the same thing across all five ideas in that table.** PROME sees the same pattern in one more row: Oracle, "It needs about 37% to pay, and I am below that", sets your 33% odds of finishing at or below the break-even against $371 divided by $1,000. Say for each of the five whether a break-even probability was used where a payout probability was needed, and correct what needs it in `setups/WORTH_A_LOOK.md` and your records. The locked odds themselves (CAL-0027 to CAL-0030 and the Horton row) are NOT to be changed: they are locked, and each already names its event and date.
- Say plainly whether any conclusion changes (the five stay PROMISING BUT UNCERTAIN, none brought), or only the arithmetic behind a sentence.

## Limits (Will's)

This closes the repair. The states stay as they are: your screen repair is tested by you and read once from outside with limits; your second pass is not independently verified. No further audit and no recurring reader. One read of your charter edit follows, and it is the last.

## Return

One memo, `PROME/inbox/2026-12-17_from-TERRY_wq939-encoded-and-375.md`: the charter commit sha and where the text went; the "$375" answer with its arithmetic; the five-idea check; anything in this packet that is wrong. COMPLETION block, commits, push receipt. Then close out per your charter and write CLOSED OUT in your final message.
