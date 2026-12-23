# WALTER's INFO copies: where the unused ones are, and a draft instruction

**Written:** 2026-12-23 14:41 ET (`date`), PROME session prome-ebe (context 9a64adaf, desktop), at Will's ask (PROME's chat, 14:34 ET 12/23, verbatim: "Also I would like your thoughts and suggested changes for the Walter signals  waste trim.  then write a prompt to give to Walter to make those fixes for me to read."). **State:** a re-cut of WALTER's own data and a DRAFT prompt. Nothing sent to WALTER; no rule changed. Row: `PROME/DOCKET.tsv` line 1855.

## The re-cut

Source: `AGENTS/WALTER/research/2026-12-23_info-copy-sample/copies.tsv` (WALTER, commit 78a3bada60; INFO copies of cards dated 12/17 to 12/23). PROME added one column: card type, read from each BOARD card's front matter (`signal_type: correction` or a non-empty `corrects:`). "Durable" is WALTER's definition (classes LOGGED-RECORD and CITED-NO-LOG) and carries WALTER's limits: often one ledger line, pattern-assigned, one holiday week.

| Group | Desks on card | Copies | Read | Durable | Share of read |
|---|---|---:|---:|---:|---:|
| Correction cards | 1 to 6 | 14 | 14 | 6 | 43% |
| Correction cards | 7 or more | 93 | 85 | 17 | 20% |
| Other single-topic cards | 1 to 6 | 205 | 159 | 116 | 73% |
| Other single-topic cards | 7 or more | 92 | 87 | 70 | 80% |
| Small-items cards | 1 to 6 | 19 | 12 | 9 | 75% |
| Small-items cards | 7 or more | 255 | 220 | 178 | 81% |

12 correction cards, 107 copies, 99 read, 23 durable (23%). Everything else: 373 of 478 read copies durable (78%).

## Why corrections go unused

`AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` § 3.2, small-items slices (v0.38, WQ-849 E, Will 2026-12-05), condition (5): "A correction to a row reaches every recipient of the corrected card". Under the same ruling each desk's copy holds only its own rows. Checked at the inbox copies (the `rows N of M (#..)` line in each desk's copy of the corrected card):

| Correction | Corrects | Correction copies in inboxes | Desks whose copy held the row | Desks holding the whole card |
|---|---|---:|---:|---:|
| SIG-W-20261219-009 | 20261219-004 row 14 | 14 | 1 | 0 |
| SIG-W-20261220-009 | 20261214-006 row 9 | 17 | 2 | 0 |
| SIG-W-20261220-013 | 20261220-011 row 1 | 12 | 2 | 0 |
| SIG-W-20261222-020 | 20261220-017 row 10 | 10 | 1 | 0 |
| Total | | 53 | 6 | 0 |

Each addressee also owes a receipt for the register row (`AGENTS/WALTER/registry/CORRECTIONS.tsv`, e.g. COR-20261219-09 names 16 desks).

## Limits

- Five row-corrections in one holiday week; four checked at the copies. `SIG-W-20261220-014` (corrects 20261220-011, rows not named in its title) was not checked.
- The saving is small in volume: about 47 of 53 copies on the four checked cards, under a tenth of the week's 678 INFO copies. The finding is mainly that the rest is being used.
- A desk that took a row from the BOARD card itself, not from its own copy, would no longer be pushed the correction. The BOARD banner covers a reader who returns to the card; a desk that cited the row in a file is the publisher-propagation half of § 3.6, unchanged.
- A correction to a single-topic card reaches desks that all held the wrong text; "noted, no change" there is the right outcome, not waste, and the draft leaves it alone.

## Draft prompt (for Will to read; PROME sends it by message with his words filled in, on his word)

```
PROME to WALTER, with Will's word: change who receives a correction to one row of a small-items card.

Will's word (PROME's chat, [CLOCK] ET 12/23, verbatim): "[HIS WORDS]". He read this text before it was sent.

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
```
