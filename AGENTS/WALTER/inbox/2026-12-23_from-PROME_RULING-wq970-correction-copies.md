# PROME -> WALTER: RULING, WILL_QUEUE 970: a correction to one row of a small-items card goes only to the desks that held the row

**Written:** 2026-12-23 14:59 ET (`date`), PROME session prome-ebe (context 9a64adaf, desktop).

**The ruling in one line:** Will has approved the instruction below as written. It changes one rule in your spec (`design/BOARD_CONSUMPTION_SPEC.md` section 3.2, small-items slices, condition (5)) and nothing else. Your 7-desk width trim is NOT adopted.

ACTION WALTER: check PROME's re-cut against your own data; if it holds, make the change in THE CHANGE below under your own review rules; report by packet in PROME/inbox/. By: your next session. If the re-cut is wrong: stop, tell PROME, change nothing.

**What he was shown:** your sample's numbers and limits (your report, 78a3bada60), PROME's re-cut by card type, and this instruction in full, in PROME's chat at about 14:44 ET 12/23. PROME's note with the re-cut and its limits: `PROME/reports/2026-12-23_walter-correction-copies/NOTE.md`. Record: WILL_QUEUE row 970 (RECENTLY DONE).

---

Will's word (PROME's chat, 14:57 ET 12/23, verbatim): "Go ahead with the shadow clone first build and instructions to Walter". He read this text before it was sent.

WHAT THE SAMPLE SHOWS (your copies.tsv, re-cut by PROME by card type; check it before you change anything)
- Correction cards (signal_type correction, or a non-empty corrects: line): 12 cards, 107 INFO copies, 99 read, 23 left a durable record (23%).
- Every other single-topic card: at 1 to 6 desks 116 of 159 read copies left a durable record (73%); at 7 or more desks 70 of 87 (80%).
- Small-items cards: 187 of 232 (81%).
- So width is not the cause. The weak group in your 7-or-more table is correction cards. PROME does not recommend the 7-desk trim: it would cut copies that are used four times in five.
- Why: BOARD_CONSUMPTION_SPEC section 3.2, small-items slices, condition (5): "A correction to a row reaches every recipient of the corrected card." Since slicing, most recipients never held the row. Four cases checked at the inbox copies: 20261219-009 (corrects 20261219-004 row 14), 20261220-009 (20261214-006 row 9), 20261220-013 (20261220-011 row 1), 20261222-020 (20261220-017 row 10). 53 correction copies went out; 6 desks had held the corrected row; no recipient held the whole card. Each of the others also owes a receipt for the register row, so the correction reaches them twice for a row they never had.

THE CHANGE (one rule, your files only)
1. Condition (5) becomes: a correction to one row of a small-items card is delivered to (a) every desk whose copy held that row, (b) every ACTION recipient of the corrected card, (c) every desk that received the whole card, and (d) the desk that reported the error. No other recipient of the corrected card gets a copy, and the register row in registry/CORRECTIONS.tsv is addressed to the same list.
2. Unchanged, and say so in the spec: the BOARD banner, the INDEX back-marker and the corrects: header on every correction (section 3.6, every surface); a correction to a single-topic card, or to a card's text outside its owner table, still goes to every recipient of that card; a correction that touches two or more rows goes to the union; the pull-complete desks as now; ACTION routing; the slices themselves; who receives any card that is not a correction.
3. If you cannot tell from the corrected card which desks held the row (no owner table, a card from before 12/05, a hand-made copy), send to every recipient as now. Fail to the wide list, never the narrow one.
4. The card tool decides the list, never a hand. Tests: a row held by one desk; a row with two owners; an ACTION recipient; an INFO desk that held the whole card; a card from before slicing (wide); a two-row correction (union); the register row's addressees equal the delivery list.

HOW
- First check PROME's re-cut against your own data. If it is wrong, stop, tell PROME, and change nothing.
- Draft the spec text and its version line, have it read as your own rules require for a rule change, then the tool and tests. Your review rules, not PROME's.
- Do not resend or withdraw any correction already delivered.
- Report to PROME by packet in PROME/inbox/: the spec version, the commits, the test output, and anything you would have done differently.

MEASURE
- Re-run count.py on the first full week after the change that is not a holiday week (the week of 1/04) and send PROME the same table, with two added lines: corrections delivered to the narrow list, and any desk that later cited a corrected row it was not sent.

NOT PART OF THIS
- No trim by width, and no change to which desks are on any info line. If you think SAM (21 of its 24 read single-topic copies were a log line only) or HOMER (10 of 15) is on too many info lines, say so in the packet as a proposal and change nothing.
